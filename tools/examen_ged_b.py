# -*- coding: utf-8 -*-
"""LearnGED · «modo GED» para el segundo motor de examen de GEDparaHispanos (Estudios Sociales, Matemáticas y Artes del Lenguaje).

Ciencias usa otro motor (cargarPregunta, respuestas, pantallaExamen…) y lo viste tools/examen_ged.py. Estos tres usan el motor
«en inglés» (loadQuestion, answers, marcadas, examInterface, reviewScreen…). Este módulo les pone la misma interfaz del examen oficial
con los colores de LearnGED, reutilizando el CSS de examen_ged.py:
  · barra superior con examen, alumno, «Tiempo restante» (h:mm:ss) y «Pregunta N de M»;
  · herramientas: Resaltar (J), calculadora TI-30XS, hoja de fórmulas (solo donde el examen oficial las da), texto más grande, Marcar (F);
  · pantalla dividida cuando la pregunta trae texto, tabla o gráfica;
  · Navegador (G) y pantalla de revisión en recuadros, con filtros;
  · los confirm() y alert() del motor pasan a avisos dentro de la página (LearnGED no usa los cuadros del navegador).
No toca la corrección, el informe ni el envío por correo.
Uso: from examen_ged_b import aplicar;  html = aplicar(html, "Estudios Sociales", calculadora=True, formulas=False, lang="es")
"""
import re
from examen_ged import CSS

