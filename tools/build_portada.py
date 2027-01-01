"""LearnGED · Portada (index.html y es/index.html) con tres acordeones: Construya sus bases, Prepárese para el GED y Practique.
Cada acordeón agrupa las materias en filas con botones horizontales. Los enlaces a páginas que todavía no existen se muestran
como «Próximamente» con enlace al plan. El acordeón abierto se recuerda en el navegador; un enlace con #bases, #ged o #practica
(o #foundation, #ged, #practice) abre el acordeón correspondiente.
Uso: python3 tools/build_portada.py   (después de crear páginas nuevas, para que aparezcan sus botones)
"""
import os, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CIEN = [("The scientific method", "El método científico", "The scientific method and research design", "El método científico y el diseño de investigación"),
        ("Data and numbers", "Datos y números", "Quantitative reasoning in science", "Razonamiento cuantitativo en ciencias"),
        ("The cell and the body", "La célula y el cuerpo", "Life science I: the cell, energy, and the human body", "Ciencias de la vida I: célula, energía y cuerpo humano"),
        ("Heredity and evolution", "Herencia y evolución", "Life science II: heredity, evolution, and ecosystems", "Ciencias de la vida II: herencia, evolución y ecosistemas"),
        ("Matter and reactions", "Materia y reacciones", "Physical science I: matter, atoms, and chemical reactions", "Ciencias físicas I: materia, átomo y reacciones químicas"),
        ("Force and energy", "Fuerza y energía", "Physical science II: force, motion, energy, and waves", "Ciencias físicas II: fuerza, movimiento, energía y ondas"),
        ("Earth and space", "La Tierra y el espacio", "Earth and space science", "Ciencias de la Tierra y el espacio"),
        ("Test preparation", "Preparación del examen", "Putting it together: evaluating conclusions and GED preparation", "Integración, evaluación de conclusiones y preparación para el GED")]
COLLEGE = [("Functions", "Funciones"), ("Transformations", "Transformaciones"), ("Polynomial and rational", "Polinómicas y racionales"), ("Exponentials and logarithms", "Exponenciales y logaritmos"),
           ("Right-triangle trigonometry", "Trigonometría del triángulo"), ("The unit circle", "El círculo unitario"), ("Identities and laws", "Identidades y leyes")]
SOC = [("Inquiry and sources", "Indagación y fuentes", "Inquiry, sources, and analytical literacy", "Indagación, fuentes y alfabetización analítica"),
       ("Data and numbers", "Datos y números", "Quantitative reasoning in social studies", "Razonamiento cuantitativo en estudios sociales"),
       ("Founding documents", "Documentos fundacionales", "Civics I: founding documents and constitutional principles", "Cívica I: documentos fundacionales y principios constitucionales"),
       ("The three branches", "Las tres ramas", "Civics II: the three branches and policymaking", "Cívica II: las tres ramas y la formación de políticas"),
       ("Rights and elections", "Derechos y elecciones", "Citizenship in action: rights, elections, and public finance", "Ciudadanía en acción: derechos, elecciones y finanzas públicas"),
       ("U.S. history", "Historia de EE. UU.", "U.S. history: cause and change", "Historia de los Estados Unidos: causalidad y cambio"),
       ("Economics and geography", "Economía y geografía", "Economics and geography of a connected world", "Economía y geografía del mundo conectado"),
       ("Test preparation", "Preparación del examen", "Putting it together: multiple-source scenarios and GED preparation", "Integración, escenarios de varias fuentes y preparación para el GED")]


def existe(ruta):
    ruta = ruta.split("?")[0].split("#")[0]
    p = os.path.join(ROOT, ruta)
    return os.path.exists(os.path.join(p, "index.html")) if ruta.endswith("/") else os.path.exists(p)


