# Peroncito y Evita contra el liberalismo

Juego de historia argentina para el celular y la compu, al estilo de los clásicos de correr y disparar (tipo Contra o Metal Slug). Va del 17 de octubre de 1945 al bombardeo de Plaza de Mayo del 16 de junio de 1955.

- **6 etapas** con una conquista social cada una: Década Infame y derechos laborales, salarios y jubilaciones, voto femenino, salud pública, y universidad gratuita con la Constitución de 1949. Cada etapa es larga (unos 3 a 5 minutos), con su escenario con texturas, sus enemigos, su jefe y un aliado propios.
- **Carteles explicativos:** 5 por etapa. Al llegar, el juego se detiene y explica el contexto histórico para quien no sabe nada del tema. Se pueden desactivar en Opciones. Antes de empezar hay una ficha sobre quién fue Perón y un glosario.
- **Etapa final:** 16 de junio de 1955. No se puede ganar: el personaje muere sí o sí. Tiene sangre y personas caídas en estilo de píxeles, por eso antes aparece un aviso con la opción de saltearlo. Termina con una ficha histórica, un recuadro con los aspectos discutidos del período y tres preguntas para reflexionar.
- **Personajes que hablan:** 3 por etapa, vestidos según la época (peón rural, obrera, ferroviaria, enfermera, estudiante, etc.). Al acercarte te cuentan cómo era la vida antes y qué cambió, incluyendo críticas y debates. En la etapa del voto femenino la aliada es una delegada rubia con peinado de los años cuarenta. Son personajes ilustrativos, no personas reales. Hay que leer todo para poder seguir.
- **Instalable:** funciona como app (PWA) en Android, iPhone y compu, y sin internet una vez instalada. Los archivos `manifest.webmanifest`, `sw.js` e `icons/` lo hacen posible.
- **Autoevaluación:** los carteles y las charlas no tienen reloj. El texto queda a la vista y, para seguir, hay que contestar una pregunta de opción múltiple (si te equivocás, releés y probás de nuevo). Las preguntas están en `QS` y `QN` dentro de `src/juego.html`. Funciona con toque, teclado (flechas, 1/2/3, Enter) y joystick.
- **Armas de base:** se cambian con el botón de arma (o la tecla Q) y cada una sirve para algo distinto. Cada disparo tiene fogonazo, vaina que salta, retroceso e impacto que empuja al enemigo.

  | Arma | Cargador | Cómo se siente |
  |---|---|---|
  | Ametralladora | 30 balas, recarga en 1,7 s | Ráfaga de balas chicas (unas 8 por segundo). Si mantenés apretado, la ráfaga se va abriendo. Buena contra muchos enemigos débiles. |
  | Pistola | 10 balas, recarga en 1 s | Precisa y de largo alcance: cada tiro pega como tres y atraviesa a dos enemigos. Si tocás rápido, tira más rápido. |
  | Escopeta | 7 cartuchos, recarga en 1,6 s | Cada escopetazo larga 5 perdigones y una onda de choque corta que golpea y empuja a todos los que tiene delante. De lejos casi no hace nada. |

  Cuando el cargador se vacía, el arma recarga sola (se ve en la animación de recarga; desde la v258 no aparece ningún cartel). También recarga si dejás de tirar un ratito, o con la tecla R. Las balas que quedan se ven abajo del nombre del arma.

- **Enemigos especiales:** en cada nivel aparecen tres enemigos especiales. No tienen ningún cartel que diga con qué tirarles: cada arma les hace distinto daño y se descubre jugando. La primera vez que aparece cada uno, un aviso cuenta qué hace (sin decir el arma). Primero sale uno de cada, separados, y en los niveles de más adelante salen más.

  | Enemigo | Qué hace | Cómo le pega cada arma |
  |---|---|---|
  | Con escudo de chapa | Camina despacio con un escudo adelante y se da vuelta despacio. | Cualquier arma rompe el escudo: la escopeta enseguida, la pistola en unos tiros y la ametralladora es la que más tarda. Por la espalda le entra todo. Una granada lo rompe de una. |
  | Tirador de lejos | Se queda lejos y retrocede si te acercás. Te tira de lejos cada tanto un tiro común (desde la v251 ya no apunta con una línea roja). Tiene casco. | El casco frena parte del daño: la pistola le pega entero, la escopeta y la ametralladora le sacan menos. Cuando tira, saltá o agachate. |
  | Patota | Un grupo rápido que entra por los dos lados. Cada impacto les saca uno solo y el de adelante tapa a los de atrás. | La ametralladora además los frena con la ráfaga; la escopeta de cerca también sirve. |

