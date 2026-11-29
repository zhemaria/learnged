# -*- coding: utf-8 -*-
"""LearnGED · Examen de práctica de Razonamiento a través de las Artes del Lenguaje (español), traído de GEDparaHispanos.

Fuente: tools/examen_src/lenguaje_lectura.html, copia de zhemaria/examen/lenguaje_lectura/index.html (Sección 1: 18 preguntas en
35 minutos; descanso; Sección 3: 27 preguntas en 60 minutos; informe con lección y práctica de cada destreza, código de grupo y envío
por correo con el bloque GED-DATOS). La Respuesta extendida (Sección 2) es otra página: build_examen_respuesta.py.
Este builder solo cambia:
  · la marca (LearnGED) y EmailJS local;
  · los enlaces del informe: cada destreza va a la lección de Artes del Lenguaje de LearnGED (es/artes-del-lenguaje/nivel-N/leccion-T-N.html),
    en la misma sección (las lecciones de LearnGED numeran sus secciones s1, s2…), y a su práctica (practica-T-N.html);
  · el «modo GED» (tools/examen_ged_b.py), con una revisión por sección, como en el examen oficial. Sin calculadora ni hoja de fórmulas.
Salida: es/artes-del-lenguaje/examen.html
Uso: python3 tools/build_examen_lenguaje.py   (imprime cómo quedó cada enlace)
"""
import os, re, unicodedata
import examen_port as P
import examen_ged_b

ROOT = P.ROOT


FIJAS = {("1", "5-4", "5.4", "Seguir instrucciones paso a paso"): "s2"}  # revisadas a mano


def _pal(t):
    t = unicodedata.normalize("NFD", t.lower())
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return {w for w in re.findall(r"[a-z0-9]+", t) if len(w) > 3}


def mejor_seccion(html, titulo, numero):
    """La sección (s1, s2…) de LearnGED que corresponde a la de GPH: cuenta las palabras en común con el título y el ancla de GPH
    (2 puntos cada una) y da 1.5 puntos a la sección con el mismo número."""
    secs = [(sid, re.sub(r"<[^>]+>", " ", h)) for sid, h in re.findall(r'<h2 id="(s\d+)">(.*?)</h2>', html, re.S)]
    mejor, pts = "", 0
    for sid, h in secs:
        p = 2 * len(_pal(titulo) & _pal(h)) + (1.5 if numero and sid == f"s{numero}" else 0)
        if p > pts:
            mejor, pts = sid, p
    return mejor


def main(src="lenguaje_lectura.html", base="es/artes-del-lenguaje", out="es/artes-del-lenguaje/examen.html"):
    s = P.leer(src)
    a0 = s.index("const RECURSOS = {"); b0 = s.index("};", a0)
    bloque = s[a0:b0]
    pat = re.compile(r'("[^"]+"):\s*\[(\d),\s*"([^"]+)",\s*"([^"]+)",\s*"clase_(\d)-(\d)\.html(?:#s-(\d+)([^"]*))?",\s*"([^"]*)"\]')
    filas = list(pat.finditer(bloque))
    assert len(filas) >= 25, len(filas)
    partes, ult = [], 0
    for m in filas:
        tema, nivel, lec, tit, t, n, sec, slug, inter = m.groups()
        carpeta = f"{base}/nivel-{nivel}"
        leccion = f"leccion-{t}-{n}.html"
        html = open(os.path.join(ROOT, carpeta, leccion), encoding="utf-8").read()
        ancla = FIJAS.get((nivel, f"{t}-{n}", lec, tit)) or mejor_seccion(html, tit + " " + (slug or "").replace("-", " "), sec)
        prac = f"practica-{t}-{n}.html" if os.path.exists(os.path.join(ROOT, carpeta, f"practica-{t}-{n}.html")) else ""
        destino = leccion + ("#" + ancla if ancla else "")
        partes.append(bloque[ult:m.start()] + f'{tema}: [{nivel}, "{lec}", "{tit}", "{destino}", "{prac}"]')
        ult = m.end()
        print(f"  N{nivel} {lec:<5} {tit[:38]:<38} → {destino}  ·  {prac or '—'}")
    s = s[:a0] + "".join(partes) + bloque[ult:] + s[b0:]
    rep = [('const BASE_SITIO = "https://zhemaria.github.io/";', f'const BASE_SITIO = "/{base}/";'),
           ('const REPO_NIVEL = { 1: "clases_leng1/", 2: "clases_leng2/", 3: "clases_leng3/", 4: "clases_leng4/" };',
            'const REPO_NIVEL = { 1: "nivel-1/", 2: "nivel-2/", 3: "nivel-3/", 4: "nivel-4/" };'),
           ('const BASE_INTERACTIVO = BASE_SITIO + "gramatica/";', 'const BASE_INTERACTIVO = BASE_SITIO;'),
           ('const RECURSO_GENERAL = [BASE_INTERACTIVO + "n3-repaso.html", "Repaso general de Artes del Lenguaje"];',
            'const RECURSO_GENERAL = [BASE_SITIO + "nivel-4/practica-8-3.html", "Evaluación final del Nivel 4"];'),
           ("practica: r[4] ? (/^https?:/.test(r[4]) ? r[4] : BASE_INTERACTIVO + r[4]) : \"\"",
            "practica: r[4] ? BASE_SITIO + REPO_NIVEL[r[0]] + r[4] : \"\""),
           ("<title>Examen de Artes del Lenguaje GED — Secciones 1 y 3</title>",
            "<title>Examen de práctica de Razonamiento a través de las Artes del Lenguaje GED — LearnGED</title>"),
           ("Creado por el prof. José M. Fernández con Claude Sonnet 4.6<br>", "Creado por el prof. José M. Fernández con Claude<br>"),
           ("Abarca las secciones 1 y 3 (excluye la Respuesta Extendida)",
            'Abarca las secciones 1 y 3. La Sección 2 se practica aparte: <a href="respuesta-extendida.html">Respuesta extendida</a>')]
    for a, b in rep:
        assert a in s, a
        s = s.replace(a, b)
    s = P.marca(s, "es", calculadora=False)
    s = P.tema_learnged(s)
    s, pantalla = examen_ged_b.aplicar(s, "Artes del Lenguaje", calculadora=False, formulas=False, lang="es", fin="entregarParte",
                                       izq=("passage-panel", "question-context", "stimulus-panel"), rango="rangoParte", fin_texto="gedTextoFin", seccion="Sección 1")
    # texto del botón de entrega según la sección (la revisión es una por sección, como en el examen oficial)
    i = s.rindex("</body>")
    s = s[:i] + '<script>function gedTextoFin(){ return currentSection === 1 ? "Entregar la Sección 1" : "Terminar examen"; }</script>\n' + s[i:]
    a = '<li>🧠 <strong>Niveles DOK:</strong> 20% DOK-1, 80% DOK-2/3</li>'
    assert a in s
    s = s.replace(a, a + "\n" + pantalla.replace("__HERR__", ""), 1)
    s = s.replace('<h1 class="start-title">', '<p style="margin:0 0 6px;font-weight:700"><a href="/es/" style="color:#1E3A5F">LearnGED</a> · <a href="/es/artes-del-lenguaje/" style="color:#1E3A5F">Artes del Lenguaje</a></p>\n        <h1 class="start-title">', 1)
    P.escribir(out, s)


if __name__ == "__main__":
    main()
