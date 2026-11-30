"""LearnGED · Pruebas de ubicación («¿Por dónde empiezo?»), traídas de GEDparaHispanos.
Salen cuatro páginas:
  placement/math.html               es/ubicacion/matematicas.html            (las 30 preguntas de GPH, 30 minutos)
  placement/reading-writing.html    es/ubicacion/lectura-y-escritura.html    (cuatro bloques en escalera)
El motor es placement/placement.js; los bancos, placement/bank-math.js (bilingüe), bank-rla-es.js (de GPH)
y bank-rla-en.js (nuevo, para el camino en inglés). Uso: python3 tools/build_ubicacion.py
"""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paginas import pagina, escribe


def niveles(lang, materia):
    en = lang == "en"
    T = lambda a, b: a if en else b
    if materia == "math":
        base = (lambda k: f"/math/level-{k}/") if en else (lambda k: f"/es/matematicas/nivel-{k}/")
        nombres = [T("Math · Level 1 · Build your foundation", "Matemáticas · Nivel 1 · Iniciación y dominio numérico"),
                   T("Math · Level 2 · Connecting with algebra", "Matemáticas · Nivel 2 · Conectando con el álgebra"),
                   T("Math · Level 3 · Exploring geometry and statistics", "Matemáticas · Nivel 3 · Exploración geométrica y estadística"),
                   T("Math · Level 4 · Mastering the GED and problem solving", "Matemáticas · Nivel 4 · Dominio del GED y resolución de problemas")]
        desc = [T("Level 1 builds the base: whole numbers, the four operations, fractions, decimals, and your first measurements.", "El Nivel 1 construye la base: números enteros, las cuatro operaciones, fracciones, decimales y las primeras medidas."),
                T("Level 2 connects arithmetic with algebra: negative numbers, the order of operations, ratios, percents, interest, and basic statistics.", "El Nivel 2 conecta la aritmética con el álgebra: números negativos, orden de las operaciones, razones, porcentajes, interés y estadística básica."),
                T("Level 3 works with exponents, scientific notation, equations, geometry, volume, and data analysis.", "El Nivel 3 trabaja los exponentes, la notación científica, las ecuaciones, la geometría, el volumen y el análisis de datos."),
                T("Level 4 covers the hardest topics on the test: the coordinate plane, quadratics, systems, and functions.", "El Nivel 4 trata los temas más difíciles del examen: el plano cartesiano, las cuadráticas, los sistemas y las funciones.")]
        enf = [T("You will start with place value, adding and subtracting with large numbers, and multiplication.", "Empezará por el valor posicional, la suma y la resta con números grandes, y la multiplicación."),
               T("You will start with integers: adding, subtracting, multiplying, and dividing with signs.", "Empezará por los números enteros: sumar, restar, multiplicar y dividir con signos."),
               T("You will start with the laws of exponents and scientific notation.", "Empezará por las leyes de los exponentes y la notación científica."),
               T("You will start with the coordinate plane: distance, midpoint, and slope.", "Empezará por el plano cartesiano: distancia, punto medio y pendiente.")]
    else:
        base = (lambda k: f"/rla/level-{k}/") if en else (lambda k: (f"/es/artes-del-lenguaje/nivel-{k}/" + ("bienvenida.html" if k == 1 else "")))
        nombres = [T("Language arts · Level 1: Getting started with reading and writing", "Artes del lenguaje · Nivel 1: Iniciación a la lectura y la escritura"),
                   T("Language arts · Level 2: Connecting ideas and texts", "Artes del lenguaje · Nivel 2: Conectando ideas y textos"),
                   T("Language arts · Level 3: Exploring analysis and argument", "Artes del lenguaje · Nivel 3: Exploración del análisis y la argumentación"),
                   T("Language arts · Level 4: Mastering the GED and argumentative writing", "Artes del lenguaje · Nivel 4: Dominio del GED y escritura argumentativa")]
        desc = [T("Level 1 builds the base in English: letters and sounds, everyday words, and short, complete sentences.", "El Nivel 1 construye las bases: el alfabeto, los sonidos y las sílabas, la oración completa y las primeras estrategias para comprender lo que se lee."),
                T("Level 2 strengthens reading and the sentence: vocabulary, grammar and spelling, the main idea, and well-built paragraphs.", "El Nivel 2 afianza la lectura y la oración: fluidez, gramática, puntuación y ortografía, la idea principal y la escritura de párrafos con estructura."),
                T("Level 3 moves to inference: complete sentences, academic words, evidence, structure, literature, and arguments.", "El Nivel 3 lleva a la lectura inferencial: gramática avanzada, vocabulario académico, evidencia del texto, argumentos y la escritura argumentada."),
                T("Level 4 prepares you directly for the GED: two texts side by side, editing, evaluating arguments, and the extended response.", "El Nivel 4 prepara directamente para el GED: comprensión crítica, retórica y estilo, evaluación de argumentos y fuentes, y el ensayo argumentativo.")]
        enf = [T("You will start with letters, sounds, and everyday words.", "Sus primeros temas: el texto impreso y el alfabeto; sonidos, sílabas y palabras; construir oraciones."),
               T("You will start with vocabulary and the parts of the sentence.", "Sus primeros temas: fonética avanzada y fluidez lectora; gramática de la oración; puntuación, ortografía y registro."),
               T("You will start with complete sentences: fragments, run-ons, and comma splices.", "Sus primeros temas: gramática avanzada de la oración; puntuación avanzada y vocabulario académico; comprensión inferencial y evidencia textual."),
               T("You will start with complex sentences and the conventions the GED tests.", "Sus primeros temas: sintaxis compleja y convenciones; vocabulario avanzado y lenguaje figurado; comprensión crítica e inferencia compleja.")]
    return {k + 1: {"nombre": nombres[k], "enlace": base(k + 1), "desc": desc[k], "enfoque": enf[k]} for k in range(4)}


