# -*- coding: utf-8 -*-
"""LearnGED · Respuesta extendida en «modo GED» (Sección 2 de Artes del Lenguaje), como se ve en GED Ready®.

Reproduce, con los colores de LearnGED, la pantalla de la respuesta extendida del examen oficial (video que grabó el prof. Fernández,
29-11-2026): a la izquierda, dos pestañas —«Página 1» con las instrucciones (Lea · Planee · Escriba) y «Página 2» con los dos textos y
sus párrafos numerados—; a la derecha, el cuadro de la respuesta con Cortar, Copiar, Pegar, Deshacer y Rehacer, sin contador de palabras.
Arriba: Símbolo (B) con las letras acentuadas, el resaltador de tres colores (J), texto más grande y Marcar para revisión (F); el reloj
de 45 minutos y «Pregunta 1 de 1». Abajo: Anterior, Navegador y Siguiente; al final, la pantalla de revisión y «Terminar examen».
Al terminar, la respuesta, la consigna y los dos textos pasan solos al evaluador de LearnGED (evaluador.html), que aplica la rúbrica.
Los temas y textos son los de la práctica guiada (tools/examen_src/lenguaje_escritura.html → TEMAS).
Salida: es/artes-del-lenguaje/respuesta-extendida.html
Uso: python3 tools/build_examen_re.py   (después de build_examen_respuesta.py)
"""
import json, re
import examen_port as P
from examen_ged import CSS

