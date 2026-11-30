"""LearnGED · Rumbo al college / Road to College: páginas de orientación (EN/ES).
  college/index.html            es/rumbo-al-college/index.html          portada de la sección
  college/which-test.html       es/rumbo-al-college/que-examen.html     ¿Qué examen me toca? (ALEKS, RTW, ACCUPLACER)
  college/study-plan.html       es/rumbo-al-college/plan-de-estudio.html plan de 4 u 8 semanas y cuaderno de errores
  college/resources.html        es/rumbo-al-college/recursos.html       recursos oficiales, cada uno con su truco
Los datos de los colleges se comprobaron en noviembre de 2026 (ver FUENTES); cada college puede cambiarlos.
Uso: python3 tools/build_college.py   (después, tools/build_portada.py)
"""
import os, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paginas import pagina, escribe
import college_datos as D

CSS = ["/college/college.css?v=3"]
REVISADO = ("Checked in November 2026.", "Comprobado en noviembre de 2026.")

FUENTES = [
    ("https://www.ccc.edu/?p=26724", "City Colleges of Chicago · Placement tests (exemptions: GED, HiSET, SAT, ACT)", "City Colleges of Chicago · Exámenes de ubicación (exenciones: GED, HiSET, SAT, ACT)"),
    ("https://www.ccc.edu/?p=26725", "City Colleges of Chicago · RTW in person; ALEKS may be taken remotely", "City Colleges of Chicago · RTW en persona; ALEKS a distancia"),
    ("https://ccc.edu/?p=26800", "City Colleges of Chicago · Reading to Write: once per calendar year; valid up to 2 years", "City Colleges of Chicago · Reading to Write: una vez por año calendario; vale hasta 2 años"),
    ("https://www.ccc.edu/?p=26714", "City Colleges of Chicago · ALEKS: up to 5 attempts in a year", "City Colleges of Chicago · ALEKS: hasta 5 intentos en un año"),
    ("https://www.ccc.edu/wp-content/uploads/ALEKS_FAQS.pdf", "City Colleges of Chicago · ALEKS FAQs (score ranges and courses)", "City Colleges of Chicago · Preguntas frecuentes de ALEKS (rangos y cursos)"),
    ("https://ccc.edu/wp-content/uploads/wright_departments_Documents_Early-College_RTW-Overview.pdf", "City Colleges of Chicago · RTW overview (four parts, three hours)", "City Colleges of Chicago · Presentación del RTW (cuatro partes, tres horas)"),
    ("https://ccc.edu/wp-content/uploads/washington_departments_Documents_Early-College-Testing.pdf", "City Colleges of Chicago · RTW and ALEKS placement table", "City Colleges of Chicago · Tabla de ubicación del RTW y de ALEKS"),
    ("https://accuplacer.collegeboard.org/", "College Board · ACCUPLACER (official practice and sample questions)", "College Board · ACCUPLACER (práctica oficial y preguntas de muestra)"),
    ("https://ilga.gov/legislation/ilcs/ilcs5.asp?ActID=4082", "Illinois General Assembly · Developmental Education Reform Act (110 ILCS 175)", "Asamblea General de Illinois · Ley de Reforma de la Educación de Desarrollo (110 ILCS 175)"),
    ("https://ilga.gov/ftp/JCAR/AdminCode/023/023015010C03140R.html", "Illinois Administrative Code · Section 1501.314, multiple measures placement", "Código Administrativo de Illinois · Sección 1501.314, ubicación por medidas múltiples"),
    ("https://www.iccb.org/wp-content/pdfs/academic_affairs/Final_Placement_Recommendations_Approved_6-1-18.pdf", "ICCB · Placement recommendations (2018)", "ICCB · Recomendaciones de ubicación (2018)"),
]


def fuentes(T):
    return '<section class="bloque c-navy" id="' + T("sources", "fuentes") + '"><h2>' + T("Sources", "Fuentes") + "</h2><ul>" + \
        "".join(f'<li><a href="{u}" target="_blank" rel="noopener noreferrer">{T(a, b)}</a></li>' for u, a, b in FUENTES) + \
        f'</ul><p class="fecha">{T(*REVISADO)}</p></section>'


def tabla(caption, cab, filas, th_fila=True):
    h = "".join(f'<th scope="col">{c}</th>' for c in cab)
    f = "".join("<tr>" + "".join((f'<th scope="row">{c}</th>' if (i == 0 and th_fila) else f"<td>{c}</td>") for i, c in enumerate(r)) + "</tr>" for r in filas)
    return f'<div class="tabla-scroll" role="region" tabindex="0" aria-label="{html.escape(caption)}"><table class="datos"><caption>{caption}</caption><thead><tr>{h}</tr></thead><tbody>{f}</tbody></table></div>'


def bloque(bid, titulo, cuerpo, color="", T=None):
    arriba = f'<a class="arriba" href="#main">↑ {T("Back to top", "Volver arriba")}</a>' if T else ""
    return f'<section class="bloque {color}" id="{bid}"><h2>{titulo}</h2>{cuerpo}{arriba}</section>'


def indice(items):
    return '<ul class="indice">' + "".join(f'<li><a href="#{a}">{t}</a></li>' for a, t in items) + "</ul>"


def otra(pag, lang):
    return D.url(pag, "es" if lang == "en" else "en")


