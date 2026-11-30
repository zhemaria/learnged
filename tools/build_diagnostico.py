"""LearnGED · Rumbo al college · Diagnóstico de matemáticas estilo ALEKS (EN/ES).
  college/math-diagnostic.html   y   es/rumbo-al-college/diagnostico-matematicas.html
El motor está en college/diagnostic.js. Las áreas y sus lecciones salen de tools/college_datos.py (AREAS);
los títulos de las lecciones se leen de los índices de cada nivel, así que siempre coinciden.
Uso: python3 tools/build_diagnostico.py
"""
import os, sys, re, json, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paginas import pagina, escribe, ROOT
import college_datos as D


def titulos(lang):
    t = {}
    for n in (1, 2, 3, 4):
        ruta = f"math/level-{n}/index.html" if lang == "en" else f"es/matematicas/nivel-{n}/index.html"
        s = open(os.path.join(ROOT, ruta), encoding="utf-8").read()
        for f, tit in re.findall(r'href="(?:lesson|leccion)-(\d-\d)\.html"[^>]*>(.*?)</a>', s):
            t[(n, f)] = html.unescape(re.sub("<[^>]+>", "", tit)).strip()
    return t


def construir(lang):
    en = lang == "en"
    T = lambda a, b: a if en else b
    tit = titulos(lang)
    areas = []
    for k, a_en, a_es, lecs, col in D.AREAS:
        l = [{"t": f'{T("Math Level", "Matemáticas, Nivel")} {n} · {tit[(n, f)]}', "h": D.mate(n, f, lang)} for n, f in lecs]
        l += [{"t": f'{T("Road to College", "Rumbo al college")} {c} · {T(*D.LECCIONES[c - 1][:2])}', "h": D.leccion(c, lang)} for c in col]
        areas.append({"k": k, "nombre": T(a_en, a_es), "lecciones": l})
    cfg = {"areas": areas, "plan4": D.url("plan", lang) + "#p4", "plan8": D.url("plan", lang) + "#p8"}
    titulo = T("Math diagnostic (ALEKS style)", "Diagnóstico de matemáticas (estilo ALEKS)")
    lista_areas = "".join(f"<li>{T(a[1], a[2])}</li>" for a in D.AREAS)
    cuerpo = f'''<h1><img src="/img/leo-piensa.svg" alt="">{titulo}</h1>
<section class="bloque" id="d-inicio" aria-labelledby="d-ini-t">
<h2 id="d-ini-t">{T("Before you start", "Antes de empezar")}</h2>
<p>{T("This diagnostic works like a college math placement test such as ALEKS: 30 questions on the ten areas these tests cover, from fractions to logarithms and trigonometry. It is not an ALEKS test and does not give an ALEKS score. Its value is the <strong>study plan</strong> it gives you at the end.", "Este diagnóstico funciona como un examen de ubicación de matemáticas del college, por ejemplo ALEKS: 30 preguntas sobre las diez áreas que cubren esos exámenes, desde las fracciones hasta los logaritmos y la trigonometría. No es un examen de ALEKS ni da un puntaje de ALEKS. Su valor está en el <strong>plan de estudio</strong> que le da al final.")}</p>
<h3>{T("As on the real test", "Como en el examen real")}</h3>
<ul><li>{T("<strong>You type the answers.</strong> Only a few questions have choices.", "<strong>Usted escribe las respuestas.</strong> Solo algunas preguntas tienen opciones.")}</li>
<li>{T("<strong>No calculator.</strong> Have paper and a pencil.", "<strong>Sin calculadora.</strong> Tenga papel y lápiz.")}</li>
<li>{T("<strong>No clock, but no going back:</strong> once you submit an answer, you cannot change it.", "<strong>Sin reloj, pero sin volver atrás:</strong> una vez que envía una respuesta, no puede cambiarla.")}</li>
<li>{T("If you have no idea how to start, press <strong>“I don’t know.”</strong> If you know part of it, try it: that tells the plan more.", "Si no sabe ni cómo empezar, pulse <strong>«No lo sé»</strong>. Si sabe una parte, inténtelo: eso le dice más al plan.")}</li>
<li>{T("Plan for 45 to 90 minutes, without help.", "Calcule entre 45 y 90 minutos, sin ayuda.")}</li></ul>
<details><summary>{T("The ten areas", "Las diez áreas")}</summary><ol type="A">{lista_areas}</ol></details>
{D.infografia("aleks", lang)}
<p class="fecha" id="d-previo" hidden></p>
<div class="campo"><label for="d-nombre">{T("Your name", "Su nombre")} <span class="ayuda">{T("Optional. It appears on your plan, in case you print it or send it to your teacher.", "Opcional. Aparece en su plan, por si lo imprime o lo envía a su profesor.")}</span></label><input type="text" id="d-nombre" autocomplete="name"></div>
<div class="fila-btn"><button type="button" class="btn" id="d-empezar">{T("Start the diagnostic", "Empezar el diagnóstico")}</button></div>
</section>

<section class="bloque" id="d-prueba" hidden aria-labelledby="d-num">
<div class="progreso" aria-hidden="true"><div id="d-barra"></div></div>
<p class="d-numero"><strong id="d-num" tabindex="-1"></strong></p>
<p class="d-enun" id="d-enun"></p>
<div id="d-zona"></div>
<p class="d-ayuda" id="d-ayuda"></p>
<p class="d-aviso" id="d-aviso" role="alert"></p>
<div class="fila-btn"><button type="button" class="btn sec" id="d-nose">{T("I don’t know", "No lo sé")}</button><button type="button" class="btn" id="d-sig"></button></div>
</section>

<section class="bloque" id="d-res" hidden aria-labelledby="d-res-t">
<h2 id="d-res-t" tabindex="-1">{T("Your results and your study plan", "Sus resultados y su plan de estudio")}</h2>
<p class="fecha" id="d-meta"></p>
<div class="resultado-diag"><img src="/img/leo-felicidades.svg" alt=""><div><p>{T("Correct answers", "Respuestas correctas")}</p><p class="grande" id="d-total"></p></div></div>
<p id="d-band"></p>
<h3>{T("Your plan, area by area", "Su plan, área por área")}</h3>
<p>{T("🔴 Study: 0 or 1 of 3. 🟡 Review: 2 of 3. 🟢 Ready: 3 of 3. Each area shows the lessons that teach it.", "🔴 Estudiar: 0 o 1 de 3. 🟡 Repasar: 2 de 3. 🟢 Listo: 3 de 3. Cada área muestra las lecciones que la enseñan.")}</p>
<ol class="d-areas" id="d-areas"></ol>
<p class="clave" id="d-semanas"></p>
<h3 class="no-imprimir">{T("Share it with your teacher", "Compártalo con su profesor")}</h3>
<p class="no-imprimir">{T("If you have a teacher or a tutor, send them your plan so they can help you with it. Nothing is sent automatically: your email program opens with the plan already written.", "Si tiene profesor o tutor, envíele su plan para que lo ayude con él. No se envía nada automáticamente: se abre su programa de correo con el plan ya escrito.")}</p>
<div class="campo no-imprimir"><label for="d-correo">{T("Your teacher’s email", "Correo de su profesor")} <span class="ayuda">{T("Optional. You can also write it in your email program.", "Opcional. También puede escribirlo en su programa de correo.")}</span></label><input type="email" id="d-correo" autocomplete="email"></div>
<div class="fila-btn no-imprimir"><a class="btn" id="d-mail" href="#">✉️ {T("Email my plan", "Enviar mi plan por correo")}</a><button type="button" class="btn sec" id="d-copiar">📋 {T("Copy my plan", "Copiar mi plan")}</button><button type="button" class="btn sec" id="d-imprimir">🖨️ {T("Print or save as PDF", "Imprimir o guardar en PDF")}</button></div>
<p class="no-imprimir" id="d-copia" role="status"></p><textarea id="d-copia-manual" class="no-imprimir" hidden readonly aria-label="{T("Plan to copy", "Plan para copiar")}"></textarea>
<details class="d-det"><summary>{T("See every question with its answer", "Ver cada pregunta con su respuesta")}</summary>
<div class="tabla-scroll"><table class="datos"><caption>{T("Your answers", "Sus respuestas")}</caption><thead><tr><th scope="col">#</th><th scope="col">{T("Question", "Pregunta")}</th><th scope="col">{T("Your answer", "Su respuesta")}</th><th scope="col">{T("Correct answer", "Respuesta correcta")}</th><th scope="col"><span class="sr">{T("Result", "Resultado")}</span></th></tr></thead><tbody id="d-detalle"></tbody></table></div></details>
<div class="ojo">{T("This is a practice diagnostic from LearnGED, not an ALEKS score, and it does not decide your placement. Your college decides with its own test and measures.", "Este es un diagnóstico de práctica de LearnGED, no un puntaje de ALEKS, y no decide su ubicación. Su college decide con su propio examen y sus medidas.")}</div>
<div class="fila-btn no-imprimir"><button type="button" class="btn sec" id="d-otra">{T("Take the diagnostic again", "Hacer el diagnóstico otra vez")}</button><a class="btn sec" href="{D.url("hub", lang)}">{T("Back to Road to College", "Volver a Rumbo al college")}</a></div>
</section>'''
    scripts = f'<script>window.DIAG = {json.dumps(cfg, ensure_ascii=False)};</script>\n<script src="/college/diagnostic.js?v=1"></script>'
    ruta = f"{D.CARPETA[lang]}/{D.ARCH['diagnostico'][0 if en else 1]}"
    escribe(ruta, pagina(lang, titulo, cuerpo, D.url("diagnostico", "es" if en else "en"),
            desc=T("A free practice diagnostic for college math placement tests like ALEKS, with a personal study plan.", "Un diagnóstico de práctica gratuito para los exámenes de ubicación de matemáticas como ALEKS, con un plan de estudio personal."),
            migas=[(T("Road to College", "Rumbo al college"), D.url("hub", lang)), (titulo, None)], css=["/college/college.css?v=3"], scripts=scripts,
            constructor="tools/build_diagnostico.py", main_cls="wrap col"))


if __name__ == "__main__":
    for lang in ("en", "es"):
        construir(lang)