TX = {
    "es": dict(lang="es", titulo="Respuesta extendida del GED · examen de práctica — LearnGED", examen="Examen de práctica", materia="Respuesta extendida",
               migas='<a href="/es/">LearnGED</a> · <a href="/es/artes-del-lenguaje/">Artes del Lenguaje</a>',
               portada="Respuesta extendida: examen de práctica",
               intro="Esta es la Sección 2 del examen de Razonamiento a través de las Artes del Lenguaje, con la misma pantalla que verás el día del examen. "
                     "Tienes <strong>45 minutos</strong> para leer dos textos, planificar, escribir y revisar tu respuesta.",
               como=["<strong>A la izquierda</strong>, la «Página 1» trae las instrucciones y la «Página 2», los dos textos con sus párrafos numerados.",
                     "<strong>A la derecha</strong> escribes tu respuesta. Puedes cortar, copiar, pegar, deshacer y rehacer, como en el examen. No hay contador de palabras: el oficial no lo tiene.",
                     "<strong>Símbolo (Alt+B)</strong> abre las letras con acento, la ñ y los signos ¿ ¡. <strong>Resaltar (Alt+J)</strong> marca el texto que selecciones en los textos; elige antes el color.",
                     "Al terminar, tu respuesta pasa sola al <strong>evaluador con la rúbrica oficial</strong>, que te da la puntuación de cada rasgo y cómo mejorarla."],
               practica='¿Primera vez? Antes puedes hacer la <a href="respuesta-extendida-guiada.html">práctica guiada por pasos</a>.',
               tema="Tema de los textos", azar="Al azar", comenzar="Comenzar el examen", tiempo="Tiempo restante", pregunta="Pregunta 1 de 1",
               simbolo="Símbolo", resaltar="Resaltar", grande="A+ Texto más grande", marcar="Marcar para revisión", marcada="Marcada para revisión",
               pag="página", cortar="Cortar", copiar="Copiar", pegar="Pegar", deshacer="Deshacer", rehacer="Rehacer",
               anterior="Anterior", navegador="Navegador", siguiente="Siguiente", introducir="Introducir", cerrar="Cerrar",
               amarillo="amarillo", rosa="rosado", azul="azul", color="Color del resaltado",
               area="Tu respuesta", instr="Instrucciones",
               lea="Lea", planee="Planee", escriba="Escriba",
               lea1="Haga clic en <strong>página 2</strong> arriba, para <strong>leer dos textos</strong> que presentan <strong>diferentes puntos de vista</strong> sobre el mismo tema.",
               lea2="<strong>Ambos escritores afirman</strong> que <strong>su postura</strong> sobre el tema es <strong>la correcta</strong>.",
               pl1="<strong>Analice</strong> los dos textos <strong>para determinar</strong> cuál escritor presenta su postura con <strong>mejor fundamento</strong>.",
               pl2="<strong>Desarrolle su propio argumento explicando</strong> por qué una postura está <strong>mejor respaldada</strong> que la otra.",
               pl3="<strong>Incluya evidencias</strong> relevantes y específicas de <strong>ambos textos</strong> para apoyar su argumento.",
               es1="<strong>Escriba</strong> su respuesta en la <strong>casilla de la derecha</strong>.",
               es2="Su respuesta debe tener aproximadamente de <strong>4 a 7 párrafos con 3 a 7 oraciones cada uno</strong>.",
               es3="<strong>Recuerde</strong> reservar unos minutos <strong>para revisar y corregir su respuesta</strong>.",
               es4="Tiene <strong>45 minutos</strong> para leer, planear, escribir y corregir su respuesta.",
               fuente="Fuente", rev_tit="Pantalla de revisión de preguntas",
               rev_txt="Seleccione la pregunta para volver a ella. Cuando haya terminado, pulse <strong>Terminar examen</strong>.",
               volver="◀ Volver a la pregunta", terminar="Terminar examen", nav_sub="seleccione la pregunta para ir a ella",
               col_p="Pregunta", col_e="Estado", col_m="Marcada para revisión", completa="Completa", incompleta="Incompleta", si="Sí",
               respondida="Respondida", sinresp="Sin responder",
               conf_tit="¿Terminar el examen?", conf_txt="Vas a entregar tu respuesta. Después ya no podrás cambiarla aquí, pero sí en el evaluador.",
               conf_vacia="Tu respuesta está vacía. ¿Terminar de todos modos?", conf_si="Sí, terminar", conf_no="No, seguir escribiendo",
               fin_tit="Examen terminado", fin_txt="Así quedó tu respuesta:", palabras="palabras", parrafos="párrafos",
               fin_corto="El evaluador necesita al menos 120 palabras. En el examen oficial se esperan de 300 a 500.",
               evaluar="Evaluar con la rúbrica oficial", copiar_r="Copiar la respuesta", otra="Hacer otro examen", ver="Ver mi respuesta",
               evaluar_txt="Se abre el evaluador con tu respuesta, la consigna y los dos textos ya cargados. Si es la primera vez en este equipo, te pedirá una clave gratuita de Groq.",
               se_acabo="Se acabó el tiempo. Tu respuesta se entregó tal como estaba.", copiado="Respuesta copiada.",
               sel_primero="Primero seleccione con el ratón el texto que quiere resaltar.", solo_textos="Solo se puede resaltar el texto de la página 2.",
               marc_si="Pregunta marcada para revisión.", marc_no="Se quitó la marca.", tiempo_aria="Tiempo restante:", min="minutos", seg="segundos",
               borrador="Hay una respuesta guardada en este equipo para este tema. ¿Quieres seguir con ella?", seguir="Seguir con ella", nueva="Empezar de nuevo",
               consigna_t="Los dos textos presentan posturas opuestas sobre {sobre}. En tu respuesta, analiza ambas posturas para determinar cuál está mejor fundamentada. Usa evidencia pertinente y específica de ambos textos para respaldar tu respuesta. Dispones de aproximadamente 45 minutos para planificar, escribir y revisar.",
               out="es/artes-del-lenguaje/respuesta-extendida.html", evaluador="evaluador.html", fuente_json="lenguaje_escritura.html"),
    "en": dict(lang="en", titulo="GED Extended Response · practice test — LearnGED", examen="Practice test", materia="Extended response",
               migas='<a href="/">LearnGED</a> · <a href="/rla/">Language Arts</a>',
               portada="Extended response: practice test",
               intro="This is Section 2 of the Reasoning Through Language Arts test, with the same screen you will see on test day. "
                     "You have <strong>45 minutes</strong> to read two texts, plan, write, and revise your response.",
               como=["<strong>On the left</strong>, “page 1” has the instructions and “page 2” has the two texts with numbered paragraphs.",
                     "<strong>On the right</strong> you write your response. You can cut, copy, paste, undo, and redo, as on the test. There is no word counter: the official test does not have one.",
                     "<strong>Symbol (Alt+B)</strong> opens accented letters and other symbols. <strong>Highlight (Alt+J)</strong> marks the text you select in the passages; choose the color first.",
                     "When you finish, your response goes straight to the <strong>scorer with the official rubric</strong>, which gives you the score for each trait and how to improve it."],
               practica='First time? You can do the <a href="extended-response-guided.html">step-by-step guided practice</a> first.',
               tema="Topic of the texts", azar="Random", comenzar="Start the test", tiempo="Time remaining", pregunta="Question 1 of 1",
               simbolo="Symbol", resaltar="Highlight", grande="A+ Larger text", marcar="Flag for review", marcada="Flagged for review",
               pag="page", cortar="Cut", copiar="Copy", pegar="Paste", deshacer="Undo", rehacer="Redo",
               anterior="Previous", navegador="Navigator", siguiente="Next", introducir="Insert", cerrar="Close",
               amarillo="yellow", rosa="pink", azul="blue", color="Highlight color",
               area="Your response", instr="Instructions",
               lea="Read", planee="Plan", escriba="Write",
               lea1="Click on <strong>page 2</strong> above to <strong>read two texts</strong> that present <strong>different points of view</strong> on the same topic.",
               lea2="<strong>Both writers claim</strong> that <strong>their position</strong> on the topic is <strong>the correct one</strong>.",
               pl1="<strong>Analyze</strong> both texts <strong>to determine</strong> which writer presents the <strong>better-supported</strong> position.",
               pl2="<strong>Develop your own argument explaining</strong> why one position is <strong>better supported</strong> than the other.",
               pl3="<strong>Include relevant and specific evidence</strong> from <strong>both texts</strong> to support your argument.",
               es1="<strong>Type</strong> your response in the <strong>box on the right</strong>.",
               es2="Your response should be about <strong>4 to 7 paragraphs with 3 to 7 sentences each</strong>.",
               es3="<strong>Remember</strong> to save a few minutes <strong>to review and edit your response</strong>.",
               es4="You have <strong>45 minutes</strong> to read, plan, write, and edit your response.",
               fuente="Source", rev_tit="Question Review Screen",
               rev_txt="Select a question to go back to it. When you are done, press <strong>End test</strong>.",
               volver="◀ Back to the question", terminar="End test", nav_sub="select a question to go to it",
               col_p="Question", col_e="Status", col_m="Flagged for review", completa="Complete", incompleta="Incomplete", si="Yes",
               respondida="Answered", sinresp="Unanswered",
               conf_tit="End the test?", conf_txt="You are about to submit your response. After that you cannot change it here, but you can in the scorer.",
               conf_vacia="Your response is empty. End the test anyway?", conf_si="Yes, end", conf_no="No, keep writing",
               fin_tit="Test finished", fin_txt="This is your response:", palabras="words", parrafos="paragraphs",
               fin_corto="The scorer needs at least 120 words. On the official test, 300 to 500 are expected.",
               evaluar="Score with the official rubric", copiar_r="Copy the response", otra="Take another test", ver="See my response",
               evaluar_txt="The scorer opens with your response, the prompt, and both texts already loaded. If it is your first time on this computer, it will ask you for a free Groq key.",
               se_acabo="Time is up. Your response was submitted as it was.", copiado="Response copied.",
               sel_primero="First select with the mouse the text you want to highlight.", solo_textos="You can only highlight the text on page 2.",
               marc_si="Question flagged for review.", marc_no="Flag removed.", tiempo_aria="Time remaining:", min="minutes", seg="seconds",
               borrador="There is a saved response on this computer for this topic. Do you want to continue with it?", seguir="Continue with it", nueva="Start over",
               consigna_t="The two texts present opposing positions on {sobre}. In your response, analyze both positions to determine which one is better supported. Use relevant and specific evidence from both texts to support your response. You have about 45 minutes to plan, write, and revise.",
               out="rla/extended-response.html", evaluador="evaluator.html", fuente_json="lenguaje_escritura.html"),
}

