# Peroncito y Evita contra el liberalismo

Juego de historia argentina para el celular y la compu, al estilo de los clásicos de correr y disparar (tipo Contra o Metal Slug). Va del 17 de octubre de 1945 al bombardeo de Plaza de Mayo del 16 de junio de 1955.

- **6 etapas** con una conquista social cada una: Década Infame y derechos laborales, salarios y jubilaciones, voto femenino, salud pública, y universidad gratuita con la Constitución de 1949. Cada etapa es larga (unos 3 a 5 minutos), con su escenario con texturas, sus enemigos, dos tramos bloqueados que hay que despejar, su jefe y un aliado propios.
- **Carteles explicativos:** 5 por etapa. Al llegar, el juego se detiene y explica el contexto histórico para quien no sabe nada del tema. Se pueden desactivar en Opciones. Antes de empezar hay una ficha sobre quién fue Perón y un glosario.
- **Etapa final:** 16 de junio de 1955. No se puede ganar: el personaje muere sí o sí. Tiene sangre y personas caídas en estilo de píxeles, por eso antes aparece un aviso con la opción de saltearlo. Termina con una ficha histórica, un recuadro con los aspectos discutidos del período y tres preguntas para reflexionar.
- **Personajes que hablan:** 3 por etapa, vestidos según la época (peón rural, obrera, ferroviaria, enfermera, estudiante, etc.). Al acercarte te cuentan cómo era la vida antes y qué cambió, incluyendo críticas y debates. En la etapa del voto femenino la aliada es una delegada rubia con peinado de los años cuarenta. Son personajes ilustrativos, no personas reales. Hay que leer todo para poder seguir.
- **Instalable:** funciona como app (PWA) en Android, iPhone y compu, y sin internet una vez instalada. Los archivos `manifest.webmanifest`, `sw.js` e `icons/` lo hacen posible.
- **Autoevaluación:** los carteles y las charlas no tienen reloj. El texto queda a la vista y, para seguir, hay que contestar una pregunta de opción múltiple (si te equivocás, releés y probás de nuevo). Las preguntas están en `QS` y `QN` dentro de `src/juego.html`. Funciona con toque, teclado (flechas, 1/2/3, Enter) y joystick.
- **Potenciadores:** cápsulas voladoras que, al romperlas, sueltan un arma temporal (unos 16 segundos) con un concepto histórico detrás:

  | Potenciador | Arma |
  |---|---|
  | Aguinaldo | Triángulos dorados que pegan el doble |
  | Vacaciones pagas | Sombrillitas lanzadas en arco que atraviesan varios obstáculos |
  | Derecho jubilatorio | Bastones de jubilados que giran y persiguen a los obstáculos |
  | Derecho sanitario | Cruces que atraviesan obstáculos y devuelven 2 corazones |
  | Rayo peronizador | Rayo azul: los obstáculos tocados dejan de atacarte y se pasan de tu lado |

  Para sumar uno nuevo, agregá una entrada en `WEAPONS` y un caso en `fireP()` dentro de `src/juego.html`.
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
manifest.webmanifest, sw.js, icons/   lo que permite instalarlo como app
index.html                 el juego publicado (generado: incluye la marcha)
src/juego.html             código del juego (editá este)
audio/marcha.mp3           fragmento de 30 s que suena al vencer a un jefe
audio/marcha_completa.mp3  original completo (respaldo)
audio/LEEME.txt            cómo cambiar el fragmento
dist/                      versión de un solo archivo con la marcha embebida
tools/embed_audio.py       regenera la versión de dist/
docs/FUENTES.md            fuentes históricas
```

Después de cambiar el juego (`src/juego.html`) o el audio, corré `python3 tools/embed_audio.py`: regenera `index.html` y la copia de `dist/`.

## Aclaraciones

- Los datos históricos son un resumen escolar: conviene contrastarlos con la bibliografía (ver `docs/FUENTES.md`).
- Los aliados son personajes ilustrativos y sus frases son ficticias. Los enemigos representan obstáculos sociales, no personas.
- **Derechos del audio:** la grabación de la Marcha Peronista que está en `audio/` es de terceros. Antes de publicar el repositorio, conviene revisar que su uso en tu proyecto sea compatible con la licencia o los permisos de esa grabación.
- Todavía no tiene licencia de código. Cuando decidas una (por ejemplo MIT), agregá un archivo `LICENSE`.
