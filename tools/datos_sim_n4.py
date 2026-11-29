# -*- coding: utf-8 -*-
"""Examen de prueba de 15 preguntas de la Lección 8.2 del Nivel 4 (textos y personajes inventados para la lección)."""
TEXTOS = [
 "<div class=\"sim-texto\" id=\"sim-a\"><h3>Texto 1 · Memorando</h3><p class=\"cab\">PARA: Todo el personal de la Clínica Comunitaria del Sur<br>DE: Marta Ibáñez, gerente de operaciones<br>FECHA: 2 de marzo<br>ASUNTO: Nuevo sistema de citas en línea</p><p><span class=\"np\" aria-hidden=\"true\">1</span>A partir del 1 de abril, los pacientes podrán pedir sus citas en línea, a través del portal de la clínica. El sistema telefónico seguirá funcionando, pero esperamos que la mitad de las citas se pidan en línea antes de fin de año.</p><p><span class=\"np\" aria-hidden=\"true\">2</span>El cambio responde a un problema que todos conocemos: el año pasado, el tiempo medio de espera al teléfono fue de 14 minutos, y uno de cada cinco pacientes colgó antes de ser atendido. En la prueba piloto de enero, en la que participaron 300 pacientes, el 85&nbsp;% pidió su cita en línea en menos de cinco minutos.</p><p><span class=\"np\" aria-hidden=\"true\">3</span>El nuevo sistema no reemplaza al personal de recepción. Al contrario: con menos llamadas, la recepción podrá dedicar más tiempo a los pacientes que necesitan ayuda, en especial a las personas mayores y a quienes no tienen internet.</p><p><span class=\"np\" aria-hidden=\"true\">4</span>Todo el personal de recepción deberá asistir a una capacitación de tres horas el 20 o el 27 de marzo. Inscríbanse con su supervisor antes del 15 de marzo. Quienes no puedan asistir en esas fechas deben comunicarlo por escrito.</p></div>",
 "<div class=\"sim-texto\" id=\"sim-b\"><h3>Texto 2 · «El reloj de la estación» (relato)</h3><p><span class=\"np\" aria-hidden=\"true\">1</span>Don Aurelio llegaba a la estación a las seis menos cuarto, aunque el primer tren no salía hasta las seis y veinte. Se sentaba en el mismo banco, el tercero desde la puerta, y abría el periódico sin leerlo.</p><p><span class=\"np\" aria-hidden=\"true\">2</span>—¿Otra vez esperando a alguien, don Aurelio? —le preguntaba cada mañana Lucía, la muchacha del quiosco.</p><p><span class=\"np\" aria-hidden=\"true\">3</span>—Esperando no —contestaba él—. Acompañando.</p><p><span class=\"np\" aria-hidden=\"true\">4</span>Lucía tardó un año en entender la respuesta. Fue el día en que don Aurelio no apareció y ella, al mirar el banco vacío, sintió que la estación entera se había quedado sin reloj. Entonces comprendió que los trabajadores del turno de madrugada, que pasaban de prisa con los ojos hinchados de sueño, buscaban sin saberlo aquella figura inmóvil del tercer banco: mientras él estuviera allí, todo estaba en su sitio.</p><p><span class=\"np\" aria-hidden=\"true\">5</span>A la mañana siguiente, don Aurelio volvió con una bufanda nueva y una tos que se le quedaba en el pecho. Lucía le llevó un café sin que él lo pidiera. Él lo aceptó como quien acepta una medalla.</p></div>"
]
SIM = [
 {
  "x": 0,
  "t": "¿Cuál es el propósito principal del memorando?",
  "o": [
   "Informar al personal de un cambio y de lo que debe hacer",
   "Convencer a los pacientes de que usen más internet",
   "Quejarse del mal servicio telefónico de la clínica",
   "Anunciar que se reducirá el personal de recepción"
  ],
  "e": "Anuncia el sistema (párr. 1) y las tareas del personal (párr. 4)."
 },
 {
  "x": 0,
  "t": "¿Qué evidencia usa la autora para justificar el cambio?",
  "o": [
   "La espera media de 14 minutos y que uno de cada cinco colgaba",
   "Que la capacitación del personal dura solo tres horas",
   "Que el sistema telefónico seguirá funcionando igual",
   "Que la clínica tiene un portal en internet desde abril"
  ],
  "e": "Párrafo 2: el problema que justifica el cambio."
 },
 {
  "x": 0,
  "t": "¿Por qué incluye la autora el párrafo 3?",
  "o": [
   "Para responder a la preocupación de que el sistema sustituya al personal",
   "Para anunciar que la clínica contratará más recepcionistas",
   "Para explicar paso a paso cómo funciona el portal en línea",
   "Para pedir al personal que se inscriba en la capacitación"
  ],
  "e": "«No reemplaza al personal de recepción»: anticipa una objeción."
 },
 {
  "x": 0,
  "t": "En el párrafo 2, ¿qué significa «responde a»?",
  "o": [
   "Es una reacción a",
   "Contesta una pregunta de",
   "Está en contra de",
   "Se parece mucho a"
  ],
  "e": "El cambio se hace por causa del problema."
 },
 {
  "x": 0,
  "t": "¿Qué deben hacer quienes no puedan ir a la capacitación?",
  "o": [
   "Comunicarlo por escrito",
   "Llamar a la gerente",
   "Ir el 1 de abril",
   "Pedir una cita en línea"
  ],
  "e": "Última oración del párrafo 4."
 },
 {
  "x": 0,
  "t": "¿Qué afirmación NO se apoya en el memorando?",
  "o": [
   "El sistema telefónico desaparecerá el 1 de abril",
   "Hubo una prueba piloto con pacientes en enero",
   "La capacitación del personal dura tres horas",
   "La recepción ayudará a las personas mayores"
  ],
  "e": "El texto dice que el sistema telefónico «seguirá funcionando»."
 },
 {
  "x": 0,
  "t": "¿Cuántos pacientes de la prueba piloto pidieron su cita en línea en menos de cinco minutos?",
  "o": [
   "Unos 255",
   "Unos 85",
   "Unos 300",
   "Unos 45"
  ],
  "e": "85&nbsp;% de 300 = 255."
 },
 {
  "x": 0,
  "t": "¿Cómo describiría el tono del memorando?",
  "o": [
   "Informativo y tranquilizador",
   "Irónico y burlón con el personal",
   "Alarmado y muy urgente",
   "Nostálgico y algo triste"
  ],
  "e": "Informa con datos y tranquiliza al personal (párr. 3)."
 },
 {
  "x": 1,
  "t": "¿Qué quiere decir don Aurelio con «Esperando no. Acompañando»?",
  "o": [
   "Que su presencia hace compañía a quienes pasan por la estación",
   "Que espera todos los días a un familiar que vuelve en tren",
   "Que trabaja en la estación y acompaña a los viajeros al tren",
   "Que acompaña a Lucía mientras ella atiende el quiosco"
  ],
  "e": "El párrafo 4 lo explica: los trabajadores buscaban su figura."
 },
 {
  "x": 1,
  "t": "¿Qué significa que «la estación entera se había quedado sin reloj»?",
  "o": [
   "Que faltaba algo que daba orden y regularidad a la mañana",
   "Que el reloj de la estación se había roto aquel día",
   "Que los trenes salieron tarde por culpa de un reloj",
   "Que Lucía había llegado tarde a abrir el quiosco"
  ],
  "e": "Don Aurelio era como un reloj: siempre a la misma hora y en el mismo sitio."
 },
 {
  "x": 1,
  "t": "¿Cómo cambia Lucía a lo largo del relato?",
  "o": [
   "Pasa de no entender a don Aurelio a valorar su presencia",
   "Pasa de admirar a don Aurelio a sentirse molesta con él",
   "Pasa de trabajar en el quiosco a viajar en el tren",
   "No cambia: siempre piensa lo mismo de don Aurelio"
  ],
  "e": "Al principio pregunta con curiosidad; al final le lleva un café."
 },
 {
  "x": 1,
  "t": "¿A qué hora salía el primer tren?",
  "o": [
   "A las seis y veinte",
   "A las seis menos cuarto",
   "A las seis en punto",
   "A las cinco y veinte"
  ],
  "e": "Párrafo 1. Las seis menos cuarto es la hora a la que llega don Aurelio (dato mal usado)."
 },
 {
  "x": 1,
  "t": "¿Qué sugiere la comparación «como quien acepta una medalla»?",
  "o": [
   "Que el café es para él un reconocimiento que lo honra",
   "Que no le gusta el café, pero lo acepta por educación",
   "Que Lucía le cobra el café como si fuera un premio",
   "Que don Aurelio ganó un concurso en la estación"
  ],
  "e": "Una medalla reconoce un mérito: su compañía."
 },
 {
  "x": 1,
  "t": "¿Cuál es el tema del relato?",
  "o": [
   "Las pequeñas presencias cotidianas dan seguridad a una comunidad",
   "Los trenes de madrugada nunca salen a la hora anunciada",
   "Hay que leer el periódico todos los días para estar informado",
   "Los jóvenes de hoy no respetan a las personas mayores"
  ],
  "e": "La figura del banco ordena la mañana de todos."
 },
 {
  "x": 1,
  "t": "¿Por qué menciona el narrador la «tos que se le quedaba en el pecho»?",
  "o": [
   "Sugiere que don Aurelio está enfermo o envejece, y da más valor al gesto de Lucía",
   "Explica por qué don Aurelio abría el periódico sin leerlo cada mañana",
   "Muestra que en la estación hacía calor y los viajeros se sentían mal",
   "Indica que Lucía también estaba enferma y no podía ir a trabajar"
  ],
  "e": "Explica su ausencia y hace más tierno el café."
 }
]