# ======================================================================= portada de la sección
def hub(lang):
    en = lang == "en"
    T = lambda a, b: a if en else b
    u = lambda p: D.url(p, lang)
    tarjetas = [
        (T("Which test will I take?", "¿Qué examen me toca?"), T("When you do not need a placement test, and what ALEKS, Reading to Write (RTW), and ACCUPLACER are like in Illinois.", "Cuándo no necesita examen de ubicación, y cómo son ALEKS, Reading to Write (RTW) y ACCUPLACER en Illinois."), u("examen"), T("English and Spanish", "Español e inglés")),
        (T("Math diagnostic (ALEKS style)", "Diagnóstico de matemáticas (estilo ALEKS)"), T("30 typed-answer questions on the ten areas of a college math placement test. You get your own study plan, which you can email to your teacher.", "30 preguntas de respuesta escrita sobre las diez áreas de un examen de ubicación de matemáticas. Recibe su propio plan de estudio, que puede enviar a su profesor por correo."), u("diagnostico"), T("English and Spanish", "Español e inglés")),
        (T("Reading to Write practice", "Práctica de Reading to Write"), T("Read an article, answer questions, and write a multi-paragraph essay, as on the City Colleges test. Scored with a 1–6 guide.", "Leer un artículo, responder preguntas y escribir un ensayo de varios párrafos, como en el examen de los City Colleges. Se califica con una guía de 1 a 6."), u("rtw"), T("Practice in English", "Práctica en inglés")),
        (T("Writing practice (ACCUPLACER style)", "Práctica de Writing (estilo ACCUPLACER)"), T("Revise and edit short passages: sentence structure, usage, punctuation, and how ideas are organized.", "Revisar y corregir textos cortos: estructura de la oración, uso, puntuación y organización de las ideas."), u("writing"), T("Practice in English", "Práctica en inglés")),
        (T("Study plan: 4 or 8 weeks", "Plan de estudio: 4 u 8 semanas"), T("Week by week, with links to the lessons, a checklist you can mark, and the error notebook.", "Semana a semana, con enlaces a las lecciones, una lista que puede marcar y el cuaderno de errores."), u("plan"), T("English and Spanish", "Español e inglés")),
        (T("Official resources", "Recursos oficiales"), T("The free official materials of each test, and the trick to get the most out of each one.", "Los materiales oficiales gratuitos de cada examen y el truco para aprovechar cada uno."), u("recursos"), T("English and Spanish", "Español e inglés")),
    ]
    tj = '<ul class="tarjetas">' + "".join(f'<li><h2>{a}</h2><p>{b}</p><p><span class="idioma">{i}</span></p><a class="ir" href="{h}">{T("Open", "Abrir")} <span aria-hidden="true">→</span></a></li>' for a, b, h, i in tarjetas) + "</ul>"
    lec = '<ol class="lecciones-col">' + "".join(f'<li><span class="n">{k}</span><a href="{D.leccion(k, lang)}">{T(a, b)}</a> <span class="idioma">{T("Precalculus", "Precálculo") if t == "precalc" else T("Trigonometry", "Trigonometría")}</span></li>' for k, (a, b, t) in enumerate(D.LECCIONES, 1)) + "</ol>"
    cuerpo = f'''<h1><img src="/img/leo-saludo.svg" alt="">{T("Road to College", "Rumbo al college")}</h1>
<p class="lead">{T("For adults who have their GED, or are close, and want to start college courses that earn credit. Here you can find out which placement test you will take, practice for it, and plan your study.", "Para los adultos que ya tienen su GED, o están cerca, y quieren empezar cursos del college que dan créditos. Aquí puede averiguar qué examen de ubicación le toca, practicar para él y planificar su estudio.")}</p>
<div class="clave"><strong>{T("The best preparation is a good GED score.", "La mejor preparación es un buen puntaje en el GED.")}</strong> {T("At the City Colleges of Chicago, a GED score of 155 or more in Math and 165 or more in Reasoning Through Language Arts lets you skip the placement test for one year after the GED test date. Other colleges use other scores: check yours.", "En los City Colleges of Chicago, un puntaje de 155 o más en Matemáticas y de 165 o más en Razonamiento a través de las artes del lenguaje le evita el examen de ubicación durante un año desde la fecha del GED. Otros colleges usan otros puntajes: consulte el suyo.")} <a href="{u("examen")}#{T("exempt", "exento")}">{T("See the details", "Vea los detalles")}</a>.</div>
<p>{T("This section goes beyond the GED: it is not needed to pass the GED test. The orientation is in English and Spanish; the reading and writing practice is in English, because the college tests are in English.", "Esta sección va más allá del GED: no hace falta para aprobar el examen GED. La orientación está en español y en inglés; la práctica de lectura y escritura es en inglés, porque los exámenes del college son en inglés.")}</p>
{tj}
{bloque(T("beyond", "mas-alla"), T("Math beyond the GED: precalculus and trigonometry", "Matemáticas más allá del GED: precálculo y trigonometría"),
        "<p>" + T("The GED math levels take you up to college algebra and general education math (City Colleges Math 118, 125, and 140). If your goal is a course such as trigonometry, precalculus, or calculus, study these seven lessons too. Each one has examples, practice with hints, and a quiz.", "Los niveles de Matemáticas del GED lo llevan hasta el álgebra universitaria y las matemáticas de educación general (Math 118, 125 y 140 de los City Colleges). Si su meta es un curso como trigonometría, precálculo o cálculo, estudie también estas siete lecciones. Cada una tiene ejemplos, práctica con pistas y un quiz.") + "</p>" + lec, "c-rust")}
{bloque(T("first", "primero"), T("Before you start", "Antes de empezar"),
        "<ul><li>" + T("Talk with an advisor at your college: ask which test you need, whether you can skip it, and what courses you are aiming for.", "Hable con un consejero de su college: pregunte qué examen necesita, si puede evitarlo y a qué cursos aspira.") + "</li><li>" +
        T("Do not take the test “to see what happens.” Some tests can be taken only once a year (Reading to Write at the City Colleges).", "No presente el examen «para ver qué pasa». Algunos solo se pueden presentar una vez al año (Reading to Write en los City Colleges).") + "</li><li>" +
        T("A placement test does not decide whether you are admitted. It only decides in which course you start.", "El examen de ubicación no decide si lo admiten. Solo decide en qué curso empieza.") + "</li></ul>", "c-mustard")}'''
    escribe(f"{D.CARPETA[lang]}/index.html", pagina(lang, T("Road to College", "Rumbo al college"), cuerpo, otra("hub", lang),
            desc=T("Prepare for the college placement tests in Illinois: ALEKS, Reading to Write, and ACCUPLACER.", "Prepárese para los exámenes de ubicación de los colleges de Illinois: ALEKS, Reading to Write y ACCUPLACER."),
            migas=[(T("Road to College", "Rumbo al college"), None)], css=CSS, constructor="tools/build_college.py", main_cls="wrap col"))