T = {
    "es": dict(examen="Examen de práctica", tiempo="Tiempo restante", pregunta="Pregunta", de="de", herr="Herramientas del examen",
               resaltar="Resaltar", resaltar_t="Seleccione texto y pulse aquí (Alt+J). Pulse un resaltado para quitarlo.", calc="Calculadora",
               hoja="Hoja de fórmulas", grande="A+ Texto más grande", marcar="Marcar para revisión", marcada="Marcada para revisión",
               anterior="Anterior", navegador="Navegador", revision="Ir a la pantalla de revisión", siguiente="Siguiente", ir_rev="Ir a la revisión",
               nav_aria="Navegación del examen", progreso="Progreso del examen", nav_sub="seleccione una pregunta para ir a ella",
               estado_t="Estado de las preguntas", col_p="Pregunta", col_e="Estado", col_m="Marcada para revisión", cerrar="Cerrar",
               rev_tit="Pantalla de revisión de preguntas", rev_txt="Seleccione una pregunta para volver a ella. Cuando haya terminado, pulse <strong>__FIN__</strong>.",
               filtros="Qué preguntas mostrar", f_todas="Revisar todas", f_pend="Revisar sin responder", f_marc="Revisar marcadas",
               volver="◀ Volver a la pregunta", terminar="Terminar examen", rev_aria="Acciones de la revisión",
               completa="Completa", incompleta="Incompleta", novista="No vista", si="Sí", respondida="Respondida", respondidas="Respondidas", sinresp="Sin responder",
               leyenda_m="Marcada para revisión", preguntas="preguntas", sin_r="sin responder", marcadas="marcadas", ninguna="No hay preguntas en esta lista.",
               lista="Preguntas del examen", material="Material de la pregunta", opciones="Pregunta y opciones",
               av_sel="Primero seleccione con el ratón el texto que quiere resaltar.", av_fuera="Solo se puede resaltar el texto de la pregunta.",
               av_tabla="Resalte solo texto, sin incluir tablas ni casillas.", av_marc="Pregunta marcada para revisión.", av_desm="Se quitó la marca.",
               quitar="Pulse para quitar el resaltado", sin_calc="En esta pregunta no se permite la calculadora.", min="minutos", seg="segundos",
               conf_si="Sí, entregar", conf_no="No, seguir respondiendo", conf_tit="¿Entregar?", ok="Entendido", aviso_tit="Aviso",
               pantalla=("            <li><strong>La pantalla, como la del examen oficial.</strong> Arriba verás el tiempo restante y el número de la pregunta. "
                         "Si la pregunta trae un texto, una tabla o una gráfica, aparece a la izquierda y la pregunta a la derecha, cada lado con su barra para desplazarte. "
                         "Tienes las mismas herramientas: <em>Resaltar</em> (selecciona texto y pulsa el botón), <em>Marcar para revisión</em>, el <em>Navegador</em> "
                         "para saltar a cualquier pregunta__HERR__, y además un botón para agrandar el texto. "
                         "Atajos: Alt+N siguiente, Alt+P anterior, Alt+F marcar, Alt+J resaltar, Alt+G navegador.</li>\n"),
               herr_calc=", la calculadora", herr_hoja=" y la hoja de fórmulas"),
    "en": dict(examen="Practice test", tiempo="Time remaining", pregunta="Question", de="of", herr="Test tools",
               resaltar="Highlight", resaltar_t="Select text and press here (Alt+J). Press a highlight to remove it.", calc="Calculator",
               hoja="Formula sheet", grande="A+ Larger text", marcar="Flag for review", marcada="Flagged for review",
               anterior="Previous", navegador="Navigator", revision="Go to the review screen", siguiente="Next", ir_rev="Go to review",
               nav_aria="Test navigation", progreso="Test progress", nav_sub="select a question to go to it",
               estado_t="Status of the questions", col_p="Question", col_e="Status", col_m="Flagged for review", cerrar="Close",
               rev_tit="Question review screen", rev_txt="Select a question to go back to it. When you are done, press <strong>__FIN__</strong>.",
               filtros="Which questions to show", f_todas="Review all", f_pend="Review unanswered", f_marc="Review flagged",
               volver="◀ Back to the question", terminar="End test", rev_aria="Review actions",
               completa="Complete", incompleta="Incomplete", novista="Not seen", si="Yes", respondida="Answered", respondidas="Answered", sinresp="Unanswered",
               leyenda_m="Flagged for review", preguntas="questions", sin_r="unanswered", marcadas="flagged", ninguna="There are no questions in this list.",
               lista="Test questions", material="Question material", opciones="Question and answer choices",
               av_sel="First select with the mouse the text you want to highlight.", av_fuera="You can only highlight the text of the question.",
               av_tabla="Highlight text only, without tables or boxes.", av_marc="Question flagged for review.", av_desm="Flag removed.",
               quitar="Press to remove the highlight", sin_calc="The calculator is not allowed on this question.", min="minutes", seg="seconds",
               conf_si="Yes, submit", conf_no="No, keep working", conf_tit="Submit?", ok="OK", aviso_tit="Notice",
               pantalla=("            <li><strong>The screen looks like the official test.</strong> At the top you will see the time remaining and the question number. "
                         "If the question has a passage, a table, or a graph, it appears on the left and the question on the right, each side with its own scroll bar. "
                         "You have the same tools: <em>Highlight</em> (select text and press the button), <em>Flag for review</em>, the <em>Navigator</em> "
                         "to jump to any question__HERR__, plus a button to make the text larger. "
                         "Shortcuts: Alt+N next, Alt+P previous, Alt+F flag, Alt+J highlight, Alt+G navigator.</li>\n"),
               herr_calc=", the calculator", herr_hoja=" and the formula sheet"),
}

CSS_B = r"""
    <style>
      /* ===== Modo GED, motor B: los contenedores del motor se muestran con style.display; la interfaz va dentro ===== */
      #examInterface>.ged,#reviewScreen>.ged{position:fixed;inset:0}
      #reviewScreen{padding:0;border:0;box-shadow:none;background:none}
      .ged .question-header{display:none}
      .ged-cuerpo .question-context,.ged-cuerpo .stimulus-panel,.ged-cuerpo .passage-panel{margin-top:0}
      .ged-izq .passage-panel{max-height:none;overflow:visible}
      .ged-oculto{display:none!important}
      .solo-lectores{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0}
      .ged-dlg{display:none;position:fixed;inset:0;z-index:2000;background:rgba(0,0,0,.45);align-items:center;justify-content:center;padding:16px;font-family:"Atkinson Hyperlegible",system-ui,sans-serif}
      .ged-dlg-caja{background:#fff;border:3px solid #2A7F86;border-radius:12px;max-width:520px;width:100%;padding:0 0 14px}
      .ged-dlg-caja h2{margin:0 0 10px;background:#2A7F86;color:#fff;font-size:1.1em;padding:10px 14px;border-radius:8px 8px 0 0}
      .ged-dlg-caja p{margin:0 16px 14px;white-space:pre-line;font-size:1.02em;line-height:1.45}
      .ged-dlg-bot{display:flex;gap:10px;justify-content:flex-end;flex-wrap:wrap;margin:0 16px}
      .ged-dlg-bot .gbtn{border-color:#2A7F86}
      .ged-dlg-bot .gbtn.prim{background:#D9A23B;border-color:#D9A23B;color:#1f2a37}
    </style>
"""