PAGINA = r"""<!DOCTYPE html>
<html lang="__lang__">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>__titulo__</title>
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/fonts/fonts.css">
__CSS__
<style>
  body{margin:0;background:#f4f1ea;font-family:"Atkinson Hyperlegible",system-ui,"Segoe UI",Arial,sans-serif;color:#1f2a37}
  .portada{max-width:820px;margin:24px auto;background:#fff;border-top:6px solid #1E3A5F;border-radius:12px;padding:22px 26px;box-shadow:0 2px 10px rgba(0,0,0,.06)}
  .portada h1{color:#1E3A5F;margin:.2em 0 .4em;font-size:1.6em}.portada a{color:#1E3A5F}
  .portada ul{line-height:1.5}.portada label{font-weight:700;display:block;margin:14px 0 6px}
  .portada select{font:inherit;padding:8px;border:2px solid #2A7F86;border-radius:8px;min-width:60%}
  .boton{display:inline-block;background:#2A7F86;color:#fff;border:0;border-radius:10px;padding:12px 22px;font:inherit;font-weight:700;cursor:pointer;margin-top:14px}
  .boton:hover{background:#1F5F66}.boton.sec{background:#fff;color:#1F5F66;border:2px solid #2A7F86}
  .boton:focus-visible,.gbtn:focus-visible{outline:3px solid #D9A23B;outline-offset:2px}
  .re-cuerpo{flex:1;min-height:0;display:grid;grid-template-columns:1fr 1fr;background:#fff}
  .re-izq{display:flex;flex-direction:column;min-height:0;border-right:4px solid #2A7F86}
  .re-pest{display:flex;gap:4px;padding:6px 10px 0;background:#eef3f6;border-bottom:2px solid #2A7F86}
  .re-pest button{font:inherit;font-size:.9em;padding:5px 14px;border:2px solid #2A7F86;border-bottom:0;border-radius:8px 8px 0 0;background:#fff;color:#1F5F66;cursor:pointer}
  .re-pest button[aria-selected="true"]{background:#2A7F86;color:#fff;font-weight:700}
  .re-pagina{flex:1;overflow:auto;padding:14px 20px;line-height:1.55}
  .re-pagina h2{color:#1E3A5F;font-size:1.15em;text-align:center;margin:.2em 0 .6em}.re-pagina h3{color:#1E3A5F;margin:1em 0 .2em;font-size:1.05em}
  .re-pagina ul{margin:.2em 0 .6em;padding-left:1.3em}
  .re-texto h3{text-align:left;font-size:1.15em;margin:1.1em 0 .1em}.re-texto .fuente{font-style:italic;color:#475569;margin:0 0 .6em;font-size:.92em}
  .re-par{display:grid;grid-template-columns:2.2em 1fr;gap:4px;margin:0 0 .8em}.re-par .n{color:#64748b;font-size:.85em;text-align:right;padding-top:.15em}
  .re-der{display:flex;flex-direction:column;min-height:0;padding:8px 12px}
  .re-edit{display:flex;gap:6px;flex-wrap:wrap;margin-bottom:6px}
  .re-edit .gbtn{border-color:#cfd6de;font-size:.85em;padding:4px 10px}.re-edit .gbtn:disabled{opacity:.45;cursor:default}
  #respuesta{flex:1;min-height:0;resize:none;font:inherit;font-size:1em;line-height:1.55;padding:10px 12px;border:2px solid #cfd6de;border-radius:6px}
  #respuesta:focus{border-color:#2A7F86;outline:none}
  mark.r-am{background:#ffe27a}mark.r-ro{background:#ffc2d6}mark.r-az{background:#a8dcf5}
  .re-pagina mark{color:inherit;cursor:pointer;border-radius:2px;padding:0 1px}
  .colores{display:inline-flex;gap:4px;align-items:center}
  .colores button{width:22px;height:22px;border-radius:5px;border:2px solid #fff;cursor:pointer;padding:0}
  .colores button[aria-pressed="true"]{outline:3px solid #1f2a37;outline-offset:1px}
  .sim-caja{max-width:560px}.sim-letras{display:flex;flex-wrap:wrap;gap:6px;padding:14px}
  .sim-letras button{font:inherit;font-size:1.15em;min-width:2.1em;padding:4px 6px;border:2px solid #cfd6de;border-radius:6px;background:#fff;cursor:pointer}
  .sim-letras button[aria-pressed="true"]{background:#2A7F86;border-color:#2A7F86;color:#fff}
  .fin{max-width:900px;margin:24px auto;background:#fff;border-top:6px solid #1E3A5F;border-radius:12px;padding:22px 26px}
  .fin a{color:#1E3A5F}
  .fin pre{white-space:pre-wrap;font:inherit;background:#f8fafc;border:1px solid #cfd6de;border-radius:8px;padding:12px;max-height:50vh;overflow:auto}
  .aviso-fin{background:#fdf6e6;border-left:4px solid #D9A23B;padding:8px 12px;border-radius:6px}
  @media (max-width:820px){.re-cuerpo{display:block;overflow:auto}.re-izq{border-right:0;border-bottom:4px solid #2A7F86}.re-pagina{max-height:55vh}#respuesta{min-height:50vh}}
</style>
</head>
<body>
<main class="portada" id="portada">
  <p style="margin:0;font-weight:700">__migas__</p>
  <h1>__portada__</h1>
  <p>__intro__</p>
  <ul>__como__</ul>
  <p>__practica__</p>
  <label for="tema">__tema__</label>
  <select id="tema">__opciones__</select>
  <p><button class="boton" type="button" id="comenzar">__comenzar__</button></p>
</main>

<div class="ged" id="pantallaExamen" hidden>
  <header class="ged-top">
    <div class="ged-titulo"><span class="ged-logo">LearnGED</span>· __examen__ · __materia__</div>
    <div class="ged-estado"><div>⏱ __tiempo__ <span class="reloj" id="reloj" role="timer" aria-live="off">0:45:00</span></div><div>__pregunta__</div></div>
  </header>
  <div class="ged-herr" role="toolbar" aria-label="__materia__">
    <button type="button" class="gbtn" id="btnSimbolo">Æ __simbolo__ <kbd>(B)</kbd></button>
    <span class="colores" role="group" aria-label="__color__">
      <button type="button" style="background:#ffe27a" data-c="r-am" aria-pressed="true" aria-label="__amarillo__"></button>
      <button type="button" style="background:#ffc2d6" data-c="r-ro" aria-pressed="false" aria-label="__rosa__"></button>
      <button type="button" style="background:#a8dcf5" data-c="r-az" aria-pressed="false" aria-label="__azul__"></button>
    </span>
    <button type="button" class="gbtn" id="btnResaltar">🖍 __resaltar__ <kbd>(J)</kbd></button>
    <button type="button" class="gbtn" id="btnTexto" aria-pressed="false">__grande__</button>
    <span class="ged-aviso" id="gedAviso" role="status" aria-live="polite"></span>
    <span class="sep"></span>
    <button type="button" class="gbtn" id="btnMarcar" aria-pressed="false">⚑ __marcar__ <kbd>(F)</kbd></button>
  </div>
  <div class="re-cuerpo">
    <section class="re-izq" aria-label="__instr__">
      <div class="re-pest" role="tablist">
        <button type="button" role="tab" id="tab1" aria-selected="true" aria-controls="pag1">__pag__ 1</button>
        <button type="button" role="tab" id="tab2" aria-selected="false" aria-controls="pag2">__pag__ 2</button>
      </div>
      <div class="re-pagina" id="pag1" role="tabpanel" aria-labelledby="tab1" tabindex="0">
        <h2>__instr__</h2>
        <h3>__lea__</h3><ul><li>__lea1__</li><li>__lea2__</li></ul>
        <h3>__planee__</h3><ul><li>__pl1__</li><li>__pl2__</li><li>__pl3__</li></ul>
        <h3>__escriba__</h3><ul><li>__es1__</li><li>__es2__</li><li>__es3__</li></ul>
        <p style="text-decoration:underline">__es4__</p>
      </div>
      <div class="re-pagina re-texto" id="pag2" role="tabpanel" aria-labelledby="tab2" tabindex="0" hidden></div>
    </section>
    <section class="re-der" aria-label="__area__">
      <div class="re-edit" role="toolbar" aria-label="__area__">
        <button type="button" class="gbtn" data-ed="cortar">✂ __cortar__</button>
        <button type="button" class="gbtn" data-ed="copiar">⧉ __copiar__</button>
        <button type="button" class="gbtn" data-ed="pegar">📋 __pegar__</button>
        <button type="button" class="gbtn" data-ed="deshacer" disabled>↶ __deshacer__</button>
        <button type="button" class="gbtn" data-ed="rehacer" disabled>↷ __rehacer__</button>
      </div>
      <textarea id="respuesta" aria-label="__area__" spellcheck="false" autocomplete="off"></textarea>
    </section>
  </div>
  <nav class="ged-pie">
    <span class="contadores"></span>
    <button type="button" class="gbtn" disabled>◀ __anterior__ <kbd>(P)</kbd></button>
    <button type="button" class="gbtn" id="btnNav">☰ __navegador__ <kbd>(G)</kbd></button>
    <button type="button" class="gbtn prim" id="btnSig">__siguiente__ ▶ <kbd>(N)</kbd></button>
  </nav>
</div>

<div class="ged ged-rev" id="pantallaRevision" hidden tabindex="-1">
  <header class="ged-top">
    <div class="ged-titulo"><span class="ged-logo">LearnGED</span>· __examen__ · __materia__</div>
    <div class="ged-estado"><div>⏱ __tiempo__ <span class="reloj-rev" id="relojRev"></span></div></div>
  </header>
  <div class="ged-rev-cuerpo">
    <h1 style="font-size:1.4em;margin:6px auto 4px">__rev_tit__</h1>
    <p>__rev_txt__</p>
    <ul class="ged-cuadros" style="max-width:1040px"><li><button type="button" id="cuadro1"></button></li></ul>
  </div>
  <nav class="ged-pie">
    <span class="contadores"></span>
    <button type="button" class="gbtn" id="btnVolver">__volver__</button>
    <button type="button" class="gbtn prim" id="btnTerminar">__terminar__</button>
  </nav>
</div>

<main class="fin" id="pantallaFin" hidden tabindex="-1">
  <p style="margin:0;font-weight:700">__migas__</p>
  <h1 style="color:#1E3A5F">__fin_tit__</h1>
  <p class="aviso-fin" id="finAviso" hidden></p>
  <p><strong id="finCuenta"></strong></p>
  <p>__evaluar_txt__</p>
  <p><button class="boton" type="button" id="btnEvaluar">__evaluar__</button>
     <button class="boton sec" type="button" id="btnCopiarR">__copiar_r__</button>
     <button class="boton sec" type="button" id="btnOtra">__otra__</button></p>
  <p id="finEstado" role="status" aria-live="polite"></p>
  <details><summary>__ver__</summary><pre id="finTexto"></pre></details>
</main>

<div id="gedNav" class="ged-nav" role="dialog" aria-modal="true" aria-labelledby="navTit">
  <div class="ged-nav-caja">
    <div class="ged-nav-cab" id="navTit">☰ __navegador__ <span>· __nav_sub__</span></div>
    <div class="ged-nav-tabla"><table class="ged-tabla"><thead><tr><th scope="col">__col_p__</th><th scope="col">__col_e__</th><th scope="col">__col_m__</th></tr></thead>
      <tbody><tr class="actual"><td><button type="button" data-ir>__col_p__ 1</button></td><td><button type="button" data-ir id="navEstado"></button></td><td><button type="button" data-ir id="navMarca"></button></td></tr></tbody></table></div>
    <div class="ged-nav-pie"><span></span><button type="button" class="gbtn" id="navCerrar">__cerrar__ <kbd>(C)</kbd></button></div>
  </div>
</div>

<div id="simDlg" class="ged-nav" role="dialog" aria-modal="true" aria-labelledby="simTit">
  <div class="ged-nav-caja sim-caja">
    <div class="ged-nav-cab" id="simTit">Æ __simbolo__</div>
    <div class="sim-letras" id="simLetras"></div>
    <div class="ged-nav-pie"><span></span><span><button type="button" class="gbtn" id="simIntro">__introducir__ <kbd>(I)</kbd></button>
      <button type="button" class="gbtn" id="simCerrar">__cerrar__ <kbd>(C)</kbd></button></span></div>
  </div>
</div>

<div id="dlg" class="ged-nav" role="alertdialog" aria-modal="true" aria-labelledby="dlgTit" aria-describedby="dlgTxt">
  <div class="ged-nav-caja" style="max-width:520px">
    <div class="ged-nav-cab" id="dlgTit"></div>
    <p id="dlgTxt" style="margin:14px 16px"></p>
    <div class="ged-nav-pie"><span></span><span><button type="button" class="gbtn" id="dlgNo"></button> <button type="button" class="gbtn" id="dlgSi" style="background:#D9A23B;border-color:#D9A23B;color:#1f2a37"></button></span></div>
  </div>
</div>

<script>
(function () {
  "use strict";
  var T = __T__, TEMAS = __TEMAS__, SOBRE = __SOBRE__;
  var LETRAS = ["Á","É","Í","Ó","Ú","Ñ","Ü","á","é","í","ó","ú","ñ","ü","¿","¡","«","»","—"];
  var PAQUETE_ALM = "ged_re_paquete", BORR_ALM = "learnged_re_examen";
  var $ = function (id) { return document.getElementById(id); };
  var tema = null, seg = 45 * 60, intv = null, marcada = false, color = "r-am", terminado = false;
  var hist = [""], pos = 0, simSel = null;
  function alm(k, v) { try { if (v === undefined) return localStorage.getItem(k); if (v === null) localStorage.removeItem(k); else localStorage.setItem(k, v); } catch (e) { return null; } }
  function esc(t) { return String(t).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"); }
  function aviso(t) { var a = $("gedAviso"); a.textContent = t; clearTimeout(aviso.t); aviso.t = setTimeout(function () { a.textContent = ""; }, 4000); }
  function consigna(t) { return T.consigna_t.replace("{sobre}", SOBRE[t.id] || t.name.toLowerCase()); }
  function fuente(f) { return f.title + "\n" + T.fuente + ": " + f.source + "\n\n" + f.content; }

  // Diálogos dentro de la página
  var dlgFoco = null;
  function dialogo(tit, txt, si, no, alSi, alNo) {
    dlgFoco = document.activeElement;
    $("dlgTit").textContent = tit; $("dlgTxt").textContent = txt; $("dlgSi").textContent = si; $("dlgNo").textContent = no;
    $("dlgSi").onclick = function () { cerrarDlg(); alSi && alSi(); };
    $("dlgNo").onclick = function () { cerrarDlg(); alNo && alNo(); };
    $("dlg").style.display = "flex"; setTimeout(function () { $("dlgNo").focus(); }, 30);
  }
  function cerrarDlg() { $("dlg").style.display = "none"; if (dlgFoco && dlgFoco.focus) dlgFoco.focus(); }

  // Portada
  $("comenzar").addEventListener("click", function () {
    var v = $("tema").value;
    tema = v === "azar" ? TEMAS[Math.floor(Math.random() * TEMAS.length)] : TEMAS.filter(function (t) { return t.id === v; })[0];
    var b = null; try { b = JSON.parse(alm(BORR_ALM) || "null"); } catch (e) { b = null; }
    if (b && b.tema === tema.id && b.texto && b.texto.trim()) {
      dialogo(T.materia, T.borrador, T.seguir, T.nueva, function () { empezar(b); }, function () { empezar(null); });
    } else empezar(null);
  });

  function empezar(b) {
    var h = "", n = 1;
    [tema.text1, tema.text2].forEach(function (f) {
      h += "<h3>" + esc(f.title) + "</h3><p class=\"fuente\">" + esc(T.fuente) + ": " + esc(f.source) + "</p>";
      f.content.split(/\n\s*\n/).forEach(function (p) { if (p.trim()) h += '<div class="re-par"><span class="n">' + (n++) + '</span><p style="margin:0">' + esc(p.trim()).replace(/\n/g, "<br>") + "</p></div>"; });
    });
    $("pag2").innerHTML = h;
    if (b) { $("respuesta").value = b.texto; seg = Math.max(60, b.seg || seg); }
    hist = [$("respuesta").value]; pos = 0; estadoEdicion();
    $("portada").hidden = true; $("pantallaExamen").hidden = false;
    reloj(); intv = setInterval(function () { seg--; reloj(); guardar(); if (seg <= 0) { aviso(T.se_acabo); terminar(true); } }, 1000);
    $("tab1").focus();
  }
  function reloj() {
    var r = Math.max(0, seg), h = Math.floor(r / 3600), m = Math.floor(r % 3600 / 60), s = r % 60;
    var t = h + ":" + String(m).padStart(2, "0") + ":" + String(s).padStart(2, "0");
    [$("reloj"), $("relojRev")].forEach(function (e) { e.textContent = t; e.classList.toggle("alerta", r <= 300); });
    $("reloj").setAttribute("aria-label", T.tiempo_aria + " " + (h * 60 + m) + " " + T.min + " " + s + " " + T.seg);
  }
  function guardar() { if (!terminado) alm(BORR_ALM, JSON.stringify({ tema: tema.id, texto: $("respuesta").value, seg: seg })); }

  // Pestañas
  function pestana(k) {
    [1, 2].forEach(function (i) { $("tab" + i).setAttribute("aria-selected", i === k ? "true" : "false"); $("pag" + i).hidden = i !== k; });
  }
  $("tab1").addEventListener("click", function () { pestana(1); });
  $("tab2").addEventListener("click", function () { pestana(2); });
  document.querySelector(".re-pest").addEventListener("keydown", function (e) {
    if (e.key === "ArrowRight" || e.key === "ArrowLeft") { var k = $("tab1").getAttribute("aria-selected") === "true" ? 2 : 1; pestana(k); $("tab" + k).focus(); e.preventDefault(); }
  });

  // Resaltar en tres colores (solo en los textos)
  document.querySelectorAll(".colores button").forEach(function (b) {
    b.addEventListener("click", function () { color = b.getAttribute("data-c"); document.querySelectorAll(".colores button").forEach(function (o) { o.setAttribute("aria-pressed", o === b ? "true" : "false"); }); });
  });
  function resaltar() {
    var sel = window.getSelection(), zona = $("pag2");
    if (!sel || sel.isCollapsed || !sel.rangeCount) { aviso(T.sel_primero); return; }
    var r = sel.getRangeAt(0);
    if (!zona.contains(r.commonAncestorContainer)) { aviso(T.solo_textos); return; }
    var m = document.createElement("mark"); m.className = color;
    try { r.surroundContents(m); } catch (e) { m.appendChild(r.extractContents()); r.insertNode(m); }
    sel.removeAllRanges();
  }
  $("btnResaltar").addEventListener("mousedown", function (e) { e.preventDefault(); });
  $("btnResaltar").addEventListener("click", resaltar);
  $("pag2").addEventListener("click", function (e) {
    var m = e.target.closest("mark"); if (!m) return;
    var p = m.parentNode; while (m.firstChild) p.insertBefore(m.firstChild, m); p.removeChild(m); p.normalize();
  });
  $("btnTexto").addEventListener("click", function () { var on = $("pantallaExamen").classList.toggle("grande"); this.setAttribute("aria-pressed", on ? "true" : "false"); });

  // Marcar
  function pintarMarca() {
    $("btnMarcar").setAttribute("aria-pressed", marcada ? "true" : "false");
    $("btnMarcar").innerHTML = "⚑ " + (marcada ? T.marcada : T.marcar) + " <kbd>(F)</kbd>";
  }
  function alternarMarca() { marcada = !marcada; pintarMarca(); aviso(marcada ? T.marc_si : T.marc_no); }
  $("btnMarcar").addEventListener("click", alternarMarca);

  // Editor: cortar, copiar, pegar, deshacer, rehacer (historial propio, como el examen)
  var ta = $("respuesta"), portapapeles = "";
  function estadoEdicion() {
    document.querySelector('[data-ed="deshacer"]').disabled = pos <= 0;
    document.querySelector('[data-ed="rehacer"]').disabled = pos >= hist.length - 1;
  }
  var tHist = null;
  function confirmar() {   // guarda en el historial lo escrito desde el último paso
    clearTimeout(tHist);
    if (ta.value !== hist[pos]) { hist = hist.slice(0, pos + 1); hist.push(ta.value); pos = hist.length - 1; if (hist.length > 300) { hist.shift(); pos--; } estadoEdicion(); }
  }
  ta.addEventListener("input", function () { clearTimeout(tHist); tHist = setTimeout(confirmar, 400); estadoEdicion(); document.querySelector('[data-ed="deshacer"]').disabled = false; });
  function poner(v, ini) { ta.value = v; hist = hist.slice(0, pos + 1); hist.push(v); pos = hist.length - 1; estadoEdicion(); ta.focus(); if (ini !== undefined) ta.setSelectionRange(ini, ini); guardar(); }
  function insertar(txt) { confirmar(); var a = ta.selectionStart, b = ta.selectionEnd; poner(ta.value.slice(0, a) + txt + ta.value.slice(b), a + txt.length); }
  document.querySelectorAll("[data-ed]").forEach(function (b) {
    b.addEventListener("mousedown", function (e) { e.preventDefault(); });
    b.addEventListener("click", function () {
      confirmar();
      var a = ta.selectionStart, z = ta.selectionEnd, acc = b.getAttribute("data-ed");
      if (acc === "copiar" || acc === "cortar") {
        if (a === z) return;
        portapapeles = ta.value.slice(a, z);
        try { navigator.clipboard && navigator.clipboard.writeText(portapapeles); } catch (e) { }
        if (acc === "cortar") poner(ta.value.slice(0, a) + ta.value.slice(z), a);
      } else if (acc === "pegar") {
        if (portapapeles) insertar(portapapeles);
      } else if (acc === "deshacer" && pos > 0) { pos--; ta.value = hist[pos]; estadoEdicion(); ta.focus(); guardar(); }
      else if (acc === "rehacer" && pos < hist.length - 1) { pos++; ta.value = hist[pos]; estadoEdicion(); ta.focus(); guardar(); }
    });
  });

  // Símbolo
  var simFoco = null;
  $("simLetras").innerHTML = LETRAS.map(function (l) { return '<button type="button" aria-pressed="false">' + l + "</button>"; }).join("");
  function abrirSim() { simFoco = ta; simSel = null; document.querySelectorAll("#simLetras button").forEach(function (o) { o.setAttribute("aria-pressed", "false"); }); $("simDlg").style.display = "flex"; setTimeout(function () { $("simLetras").firstChild.focus(); }, 30); }
  function cerrarSim() { $("simDlg").style.display = "none"; ta.focus(); }
  function introSim() { if (simSel) { $("simDlg").style.display = "none"; insertar(simSel); } else cerrarSim(); }
  $("btnSimbolo").addEventListener("click", abrirSim);
  $("simLetras").addEventListener("click", function (e) {
    var b = e.target.closest("button"); if (!b) return;
    simSel = b.textContent; document.querySelectorAll("#simLetras button").forEach(function (o) { o.setAttribute("aria-pressed", o === b ? "true" : "false"); });
  });
  $("simLetras").addEventListener("dblclick", introSim);
  $("simIntro").addEventListener("click", introSim);
  $("simCerrar").addEventListener("click", cerrarSim);

  // Navegador y revisión
  function respondida() { return ta.value.trim().length > 0; }
  function abrirNav() {
    $("navEstado").textContent = respondida() ? T.completa : T.incompleta;
    $("navMarca").textContent = marcada ? "⚑ " + T.si : "";
    $("gedNav").style.display = "flex"; setTimeout(function () { $("navCerrar").focus(); }, 30);
  }
  function cerrarNav() { $("gedNav").style.display = "none"; $("btnNav").focus(); }
  $("btnNav").addEventListener("click", abrirNav);
  $("navCerrar").addEventListener("click", cerrarNav);
  document.querySelectorAll("[data-ir]").forEach(function (b) { b.addEventListener("click", function () { $("gedNav").style.display = "none"; ta.focus(); }); });
  function abrirRevision() {
    var r = respondida(), c = $("cuadro1");
    c.className = (r ? "resp" : "pend") + (marcada ? " marc" : "");
    c.innerHTML = (marcada ? '<span class="bandera" aria-hidden="true">⚑</span>' : "") + '<span class="num" aria-hidden="true">1</span><span class="est" aria-hidden="true">' + (r ? "✓ " + T.respondida : T.sinresp) + "</span>";
    c.setAttribute("aria-label", T.col_p + " 1: " + (r ? T.respondida : T.sinresp).toLowerCase());
    $("pantallaExamen").hidden = true; $("pantallaRevision").hidden = false; $("pantallaRevision").focus();
  }
  function volver() { $("pantallaRevision").hidden = true; $("pantallaExamen").hidden = false; ta.focus(); }
  $("btnSig").addEventListener("click", abrirRevision);
  $("cuadro1").addEventListener("click", volver);
  $("btnVolver").addEventListener("click", volver);
  $("btnTerminar").addEventListener("click", function () {
    dialogo(T.conf_tit, respondida() ? T.conf_txt : T.conf_vacia, T.conf_si, T.conf_no, function () { terminar(false); });
  });

  // Fin y paso al evaluador
  function contar(t) {
    var w = (t.match(/[A-Za-zÁÉÍÓÚÜÑáéíóúüñ0-9]+(?:['’-][A-Za-zÁÉÍÓÚÜÑáéíóúüñ0-9]+)*/g) || []).length;
    var p = t.split(/\n\s*\n|\n/).filter(function (x) { return x.trim(); }).length;
    return { w: w, p: p };
  }
  function terminar(porTiempo) {
    if (terminado) return;
    terminado = true; clearInterval(intv);
    var t = ta.value, c = contar(t);
    alm(BORR_ALM, null);
    $("pantallaExamen").hidden = true; $("pantallaRevision").hidden = true; $("gedNav").style.display = "none"; $("simDlg").style.display = "none";
    $("pantallaFin").hidden = false; $("pantallaFin").focus();
    $("finCuenta").textContent = T.fin_txt + " " + c.w + " " + T.palabras + ", " + c.p + " " + T.parrafos + ".";
    $("finTexto").textContent = t;
    var av = [];
    if (porTiempo) av.push(T.se_acabo);
    if (c.w < 120) av.push(T.fin_corto);
    $("finAviso").hidden = !av.length; $("finAviso").textContent = av.join(" ");
    $("btnEvaluar").disabled = c.w < 120;
  }
  $("btnEvaluar").addEventListener("click", function () {
    var paquete = { tema: tema.name, consigna: consigna(tema), a: fuente(tema.text1), b: fuente(tema.text2), ensayo: ta.value, fecha: Date.now() };
    alm(PAQUETE_ALM, JSON.stringify(paquete));
    window.open("__evaluador__", "_blank");
  });
  $("btnCopiarR").addEventListener("click", function () {
    try { navigator.clipboard.writeText(ta.value).then(function () { $("finEstado").textContent = T.copiado; }); } catch (e) { }
  });
  $("btnOtra").addEventListener("click", function () { location.reload(); });

  // Atajos: Alt + letra
  document.addEventListener("keydown", function (e) {
    var k = (e.key || "").toLowerCase();
    if ($("dlg").style.display === "flex") { if (e.key === "Escape") { e.preventDefault(); cerrarDlg(); } return; }
    if ($("simDlg").style.display === "flex") {
      if (e.key === "Escape" || (e.altKey && k === "c")) { e.preventDefault(); cerrarSim(); }
      else if (e.altKey && k === "i") { e.preventDefault(); introSim(); }
      return;
    }
    if ($("gedNav").style.display === "flex") { if (e.key === "Escape" || (e.altKey && k === "c")) { e.preventDefault(); cerrarNav(); } return; }
    if ($("pantallaExamen").hidden || !e.altKey) return;
    var hecho = true;
    if (k === "b") abrirSim(); else if (k === "j") resaltar(); else if (k === "f") alternarMarca(); else if (k === "g") abrirNav(); else if (k === "n") abrirRevision(); else hecho = false;
    if (hecho) e.preventDefault();
  });
  window.addEventListener("beforeunload", guardar);
})();
</script>
</body>
</html>
"""