def pagina(lang):
    en = lang == "en"
    T = lambda a, b: a if en else b
    pre = "" if en else "../"            # ruta de recursos compartidos desde es/
    raiz = "" if en else "es/"            # carpeta de las páginas en español, relativa a ROOT

    def boton(href, texto, aria=None, sec=False, rel_root=None):
        """href relativo a la página; rel_root: ruta desde ROOT para comprobar que existe."""
        if rel_root and not existe(rel_root):
            return ""
        a = f' aria-label="{html.escape(aria)}"' if aria else ""
        return f'<a class="btn{" btn-sec" if sec else ""}" href="{href}"{a}>{texto}</a>'

    def fila(titulo, botones, nota=None, pronto=None, guia=None):
        bs = "".join(b for b in botones if b)
        cuerpo = f'<div class="niveles">{bs}</div>' if bs else ""
        if guia:   # para quién es cada nivel, en lenguaje cotidiano
            cuerpo += '<ul class="guia-niveles">' + "".join(f"<li><strong>{n}:</strong> {t}</li>" for n, t in guia) + "</ul>"
        if pronto:
            cuerpo += f'<a class="soon" href="{pronto}">{T("Coming soon · see the plan", "Próximamente · vea el plan")} <span aria-hidden="true">→</span></a>'
        n = f'<p class="fila-nota">{nota}</p>' if nota else ""
        return f'<div class="fila"><h3>{titulo}</h3>{n}{cuerpo}</div>'

    m = "math/" if en else "matematicas/"
    niv = (lambda k: f"level-{k}/") if en else (lambda k: f"nivel-{k}/")
    mr = lambda k: (f"math/level-{k}/" if en else f"es/matematicas/nivel-{k}/")
    rl = (lambda k: f"rla/level-{k}/") if en else (lambda k: f"artes-del-lenguaje/nivel-{k}/")
    rlr = (lambda k: f"rla/level-{k}/") if en else (lambda k: f"es/artes-del-lenguaje/nivel-{k}/")
    sci = "science/" if en else "ciencias/"
    scir = "science/" if en else "es/ciencias/"

    # ---------- Construya sus bases
    bases = [
        fila(T("Math", "Matemáticas"), [boton(m + niv(k), T(f"Level {k}", f"Nivel {k}"), T(f"Math, level {k}", f"Matemáticas, nivel {k}"), rel_root=mr(k)) for k in (1, 2)],
             T("Whole numbers, fractions, decimals, and the first steps in algebra.", "Números enteros, fracciones, decimales y los primeros pasos del álgebra."),
             guia=[(T("Level 1", "Nivel 1"), T("start here if it has been years since you studied math, or if fractions and decimals make you nervous.", "empiece aquí si hace años que no estudia matemáticas o si las fracciones y los decimales le resultan difíciles.")),
                   (T("Level 2", "Nivel 2"), T("for you if you already work with fractions and decimals and are ready for negative numbers, percents, and proportions.", "para usted si ya maneja fracciones y decimales y quiere pasar a los números negativos, los porcentajes y las proporciones."))]),
        fila(T("Reading and writing", "Lectura y escritura"), [boton(rl(k), T(f"Level {k}", f"Nivel {k}"), T(f"Reading and writing, level {k}", f"Lectura y escritura, nivel {k}"), rel_root=rlr(k)) for k in (1, 2)],
             T("Letters and sounds, words, sentences, paragraphs, and everyday texts, step by step.", "Letras y sonidos, palabras, oraciones, párrafos y textos de la vida diaria, paso a paso."),
             guia=[(T("Level 1", "Nivel 1"), T("start here if you are beginning to read in English: letters, sounds, everyday words, and short sentences.", "empiece aquí si leer y escribir le cuesta o hace mucho que no lo practica: letras, sonidos, oraciones y textos cortos.")),
                   (T("Level 2", "Nivel 2"), T("for you if you read short texts and want more vocabulary, correct grammar, the main idea, and good paragraphs.", "para usted si lee textos cortos y quiere mejorar la gramática y la ortografía, encontrar la idea principal y escribir buenos párrafos."))]),
    ]
    # ---------- Prepárese para el GED
    ciencias = [boton(sci, T("Course plan", "Plan del curso"), T("Science, plan of the course", "Ciencias, plan del curso"), sec=True, rel_root=scir)]
    for k, (cen, ces, len_, les) in enumerate(CIEN, 1):
        f = T(f"lesson-{k}-1.html", f"leccion-{k}-1.html")
        ciencias.append(boton(sci + f, f'<span class="tn">{k}</span> {T(cen, ces)}', T(f"Science, topic {k}: {len_}", f"Ciencias, tema {k}: {les}"), rel_root=scir + f))
    ciencias.append(boton(T("science/practice-test.html", "ciencias/simulacro.html"), T("Final test", "Prueba final"), T("Science, final test of 40 questions", "Ciencias, prueba final de 40 preguntas"), sec=True, rel_root=T("science/practice-test.html", "es/ciencias/simulacro.html")))
    soc, socr = T("social-studies/", "estudios-sociales/"), T("social-studies/", "es/estudios-sociales/")
    sociales = [boton(soc, T("Course plan", "Plan del curso"), T("Social studies, plan of the course", "Estudios sociales, plan del curso"), sec=True, rel_root=socr)]
    for k, (cen, ces, len_, les) in enumerate(SOC, 1):
        f = T(f"lesson-{k}-1.html", f"leccion-{k}-1.html")
        sociales.append(boton(soc + f, f'<span class="tn">{k}</span> {T(cen, ces)}', T(f"Social studies, topic {k}: {len_}", f"Estudios sociales, tema {k}: {les}"), rel_root=socr + f))
    sociales.append(boton(T("social-studies/practice-test.html", "estudios-sociales/simulacro.html"), T("Final test", "Prueba final"), T("Social studies, final test of 35 questions", "Estudios sociales, prueba final de 35 preguntas"), sec=True, rel_root=T("social-studies/practice-test.html", "es/estudios-sociales/simulacro.html")))
    ged = [
        fila(T("Math", "Matemáticas"), [boton(m + niv(k), T(f"Level {k}", f"Nivel {k}"), T(f"Math, level {k}", f"Matemáticas, nivel {k}"), rel_root=mr(k)) for k in (3, 4)],
             T("Algebra, geometry, functions, data, and probability, as on the GED Mathematical Reasoning test.", "Álgebra, geometría, funciones, datos y probabilidad, como en el examen de Razonamiento Matemático del GED."),
             guia=[(T("Level 3", "Nivel 3"), T("for you if you handle percents and proportions and want to move on to equations, geometry, and data.", "para usted si maneja porcentajes y proporciones y quiere pasar a las ecuaciones, la geometría y los datos.")),
                   (T("Level 4", "Nivel 4"), T("for you if you already solve equations and want the hardest topics on the test: quadratics, systems, and functions.", "para usted si ya resuelve ecuaciones y quiere los temas más difíciles del examen: cuadráticas, sistemas y funciones."))]),
        fila(T("Reasoning through language arts", "Razonamiento a través de las artes del lenguaje"),
             [boton(rl(k), T(f"Level {k}", f"Nivel {k}"), T(f"Reasoning through language arts, level {k}", f"Razonamiento a través de las artes del lenguaje, nivel {k}"), rel_root=rlr(k)) for k in (3, 4)],
             T("Analysis, evidence, and argument: reading and writing as on the GED test.", "Análisis, evidencia y argumentación: leer y escribir como en el examen GED."),
             guia=[(T("Level 3", "Nivel 3"), T("for you if you read with ease and want to practice inference, evidence, and arguments.", "para usted si lee con soltura y quiere practicar las inferencias, la evidencia y los argumentos.")),
                   (T("Level 4", "Nivel 4"), T("for you if you are getting ready for the test: two texts side by side, editing, and the extended response.", "para usted si se prepara para el examen: comparar dos textos, evaluar argumentos y la respuesta extendida."))],
             pronto=("rla/#levels-3-4" if en and not existe("rla/level-3/") else None)),
        fila(T("Science", "Ciencias"), ciencias, T("Eight topics, from the scientific method to test preparation. Each button opens the first lesson of the topic.", "Ocho temas, del método científico a la preparación del examen. Cada botón abre la primera lección del tema.") + T("<br><strong>Final test</strong>: multiple-choice questions against the clock, to check your pace when you finish the course. The practice test, which looks and works like the official one, is in Practice.", "<br><strong>Prueba final</strong>: preguntas de opción múltiple contra el reloj, para medir su ritmo al terminar el curso. El examen de práctica, que se ve y funciona como el oficial, está en Practique.")),
        fila(T("Social studies", "Estudios sociales"), sociales, T("Eight topics, from reading sources to test preparation. Each button opens the first lesson of the topic.", "Ocho temas, de la lectura de fuentes a la preparación del examen. Cada botón abre la primera lección del tema.") + T("<br><strong>Final test</strong>: multiple-choice questions against the clock, to check your pace when you finish the course. The practice test, which looks and works like the official one, is in Practice.", "<br><strong>Prueba final</strong>: preguntas de opción múltiple contra el reloj, para medir su ritmo al terminar el curso. El examen de práctica, que se ve y funciona como el oficial, está en Practique.")),
    ]
    # ---------- Practique
    # Exámenes de práctica (interfaz como la del examen oficial). Los test finals viven en «Prepárese para el GED».
    EXAMENES = [("ciencias/examen.html", "Ciencias"), ("estudios-sociales/examen.html", "Estudios sociales"), ("matematicas/examen.html", "Matemáticas"),
                ("artes-del-lenguaje/examen.html", "Artes del lenguaje"), ("artes-del-lenguaje/respuesta-extendida.html", "Respuesta extendida")] if not en else \
               [("science/practice-exam.html", "Science"), ("social-studies/practice-exam.html", "Social studies"), ("math/practice-exam.html", "Math"),
                ("rla/practice-exam.html", "Language arts"), ("rla/extended-response.html", "Extended response")]
    pruebas = [boton(f, nom, T(f"{nom}, practice test", f"{nom}, examen de práctica"), rel_root=T(f, "es/" + f)) for f, nom in EXAMENES if existe(T(f, "es/" + f))]
    finales = [*([boton("rla/level-1/practice-8-3.html", "Language arts · Level 1", rel_root="rla/level-1/practice-8-3.html"),
                  boton("rla/level-2/practice-8-3.html", "Language arts · Level 2", rel_root="rla/level-2/practice-8-3.html")]
                 + [boton(f"rla/level-{k}/practice-8-3.html", f"Language arts · Level {k}", rel_root=f"rla/level-{k}/practice-8-3.html") for k in (3, 4) if existe(f"rla/level-{k}/practice-8-3.html")] if en else
                 [boton("artes-del-lenguaje/nivel-1/practica-8-6.html", "Artes del lenguaje · Nivel 1", rel_root="es/artes-del-lenguaje/nivel-1/practica-8-6.html"),
                  boton("artes-del-lenguaje/nivel-2/practica-8-3.html", "Artes del lenguaje · Nivel 2", rel_root="es/artes-del-lenguaje/nivel-2/practica-8-3.html"),
                  boton("artes-del-lenguaje/nivel-3/practica-8-3.html", "Artes del lenguaje · Nivel 3", rel_root="es/artes-del-lenguaje/nivel-3/practica-8-3.html"),
                  boton("artes-del-lenguaje/nivel-4/practica-8-3.html", "Artes del lenguaje · Nivel 4", rel_root="es/artes-del-lenguaje/nivel-4/practica-8-3.html"),
                  boton("artes-del-lenguaje/nivel-4/practica-8-2.html#simulacro", "Artes del lenguaje · 15 preguntas", rel_root="es/artes-del-lenguaje/nivel-4/practica-8-2.html")]),
               boton(m + niv(3) + T("final-check-level-3.html", "evaluacion-final-nivel-3.html"), T("Math · Level 3", "Matemáticas · Nivel 3"), rel_root=mr(3) + T("final-check-level-3.html", "evaluacion-final-nivel-3.html")),
               boton(m + niv(4) + T("final-check-level-4.html", "evaluacion-final-nivel-4.html"), T("Math · Level 4", "Matemáticas · Nivel 4"), rel_root=mr(4) + T("final-check-level-4.html", "evaluacion-final-nivel-4.html"))]
    def jg(materia):   # juegos de palabras de una materia (games/bancos.js y games/palabras.js)
        return [boton(f"{pre}games/rosco.html?materia={materia}&lang={lang}", T("Letter Wheel", "Rosco de palabras"), rel_root="games/rosco.html"),
                boton(f"{pre}games/word-search.html?materia={materia}&lang={lang}", T("Word Search", "Sopa de letras"), rel_root="games/word-search.html"),
                # rana, ahorcado y palabras revueltas (games/palabras.js; la rana de Matemáticas usa además sus generadores)
                boton(f"{pre}games/frog.html?materia={materia}&lang={lang}", T("Frog Jump", "El salto de la rana"), rel_root="games/frog.html"),
                boton(f"{pre}games/hangman.html?materia={materia}&lang={lang}", T("Hangman", "El ahorcado"), rel_root="games/hangman.html"),
                boton(f"{pre}games/scramble.html?materia={materia}&lang={lang}", T("Scramble", "Palabras revueltas"), rel_root="games/scramble.html")]
    juegos = [
        (T("Math", "Matemáticas"), [
            boton(f"{pre}math/level-1/multiplication-bingo.html?lang={lang}", T("Multiplication Bingo", "Bingo de multiplicación"), rel_root="math/level-1/multiplication-bingo.html"),
            boton(f"{pre}math/level-2/have-owe-game.html?lang={lang}", T("Have and Owe · integers", "Tengo y debo · números enteros"), rel_root="math/level-2/have-owe-game.html"),
            boton(f"{pre}math/level-2/fracciomania.html?lang={lang}", T("Fracciomanía · fractions", "Fracciomanía · fracciones"), rel_root="math/level-2/fracciomania.html"),
            boton(f"{pre}math/level-2/order-challenges.html?lang={lang}", T("Symbol Challenges · order of operations", "Retos con símbolos · orden de las operaciones"), rel_root="math/level-2/order-challenges.html"),
            boton(f"{pre}math/level-4/coordinate-battleship.html?lang={lang}", T("Coordinate Battleship · the plane", "Batalla naval · plano cartesiano"), rel_root="math/level-4/coordinate-battleship.html"),
            *jg("matematicas")]),
        (T("Reasoning Through Language Arts", "Artes del Lenguaje"), jg("lenguaje")),
        (T("Science", "Ciencias"), jg("ciencias")),
        (T("Social Studies", "Estudios Sociales"), jg("sociales"))]

    def fila_juegos(titulo, grupos, nota):
        partes = "".join(f'<h4 class="sub-fila">{t}</h4><div class="niveles">{"".join(b for b in bs if b)}</div>' for t, bs in grupos if any(bs))
        return f'<div class="fila"><h3>{titulo}</h3><p class="fila-nota">{nota}</p>{partes}</div>'

    from build_speed import QUIZ   # speed practice ("against the clock"), grouped by level
    corto = lambda t: t.replace(" against the clock", "").replace(" contra reloj", "").replace(": everyday problems", "").replace(": problemas de la vida diaria", "")
    rap = {k: [] for k in (1, 2, 3, 4)}
    for q in QUIZ:
        f = T(f"speed-{q[1]}.html", f"rapidez-{q[2]}.html")
        rap[q[3]].append(boton(m + niv(q[3]) + f, corto(T(q[7], q[8])), rel_root=mr(q[3]) + f))
    rap[3].insert(4, boton(m + niv(3) + T("speed-irrationals.html", "rapidez-irracionales.html"), T("Irrational numbers", "Números irracionales"), rel_root=mr(3) + T("speed-irrationals.html", "rapidez-irracionales.html")))
    rapidez = [(T(f"Math · Level {k}", f"Matemáticas · Nivel {k}"), rap[k]) for k in (1, 2, 3, 4)]
    explora = [boton(m + niv(3) + T(a, b), T(c, d), rel_root=mr(3) + T(a, b)) for a, b, c, d in [
        ("explore-angles.html", "explorar-angulos.html", "Angles and parallel lines", "Ángulos y rectas paralelas"),
        ("explore-pythagoras.html", "explorar-pitagoras.html", "The Pythagorean theorem", "El teorema de Pitágoras"),
        ("explore-similar.html", "explorar-semejanza.html", "Similar figures", "Figuras semejantes"),
        ("explore-chance.html", "explorar-azar.html", "Dice, cards, and a spinner", "Dados, cartas y ruleta"),
        ("explore-tree.html", "explorar-arbol.html", "Tree diagrams", "Diagramas de árbol")]]
    practica = [
        *([fila(T("Practice tests", "Exámenes de práctica"), pruebas, T("A complete test in a format inspired by the GED test, with similar tools and time limits, and a report that tells you what to review.", "Un examen completo con un formato inspirado en el examen GED, con herramientas y límites de tiempo similares, y un informe que le indica qué repasar."))] if pruebas else []),
        fila(T("Checks", "Evaluaciones"), finales, T("Shorter tests: the check that closes each level and other quick tests.", "Pruebas más cortas: la evaluación que cierra cada nivel y otros exámenes breves.")),
        fila_juegos(T("Games", "Juegos"), juegos, T("Learn while you play, by subject. Every game works in English and in Spanish.", "Aprenda jugando, por materia. Todos los juegos funcionan en español y en inglés.")),
        fila_juegos(T("Speed practice", "Ejercicios de rapidez"), rapidez, T("Short rounds against the clock, as on the GED test, to answer quickly and surely. Each one is also linked from its level.", "Rondas cortas contra el reloj, como en el GED, para responder rápido y seguro. Cada una está enlazada también desde su nivel.")),
        fila(T("Explore with interactive models", "Explore con modelos interactivos"), explora, T("Math models from Level 3: move the pieces and watch what changes.", "Modelos de matemáticas del Nivel 3: mueva las piezas y observe qué cambia.")),
    ]

    def acordeon(aid, alias, titulo, desc, filas, color):
        return (f'<details class="acordeon ac-{color[2:]}" id="{aid}" data-alias="{alias}">'
                f'<summary><span class="ac-tit">{titulo}</span><span class="ac-desc">{desc}</span></summary>'
                f'<div class="ac-cuerpo">{"".join(filas)}</div></details>')

    # ---------- Rumbo al college (cuarto acordeón): exámenes de ubicación de los colleges de Illinois
    cr = T("college/", "rumbo-al-college/"); crr = T("college/", "es/rumbo-al-college/")
    college = [
        fila(T("Get ready for the placement test", "Prepárese para el examen de ubicación"),
             [boton(cr, T("Road to College: start here", "Rumbo al college: empiece aquí"), rel_root=crr),
              boton(cr + T("which-test.html", "que-examen.html"), T("Which test will I take?", "¿Qué examen me toca?"), sec=True, rel_root=crr + T("which-test.html", "que-examen.html")),
              boton(cr + T("study-plan.html", "plan-de-estudio.html"), T("Study plan: 4 or 8 weeks", "Plan de estudio: 4 u 8 semanas"), sec=True, rel_root=crr + T("study-plan.html", "plan-de-estudio.html")),
              boton(cr + T("resources.html", "recursos.html"), T("Official resources", "Recursos oficiales"), sec=True, rel_root=crr + T("resources.html", "recursos.html"))],
             T("ALEKS, Reading to Write, and ACCUPLACER: what they are, when you do not need them, and how to prepare. With a good GED score you may not need a placement test at all.", "ALEKS, Reading to Write y ACCUPLACER: qué son, cuándo no hacen falta y cómo prepararse. Con un buen puntaje en el GED quizás no necesite examen de ubicación.")),
        fila(T("Practice", "Practique"),
             [boton(cr + T("math-diagnostic.html", "diagnostico-matematicas.html"), T("Math diagnostic (ALEKS style)", "Diagnóstico de matemáticas (estilo ALEKS)"), rel_root=crr + T("math-diagnostic.html", "diagnostico-matematicas.html")),
              boton(pre + "college/reading-to-write.html", T("Reading to Write", "Reading to Write (en inglés)"), rel_root="college/reading-to-write.html"),
              boton(pre + "college/writing-practice.html", T("Writing (ACCUPLACER style)", "Writing, estilo ACCUPLACER (en inglés)"), rel_root="college/writing-practice.html")],
             T("The diagnostic gives you a personal study plan. The reading and writing practice is in English, like the tests.", "El diagnóstico le da un plan de estudio personal. La práctica de lectura y escritura es en inglés, como los exámenes.")),
        fila(T("Math beyond the GED", "Matemáticas más allá del GED"),
             [boton(cr + T(f"math-{k}.html", f"matematicas-{k}.html"), f'<span class="tn">{k}</span> {T(a, b)}', rel_root=crr + T(f"math-{k}.html", f"matematicas-{k}.html")) for k, (a, b) in enumerate(COLLEGE, 1)],
             T("Precalculus (1–4) and trigonometry (5–7), for those who aim for courses beyond college algebra.", "Precálculo (1–4) y trigonometría (5–7), para quienes aspiran a cursos más allá del álgebra universitaria.")),
    ]

    acs = "\n".join([
        acordeon(T("foundation", "bases"), T("bases", "foundation"), T("Build your foundation", "Construya sus bases"), T("Reading, writing, and math, step by step, starting from what you already know.", "Lectura, escritura y matemáticas, paso a paso, a partir de lo que ya sabe."), bases, "--teal"),
        acordeon("ged", "ged", T("Prepare for the GED", "Prepárese para el GED"), T("The four subjects of the test: math, reasoning through language arts, science, and social studies.", "Las cuatro materias: matemáticas, razonamiento a través de las artes del lenguaje, ciencias y estudios sociales."), ged, "--rust"),
        acordeon(T("practice", "practica"), T("practica", "practice"), T("Practice", "Practique"), T("Checks, games, speed practice, and interactive models.", "Exámenes de práctica, evaluaciones, juegos, ejercicios de rapidez y modelos interactivos."), practica, "--mustard"),
        acordeon(T("college", "rumbo-al-college"), T("rumbo-al-college", "college"), T("Road to College", "Rumbo al college"), T("After the GED: the college placement tests in Illinois, and math beyond the GED.", "Después del GED: los exámenes de ubicación de los colleges de Illinois y las matemáticas más allá del GED."), college, "--olive"),
    ])

    redirige = """<script>
(function(){
  var saved=null; try{saved=localStorage.getItem('learnged-lang');}catch(e){}
  if(!saved){var l=(navigator.languages&&navigator.languages[0])||navigator.language||'';
    if(/^es\\b/i.test(l)){location.replace('es/'+location.hash);}}
})();
</script>
""" if en else ""
    return f'''<!DOCTYPE html>
<!-- LearnGED · {T("Home page", "Portada")} — {T("built by", "construida con")} tools/build_portada.py -->
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{T("LearnGED · Free GED prep in English and Spanish", "LearnGED · Preparación gratuita para el GED en español e inglés")}</title>
<meta name="description" content="{T("Free GED preparation in English and Spanish, at your own pace.", "Preparación gratuita para el GED en español e inglés, a su propio ritmo.")}">
{redirige}<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<meta name="theme-color" content="#1E3A5F">
<link rel="alternate" hreflang="en" href="https://www.learnged.com/">
<link rel="alternate" hreflang="es" href="https://www.learnged.com/es/">
<link href="/fonts/fonts.css" rel="stylesheet">
<link rel="stylesheet" href="{pre}learnged.css?v=7">
</head>
<body>
<a class="skip" href="#main">{T("Skip to content", "Saltar al contenido")}</a>
<header class="top">
  <div class="wrap">
    <a class="logo" href="./"><img src="{pre}img/learnged-logo-horizontal.svg" alt="{T("LearnGED home", "Inicio de LearnGED")}"></a>
    <div class="tools">
      <button type="button" id="b-big" data-off="{T("A+ Larger text", "A+ Texto más grande")}" data-on="{T("A− Smaller text", "A− Texto más pequeño")}">{T("A+ Larger text", "A+ Texto más grande")}</button>
      <button type="button" id="b-hc" data-off="{T("High contrast", "Alto contraste")}" data-on="{T("Less contrast", "Menor contraste")}">{T("High contrast", "Alto contraste")}</button>
      <nav class="lang" aria-label="Language / Idioma">
        <a href="{T("./", "../")}" lang="en" data-lang="en"{' aria-current="true"' if en else ""}>EN</a>
        <a href="{T("es/", "./")}" lang="es" data-lang="es"{"" if en else ' aria-current="true"'}>ES</a>
      </nav>
    </div>
  </div>
</header>

<main id="main">
  <section class="hero">
    <div class="wrap">
      <div>
        <h1>{T("Free GED<sup>®</sup> prep, in English and Spanish, at your own pace.", "Preparación gratuita para el GED<sup>®</sup>, en español e inglés, a su propio ritmo.")}</h1>
        <p class="lead">{T("Build your foundation, study the four GED subjects, and practice with explanations that help you move forward.", "Fortalezca sus bases, estudie las cuatro materias del examen y practique con explicaciones que le ayuden a avanzar.")}</p>
        <p><a class="btn" href="#{T("start", "comenzar")}">{T("Get started", "Comenzar")} <span aria-hidden="true">↓</span></a></p>
        <p class="sello">{T("Free · No account needed · At your own pace", "Gratis · Sin cuentas · A su propio ritmo")}</p>
        <p>{T("LearnGED offers free study materials. We do not give the official GED test or award the GED credential, and the official test has a fee.", "LearnGED ofrece materiales de estudio gratuitos. No administramos el examen oficial ni expedimos la credencial GED, y el examen oficial tiene un costo.")}</p>
      </div>
      <img src="{pre}img/leo-animado.svg" alt="{T("Leo, the LearnGED owl, wearing glasses and a graduation cap and holding a digital pen", "Leo, el búho de LearnGED, con lentes, birrete y un lápiz digital")}">
    </div>
  </section>
  <div class="wrap">
    <div class="acordeones guia">
      <details class="acordeon ac-navy" id="{T("start", "comenzar")}" data-alias="{T("comenzar", "start")}">
        <summary><span class="ac-tit">{T("Not sure where to start?", "¿No sabe por dónde empezar?")}</span><span class="ac-desc">{T("Take a placement test, or choose the sentence that sounds most like you.", "Haga una prueba de ubicación o elija la frase que más se parece a usted.")}</span></summary>
        <div class="ac-cuerpo">
          <div class="ubicacion">
            <p><strong>{T("Take a placement test.", "Haga una prueba de ubicación.")}</strong> {T("In about 30 minutes it tells you at which level to start. Only you see the result.", "En unos 30 minutos le dice por qué nivel empezar. El resultado solo lo ve usted.")}</p>
            <div class="niveles">{boton(T("placement/math.html", "ubicacion/matematicas.html"), T("Math", "Matemáticas"), T("Math placement test", "Prueba de ubicación de Matemáticas"), rel_root=T("placement/math.html", "es/ubicacion/matematicas.html"))}{boton(T("placement/reading-writing.html", "ubicacion/lectura-y-escritura.html"), T("Reading and writing", "Lectura y escritura"), T("Reading and writing placement test", "Prueba de ubicación de Lectura y escritura"), rel_root=T("placement/reading-writing.html", "es/ubicacion/lectura-y-escritura.html"))}</div>
            <p class="o-bien">{T("Or choose the sentence that sounds most like you:", "O elija la frase que más se parece a usted:")}</p>
          </div>
          <ul class="puntos">
            <li class="punto ac-teal"><p class="si">{T("It has been years since I studied, or reading and math are hard for me.", "Hace años que no estudio, o leer y hacer cuentas me cuesta.")}</p><p>{T("Start with Level 1 of math and of reading and writing. You will move ahead step by step.", "Empiece por el Nivel 1 de Matemáticas y de Lectura y escritura. Avanzará paso a paso.")}</p><a href="#{T("foundation", "bases")}">{T("Build your foundation", "Construya sus bases")} <span aria-hidden="true">→</span></a></li>
            <li class="punto ac-rust"><p class="si">{T("I read well and can work with fractions and decimals.", "Leo bien y me defiendo con las fracciones y los decimales.")}</p><p>{T("Go to Level 3 of math or language arts, or to science and social studies.", "Vaya al Nivel 3 de Matemáticas o de Artes del lenguaje, o a Ciencias y Estudios sociales.")}</p><a href="#ged">{T("Prepare for the GED", "Prepárese para el GED")} <span aria-hidden="true">→</span></a></li>
            <li class="punto ac-mustard"><p class="si">{T("I have already studied and want to know how I am doing.", "Ya estudié y quiero saber cómo voy.")}</p><p>{T("Take a practice test. Your report tells you which lessons to review.", "Haga un examen de práctica. Su informe le dirá qué lecciones repasar.")}</p><a href="#{T("practice", "practica")}">{T("Practice", "Practique")} <span aria-hidden="true">→</span></a></li>
          </ul>
        </div>
      </details>
      <details class="acordeon ac-navy" id="{T("how-to-study", "como-estudiar")}" data-alias="{T("como-estudiar", "how-to-study")}">
        <summary><span class="ac-tit">{T("How to study with LearnGED", "Cómo estudiar con LearnGED")}</span><span class="ac-desc">{T("Five steps, from your starting point to review.", "Cinco pasos, desde su punto de partida hasta el repaso.")}</span></summary>
        <div class="ac-cuerpo">
          <ol class="pasos">
            <li><strong>{T("Choose your starting point", "Elija su punto de partida")}</strong>{T("Use “Not sure where to start?” or the description of each level.", "Use «¿No sabe por dónde empezar?» o la descripción de cada nivel.")}</li>
            <li><strong>{T("Study the lesson", "Estudie la lección")}</strong>{T("Explanations and examples, step by step.", "Explicaciones y ejemplos, paso a paso.")}</li>
            <li><strong>{T("Practice", "Practique")}</strong>{T("New exercises every time. If you make a mistake, you get a hint and another try.", "Ejercicios nuevos cada vez. Si se equivoca, recibe una pista y otra oportunidad.")}</li>
            <li><strong>{T("Check your progress", "Compruebe su avance")}</strong>{T("With a check or a practice test, in Practice.", "Con una evaluación o un examen de práctica, en Practique.")}</li>
            <li><strong>{T("Review", "Repase")}</strong>{T("Your report tells you which lessons to see again.", "Su informe le indica qué lecciones volver a ver.")}</li>
          </ol>
        </div>
      </details>
    </div>
    <h2 class="ac-intro">{T("All the materials", "Todos los materiales")}</h2>
    <p class="ac-ayuda">{T("Open a section to see its subjects. You can open more than one.", "Abra una sección para ver sus materias. Puede abrir más de una.")}</p>
    <div class="acordeones">
{acs}
    </div>
    <a class="videoteca" id="videos" href="https://zhemaria.github.io/videoteca/{T("en/", "")}" target="_blank" rel="noopener">
      <img src="{T("", "../")}img/matematicas-con-historia.webp" width="408" height="360" alt="" loading="lazy">
      <span class="vt-txt"><span class="vt-tit">{T("Math with a Story", "Matemáticas con historia")}</span>
      <span>{T("Short animated videos about where math comes from: zero, pi, Pythagoras, and the shadow that measured the Earth. Each one leads you to its lessons.", "Videos cortos animados sobre el origen de las matemáticas: el cero, pi, Pitágoras y la sombra que midió la Tierra. Cada uno lleva a sus lecciones.")}</span>
      <span class="vt-ir">{T("Go to the video library", "Ir a la videoteca")} <span aria-hidden="true">→</span><span class="cap-oculto"> {T("(opens in a new tab)", "(se abre en una pestaña nueva)")}</span></span></span>
    </a>
  </div>
</main>

<footer>
  <div class="wrap">
    <p><img src="{pre}img/learnged-logo-invertido.svg" alt="LearnGED" style="height:48px;width:auto"></p>
    <p>{T("Free · No account needed · No ads or tracking. The practice tests ask for your name; your report goes to your class teacher and, if you wish, to your email.", "Gratis · Sin cuentas · Sin publicidad ni rastreadores. Los exámenes de práctica piden su nombre; el informe va a su profesor de clase y, si usted lo desea, a su correo.")}</p>
    <p class="acerca"><a href="{T("about.html", "quienes-somos.html")}">{T("About us · How we make the materials · Privacy", "Quiénes somos · Cómo elaboramos los materiales · Privacidad")}</a></p>
    <p class="tm">{T("GED® is a registered trademark of the American Council on Education (ACE) and administered exclusively by GED Testing Service LLC under license. LearnGED is not affiliated with, endorsed by, or approved by ACE or GED Testing Service.", "GED® es una marca registrada del American Council on Education (ACE), administrada exclusivamente por GED Testing Service LLC bajo licencia. LearnGED no está afiliado a ACE ni a GED Testing Service, ni cuenta con su respaldo o aprobación.")}</p>
  </div>
</footer>

<script>
(function(){{
  function get(k){{try{{return localStorage.getItem(k);}}catch(e){{return null;}}}}
  function set(k,v){{try{{localStorage.setItem(k,v);}}catch(e){{}}}}
  var b=document.body;
  [['b-big','big'],['b-hc','hc']].forEach(function(x){{
    var btn=document.getElementById(x[0]);
    function pon(on){{btn.textContent=on?btn.getAttribute('data-on'):btn.getAttribute('data-off');}}
    if(get('learnged-'+x[1])==='1'){{b.classList.add(x[1]);pon(true);}}
    btn.addEventListener('click',function(){{
      var on=b.classList.toggle(x[1]); pon(on); set('learnged-'+x[1],on?'1':'0');
    }});
  }});
  document.querySelectorAll('.lang a').forEach(function(a){{
    a.addEventListener('click',function(){{set('learnged-lang',a.getAttribute('data-lang'));}});
  }});
  /* Acordeones: recordar cuáles están abiertos y abrir el que nombra el enlace (#ged, #practica…) */
  var acs=[].slice.call(document.querySelectorAll('details.acordeon'));
  var abiertos=(get('learnged-portada')||'').split(',');
  acs.forEach(function(d){{
    if(abiertos.indexOf(d.id)>=0) d.open=true;
    d.addEventListener('toggle',function(){{ set('learnged-portada',acs.filter(function(x){{return x.open;}}).map(function(x){{return x.id;}}).join(',')); }});
  }});
  function porHash(){{
    var h=decodeURIComponent(location.hash.slice(1)); if(!h) return;
    acs.forEach(function(d){{ if(d.id===h||d.getAttribute('data-alias')===h){{ d.open=true; d.scrollIntoView(); d.querySelector('summary').focus(); }} }});
  }}
  porHash(); window.addEventListener('hashchange',porHash);
}})();
</script>
</body>
</html>
'''


if __name__ == "__main__":
    for lang, ruta in (("en", "index.html"), ("es", "es/index.html")):
        open(os.path.join(ROOT, ruta), "w", encoding="utf-8").write(pagina(lang))
        print("ok", ruta)