def _examen(t, materia, calculadora, formulas, seccion=""):
    return f"""      <!-- ══════════ INTERFAZ DEL EXAMEN (modo GED de LearnGED, motor B) ══════════ -->
      <div id="examInterface" style="display:none">
       <div class="ged" id="pantallaExamen">
        <header class="ged-top">
          <div class="ged-titulo"><span class="ged-logo">LearnGED</span>· {t['examen']} · {materia}{' · <span id="sectionIndicator">' + seccion + '</span>' if seccion else '<span id="sectionIndicator" hidden></span>'} · <span id="gedAlumno"></span></div>
          <div class="ged-estado">
            <div>⏱ {t['tiempo']} <span class="reloj" id="reloj" role="timer" aria-live="off"></span></div>
            <div id="gedNum">{t['pregunta']} 1</div>
          </div>
        </header>
        <div class="ged-herr" role="toolbar" aria-label="{t['herr']}">
          <button type="button" class="gbtn" id="btnResaltar" title="{t['resaltar_t']}">🖍 {t['resaltar']} <kbd>(J)</kbd></button>
          <button type="button" class="gbtn{'' if calculadora else ' ged-oculto'}" id="gedCalc" data-gph-calculadora>🧮 {t['calc']}</button>
          <button type="button" class="gbtn{'' if formulas else ' ged-oculto'}" data-gph-hoja="formulas">📐 {t['hoja']}</button>
          <button type="button" class="gbtn" id="btnTexto" aria-pressed="false">{t['grande']}</button>
          <span class="ged-aviso" id="gedAviso" role="status" aria-live="polite"></span>
          <span class="sep"></span>
          <button type="button" class="gbtn" id="btnMarcar" aria-pressed="false" onclick="alternarMarca()">⚑ {t['marcar']} <kbd>(F)</kbd></button>
        </div>
        <main class="ged-cuerpo" id="questionCard" tabindex="-1"></main>
        <nav class="ged-pie" aria-label="{t['nav_aria']}">
          <p class="contadores" id="contadores"></p>
          <span class="solo-lectores" id="timer"></span><span class="solo-lectores" id="sectionInfo"></span><span class="solo-lectores" id="progressText"></span><span class="solo-lectores" id="contadorRespondidas"></span>
          <button type="button" class="gbtn" id="prevBtn" onclick="previousQuestion()">◀ {t['anterior']} <kbd>(P)</kbd></button>
          <button type="button" class="gbtn" id="btnNavegador">☰ {t['navegador']} <kbd>(G)</kbd></button>
          <button type="button" class="gbtn" id="btnRevision" onclick="abrirRevision()">{t['revision']}</button>
          <button type="button" class="gbtn prim" id="nextBtn" onclick="nextQuestion()">{t['siguiente']} ▶</button>
          <div class="pista-progreso" role="progressbar" aria-label="{t['progreso']}" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0" id="gedProgreso">
            <div class="relleno-progreso" id="progressBar"></div>
          </div>
        </nav>
       </div>
      </div>

      <!-- ══════════ NAVEGADOR ══════════ -->
      <div id="gedNav" class="ged-nav" role="dialog" aria-modal="true" aria-labelledby="gedNavTit">
        <div class="ged-nav-caja">
          <div class="ged-nav-cab" id="gedNavTit">☰ {t['navegador']} <span>· {t['nav_sub']}</span></div>
          <div class="ged-nav-tabla"><table class="ged-tabla"><caption class="solo-lectores">{t['estado_t']}</caption>
            <thead><tr><th scope="col">{t['col_p']}</th><th scope="col">{t['col_e']}</th><th scope="col">{t['col_m']}</th></tr></thead><tbody id="gedNavFilas"></tbody></table></div>
          <div class="ged-nav-pie"><span id="gedNavResumen"></span><button type="button" class="gbtn" id="gedNavCerrar">{t['cerrar']} <kbd>(C)</kbd></button></div>
        </div>
      </div>

"""


