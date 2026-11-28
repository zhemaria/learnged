# -*- coding: utf-8 -*-
"""LearnGED · Artes del lenguaje (español) · Nivel 4 · Lección 5.3 · Integrar fuentes de varios formatos.
Fuente: clases_leng4/clase_5-3.html (GEDparaHispanos) y gramatica/n4-l5-3.html, adaptadas al marco de LearnGED.
La ciudad de Villanueva, sus fuentes y sus datos son inventados para la lección (datos de ejemplo).
Uso: python3 tools/build_leng4_5_3.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_es as LE
from leng_es import C
import graf3 as G
from build_leng2_7_1 import taller
from build_leng3_6_1 import it

LE.nivel(4)
N = "5-3"
ANIOS = ["2019", "2020", "2021", "2022", "2023", "2024", "2025"]
PAS = [18000, 9000, 11000, 13500, 15000, 16500, 17200]


def leccion():
    P = C.Practicas()
    s1 = f"""<p>En el Nivel 3 integró dos textos. En el mundo real, la información llega de muchas maneras a la vez: un artículo, una gráfica en las noticias, una tabla en un informe. El GED también lo hace: en Ciencias, en Estudios Sociales y en Artes del lenguaje le pide que combine lo que dicen un texto y unos datos. Esta lección le da una herramienta para hacerlo con orden —la <strong>matriz de síntesis</strong>— y una pregunta para no dejarse engañar: ¿qué dicen los datos de lo que afirma el texto?</p>
{C.tabla("Qué aporta cada formato de fuente", ["Formato", "Muestra bien…", "Cuidado con…"],
         [["Texto", "Opiniones, razones, explicaciones, contexto.", "Afirmaciones sin datos."],
          ["Gráfica", "Tendencias y cambios a lo largo del tiempo, de un vistazo.", "Escalas que exageran o esconden los cambios."],
          ["Tabla", "Cifras exactas para comparar.", "Datos sin fecha o sin fuente."]])}
<p><strong>Sintetizar</strong> no es resumir cada fuente por separado: es combinarlas para llegar a una conclusión que ninguna de ellas da por sí sola.</p>
{P("Formatos 1", "Quiere ver cómo cambió el número de pasajeros de un tren durante siete años. ¿Qué formato lo muestra mejor de un vistazo?", ["Un texto de opinión", "Una gráfica", "Una cita de un concejal"], 1,
   {0: "Un texto puede afirmar sin datos.", 2: "Una cita es una opinión."}, "La gráfica muestra <strong>tendencias</strong>.")}"""

    graf = G.barras("Pasajeros diarios promedio del tren ligero de Villanueva, 2019 a 2025", ANIOS, PAS, 20000, 5000, "Pasajeros diarios", "Año", nc="Año",
                    fuente="Fuente B: Agencia de Transporte de Villanueva. Datos de ejemplo, creados para esta lección.")
    s2 = f"""<p>La ciudad de Villanueva discute si cerrar su tren ligero. La ciudad, las personas y los datos son <strong>de ejemplo</strong>, creados para esta lección.</p>
