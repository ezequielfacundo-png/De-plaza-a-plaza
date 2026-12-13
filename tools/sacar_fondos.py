#!/usr/bin/env python3
"""Saca los fondos grandes de src/juego.html a archivos sueltos (fondos/niveles/)
para que el juego arranque más rápido: cada fondo se baja recién cuando se juega
su nivel, y el del nivel siguiente se baja mientras se juega.

Uso (desde la raíz del repositorio):
    python3 tools/sacar_fondos.py
    python3 tools/embed_audio.py      (regenera index.html y dist/)

Se puede correr más de una vez: si un fondo ya está afuera, no lo toca.
La versión de dist/ (un solo archivo) los vuelve a meter adentro, así sigue
andando sin carpetas. Solo usa Python y su biblioteca estándar.
"""
import base64, pathlib, re, sys

raiz = pathlib.Path(__file__).resolve().parent.parent
ruta = raiz / "src" / "juego.html"
html = ruta.read_text(encoding="utf-8")
carpeta = raiz / "fondos" / "niveles"
carpeta.mkdir(parents=True, exist_ok=True)

# 1) fondos JPEG grandes de IMGS2 -> archivos
m = re.search(r"var IMGS2=\{", html)
if not m:
    sys.exit("No encontré var IMGS2 en src/juego.html")
i, d = m.end(), 1
while d:
    c = html[i]; d += (c == "{") - (c == "}"); i += 1
cuerpo = html[m.end():i - 1]
sacados = []
def sacar(mm):
    clave, b64 = mm.group(1), mm.group(2)
    if len(b64) < 250000:          # los chicos (personajes, enemigos) quedan adentro
        return mm.group(0)
    (carpeta / (clave + ".jpg")).write_bytes(base64.b64decode(b64))
    sacados.append(clave)
    return clave + ":'fondos/niveles/" + clave + ".jpg'"
cuerpo2 = re.sub(r"(\w+):'data:image/jpeg;base64,([A-Za-z0-9+/=]+)'", sacar, cuerpo)
html = html[:m.end()] + cuerpo2 + html[i - 1:]
print("Fondos sacados:", len(sacados))

# 2) carga perezosa: los fondos se bajan por nivel, no todos al abrir
def cambiar(viejo, nuevo, cuantos=1):
    global html
    if nuevo in html:
        return
    if html.count(viejo) < 1:
        sys.exit("No encontré este pedazo del juego:\n" + viejo[:120])
    html = html.replace(viejo, nuevo, cuantos)

cambiar("(function(){for(var k in BGIMG){(function(B){B.im=new Image();B.im.onload=function(){",
        "/* v246: cada fondo se baja recién cuando hace falta (bgL); bgPrep baja el nivel que arranca y, un rato despues, el siguiente */\n"
        "function bgL(B){if(!B||B.ld||!B.src)return;B.ld=1;B.im=new Image();B.im.decoding='async';"
        "B.im.onerror=function(){setTimeout(function(){B.ld=0;},5000);};B.im.onload=function(){")
cambiar("  var c=document.createElement('canvas');c.width=c.height=1;var g=c.getContext('2d');g.drawImage(B.im,0,0,B.im.width,6,0,0,1,1);var d=g.getImageData(0,0,1,1).data;B.fill='rgb('+d[0]+','+d[1]+','+d[2]+')';B.ok=true;};B.im.src=B.src;})(BGIMG[k]);}})();",
        "  try{var c=document.createElement('canvas');c.width=c.height=1;var g=c.getContext('2d');g.drawImage(B.im,0,0,B.im.width,6,0,0,1,1);var d=g.getImageData(0,0,1,1).data;B.fill='rgb('+d[0]+','+d[1]+','+d[2]+')';}catch(e){B.fill='#4a4a52';}B.ok=true;};B.im.src=B.src;}\n"
        "function bgKeys(s){if(s===0)return N1NEW?[]:[0,7,101,102,103];if(s===1&&N2NEW)return [];return [s,1000+s*2,1000+s*2+1];}\n"
        "function bgPrep(s){if(s===undefined||s===null)return;bgKeys(s).forEach(function(k){bgL(BGIMG[k]);});\n"
        "  var n=ORDER[ORDER.indexOf(s)+1];if(n!==undefined)setTimeout(function(){bgKeys(n).forEach(function(k){bgL(BGIMG[k]);});},4000);}\n"
        "setTimeout(function(){bgPrep(0);},0);")
cambiar("var Bz2=BGIMG[1000+stageIdx*2+zoneNow];return", "var Bz2=BGIMG[1000+stageIdx*2+zoneNow];bgL(Bz2);return")
cambiar("var Bz=BGIMG[ZB[zoneNow]];return", "var Bz=BGIMG[ZB[zoneNow]];bgL(Bz);return")
cambiar("var B=BGIMG[i];return (B&&B.ok)?B:null;}", "var B=BGIMG[i];bgL(B);return (B&&B.ok)?B:null;}")
cambiar("function startStage(i){\n  if(i<=1)loadN2();\n", "function startStage(i){\n  if(i<=1)loadN2();bgPrep(i);\n")
cambiar("stageIdx=s.si;if(stageIdx<=1)loadN2();", "stageIdx=s.si;if(stageIdx<=1)loadN2();bgPrep(stageIdx);")

ruta.write_text(html, encoding="utf-8")
print("Listo:", ruta.name, round(ruta.stat().st_size / 1e6, 1), "MB")