# ======================================================================= ¿Qué examen me toca?
def examen(lang):
    en = lang == "en"
    T = lambda a, b: a if en else b
    u = lambda p: D.url(p, lang)
    exento = tabla(T("Ways to skip the placement test at the City Colleges of Chicago", "Formas de evitar el examen de ubicación en los City Colleges of Chicago"),
                   [T("Measure", "Medida"), T("English", "Inglés"), T("Math", "Matemáticas"), T("Valid for", "Vale")],
                   [["GED®", "165+ " + T("(Reasoning Through Language Arts)", "(Razonamiento a través de las artes del lenguaje)"), "155+", T("1 year from the test date", "1 año desde la fecha del examen")],
                    ["HiSET®", T("Reading 16+, Writing 16+, and Essay 5+", "Lectura 16+, Escritura 16+ y Ensayo 5+"), "11+", T("1 year from the test date", "1 año desde la fecha del examen")],
                    ["SAT", T("480+ Evidence-Based Reading and Writing*", "480+ en Lectura y Escritura (EBRW)*"), "530+", T("4 years", "4 años")],
                    ["ACT", T("19+ English*", "19+ en Inglés*"), "21+", T("4 years", "4 años")],
                    [T("AP, IB, or CLEP exams", "Exámenes AP, IB o CLEP"), T("Passing score", "Puntaje aprobatorio"), T("Passing score", "Puntaje aprobatorio"), T("Do not expire", "No vencen")],
                    [T("College course", "Curso universitario"), T("English 101 with C or higher", "English 101 con C o más"), T("College-level math with C or higher", "Matemáticas de nivel universitario con C o más"), "—"]])
    aleks = tabla(T("ALEKS score and first math course at the City Colleges", "Puntaje de ALEKS y primer curso de matemáticas en los City Colleges"),
                  [T("ALEKS score", "Puntaje de ALEKS"), T("Where you can start", "Dónde puede empezar")],
                  [[T("Less than 20", "Menos de 20"), T("Foundational studies (adult education)", "Estudios fundamentales (educación de adultos)")],
                   ["20–29", "Math 90 " + T("or", "o") + " Math 98"],
                   ["30–45", "Math 99, " + T("or", "o") + " Math 118 + Math 18 " + T("(college course with a support course)", "(curso universitario con un curso de apoyo)")],
                   ["46–60", "Math 118, 121, 124, 125, 140, 143 " + T("(with 46–51, Math 140 or 143 with the support course Math 40 is recommended)", "(con 46–51 se recomienda Math 140 o 143 con el curso de apoyo Math 40)")],
                   ["61–75", "Math 141, 144, 146, 204"],
                   ["76–100", "Math 207 " + T("(calculus)", "(cálculo)")]])
    rtw = tabla(T("The four parts of Reading to Write (RTW)", "Las cuatro partes del Reading to Write (RTW)"),
                [T("Part", "Parte"), T("What you do", "Qué hace"), T("Suggested time", "Tiempo sugerido")],
                [[T("1. Background", "1. Información personal"), T("Questions about you and your studies", "Preguntas sobre usted y sus estudios"), T("A few minutes", "Unos minutos")],
                 [T("2. Reading", "2. Lectura"), T("Read an article and answer comprehension questions", "Leer un artículo y responder preguntas de comprensión"), T("About 30 minutes", "Unos 30 minutos")],
                 [T("3. Essay", "3. Ensayo"), T("Read the article again and write a multi-paragraph essay in response (about five paragraphs)", "Volver a leer el artículo y escribir un ensayo de varios párrafos en respuesta (unos cinco párrafos)"), T("About 90 minutes", "Unos 90 minutos")],
                 [T("4. Self-placement", "4. Autoubicación"), T("Read the descriptions of the English courses and write a short paragraph on the level that fits you", "Leer la descripción de los cursos de inglés y escribir un párrafo corto sobre el nivel que le conviene"), T("20 to 30 minutes", "De 20 a 30 minutos")]])
    rtw_p = tabla(T("RTW score and English course at the City Colleges", "Puntaje del RTW y curso de inglés en los City Colleges"),
                  [T("RTW score", "Puntaje del RTW"), T("Placement", "Ubicación")],
                  [["6", "English 101"], ["5", T("Courses other than English 101 (ask your advisor what this means for your program)", "Cursos distintos de English 101 (pregunte a su consejero qué significa para su programa)")],
                   [T("Below 5", "Menos de 5"), T("Developmental or support courses", "Cursos de desarrollo o de apoyo")]])
    accu = tabla(T("The Next-Generation ACCUPLACER tests", "Los exámenes de ACCUPLACER (nueva generación)"),
                 [T("Test", "Examen"), T("Questions", "Preguntas"), T("What it measures", "Qué mide")],
                 [["Reading", "20", T("Main idea, details, inference, author’s purpose, vocabulary in context, comparing two texts", "Idea principal, detalles, inferencias, propósito del autor, vocabulario en contexto, comparación de dos textos")],
                  ["Writing", T("25 (5 passages × 5)", "25 (5 textos × 5)"), T("Revising and editing: development, organization, word choice, sentence structure, usage, punctuation", "Revisar y corregir: desarrollo, organización, elección de palabras, estructura de la oración, uso, puntuación")],
                  ["Arithmetic", "20", T("Whole numbers, fractions, decimals, percents, number sense", "Números enteros, fracciones, decimales, porcentajes, sentido numérico")],
                  [T("Quantitative Reasoning, Algebra, and Statistics (QAS)", "Quantitative Reasoning, Algebra, and Statistics (QAS)"), "20", T("Rational numbers, ratios, equations, linear functions, probability, statistics, geometry", "Números racionales, razones, ecuaciones, funciones lineales, probabilidad, estadística, geometría")],
                  [T("Advanced Algebra and Functions (AAF)", "Advanced Algebra and Functions (AAF)"), "20", T("Linear, quadratic, polynomial, exponential, and logarithmic functions; trigonometry", "Funciones lineales, cuadráticas, polinómicas, exponenciales y logarítmicas; trigonometría")],
                  ["WritePlacer", T("1 essay", "1 ensayo"), T("A written argument, scored from 1 to 8", "Un texto argumentativo, calificado de 1 a 8")]])
    secc = [
        (T("exempt", "exento"), T("1. Do you need a placement test?", "1. ¿Necesita examen de ubicación?"),
         "<p>" + T("Maybe not. Illinois community colleges must use <strong>multiple measures</strong> to place students, so a good GED score, a high school GPA, or other test scores can place you in college courses without a placement test. These are the measures of the City Colleges of Chicago:", "Quizás no. Los community colleges de Illinois deben usar <strong>medidas múltiples</strong> para ubicar a los estudiantes, así que un buen puntaje del GED, el promedio de la secundaria u otros exámenes pueden ubicarlo en cursos universitarios sin examen de ubicación. Estas son las medidas de los City Colleges of Chicago:") + "</p>" + exento +
         "<p>" + T("* With SAT 480–539 or ACT 19–20 in English, the City Colleges may also ask you to take the Reading to Write test during enrollment. Bring an official record of your scores.", "* Con SAT de 480 a 539 o ACT de 19 o 20 en inglés, los City Colleges pueden pedirle además el examen Reading to Write al inscribirse. Lleve el comprobante oficial de sus puntajes.") + "</p>"
         + '<div class="clave">' + T("<strong>Your GED score counts for only one year.</strong> If you plan to go to college, enroll within a year of your GED test, or you may have to take the placement test.", "<strong>Su puntaje del GED vale solo un año.</strong> Si piensa ir al college, inscríbase dentro del año siguiente a su examen GED; si no, puede que tenga que presentar el examen de ubicación.") + "</div>", "c-teal"),
        ("aleks", T("2. Math at the City Colleges: ALEKS", "2. Matemáticas en los City Colleges: ALEKS"),
         "<ul><li>" + T("<strong>ALEKS PPL</strong> (Placement, Preparation and Learning) is an online test that adapts to you: each answer decides the next question. It has up to about 30 questions.", "<strong>ALEKS PPL</strong> (Placement, Preparation and Learning) es un examen en línea que se adapta a usted: cada respuesta decide la pregunta siguiente. Tiene hasta unas 30 preguntas.") + "</li><li>" +
         T("<strong>You type the answers; there are no answer choices.</strong> Have paper and a pencil.", "<strong>Usted escribe las respuestas; no hay opciones para elegir.</strong> Tenga papel y lápiz.") + "</li><li>" +
         T("<strong>No calculator of your own.</strong> When a question allows one, ALEKS shows a calculator on the screen.", "<strong>Sin calculadora propia.</strong> Cuando una pregunta la permite, ALEKS muestra una calculadora en la pantalla.") + "</li><li>" +
         T("It has no time limit, and the first attempt can be taken from home. You may take <strong>up to 5 attempts in a year</strong>; between attempts, you work in the <strong>Prep and Learning Module</strong>, which teaches what you missed. Ask whether your later attempts must be at a Testing Center.", "No tiene límite de tiempo y el primer intento se puede hacer desde casa. Puede hacer <strong>hasta 5 intentos en un año</strong>; entre un intento y otro, trabaja en el <strong>módulo de preparación y aprendizaje</strong> (Prep and Learning Module), que le enseña lo que falló. Pregunte si los intentos siguientes deben hacerse en un Testing Center.") + "</li><li>" +
         T("The math placement is valid for 18 months.", "La ubicación de matemáticas vale 18 meses.") + "</li></ul>" + aleks +
         f'<p><a href="{u("diagnostico")}">{T("Practice with the LearnGED math diagnostic", "Practique con el diagnóstico de matemáticas de LearnGED")} →</a></p>', "c-rust"),
        ("rtw", T("3. English at the City Colleges: Reading to Write (RTW)", "3. Inglés en los City Colleges: Reading to Write (RTW)"),
         "<ul><li>" + T("It is the City Colleges’ own English test. It is taken <strong>in person, at a City Colleges Testing Center</strong>, in one sitting: you cannot save and come back. Plan for <strong>about three hours</strong>.", "Es el examen de inglés propio de los City Colleges. Se presenta <strong>en persona, en un Testing Center de los City Colleges</strong>, en una sola sesión: no se puede guardar y volver después. Calcule <strong>unas tres horas</strong>.") + "</li><li>" +
         T("<strong>You can take it only once per calendar year</strong>, and the result is valid for up to two years. Prepare before you go.", "<strong>Solo se puede presentar una vez por año calendario</strong>, y el resultado vale hasta dos años. Prepárese antes de ir.") + "</li><li>" +
         T("You get your English placement in your student portal 24 to 72 hours after the test.", "Recibe su ubicación de inglés en su portal de estudiante entre 24 y 72 horas después del examen.") + "</li></ul>" + rtw + rtw_p +
         '<div class="ojo">' + T("The essay answers the article: what its main idea is, why the author wrote it, and what you think, using the article and your own experience. It is not a summary.", "El ensayo responde al artículo: cuál es su idea principal, por qué lo escribió el autor y qué opina usted, con el artículo y su propia experiencia. No es un resumen.") + "</div>" +
         f'<p><a href="{u("rtw")}">{T("Practice Reading to Write (in English)", "Practique el Reading to Write (en inglés)")} →</a></p>', "c-mustard"),
        ("accuplacer", T("4. Other colleges in Illinois: ACCUPLACER", "4. Otros colleges de Illinois: ACCUPLACER"),
         "<p>" + T("Many other community colleges in Illinois use <strong>ACCUPLACER</strong>, from the College Board (for example, Illinois Central College, Illinois Valley, Parkland, Lewis and Clark, and Southeastern Illinois). Others use ALEKS (for example, the College of DuPage) or their own test. Ask your college which tests you will take.", "Muchos otros community colleges de Illinois usan <strong>ACCUPLACER</strong>, del College Board (por ejemplo, Illinois Central College, Illinois Valley, Parkland, Lewis and Clark y Southeastern Illinois). Otros usan ALEKS (por ejemplo, el College of DuPage) o un examen propio. Pregunte en su college qué exámenes le tocan.") + "</p>" + accu +
         "<ul><li>" + T("The multiple-choice tests have <strong>no time limit</strong> and are adaptive. Scores go from 200 to 300.", "Los exámenes de opción múltiple <strong>no tienen límite de tiempo</strong> y son adaptativos. Los puntajes van de 200 a 300.") + "</li><li>" +
         T("<strong>Each college sets its own cut scores.</strong> The same score can place you in different courses at two colleges.", "<strong>Cada college fija sus propios puntajes de corte.</strong> El mismo puntaje puede ubicarlo en cursos distintos en dos colleges.") + "</li><li>" +
         T("In math, a calculator appears on the screen only for some questions.", "En matemáticas, la calculadora aparece en la pantalla solo en algunas preguntas.") + "</li></ul>" +
         f'<p><a href="{u("writing")}">{T("Practice the Writing test (in English)", "Practique el examen de Writing (en inglés)")} →</a></p>', "c-navy"),
        ("ley", T("5. Illinois law is on your side", "5. La ley de Illinois lo respalda"),
         "<p>" + T("Since 2021, the <strong>Developmental Education Reform Act</strong> requires every Illinois community college to place students with multiple measures, such as the high school GPA, GED or HiSET scores, SAT or ACT scores, and placement tests. Colleges must post their placement policy on their website, and they may accept lower scores than the state recommendations.", "Desde 2021, la <strong>Ley de Reforma de la Educación de Desarrollo</strong> (Developmental Education Reform Act) obliga a todos los community colleges de Illinois a ubicar a los estudiantes con medidas múltiples, como el promedio de la secundaria, los puntajes del GED o del HiSET, el SAT o el ACT y los exámenes de ubicación. Los colleges deben publicar su política de ubicación en su sitio web y pueden aceptar puntajes más bajos que los que recomienda el estado.") + "</p>" +
         "<p>" + T("Many colleges also offer <strong>co-requisite courses</strong>: you take the college course and, at the same time, a support course. That way you do not lose a semester in courses without credit. Ask about them.", "Muchos colleges ofrecen además <strong>cursos co-requisito</strong>: usted toma el curso universitario y, al mismo tiempo, un curso de apoyo. Así no pierde un semestre en cursos sin crédito. Pregunte por ellos.") + "</p>", "c-olive"),
        (T("checklist", "lista"), T("6. What to do now", "6. Qué hacer ahora"),
         "<ol><li>" + T("Find your GED score report and look at your Math and RLA scores.", "Busque su informe de puntajes del GED y mire los de Matemáticas y Artes del lenguaje.") + "</li><li>" +
         T("Ask your college (Testing Center or advisor) which measures and tests apply to you, and write down the date of your GED test.", "Pregunte en su college (Testing Center o consejero) qué medidas y exámenes le corresponden, y anote la fecha de su examen GED.") + "</li><li>" +
         f'{T("If you need a test, take the ", "Si necesita examen, haga el ")}<a href="{u("diagnostico")}">{T("math diagnostic", "diagnóstico de matemáticas")}</a>{T(" and choose a ", " y elija un ")}<a href="{u("plan")}">{T("4- or 8-week plan", "plan de 4 u 8 semanas")}</a>.</li><li>' +
         f'{T("Read the ", "Lea los ")}<a href="{u("recursos")}">{T("official resources", "recursos oficiales")}</a>{T(" of your test, with their tricks.", " de su examen, con sus trucos.")}</li><li>' +
         T("Take the test when your practice results are steady, not before.", "Presente el examen cuando sus resultados de práctica sean estables, no antes.") + "</li></ol>"
         + '<div class="ojo">' + T("Scores, courses, and rules change, and each college decides its own. Always confirm them with your college’s advisor or Testing Center.", "Los puntajes, los cursos y las reglas cambian, y cada college decide los suyos. Confírmelos siempre con el consejero o el Testing Center de su college.") + "</div>", "c-teal"),
    ]
    cuerpo = (f'<h1><img src="/img/leo-piensa.svg" alt="">{T("Which test will I take?", "¿Qué examen me toca?")}</h1>'
              f'<p class="lead">{T("The placement tests of the colleges in Illinois, explained step by step.", "Los exámenes de ubicación de los colleges de Illinois, explicados paso a paso.")} <span class="fecha">{T(*REVISADO)}</span></p>'
              + D.infografia("ubicacion", lang)
              + indice([(a, t.split(". ", 1)[1]) for a, t, _, _ in secc] + [(T("sources", "fuentes"), T("Sources", "Fuentes"))])
              + "".join(bloque(a, t, c, col, T) for a, t, c, col in secc) + fuentes(T))
    escribe(f"{D.CARPETA[lang]}/{D.ARCH['examen'][0 if en else 1]}", pagina(lang, T("Which test will I take?", "¿Qué examen me toca?"), cuerpo, otra("examen", lang),
            desc=T("ALEKS, Reading to Write, and ACCUPLACER: the college placement tests in Illinois.", "ALEKS, Reading to Write y ACCUPLACER: los exámenes de ubicación de los colleges de Illinois."),
            migas=[(T("Road to College", "Rumbo al college"), u("hub")), (T("Which test will I take?", "¿Qué examen me toca?"), None)], css=CSS, constructor="tools/build_college.py", main_cls="wrap col"))


