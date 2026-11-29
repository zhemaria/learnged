# -*- coding: utf-8 -*-
"""LearnGED · Examen de práctica de Razonamiento Matemático (español), traído de GEDparaHispanos.

Fuente: tools/examen_src/matematicas.html, copia de zhemaria/examen/matematicas/index.html (45 preguntas generadas al azar, 115 minutos,
parte 1 sin calculadora, informe con lección e interactivo de cada tema, código de grupo y envío por correo con el bloque GED-DATOS).
Este builder solo cambia:
  · la marca (LearnGED) y EmailJS local;
  · los enlaces del informe: cada tema va a la lección de Matemáticas de LearnGED (es/matematicas/nivel-N/leccion-T-N.html), en la
    sección que corresponde cuando LearnGED la tiene, y a su práctica (practica-T-N.html) en lugar del interactivo de `algebra`;
  · la calculadora TI-30XS y la hoja de fórmulas de LearnGED (/js/calculadora.js) en lugar de algebra/calculadora-gph.js;
  · los miles con coma en cualquier navegador (toLocaleString("en-US")), como en el examen GED;
  · el «modo GED» (tools/examen_ged_b.py). En las preguntas sin calculadora, el botón de la calculadora desaparece.
Salida: es/matematicas/examen.html
Uso: python3 tools/build_examen_matematicas.py   (imprime cómo quedó cada enlace)
"""
import os, re, unicodedata
import examen_port as P
import examen_ged_b

ROOT = P.ROOT


def _plano(t):
    t = unicodedata.normalize("NFD", t.lower())
    return "".join(c for c in t if unicodedata.category(c) != "Mn")


def secciones(rel):
    """Secciones de una lección de LearnGED: [(id, título)]."""
    h = open(os.path.join(ROOT, rel), encoding="utf-8").read()
    out = []
    for m in re.finditer(r'<(?:h2|h3|details|section)[^>]*\bid="(s-[^"]+)"[^>]*>(.{0,600}?)</(?:summary|h2|h3)>', h, re.S):
        out.append((m.group(1), re.sub(r"<[^>]+>|\s+", " ", m.group(2)).strip()))
    return out


def ancla(rel, ancla_gph, titulo):
    """La sección de la lección de LearnGED que mejor coincide con la de GPH (por palabras), o '' si ninguna se parece."""
    pal = lambda t: {w for w in re.findall(r"[a-z0-9]+", _plano(t)) if len(w) > 3 and w not in ("seccion", "como", "para", "entre", "desde")}
    buscadas = pal(ancla_gph.replace("-", " ")) | pal(titulo)
    mejor, puntos = "", 0
    for sid, tit in secciones(rel):
        p = len(buscadas & (pal(tit) | pal(sid.replace("-", " "))))
        if p > puntos:
            mejor, puntos = sid, p
    return mejor if puntos >= 1 else ""


ESPECIALES = {  # archivo de GPH → (archivo de LearnGED, práctica de LearnGED)
    (1, "leccion-4-1-mcd.html"): ("leccion-4-1-mcd-mcm.html", "practica-4-1-mcd-mcm.html"),
    (4, "leccion_7-2-composicion.html"): ("leccion-7-2.html", "practica-7-2.html", "s-composicion"),
}


def _ids(rel):
    return [sid for sid, _ in secciones(rel)]