- **Jefes por etapas:** primero hay que romper las dos luces rojas. Cuando le queda la mitad de la vida (la rayita en la barra), el jefe se enoja: se mueve más, avisa con un "!" y te embiste, y encadena ataques. Además se cubre con una coraza que hace rebotar los tiros: solo queda al descubierto (brilla en rojo) mientras ataca o embiste, y ahí hay que pegarle.

- **Munición contada:** la ametralladora nunca se queda sin balas. La pistola y la escopeta tienen una reserva (arrancás cada nivel con 20 balas de pistola y 14 cartuchos, además del cargador) y al recargar se descuenta de ahí. Abajo del nombre del arma se ve el cargador y lo que queda en reserva. Las cajas de munición (+10 de pistola y +7 cartuchos) están antes de cada enemigo con escudo y cada tirador, a mitad del nivel y antes del jefe; el escudo y el tirador sueltan otra la mitad de las veces. Si te quedás sin nada en un arma, volvés solo a la ametralladora. Para comparar con balas infinitas, agregá `?municion=libre` al link.

- **Sin potenciadores:** ya no salen cápsulas con armas temporales ni estrellas. Lo único que queda es el **rayo peronizador**: sale una sola vez por nivel, en una cápsula azul a mitad de camino. Durante 5 segundos un rayo azul dispara solo, busca a los obstáculos y los desintegra. Con `?rayo=onda` en el link, en vez del rayo salen ondas expansivas (para comparar); con `?rayo=no` o `?potenciadores=no` no sale ni el rayo. El código de los potenciadores viejos (`WEAPONS`) sigue en `src/juego.html` por si se quieren volver a usar.
- **Recarga animada:** mientras recarga, Peroncito tiene su propia animación para cada arma (6 cuadros, dibujos hechos con Gemini). Con `?recarga=sin` se apaga para comparar.
- **Peroncito sonriente:** las tres armas (ametralladora, pistola y escopeta) usan los dibujos nuevos de Peroncito, siempre sonriendo, guardados al doble de tamaño para que se vean nítidos en pantallas grandes. No hay pose de disparo recto para arriba: hacia arriba usa la diagonal.
- **Evita y peleas sonrientes:** Evita usa dibujos nuevos con las tres armas. En modo PUÑO/PATADA los dos se ven sin arma (caminan, saltan, se agachan y quietos quedan en guardia); Peroncito pega piñas y gancho, Evita rodillazo, patada y patada alta, y en el aire patada voladora.
- **Golpes que se sienten (v248):** con cada impacto el enemigo se pone blanco y retrocede un poquito, y al morir se desvanece como antes (desde la v250 ya no sale volando ni tiembla: no quedaba bien con los dibujos actuales). Con los escopetazos, las piñas y las patadas la pantalla se frena un instante y tiembla. Para comparar sin esto, agregá `&impacto=no` al link.
- **Pelea de cerca y barrida (v250):** si un enemigo se te pega, Peroncito le pega una piña y Evita una patada solas, sin gastar balas; el que la recibe retrocede y queda quieto y mareado un ratito (con estrellitas) sin lastimar. Con abajo + saltar hacés una barrida: te deslizás por el piso, no te pegan mientras dura y dejás mareados a los que agarrás (a los jefes no). Para comparar: `&cerca=no` saca la piña automática y `&barrida=no` saca la barrida.
- **Filtros de imagen (v254, v255):** en Opciones, «Filtro de imagen»: *Sin filtro*, *Tele vieja (CRT)* (rayas de televisor, bordes curvos, más brillo y un parpadeo leve), *Antiguo* (sepia con grano y rayas, como un noticiero de cine) y *Sepia* (tonos de foto vieja, limpio). No cambian los dibujos: son capas de CSS sobre el lienzo. La elección queda guardada en el dispositivo. Para probar sin tocar Opciones: `&filtro=crt`, `&filtro=antiguo`, `&filtro=sepia` o `&filtro=no` (no se guarda). El pixelado de la v254 se sacó en la v255 (en el celu parecía de baja calidad).
- **Niveles 5 a 15 rehechos (v264):** cada nivel del 5 al 15 se arma solo con sus imágenes nuevas (8 por nivel, el 12 con 5), en una tira continua unida por la vereda, con piezas de 600 px de alto que se preparan al bajar, como en los niveles 1 a 4; ya no usan ningún fondo de antes. Los niveles miden entre 5460 (el 12) y 8009. Las puertas de las salas se movieron sobre una entrada del dibujo nuevo (escuela, Fundación, Congreso, estación, conventillo, hotel, usina, taller, olla popular, CGT y radio) y el segundo tramo del nivel 7 ahora se llama «El Congreso». Armado con `tools/empalmar_nivel_nuevo.py` y `tools/orden_nivelN_v264.json`.
- **Niveles 3 y 4 rehechos (v263):** el nivel 3 (voto femenino) y el nivel 4 (salud pública) se arman solo con las 8 imágenes nuevas de cada uno; ya no usan ningún fondo de antes. Las imágenes no se repiten entre sí (cada una es una escena aparte) y se unen por la vereda. Piezas de 600 px de alto (2,8 MB el nivel 3 y 2,3 MB el nivel 4) que se preparan al bajar, como en los niveles 1 y 2. El nivel 3 mide 7730 y el 4 mide 7330. La puerta del cuarto de voto queda sobre la entrada del local de votación y la del hospital sobre la puerta del policlínico. Armado con `tools/empalmar_nivel_nuevo.py` y `tools/orden_nivel3_v263.json` / `tools/orden_nivel4_v263.json`. Incluye la v262 (puerta del sindicato) y un solo Rastrojero por nivel.
- **Puerta del sindicato en su lugar (v262):** en el nivel 1 nuevo la puerta del sindicato (la segunda sala del nivel, que se abre después del segundo cartel) va sobre la fábrica de ladrillo y no en el paso a nivel, y las puertas ya abiertas quedan firmes, sin verse medio transparentes.
- **Menos tirones en el celu (v260):** cada imagen de fondo de los niveles nuevos se prepara (se decodifica y se le calcula el recorte del cielo) apenas baja, de a una y con pausas, y no recién cuando aparece en pantalla, que trababa el juego un instante en cada imagen. En celus y tablets, además, las nubes de atrás se rearman cada dos cuadros, el fondo se dibuja con suavizado común y el lienzo de los niveles nuevos no pasa de 3 veces el tamaño base.
- **Nivel 2 rehecho (v261):** el nivel 2 se arma solo con las 9 imágenes nuevas (edificios públicos, viviendas, fábricas, la plaza, el taller y el barrio), en una tira continua; ya no usa ningún fondo de antes ni hace falta `?nivel2=nuevo`. Cada imagen repetía el final de la anterior y se corta donde empieza lo repetido. Las piezas miden 600 px de alto (unos 2,6 MB en total) y se preparan al bajar, como las del nivel 1 desde la v260. El nivel mide 8500. Arranca con el cartel de la Caja de Jubilaciones y desde la cuarta imagen pasa al de la fábrica. Armado con `tools/empalmar_nivel_nuevo.py` y `tools/orden_nivel2_v261.json`.
- **Nivel 1 con las 8 imágenes de 300 ppp (v265):** conventillos, puerto y ferrocarril, fábricas, barrio obrero, avenida con tranvía, centro, Plaza de Mayo y Casa Rosada. Cinco empalmes tienen un tramo idéntico en las dos imágenes (se unen sin corte) y dos (4→5 y 6→7) venían dibujados en espejo, así que se recorta lo repetido. El nivel mide 7401. La puerta del cuarto oscuro va en 796 y la del sindicato en 3470, sobre puertas del dibujo. Armado con `tools/empalmar_nivel_nuevo.py` y `tools/orden_nivel1_v265.json`.
- **Nivel 2 con las imágenes de 300 ppp (v266):** fábrica de ladrillo, parque con colectivo, vagones, talleres, conventillos, fábrica textil, casonas y casas de chapa (se usan las imágenes 2 a 10; la 1 es una vista en perspectiva y no sirve de fondo). Son escenas separadas que se unen por la vereda. El nivel mide 8500; la puerta del frigorífico va en 1055 sobre el portón metálico del dibujo.
- **Nivel 4 (Salud pública) con las 10 imágenes de 300 ppp (v267):** casas de barrio, taller, estación, ambulancia, clínica, farmacia, hospital y fábrica. Cada imagen repite el árbol y el farol de la punta, y se une cortando por el farol. El nivel mide 8430; la puerta del hospital va en 6030 sobre la puerta del edificio principal.
- **Nivel 1 fusionado (v268):** Berisso (frigorífico, parque, vías, talleres, conventillos, fábrica textil; 9 imágenes) y después la ciudad (conventillos, puerto, fábricas, barrio obrero, centro y Plaza de Mayo; 8 imágenes). Mide 16322. El cartel 1 (cambio de fase) va en 8700, justo antes de la ciudad; la puerta del cuarto oscuro en 974 y la del sindicato en 12392. El nivel 2 volvió a su fondo anterior (v264) hasta que haya imágenes nuevas.
- **Nivel 3 (Voto femenino) con las 10 imágenes de 300 ppp (v269):** casas de barrio, la escuela con el mástil, el correo, la calle con tranvía y cafés, el teatro, el cartel "Voto femenino - Ley 13.010" y la Prensa Cívica. Siete empalmes repiten un tramo idéntico (se unen sin corte) y tres son cambios de escena unidos por la vereda. Mide 8719; la puerta del cuarto de voto va en 2905, sobre la puerta de la escuela.
- **Nivel 2 (Salario, jubilación y Estado) con las 10 imágenes de 300 ppp (v270):** Secretaría de Trabajo, fábrica textil, casas de chapa, oficina de pagos, puente, fábrica de ladrillo, plaza con acto, Caja de Jubilaciones y almacén. Nueve empalmes se unen por el poste y el farol repetidos en las puntas; uno (5→6) es un cambio de escena. Mide 8914; la puerta del frigorífico va en 5144 sobre el portón de madera de la fábrica de ladrillo. La zona "La Caja de Jubilaciones" empieza en la imagen 9.
- **Nivel 4 (Tren sanitario / Salud pública) con las 10 imágenes nuevas de 300 ppp (v271):** estación y tren sanitario, vacunación, campaña contra el paludismo y el chagas, hogar escuela, plaza, hospital regional e instituto de higiene. Reemplaza el fondo anterior (v267). Cada imagen se une a la siguiente cortando por el poste de luz, que se repite en las puntas. Mide 7941; la puerta del hospital va en 6398 sobre la puerta del edificio principal. La zona "El policlínico" empieza en el hogar escuela (imagen 7).
- **Nivel 1 rehecho (v259):** el nivel 1 se arma solo con las 8 imágenes nuevas (calle de Buenos Aires, conventillo, suburbios con la pulpería, galpones, fábricas y el paso a nivel), en una tira continua; ya no usa ningún fondo de antes ni hace falta `?nivel1=nuevo`. Donde dos imágenes repetían lo mismo (el conventillo, el galpón con tanques) se cortan para que no aparezca dos veces, y a todas se les saca el borde claro de papel. Se ve casi toda la altura de cada imagen, así que el nivel mide 7020 en vez de 11300. Armado con `tools/empalmar_nivel_nuevo.py` y `tools/orden_nivel1_v259.json`. El nivel 2 nuevo sigue de prueba con `?nivel2=nuevo`.
- **Sin puntos ni combos (v258):** el juego es un recorrido histórico, así que se sacaron el contador de PUNTOS, los combos (el contador y el aviso «¡COMBO x2!») y el cartel «RECARGANDO» que salía arriba del personaje. La recarga se sigue viendo en la animación. Los puntos no daban vidas ni desbloqueaban nada, así que no cambia nada más.
- **Cápsula del rayo peronizador alcanzable (v257):** antes la cápsula azul quedaba pegada a la pantalla, a la altura del techo, y avanzaba con vos sin que el tiro derecho la tocara. Ahora entra, frena y queda quieta en su lugar, baja a la altura del tiro derecho y también se rompe si la tocás.
- **Capas con profundidad y partículas (v256):** el escenario ya no es una sola pintura plana. Por detrás de los edificios pasan nubes lentas (el juego recorta solo el cielo de cada pintura, sin redibujar nada), y por delante, en el borde de abajo, pasan desenfocados y más rápido pasto, yuyos, flores, piedras o chatarra según el nivel. Partículas: polvo al correr, saltar, caer y barrerse; chispas y humo al disparar (la escopeta larga una nube); chispitas en cada impacto; polvo cuando cae un enemigo y humo grande con los jefes y las granadas (sin sangre). Además, cada nivel tiene su ambiente: papelitos (voto femenino y barrios), hojas, pelusas, polvo, hollín, vapor del puerto, lluvia en el luto y hojas de diario en el camino al golpe. Para comparar: `&capas=no` y `&particulas=no`. De prueba, `&altos=si` suma postes, faroles y árboles altos que pasan por delante.
- **Dos jugadores en la misma pantalla (v253):** en Opciones, «2 jugadores · misma pantalla». Cada uno tiene su cartel arriba (vidas, arma y balas) y una etiqueta J1 / J2 sobre la cabeza. Jugador 1: flechas, dispara con M, punto, Ctrl o Shift derechos, cambia de arma con L, recarga con K y cambia arma/golpe con N. Jugador 2: A D W S, dispara con F, G, C o Shift izquierdo, cambia de arma con Q, recarga con R y cambia arma/golpe con V. Agachado + saltar hace la barrida para los dos. Con joystick de Xbox (cada joystick maneja a un jugador): A salta, B barrida, X o gatillos disparan, Y arma/golpe, LB cambia de arma, RB recarga, Menú pausa; en los menús la cruceta elige, A aprieta y B vuelve. La palanca hacia arriba ya no salta: apunta hacia arriba. Si uno cae, a los 8 segundos vuelve al lado de su compañero con la mitad de los corazones; la etapa se pierde solo si caen los dos a la vez.
- **3 protagonistas:** Descamisado, Obrera y Peón rural.
- **Música:** cada nivel tiene su versión de la Marcha Peronista y al derrotar a un jefe suena la marcha. Toda la música se elige en un solo archivo, `musica.js` (ver abajo). Si falta un tema, suena una melodía arcade hecha por el propio juego, sin derechos de autor.
- **Opciones:** vida infinita (viene activada), dificultad, disparo automático, controles en pantalla (mostrar, ocultar, transparencia y tamaño), volumen de música y efectos.
- Es un único `index.html`, sin dependencias, sin servidores y sin costo.

