"""LearnGED · Rumbo al college · marco de las lecciones de precálculo y trigonometría (EN/ES).
Cada lección es una sola página: objetivos, secciones con ejemplos y gráficas, práctica con ejercicios que
cambian cada vez (motor /math/practice.js: pista al primer error, solución al segundo), quiz de 6 preguntas
(motor /math/lesson.js), lista de autoevaluación y palabras clave. El texto se escribe una vez con t("en", "es").
"""
import json, math, html as H
L = "en"


def t(en, es):
    return en if L == "en" else es


# ------------------------------------------------------------------ piezas
def caja(tipo, etiqueta, cuerpo):
    cls, et = ("caja-tip", "et-verde") if tipo == "tip" else ("caja-ojo", "et-ambar")
    return f'<div class="caja {cls}"><span class="etiqueta {et}">{etiqueta}</span>{cuerpo}</div>'


def ejemplo(titulo, pasos):
    p = "".join(f'<p class="paso"><span aria-hidden="true" class="n">{m}</span><strong>{b}</strong> {r}</p>' for m, b, r in pasos)
    return f'<div class="ejemplo"><p class="titulo-ej">{titulo}</p>{p}</div>'


def tabla(caption, cabeza, filas):
    th = "".join(f'<th scope="col">{c}</th>' for c in cabeza)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in f) + "</tr>" for f in filas)
    return f'<div class="tabla-scroll" role="region" tabindex="0" aria-label="{H.escape(caption)}"><table class="tabla-trad"><caption class="cap-oculto">{caption}</caption><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


def formula(x):
    return f'<p class="formula-c">{x}</p>'


def practica(pid, titulo, intro=""):
    """Módulo de práctica generada en JS: el generador se registra en el bloque js con creaPracticaOM('pid', gen)."""
    return (f'<div class="practica gen" id="{pid}"><div class="cabe"><span aria-hidden="true" class="ico">✏️</span><h3>{titulo}</h3></div>'
            + (f"<p>{intro}</p>" if intro else "") +
            f'<div class="enun" id="{pid}-enun"></div><div class="opciones" id="{pid}-opciones"></div><div class="fb" id="{pid}-fb" role="status" aria-live="polite"></div>'
            f'<div class="fila-btn"><button type="button" class="btn btn-sec" id="{pid}-nuevo">{t("New exercise", "Otro ejercicio")}</button></div><p class="marcador-p" id="{pid}-marcador"></p></div>')


# ------------------------------------------------------------------ gráficas (SVG)
AZUL, ROJO, VERDE, MORADO = "#1565c0", "#c62828", "#2e7d32", "#6a1b9a"