def _revision(t, materia, fin):
    return f"""      <!-- ══════════ PANTALLA DE REVISIÓN (modo GED de LearnGED, motor B) ══════════ -->
      <div id="reviewScreen" style="display:none" tabindex="-1">
       <div class="ged ged-rev" id="pantallaRevision">
        <header class="ged-top">
          <div class="ged-titulo"><span class="ged-logo">LearnGED</span>· {t['examen']} · {materia}</div>
          <div class="ged-estado"><div>⏱ {t['tiempo']} <span class="reloj-rev" id="relojRev"></span></div></div>
        </header>
        <div class="ged-rev-cuerpo">
          <h1 style="font-size:1.4em;margin:6px auto 4px" id="gedRevTit">{t['rev_tit']}</h1>
          <p id="gedRevTxt">{t['rev_txt'].replace('__FIN__', t['terminar'])}</p>
          <p id="resumenRevision" style="font-weight:700"></p>
          <div class="ged-filtros" role="group" aria-label="{t['filtros']}">
            <button type="button" class="gbtn" data-filtro="todas" aria-pressed="true">{t['f_todas']}</button>
            <button type="button" class="gbtn" data-filtro="pendientes" aria-pressed="false">{t['f_pend']}</button>
            <button type="button" class="gbtn" data-filtro="marcadas" aria-pressed="false">{t['f_marc']}</button>
          </div>
          <div id="rejillaRevision"></div>
        </div>
        <nav class="ged-pie" aria-label="{t['rev_aria']}">
          <span class="contadores"></span>
          <button type="button" class="gbtn" onclick="volverAlExamen()">{t['volver']}</button>
          <button type="button" class="gbtn prim" id="gedTerminar" onclick="{fin}()">{t['terminar']}</button>
        </nav>
       </div>
      </div>

      <!-- ══════════ AVISOS EN LA PÁGINA (en lugar de confirm y alert) ══════════ -->
      <div id="gedDlg" class="ged-dlg" role="alertdialog" aria-modal="true" aria-labelledby="gedDlgTit" aria-describedby="gedDlgTxt">
        <div class="ged-dlg-caja"><h2 id="gedDlgTit"></h2><p id="gedDlgTxt"></p>
          <div class="ged-dlg-bot"><button type="button" class="gbtn" id="gedDlgNo"></button><button type="button" class="gbtn prim" id="gedDlgSi"></button></div></div>
      </div>

"""