# ======================================================================= plan de estudio
def plan(lang):
    en = lang == "en"
    T = lambda a, b: a if en else b
    u = lambda p: D.url(p, lang)
    M = lambda n, l: D.mate(n, l, lang)
    A = {a[0]: a for a in D.AREAS}

    def area(k):   # tarea de estudio de un área del diagnóstico
        a = A[k]
        links = ", ".join(f'<a href="{M(n, l)}">{T("Level", "Nivel")} {n} · {l.replace("-", ".")}</a>' for n, l in a[3])
        extra = ", ".join(f'<a href="{D.leccion(c, lang)}">{T("Road to College", "Rumbo al college")} {c}</a>' for c in a[4])
        return ("m", T(f"<strong>{a[1]}.</strong> Lessons: ", f"<strong>{a[2]}.</strong> Lecciones: ") + links + (", " + extra if extra else "") + T(". Do the practice page of each one.", ". Haga la práctica de cada una."))

    diag = ("m", T(f'Take the <a href="{u("diagnostico")}">math diagnostic</a> and save your plan (print it or email it).', f'Haga el <a href="{u("diagnostico")}">diagnóstico de matemáticas</a> y guarde su plan (imprímalo o envíelo por correo).'))
    diag2 = ("m", T(f'Take the <a href="{u("diagnostico")}">math diagnostic</a> again and compare it with the first one.', f'Repita el <a href="{u("diagnostico")}">diagnóstico de matemáticas</a> y compárelo con el primero.'))
    leer = ("e", T(f'Read <a href="{u("examen")}">Which test will I take?</a> and ask your college which tests apply to you.', f'Lea <a href="{u("examen")}">¿Qué examen me toca?</a> y pregunte en su college qué exámenes le corresponden.'))
    cuaderno = ("x", T('Start your <a href="#notebook">error notebook</a>: every mistake goes in it.', 'Empiece su <a href="#cuaderno">cuaderno de errores</a>: cada error va ahí.'))
    rtw1 = ("e", T(f'<a href="{u("rtw")}">Reading to Write practice</a>: read one article and answer the questions (no essay yet).', f'<a href="{u("rtw")}">Práctica de Reading to Write</a>: lea un artículo y responda las preguntas (todavía sin ensayo).'))
    rtw2 = ("e", T(f'<a href="{u("rtw")}">Reading to Write practice</a>: plan an essay (outline only) for another article.', f'<a href="{u("rtw")}">Práctica de Reading to Write</a>: planifique un ensayo (solo el esquema) para otro artículo.'))
    rtw3 = ("e", T(f'<a href="{u("rtw")}">Reading to Write practice</a>: write a complete essay in 90 minutes and score it with the guide.', f'<a href="{u("rtw")}">Práctica de Reading to Write</a>: escriba un ensayo completo en 90 minutos y califíquelo con la guía.'))
    wr = lambda n: ("e", T(f'<a href="{u("writing")}">Writing practice</a>: set {n}.', f'<a href="{u("writing")}">Práctica de Writing</a>: serie {n}.'))
    lee = ("e", T(f'English reading: <a href="{D.rla(3, "4-1")}">inference</a> and <a href="{D.rla(3, "4-2")}">text evidence</a> (Language arts, Level 3).', f'Lectura en inglés: <a href="{D.rla(3, "4-1")}">inferencias</a> y <a href="{D.rla(3, "4-2")}">evidencia del texto</a> (Language arts, nivel 3).'))
    edita = ("e", T(f'English editing: <a href="{D.rla(4, "1-1")}">modifiers</a>, <a href="{D.rla(4, "1-2")}">parallel structure</a>, <a href="{D.rla(4, "2-3")}">transitions</a> (Language arts, Level 4).', f'Corrección en inglés: <a href="{D.rla(4, "1-1")}">modificadores</a>, <a href="{D.rla(4, "1-2")}">estructura paralela</a>, <a href="{D.rla(4, "2-3")}">transiciones</a> (Language arts, nivel 4).'))
    ensayo = ("e", T(f'Essay writing: <a href="{D.rla(4, "7-2")}">planning and writing</a> and <a href="{D.rla(4, "7-3")}">revising with a rubric</a> (Language arts, Level 4).', f'Escritura del ensayo: <a href="{D.rla(4, "7-2")}">planificar y escribir</a> y <a href="{D.rla(4, "7-3")}">revisar con una rúbrica</a> (Language arts, nivel 4).'))
    repaso = ("x", T('Review your error notebook: redo every problem without looking at the solution.', 'Repase su cuaderno de errores: rehaga cada problema sin mirar la solución.'))
    recursos = ("x", T(f'Read the <a href="{u("recursos")}">official resources</a> of your test and do their sample questions.', f'Lea los <a href="{u("recursos")}">recursos oficiales</a> de su examen y haga sus preguntas de muestra.'))
    cita = ("x", T("Schedule your test (or your first ALEKS attempt) for the next week, and rest the day before.", "Programe su examen (o su primer intento de ALEKS) para la semana siguiente y descanse el día anterior."))
    trig = ("m", T(f'Optional, if you aim for trigonometry or calculus: <a href="{D.leccion(5, lang)}">Road to College 5</a> to <a href="{D.leccion(7, lang)}">7</a>.', f'Opcional, si aspira a trigonometría o cálculo: <a href="{D.leccion(5, lang)}">Rumbo al college 5</a> a <a href="{D.leccion(7, lang)}">7</a>.'))

    P4 = [(T("Week 1 · Where am I?", "Semana 1 · ¿Dónde estoy?"), [leer, diag, cuaderno, area("A"), area("B"), rtw1]),
          (T("Week 2 · Lines, functions, and polynomials", "Semana 2 · Rectas, funciones y polinomios"), [area("C"), area("D"), area("E"), lee, wr(1), rtw2]),
          (T("Week 3 · Quadratics, rational expressions, radicals, and logarithms", "Semana 3 · Cuadráticas, expresiones racionales, radicales y logaritmos"), [area("F"), area("G"), area("H"), area("I"), edita, wr(2), rtw3]),
          (T("Week 4 · Geometry, review, and test day", "Semana 4 · Geometría, repaso y el día del examen"), [area("J"), diag2, repaso, ensayo, wr(3), recursos, cita])]
    P8 = [(T("Week 1 · Where am I?", "Semana 1 · ¿Dónde estoy?"), [leer, diag, cuaderno, area("A")]),
          (T("Week 2 · Equations and inequalities", "Semana 2 · Ecuaciones y desigualdades"), [area("B"), rtw1]),
          (T("Week 3 · Lines, systems, and functions", "Semana 3 · Rectas, sistemas y funciones"), [area("C"), area("D"), lee]),
          (T("Week 4 · Polynomials and factoring", "Semana 4 · Polinomios y factorización"), [area("E"), wr(1), rtw2]),
          (T("Week 5 · Quadratics and rational expressions", "Semana 5 · Cuadráticas y expresiones racionales"), [area("F"), area("G"), edita, wr(2)]),
          (T("Week 6 · Radicals, exponentials, and logarithms", "Semana 6 · Radicales, exponenciales y logaritmos"), [area("H"), area("I"), rtw3]),
          (T("Week 7 · Geometry and trigonometry", "Semana 7 · Geometría y trigonometría"), [area("J"), trig, ensayo, wr(3)]),
          (T("Week 8 · Review and test day", "Semana 8 · Repaso y el día del examen"), [diag2, repaso, recursos, rtw3, cita])]
    ETQ = {"m": ("m", T("Math", "Matemáticas")), "e": ("en", T("English", "Inglés")), "x": ("m", T("Both", "Ambos"))}

    def semanas(pid, P):
        out = ""
        for i, (tit, tareas) in enumerate(P, 1):
            lis = "".join(f'<li><label><input type="checkbox" data-id="{pid}-{i}-{j}"><span><span class="etq {"en" if t == "e" else ""}">{ETQ[t][1]}</span> {txt}</span></label></li>' for j, (t, txt) in enumerate(tareas, 1))
            out += f'<details class="semana" id="{pid}-s{i}"{" open" if i == 1 else ""}><summary>{tit}</summary><div class="cuerpo"><ul class="tareas">{lis}</ul></div></details>'
        return f'<div class="plan" id="{pid}"{"" if pid == "p4" else " hidden"}>{out}</div>'

    cuaderno_tabla = tabla(T("Error notebook: one row per mistake", "Cuaderno de errores: una fila por cada error"),
                           [T("Date and lesson", "Fecha y lección"), T("The problem", "El problema"), T("What I did wrong", "Qué hice mal"), T("Why it is wrong", "Por qué está mal"), T("The right way", "La forma correcta"), T("Redone? (date)", "¿Lo rehíce? (fecha)")],
                           [["", "", "", "", "", ""] for _ in range(4)], th_fila=False)
    cuerpo = f'''<h1><img src="/img/leo-pista.svg" alt="">{T("Study plan: 4 or 8 weeks", "Plan de estudio: 4 u 8 semanas")}</h1>
<p class="lead">{T("Choose the plan that fits your time. Both cover the same topics; the 8-week plan goes more slowly and leaves room for review.", "Elija el plan que se ajusta a su tiempo. Los dos cubren los mismos temas; el de 8 semanas va más despacio y deja tiempo para repasar.")}</p>
{indice([("plan", T("The plan", "El plan")), (T("notebook", "cuaderno"), T("Error notebook", "Cuaderno de errores")), (T("tips", "consejos"), T("How to study", "Cómo estudiar"))])}
<section class="bloque" id="plan"><h2>{T("The plan", "El plan")}</h2>
<ul><li>{T("<strong>4 weeks</strong>: about 8 to 10 hours a week. For you if you finished Level 4 of math recently.", "<strong>4 semanas</strong>: unas 8 a 10 horas por semana. Para usted si terminó hace poco el Nivel 4 de Matemáticas.")}</li>
<li>{T("<strong>8 weeks</strong>: about 4 to 6 hours a week. For you if you work, if it has been a while since the GED, or if the diagnostic showed several weak areas.", "<strong>8 semanas</strong>: unas 4 a 6 horas por semana. Para usted si trabaja, si hace tiempo que hizo el GED o si el diagnóstico mostró varias áreas débiles.")}</li>
<li>{T("If your college gave you only one test (math or English), do only the tasks marked with it. If you do not need the test at all, see “Which test will I take?”", "Si su college le pidió un solo examen (matemáticas o inglés), haga solo las tareas marcadas con él. Si no necesita examen, vea «¿Qué examen me toca?».")}</li></ul>
<div class="selector no-imprimir" role="group" aria-label="{T("Choose a plan", "Elija un plan")}"><button type="button" data-plan="p4" aria-pressed="true">{T("4-week plan", "Plan de 4 semanas")}</button><button type="button" data-plan="p8" aria-pressed="false">{T("8-week plan", "Plan de 8 semanas")}</button></div>
<p class="progreso-plan" id="progreso" aria-live="polite"></p>
{semanas("p4", P4)}{semanas("p8", P8)}
<p class="fecha no-imprimir">{T("Your checkmarks are saved only in this browser.", "Sus marcas se guardan solo en este navegador.")}</p>
<div class="fila-btn no-imprimir"><button type="button" class="btn" onclick="window.print()">🖨️ {T("Print the plan", "Imprimir el plan")}</button></div>
<a class="arriba" href="#main">↑ {T("Back to top", "Volver arriba")}</a></section>
<section class="bloque c-rust" id="{T("notebook", "cuaderno")}"><h2>{T("The error notebook", "El cuaderno de errores")}</h2>
<p>{T("The students who improve the most are not the ones who make fewer mistakes, but the ones who learn from each one. Use a notebook (or the table below, printed) with these steps:", "Los estudiantes que más mejoran no son los que se equivocan menos, sino los que aprenden de cada error. Use un cuaderno (o la tabla de abajo, impresa) con estos pasos:")}</p>
<ol><li>{T("<strong>Copy the problem</strong> exactly as it was.", "<strong>Copie el problema</strong> tal como estaba.")}</li>
<li>{T("<strong>Write what you did</strong> and find the exact step where it went wrong.", "<strong>Escriba lo que hizo</strong> y busque el paso exacto donde se equivocó.")}</li>
<li>{T("<strong>Explain why it is wrong</strong>, in your own words: “I added the denominators,” “I forgot the negative sign.”", "<strong>Explique por qué está mal</strong>, con sus palabras: «sumé los denominadores», «olvidé el signo negativo».")}</li>
<li>{T("<strong>Solve it again</strong> the right way, and check the answer: substitute it in the equation, or estimate.", "<strong>Resuélvalo otra vez</strong> de la forma correcta y compruebe la respuesta: sustitúyala en la ecuación o estime.")}</li>
<li>{T("In reading and writing questions, <strong>say why each wrong option is wrong</strong>, not only why the right one is right.", "En las preguntas de lectura y escritura, <strong>diga por qué cada opción incorrecta está mal</strong>, no solo por qué la correcta está bien.")}</li>
<li>{T("<strong>Redo it a week later</strong> without looking. If you get it right, mark it as learned.", "<strong>Rehágalo una semana después</strong> sin mirar. Si le sale bien, márquelo como aprendido.")}</li></ol>
{cuaderno_tabla}
<a class="arriba" href="#main">↑ {T("Back to top", "Volver arriba")}</a></section>
<section class="bloque c-mustard" id="{T("tips", "consejos")}"><h2>{T("How to study", "Cómo estudiar")}</h2>
<ul><li>{T("Short and frequent beats long and rare: an hour a day is better than six hours on Saturday.", "Poco y seguido es mejor que mucho y de vez en cuando: una hora diaria rinde más que seis horas el sábado.")}</li>
<li>{T("Practice without a calculator, as on ALEKS. Use it only when the practice says so.", "Practique sin calculadora, como en ALEKS. Úsela solo cuando la práctica lo indique.")}</li>
<li>{T("In English, read something every day: a news article, an instruction sheet, a letter from work. Underline the main idea.", "En inglés, lea algo cada día: una noticia, unas instrucciones, una carta del trabajo. Subraye la idea principal.")}</li>
<li>{T("If you have a teacher, show them your plan and your error notebook every week.", "Si tiene profesor, muéstrele su plan y su cuaderno de errores cada semana.")}</li></ul>
<a class="arriba" href="#main">↑ {T("Back to top", "Volver arriba")}</a></section>'''
    js = '''<script>
(function(){
  function get(k){try{return localStorage.getItem(k);}catch(e){return null;}}
  function set(k,v){try{localStorage.setItem(k,v);}catch(e){}}
  var CL='learnged-college-plan', marcas={}; try{marcas=JSON.parse(get(CL+'-marcas')||'{}');}catch(e){}
  var bs=document.querySelectorAll('.selector button');
  function cuenta(){ var p=document.querySelector('.plan:not([hidden])'), c=p.querySelectorAll('input'), n=0; c.forEach(function(x){if(x.checked)n++;});
    document.getElementById('progreso').textContent=''' + T("n+' of '+c.length+' tasks done'", "n+' de '+c.length+' tareas hechas'") + '''; }
  function elige(id){ bs.forEach(function(b){b.setAttribute('aria-pressed',String(b.dataset.plan===id));}); document.querySelectorAll('.plan').forEach(function(p){p.hidden=p.id!==id;}); set(CL,id); cuenta(); }
  bs.forEach(function(b){b.addEventListener('click',function(){elige(b.dataset.plan);});});
  document.querySelectorAll('.plan input').forEach(function(x){ x.checked=!!marcas[x.dataset.id]; x.addEventListener('change',function(){marcas[x.dataset.id]=x.checked; set(CL+'-marcas',JSON.stringify(marcas)); cuenta();}); });
  var h=(location.hash||'').slice(1); elige(h==='p8'||h==='p4'?h:(get(CL)==='p8'?'p8':'p4'));
})();
</script>'''
    escribe(f"{D.CARPETA[lang]}/{D.ARCH['plan'][0 if en else 1]}", pagina(lang, T("Study plan: 4 or 8 weeks", "Plan de estudio: 4 u 8 semanas"), cuerpo, otra("plan", lang),
            desc=T("A 4- or 8-week plan to prepare for the college placement tests, with an error notebook.", "Un plan de 4 u 8 semanas para prepararse para los exámenes de ubicación, con cuaderno de errores."),
            migas=[(T("Road to College", "Rumbo al college"), u("hub")), (T("Study plan", "Plan de estudio"), None)], css=CSS, scripts=js, constructor="tools/build_college.py", main_cls="wrap col"))