def enlazar(s, lang="es", anclas=None):
    """Rehace la tabla RECURSOS para que cada tema vaya a la lección (y su sección) y a la práctica de LearnGED.
    En inglés, la sección es la que ocupa el mismo lugar en la lección inglesa (las anclas tienen otro nombre)."""
    pat = re.compile(r'("[^"]+"):\s*\[(\d),\s*"([^"]+)",\s*"([^"]+)",\s*"([^"#]+)(#[^"]*)?",\s*"([^"]*)"\]')
    a0 = s.index("const RECURSOS = {"); b0 = s.index("};", a0)
    bloque = s[a0:b0]
    filas = list(pat.finditer(bloque))
    assert len(filas) >= 40, len(filas)
    nuevo_bloque, ult, usadas = [], 0, []
    for k, m in enumerate(filas):
        tema, nivel, lec, tit, arch, anc, inter = m.groups()
        n = int(nivel)
        fija = None
        if (n, arch) in ESPECIALES:
            nuevo, prac, *fija = ESPECIALES[(n, arch)]
            fija = fija[0] if fija else None
        else:
            mm = re.match(r"leccion[_-](\d)-(\d)\.html$", arch)
            nuevo = f"leccion-{mm.group(1)}-{mm.group(2)}.html"
            prac = f"practica-{mm.group(1)}-{mm.group(2)}.html"
        rel = f"es/matematicas/nivel-{n}/{nuevo}"
        assert os.path.exists(os.path.join(ROOT, rel)), rel
        if not os.path.exists(os.path.join(ROOT, f"es/matematicas/nivel-{n}/{prac}")):
            prac = ""
        a = anclas[k] if anclas else (fija or ancla(rel, (anc or "").lstrip("#"), tit))   # la sección se decide con la lección española
        usadas.append(a)
        if lang == "en":
            en = nuevo.replace("leccion-", "lesson-").replace("mcd-mcm", "gcf-lcm")
            rel_en = f"math/level-{n}/{en}"
            assert os.path.exists(os.path.join(ROOT, rel_en)), rel_en
            if a:
                ids_es, ids_en = _ids(rel), _ids(rel_en)
                a = ids_en[ids_es.index(a)] if len(ids_es) == len(ids_en) else ""
            nuevo = en
            prac = prac.replace("practica-", "practice-").replace("mcd-mcm", "gcf-lcm")
            if prac and not os.path.exists(os.path.join(ROOT, f"math/level-{n}/{prac}")):
                prac = ""
        destino = nuevo + ("#" + a if a else "")
        nuevo_bloque.append(bloque[ult:m.start()] + f'{tema}: [{nivel}, "{lec}", "{tit}", "{destino}", "{prac}"]')
        ult = m.end()
        print(f"  N{n} {lec:<18} {tit[:34]:<34} → {destino}  ·  {prac or '—'}")
    enlazar.anclas = usadas
    return s[:a0] + "".join(nuevo_bloque) + bloque[ult:] + s[b0:]


def main():
    s = enlazar(P.leer("matematicas.html"))
    rep = [('const BASE_SITIO = "https://zhemaria.github.io/";', 'const BASE_SITIO = "/es/matematicas/";'),
           ('const REPO_NIVEL = { 1: "clase_mate1/", 2: "clase_mate2/", 3: "clase_mate3/", 4: "clase_mate4/" };',
            'const REPO_NIVEL = { 1: "nivel-1/", 2: "nivel-2/", 3: "nivel-3/", 4: "nivel-4/" };'),
           ('const BASE_INTERACTIVO = BASE_SITIO + "algebra/";', 'const BASE_INTERACTIVO = BASE_SITIO;'),
           ('const RECURSO_GENERAL = [BASE_INTERACTIVO + "n4-repaso.html", "Repaso general de Matemáticas"];',
            'const RECURSO_GENERAL = [BASE_SITIO + "nivel-4/evaluacion-final-nivel-4.html", "Evaluación final del Nivel 4"];'),
           ("practica: r[4] ? (/^https?:/.test(r[4]) ? r[4] : BASE_INTERACTIVO + r[4]) : \"\"",
            "practica: r[4] ? BASE_SITIO + REPO_NIVEL[r[0]] + r[4] : \"\""),
           ("$${p.toLocaleString()}", "$${p.toLocaleString(\"en-US\")}"),
           ('    <script src="https://zhemaria.github.io/algebra/calculadora-gph.js" data-boton="no" data-hoja="no" data-pistas="no" defer></script>\n', ""),
           ('<button class="start-button" onclick="startExam()">Comenzar Examen</button>', '<button class="start-button" onclick="startExam()">Comenzar el examen</button>'),
           ("Creado por José M. Fernández con Claude Opus 4.6 Extended.", "Creado por el prof. José M. Fernández con Claude."),
           ("<title>", "<title>")]
    for a, b in rep:
        assert a in s, a
        s = s.replace(a, b)
    s = re.sub(r"<title>[^<]*</title>", "<title>Examen de práctica de Razonamiento Matemático GED — LearnGED</title>", s, count=1)
    s = P.marca(s, "es", "#1e3a5f", calculadora=True)
    s = P.grupo_9999(s)
    s = P.tema_learnged(s)
    s, pantalla = examen_ged_b.aplicar(s, "Matemáticas", calculadora=True, formulas=True, lang="es", fin="entregarExamen", total="totalQuestionsInSim")
    a = '<li><strong>🔀 Aleatorio:</strong> Las preguntas y los valores numéricos cambian en cada intento</li>'
    assert a in s
    s = s.replace(a, a + "\n" + pantalla, 1)
    s = s.replace('<h1 class="start-title">', '<p style="margin:0 0 6px;font-weight:700"><a href="/es/" style="color:#1E3A5F">LearnGED</a> · <a href="/es/matematicas/" style="color:#1E3A5F">Matemáticas</a></p>\n        <h1 class="start-title">', 1)
    P.escribir("es/matematicas/examen.html", s)