<div class="texto-breve"><p><strong>Fuente A · Texto · Declaración del concejal Ramírez a un periódico local</strong></p>
<p>«El tren ligero es un fracaso: cada año lo usa menos gente y le cuesta una fortuna a la ciudad. Los autobuses hacen lo mismo por menos dinero. Hay que cerrarlo».</p></div>
<p><strong>Fuente B · Gráfica · Agencia de Transporte de Villanueva.</strong> En 2020 la línea estuvo cerrada seis meses por obras.</p>
{graf}
<p><strong>Fuente C · Tabla · Estudio del Departamento de Planificación Urbana de la Universidad de Villanueva (2025)</strong></p>
{C.tabla("Comparación entre el tren ligero y el autobús en tres indicadores", ["Indicador", "Tren ligero", "Autobús (misma ruta)"],
         [["Costo para la ciudad por viaje", "3.10 dólares", "2.40 dólares"], ["Tiempo medio hasta el centro", "25 minutos", "41 minutos"], ["Viajes que llegan a tiempo", "94&nbsp;%", "78&nbsp;%"]])}
{P("Fuentes 1", "¿De qué fuente sale el dato «el tren llega al centro en 25 minutos»?", ["De la Fuente A, el concejal", "De la Fuente B, la gráfica", "De la Fuente C, la tabla"], 2,
   {0: "El concejal no da cifras.", 1: "La gráfica solo muestra pasajeros."}, "La <strong>tabla</strong> compara tiempos.")}"""

    s3 = f"""<p>Una <strong>matriz de síntesis</strong> organiza lo que aporta cada fuente sobre las mismas preguntas. Así se ven las coincidencias y las tensiones de un vistazo. Cópiela en su cuaderno y complete las tres celdas marcadas con «?».</p>
{C.tabla("Matriz de síntesis de las tres fuentes sobre el tren ligero", ["Pregunta", "A · Concejal", "B · Gráfica", "C · Tabla"],
         [["¿Cuánta gente lo usa?", "«Cada año, menos gente».", "Bajó en 2020 (obras) y subió cada año desde entonces, hasta casi el nivel de 2019.", "No lo dice."],
          ["¿Cuánto cuesta?", "«Una fortuna».", "No lo dice.", "3.10 dólares por viaje, 70 centavos más que el autobús."],
          ["¿Es igual que el autobús?", "«Hacen lo mismo».", "No lo dice.", "<strong>?</strong>"],
          ["¿Quién lo dice y con qué datos?", "<strong>?</strong>", "Agencia oficial de transporte, con datos de varios años.", "<strong>?</strong>"]])}
<details class="transc"><summary>Ver las respuestas de las celdas marcadas</summary>
<ul><li><strong>¿Es igual que el autobús? (C):</strong> no. El tren llega 16 minutos antes al centro y es más puntual (94&nbsp;% frente a 78&nbsp;%).</li>
<li><strong>Fiabilidad de A:</strong> es una opinión, sin cifras ni fuentes.</li><li><strong>Fiabilidad de C:</strong> un estudio universitario reciente (2025), con indicadores concretos.</li></ul></details>
{P("Matriz 1", "¿Para qué sirve una matriz de síntesis?", ["Para resumir cada fuente por separado", "Para ver qué aporta cada fuente sobre las mismas preguntas", "Para copiar los datos de una sola fuente"], 1,
   {0: "Sintetizar no es resumir por separado.", 2: "Se trata de combinar varias."}, "Muestra <strong>coincidencias</strong> y <strong>tensiones</strong>.")}"""

    s4 = f"""{C.tabla("Relaciones entre las afirmaciones del concejal y los datos", ["Afirmación de A", "Relación con los datos"],
         [["«Le cuesta una fortuna a la ciudad».", "<strong>Coincide en parte</strong> con C: el tren cuesta más por viaje (3.10 frente a 2.40). «Una fortuna» exagera, pero la dirección es correcta."],
          ["«Cada año lo usa menos gente».", "<strong>Se contradice</strong> con B: solo bajó en 2020, por obras; desde entonces sube cada año."],
          ["«Los autobuses hacen lo mismo».", "<strong>Se contradice</strong> con C: el autobús tarda más y es menos puntual."],
          ["(B y C juntas)", "<strong>Se complementan:</strong> B dice cuánta gente lo usa; C, qué ventajas y qué costo tiene. Juntas permiten valorar si el costo extra vale la pena."]])}
{C.caja("ojo", "Ojo con la escala de la gráfica", "<p>El eje vertical de la Fuente B empieza en cero, así que las barras muestran los cambios con honestidad. Si empezara en 8000, la caída de 2020 parecería mucho mayor. Revise siempre dónde empieza el eje.</p>")}
{P("Relación 1", "Concejal: «Cada año lo usa menos gente». Gráfica: los pasajeros suben cada año desde 2020. ¿Cómo se relacionan?", ["Coinciden", "Se contradicen", "Se complementan"], 1,
   {0: "Dicen cosas opuestas.", 2: "No aportan partes distintas: chocan."}, "Los datos <strong>desmienten</strong> la afirmación.")}"""

    s5 = f"""<p>No todas las fuentes valen lo mismo. Para evaluar su fiabilidad, pregúntese:</p>
