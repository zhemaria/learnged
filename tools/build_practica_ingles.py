"""LearnGED · Rumbo al college · práctica en inglés (solo en inglés, con una guía plegable en español).
  college/reading-to-write.html   Reading to Write: artículo, preguntas, ensayo (guía de 1 a 6; evaluación por IA con la clave de Groq del estudiante)
  college/writing-practice.html   Writing estilo ACCUPLACER: tres series de 5 preguntas sobre textos con partes subrayadas
Uso: python3 tools/build_practica_ingles.py
"""
import os, sys, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paginas import pagina, escribe
import college_datos as D
from practica_ingles_datos import ARTICULOS, PROMPT, GUIA, SERIES, PISTAS

CSS = ["/college/college.css?v=3", "/college/ingles.css?v=1"]


def guia_es(contenido):
    return f'<details class="guia-es" lang="es"><summary>🇪🇸 Guía en español</summary><div>{contenido}</div></details>'


def rtw():
    arts = [{"id": a["id"], "titulo": a["titulo"], "texto": a["texto"], "preguntas": a["preguntas"]} for a in ARTICULOS]
    botones = "".join(f'<button type="button" class="btn sec" data-art="{i}">{a["titulo"]}</button>' for i, a in enumerate(ARTICULOS))
    guia = "".join(f'<tr><th scope="row">{n}</th><td>{d}</td></tr>' for n, d in GUIA)
    es = guia_es("""<p>Esta práctica imita las partes 2 y 3 del examen <strong>Reading to Write (RTW)</strong> de los City Colleges of Chicago: leer un artículo, responder preguntas de comprensión y escribir un ensayo de varios párrafos que responde al artículo. Es en inglés, como el examen.</p>
<ol><li><strong>Elija un artículo</strong> y léalo dos veces: la primera para entender el tema, la segunda para subrayar (en un papel) la idea principal y los ejemplos.</li>
<li><strong>Responda las 7 preguntas</strong> y pulse <em>Check my answers</em>. Verá la explicación de cada una.</li>
<li><strong>Planifique el ensayo</strong> en los recuadros: idea principal del autor, su propósito, su postura y sus ejemplos.</li>
<li><strong>Escriba el ensayo</strong> (unos cinco párrafos). Puede activar el reloj de 90 minutos, como en el examen. El borrador se guarda en esta computadora.</li>
<li><strong>Califíquelo</strong> con la guía de 1 a 6. Si ya tiene una clave gratuita de Groq (la misma del evaluador de la respuesta extendida de LearnGED), puede pedir además una evaluación con inteligencia artificial, con comentarios en inglés y un resumen en español.</li></ol>
<p>En los City Colleges, un <strong>6</strong> da acceso a English 101. Esta práctica no da un puntaje oficial: le ayuda a saber qué mejorar.</p>""" + D.infografia("lectura", "es") + D.infografia("escritura", "es"))
    cuerpo = f'''<h1><img src="/img/leo-pista.svg" alt="">Reading to Write practice</h1>
<p class="lead">Read an article, answer questions about it, and write a multi-paragraph essay in response, as on the City Colleges of Chicago Reading to Write (RTW) test. All articles are original LearnGED texts.</p>
{es}
{D.infografia("lectura", "en")}
{D.infografia("escritura", "en")}
<ul class="indice"><li><a href="#read">1. Read</a></li><li><a href="#questions">2. Questions</a></li><li><a href="#essay">3. Essay</a></li><li><a href="#score">4. Score</a></li><li><a href="#self">5. Self-placement</a></li></ul>
<section class="bloque" id="read"><h2>1. Choose an article and read it</h2>
<p>Read it twice: once for the big picture, once to note the main idea and the examples. On the real test, plan about 30 minutes for reading and questions.</p>
<div class="selector" role="group" aria-label="Articles">{botones}</div>
<article class="articulo" id="articulo" tabindex="0" aria-live="polite"></article></section>
<section class="bloque c-rust" id="questions"><h2>2. Reading questions</h2><div id="preguntas"></div>
<div class="fila-btn"><button type="button" class="btn" id="btn-revisar">Check my answers</button></div><p class="resultado-q" id="res-q" role="status"></p>
<a class="arriba" href="#main">↑ Back to top</a></section>
<section class="bloque c-mustard" id="essay"><h2>3. Write your essay</h2>
<p class="consigna"><strong>Prompt.</strong> {PROMPT}</p>
<details class="plan-ensayo" open><summary>Plan first (about 15 minutes)</summary>
<div class="campo"><label for="pl-idea">The author’s main idea, in my own words</label><textarea id="pl-idea" rows="2"></textarea></div>
<div class="campo"><label for="pl-por">Why the author wrote it (purpose)</label><textarea id="pl-por" rows="2"></textarea></div>
<div class="campo"><label for="pl-yo">My position: I agree / disagree / partly agree because…</label><textarea id="pl-yo" rows="2"></textarea></div>
<div class="campo"><label for="pl-ej">My examples (from the article and from my life)</label><textarea id="pl-ej" rows="3"></textarea></div>
<p class="fecha">A five-paragraph plan: 1 introduction (main idea + your position) · 2–4 one reason per paragraph, each with an example · 5 conclusion.</p></details>
<div class="reloj-ensayo"><button type="button" class="btn sec" id="btn-reloj">⏱ Start the 90-minute clock</button> <span id="reloj" aria-live="off"></span></div>
<label for="ensayo" class="sr">Your essay</label><textarea id="ensayo" class="ensayo" rows="18" spellcheck="true" placeholder="Write your essay here…"></textarea>
<p class="contador" id="contador" aria-live="polite"></p>
<a class="arriba" href="#main">↑ Back to top</a></section>
<section class="bloque c-navy" id="score"><h2>4. Score your essay</h2>
<p>Read your essay with this guide and choose the description that fits best. Be honest: the goal is to know what to improve.</p>
<div class="tabla-scroll" role="region" tabindex="0" aria-label="Scoring guide"><table class="datos"><caption>LearnGED scoring guide, 1 to 6 (similar in spirit to placement essay scoring; not an official rubric)</caption><thead><tr><th scope="col">Score</th><th scope="col">Description</th></tr></thead><tbody>{guia}</tbody></table></div>
<h3>Get feedback from AI (optional)</h3>
<p>This uses your own free Groq key, the same one as the LearnGED <a href="/rla/evaluator.html">extended response scorer</a>. Your essay and the article are sent to Groq to be scored; nothing is saved by LearnGED.</p>
<div id="ia-clave" hidden><div class="campo"><label for="clave">Your Groq key <span class="ayuda">It starts with “gsk_”. It is saved only in this browser. <a href="/rla/evaluator.html">How to get a free key</a>.</span></label><input type="password" id="clave" autocomplete="off"></div></div>
<label class="opcion-es"><input type="checkbox" id="resumen-es" checked> Add a short summary in Spanish / Agregar un resumen en español</label>
<div class="fila-btn"><button type="button" class="btn" id="btn-ia">Score my essay with AI</button></div>
<p class="d-aviso" id="ia-estado" role="status"></p>
<div class="informe-ia" id="informe" hidden></div>
<a class="arriba" href="#main">↑ Back to top</a></section>
<section class="bloque c-olive" id="self"><h2>5. The self-placement paragraph</h2>
<p>The last part of RTW asks you to read short descriptions of the English courses and write a paragraph about the level that fits you. Practice it: in 20 minutes, write about your strengths and needs in reading and writing, and which course you think is right for you and why. There is no wrong answer; be specific and honest.</p>
<label for="auto" class="sr">Your self-placement paragraph</label><textarea id="auto" class="ensayo" rows="6"></textarea>
<p class="fecha">Your drafts are saved only in this browser.</p>
<p><a href="{D.url("hub", "en")}">← Road to College</a> · <a href="{D.url("hub", "es")}">Rumbo al college (en español)</a></p></section>'''
    js = f"<script>window.RTW = {json.dumps({'arts': arts, 'prompt': PROMPT, 'guia': GUIA}, ensure_ascii=False)};</script>\n<script src=\"/college/rtw.js?v=1\"></script>"
    escribe("college/reading-to-write.html", pagina("en", "Reading to Write practice", cuerpo, "/es/rumbo-al-college/",
            desc="Free practice for the City Colleges of Chicago Reading to Write placement test: articles, questions, and an essay scored 1 to 6.",
            migas=[("Road to College", D.url("hub", "en")), ("Reading to Write practice", None)], css=CSS, scripts=js, constructor="tools/build_practica_ingles.py", main_cls="wrap col"))