def main_en():
    import traduce
    s = traduce.traducir(P.leer("matematicas.html"), traduce.cargar("matematicas.html"))
    enlazar(P.leer("matematicas.html"))          # anclas decididas con los títulos en español
    s = enlazar(s, "en", list(enlazar.anclas))
    rep = [('const BASE_SITIO = "https://zhemaria.github.io/";', 'const BASE_SITIO = "/math/";'),
           ('const REPO_NIVEL = { 1: "clase_mate1/", 2: "clase_mate2/", 3: "clase_mate3/", 4: "clase_mate4/" };',
            'const REPO_NIVEL = { 1: "level-1/", 2: "level-2/", 3: "level-3/", 4: "level-4/" };'),
           ('const BASE_INTERACTIVO = BASE_SITIO + "algebra/";', 'const BASE_INTERACTIVO = BASE_SITIO;'),
           ('const RECURSO_GENERAL = [BASE_INTERACTIVO + "n4-repaso.html", "General math review"];',
            'const RECURSO_GENERAL = [BASE_SITIO + "level-4/final-check-level-4.html", "Level 4 final check"];'),
           ("practica: r[4] ? (/^https?:/.test(r[4]) ? r[4] : BASE_INTERACTIVO + r[4]) : \"\"",
            "practica: r[4] ? BASE_SITIO + REPO_NIVEL[r[0]] + r[4] : \"\""),
           ("$${p.toLocaleString()}", "$${p.toLocaleString(\"en-US\")}"),
           ('    <script src="https://zhemaria.github.io/algebra/calculadora-gph.js" data-boton="no" data-hoja="no" data-pistas="no" defer></script>\n', ""),
           ('<html lang="es">', '<html lang="en">')]
    for a, b in rep:
        assert a in s, a
        s = s.replace(a, b)
    s = s.replace('"Nivel " + r[0] + " · Lección " + r[1]', '"Level " + r[0] + " · Lesson " + r[1]')
    s = re.sub(r"<title>[^<]*</title>", "<title>GED Mathematical Reasoning Practice Test — LearnGED</title>", s, count=1)
    s = P.marca(s, "en", "#1e3a5f", calculadora=True)
    s = P.tema_learnged(s)
    s, pantalla = examen_ged_b.aplicar(s, "Math", calculadora=True, formulas=True, lang="en", fin="entregarExamen", total="totalQuestionsInSim")
    a = "<li><strong>🔀 Random:</strong> The questions and the numbers change every time</li>"
    assert a in s
    s = s.replace(a, a + "\n" + pantalla, 1)
    s = s.replace('<h1 class="start-title">', '<p style="margin:0 0 6px;font-weight:700"><a href="/" style="color:#1E3A5F">LearnGED</a> · <a href="/math/" style="color:#1E3A5F">Math</a></p>\n        <h1 class="start-title">', 1)
    assert "zhemaria.github.io" not in s, re.findall(r"zhemaria.github.io[^\"' ]*", s)[:3]
    P.escribir("math/practice-exam.html", s)


if __name__ == "__main__":
    main()
    main_en()
