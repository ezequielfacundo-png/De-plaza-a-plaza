# De Plaza a Plaza

Juego de historia argentina para el celular y la compu, al estilo de los clásicos de correr y disparar (tipo Contra o Metal Slug). Va del 17 de octubre de 1945 al bombardeo de Plaza de Mayo del 16 de junio de 1955.

- **5 etapas** con una conquista social cada una: derechos laborales, salarios y jubilaciones, voto femenino, salud pública, y universidad gratuita con la Constitución de 1949. Cada etapa tiene su escenario con texturas, sus enemigos, su jefe y un aliado propios.
- **Etapa final:** 16 de junio de 1955. No se puede ganar: es un nivel para entender qué pasó. Termina con una ficha histórica, un recuadro con los aspectos discutidos del período y tres preguntas para reflexionar.
- **3 protagonistas:** Descamisado, Obrera y Peón rural.
- **Música:** una melodía original estilo arcade en las etapas. Al derrotar a un jefe suena la **Marcha Peronista** (audio incluido en `audio/`).
- **Opciones:** vida infinita (viene activada), dificultad, disparo automático, controles en pantalla (mostrar, ocultar, transparencia y tamaño), volumen de música y efectos.
- Es un único `index.html`, sin dependencias, sin servidores y sin costo.

## Cómo jugar

| | |
|---|---|
| Moverse | flechas o A / D |
| Saltar | espacio o X |
| Disparar | Z o J |
| Apuntar arriba | flecha arriba o W |
| Pausa y opciones | P o el engranaje |

En el celular se usan los botones táctiles (se pueden ocultar o volver transparentes desde Opciones). Conviene girar el celu en horizontal.

## Publicarlo gratis con GitHub Pages

1. Subí todo el contenido de esta carpeta a un repositorio nuevo de GitHub (desde la web: *Add file > Upload files*).
2. En el repositorio: *Settings > Pages > Build and deployment > Deploy from a branch*. Elegí la rama `main` y la carpeta `/ (root)`.
3. En un par de minutos el juego queda en `https://TU-USUARIO.github.io/NOMBRE-DEL-REPO/`. Ese link se comparte con los alumnos y se abre en el navegador del celular.

## Estructura

```
index.html                 el juego completo
audio/marcha.mp3           fragmento de 30 s que suena al vencer a un jefe
audio/marcha_completa.mp3  original completo (respaldo)
audio/LEEME.txt            cómo cambiar el fragmento
dist/                      versión de un solo archivo con la marcha embebida
tools/embed_audio.py       regenera la versión de dist/
docs/FUENTES.md            fuentes históricas
```

Para regenerar la versión de un solo archivo después de cambiar el audio o el juego: `python3 tools/embed_audio.py`.

## Aclaraciones

- Los datos históricos son un resumen escolar: conviene contrastarlos con la bibliografía (ver `docs/FUENTES.md`).
- Los aliados son personajes ilustrativos y sus frases son ficticias. Los enemigos representan obstáculos sociales, no personas.
- **Derechos del audio:** la grabación de la Marcha Peronista que está en `audio/` es de terceros. Antes de publicar el repositorio, conviene revisar que su uso en tu proyecto sea compatible con la licencia o los permisos de esa grabación.
- Todavía no tiene licencia de código. Cuando decidas una (por ejemplo MIT), agregá un archivo `LICENSE`.