JS = r"""
<script>
/* ===== Modo GED de LearnGED (motor B): envuelve las funciones de presentación del motor ===== */
(function () {
  var T = __T__, CFG = __CFG__;
  var vistas = {}, resaltes = {}, filtroRev = "todas";
  var $ = function (id) { return document.getElementById(id); };
  function aviso(t) { var a = $("gedAviso"); if (a) { a.textContent = t; clearTimeout(aviso.t); aviso.t = setTimeout(function () { a.textContent = ""; }, 4000); } }
  function glob(n) { return Function("return " + n)(); }   // lee también las variables globales declaradas con let/const
  function total() { return CFG.total ? glob(CFG.total) : questions.length; }
  function rango() { return CFG.rango ? glob(CFG.rango)() : [0, total() - 1]; }
  function marcada(i) { return !!marcadas[i]; }

  // Avisos dentro de la página
  var dlgFoco = null;
  function abrirDlg(tit, txt, si, no, alSi) {
    dlgFoco = document.activeElement;
    $("gedDlgTit").textContent = tit; $("gedDlgTxt").textContent = txt;
    $("gedDlgSi").textContent = si; $("gedDlgNo").textContent = no || ""; $("gedDlgNo").style.display = no ? "" : "none";
    $("gedDlgSi").onclick = function () { cerrarDlg(); if (alSi) alSi(); };
    $("gedDlgNo").onclick = cerrarDlg;
    $("gedDlg").style.display = "flex"; setTimeout(function () { (no ? $("gedDlgNo") : $("gedDlgSi")).focus(); }, 30);
  }
  function cerrarDlg() { $("gedDlg").style.display = "none"; if (dlgFoco && dlgFoco.focus) dlgFoco.focus(); }
  window.gedConfirmar = function (txt, alSi) { abrirDlg(T.conf_tit, txt, T.conf_si, T.conf_no, alSi); };
  window.gedAlerta = function (txt) { abrirDlg(T.aviso_tit, txt, T.ok, null, null); };

  // Reloj en h:mm:ss, también en la pantalla de revisión
  updateTimerDisplay = function () {
    var r = Math.max(0, timeLeft), h = Math.floor(r / 3600), m = Math.floor(r % 3600 / 60), s = r % 60;
    var txt = h + ":" + String(m).padStart(2, "0") + ":" + String(s).padStart(2, "0");
    [$("reloj"), $("relojRev")].forEach(function (e) { if (e) { e.textContent = txt; e.classList.toggle("alerta", r <= 300); } });
    $("reloj").setAttribute("aria-label", T.tiempo + ": " + (h * 60 + m) + " " + T.min + " " + s + " " + T.seg);
  };

  var _start = startExam;
  startExam = function () {
    _start.apply(this, arguments);
    var n = $("campoNombreInicio"); if (n) $("gedAlumno").textContent = n.value.trim();
    updateTimerDisplay();
  };

  function guardarResaltes() {
    var t = $("questionCard"); if (currentQuestion === null || currentQuestion === undefined || !t.firstChild) return;
    var iz = t.querySelector(".ged-izq"), en = t.querySelector(".actual-question");
    var r = {};
    if (iz && iz.querySelector("mark.resaltado") && !iz.querySelector("input,select")) r.iz = iz.innerHTML;
    if (en && en.querySelector("mark.resaltado") && !en.querySelector("input,select")) r.en = en.innerHTML;
    if (r.iz || r.en) resaltes[currentQuestion] = r; else delete resaltes[currentQuestion];
  }

  actualizarIndicadores = function () {
    var b = $("btnMarcar"), on = marcada(currentQuestion);
    b.setAttribute("aria-pressed", on ? "true" : "false");
    b.innerHTML = "⚑ " + (on ? T.marcada : T.marcar) + " <kbd>(F)</kbd>";
    contar();
  };
  function contar() {
    var r = rango(), n = 0, m = 0, k = 0;
    for (var i = r[0]; i <= r[1]; i++) { k++; if (respondida(i)) n++; if (marcada(i)) m++; }
    $("contadores").textContent = T.respondidas + ": " + n + " " + T.de + " " + k + " · " + T.marcadas.charAt(0).toUpperCase() + T.marcadas.slice(1) + ": " + m;
  }

  var _load = loadQuestion;
  loadQuestion = function (i) {
    guardarResaltes();
    _load.apply(this, arguments);
    if (currentQuestion !== i) return;
    vistas[i] = true;
    var q = questions[i], t = $("questionCard"), izqs = [];
    Array.prototype.forEach.call(t.children, function (c) { CFG.izq.forEach(function (k) { if (c.classList.contains(k)) izqs.push(c); }); });
    var tipo = q.type || "multiple-choice";
    // Se divide solo si hay material de verdad (texto largo, tabla, gráfica o imagen); una instrucción corta se queda arriba.
    var material = izqs.some(function (e) { return e.querySelector("table,svg,img,canvas,blockquote") || !/question-context|grammar-context/.test(e.className) || e.textContent.length > 280; });
    var dividir = izqs.length && material && CFG.dividir.indexOf(tipo) >= 0;
    t.classList.toggle("dividida", !!dividir);
    if (dividir) {
      var izq = document.createElement("section"), der = document.createElement("section");
      izq.className = "ged-izq"; izq.setAttribute("aria-label", T.material); izq.tabIndex = 0;
      der.className = "ged-der-p"; der.setAttribute("aria-label", T.opciones);
      izqs.forEach(function (e) { izq.appendChild(e); });
      while (t.firstChild) der.appendChild(t.firstChild);
      t.appendChild(izq); t.appendChild(der);
    }
    var r = resaltes[i];
    if (r) {
      var iz = t.querySelector(".ged-izq"), en = t.querySelector(".actual-question");
      if (r.iz && iz) iz.innerHTML = r.iz;
      if (r.en && en) en.innerHTML = r.en;
    }
    t.scrollTop = 0;
    updateTimerDisplay();
    var rg = rango(), pos = i - rg[0] + 1, tot = rg[1] - rg[0] + 1;
    $("gedNum").textContent = T.pregunta + " " + pos + " " + T.de + " " + tot;
    $("gedProgreso").setAttribute("aria-valuenow", Math.round(pos / tot * 100));
    $("nextBtn").innerHTML = i === rg[1] ? T.ir_rev + " ▶" : T.siguiente + " ▶ <kbd>(N)</kbd>";
    $("prevBtn").innerHTML = "◀ " + T.anterior + " <kbd>(P)</kbd>";
    if (CFG.calculadora) {
      var sin = q.calculator === false;
      $("gedCalc").classList.toggle("ged-oculto", sin);
      if (sin && window.CalculadoraGPH) CalculadoraGPH.cerrar();
    }
    actualizarIndicadores();
  };

  alternarMarca = function () {
    marcadas[currentQuestion] = !marcadas[currentQuestion];
    actualizarIndicadores();
    aviso(marcada(currentQuestion) ? T.av_marc : T.av_desm);
  };

  function estado(i) { return respondida(i) ? T.completa : (vistas[i] ? T.incompleta : T.novista); }

  // Navegador
  function abrirNav() {
    var h = "", r = rango();
    for (var i = r[0]; i <= r[1]; i++) {
      var e = estado(i), b = '<button type="button" data-ir="' + i + '"';
      h += '<tr class="' + (i === currentQuestion ? "actual" : "") + '"><td>' + b + '>' + T.pregunta + ' ' + (i - r[0] + 1) + '</button></td><td>' + b +
        (e === T.completa ? "" : ' class="pend"') + '>' + e + '</button></td><td>' + b + '>' + (marcada(i) ? "⚑ " + T.si : "") + '</button></td></tr>';
    }
    $("gedNavFilas").innerHTML = h;
    var sin = 0, mar = 0; for (var j = r[0]; j <= r[1]; j++) { if (!respondida(j)) sin++; if (marcada(j)) mar++; }
    $("gedNavResumen").textContent = sin + " " + T.sin_r + " · " + mar + " " + T.marcadas;
    var m = $("gedNav"); m.style.display = "flex";
    var f = m.querySelector("tr.actual button") || m.querySelector("button"); if (f) setTimeout(function () { f.focus(); }, 50);
  }
  function cerrarNav() { $("gedNav").style.display = "none"; var b = $("btnNavegador"); if (b) b.focus(); }
  $("btnNavegador").addEventListener("click", abrirNav);
  $("gedNavCerrar").addEventListener("click", cerrarNav);
  $("gedNavFilas").addEventListener("click", function (e) { var b = e.target.closest("[data-ir]"); if (b) { $("gedNav").style.display = "none"; loadQuestion(+b.getAttribute("data-ir")); } });

  // Pantalla de revisión en recuadros, con filtros
  abrirRevision = function () {
    guardarResaltes();
    var r = rango(), h = '<ul class="ged-cuadros" aria-label="' + T.lista + '">', n = 0, sin = 0, mar = 0;
    for (var i = r[0]; i <= r[1]; i++) {
      var resp = respondida(i), mc = marcada(i), num = i - r[0] + 1;
      if (!resp) sin++; if (mc) mar++;
      if (filtroRev === "pendientes" && resp) continue;
      if (filtroRev === "marcadas" && !mc) continue;
      n++;
      var et = T.pregunta + " " + num + ": " + (resp ? T.respondida : T.sinresp).toLowerCase() + (mc ? ", " + T.leyenda_m.toLowerCase() : "");
      h += '<li><button type="button" class="' + (resp ? "resp" : "pend") + (mc ? " marc" : "") + '" onclick="volverA(' + i + ')" aria-label="' + et + '">' +
        (mc ? '<span class="bandera" aria-hidden="true">⚑</span>' : "") +
        '<span class="num" aria-hidden="true">' + num + '</span><span class="est" aria-hidden="true">' + (resp ? "✓ " + T.respondida : T.sinresp) + '</span></button></li>';
    }
    h += "</ul>";
    h = '<p class="ged-leyenda" aria-hidden="true"><span class="l-resp">' + T.respondida + '</span><span class="l-pend">' + T.sinresp + '</span><span class="l-marc">⚑ ' + T.leyenda_m + '</span></p>' + h;
    if (!n) h = "<p>" + T.ninguna + "</p>";
    $("rejillaRevision").innerHTML = h;
    $("resumenRevision").textContent = "(" + (r[1] - r[0] + 1) + " " + T.preguntas + ", " + sin + " " + T.sin_r + ", " + mar + " " + T.marcadas + ")";
    document.querySelectorAll(".ged-filtros [data-filtro]").forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-filtro") === filtroRev ? "true" : "false"); });
    if (CFG.finTexto) { var ft = glob(CFG.finTexto)(); $("gedTerminar").textContent = ft; $("gedRevTxt").innerHTML = T.rev_txt.replace("__FIN__", ft); }
    updateTimerDisplay();
    $("examInterface").style.display = "none";
    var p = $("reviewScreen"); p.style.display = "block"; p.focus();
  };
  document.querySelectorAll(".ged-filtros [data-filtro]").forEach(function (b) {
    b.addEventListener("click", function () { filtroRev = b.getAttribute("data-filtro"); abrirRevision(); });
  });

  // Resaltar
  function resaltar() {
    var sel = window.getSelection(), t = $("questionCard");
    if (!sel || sel.isCollapsed || !sel.rangeCount) { aviso(T.av_sel); return; }
    var r = sel.getRangeAt(0);
    if (!t.contains(r.commonAncestorContainer)) { aviso(T.av_fuera); return; }
    var frag = r.cloneContents();
    if (frag.querySelector && frag.querySelector("input,select,button,svg,table")) { aviso(T.av_tabla); return; }
    var m = document.createElement("mark"); m.className = "resaltado"; m.title = T.quitar;
    try { r.surroundContents(m); } catch (e) { m.appendChild(r.extractContents()); r.insertNode(m); }
    sel.removeAllRanges();
  }
  $("btnResaltar").addEventListener("mousedown", function (e) { e.preventDefault(); });
  $("btnResaltar").addEventListener("click", resaltar);
  $("questionCard").addEventListener("click", function (e) {
    var m = e.target.closest("mark.resaltado"); if (!m) return;
    var p = m.parentNode; while (m.firstChild) p.insertBefore(m.firstChild, m); p.removeChild(m); p.normalize();
  });

  $("btnTexto").addEventListener("click", function () {
    var on = $("pantallaExamen").classList.toggle("grande"); this.setAttribute("aria-pressed", on ? "true" : "false");
  });

  // Atajos de teclado: Alt + letra, como en el examen oficial
  document.addEventListener("keydown", function (e) {
    if ($("gedDlg").style.display === "flex") { if (e.key === "Escape" && $("gedDlgNo").style.display !== "none") { e.preventDefault(); cerrarDlg(); } return; }
    var nav = $("gedNav");
    if (nav.style.display === "flex") { if (e.key === "Escape" || (e.altKey && (e.key || "").toLowerCase() === "c")) { e.preventDefault(); cerrarNav(); } return; }
    if ($("examInterface").style.display === "none" || !e.altKey) return;
    var k = (e.key || "").toLowerCase(), hecho = true;
    if (k === "n") nextQuestion(); else if (k === "p") { if (!$("prevBtn").disabled) previousQuestion(); } else if (k === "f") alternarMarca(); else if (k === "j") resaltar(); else if (k === "g") abrirNav(); else hecho = false;
    if (hecho) e.preventDefault();
  });
})();
</script>
"""