## Cambiar o quitar la música (por ejemplo, si alguien reclama un tema)

Toda la música está en un solo archivo: **`musica.js`**, en la raíz del repositorio. No hace falta tocar nada más.

1. En GitHub, abrí `musica.js` y tocá el lápiz (*Edit this file*).
2. Hacé el cambio:
   - **Quitar un tema:** en su línea, cambiá `usar:'si'` por `usar:'no'`.
   - **Cambiar un tema por otro:** subí el mp3 nuevo a la carpeta `audio/marchas/` (*Add file > Upload files*) y en la línea del tema poné su nombre en `archivo:'...'`.
   - **Cambiar qué tema suena en un nivel:** en la parte `porNivel`, cambiá el número del tema. Con `0`, ese nivel suena con la música arcade.
3. Tocá *Commit changes*. En un par de minutos el juego publicado ya suena distinto.

Si un tema queda en `'no'`, o su archivo no está, el nivel no se rompe: suena la música arcade del juego en su lugar. Por eso, si el reclamo pide sacar el archivo, también podés borrar el mp3 de la carpeta `audio/` y listo. Ojo: el archivo borrado queda en el historial de GitHub; si el reclamo pide sacarlo también de ahí, hay que limpiar el historial.

Respetá las comillas `' '` y la coma del final de cada línea. En `musica.js` también están la marcha del jefe (`jefe`), el mensaje del final (`final`) y los "temas de siempre".