def plano(fs, x0, x1, y0, y1, aria, paso=1, ancho=340, puntos=(), rotulos=(), asintotas=(), unidad_x=None, paso_y=None, ey=1, asint_h=()):
    paso_y = paso_y or paso
    """fs: [(funcion, color, etiqueta)]; dibuja ejes, cuadrícula, curvas (con cortes en discontinuidades)."""
    W = 300; esc = W / (x1 - x0); Ht = (y1 - y0) * esc * ey; pad = 22
    X = lambda x: pad + (x - x0) * esc
    Y = lambda y: pad + (y1 - y) * esc * ey
    s = []
    k = math.ceil(x0 / paso) * paso
    while k <= x1 + 1e-9:
        s.append(f'<line x1="{X(k):.1f}" y1="{Y(y1):.1f}" x2="{X(k):.1f}" y2="{Y(y0):.1f}" stroke="#e3e7ec" stroke-width="1"/>'); k += paso
    k = math.ceil(y0 / paso_y) * paso_y
    while k <= y1 + 1e-9:
        s.append(f'<line x1="{X(x0):.1f}" y1="{Y(k):.1f}" x2="{X(x1):.1f}" y2="{Y(k):.1f}" stroke="#e3e7ec" stroke-width="1"/>'); k += paso_y
    if y0 <= 0 <= y1: s.append(f'<line x1="{X(x0)-6:.1f}" y1="{Y(0):.1f}" x2="{X(x1)+6:.1f}" y2="{Y(0):.1f}" stroke="#10174f" stroke-width="1.8"/><text x="{X(x1)+10:.1f}" y="{Y(0)+5:.1f}" font-size="14" font-style="italic" fill="#10174f">x</text>')
    if x0 <= 0 <= x1: s.append(f'<line x1="{X(0):.1f}" y1="{Y(y1)-6:.1f}" x2="{X(0):.1f}" y2="{Y(y0)+6:.1f}" stroke="#10174f" stroke-width="1.8"/><text x="{X(0)+6:.1f}" y="{Y(y1)-8:.1f}" font-size="14" font-style="italic" fill="#10174f">y</text>')
    # números de los ejes (se dibujan al final, encima de las curvas, con halo blanco)
    curvas_ini = len(s)
    k = math.ceil(x0 / paso) * paso
    while k <= x1 + 1e-9:
        if abs(k) > 1e-9 and y0 <= 0 <= y1:
            lab = unidad_x(k) if unidad_x else (str(int(k)) if float(k).is_integer() else f"{k:g}")
            s.append(f'<text x="{X(k):.1f}" y="{Y(0)+15:.1f}" font-size="10.5" text-anchor="middle" fill="#37474f" paint-order="stroke" stroke="#fff" stroke-width="3">{lab.replace("-", "−")}</text>')
        k += paso
    k = math.ceil(y0 / paso_y) * paso_y
    while k <= y1 + 1e-9:
        if abs(k) > 1e-9 and x0 <= 0 <= x1:
            lab = str(int(k)) if float(k).is_integer() else f"{k:g}"
            s.append(f'<text x="{X(0)-5:.1f}" y="{Y(k)+4:.1f}" font-size="10.5" text-anchor="end" fill="#37474f" paint-order="stroke" stroke="#fff" stroke-width="3">{lab.replace("-", "−")}</text>')
        k += paso_y
    nums = s[curvas_ini:]; del s[curvas_ini:]
    for a in asint_h:
        s.append(f'<line x1="{X(x0):.1f}" y1="{Y(a):.1f}" x2="{X(x1):.1f}" y2="{Y(a):.1f}" stroke="#9e9e9e" stroke-width="1.6" stroke-dasharray="6 4"/>')
    for a in asintotas:
        s.append(f'<line x1="{X(a):.1f}" y1="{Y(y1):.1f}" x2="{X(a):.1f}" y2="{Y(y0):.1f}" stroke="#9e9e9e" stroke-width="1.6" stroke-dasharray="6 4"/>')
    for f, color, et in fs:
        pts, trazo = [], []
        n = 400
        for i in range(n + 1):
            x = x0 + (x1 - x0) * i / n
            try:
                y = f(x)
            except (ValueError, ZeroDivisionError, OverflowError):
                y = None
            if y is None or y != y or y < y0 - 0.35 or y > y1 + 0.35:
                if len(pts) > 1: trazo.append(pts)
                pts = []; continue
            pts.append(f"{X(x):.1f},{Y(y):.1f}")
        if len(pts) > 1: trazo.append(pts)
        for p in trazo:
            s.append(f'<polyline points="{" ".join(p)}" fill="none" stroke="{color}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')
    s.extend(nums)
    for (x, y, c) in puntos:
        s.append(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="4.5" fill="{c}" stroke="#fff" stroke-width="1.5"/>')
    for (x, y, txt, c) in rotulos:
        s.append(f'<text x="{X(x):.1f}" y="{Y(y):.1f}" font-size="13" font-weight="700" fill="{c}" paint-order="stroke" stroke="#fff" stroke-width="4">{txt}</text>')
    vb = f"0 0 {W + 2 * pad + 14:.0f} {Ht + 2 * pad:.0f}"
    return f'<svg viewBox="{vb}" role="img" aria-label="{H.escape(aria)}" style="width:100%;max-width:{ancho}px;height:auto;display:block;margin:12px auto;">{"".join(s)}</svg>'


# ------------------------------------------------------------------ página
def pagina(n, titulo, area, lema, objetivos, secciones, practica_js, quiz, lista, glosario, anterior, siguiente, otra):
    """secciones: [(id, titulo, html)]; quiz: [(pregunta, [(k, texto)], ok, {k: pista}, solucion)];
    lista: [(destreza, bien, casi, falta)]; glosario: [(termino, def)]; anterior/siguiente: (href, titulo) o None."""
    en = L == "en"
    home = "/" if en else "/es/"
    hub = "/college/" if en else "/es/rumbo-al-college/"
    secs = list(secciones) + [("s-quiz", t("Practice quiz", "Quiz de práctica"), None), ("s-lista", t("Self-check checklist", "Lista de autoevaluación"), None), ("s-palabras", t("Key words", "Palabras clave"), None)]
    idx = "".join(f'<li><a href="#{sid}">{tt}</a></li>' for sid, tt, _ in secs)
    cuerpo = ""
    for k, (sid, tt, h) in enumerate(secciones, 1):
        cuerpo += f'<section><h2 id="{sid}"><span aria-hidden="true" class="num-seccion">{k}</span>{tt}</h2>{h}<a class="volver-i" href="#indice">↑ {t("Back to contents", "Volver al índice")}</a></section>\n'
    letras = "ABCDEFGH"
    qz, qd = "", {}
    for i, (p, ops, ok, pistas, sol) in enumerate(quiz):
        L_ = letras[i]
        b = "".join(f'<button class="opcion" data-k="{k}" type="button">{x}</button>' for k, x in ops)
        qz += f'<div class="quiz-bloque" data-q="{L_}"><p class="qnum">{t("Question", "Pregunta")} {L_}</p><p class="pregunta" id="t-q{L_}">{p}</p><div aria-labelledby="t-q{L_}" class="opciones" role="group">{b}</div><div aria-live="polite" class="respuesta-int" role="status"></div></div>'
        qd[L_] = {"ok": ok, "hints": pistas, "solution": sol}
    rub = "".join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td><td>{d}</td></tr>' for a, b, c, d in lista)
    glo = "".join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in glosario)
    nav = ""
    if anterior: nav += f'<a href="{anterior[0]}">← {anterior[1]}</a>'
    if siguiente: nav += f'<a href="{siguiente[0]}" style="margin-left:auto">{siguiente[1]} →</a>'
    area_t = t("Precalculus", "Precálculo") if area == "precalc" else t("Trigonometry", "Trigonometría")
    LESSON = {"next": siguiente[1] if siguiente else "", "review": t("the lesson", "la lección"), "quiz": qd}
    return f'''<!DOCTYPE html>
<!-- LearnGED · Road to College · Lesson {n} ({"English" if en else "Spanish"}) — built by tools/build_college_lecciones.py
     José M. Fernández, ABE/ASE Math Master Teacher, Harry S. Truman College — City Colleges of Chicago · CC BY-NC-SA 4.0 -->
<html lang="{L}">
<head>
<meta charset="utf-8">
<meta content="width=device-width, initial-scale=1.0" name="viewport">
<title>{t("Lesson", "Lección")} {n} · {titulo} · LearnGED</title>
<meta content="CC BY-NC-SA 4.0" name="license"><link href="https://creativecommons.org/licenses/by-nc-sa/4.0/" rel="license">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="alternate" hreflang="{"es" if en else "en"}" href="{otra}">
<link rel="stylesheet" href="/math/lesson.css?v=3">
<link rel="stylesheet" href="/college/leccion.css?v=1">
</head>
<body>
<nav class="lg-bar" aria-label="LearnGED"><a class="lg-logo" href="{home}"><img src="/img/learnged-logo-horizontal.svg" alt="{t("LearnGED home", "Inicio de LearnGED")}" height="34"></a><a class="lg-link lg-inicio" href="{home}" style="margin-left:auto;border:1.5px solid #1E3A5F;border-radius:999px;padding:3px 12px"><span aria-hidden="true">🏠 </span>{t("Home", "Inicio")}</a><a class="lg-link" href="{hub}">{t("Road to College", "Rumbo al college")}</a><a class="lg-link" href="{otra}" lang="{"es" if en else "en"}">{"ES" if en else "EN"}</a></nav>
<a class="saltar" href="#indice">{t("Skip to the lesson contents", "Saltar al índice de la lección")}</a>
<header class="principal"><div class="envoltura-header">
<p class="ruta">{t("Road to College · Math beyond the GED", "Rumbo al college · Matemáticas más allá del GED")} · {area_t}</p>
<h1>{t("Lesson", "Lección")} {n} · {titulo}</h1>
<p class="lema">{lema}</p>
<div class="chips"><span class="chip"><span aria-hidden="true">⏱️</span> {t("About 3 hours with the practice · take breaks", "Unas 3 horas con la práctica · tome descansos")}</span><span class="chip"><span aria-hidden="true">🎓</span> {t("Beyond the GED: for college math", "Más allá del GED: para las matemáticas del college")}</span><button type="button" class="chip chip-calc" data-gph-calculadora><span aria-hidden="true">🧮</span> {t("Calculator", "Calculadora")}</button></div>
</div></header>
<div class="envoltura">
<section><div class="caja caja-objetivo"><h2><span aria-hidden="true" class="num-seccion">🎯</span>{t("What you will learn", "Qué aprenderá")}</h2><p>{t("When you finish this lesson, you will be able to:", "Al terminar esta lección, usted podrá:")}</p><ul>{"".join(f"<li>{o}</li>" for o in objetivos)}</ul></div></section>
<nav aria-labelledby="indice-titulo" class="indice" id="indice"><h2 id="indice-titulo">{t("Lesson contents", "Contenido de la lección")}</h2><ol>{idx}</ol></nav>
{cuerpo}
<section><h2 id="s-quiz"><span aria-hidden="true" class="num-seccion">{len(secciones) + 1}</span>{t("Practice quiz", "Quiz de práctica")}</h2>
<p>{t(f"Answer the <strong>{len(quiz)} questions</strong> and press <strong>Check my answers</strong>. If an answer is not right, you will get a hint and a second try.", f"Responda las <strong>{len(quiz)} preguntas</strong> y pulse <strong>Revisar mis respuestas</strong>. Si una respuesta no es correcta, recibirá una pista y otra oportunidad.")}</p>
<div id="quiz">{qz}</div>
<p style="text-align:center;margin-top:18px;"><button class="btn" id="btn-calificar" type="button">{t("Check my answers", "Revisar mis respuestas")}</button> <button class="btn btn-sec" id="btn-reintentar" style="display:none;" type="button">{t("Start the quiz again", "Empezar el quiz de nuevo")}</button></p>
<div aria-live="polite" class="marcador" id="marcador" role="status"><div aria-hidden="true" class="barra-prog"><span id="barra"></span></div><p class="puntaje" id="puntaje"></p><p class="mensaje" id="mensaje"></p></div>
</section>
<section><h2 id="s-lista"><span aria-hidden="true" class="num-seccion">{len(secciones) + 2}</span>{t("Self-check checklist", "Lista de autoevaluación")}</h2>
<div class="tabla-scroll" role="region" tabindex="0" aria-label="{t("Self-check checklist", "Lista de autoevaluación")}"><table class="tabla-rubrica"><caption class="cap-oculto">{t("Self-check checklist", "Lista de autoevaluación")}</caption><thead><tr><th scope="col">{t("Skill", "Destreza")}</th><th class="nivel-cab" scope="col">{t("Got it", "Lo domino")}</th><th class="nivel-cab" scope="col">{t("Getting there", "Voy bien")}</th><th class="nivel-cab" scope="col">{t("Needs more practice", "Necesito practicar")}</th></tr></thead><tbody>{rub}</tbody></table></div>
</section>
<section><h2 id="s-palabras"><span aria-hidden="true" class="num-seccion">📘</span>{t("Key words", "Palabras clave")}</h2><dl class="glosario">{glo}</dl>
<nav class="nav-lec" aria-label="{t("Lessons", "Lecciones")}">{nav}</nav></section>
</div>
<footer><p>LearnGED · {t("Road to College", "Rumbo al college")} · {t("Lesson", "Lección")} {n}</p><p>José M. Fernández, ABE/ASE Math Master Teacher, Harry S. Truman College — City Colleges of Chicago</p><p class="licencia">© 2026. {t("This work is licensed under", "Esta obra está bajo la licencia")} <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/" rel="license" target="_blank">Creative Commons BY-NC-SA 4.0</a>.</p><p class="licencia">{t("GED® is a registered trademark of the American Council on Education (ACE) and administered exclusively by GED Testing Service LLC under license. LearnGED is not affiliated with, endorsed by, or approved by ACE or GED Testing Service.", "GED® es una marca registrada del American Council on Education (ACE), administrada exclusivamente por GED Testing Service LLC bajo licencia. LearnGED no está afiliado a ACE ni a GED Testing Service, ni cuenta con su respaldo o aprobación.")}</p></footer>
<script>window.LESSON = {json.dumps(LESSON, ensure_ascii=False)};</script>
<script src="/math/lesson.js"></script>
<script src="/math/practice.js"></script>
<script src="/college/col-practica.js?v=1"></script>
<script src="/js/{"calculator" if en else "calculadora"}.js" data-color="#0d47a1" defer></script>
<script>
var T = function (en, es) {{ return ES ? es : en; }};
{practica_js}
</script>
</body>
</html>
'''
