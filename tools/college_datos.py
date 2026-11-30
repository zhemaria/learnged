"""LearnGED · Rumbo al college: datos comunes (rutas, nombres, lecciones de precálculo y trigonometría).
Lo usan tools/build_college.py, tools/build_college_lecciones.py, tools/build_diagnostico.py y las prácticas de inglés."""

CARPETA = {"en": "college", "es": "es/rumbo-al-college"}
NOMBRE = ("Road to College", "Rumbo al college")

# página → (archivo en inglés, archivo en español)
ARCH = {
    "hub": ("index.html", "index.html"),
    "examen": ("which-test.html", "que-examen.html"),
    "diagnostico": ("math-diagnostic.html", "diagnostico-matematicas.html"),
    "plan": ("study-plan.html", "plan-de-estudio.html"),
    "recursos": ("resources.html", "recursos.html"),
    "rtw": ("reading-to-write.html", None),      # práctica solo en inglés
    "writing": ("writing-practice.html", None),  # práctica solo en inglés
}


def url(pag, lang):
    """Ruta absoluta de una página de la sección. La práctica de inglés existe solo en inglés."""
    en, es = ARCH[pag]
    if lang == "es" and es is None:
        return f"/college/{en}"
    f = en if lang == "en" else es
    return f"/{CARPETA[lang]}/" + ("" if f == "index.html" else f)


# Lecciones de matemáticas más allá del GED (precálculo y trigonometría)
LECCIONES = [
    ("Functions: domain, range, composition, and inverses", "Funciones: dominio, rango, composición e inversa", "precalc"),
    ("Transformations of graphs", "Transformaciones de gráficas", "precalc"),
    ("Polynomial and rational functions", "Funciones polinómicas y racionales", "precalc"),
    ("Exponential and logarithmic functions", "Funciones exponenciales y logarítmicas", "precalc"),
    ("Angles, radians, and right-triangle trigonometry", "Ángulos, radianes y trigonometría del triángulo rectángulo", "trig"),
    ("The unit circle and the graphs of sine and cosine", "El círculo unitario y las gráficas de seno y coseno", "trig"),
    ("Identities, equations, and the laws of sines and cosines", "Identidades, ecuaciones y las leyes de senos y cosenos", "trig"),
]


def leccion(n, lang):
    return f"/college/math-{n}.html" if lang == "en" else f"/es/rumbo-al-college/matematicas-{n}.html"


def mate(nivel, lec, lang):
    """Enlace a una lección de Matemáticas de LearnGED (nivel 1–4, 'T-N')."""
    return f"/math/level-{nivel}/lesson-{lec}.html" if lang == "en" else f"/es/matematicas/nivel-{nivel}/leccion-{lec}.html"


def rla(nivel, lec):
    """Lección del camino en inglés de Artes del lenguaje (el examen del college es en inglés)."""
    return f"/rla/level-{nivel}/lesson-{lec}.html"


# Las diez áreas de un examen de ubicación de matemáticas tipo ALEKS PPL, con las lecciones de LearnGED que las enseñan.
# (clave, inglés, español, [(nivel, "T-N"), ...], [lecciones de Rumbo al college])
AREAS = [
    ("A", "Real numbers: fractions, percents, order of operations", "Números reales: fracciones, porcentajes, orden de las operaciones", [(2, "3-2"), (2, "5-1"), (2, "5-2"), (3, "1-2")], []),
    ("B", "Linear equations and inequalities", "Ecuaciones y desigualdades lineales", [(3, "4-2"), (3, "4-3"), (3, "5-1"), (3, "5-3")], []),
    ("C", "Lines, slope, and systems", "Rectas, pendiente y sistemas", [(4, "1-2"), (4, "1-3"), (4, "6-1"), (4, "6-2")], []),
    ("D", "Functions", "Funciones", [(4, "7-2"), (4, "7-3")], [1, 2]),
    ("E", "Exponents, polynomials, and factoring", "Exponentes, polinomios y factorización", [(3, "1-3"), (4, "2-3"), (4, "3-1"), (4, "3-3")], []),
    ("F", "Quadratic equations and functions", "Ecuaciones y funciones cuadráticas", [(4, "4-1"), (4, "4-3"), (4, "8-1")], [3]),
    ("G", "Rational expressions and equations", "Expresiones y ecuaciones racionales", [(4, "5-1"), (4, "5-2"), (4, "5-3")], [3]),
    ("H", "Radicals and rational exponents", "Radicales y exponentes racionales", [(3, "3-1"), (3, "3-2")], [4]),
    ("I", "Exponential and logarithmic functions", "Funciones exponenciales y logarítmicas", [(4, "8-2")], [4]),
    ("J", "Geometry and trigonometry", "Geometría y trigonometría", [(3, "6-2"), (3, "6-3"), (2, "7-3")], [5]),
]


