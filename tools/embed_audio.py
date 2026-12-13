#!/usr/bin/env python3
"""Arma las versiones publicables del juego.

Uso (desde la raíz del repositorio):
    python3 tools/embed_audio.py

Lee src/juego.html (el código del juego) y escribe:
  - index.html: lo que publica GitHub Pages. Es una copia de src/juego.html.
    La música la toma de musica.js y de la carpeta audio/, así que para
    cambiar o quitar un tema alcanza con editar musica.js (no hace falta
    volver a correr este script).
  - dist/De_Plaza_a_Plaza_con_marcha.html: versión de UN SOLO ARCHIVO para
    mandar por WhatsApp o abrir sin carpetas. Lleva adentro musica.js y, si
    el tema del jefe está en 'si' en musica.js, la marcha del jefe.
Solo usa la biblioteca estándar de Python (gratis, sin instalar nada).
"""
import base64, pathlib, re, sys

raiz = pathlib.Path(__file__).resolve().parent.parent
html = (raiz / "src" / "juego.html").read_text(encoding="utf-8")
(raiz / "index.html").write_text(html, encoding="utf-8")

musica_js = raiz / "musica.js"
etiqueta = '<script src="musica.js"></script>'
musica = musica_js.read_text(encoding="utf-8") if musica_js.exists() else ""
if etiqueta not in html:
    sys.exit("No encontré " + etiqueta + " en src/juego.html")
final = html.replace(etiqueta, "<script>\n" + musica.replace("</script", "<\\/script") + "\n</script>")

# fondos de los niveles (fondos/niveles/, ver tools/sacar_fondos.py): en dist van adentro
def meter_fondo(mm):
    archivo = raiz / mm.group(1)
    if not archivo.exists():
        return mm.group(0)
    return "'data:image/jpeg;base64," + base64.b64encode(archivo.read_bytes()).decode("ascii") + "'"
final = re.sub(r"'(fondos/niveles/[\w-]+\.jpg)'", meter_fondo, final)

# marcha del jefe, solo si está en 'si' en musica.js y el archivo existe
m = re.search(r"jefe\s*:\s*\{([^}]*)\}", musica)
usar = archivo = None
if m:
    u = re.search(r"usar\s*:\s*'([^']*)'", m.group(1))
    a = re.search(r"archivo\s*:\s*'([^']*)'", m.group(1))
    usar = (u.group(1).strip().lower() if u else "si")
    archivo = a.group(1) if a else None
marca = "var MARCHA_B64='';"
if usar != "no" and archivo and (raiz / archivo).exists() and marca in final:
    b64 = base64.b64encode((raiz / archivo).read_bytes()).decode("ascii")
    final = final.replace(marca, "var MARCHA_B64='" + b64 + "';")
    print("Marcha del jefe incluida:", archivo)
else:
    print("Sin marcha del jefe incluida (está en 'no' o falta el archivo): suena la fanfarria.")

salida = raiz / "dist" / "De_Plaza_a_Plaza_con_marcha.html"
salida.parent.mkdir(exist_ok=True)
salida.write_text(final, encoding="utf-8")
print("Listo: index.html y", salida.name, round(salida.stat().st_size / 1024), "KB")
