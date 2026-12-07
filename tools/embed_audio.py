#!/usr/bin/env python3
"""Genera una versión de UN SOLO ARCHIVO del juego con la marcha embebida.

Uso (desde la raíz del repositorio):
    python3 tools/embed_audio.py

Lee index.html y audio/marcha.mp3 y escribe dist/De_Plaza_a_Plaza_con_marcha.html.
Ese archivo se puede mandar por WhatsApp o abrir directo en el celular, sin carpetas.
Solo usa la biblioteca estándar de Python (gratis, sin instalar nada).
"""
import base64, pathlib, sys

raiz = pathlib.Path(__file__).resolve().parent.parent
html = (raiz / "index.html").read_text(encoding="utf-8")
mp3 = raiz / "audio" / "marcha.mp3"
if not mp3.exists():
    sys.exit("Falta audio/marcha.mp3")
marca = "var MARCHA_B64='';"
if marca not in html:
    sys.exit("No encontré la marca " + marca + " en index.html")
b64 = base64.b64encode(mp3.read_bytes()).decode("ascii")
salida = raiz / "dist" / "De_Plaza_a_Plaza_con_marcha.html"
salida.parent.mkdir(exist_ok=True)
salida.write_text(html.replace(marca, "var MARCHA_B64='" + b64 + "';"), encoding="utf-8")
print("Listo:", salida, round(salida.stat().st_size / 1024), "KB")