# ---------------------------------------------------------------- infografías (college/img/*.webp)
# Hechas con NotebookLM y Poe (nov. 2026); el texto de cada página contiene toda su información.
INFOGRAFIAS = {
    "ubicacion": {"en": ("1-ubicacion-en", 528, 944, "Which placement test will I take?",
                         "Infographic: Which placement test will I take? Do you need a test (GED score waivers and other measures); the ALEKS math test and the Reading to Write English test at the City Colleges of Chicago; ACCUPLACER at other Illinois colleges; and a reminder to check with your college advisor."),
                  "es": ("1-ubicacion-es", 768, 1376, "¿Qué examen de ubicación me toca?",
                         "Infografía: ¿Qué examen de ubicación me toca? Si necesita examen (exención con puntajes del GED y otras medidas); el examen de matemáticas ALEKS y el de inglés Reading to Write en los City Colleges of Chicago; ACCUPLACER en otros colleges de Illinois, y el consejo de confirmarlo con el consejero de su college.")},
    "aleks": {"en": ("2-aleks-en", 768, 1376, "The ALEKS math placement test: what to expect",
                     "Infographic: The ALEKS math placement test. Test format (adaptive, typed answers, on-screen calculator only for some questions, no time limit), the ten topic areas from real numbers to geometry and trigonometry, and three tips: use “I don’t know” only when stuck, study in the prep module between attempts, and confirm with your college advisor."),
              "es": ("2-aleks-es", 768, 1376, "El examen de matemáticas ALEKS: qué esperar",
                     "Infografía: El examen de matemáticas ALEKS. Formato de la prueba (adaptativo, respuesta abierta, calculadora en pantalla solo en algunas preguntas, sin límite de tiempo), las diez áreas evaluadas, de los números reales a la geometría y la trigonometría, y tres consejos: usar «No lo sé» solo si no sabe cómo empezar, estudiar en el módulo de preparación entre intentos y confirmarlo con el consejero de su college.")},
    "lectura": {"en": ("3-lectura-en", 768, 1378, "Reading on the placement test: the keys",
                       "Infographic: Reading on the placement test. The six types of reading questions, each with a sample question: main idea, details, inference, author’s purpose, vocabulary in context, and relationships between ideas. Golden tip: read the passage twice, and find the proof in the text before you answer."),
                "es": ("3-lectura-es", 768, 1378, "Las claves de la lectura en el examen de ubicación",
                       "Infografía: Las claves de la lectura en el examen de ubicación. Los seis tipos de preguntas, cada uno con un ejemplo: idea principal, detalles específicos, inferencia lógica, propósito del autor, vocabulario en contexto y relación de ideas. Consejo de oro: lea el texto dos veces y busque la prueba en el texto antes de responder.")},
    "escritura": {"en": ("4-escritura-en", 768, 1376, "Writing on the placement test",
                         "Infographic: Writing on the placement test. The Reading to Write essay: 15 minutes to plan, 60 to write, and 15 to revise; a five-paragraph structure; and what scorers look for. The ACCUPLACER Writing test: 25 questions on short passages with a sample item, the grammar skills tested, and organization of ideas."),
                  "es": ("4-escritura-es", 768, 1376, "La escritura en el examen de ubicación",
                         "Infografía: La escritura en el examen de ubicación. El ensayo del Reading to Write: 15 minutos para planificar, 60 para escribir y 15 para revisar; la estructura de cinco párrafos y los criterios de evaluación. El examen de Writing de ACCUPLACER: 25 preguntas sobre textos cortos con un ejemplo, las reglas de corrección que evalúa y la cohesión de las ideas.")},
}


def infografia(clave, lang):
    """Infografía plegable: no ocupa la página, se abre a pedido y se puede ver en tamaño completo."""
    arch, w, h, tit, alt = INFOGRAFIAS[clave][lang]
    en = lang == "en"
    src = f"/college/img/{arch}.webp"
    return (f'<details class="info-g" lang="{lang}"><summary>🖼️ {"Infographic" if en else "Infografía"}: {tit}</summary><figure>'
            f'<img src="{src}" width="{w}" height="{h}" alt="{alt}" loading="lazy">'
            f'<figcaption>{"Everything in this image is also explained in the text of this page." if en else "Todo lo de esta imagen también está explicado en el texto de esta página."} '
            f'<a href="{src}" target="_blank" rel="noopener">{"Open it full size" if en else "Abrirla en tamaño completo"}</a></figcaption></figure></details>')