<ul><li><strong>¿Quién la produce?</strong> ¿Un organismo oficial, una universidad, una empresa, una persona?</li>
<li><strong>¿Tiene algún interés?</strong> Una agencia de transporte puede querer defender su tren; un concejal, ganar votos. El interés no invalida la fuente, pero obliga a contrastarla.</li>
<li><strong>¿Muestra sus datos?</strong> ¿Dice de dónde salen y cómo se midieron?</li><li><strong>¿Es actual?</strong> Un estudio de 2025 dice más de hoy que uno de 2005.</li></ul>
<p>En nuestro caso, la Fuente C es la más fiable para comparar el tren y el autobús (independiente, reciente, con indicadores). La Fuente B es útil y oficial, aunque la agencia podría tener interés en el tren; por eso conviene que otra fuente la confirme. La Fuente A es una opinión sin datos.</p>
{P("Fiabilidad 1", "¿Por qué conviene confirmar la Fuente B con otra fuente?", ["Porque no tiene ningún dato", "Porque la agencia podría tener interés en defender el tren", "Porque es demasiado antigua"], 1,
   {0: "Tiene datos de siete años.", 2: "Llega hasta 2025."}, "El <strong>interés</strong> obliga a contrastar.")}"""

    s6 = f"""<p>Una buena síntesis responde a la pregunta con las tres fuentes, señala las tensiones y dice qué queda por saber. Use esta fórmula:</p>
<div class="texto-breve"><p>Sobre <strong>[pregunta]</strong>, las fuentes muestran que <strong>[lo que establecen juntas]</strong>. <strong>[Fuente]</strong> afirma que […], pero <strong>[otra fuente]</strong> indica que […]. Por eso, <strong>[conclusión integrada]</strong>. Faltaría saber <strong>[lo que ninguna dice]</strong>.</p></div>
<details class="transc"><summary>Ver un ejemplo de síntesis</summary>
<p>Sobre si conviene cerrar el tren ligero, las fuentes muestran que el tren cuesta más por viaje que el autobús, pero también es más rápido y puntual. El concejal afirma que cada año lo usa menos gente, pero la gráfica de la agencia indica que los pasajeros han subido cada año desde 2020 y están cerca del nivel de 2019. Por eso, la afirmación de que el tren es «un fracaso» no se sostiene con los datos disponibles: la decisión depende de si la ciudad valora los 16 minutos que ahorra cada pasajero más que los 70 centavos que cuesta cada viaje. Faltaría saber cuánto costaría dar el mismo servicio con autobuses.</p></details>
{C.caja("tip", "Si tiene con quién practicar: «Una las fuentes»", "<p>Una persona hace de concejal Ramírez y defiende cerrar el tren; la otra solo puede responder con datos de la gráfica y de la tabla.</p>")}
{P("Síntesis 1", "¿Qué síntesis es la mejor respaldada?", ["El concejal tiene razón: el tren es un fracaso y hay que cerrarlo", "El tren cuesta más, pero es más rápido y se ha recuperado; llamarlo «fracaso» no se sostiene", "El tren es perfecto: no cuesta más que el autobús"], 1,
   {0: "Los datos de B y C lo contradicen.", 2: "La tabla dice que cuesta 70 centavos más."}, "Integra las tres fuentes sin exagerar.")}"""

    s7 = f"""<p>Escriba una síntesis de 5 a 7 oraciones que responda: <strong>¿debería Villanueva cerrar el tren ligero?</strong> Use las tres fuentes, señale al menos una contradicción, valore la fiabilidad de una fuente y termine con lo que faltaría saber. No copie el ejemplo de la sección 6.</p>
{taller("4-5-3", "Mi síntesis sobre el tren ligero", "Sobre si…, las fuentes muestran que… El concejal afirma que…, pero… Por eso,… Faltaría saber…", 5, 100,
        ["las fuentes muestran", "pero", "por eso", "faltaría saber", "fiable"], ["Uso el texto, la gráfica y la tabla con datos concretos.", "Señalo una coincidencia y una contradicción.", "Valoro la fiabilidad de una fuente.", "Llego a una conclusión y digo qué falta."])}