def _sin_dialogos(s):
    """confirm() del motor → aviso en la página que, al aceptar, vuelve a llamar a la misma función; alert() → gedAlerta()."""
    def rep(m):
        a = s.rfind("function ", 0, m.start())
        nombre = re.match(r"function (\w+)", s[a:]).group(1)
        return (f'if (!window.__gedSi) {{ gedConfirmar({m.group(1)}, function () {{ window.__gedSi = true; '
                f'try {{ {nombre}(); }} finally {{ window.__gedSi = false; }} }}); return; }}')
    pat = re.compile(r"if\s*\(\s*!\s*(?:window\.)?confirm\(([^)]*)\)\s*\)\s*(?:\{\s*return;?\s*\}|return;)")
    while True:
        m = pat.search(s)
        if not m:
            break
        s = s[:m.start()] + rep(m) + s[m.end():]
    s = re.sub(r"(?<![\w.])alert\(", "gedAlerta(", s)
    assert "confirm(" not in s.replace("gedConfirmar(", ""), "queda un confirm()"
    return s


def _cambiar_bloque(s, marca, nuevo):
    """Sustituye el <div> que lleva `marca` (con todo su contenido, contando los <div> anidados) por `nuevo`."""
    i = s.index(marca)
    i = s.rindex("<div", 0, i)
    ini = s.rindex("\n", 0, i) + 1
    prof = 0
    for m in re.finditer(r"<div\b|</div>", s[i:]):
        prof += 1 if m.group(0).startswith("<div") else -1
        if prof == 0:
            fin = i + m.end()
            break
    if s[fin:fin + 1] == "\n":
        fin += 1
    return s[:ini] + nuevo + s[fin:]