## Nivel 1 nuevo (de prueba)

Hay una versión aparte del nivel 1 con 8 fondos nuevos empalmados en una sola calle continua, sin cortes a negro entre tramos. El nivel 1 de siempre no cambia: el nuevo se ve solo si la dirección lleva `nivel1=nuevo`, por ejemplo `.../?nivel1=nuevo` o `.../?corrido=1&nivel1=nuevo`.

- Los fondos están en `fondos/nivel1-nuevo/` (10 piezas de una misma tira: la 3 y la 5 originales se reemplazaron por dos imágenes redibujadas cada una).
- Para usar otras imágenes u otro orden, poné un `orden.json` en la carpeta de entrada con `names` (archivos en orden) y `walk` (altura de la vereda de cada una, como fracción del alto).
- Un solo juego de fondos para todos los aparatos (celu, notebook, tele), armado con las imágenes agrandadas con Upscayl, a resolución completa (hasta 1440 px de alto, lo máximo que dibuja el lienzo).
- Comando usado: `python3 tools/empalmar_nivel1_nuevo.py CARPETA_AGRANDADAS CARPETA_SALIDA 90 4` (el 4 tope 1440 px de alto).
- Se arman con `python3 tools/empalmar_nivel1_nuevo.py CARPETA_CON_1_A_8 CARPETA_SALIDA`: deja todas las imágenes a la misma altura, pone la vereda a la altura del piso del juego y funde las uniones.
- Si gusta, se puede dejar como nivel 1 de siempre; si no, alcanza con no usar el parámetro (o borrar la carpeta).


