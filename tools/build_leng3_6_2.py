# -*- coding: utf-8 -*-
"""LearnGED · Artes del lenguaje (español) · Nivel 3 · Lección 6.2 · Texto con datos; hechos, juicios y especulaciones.
Fuente: clases_leng3/clase_6-2.html (GEDparaHispanos) y gramatica/n3-l6-2.html, adaptadas al marco de LearnGED.
Datos reales: Oficina de Estadísticas Laborales de los EE. UU. (BLS), Encuesta de Población Actual, promedios de 2024
(tabla 5.1 «Unemployment rates and earnings by educational attainment, 2024»): ingreso semanal mediano de los trabajadores
a tiempo completo de 25 años o más: 738 (sin diploma), 930 (diploma de secundaria o equivalente), 1099 (asociado), 1543 (licenciatura);
desempleo: 6.2, 4.2, 2.8 y 2.5 %. Consultado en noviembre de 2026. Los datos de la práctica son de ejemplo.
Uso: python3 tools/build_leng3_6_2.py
"""
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_es as LE
from leng_es import C
import graf3 as G
from build_leng3_6_1 import tabla_mini, it

LE.nivel(3)
N = "6-2"
F_BLS = "Fuente: Oficina de Estadísticas Laborales de los Estados Unidos (BLS), Encuesta de Población Actual, promedios de 2024. Consultado en noviembre de 2026."
# (texto, tipo) · tipo: h, j, e o None
ART = [[("Cada año, miles de adultos en los Estados Unidos vuelven a estudiar para obtener su diploma de secundaria o el GED. ¿Vale la pena el esfuerzo? Los números de la Oficina de Estadísticas Laborales dan una pista.", None)],
       [("En 2024, los trabajadores a tiempo completo que no terminaron la secundaria ganaban una mediana de 738 dólares por semana.", "h"),
        ("Los que tenían el diploma de secundaria o su equivalente, como el GED, ganaban una mediana de 930 dólares: 192 dólares más por semana, casi 10&#8239;000 dólares más al año.", "h")],
       [("La diferencia también se ve en el empleo. Ese mismo año, la tasa de desempleo de los adultos sin diploma fue de 6.2&nbsp;%, frente a 4.2&nbsp;% entre los que sí lo tenían.", "h"),
        ("Y la escalera sigue: con un título de asociado, la mediana subía a 1099 dólares por semana.", "h")],
       [("En mi opinión, obtener el GED es una de las mejores inversiones que puede hacer un adulto.", "j"),
        ("Es una decisión inteligente, sobre todo para quien ya trabaja y quiere un puesto mejor.", "j")],
       [("Probablemente, en los próximos años habrá cada vez menos empleos para quienes no tienen diploma.", "e"),
        ("Si eso pasa, la diferencia de salarios podría crecer todavía más.", "e")]]
TIPO = {"h": "hecho", "j": "juicio", "e": "especulación"}
O = ["Hecho", "Juicio", "Especulación"]


def g_bls(tabla=True):
    return G.barras("Ingreso semanal (mediana) de los trabajadores a tiempo completo de 25 años o más, según sus estudios, 2024",
                    ["Sin diploma|de secundaria", "Diploma de|secundaria o GED", "Título|de asociado", "Licenciatura"], [738, 930, 1099, 1543],
                    1600, 200, "Dólares por semana", fmt=lambda v: f"${v}", nc="Nivel de estudios", unidad="dólares por semana", fuente=F_BLS, tabla=tabla)


def t_desempleo():
    return C.tabla("Tasa de desempleo de los adultos de 25 años o más, según sus estudios, 2024", ["Nivel de estudios", "Tasa de desempleo"],
                   [["Sin diploma de secundaria", "6.2&nbsp;%"], ["Diploma de secundaria o GED", "4.2&nbsp;%"], ["Título de asociado", "2.8&nbsp;%"], ["Licenciatura", "2.5&nbsp;%"]])


def articulo():
    ps = []
    for i, par in enumerate(ART, 1):
        frases = []
        for txt, tp in par:
            if tp:
                frases.append(f'<span class="hj hj-{tp}">{txt}<b class="hj-tag"> [{TIPO[tp]}]</b></span>')
            else:
                frases.append(txt)
        ps.append(f'<p><span class="num-p" aria-hidden="true">{i}</span>{" ".join(frases)}</p>')
    plano = " ".join(re.sub("<[^>]+>", "", t).replace("&#8239;", " ").replace("&nbsp;", " ") for par in ART for t, _ in par)
    return "".join(ps), plano


