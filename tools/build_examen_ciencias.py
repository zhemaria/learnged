# -*- coding: utf-8 -*-
"""LearnGED · Examen de práctica de Ciencias (español), traído de GEDparaHispanos.

Fuente: tools/examen_src/ciencias.html, copia de zhemaria/examen/ciencias/index.html (el simulador de GPH: una pregunta por pantalla,
cinco tipos de pregunta, marcar y pantalla de revisión, reloj de 90 minutos, informe con plan de estudio, código de grupo y envío por correo
con el bloque de datos que lee el procesador de grupo). Este builder solo cambia:
  · la marca (LearnGED en lugar de GEDparaHispanos);
  · las rutas del plan de estudio: cada tema remite a la lección de LearnGED que lo explica (es/ciencias/leccion-T-N.html);
  · EmailJS se carga desde /js/email.min.js (copia local de @emailjs/browser 4.4.1), para no depender de un CDN;
  · añade la calculadora TI-30XS en pantalla y la hoja de fórmulas de LearnGED (/js/calculadora.js), como en el examen oficial;
  · viste el examen con el «modo GED» de tools/examen_ged.py (interfaz del examen oficial con los colores de LearnGED).
Si cambia el examen en GPH, vuelva a copiar el archivo en tools/examen_src/ y corra este builder.
Salida: es/ciencias/examen.html
Uso: python3 tools/build_examen_ciencias.py
"""
import os, re
import examen_ged

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "tools", "examen_src", "ciencias.html")
OUT = os.path.join(ROOT, "es", "ciencias", "examen.html")

# tema de GPH → lección de LearnGED
RUTAS = {
    "vida-celula": "3-1", "vida-genetica": "4-2", "vida-evolucion": "4-3", "vida-ecosistemas": "4-3", "vida-cuerpo": "3-3",
    "fis-mecanica": "6-1", "fis-termo": "6-2", "fis-ondas": "6-3", "fis-electro": "6-2",
    "qui-materia": "5-2", "qui-atomos": "5-1", "qui-enlaces": "5-1", "qui-reacciones": "5-3", "qui-solubilidad": "5-2", "qui-bioquimica": "3-2",
    "tie-universo": "7-3", "tie-solar": "7-3", "tie-planeta": "7-1", "tie-atmosfera": "7-2", "tie-impacto": "7-3",
    "lab-debates": "8-1", "lab-diseno": "1-2", "lab-estadistica": "2-3", "lab-graficas": "2-2",
}


def titulos():
    """Títulos de las lecciones de Ciencias de LearnGED, leídos del índice del curso."""
    h = open(os.path.join(ROOT, "es", "ciencias", "index.html"), encoding="utf-8").read()
    return {m.group(1): re.sub(r"<[^>]+>", "", m.group(2)).strip() for m in re.finditer(r'<a href="leccion-(\d-\d)\.html">([^<]+)', h)}


def main():
    s = open(SRC, encoding="utf-8").read()
    tit = titulos()
    # 1. Rutas del plan de estudio
    for clave, lec in RUTAS.items():
        pat = re.compile(r'("' + re.escape(clave) + r'":\s*\{\s*t:\s*)"[^"]*"(,\s*u:\s*)SITIO \+ "[^"]*"')
        s, n = pat.subn(lambda m: f'{m.group(1)}"Lección {lec.replace("-", ".")} · {tit[lec]}"{m.group(2)}SITIO + "/leccion-{lec}.html"', s)
        assert n == 1, clave
    s = s.replace('const SITIO = "https://www.gedparahispanos.com";', 'const SITIO = "https://www.learnged.com/es/ciencias";')
    # 2. Marca
    rep = [("Examen de práctica de Ciencias GED — GEDparaHispanos", "Examen de práctica de Ciencias GED — LearnGED"),
           ('<p class="antetitulo">GEDparaHispanos · Examen de práctica</p>', '<p class="antetitulo"><a href="/es/" style="color:inherit">LearnGED</a> · Examen de práctica</p>'),
           ("Examen de práctica de Ciencias del GED — GEDparaHispanos.<br />", 'Examen de práctica de Ciencias del GED — <a href="/es/">LearnGED</a> · <a href="/es/ciencias/">Curso de Ciencias</a>.<br />'),
           ("Cada enlace abre la lección de GEDparaHispanos que corresponde.", "Cada enlace abre la lección de LearnGED que corresponde."),
           ("Examen de práctica de Ciencias del GED &mdash; GEDparaHispanos.", "Examen de práctica de Ciencias del GED &mdash; LearnGED."),
           ('L.push("GEDparaHispanos - Jose M. Fernandez, Harry S. Truman College.");', 'L.push("LearnGED - Jose M. Fernandez, Harry S. Truman College.");'),
           ("Copia automática del examen de práctica de Ciencias &mdash; GEDparaHispanos.", "Copia automática del examen de práctica de Ciencias &mdash; LearnGED."),
           ("Cada pregunta apunta a la lección de GEDparaHispanos", "Cada pregunta apunta a la lección de LearnGED"),
           ('<script src="https://cdn.jsdelivr.net/npm/@emailjs/browser@4/dist/email.min.js"></script>', '<script src="/js/email.min.js"></script>')]
    for a, b in rep:
        assert a in s, a
        s = s.replace(a, b)
    # 3. Favicon, calculadora y hoja de fórmulas
    s = s.replace("</head>", '    <link rel="icon" href="/favicon.svg" type="image/svg+xml" />\n    <script src="/js/calculadora.js" data-color="#1e3a8a" defer></script>\n  </head>', 1)
    # 4. Modo GED: la interfaz del examen oficial con los colores de LearnGED (tools/examen_ged.py)
    s = examen_ged.aplicar(s, "Ciencias")
    s = s.replace("Ten a mano la TI-30XS, igual que el día del examen.", "Durante el examen las abres con los botones de la barra superior, como en el examen oficial.")
    a = "Son los cuatro caracteres que te dio tu profesor, por ejemplo 3A01."
    assert a in s
    s = s.replace(a, a + " Si estudias por tu cuenta, escribe <strong>9999</strong>.", 1)
    left = [l for l in s.splitlines() if "GEDparaHispanos" in l and "José M. Fernández — GEDparaHispanos" not in l and "GEDparaHispanos — José" not in l]
    assert not left, left
    open(OUT, "w", encoding="utf-8").write(s)
    print("ok", os.path.relpath(OUT, ROOT))


if __name__ == "__main__":
    main()