## Nivel 2 nuevo (de prueba)

Versión aparte del nivel 2 con fondos nuevos (fábrica textil, calle de fábricas, Caja de Jubilaciones y plaza) en una sola tira continua. Se ve con `nivel2=nuevo` en la dirección, y también al llegar al nivel 2 jugando con `nivel1=nuevo`. Sin eso, el nivel 2 de siempre no cambia.

- Los fondos están en `fondos/nivel2-nuevo/` (4 piezas, 1,9 MB). Desde la v235 usa las 4 imágenes que eligió Ezequiel, en este orden: 1 (fábrica La Unión con la Caja de previsión), 2 (calle de fábricas), 3 (Caja de Jubilaciones) y 4 (plaza). El patio con la camioneta y los telares se sacaron. Para que se vean del mismo tamaño que en la v234, el nivel 2 nuevo mide 6986 en vez de 9900.
- Se arman con `python3 tools/empalmar_nivel_nuevo.py CARPETA CARPETA_SALIDA 88 4`; la carpeta lleva un `orden.json` con el orden, la línea de vereda de cada imagen (`walk`), su tamaño relativo (`esc`: la 1 y la 3 van más chicas para que entren los carteles), el largo del nivel (`len`) y el nombre de las piezas (`pref`: `n2_`).
- Usado: `{"names":["1.jpg","2.jpg","3.jpg","4.jpg"],"walk":[0.865,0.875,0.862,0.895],"esc":[0.63,1,0.63,1],"len":6986,"pref":"n2_"}`.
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
musica.js                  qué tema suena en cada nivel (editá este para cambiar la música)
index.html                 el juego publicado (copia de src/juego.html)
src/juego.html             código del juego (editá este)
audio/marchas/             versiones de la Marcha Peronista, una por nivel
audio/marcha.mp3           fragmento de 30 s que suena al vencer a un jefe
audio/marcha_completa.mp3  original completo (respaldo)
audio/LEEME.txt            cómo cambiar el fragmento
dist/                      versión de un solo archivo (lleva adentro musica.js, la marcha del jefe y los fondos)
fondos/niveles/            fondos de cada nivel: se bajan recién al jugar ese nivel (y el siguiente mientras se juega)
tools/sacar_fondos.py      saca a fondos/niveles/ los fondos grandes que estén dentro de src/juego.html
tools/embed_audio.py       regenera index.html y la versión de dist/
fondos/nivel1-nuevo/       fondos del nivel 1 nuevo (se activa con ?nivel1=nuevo)
tools/empalmar_nivel1_nuevo.py  arma esos fondos a partir de las 8 imágenes
fondos/nivel2-nuevo/       fondos del nivel 2 nuevo
fondos/nivel3-nuevo/       fondos del nivel 3 nuevo
fondos/nivel4-nuevo/       fondos del nivel 4 nuevo
tools/empalmar_nivel_nuevo.py   arma los fondos de un nivel nuevo a partir de un orden.json
docs/FUENTES.md            fuentes históricas
```

Después de cambiar el juego (`src/juego.html`), corré `python3 tools/embed_audio.py`: regenera `index.html` y la copia de `dist/`. Para cambiar la música alcanza con editar `musica.js`; el script solo hace falta para actualizar la copia de `dist/`.

## Autoría y licencia

© 2026 Ezequiel Facundo Pollero. **Todos los derechos reservados.** Se puede jugar, compartir el link y usar en el aula; no se puede copiar, modificar, revender ni usar para entrenar IA sin autorización. Ver `LICENSE` y `AUTORIA.md`.

☕ Si te gustó el juego, podés invitarme un cafecito: https://cafecito.app/ezequielpollero

## Aclaraciones

- Los datos históricos son un resumen escolar: conviene contrastarlos con la bibliografía (ver `docs/FUENTES.md`).
- Los aliados son personajes ilustrativos y sus frases son ficticias. Los enemigos representan obstáculos sociales, no personas.
- **Derechos del audio:** las grabaciones de la Marcha Peronista que están en `audio/` son de terceros. Antes de publicar con donaciones o publicidad, conviene revisar sus permisos (por ejemplo, con una consulta en SADAIC). Si hay un reclamo, se cambian o se quitan desde `musica.js` (ver arriba).
- Todavía no tiene licencia de código. Cuando decidas una (por ejemplo MIT), agregá un archivo `LICENSE`.
- **Nivel 5 (Fundación Eva Perón y Decálogo de la Ancianidad) con las 10 imágenes de 300 ppp (v272):** mural del Decálogo, plaza, Hogar de Ancianos, asistencia médica, glorieta, patio con mástil, torneo de bochas, Ayuda Social Directa, camión de la Fundación y almacén con colectivo. Los empalmes se cortan de poste a poste. Mide 8589; la puerta de la FUNDACIÓN va en 6574 sobre el portón de Ayuda Social Directa. La zona "La Fundación en el barrio" empieza en la imagen 8.
- **Nivel 6 (Educación y Constitución de 1949) con las 10 imágenes de 300 ppp (v273):** comedor escolar, calle de barrio, escuela con arco, escuela pública, escuela técnica, calle con colectivo, plaza universitaria, Universidad gratuita, Universidad Obrera Nacional y Facultad-Biblioteca. Los empalmes se cortan de poste a poste. Mide 6625; la puerta de la ESCUELA va en 1787 sobre el arco de la escuela de la imagen 3. La zona "La universidad gratuita" empieza en la imagen 6.
- **Mitad de enemigos por nivel (v274):** los niveles largos tenían demasiados enemigos. Ahora hay uno cada 210 a 340 px y sin extras, así se puede avanzar sin vida infinita.
- **Nivel 7 (Constitución de 1949 y función social de la propiedad) con las 10 imágenes de 300 ppp (v275):** latifundio, chacra y almacén, estancia, cosecha y esquila, reunión de arrendatarios, calle con tranvía, plaza frente al Congreso, escalinata, mural de la Constitución y entrada de la Convención. Los empalmes se cortan de poste a poste. Mide 8308; la puerta de la CONVENCIÓN va en 7842. La zona "El Congreso" empieza en la imagen 6.
- **Nivel 8 (Ferrocarriles nacionalizados) con las 10 imágenes de 300 ppp (v276):** paso a nivel, estación de pueblo, estación de ciudad, andén, acto de nacionalización, portón de talleres, reparación, fragua y tornería, barrio ferroviario y locomotora saliendo. Los empalmes se cortan de poste a poste. Mide 6624; la puerta de la ESTACIÓN va en 1330 sobre la puerta de la estación de pueblo. La zona "Los talleres ferroviarios" empieza en la imagen 6.
- **Nivel 9 (Vivienda propia y Plan Quinquenal) con las 10 imágenes de 300 ppp (v277):** el orden cuenta la historia: desalojo, conventillo con arco, patio del conventillo, obra de casas, obras, monoblocks, barrio con cartel de Plan de vivienda, mudanza, barrio con mudanza y casa propia. Los empalmes se cortan de poste a poste. Mide 6450; la puerta del CONVENTILLO va en 1136 sobre el arco. Zonas nuevas: "El conventillo" y "La casa propia".
- **Nivel 10 (Turismo social y vacaciones pagas) con las 10 imágenes de 300 ppp (v278):** costanera, hotel frente al mar, hotel exclusivo, playa, entrada de la unidad turística, hoteles de turismo social, colonia con pileta, hotel de sierra y ómnibus. Los empalmes se cortan de poste a poste. Mide 6582; la puerta del HOTEL va en 1756 sobre el hotel de lujo. La zona "La colonia de vacaciones" empieza en la entrada de la unidad turística.
- **Nivel 11 (Soberanía económica y nacionalizaciones) con las 10 imágenes de 300 ppp (v279):** Flota Mercante, muelle, depósito del puerto, almacén con colectivo, Banco Central, calle con teléfono público, usina eléctrica, central telefónica, Teléfonos del Estado y acto Servicios argentinos. Los empalmes se cortan de poste a poste. Mide 6278; la puerta de la CENTRAL va en 4481 sobre la central telefónica. La zona "El Banco Central" empieza en el Banco Central.
- **Nivel 12 (Industria nacional e IAME) con las 10 imágenes de 300 ppp (v280):** arco Industria argentina, fábrica nacional, taller, taller ferroviario, línea de camionetas, entrada de la IAME, Justicialista Sport, hangar del Pulqui, hangar 2 y Rastrojeros con avión despegando. Los empalmes se cortan de poste a poste. Mide 6480; la puerta del TALLER va en 1739. Zona nueva: "La IAME en Córdoba" empieza en la entrada de la IAME.
- v281: carteles que ya no se espejan (jefes y enemigos con texto), escudo del jefe nuevo (burbuja) y puntos débiles sin cruces, rayo horizontal, rayo peronista casi sin cajas, apuntado arriba consistente, sin topadoras en nivel 9, sin ataque de rejas en jefe 3, salto y arranque de música sin ruidos.
- v282: nivel 13 (Derechos del trabajador) con fondos nuevos: el barrio y la sede sindical, termina en el COMEDOR.
- v283: nivel 14 (el luto por Eva, 1952) con fondos nuevos: primero los barrios en luto (con el salón de duelo) y despues la ciudad bajo la lluvia (Callao, cortejo, Congreso, CGT y cementerio).
- v318: junta el puntaje, Continuar y ranking (v314, armado como v316) con los carteles de *Fratelli tutti* (v315 y v317).
- v317: el cartel del papa Francisco ya no dice «Magníficas Humanistas»: dice «Fratelli tutti» (cartel, aviso de llegada y artbook).
- v316: junta la v314 (puntaje, Continuar y ranking) con la v315 (15 enseñanzas de *Fratelli tutti*).
- v315: las Magníficas Humanistas traen 15 enseñanzas de la encíclica *Fratelli tutti* del papa Francisco (2020), una por nivel en orden («1 de 15» … «15 de 15»), en vez de las 30 reflexiones anteriores. El artbook ahora dice 15.
- v314: puntaje por etapa, partida guardada (Continuar) y ranking online (Firebase, hay que completar RANK_URL).
- v313: botón Artbook en la portada y se quita el link al PDF del juego.
- v312: Artbook dentro del juego (Opciones → Artbook), carpeta `artbook/` con la versión web y el PDF, y página nueva de las Magníficas Humanistas.
- v311: papa Francisco con dibujo nuevo (acuarela) y sonido de coro al entrar.
- v310: las Magníficas Humanistas (papa Francisco del futuro): una vez por nivel, evapora a los enemigos, se queda 15 s y entra con sonido de santidad.
- v309: vuelve el papa Francisco del futuro con sus enseñanzas humanistas.
- v308: joystick táctil flotante (aparece donde tocás en la mitad izquierda; se puede desactivar en Opciones).
- v307: aviso visible en la portada sobre carteles (casilla para jugar con o sin carteles).
- v306: Opciones: configuración de botones del joystick (saltar, disparar, cambiar de arma, golpear) y botón Restaurar.
- v305: joystick genérico: el botón B también cambia de arma (ya no salta).
- v304: joystick: el botón B cambia de arma (el tobogán pasa a abajo + A).
- v303: contador de visitas (GoatCounter, gratis y sin cookies).
- v302: botón de Cafecito en la portada, README y FUNDING.yml.
- v301: aviso de autoría y licencia (LICENSE, AUTORIA.md, metadatos y pie de portada).
- v300: nivel 12: dos fondos nuevos (panorama industrial y museo/hangar con decoración patria) entre las fábricas y la zona IAME; el nivel es más largo.
- v299: el rayo peronizador vuelve a eliminar a los enemigos que toca.
- v298: el rayo vuelve a desintegrar enemigos (alcanza desde los ojos hasta los pies); fantasma del futuro mira hacia el héroe en la pregunta.
- v297: puertas de los niveles 7 y 13 a mitad de nivel (no pegadas al jefe); carteles y jefes (b8–b13, gente con cartel) sin espejar; rayo sale de los ojos; piñas de Peroncito con la cara sonriente; arreglado el corte del colectivo (nivel 11); nombre del jefe siempre dentro de pantalla; fantasma del futuro mira al héroe.
- v296: el rayo peronizador ya no deja resplandor azul sobre los personajes ni quemado: los enemigos que toca desaparecen y el juego no se traba; el cartel "NO VOTAN" ya no sale al reves; el jefe de la etapa 3 (la puerta) mira hacia el jugador con el cartel derecho; el nombre del jefe queda siempre a la vista.
- v295: quedan dos personajes (Peroncito civil y Evita de gala); se saca Evita obrera del selector.
- v294: el escudo justicialista reemplaza al Sol de Mayo en la portada.
- v293: portada ilustrada, emblema del Sol de Mayo y textura de papel de Gemini en la portada y las fichas.
- v292: estetica premium en la portada, las opciones y las fichas (papel, filete dorado, bordo, interruptores, portada con foto grande y secciones plegables).
- v291: en la escena final las vainas de las balas caen al piso (antes quedaban suspendidas en el aire).
- v290: al apuntar recto arriba el personaje inclina el torso hasta quedar vertical (la animacion coincide con las balas, que salen rectas arriba).
- v289: nuevo fondo para la escena final del bombardeo (Plaza de Mayo, 16 de junio de 1955).
- v288: nivel 15 (bombardeo de Plaza de Mayo) rehecho con 10 fondos nuevos: camino al golpe y el bombardeo del 16 de junio.
- v287: cuervos y pintor del nivel 14 giran bien; el cartel 'Viva el cancer' se mantiene legible al girar; Evita caminando y disparando ya no se corta en la cintura.
- v286: filtro de imagen solo sobre el juego (HUD, carteles y preguntas siempre a color); el rayo suelta casi 0 cajas; apuntar arriba es vertical (arriba + costado = diagonal); jefes 20% mas chicos en los recuadros.
- v285: un solo Peroncito (el sonriente) en disparo y piñas; se saca el Perón militar de cara enojada del selector.
- v284: al perder aparece el boton 'Continuar donde caiste' (continues infinitos, reaparece donde perdiste con vida completa y sin enemigos en pantalla) y 'Empezar la etapa de nuevo'.