def aplicar(s, materia, calculadora=True, formulas=True, lang="es", fin="entregarExamen", izq=("question-context", "stimulus-panel", "passage-panel"),
            dividir=("multiple-choice", "dropdown", "fill-in-blank"), total=None, rango=None, fin_texto=None, seccion=""):
    """Devuelve el HTML con el modo GED aplicado al motor B.
    fin: función del motor que entrega (entregarExamen, entregarParte). total: variable global con el número de preguntas si no es questions.length.
    rango / fin_texto: funciones globales opcionales (exámenes por partes) que dan [primera, última] de la parte y el texto del botón de entrega."""
    import json
    t = T[lang]
    s = _cambiar_bloque(s, 'id="examInterface"', _examen(t, materia, calculadora, formulas, seccion))
    s = _cambiar_bloque(s, 'id="reviewScreen"', _revision(t, materia, fin))
    s = _sin_dialogos(s)
    s = s.replace("</head>", CSS + CSS_B + "</head>", 1)
    cfg = dict(izq=list(izq), dividir=list(dividir), calculadora=calculadora, total=total, rango=rango, finTexto=fin_texto)
    js = JS.replace("__T__", json.dumps({k: v for k, v in t.items() if k != "pantalla"}, ensure_ascii=False)).replace("__CFG__", json.dumps(cfg))
    i = s.rindex("</body>")
    s = s[:i] + js + s[i:]
    herr = (t["herr_calc"] if calculadora else "") + (t["herr_hoja"] if formulas else "")
    s = s.replace('<link rel="icon"', '<link rel="stylesheet" href="/fonts/fonts.css" />\n    <link rel="icon"', 1)
    return s, t["pantalla"].replace("__HERR__", herr)