# ======================================================================= recursos oficiales
def recursos(lang):
    en = lang == "en"
    T = lambda a, b: a if en else b
    u = lambda p: D.url(p, lang)
    R = [
        ("aleks", "ALEKS (City Colleges of Chicago)", [
            ("https://www.ccc.edu/services/Documents/Testing_Documents/ALEKS_Math_Placement_Prep.pdf", T("ALEKS Preparation, Placement and Learning (City Colleges)", "ALEKS Preparation, Placement and Learning (City Colleges)"),
             T("How the test works at the City Colleges and which course each score opens.", "Cómo funciona el examen en los City Colleges y qué curso abre cada puntaje."),
             T("<strong>The trick:</strong> use “I don’t know” only when you truly have no idea how to start. ALEKS believes you: if you skip a topic you partly know, it stops asking about everything that builds on it, and your score goes down. If you know something, try it.", "<strong>El truco:</strong> use «I don’t know» (no sé) solo cuando de verdad no sepa ni cómo empezar. ALEKS le cree: si salta un tema que conoce a medias, deja de preguntarle todo lo que se apoya en él, y su puntaje baja. Si sabe algo, inténtelo.")),
            ("https://www.ccc.edu/wp-content/uploads/ALEKS_FAQS.pdf", T("ALEKS FAQs (City Colleges)", "Preguntas frecuentes de ALEKS (City Colleges)"),
             T("Attempts, the Prep and Learning Module, and the score table.", "Intentos, módulo de preparación y aprendizaje, y tabla de puntajes."),
             T("<strong>The trick:</strong> you have up to five attempts. Treat the first one as a real test, then spend real time in the Prep and Learning Module before the next one: it teaches exactly the topics you missed. Retaking without studying rarely raises the score.", "<strong>El truco:</strong> tiene hasta cinco intentos. Tome el primero como un examen de verdad y después dedique tiempo de verdad al módulo de preparación antes del siguiente: le enseña justo los temas que falló. Repetir sin estudiar casi nunca sube el puntaje.")),
        ]),
        ("rtw", "Reading to Write (City Colleges of Chicago)", [
            ("https://ccc.edu/wp-content/uploads/Documents_RTW-PREP-PACKET-FINAL-Rev102124.pdf", T("RTW Prep Packet (City Colleges, October 2024)", "Paquete de preparación del RTW (City Colleges, octubre de 2024)"),
             T("What to expect, a sample article, sample essays, and tips.", "Qué esperar, un artículo de muestra, ensayos de muestra y consejos."),
             T("<strong>The trick:</strong> read the sample essays and compare the strong one with the weak one. The difference is almost never the vocabulary: it is that the strong essay answers the article (its main idea and purpose) and supports each point with an example.", "<strong>El truco:</strong> lea los ensayos de muestra y compare el fuerte con el débil. La diferencia casi nunca está en el vocabulario: está en que el ensayo fuerte responde al artículo (su idea principal y su propósito) y apoya cada punto con un ejemplo.")),
            ("https://ccc.edu/wp-content/uploads/wright_departments_Documents_Early-College_RTW-Overview.pdf", T("RTW overview (City Colleges)", "Presentación del RTW (City Colleges)"),
             T("The four parts and the suggested time for each.", "Las cuatro partes y el tiempo sugerido para cada una."),
             T("<strong>The trick:</strong> it is one sitting of about three hours, and you can take it only once a year. Eat before you go, and divide the 90 minutes of the essay: 15 to plan, 60 to write, 15 to revise. Take the self-placement part seriously: describe your real strengths and needs.", "<strong>El truco:</strong> es una sola sesión de unas tres horas y solo se puede presentar una vez al año. Coma antes de ir y reparta los 90 minutos del ensayo: 15 para planificar, 60 para escribir y 15 para revisar. Tome en serio la parte de autoubicación: describa sus fortalezas y necesidades reales.")),
        ]),
        ("accuplacer", "ACCUPLACER (College Board)", [
            ("https://accuplacer.collegeboard.org/", T("ACCUPLACER official site: free practice tests and sample questions", "Sitio oficial de ACCUPLACER: pruebas de práctica y preguntas de muestra gratuitas"),
             T("Free official practice (you create a free account) and printable sample questions for every test.", "Práctica oficial gratuita (se crea una cuenta gratis) y preguntas de muestra imprimibles para cada examen."),
             T("<strong>The trick:</strong> there is no time limit, so do not rush. The test is adaptive: the first questions decide the level of the rest, so give them your full attention. Before you go, ask your college which of the tests you will take (Reading, Writing, QAS, AAF, Arithmetic, WritePlacer).", "<strong>El truco:</strong> no hay límite de tiempo, así que no se apure. El examen es adaptativo: las primeras preguntas deciden el nivel de las demás, así que présteles toda su atención. Antes de ir, pregunte en su college cuáles de los exámenes le tocan (Reading, Writing, QAS, AAF, Arithmetic, WritePlacer).")),
        ]),
        ("ged", T("Your GED score", "Su puntaje del GED"), [
            ("https://ged.com/", T("GED.com: your score report", "GED.com: su informe de puntajes"),
             T("Your scores and your official transcript, in your GED.com account.", "Sus puntajes y su certificado oficial de notas, en su cuenta de GED.com."),
             T("<strong>The trick:</strong> at the City Colleges, 155+ in Math and 165+ in RLA place you in college courses without a test, but only for one year from the test date. Send your official transcript to the college as soon as you enroll.", "<strong>El truco:</strong> en los City Colleges, 155+ en Matemáticas y 165+ en Artes del lenguaje lo ubican en cursos universitarios sin examen, pero solo durante un año desde la fecha del examen. Envíe su certificado oficial al college en cuanto se inscriba.")),
        ]),
        ("learnged", "LearnGED", [
            (u("diagnostico"), T("LearnGED math diagnostic (ALEKS style)", "Diagnóstico de matemáticas de LearnGED (estilo ALEKS)"),
             T("Thirty typed-answer questions and a personal study plan.", "Treinta preguntas de respuesta escrita y un plan de estudio personal."),
             T("<strong>The trick:</strong> take it without a calculator and without help, as on the real test. Its value is the plan it gives you, not the score.", "<strong>El truco:</strong> hágalo sin calculadora y sin ayuda, como el examen real. Su valor está en el plan que le da, no en el puntaje.")),
            (u("rtw"), T("Reading to Write practice (in English)", "Práctica de Reading to Write (en inglés)"),
             T("Original articles with questions and an essay scored with a 1–6 guide.", "Artículos originales con preguntas y un ensayo calificado con una guía de 1 a 6."),
             T("<strong>The trick:</strong> write the essay with the clock running (90 minutes) at least twice before the real test.", "<strong>El truco:</strong> escriba el ensayo con el reloj en marcha (90 minutos) al menos dos veces antes del examen real.")),
        ]),
    ]
    secc = ""
    for bid, tit, items in R:
        cuerpo = "".join(f'<div class="recurso"><p><a href="{h}"{"" if h.startswith("/") else " target=\"_blank\" rel=\"noopener noreferrer\""}><strong>{n}</strong></a></p><p>{d}</p><p class="truco">{t}</p></div>' for h, n, d, t in items)
        secc += bloque(bid, tit, cuerpo, "", T)
    cuerpo = (f'<h1><img src="/img/leo-bien.svg" alt="">{T("Official resources", "Recursos oficiales")}</h1>'
              f'<p class="lead">{T("The free official materials of each test are the best practice, because they are made by the people who write the test. Each one has its trick.", "Los materiales oficiales gratuitos de cada examen son la mejor práctica, porque los hacen quienes escriben el examen. Cada uno tiene su truco.")} <span class="fecha">{T(*REVISADO)}</span></p>'
              + indice([(b, t) for b, t, _ in R]) + secc +
              '<p class="ojo">' + T("The official documents are in English. Links outside LearnGED open in a new tab; if one stops working, search for its title on the college’s website.", "Los documentos oficiales están en inglés. Los enlaces fuera de LearnGED se abren en una pestaña nueva; si alguno deja de funcionar, busque su título en el sitio del college.") + "</p>")
    escribe(f"{D.CARPETA[lang]}/{D.ARCH['recursos'][0 if en else 1]}", pagina(lang, T("Official resources", "Recursos oficiales"), cuerpo, otra("recursos", lang),
            desc=T("Free official resources for ALEKS, Reading to Write, and ACCUPLACER, each with its trick.", "Recursos oficiales gratuitos de ALEKS, Reading to Write y ACCUPLACER, cada uno con su truco."),
            migas=[(T("Road to College", "Rumbo al college"), u("hub")), (T("Official resources", "Recursos oficiales"), None)], css=CSS, constructor="tools/build_college.py", main_cls="wrap col"))


if __name__ == "__main__":
    for lang in ("en", "es"):
        hub(lang); examen(lang); plan(lang); recursos(lang)