def writing():
    series = []
    for i, s in enumerate(SERIES):
        txt = re.sub(r"\[(\d)\](.*?)\[/\1\]", r'<span class="sub" id="s%d-u\1"><span class="n">\1</span>\2</span>' % i, s["texto"])
        series.append({"titulo": s["titulo"], "html": txt, "preguntas": [dict(q, h=PISTAS[(i, q["n"])]) for q in s["preguntas"]]})
    botones = "".join(f'<button type="button" class="btn sec" data-serie="{i}">{s["titulo"]}</button>' for i, s in enumerate(SERIES))
    es = guia_es("""<p>Esta práctica imita el examen <strong>Writing</strong> de ACCUPLACER (nueva generación), que usan muchos colleges de Illinois: se lee un texto corto con partes subrayadas y se elige la mejor versión de cada parte, o <strong>NO CHANGE</strong> (sin cambios) si ya está bien. Es en inglés, como el examen real, que tiene 25 preguntas (5 textos con 5 preguntas cada uno) y no tiene límite de tiempo.</p>
<ul><li>Lea primero el texto completo; después, cada parte subrayada con cada opción.</li>
<li><strong>NO CHANGE</strong> es la respuesta correcta a veces: no la descarte.</li>
<li>Si se equivoca, recibe una pista y otra oportunidad; al segundo error, la explicación.</li>
<li>Para repasar las reglas, vea las lecciones del Nivel 4 de <em>Language arts</em> (modificadores, estructura paralela, transiciones) y del Nivel 3 (oraciones completas y puntuación).</li></ul>""" + D.infografia("escritura", "es"))
    cuerpo = f'''<h1><img src="/img/leo-pista.svg" alt="">Writing practice (ACCUPLACER style)</h1>
<p class="lead">Revise and edit short passages, as on the Next-Generation ACCUPLACER Writing test. Choose the best version of each underlined part, or NO CHANGE if it is already correct. All passages are original LearnGED texts.</p>
{es}
{D.infografia("escritura", "en")}
<div class="selector" role="group" aria-label="Sets">{botones}</div>
<div class="zona-w"><article class="articulo pasaje" id="pasaje" tabindex="0"></article><div id="w-preguntas"></div></div>
<p class="resultado-q" id="w-res" role="status"></p>
<section class="bloque c-navy" id="review"><h2>Review the rules</h2><ul>
<li><a href="{D.rla(3, "1-2")}">Fragments and how to fix them</a> · <a href="{D.rla(3, "1-3")}">Run-ons and comma splices</a> (Language arts, Level 3)</li>
<li><a href="{D.rla(3, "2-1")}">Commas in series, introductions, and compound sentences</a> · <a href="{D.rla(3, "2-2")}">Commas with extra information</a> (Level 3)</li>
<li><a href="{D.rla(4, "1-1")}">Misplaced and dangling modifiers</a> · <a href="{D.rla(4, "1-2")}">Parallel structure</a> · <a href="{D.rla(4, "2-3")}">Transitions and conjunctive adverbs</a> (Level 4)</li></ul>
<p><a href="{D.url("hub", "en")}">← Road to College</a> · <a href="{D.url("hub", "es")}">Rumbo al college (en español)</a></p></section>'''
    js = f"<script>window.WR = {json.dumps(series, ensure_ascii=False)};</script>\n<script src=\"/college/writing.js?v=1\"></script>"
    escribe("college/writing-practice.html", pagina("en", "Writing practice (ACCUPLACER style)", cuerpo, "/es/rumbo-al-college/",
            desc="Free practice for the ACCUPLACER Writing placement test: revise and edit short passages.",
            migas=[("Road to College", D.url("hub", "en")), ("Writing practice", None)], css=CSS, scripts=js, constructor="tools/build_practica_ingles.py", main_cls="wrap col"))


if __name__ == "__main__":
    rtw(); writing()
