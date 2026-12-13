/* =====================================================================
   MÚSICA DEL JUEGO · Peroncito y Evita contra el liberalismo
   Todo lo que suena en el juego está en este archivo. Para cambiar algo,
   editá SOLO este archivo (en GitHub: tocá el lápiz y después "Commit changes").

   - QUITAR un tema:   en su línea cambiá  usar:'si'  por  usar:'no'
   - CAMBIAR un tema:  subí el mp3 nuevo a la carpeta audio/ y poné su
                       nombre en  archivo:'...'  (y si querés, en nombre:'...')
   - CAMBIAR el tema de un nivel: en "porNivel" cambiá el número del tema.
                       Si ponés 0, ese nivel suena con la música arcade.

   Si un tema está en 'no', o su archivo no existe, el juego no se rompe:
   en su lugar suena una música arcade hecha por el propio juego, sin
   derechos de autor. Respetá las comillas ' ' y la coma al final de cada línea.
   ===================================================================== */
var MUSICA={

  /* Versiones de la Marcha Peronista (carpeta audio/marchas/).
     El número de la izquierda es el que se usa abajo, en "porNivel".
     En la opción "Marchas de corrido" suenan todas las que estén en 'si', en este orden. */
  temas:{
    1:  {usar:'si', archivo:'audio/marchas/m01.mp3', nombre:'Hugo del Carril'},
    2:  {usar:'si', archivo:'audio/marchas/m02.mp3', nombre:'Francisco Canaro'},
    3:  {usar:'si', archivo:'audio/marchas/m03.mp3', nombre:'Carnavalito'},
    4:  {usar:'si', archivo:'audio/marchas/m04.mp3', nombre:'Cumbia villera (Nicolás Daniel Báez)'},
    5:  {usar:'si', archivo:'audio/marchas/m05.mp3', nombre:'Heavy metal (Fatigados)'},
    6:  {usar:'si', archivo:'audio/marchas/m06.mp3', nombre:'Milonga'},
    7:  {usar:'si', archivo:'audio/marchas/m07.mp3', nombre:'Vals (anónimo)'},
    8:  {usar:'si', archivo:'audio/marchas/m08.mp3', nombre:'Bossa nova'},
    9:  {usar:'si', archivo:'audio/marchas/m09.mp3', nombre:'Guitarra'},
    10: {usar:'si', archivo:'audio/marchas/m10.mp3', nombre:'Jazz'},
    11: {usar:'si', archivo:'audio/marchas/m11.mp3', nombre:'Tango'},
    12: {usar:'si', archivo:'audio/marchas/m12.mp3', nombre:'Oriental (Néstor Suleiman)'},
    13: {usar:'si', archivo:'audio/marchas/m13.mp3', nombre:'Héctor Maure'},
    15: {usar:'si', archivo:'audio/marchas/m15.mp3', nombre:'Rock'},
    16: {usar:'si', archivo:'audio/marchas/m16.mp3', nombre:'Orquesta y Coro del Teatro Colón'},
    17: {usar:'si', archivo:'audio/marchas/m17.mp3', nombre:'Murga'},
    18: {usar:'si', archivo:'audio/marchas/m18.mp3', nombre:'Oda a Perón (La Batalla de las Galias)'},
    19: {usar:'si', archivo:'audio/marchas/m19.mp3', nombre:'La Descamisada (Eternal Dawn)'},
    /* silencio: segundos en que se callan los efectos mientras suena el comunicado. Si cambiás este tema, borrá ", silencio:41.2" */
    20: {usar:'si', archivo:'audio/marchas/m20.mp3', nombre:'Comunicado AU-308 y Adagio de Albinoni (Hauser)', silencio:41.2},
    21: {usar:'si', archivo:'audio/marchas/m21.mp3', nombre:'El arado (Víctor Jara)'},
  },

  /* Qué tema suena en cada nivel (opción "Una marcha por nivel", la que viene puesta).
     nivel: tema */
  porNivel:{
    1:  18,  // Década Infame y derechos laborales
    2:  6,   // Salario, jubilación y Estado
    3:  19,  // Voto femenino
    4:  7,   // Salud pública
    5:  12,  // Fundación Eva Perón
    6:  13,  // Educación y Constitución de 1949
    7:  3,   // La Constitución de 1949
    8:  8,   // Ferrocarriles
    9:  9,   // Vivienda
    10: 17,  // Turismo social
    11: 10,  // Soberanía
    12: 11,  // Industria
    13: 4,   // Derechos y barrios
    14: 20,  // Luto por Eva Perón
    15: 5,   // Camino al golpe
  },

  /* "Temas de siempre" (otra opción del menú de música): uno por nivel, del 1 al 7.
     Del nivel 8 en adelante, en esta opción suena la música arcade. */
  temasDeSiempre:{
    1: {usar:'si', archivo:'audio/nivel1.mp3'},
    2: {usar:'si', archivo:'audio/nivel2.mp3'},
    3: {usar:'si', archivo:'audio/nivel3.mp3'},
    4: {usar:'si', archivo:'audio/nivel4.mp3'},
    5: {usar:'si', archivo:'audio/nivel5.mp3'},
    6: {usar:'si', archivo:'audio/nivel6.mp3'},
    7: {usar:'si', archivo:'audio/nivel7.mp3'},
  },

  /* Suena al derrotar a un jefe. Si está en 'no', suena una fanfarria arcade. */
  jefe:  {usar:'si', archivo:'audio/marcha.mp3'},

  /* Mensaje grabado de la escena final (16 de junio de 1955). Si está en 'no', no suena. */
  final: {usar:'si', archivo:'audio/final_mensaje.mp3'},
};