def leccion():
    P = C.Practicas()
    s1 = f"""<p>Un artículo dice: «Con el GED ganará mucho más». ¿Es un dato, una opinión o una predicción? ¿Y cuánto es «mucho más»? Los buenos lectores no se quedan con la frase: van a la gráfica, buscan el número y deciden si el texto dice la verdad, si exagera o si adivina. En esta lección va a leer un artículo sobre algo que le toca de cerca, lo que vale un diploma, y va a separar lo que se puede comprobar de lo que el autor piensa o imagina.</p>
<p>Los textos de ciencias, de estudios sociales y de los periódicos muchas veces dicen lo mismo dos veces: una en palabras y otra en una gráfica o una tabla. Cada forma tiene su ventaja:</p>
{C.tabla("Qué aporta el texto y qué aporta la gráfica", ["El texto…", "La gráfica o la tabla…"],
         [["explica, da el contexto y dice por qué importa.", "muestra todos los números juntos para compararlos de un vistazo."],
          ["elige unos pocos datos y los destaca.", "enseña también los datos que el texto no menciona."],
          ["puede redondear, exagerar o equivocarse.", "permite comprobar lo que dice el texto."]], fila_th=False)}
{C.caja("tip", "Cotejar", "<p><strong>Cotejar</strong> es leer el texto y la gráfica juntos y comprobar que dicen lo mismo. En el GED hay preguntas como: «¿Qué información de la gráfica apoya la afirmación del párrafo 2?» o «¿Qué dato del texto NO aparece en la gráfica?».</p>")}"""

    art, plano = articulo()
    s2 = f"""<p>Lea el artículo y mire la gráfica y la tabla. Cada vez que el texto dé un número, búsquelo en los datos.</p>
<p>{LE.escuchar(plano, "Escuchar el artículo")}</p>
<div class="articulo lectura-hj" id="lect-62"><p><strong>Lo que vale un diploma</strong></p>{art}</div>
<p class="fuente">Texto escrito para esta lección con datos reales de la Oficina de Estadísticas Laborales de los Estados Unidos (BLS), promedios de 2024. Consultado en noviembre de 2026.</p>
{g_bls()}
<p class="graf-tit">Tasa de desempleo de los adultos de 25 años o más, según sus estudios, 2024</p>
{t_desempleo()}
<p class="fuente">{F_BLS} La tasa de desempleo es el porcentaje de las personas que buscan trabajo y no lo encuentran.</p>
{C.caja("tip", "¿Qué es la mediana?", "<p>Si se ponen en fila los salarios de todos, de menor a mayor, la <strong>mediana</strong> es el que queda en el medio: la mitad gana más y la mitad gana menos. Se usa en lugar del promedio para que unos pocos salarios muy altos no engañen.</p>")}"""

    s3 = f"""<p>Para cotejar, hágase tres preguntas:</p>
<ol class="pasos"><li><strong>¿Está el dato?</strong> Busque en la gráfica o en la tabla el número que da el texto.</li>
<li><strong>¿Coincide?</strong> Compruebe que es el mismo número, del mismo grupo y del mismo año.</li>
<li><strong>¿Salen las cuentas?</strong> Si el texto calcula algo («192 dólares más»), haga la cuenta: 930 − 738 = 192. Y 192 × 52 semanas = 9984: «casi 10&#8239;000» es correcto.</li></ol>
{C.caja("ojo", "Lo que el texto no dice", "<p>La gráfica también muestra el ingreso con licenciatura (1543 dólares por semana), pero el artículo no lo menciona. Un texto elige sus datos. Por eso conviene mirar siempre la gráfica completa.</p>")}
{P("Cotejar 1", "El párrafo 2 dice que sin diploma se ganaba una mediana de 738 dólares por semana. ¿Coincide con la gráfica?", ["No: la gráfica marca 930 para ese grupo", "Sí: la primera barra marca 738", "No: la gráfica no tiene ese dato"], 1,
   {0: "930 es del grupo con diploma.", 2: "Está en la primera barra."}, "Primera barra, «Sin diploma»: <strong>738</strong>.")}
{P("Cotejar 2", "El párrafo 3 dice que la tasa de desempleo con diploma fue de 4.2&nbsp;%. ¿Dónde se comprueba?", ["En la gráfica de ingresos, segunda barra", "No se puede comprobar con estos datos", "En la tabla de desempleo, segunda fila"], 2,
   {0: "La gráfica habla de dinero, no de desempleo.", 1: "Sí se puede: hay una tabla."}, "En la <strong>tabla</strong>: la gráfica habla de dinero; el desempleo está en la tabla.")}
{P("Cotejar 3", "Un mensaje en redes sociales dice: «Con el GED se gana el doble que sin él». ¿Lo respaldan los datos?", ["No: 930 no es el doble de 738", "Sí: la barra de 930 es el doble de alta", "Sí: el artículo lo dice de esa manera"], 0,
   {1: "Haga la cuenta: el doble de 738 es 1476.", 2: "El artículo no dice eso."}, "El doble de 738 sería 1476. Con diploma se gana más, pero <strong>no el doble</strong>.")}
{P("Cotejar 4", "¿Qué dato muestra la gráfica que el artículo <strong>no</strong> menciona?", ["El ingreso sin diploma: 738 dólares", "El ingreso con título de asociado: 1099 dólares", "El ingreso con licenciatura: 1543 dólares"], 2,
   {0: "Ese está en el párrafo 2.", 1: "Ese está en el párrafo 3."}, "La <strong>licenciatura</strong>: el autor eligió no mencionarla.")}"""

    s4 = f"""<p>Un buen texto informativo mezcla tres clases de enunciados. Saber cuál es cuál le dice cuánto puede confiar en cada uno.</p>
{C.tabla("Hecho, juicio y especulación: qué son y cómo reconocerlos", ["Tipo", "Qué es", "Pistas", "Ejemplo del artículo"],
         [["Hecho", "Se puede comprobar con datos, documentos o medidas.", "Cifras, fechas, lugares, resultados medidos.", "«La tasa de desempleo de los adultos sin diploma fue de 6.2&nbsp;%»."],
          ["Juicio", "Lo que el autor piensa o valora. Puede estar bien razonado, pero no se puede comprobar.", "<em>mejor, peor, importante, inteligente, debería, vale la pena, en mi opinión</em>", "«Es una decisión inteligente»."],
          ["Especulación", "Lo que el autor cree que pasará o podría pasar. Todavía no se puede comprobar.", "<em>probablemente, quizá, podría, tal vez, en el futuro, si…</em>", "«La diferencia de salarios podría crecer todavía más»."]])}
{C.caja("tip", "Dos aclaraciones importantes", "<ul><li>Un <strong>hecho</strong> es algo que se puede comprobar, aunque resulte falso. «El GED tiene diez materias» se presenta como hecho; al comprobarlo, se ve que es falso (tiene cuatro).</li><li>Un <strong>juicio</strong> no es lo mismo que una mentira. Un juicio razonado se apoya en hechos: «obtener el GED vale la pena» se apoya en los datos de salario y desempleo. Sigue siendo un juicio, pero uno bien fundamentado.</li></ul>")}
<p>Vuelva al artículo de la sección 2 y decida si cada oración de los párrafos 2 a 5 es un hecho, un juicio o una especulación. Después compruebe:</p>
<p><button type="button" class="btn-sec" id="btn-hj" aria-pressed="false" aria-controls="lect-62">Marcar los tipos en el artículo</button> <a href="#s2">Ir al artículo</a></p>
<p class="leyenda-partes" id="ley-62"><span style="background:#dbeafe">Hecho</span><span style="background:#fef3c7">Juicio</span><span style="background:#ede9fe">Especulación</span></p>
<script>(function(){{var b=document.getElementById("btn-hj"),t=document.getElementById("lect-62"),l=document.getElementById("ley-62");b.addEventListener("click",function(){{var on=t.classList.toggle("ver-hj");l.classList.toggle("ver",on);b.setAttribute("aria-pressed",on?"true":"false");b.textContent=on?"Ocultar los tipos":"Marcar los tipos en el artículo";if(on)t.scrollIntoView({{behavior:"smooth",block:"start"}});}});}})();</script>
{P("Tipo 1", "«En mi opinión, obtener el GED es una de las mejores inversiones que puede hacer un adulto». Este enunciado es…", ["un hecho", "un juicio", "una especulación"], 1,
   {0: "No se puede comprobar: es lo que piensa el autor.", 2: "No habla del futuro."}, "Un <strong>juicio</strong>: «en mi opinión» y «las mejores» lo delatan.")}
{P("Tipo 2", "«Probablemente, en los próximos años habrá cada vez menos empleos para quienes no tienen diploma». Este enunciado es…", ["un hecho", "un juicio", "una especulación"], 2,
   {0: "Todavía no ha pasado: no se puede comprobar.", 1: "No valora; predice."}, "Una <strong>especulación</strong>: «probablemente» y «en los próximos años».")}
{C.caja("tip", "Si tiene con quién practicar", "<p>«¿Hecho, juicio o especulación?». Lean juntos una noticia corta. Cada uno subraya un hecho, un juicio y una especulación, y le explica al otro qué pista lo delató.</p>")}"""

    s5 = f"""<p>Una conclusión está <strong>respaldada</strong> cuando los datos la muestran directamente. Con los datos del artículo, por ejemplo:</p>
{C.tabla("Conclusiones respaldadas y no respaldadas", ["Conclusión", "¿Respaldada?", "Por qué"],
         [["«En 2024, los adultos con diploma ganaban más y tenían menos desempleo que los adultos sin diploma».", "✔️ Sí", "Se ve en la gráfica y en la tabla."],
          ["«Quien obtenga el GED ganará 192 dólares más por semana».", "✖️ No", "La mediana describe a un grupo; no promete nada a cada persona."],
          ["«El diploma es la única razón de que ganen más».", "✖️ No", "Los datos muestran que las dos cosas van juntas, pero no prueban que el diploma sea la única causa: también influyen la experiencia, el oficio, la ciudad…"]], fila_th=False)}
{P("Respaldo 1", "¿Qué conclusión respaldan los datos del artículo?", ["Quien obtenga el GED ganará 930 dólares por semana desde el principio.", "En 2024, a más estudios, mayor ingreso mediano y menor desempleo.", "Los adultos sin diploma ganan menos porque trabajan menos horas."], 1,
   {0: "La mediana no promete nada a cada persona.", 2: "Inventa una causa: los datos no hablan de horas."}, "La gráfica y la tabla lo muestran.")}
{P("Respaldo 2", "¿Cuál es un juicio razonado, apoyado en los datos?", ["El GED es el examen más difícil que existe en todo el país.", "Los empleos para personas sin diploma van a desaparecer muy pronto.", "Obtener el GED puede mejorar las oportunidades de trabajo de un adulto."], 2,
   {0: "Es un juicio, pero no se apoya en estos datos.", 1: "Es una especulación exagerada."}, "Es un juicio («puede mejorar»), pero se apoya en el ingreso y el desempleo de los datos.")}"""

    secciones = [("s1", "El texto y sus datos", s1), ("s2", "Lectura: «Lo que vale un diploma»", s2), ("s3", "Cotejar el texto con la gráfica", s3),
                 ("s4", "Hecho, juicio o especulación", s4), ("s5", "La conclusión que respaldan los datos", s5)]
    tarea = [("Tres enunciados suyos.", "Escriba sobre su propia meta de estudio un hecho, un juicio y una especulación. Marque cada uno."),
             ("Coteje una noticia.", "Busque una noticia con una gráfica o una tabla. Copie una frase del texto que dé un número y compruebe si coincide con la gráfica."),
             ("Su juicio razonado.", "¿Vale la pena obtener el GED? Escriba un párrafo con su juicio y apóyelo con dos hechos de la lectura.")]
    quiz = [
        ("¿Qué significa <strong>cotejar</strong> un texto con una gráfica?", ["Comprobar que los dos dicen lo mismo", "Copiar los números del texto en la gráfica", "Leer solo la gráfica y no leer el texto"], 0, {1: "No se copia nada.", 2: "Se leen los dos."}, "<strong>Comprobar</strong> que dicen lo mismo."),
        ("Según la gráfica, ¿cuál era el ingreso semanal mediano con diploma o GED en 2024?", ["930 dólares", "738 dólares", "1099 dólares"], 0, {1: "Ese es sin diploma.", 2: "Ese es con título de asociado."}, "<strong>930 dólares</strong>."),
        ("¿Qué significa que la <strong>mediana</strong> sea de 930 dólares?", ["La mitad gana más de 930 y la mitad gana menos", "Todos los trabajadores con diploma ganan 930", "Es el salario más alto que hay en ese grupo"], 0, {1: "La mediana no describe a cada persona.", 2: "Es el del medio, no el más alto."}, "La mitad gana más y la mitad gana menos."),
        ("¿Dónde se comprueba la tasa de desempleo que da el artículo?", ["En la tabla", "En la gráfica de barras", "En el título del artículo"], 0, {1: "La gráfica es de ingresos.", 2: "El título no da datos."}, "En la <strong>tabla</strong>."),
        ("«Con el GED se gana el doble». ¿Por qué no coincide con los datos?", ["Porque el doble de 738 sería 1476, no 930", "Porque la gráfica no muestra a quienes tienen GED", "Porque el artículo dice que se gana lo mismo"], 0, {1: "Sí los muestra: «diploma o GED».", 2: "El artículo dice que se gana más."}, "El doble de 738 es <strong>1476</strong>."),
        ("«En mi opinión, el GED es una de las mejores inversiones». Este enunciado es…", ["un juicio", "un hecho", "una especulación"], 0, {1: "No se puede comprobar.", 2: "No habla del futuro."}, "Un <strong>juicio</strong>."),
        ("«La diferencia de salarios podría crecer todavía más». Este enunciado es…", ["una especulación", "un hecho", "un juicio"], 0, {1: "Todavía no ha pasado.", 2: "No valora: predice."}, "Una <strong>especulación</strong>: «podría»."),
        ("«En 2024, la tasa de desempleo sin diploma fue de 6.2&nbsp;%». Este enunciado es…", ["un hecho", "un juicio", "una especulación"], 0, {1: "Es una cifra comprobable.", 2: "Habla de algo que ya pasó."}, "Un <strong>hecho</strong>."),
        ("¿Qué grupo de palabras suele anunciar una <strong>especulación</strong>?", ["probablemente, quizá, podría", "en 2024, según la tabla, mediana", "mejor, inteligente, debería"], 0, {1: "Esas anuncian hechos.", 2: "Esas anuncian juicios."}, "<em>probablemente, quizá, podría</em>."),
        ("«El GED tiene diez materias». ¿Por qué se considera un enunciado de hecho, aunque sea falso?", ["Porque se puede comprobar si es verdad o no", "Porque lo dice alguien que sabe del tema", "Porque usa un número y todos los números son verdad"], 0, {1: "Quién lo dice no lo vuelve hecho.", 2: "Un número puede ser falso."}, "Porque se puede <strong>comprobar</strong>."),
        ("¿Qué conclusión respaldan los datos de la lectura?", ["En 2024, el desempleo fue menor entre quienes tenían diploma.", "Quien obtenga el GED encontrará trabajo en una sola semana.", "El diploma es la única razón por la que se gana más."], 0, {1: "Los datos no prometen nada a cada persona.", 2: "Los datos no prueban la causa."}, "Se ve en la tabla: 4.2&nbsp;% frente a 6.2&nbsp;%."),
        ("¿Qué es un <strong>juicio razonado</strong>?", ["Una valoración del autor que se apoya en hechos", "Un hecho que se puede comprobar en una gráfica", "Una predicción que ya se cumplió en el pasado"], 0, {1: "Un juicio no se comprueba.", 2: "Eso no es un juicio."}, "Una valoración <strong>apoyada en hechos</strong>."),
    ]
    filas = [
        ("Cotejar", "Busco cada número del texto en la gráfica o la tabla y hago las cuentas.", "Busco el dato, pero no hago las cuentas.", "Me creo lo que dice el texto (<a href=\"#s3\">repase la sección 3</a>)."),
        ("Hecho, juicio, especulación", "Distingo los tres tipos por sus pistas.", "Confundo a veces el juicio y la especulación.", "No los distingo (<a href=\"#s4\">repase la sección 4</a>)."),
        ("Conclusiones", "Elijo la conclusión que muestran los datos, sin causas ni promesas.", "A veces acepto una causa inventada.", "Elijo la que suena mejor (<a href=\"#s5\">repase la sección 5</a>)."),
    ]
    cierre = "<p>Ya coteja un texto con sus datos y separa hechos, juicios y especulaciones. En la próxima lección leerá <strong>procedimientos científicos</strong>: cómo seguir los pasos de un experimento y analizarlos.</p>"
    glosario = [("Cotejar", "Leer el texto y la gráfica juntos y comprobar que dicen lo mismo."),
                ("Mediana", "El valor del medio cuando los datos se ordenan de menor a mayor."),
                ("Hecho", "Enunciado que se puede comprobar con datos, documentos o medidas."),
                ("Juicio", "Lo que el autor piensa o valora; no se puede comprobar."),
                ("Especulación", "Lo que el autor cree que pasará o podría pasar.")]
    conexion = ("<p>En la Lección 6.1 leyó gráficas con varias series y tablas de varias columnas. En el Nivel 2 distinguió hechos de opiniones. Hoy junta las dos cosas: un texto con datos y una tercera clase de enunciado, la especulación.</p>"
                "<p><strong>Lo que necesita:</strong> su cuaderno y, si quiere, una calculadora.</p>")
    estd = LE.estandares(["R.7.2", "R.8.4", "R.8.2"], base=["R.9.1/R.7.1"])
    return C.pagina_leccion(N, LE.titulo(N), "Lo que se comprueba, lo que se piensa y lo que se imagina.", ["Datos", "Hecho y opinión"],
                            ["<strong>Cotejar</strong> un texto con su gráfica y su tabla.", "<strong>Comprobar</strong> las cuentas que hace un texto.",
                             "<strong>Distinguir</strong> hechos, juicios y especulaciones.", "<strong>Elegir</strong> la conclusión que respaldan los datos."],
                            estd, conexion, secciones, tarea, quiz, filas, cierre, ("6-3", LE.titulo("6-3")), glosario, P)


