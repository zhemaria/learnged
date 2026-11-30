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
