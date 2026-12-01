# -*- coding: utf-8 -*-
"""LearnGED · utilidades comunes para traer a LearnGED los exámenes de práctica de GEDparaHispanos (motor B).

Lo usan build_examen_sociales.py, build_examen_matematicas.py y build_examen_lenguaje.py (y sus versiones en inglés).
  · marca(s): GEDparaHispanos → LearnGED, EmailJS local, favicon, código 9999;
  · numeros_eeuu(s, inicio, fin): punto decimal y coma de miles en el banco de preguntas (estilo del examen GED);
  · titulos(ruta_indice, patron): títulos de las lecciones de LearnGED leídos de un índice de curso.
"""
import os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CDN_EMAILJS = '<script src="https://cdn.jsdelivr.net/npm/@emailjs/browser@4/dist/email.min.js"></script>'


def leer(nombre):
    return open(os.path.join(ROOT, "tools", "examen_src", nombre), encoding="utf-8").read()


def escribir(rel, s):
    # Las bases de los enlaces del informe (CURSO, BASE_SITIO) se vuelven absolutas al abrir la página: el informe también se
    # manda por correo, y allí un enlace «/rla/...» no llevaría a ninguna parte.
    s = re.sub(r'const (CURSO|BASE_SITIO) = "(/[^"]*)";',
               r'const \1 = (/^https?:/.test(location.origin) ? location.origin : "https://www.learnged.com") + "\2";', s)
    s = correo_profesor(s)
    ruta = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    open(ruta, "w", encoding="utf-8").write(s)
    print("ok", rel)


def correo_profesor(s):
    """Correo del profesor (js/correo-profesor.js): el código de clase viene con 9999; si el estudiante pone otro,
    puede escribir el correo de su profesor, y la copia automática del informe va a ese correo, con copia (Cc) a CORREO_DOCENTE
    para el procesador de grupo.
    Solo en los exámenes con pantalla inicial de nombre y código de clase (campoGrupoInicio)."""
    if "campoGrupoInicio" not in s:
        return s
    s, n = re.subn(r'\b(armarParametros|construirParametros)\(CORREO_DOCENTE, CC_EN_COPIA_DOCENTE,',
                   r'\1(correoDestinoDocente(CORREO_DOCENTE), copiaDocente(CORREO_DOCENTE, CC_EN_COPIA_DOCENTE),', s)
    assert n == 1, ("copia al docente", n)
    # Textos del envío por correo que habían quedado en español en la versión en inglés, y la frase de la copia
    # al profesor, que ahora depende de que el estudiante haya escrito su correo.
    if '<html lang="en"' in s:
        s = s.replace('"Enviando…"', '"Sending…"').replace('"Enviado"', '"Sent"')
    s = s.replace("Your instructor receives a copy.", "If you gave your teacher’s email, your teacher also receives a copy.")
    s = s.replace("Tu instructor recibe una copia.", "Si escribiste el correo de tu profesor, tu profesor también recibe una copia.")
    if "/js/correo-profesor.js" not in s:
        i = s.rindex("</body>")   # el último: el examen lleva «</body>» dentro de la plantilla del informe
        s = s[:i] + '<script src="/js/correo-profesor.js"></script>\n' + s[i:]
    return s


def titulos(rel_indice, patron=r'<a href="leccion-(\d-\d)\.html">([^<]+)'):
    h = open(os.path.join(ROOT, rel_indice), encoding="utf-8").read()
    return {m.group(1): re.sub(r"<[^>]+>", "", m.group(2)).strip() for m in re.finditer(patron, h)}


def numeros_eeuu(s, inicio, fin="\n];"):
    """Entre inicio y fin (el banco de preguntas), escribe los números como el examen GED: 5.0 y 10,000.
    Solo el texto: nunca las etiquetas ni sus atributos."""
    a = s.index(inicio)
    b = s.index(fin, a)
    partes = re.split(r"(<[^>]*>)", s[a:b])
    for k, p in enumerate(partes):
        if p.startswith("<"):
            continue
        p = re.sub(r"(?<![\d.,])(\d+),(\d{1,2})(?![\d,])", r"\1.\2", p)
        p = re.sub(r"(?<![\d.,])(\d{1,3})((?: \d{3})+)(?![\d])", lambda m: m.group(1) + m.group(2).replace(" ", ","), p)
        partes[k] = p
    return s[:a] + "".join(partes) + s[b:]


def marca(s, lang="es", color="#1e3a5f", calculadora=True):
    """Marca LearnGED, EmailJS local, favicon, fuentes y (si hace falta) la calculadora TI-30XS de LearnGED."""
    assert CDN_EMAILJS in s
    s = s.replace(CDN_EMAILJS, '<script src="/js/email.min.js"></script>')
    s = s.replace("GEDparaHispanos", "LearnGED").replace("www.gedparahispanos.com", "www.learnged.com")
    extra = '    <link rel="icon" href="/favicon.svg" type="image/svg+xml" />\n'
    if calculadora:
        js = "/js/calculadora.js" if lang == "es" else "/js/calculator.js"
        extra += f'    <script src="{js}" data-color="{color}" data-boton="no" data-hoja="no" data-pistas="no" defer></script>\n'
    s = s.replace("</head>", extra + "</head>", 1)
    return s


def grupo_9999(s, lang="es"):
    a = "Son los cuatro caracteres que te dio tu profesor, por ejemplo 3A01."
    if lang == "es" and a in s and "9999" not in s[s.index(a):s.index(a) + 300]:
        b = a + " Sin ellos, tu informe llega sin clase."
        if b in s:
            a = b
        s = s.replace(a, a + " Si estudias por tu cuenta, escribe <strong>9999</strong>.", 1)
    return s


def tema_learnged(s):
    """Viste la portada y el informe del examen con la paleta de LearnGED (azul marino, verde azulado y mostaza)."""
    css = """
    <style>
      /* ===== Paleta de LearnGED para la portada y el informe ===== */
      body{font-family:"Atkinson Hyperlegible",system-ui,"Segoe UI",Arial,sans-serif;background:#f4f1ea}
      .start-screen,#resultsScreen,#breakScreen{background:#fff;border-top:6px solid #1E3A5F}
      .start-title,.start-screen h1,#resultsScreen h2{color:#1E3A5F}
      .start-button,.nav-button,.btn-informe{background:#2A7F86!important;border-color:#2A7F86!important;color:#fff!important}
      .start-button:hover,.nav-button:hover{background:#1F5F66!important}
      .start-description p[style*="border-left"]{background:#fdf6e6!important;border-left-color:#D9A23B!important}
    </style>
"""
    return s.replace("</head>", css + "</head>", 1)