def construir(lang="es"):
    t = TX[lang]
    src = P.leer(t["fuente_json"])
    if lang != "es":   # los temas y sus textos salen de la práctica guiada traducida (diccionarios en tools/examen_src/en/)
        import traduce
        src = traduce.traducir(src, traduce.cargar(t["fuente_json"]))
    a = src.index("const TEMAS = ") + len("const TEMAS = ")
    b = src.index("\n];", a) + 2
    temas = json.loads(src[a:b])
    a = src.index("const SOBRE = {")
    b = src.index("};", a)
    sobre = dict(re.findall(r'(\w+): "([^"]+)"', src[a:b]))
    opciones = f'<option value="azar">{t["azar"]}</option>' + "".join(f'<option value="{x["id"]}">{x["name"]}</option>' for x in temas)
    js_t = {k: v for k, v in t.items() if isinstance(v, str)}
    s = PAGINA
    s = s.replace("__CSS__", CSS).replace("__T__", json.dumps(js_t, ensure_ascii=False)).replace("__TEMAS__", json.dumps(temas, ensure_ascii=False))
    s = s.replace("__SOBRE__", json.dumps(sobre, ensure_ascii=False)).replace("__opciones__", opciones)
    s = s.replace("__como__", "".join(f"<li>{x}</li>" for x in t["como"]))
    for k, v in sorted(t.items(), key=lambda kv: -len(kv[0])):
        if isinstance(v, str):
            s = s.replace(f"__{k}__", v)
    assert not re.search(r"__[a-z_0-9]+__", s), re.findall(r"__[a-z_0-9]+__", s)[:5]
    P.escribir(t["out"], s)


if __name__ == "__main__":
    construir("es")
    construir("en")