def construir(lang, materia):
    en = lang == "en"
    T = lambda a, b: a if en else b
    math = materia == "math"
    ruta = T("placement/math.html", "es/ubicacion/matematicas.html") if math else T("placement/reading-writing.html", "es/ubicacion/lectura-y-escritura.html")
    otra = ("/es/ubicacion/matematicas.html" if en else "/placement/math.html") if math else ("/es/ubicacion/lectura-y-escritura.html" if en else "/placement/reading-writing.html")
    nom = T("Math", "Matemáticas") if math else T("Reading and writing", "Lectura y escritura")
    titulo = T(f"{nom} placement test", f"Prueba de ubicación de {nom.lower() if not math else nom}")
    titulo = T(f"{nom} placement test", "Prueba de ubicación de " + ("Matemáticas" if math else "Lectura y escritura"))
    otra_prueba = (T("/placement/reading-writing.html", "/es/ubicacion/lectura-y-escritura.html") if math else T("/placement/math.html", "/es/ubicacion/matematicas.html"))
    otro_nom = T("reading and writing", "lectura y escritura") if math else T("math", "matemáticas")
    portada = T("/#start", "/es/#comenzar")
    examen = (T("/math/practice-exam.html", "/es/matematicas/examen.html") if math else T("/rla/practice-exam.html", "/es/artes-del-lenguaje/examen.html"))
    college = T("/college/", "/es/rumbo-al-college/")

    if math:
        como = T(f"""<ul>
<li>The test has <strong>30 questions</strong>, from Level 1 to Level 4: 8 + 8 + 8 + 6. They go from easier to harder.</li>
<li>You have <strong>30 minutes</strong>. When time runs out, the answers you have at that moment count, and you cannot keep answering: we want to know what you can do at test pace.</li>
<li>Do not use a calculator. Have paper and a pencil ready.</li>
<li>If you are not sure, press <strong>“Flag for review”</strong> and come back before you hand in the test.</li>
<li>Your level comes from your total: 0–7 correct → Level 1; 8–14 → Level 2; 15–21 → Level 3; 22–30 → Level 4.</li>
</ul>""", f"""<ul>
<li>La prueba tiene <strong>30 preguntas</strong>, del Nivel 1 al Nivel 4: 8 + 8 + 8 + 6. Van de más fáciles a más difíciles.</li>
<li>Tiene <strong>30 minutos</strong>. Si se acaba el tiempo, cuentan las respuestas que tenga en ese momento y ya no puede seguir respondiendo: queremos saber lo que usted sabe a ritmo de examen.</li>
<li>No use calculadora. Tenga a mano papel y lápiz.</li>
<li>Si duda, pulse <strong>«Marcar para revisar»</strong> y vuelva a esa pregunta antes de entregar la prueba.</li>
<li>Su nivel sale del total: 0–7 correctas → Nivel 1; 8–14 → Nivel 2; 15–21 → Nivel 3; 22–30 → Nivel 4.</li>
</ul>""")
        cfg = "{modo: 'continuo', materia: " + json.dumps(nom) + ", bloques: BLOQUES_MATE, minutos: 30, cortes: [0, 8, 15, 22]"
        banco = "/placement/bank-math.js"
        pie = T("Questions based on the Illinois ABE/ASE Mathematics Content Standards (revised February 2021). First version for GEDparaHispanos, 2025; revised 2026.", "Preguntas basadas en los Illinois ABE/ASE Mathematics Content Standards (revisión de febrero de 2021). Primera versión para GEDparaHispanos, 2025; revisada en 2026.")
        boton = T("Start the test", "Empezar la prueba")
    else:
        como = T("""<ul>
<li>The test has <strong>four blocks</strong>, one per level, and starts with Level 1.</li>
<li>Each block has <strong>10 questions</strong>: 6 about a text you read and 4 about words and grammar.</li>
<li>If you get <strong>8 or more</strong> right, the next block opens. If not, the test ends, and that is the level where you should start.</li>
<li>Each block has <strong>its own time</strong>, as on a real test. If it runs out, the answers you have at that moment count. Time you do not use does not carry over.</li>
<li>Between blocks the clock stops: you can rest before you go on.</li>
<li>This test is in English and places you in the <strong>English reading and writing course</strong>. If you prefer to study in Spanish, take the Spanish test (button EN | ES above).</li>
</ul>""", """<ul>
<li>La prueba tiene <strong>cuatro bloques</strong>, uno por nivel, y empieza por el Nivel 1.</li>
<li>Cada bloque tiene <strong>10 preguntas</strong>: 6 sobre un texto que usted lee y 4 de vocabulario y gramática.</li>
<li>Si acierta <strong>8 o más</strong>, se abre el bloque del nivel siguiente. Si no, la prueba termina y ese es el nivel por el que le conviene empezar.</li>
<li>Cada bloque tiene <strong>su propio tiempo</strong>, como en un examen real. Si se acaba, cuentan las respuestas que tenga en ese momento. El tiempo que le sobre no pasa al bloque siguiente.</li>
<li>Entre un bloque y otro el reloj se detiene: puede descansar antes de seguir.</li>
<li>Esta prueba es en español y lo ubica en el <strong>curso de Lectura y escritura en español</strong>. Si quiere estudiar en inglés, haga la prueba en inglés (botón EN | ES, arriba).</li>
</ul>""") + f"""<table class="plan"><caption>{T("The four blocks", "Los cuatro bloques")}</caption>
<thead><tr><th scope="col">{T("Block", "Bloque")}</th><th scope="col">{T("Questions", "Preguntas")}</th><th scope="col">{T("Time", "Tiempo")}</th></tr></thead><tbody>
""" + "".join(f"<tr><td>{T('Level', 'Nivel')} {k}</td><td>10</td><td>{m} {T('minutes', 'minutos')}</td></tr>" for k, m in ((1, 10), (2, 12), (3, 15), (4, 18))) + "</tbody></table>"
        cfg = "{modo: 'escalera', materia: " + json.dumps(nom) + ", bloques: BLOQUES_LECTURA, minutos: {1: 10, 2: 12, 3: 15, 4: 18}, paraAvanzar: 8"
        banco = T("/placement/bank-rla-en.js", "/placement/bank-rla-es.js")
        pie = T("Original questions written for the four levels of the LearnGED English reading and writing course (CCR levels A–E).", "Preguntas basadas en los Illinois ABE/ASE English Language Arts Content Standards y en los planes curriculares de Artes del lenguaje, Niveles 1–4 (GEDparaHispanos).")
        boton = T("Start with Level 1", "Empezar por el Nivel 1")

    pasos_js = ("function(n, todo){ var h = '';"
                f" if (n >= 3) h += '<li>{T('When you finish Level 4, check your pace with the ', 'Cuando termine el Nivel 4, mida su ritmo con el ')}<a href=\"{examen}\">{T('practice test', 'examen de práctica')}</a>.</li>';"
                f" if (todo) h += '<li>{T('You did very well. Look also at ', 'Le fue muy bien. Mire también ')}<a href=\"{college}\">{T('Road to College', 'Rumbo al college')}</a>{T(': the placement tests of the colleges in Illinois.', ': los exámenes de ubicación de los colleges de Illinois.')}</li>';"
                f" h += '<li>{T('Take the ', 'Haga también la ')}<a href=\"{otra_prueba}\">{T('placement test in ' + otro_nom, 'prueba de ubicación de ' + otro_nom)}</a>{T(', if you have not yet.', ', si todavía no la hizo.')}</li>'; return h; }}")
    cfg += ", niveles: " + json.dumps(niveles(lang, materia), ensure_ascii=False) + ", pasos: " + pasos_js + "}"

    cab = f'''<div class="ub-cab"><div class="wrap">
<p class="migas"><a href="{T("/", "/es/")}">{T("Home", "Inicio")}</a> › <a href="{portada}">{T("Not sure where to start?", "¿No sabe por dónde empezar?")}</a> › {T("Placement test", "Prueba de ubicación")}</p>
<h1>{titulo}</h1>
<div class="estado" id="estado" hidden><span class="chip" id="chip-nivel"></span><span class="chip reloj" id="reloj"><span aria-hidden="true">⏱</span> <span id="reloj-t"></span></span></div>
</div></div>
<div id="anuncio" aria-live="polite" role="status"></div>'''

    cuerpo = f'''<section class="tarjeta" id="p-inicio" aria-labelledby="t-ini">
<h2 id="t-ini">{T("Before you start", "Antes de empezar")}</h2>
<p>{T(f"This test tells you at which level, from 1 to 4, you should start studying {nom.lower()} in LearnGED. It is not an exam: no one grades it, and only you see the result.", f"Esta prueba le indica en qué nivel, del 1 al 4, le conviene empezar a estudiar {'Matemáticas' if math else 'Lectura y escritura'} en LearnGED. No es un examen: nadie la califica y el resultado solo lo ve usted.")}</p>
<h3>{T("How it works", "Cómo funciona")}</h3>
{como}
<h3>{T("Tips", "Consejos")}</h3>
<ul><li>{T("Find a quiet place and about 30 to 60 minutes.", "Busque un lugar tranquilo y entre 30 y 60 minutos.")}</li>
<li>{T("Do it on your own, without a dictionary or help, so the result really helps you.", "Hágala usted solo o sola, sin diccionario ni ayuda, para que el resultado le sirva de verdad.")}</li></ul>
<div class="campo"><label for="nombre">{T("Your name", "Su nombre")} <span class="ayuda">{T("Optional. It only appears on the results page, in case you want to print it.", "Opcional. Solo aparece en la hoja de resultados, por si quiere imprimirla.")}</span></label><input type="text" id="nombre" autocomplete="name"></div>
<div class="fila-btn"><button type="button" class="btn" id="btn-empezar">{boton}</button></div>
</section>

<section class="tarjeta" id="p-intro" hidden aria-labelledby="t-intro">
<h2 id="t-intro" tabindex="-1"></h2><p id="intro-texto"></p>
<div class="fila-btn"><button type="button" class="btn" id="btn-bloque"></button></div>
</section>

<div class="zona" id="zona"><div id="p-pregunta" hidden>
<article class="lectura" id="lectura" tabindex="0" aria-labelledby="lectura-t" hidden></article>
<section class="tarjeta" aria-labelledby="num">
<div class="progreso" aria-hidden="true"><div id="barra"></div></div>
<div class="cabecera-preg"><span id="num" tabindex="-1"></span><span class="tipo" id="tipo"></span><span id="marcadas"></span></div>
<div id="cita" class="cita" hidden></div>
<fieldset><legend id="enunciado"></legend><div id="opciones"></div></fieldset>
<div class="fila-btn">
<button type="button" class="btn sec" id="btn-ant">{T("Previous", "Anterior")}</button>
<button type="button" class="btn sec marca" id="btn-marcar" aria-pressed="false"></button>
<div class="derecha"><button type="button" class="btn sec" id="btn-rev">{T("Go to review", "Ir a la revisión")}</button><button type="button" class="btn" id="btn-sig"></button></div>
</div>
</section>
</div></div>

<section class="tarjeta" id="p-revision" hidden aria-labelledby="t-rev">
<h2 id="t-rev" tabindex="-1">{T("Review before you hand it in", "Revise antes de entregar")}</h2>
<p id="rev-resumen"></p>
<p>{T("Press any number to go back to that question. The clock keeps running.", "Pulse cualquier número para volver a esa pregunta. El reloj sigue corriendo.")}</p>
<div class="leyenda" aria-hidden="true"><span>✓ {T("Answered", "Respondida")}</span><span>🚩 {T("Flagged", "Marcada")}</span><span>— {T("Not answered", "Sin responder")}</span></div>
<div class="rejilla" id="rejilla"></div>
<div class="fila-btn"><button type="button" class="btn sec" id="btn-seguir">{T("Keep answering", "Seguir respondiendo")}</button><div class="derecha"><button type="button" class="btn" id="btn-entregar">{T("Hand it in", "Entregar")}</button></div></div>
</section>

<section class="tarjeta" id="p-bloque" hidden aria-labelledby="t-bloque">
<h2 id="t-bloque" tabindex="-1"></h2>
<div id="aviso-tiempo" class="aviso" hidden>{T("Time ran out for this block. The answers you had at that moment were counted.", "Se terminó el tiempo de este bloque. Se contaron las respuestas que tenía en ese momento.")}</div>
<div class="sello" id="sello"><p class="grande" id="bloque-grande"></p><p id="bloque-detalle"></p></div>
<p id="bloque-sig"></p>
<div class="fila-btn"><button type="button" class="btn" id="btn-cont"></button></div>
</section>

<section class="tarjeta" id="p-resultados" hidden aria-labelledby="t-res">
<h2 id="t-res" tabindex="-1">{T("Your results", "Sus resultados")}</h2>
<div id="aviso-tiempo-final" class="aviso" hidden>{T("Time ran out. The answers you had at that moment were counted.", "Se terminó el tiempo. Se contaron las respuestas que tenía en ese momento.")}</div>
<p id="res-meta"></p>
<div class="resultado-nivel"><img src="/img/leo-felicidades.svg" alt=""><div><p>{T("Your starting point is", "Le conviene empezar por el")}</p><p class="grande" id="res-nivel"></p><p id="res-resumen"></p></div></div>
<h3>{T("What it means", "Qué significa")}</h3><p id="res-desc"></p><p id="res-enfoque"></p>
<h3>{T("What to do now", "Qué hacer ahora")}</h3><div id="res-pasos"></div>
<h3>{T("Details", "Detalle")}</h3>
<div class="tabla-scroll"><table class="desglose"><caption>{T("Results of the test", "Resultados de la prueba")}</caption><thead id="cab-tabla"></thead><tbody id="res-tabla"></tbody></table></div>
<div class="fila-btn no-imprimir"><button type="button" class="btn" id="btn-imprimir">🖨️ {T("Print or save as PDF", "Imprimir o guardar en PDF")}</button><button type="button" class="btn sec" id="btn-copiar">📋 {T("Copy the results", "Copiar los resultados")}</button><a class="btn sec" href="{T("/", "/es/")}">{T("Back to LearnGED", "Volver a LearnGED")}</a></div>
<p class="no-imprimir" id="copia-estado" role="status"></p><textarea id="copia-manual" class="no-imprimir" hidden readonly aria-label="{T("Results to copy", "Resultados para copiar")}"></textarea>
<p class="nota-pie">{pie}</p>
</section>

<div class="dlg" id="dlg" hidden role="dialog" aria-modal="true" aria-labelledby="dlg-t"><div class="dlg-caja"><h2 id="dlg-t"></h2><p id="dlg-x"></p>
<div class="fila-btn"><button type="button" class="btn sec" id="dlg-no"></button><div class="derecha"><button type="button" class="btn" id="dlg-si"></button></div></div></div></div>'''
    scripts = f'<script src="{banco}"></script>\n<script>window.UBICACION = {cfg};</script>\n<script src="/placement/placement.js"></script>'
    escribe(ruta, pagina(lang, titulo, cuerpo, otra, desc=T("Find out at which level to start in LearnGED.", "Averigüe por qué nivel empezar en LearnGED."),
                          css=["/placement/placement.css?v=1"], scripts=scripts, constructor="tools/build_ubicacion.py", cabecera=cab, main_cls="ub"))


if __name__ == "__main__":
    for lang in ("en", "es"):
        for m in ("math", "rla"):
            construir(lang, m)
