#!/usr/bin/env python3
"""Genera una versión de UN SOLO ARCHIVO del juego con la marcha embebida.

Uso (desde la raíz del repositorio):
    python3 tools/embed_audio.py

Lee src/juego.html (el código del juego) y audio/marcha.mp3, y escribe:
  - index.html (lo que publica GitHub Pages, con la marcha adentro)
  - dist/De_Plaza_a_Plaza_con_marcha.html (copia para mandar por WhatsApp o abrir sin carpetas).
Solo usa la biblioteca estándar de Python (gratis, sin instalar nada).
"""
import base64, pathlib, sys

raiz = pathlib.Path(__file__).resolve().parent.parent
html = (raiz / "src" / "juego.html").read_text(encoding="utf-8")
mp3 = raiz / "audio" / "marcha.mp3"
if not mp3.exists():
    sys.exit("Falta audio/marcha.mp3")
marca = "var MARCHA_B64='';"
if marca not in html:
    sys.exit("No encontré la marca " + marca + " en src/juego.html")
b64 = base64.b64encode(mp3.read_bytes()).decode("ascii")
salida = raiz / "dist" / "De_Plaza_a_Plaza_con_marcha.html"
salida.parent.mkdir(exist_ok=True)
final = html.replace(marca, "var MARCHA_B64='" + b64 + "';")
salida.write_text(final, encoding="utf-8")
(raiz / "index.html").write_text(final, encoding="utf-8")
print("Listo:", salida, round(salida.stat().st_size / 1024), "KB")