<h3>Rúbrica: así se evaluará su síntesis</h3>
{C.tabla("Rúbrica de la síntesis de fuentes: cuatro criterios en cuatro niveles", ["Criterio", "4 · Excelente", "3 · Bien", "2 · En camino", "1 · Inicial"],
         [["Integra fuentes de diversos formatos", "Usa el texto, la gráfica y la tabla, con datos concretos", "Usa dos formatos", "Usa una sola fuente", "Sin fuentes"],
          ["Reconoce coincidencias y tensiones", "Señala una coincidencia y una contradicción con precisión", "Señala solo una de las dos", "Las menciona de forma vaga", "No las ve"],
          ["Evalúa la fiabilidad de cada fuente", "Juzga quién produce la fuente, su interés y sus datos", "Juzga un solo aspecto", "Opina sin criterios", "No la evalúa"],
          ["Construye una síntesis coherente", "Llega a una conclusión que ninguna fuente da sola, y dice qué falta", "Conclusión integrada sin decir qué falta", "Resume las fuentes por separado", "Sin conclusión"]])}
<p><strong>Total:</strong> 16 puntos.</p>"""

    secciones = [("s1", "Por qué integrar fuentes", s1), ("s2", "Tres fuentes sobre el tren ligero", s2), ("s3", "La matriz de síntesis", s3),
                 ("s4", "Coincidencias, contradicciones y complementos", s4), ("s5", "¿Cuánto confiar en cada fuente?", s5), ("s6", "Construir la síntesis", s6), ("s7", "Taller: escriba su síntesis", s7)]
    tarea = [("El taller.", "Termine su síntesis y revísela con la rúbrica."),
             ("Una noticia con gráfica.", "Compruebe si lo que dice el texto coincide con lo que muestra la gráfica, y revise dónde empieza el eje vertical."),
             ("Su propia matriz.", "Hágala con dos fuentes sobre un tema de su ciudad (el transporte, los alquileres, la seguridad), con tres preguntas en las filas.")]
    quiz = [
        ("¿Qué es <strong>sintetizar</strong> fuentes?", ["Combinarlas para llegar a una conclusión que ninguna da sola", "Resumir cada fuente por separado", "Copiar los datos más importantes de cada una"], 0, {1: "Eso es resumir.", 2: "Copiar no es sintetizar."}, "<strong>Combinar</strong>."),
        ("¿Qué muestra mejor una tabla?", ["Cifras exactas para comparar", "Opiniones y razones", "Tendencias de un vistazo"], 0, {1: "Eso lo muestra un texto.", 2: "Eso lo muestra una gráfica."}, "Cifras <strong>exactas</strong>."),
        ("Según la gráfica, ¿cuántos pasajeros diarios hubo en 2019?", ["18&nbsp;000", "17&nbsp;200", "9000"], 0, {1: "Es 2025.", 2: "Es 2020."}, "La primera barra."),
        ("¿Por qué bajaron los pasajeros en 2020?", ["La línea estuvo cerrada seis meses por obras", "La gente prefirió el autobús", "Subió el precio del boleto"], 0, {1: "Nada lo indica.", 2: "Nada lo indica."}, "Lo dice la nota de la Fuente B."),
        ("¿Qué afirmación del concejal contradice la tabla?", ["«Los autobuses hacen lo mismo»", "«Le cuesta una fortuna a la ciudad»", "«Hay que cerrarlo»"], 0, {1: "Coincide en parte: el tren cuesta más.", 2: "Es su propuesta, no un dato."}, "El autobús tarda más y es menos puntual."),
        ("La gráfica dice cuánta gente usa el tren y la tabla, qué ventajas y costo tiene. Las dos fuentes…", ["se complementan", "se contradicen", "dicen lo mismo"], 0, {1: "No chocan.", 2: "Aportan cosas distintas."}, "Cada una aporta una parte."),
        ("¿Por qué importa dónde empieza el eje vertical de una gráfica?", ["Porque si no empieza en cero puede exagerar los cambios", "Porque decide el color de las barras", "Porque indica la fuente de los datos"], 0, {1: "No.", 2: "No."}, "Una escala puede <strong>exagerar</strong>."),
        ("¿Qué fuente es la más fiable para comparar el tren y el autobús?", ["La C: estudio universitario reciente con indicadores", "La A: el concejal conoce la ciudad", "La B: la agencia defiende el tren"], 0, {1: "Es una opinión sin datos.", 2: "La B no compara con el autobús."}, "Independiente, reciente y con datos."),
        ("¿Una fuente con interés en el tema queda invalidada?", ["No, pero hay que contrastarla con otras", "Sí, siempre", "Solo si es una persona"], 0, {1: "El interés no la invalida.", 2: "No."}, "Obliga a <strong>contrastar</strong>."),
        ("¿Qué debe incluir el final de una buena síntesis?", ["Lo que faltaría saber", "Un resumen de cada fuente", "La opinión del concejal"], 0, {1: "No se resume por separado.", 2: "No."}, "Lo que ninguna fuente dice."),
        ("¿Cuánto más cuesta cada viaje en tren que en autobús?", ["70 centavos", "16 minutos", "3.10 dólares"], 0, {1: "Eso es el tiempo ahorrado.", 2: "Eso es el costo total del tren."}, "3.10 − 2.40 = 0.70."),
        ("Las notas subieron el año del programa de comidas, pero ese año también se contrataron 20 maestros. ¿Qué síntesis es prudente?", ["No se puede atribuir la mejora solo al programa", "El programa fue la única causa", "Los maestros fueron la única causa"], 0, {1: "Hay otra explicación posible.", 2: "Hay otra explicación posible."}, "Evita la <strong>falsa causa</strong>."),
    ]
    filas = [
        ("Formatos", "Sé qué aporta cada formato y de qué desconfiar.", "Leo los tres formatos.", "Me cuesta leer gráficas y tablas (<a href=\"#s1\">repase la sección 1</a>)."),
        ("Relaciones", "Distingo coincidencias, contradicciones y complementos.", "Veo las contradicciones claras.", "Leo cada fuente aparte (<a href=\"#s4\">repase la sección 4</a>)."),
        ("Síntesis", "Escribo una conclusión integrada y digo qué falta.", "Integro dos fuentes.", "Resumo por separado (<a href=\"#s6\">repase la sección 6</a>)."),
    ]
    cierre = "<p>Ya integra textos, gráficas y tablas en una síntesis. Con esto termina el Tema 5. En el Tema 6 aplicará estas destrezas al <strong>análisis cuantitativo y científico</strong>.</p>"
    glosario = [("Síntesis", "Combinación de varias fuentes en una conclusión que ninguna da sola."), ("Matriz de síntesis", "Tabla con las preguntas en filas y las fuentes en columnas."),
                ("Fiabilidad", "Cuánto se puede confiar en una fuente."), ("Complementarse", "Aportar cada fuente una parte distinta del asunto."),
                ("Escala", "Valores del eje de una gráfica; si no empieza en cero, puede exagerar los cambios.")]
    conexion = ("<p>En la Lección 5.2 del Nivel 3 integró dos textos. Hoy suma gráficas y tablas, como en las preguntas del GED de Ciencias, Estudios Sociales y Artes del lenguaje.</p>"
                "<p><strong>Lo que necesita:</strong> su cuaderno para copiar la matriz de síntesis.</p>")
    estd = LE.estandares(["R.7.2", "R.7.4"], base=["R.7.3"])
    return C.pagina_leccion(N, LE.titulo(N), "Texto, gráfica y tabla: una sola conclusión.", ["Fuentes", "Datos"],
                            ["<strong>Reconocer</strong> qué aporta cada formato: texto, gráfica y tabla.", "<strong>Organizar</strong> varias fuentes en una matriz de síntesis.",
                             "<strong>Distinguir</strong> coincidencias, contradicciones y complementos.", "<strong>Evaluar</strong> la fiabilidad y escribir una síntesis integrada."],
                            estd, conexion, secciones, tarea, quiz, filas, cierre, ("6-1", LE.titulo("6-1")), glosario, P)


FUENTES_ING = ('<div class="texto-breve"><p><strong>Las fuentes de esta actividad</strong> (centro comunitario; datos de ejemplo)</p>'
               '<p><strong>Texto (la directora):</strong> «Las clases de inglés son lo que más piden los vecinos. Por la lista de espera, abrimos un segundo grupo».</p>'
               '<p><strong>Gráfica (alumnos inscritos por año):</strong> 2022, 40 · 2023, 55 · 2024, 80 · 2025, 120.</p>'
               '<p><strong>Tabla (encuesta a vecinos que no se inscribieron):</strong> el horario no le convenía, 62&nbsp;% · no sabía que existían las clases, 21&nbsp;% · otras razones, 17&nbsp;%.</p></div>')
FMT = ["Texto", "Gráfica", "Tabla"]
DQ = [("En 2025 hubo 120 alumnos inscritos.", 1, "Dato anual de la gráfica."), ("Se abrió un segundo grupo por la lista de espera.", 0, "Lo dice la directora."),
      ("El 62&nbsp;% de los que no se inscribieron dijo que el horario no le convenía.", 2, "Encuesta de la tabla."), ("Los inscritos se triplicaron entre 2022 y 2025.", 1, "De 40 a 120: se calcula con la gráfica."),
      ("Las clases de inglés son lo más pedido por los vecinos.", 0, "Afirmación de la directora."), ("Uno de cada cinco vecinos que no se inscribió no sabía que existían las clases.", 2, "21&nbsp;%: casi uno de cada cinco."),
      ("Entre 2023 y 2024 se inscribieron 25 alumnos más.", 1, "De 55 a 80."), ("Hay vecinos que no se inscriben por razones distintas del horario y la información.", 2, "El 17&nbsp;% de «otras razones».")]
REL = ["Coinciden", "Se contradicen", "Se complementan"]
TEN = [("Directora: «las clases son lo que más piden los vecinos» · Gráfica: los inscritos crecen cada año.", 0, "Las dos apuntan a una demanda alta."),
       ("Gráfica: cuántos se inscriben · Tabla: por qué otros no se inscriben.", 2, "Cada una aporta una parte del asunto."),
       ("Concejal: «el tren cada año lo usa menos gente» · Gráfica: los pasajeros suben cada año desde 2020.", 1, "Los datos desmienten la afirmación."),
       ("Informe A: «la tienda vendió 10&nbsp;000 dólares en marzo» · Informe B: «las ventas de marzo fueron de 10&nbsp;000 dólares».", 0, "Dicen lo mismo."),
       ("Un vecino: «el parque está siempre vacío» · Conteo de la ciudad: 300 visitantes diarios en promedio.", 1, "El conteo contradice la impresión."),
       ("Artículo: por qué cerró la fábrica · Tabla: cuántos empleos se perdieron en el condado.", 2, "Las causas y las consecuencias."),
       ("Médica: «la vacuna reduce los casos graves» · Estudio: los vacunados tuvieron cinco veces menos hospitalizaciones.", 0, "El estudio respalda lo que dice la médica."),
       ("Anuncio: «el producto más vendido del país» · Datos de ventas: ocupa el quinto lugar.", 1, "Los datos desmienten el anuncio.")]
SIN = [("Texto (directora): «Las clases de inglés son lo que más piden los vecinos». Gráfica: inscritos 40 → 55 → 80 → 120 (2022-2025). Tabla: el 62&nbsp;% de los que no se inscribieron dice que el horario no le conviene.", "¿Qué síntesis integra mejor las tres fuentes?", ["La demanda crece y, como el horario frena a muchos, otros horarios podrían sumar alumnos", "Las clases de inglés son un éxito total y no necesitan ningún cambio en absoluto", "Los vecinos no quieren clases de inglés porque el horario que tienen es malo"], "Usa las tres y no exagera."),
       ("Concejal: «el tren es un fracaso». Gráfica: los pasajeros casi volvieron al nivel de 2019. Tabla: el tren cuesta 70 centavos más por viaje que el autobús, pero ahorra 16 minutos.", "¿Qué síntesis es la mejor respaldada?", ["El tren cuesta más, pero es más rápido y se recuperó; «fracaso» no se sostiene", "El concejal tiene razón: el tren es un fracaso y hay que cerrarlo cuanto antes", "El tren es perfecto: no cuesta más que el autobús y es mucho más rápido"], "Integra los datos y corrige la afirmación sin exagerar."),
       ("Artículo: «la nueva planta traerá 500 empleos». Informe del condado: el 60&nbsp;% de los empleos exige un certificado técnico. Encuesta: solo el 15&nbsp;% de los desempleados del condado lo tiene.", "¿Qué síntesis es la mejor respaldada?", ["Traerá empleos, pero sin formación técnica muchos desempleados no podrán ocuparlos", "La planta resolverá por completo el desempleo de todo el condado", "La planta no traerá ningún empleo para nadie del condado"], "Combina la promesa con los requisitos y la realidad local."),
       ("Gráfica: la temperatura media de julio en la ciudad subió 2 grados en 30 años. Tabla: las visitas a urgencias por calor se duplicaron en el mismo periodo. Texto: el alcalde dice que «la ciudad está preparada para el calor».", "¿Qué síntesis es la mejor respaldada?", ["Hay más calor y más urgencias, lo que pone en duda que la ciudad esté preparada", "El alcalde tiene razón porque es la máxima autoridad de la ciudad", "El calor no tiene ninguna relación con las visitas a urgencias"], "Los datos cuestionan la declaración sin afirmar más de lo que muestran."),
       ("Dos fuentes sobre una biblioteca: la gráfica muestra más visitas los sábados; la encuesta dice que los usuarios piden abrir los domingos.", "¿Qué le falta a la síntesis «La biblioteca tiene más visitas los sábados»?", ["Relacionar el dato con la petición de abrir los domingos", "Escribir la cifra exacta de visitas del sábado", "Decir el nombre de la bibliotecaria"], "Una síntesis combina, no repite un dato."),
       ("Texto: «el programa de comidas escolares mejoró las notas». Gráfica: las notas subieron el mismo año en que empezó el programa. Tabla: ese año también se contrataron 20 maestros nuevos.", "¿Qué síntesis es la más prudente?", ["Las notas subieron, pero no se puede atribuir la mejora solo al programa", "El programa de comidas fue la única causa de la mejora", "Los maestros nuevos fueron la única causa de la mejora"], "Evita la falsa causa: hay más de una explicación posible.")]


def tb(t, q): return f'<div class="texto-breve"><p>{t}</p></div><p><strong>{q}</strong></p>'


def practica():
    m1 = [{"enun": tb(t, "¿De qué fuente sale este dato o esta idea?"), "ops": FMT, "ok": k, "enOrden": True,
           "pista": "Revise el recuadro de las fuentes: ¿lo dice la directora, sale de los inscritos por año o de la encuesta?", "exp": e} for t, k, e in DQ]
    m2 = [{"enun": tb(t, "¿Cómo se relacionan las dos fuentes?"), "ops": REL, "ok": k, "enOrden": True,
           "pista": "¿Dicen lo mismo, chocan o aporta cada una una parte distinta?", "exp": e} for t, k, e in TEN]
    m3 = [it(tb(t, q), o, e, "La mejor síntesis usa todas las fuentes y no afirma más de lo que muestran.") for t, q, o, e in SIN]
    mods = [("fuente", "¿De qué fuente sale?", "<p>Atribuya cada dato o idea a su fuente.</p>" + FUENTES_ING + C.om("m1")),
            ("relacion", "Coinciden, se contradicen o se complementan", C.om("m2", "Decida cómo se relacionan las dos fuentes.") + '<p class="fuente">Fuentes y datos de ejemplo, creados para practicar.</p>'),
            ("sintesis", "La síntesis mejor respaldada", C.om("m3", "Elija la síntesis mejor respaldada."))]
    js = C.js_datos("M1", m1) + C.js_datos("M2", m2) + C.js_datos("M3", m3) + 'creaBanco("m1", M1);\ncreaBanco("m2", M2);\ncreaBanco("m3", M3);\n'
    return C.pagina_practica(N, LE.titulo(N), "Tres actividades · los ejercicios cambian cada vez · dos intentos en cada uno", mods, js)


if __name__ == "__main__":
    LE.construye(N, leccion, practica, horas="Unas 3 a 4 horas")