def cita(t):
    return f'<div class="texto-breve"><p>El texto dice: «{t}»</p></div>'


def practica():
    G1 = G.barras_dobles("Asistencia a un centro comunitario, por mes", ["Enero", "Febrero", "Marzo", "Abril", "Mayo"],
                         [("Clases de inglés", [40, 45, 60, 55, 30]), ("Clases de computación", [25, 30, 35, 50, 45])], 70, 10, "Personas", tabla=False, fuente="Datos de ejemplo.")
    G2 = G.lineas("Altura de dos plantas de frijol, en centímetros", ["0", "4", "8", "12", "16"],
                  [("Con fertilizante", [0, 3, 8, 14, 19]), ("Sin fertilizante", [0, 2, 6, 9, 12])], 0, 20, 5, "Centímetros", ejeX="Día", tabla=False, fuente="Datos de ejemplo.")
    T3 = tabla_mini("Precio en dólares de un pasaje de autobús en cuatro ciudades", ["Ciudad", "2015", "2025"],
                    [["Ciudad A", "2.00", "2.50"], ["Ciudad B", "1.75", "2.25"], ["Ciudad C", "2.50", "2.50"], ["Ciudad D", "1.50", "2.75"]])
    SI = "Sí, coincide con los datos"
    pct = "Busque en la gráfica o en la tabla el número exacto del que habla el texto, y haga la cuenta si hace falta."
    Qc = "<p><strong>¿Coincide con los datos?</strong></p>"
    m1 = [it(d + cita(t) + Qc, ops, n, pct) for d, t, ops, n in [
        (G1, "En marzo, la clase de inglés tuvo 60 personas, su mejor mes.", [SI, "No: en marzo la clase tuvo 55 personas", "No: su mejor mes fue el mes de abril"], "La barra lisa de marzo marca 60 y es la más alta de esa serie."),
        (G1, "La clase de computación tuvo más personas que la de inglés en todos los meses.", ["No: solo en mayo tuvo más personas", SI, "No: nunca tuvo más que la clase de inglés"], "Solo en mayo (45 frente a 30) la barra rayada es más alta."),
        (G1, "En abril, la clase de computación llegó a 50 personas.", [SI, "No: en abril llegó a 45 personas", "No: en abril llegó a 55 personas"], "Barra rayada de abril: 50. El 55 es inglés en abril."),
        (G1, "La asistencia a inglés bajó a la mitad de marzo a mayo.", [SI, "No: bajó solamente diez personas", "No: subió de marzo a mayo"], "De 60 a 30: exactamente la mitad."),
        (G2, "Al día 16, la planta con fertilizante medía 19 centímetros.", [SI, "No: medía 12 centímetros ese día", "No: medía 14 centímetros ese día"], "Línea continua, día 16: 19. El 12 es la planta sin fertilizante."),
        (G2, "Al día 16, la planta con fertilizante era el doble de alta que la otra.", ["No: 19 no es el doble de 12", SI, "No: las dos medían lo mismo"], "El doble de 12 sería 24. Era más alta, pero no el doble."),
        (G2, "Las dos plantas empezaron con la misma altura.", [SI, "No: la de fertilizante empezó más alta", "No: la gráfica no muestra el día 0"], "Las dos líneas salen de 0 el día 0."),
        (T3, "En la ciudad D, el pasaje subió más de un dólar en diez años.", [SI, "No: subió solamente 50 centavos", "No: el precio bajó en esos diez años"], "De 1.50 a 2.75: subió 1.25 dólares."),
        (T3, "En las cuatro ciudades subió el precio del pasaje.", ["No: en la ciudad C no cambió", SI, "No: bajó en dos de las ciudades"], "La ciudad C cobraba 2.50 en los dos años."),
        (T3, "En 2025, la ciudad A tenía el pasaje más caro de las cuatro.", ["No: el más caro era el de la ciudad D", SI, "No: el más caro era el de la ciudad B"], "En 2025, D cobraba 2.75, más que A (2.50).")]]
    HJ = [("El agua hierve a 212 grados Fahrenheit al nivel del mar.", 0, "Se puede medir y comprobar."),
          ("Chicago está a orillas del lago Michigan.", 0, "Se comprueba en cualquier mapa."),
          ("El censo de los Estados Unidos se hace cada diez años.", 0, "Se comprueba en la ley y en la página del censo."),
          ("Los CDC recomiendan vacunarse contra la gripe cada año a casi todas las personas mayores de seis meses.", 0, "Es una recomendación oficial: que existe se comprueba en la página de los CDC."),
          ("El parque nuevo es el lugar más bonito del barrio.", 1, "«El más bonito» es una valoración."),
          ("La ciudad debería poner más bancos en las paradas de autobús.", 1, "«Debería» expresa lo que piensa quien escribe."),
          ("Leer veinte minutos al día es un hábito excelente para los niños.", 1, "«Excelente» es un juicio, aunque muchos estén de acuerdo."),
          ("Ese programa de capacitación es una pérdida de tiempo.", 1, "«Pérdida de tiempo» es una opinión del autor."),
          ("Probablemente el próximo invierno será más frío que este.", 2, "«Probablemente» anuncia algo que todavía no pasa."),
          ("Si baja el precio de la gasolina, quizá más familias viajen en verano.", 2, "«Si…» y «quizá» hablan de algo posible."),
          ("En el futuro, los autos sin conductor podrían ser comunes en las ciudades.", 2, "«En el futuro» y «podrían»: es una predicción."),
          ("Tal vez la nueva biblioteca atraiga a más jóvenes al barrio.", 2, "«Tal vez» marca la especulación."),
          ("En 2024, el ingreso semanal mediano con licenciatura fue de 1543 dólares.", 0, "Es una cifra de la Oficina de Estadísticas Laborales."),
          ("Es injusto que los libros de texto cuesten tanto.", 1, "«Injusto» es una valoración."),
          ("Todos los adultos deberían terminar la secundaria.", 1, "«Deberían» dice lo que piensa el autor."),
          ("Quizá en diez años el GED se pueda tomar con un teléfono.", 2, "«Quizá» y «en diez años» hablan de un futuro posible."),
          ("El examen GED tiene cuatro materias.", 0, "Se comprueba en la página oficial del GED."),
          ("Ese aumento de salario es muy importante para una familia.", 1, "«Muy importante» es la valoración del autor, aunque sea razonable.")]
    m2 = [{"enun": f'<div class="texto-breve"><p>«{t}»</p></div><p><strong>¿Qué tipo de enunciado es?</strong></p>', "ops": O, "ok": k, "enOrden": True,
           "pista": "¿Se puede comprobar? ¿Dice lo que alguien piensa o valora? ¿Habla de algo que podría pasar?", "exp": f"<strong>{O[k]}.</strong> {n}"} for t, k, n in HJ]
    A = tabla_mini("Horas de sueño y resultado en un examen de práctica, en cuatro grupos", ["Grupo", "Horas de sueño", "Puntaje promedio"],
                   [["1", 5, 131], ["2", 6, 138], ["3", 7, 146], ["4", 8, 149]])
    GB = G.lineas("Bicicletas prestadas por semana en dos estaciones", ["Sem. 1", "Sem. 2", "Sem. 3", "Sem. 4", "Sem. 5", "Sem. 6"],
                  [("Estación Parque", [120, 135, 150, 170, 160, 180]), ("Estación Centro", [200, 190, 185, 170, 165, 150])], 100, 220, 20, "Bicicletas", tabla=False, fuente="Datos de ejemplo.")
    T = tabla_mini("Árboles plantados por tres grupos de voluntarios", ["Grupo", "2023", "2024"],
                   [["Vecinos Unidos", 80, 120], ["Escuela Juárez", 40, 60], ["Iglesia del Carmen", 100, 90]])
    Q = "<p><strong>¿Qué conclusión respaldan los datos?</strong></p>"
    prs = "Elija la conclusión que se ve en los datos: sin juicios, sin predicciones, sin causas inventadas y sin generalizar."
    m3 = [it(d + Q, ops, n, prs) for d, ops, n in [
        (A, ["En estos grupos, los que durmieron más sacaron puntajes más altos.", "Dormir ocho horas garantiza aprobar el examen GED real.", "Los del grupo 1 sacaron menos porque estudiaron menos horas."], "Es lo que muestra la tabla. Las otras prometen un resultado o inventan una causa."),
        (A, ["El grupo que durmió 8 horas tuvo el puntaje promedio más alto.", "Todas las personas del grupo 4 sacaron exactamente 149 puntos.", "Quien duerma 9 horas sacará más de 150 puntos en el examen."], "149 es el promedio del grupo, no el de cada persona; la tercera habla de un dato que no está."),
        (GB, ["La estación Parque prestó más bicicletas que la Centro en la semana 6.", "La estación Centro va a cerrar en las próximas semanas.", "La gente prefiere la estación Parque porque es más segura."], "Semana 6: 180 frente a 150. Las otras especulan o inventan una causa."),
        (GB, ["En la semana 4, las dos estaciones prestaron la misma cantidad.", "La estación Parque siempre prestó más bicicletas que la Centro.", "Las dos estaciones prestaron cada vez más bicicletas."], "Las dos líneas se tocan en 170, en la semana 4."),
        (T, ["Dos de los tres grupos plantaron más árboles en 2024 que en 2023.", "Todos los grupos de voluntarios de la ciudad plantaron más árboles.", "El grupo de la iglesia perdió voluntarios en el año 2024."], "Vecinos Unidos y Escuela Juárez subieron; la iglesia bajó. Las otras generalizan o inventan una causa."),
        (T, ["En 2024, Vecinos Unidos fue el grupo que plantó más árboles.", "Vecinos Unidos es el mejor grupo de voluntarios del barrio.", "En 2025, Vecinos Unidos plantará por lo menos 160 árboles."], "120 es el número más alto de 2024. «El mejor» es un juicio y lo de 2025, una especulación.")]]
    mods = [("cotejar", "Coteje el texto con los datos", C.om("m1", "Lea lo que dice el texto y compruébelo en la gráfica o en la tabla.")),
            ("tipos", "¿Hecho, juicio o especulación?", C.om("m2", "Decida qué tipo de enunciado es. Busque las pistas.")),
            ("respaldo", "¿Qué respaldan los datos?", C.om("m3", "Elija la conclusión que se puede comprobar en los datos."))]
    js = C.js_datos("M1", m1) + C.js_datos("M2", m2) + C.js_datos("M3", m3) + 'creaBanco("m1", M1);\ncreaBanco("m2", M2);\ncreaBanco("m3", M3);\n'
    return C.pagina_practica(N, LE.titulo(N), "Tres actividades · los ejercicios cambian cada vez · dos intentos en cada uno", mods, js)


if __name__ == "__main__":
    LE.construye(N, leccion, practica, horas="Unas 3 horas")
