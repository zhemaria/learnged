# -*- coding: utf-8 -*-
"""LearnGED · «modo GED» para los exámenes de práctica traídos de GEDparaHispanos.

Viste el motor de examen de GPH (tools/examen_src/*.html) con la interfaz del examen oficial en computadora, tal como se ve en
GED Ready® (video de Estudios Sociales que grabó el prof. Fernández, noviembre de 2026), pero con los colores y la tipografía de LearnGED:
  · barra superior con el nombre del examen y del alumno, «Tiempo restante» (h:mm:ss) y «Pregunta N de M»;
  · barra de herramientas: Resaltar (J), calculadora TI-30XS, hoja de fórmulas, texto más grande y Marcar para revisión (F);
  · pantalla dividida cuando la pregunta tiene un texto, una tabla o una gráfica: el material a la izquierda, cada mitad con su
    propia barra de desplazamiento, y la pregunta con sus opciones a la derecha; las demás, a ancho completo;
  · barra inferior con Anterior (P), Navegador (G) y Siguiente (N); el Navegador es una tabla con el estado de cada pregunta
    (completa, incompleta, no vista) y las marcadas, y lleva a cualquiera de ellas;
  · pantalla de revisión en forma de lista, con los filtros Todas / Sin responder / Marcadas, y «Terminar examen».
No toca la corrección, el informe ni el envío por correo: solo la presentación (HTML, CSS y unas funciones que envuelven las del motor).
Uso: from examen_ged import aplicar;  html = aplicar(html, "Ciencias")
"""

CSS = r"""
    <style>
      /* ===== Modo GED de LearnGED ===== */
      #gti-barra{display:none!important}
      .ged{--g-navy:#1E3A5F;--g-teal:#2A7F86;--g-teal-d:#1F5F66;--g-mostaza:#D9A23B;--g-linea:#cfd6de;--g-fondo:#fbfaf7;
        position:fixed;inset:0;z-index:50;display:flex;flex-direction:column;background:var(--g-fondo);
        font-family:"Atkinson Hyperlegible",system-ui,"Segoe UI",Arial,sans-serif;font-size:17px;color:#1f2a37}
      .ged[hidden]{display:none!important}
      .ged.grande{font-size:20px}
      .ged-top{background:var(--g-navy);color:#fff;display:flex;align-items:center;justify-content:space-between;gap:12px;padding:8px 16px;flex-wrap:wrap}
      .ged-titulo{font-weight:700;font-size:1em}.ged-titulo .ged-logo{color:#fff;text-decoration:none;margin-right:6px}
      .ged-estado{text-align:right;line-height:1.35;font-variant-numeric:tabular-nums}
      .ged-estado #reloj,.ged-estado .reloj-rev{font-size:1em;font-weight:700;background:none;color:#fff;padding:0;border:0;box-shadow:none}
      .ged-estado #reloj.alerta,.reloj-rev.alerta{color:#ffd27a}
      .ged-herr{background:var(--g-teal);display:flex;align-items:center;gap:8px;padding:6px 12px;flex-wrap:wrap}
      .ged-herr .sep{flex:1}
      .gbtn{background:#fff;color:var(--g-teal-d);border:2px solid #fff;border-radius:8px;padding:6px 12px;font:inherit;font-size:.9em;font-weight:700;cursor:pointer;display:inline-flex;align-items:center;gap:6px}
      .gbtn:hover{background:#eef7f7}.gbtn:focus-visible{outline:3px solid var(--g-mostaza);outline-offset:2px}
      .gbtn[aria-pressed="true"]{background:var(--g-mostaza);border-color:var(--g-mostaza);color:#1f2a37}
      .gbtn kbd{font:inherit;font-size:.8em;font-weight:400;opacity:.85}
      .ged-aviso{color:#fff;font-size:.85em;min-height:1em}
      .ged-cuerpo{flex:1;min-height:0;overflow:auto;padding:18px 22px;background:#fff;border:0;border-radius:0;box-shadow:none;margin:0;max-width:none}
      .ged-cuerpo:not(.dividida)>*{max-width:1000px;margin-left:auto;margin-right:auto}
      .ged-cuerpo.dividida{display:grid;grid-template-columns:1fr 1fr;padding:0;overflow:hidden}
      .ged-izq,.ged-der-p{overflow:auto;padding:18px 22px;min-height:0}
      .ged-izq{border-right:4px solid var(--g-teal);background:#fbfcfd}
      .ged-cuerpo .contexto,.ged-cuerpo .enunciado{font-size:1em}
      .ged-cuerpo mark.resaltado{background:#ffe27a;color:inherit;padding:0 1px;cursor:pointer;border-radius:2px}
      .ged-pie{background:var(--g-navy);color:#fff;display:flex;align-items:center;gap:10px;padding:8px 16px;flex-wrap:wrap}
      .ged-pie .contadores{color:#fff;margin:0;font-size:.9em;flex:1}
      .ged-pie .pista-progreso{flex-basis:100%;order:3;height:6px;margin:2px 0 0;background:rgba(255,255,255,.25)}
      .ged-pie .relleno-progreso{background:var(--g-mostaza)}
      .ged-pie .gbtn{background:#fff}
      .ged-pie .gbtn.prim{background:var(--g-mostaza);border-color:var(--g-mostaza);color:#1f2a37}
      .ged-pie .gbtn:disabled{opacity:.45;cursor:default}
      @media (max-width:820px){.ged-cuerpo.dividida{display:block;overflow:auto}.ged-izq{border-right:0;border-bottom:4px solid var(--g-teal)}.ged-izq,.ged-der-p{overflow:visible}}
      /* Navegador */
      .ged-nav{display:none;position:fixed;inset:0;z-index:1200;background:rgba(0,0,0,.45);align-items:center;justify-content:center;padding:16px}
      .ged-nav-caja{background:#fff;border:3px solid var(--g-teal,#2A7F86);border-radius:12px;max-width:720px;width:100%;max-height:86vh;display:flex;flex-direction:column;font-family:"Atkinson Hyperlegible",system-ui,sans-serif}
      .ged-nav-cab{background:#2A7F86;color:#fff;padding:10px 14px;border-radius:8px 8px 0 0;font-weight:700}
      .ged-nav-cab span{font-weight:400}
      .ged-nav-tabla{overflow:auto;flex:1}
      .ged-tabla{width:100%;border-collapse:collapse;font-size:16px}
      .ged-tabla th{background:#1E3A5F;color:#fff;text-align:left;padding:7px 10px;position:sticky;top:0}
      .ged-tabla td{padding:0;border-bottom:1px solid #e3e7ec}
      .ged-tabla td button{all:unset;display:block;width:100%;box-sizing:border-box;padding:7px 10px;cursor:pointer}
      .ged-tabla tr:hover td{background:#eef7f7}.ged-tabla tr.actual td{background:#fff3c4}
      .ged-tabla td button:focus-visible{outline:3px solid #D9A23B;outline-offset:-3px}
      .ged-tabla .pend{color:#8a2d12;font-weight:700}
      .ged-nav-pie{display:flex;justify-content:space-between;align-items:center;gap:10px;padding:10px 14px;border-top:1px solid #e3e7ec;flex-wrap:wrap}
      .ged-nav-pie .gbtn{border-color:#2A7F86}
      /* Revisión */
      #pantallaRevision.ged-rev{position:fixed;inset:0;z-index:50;margin:0;max-width:none;border-radius:0;border:0;padding:0;display:flex;flex-direction:column;background:#fff;font-family:"Atkinson Hyperlegible",system-ui,sans-serif}
      #pantallaRevision.ged-rev[hidden]{display:none!important}
      .ged-rev-cuerpo{flex:1;overflow:auto;padding:16px 22px}
      .ged-rev-cuerpo>*{max-width:900px;margin-left:auto;margin-right:auto}
      .ged-filtros{display:flex;gap:8px;flex-wrap:wrap;margin:10px auto}
      .ged-filtros .gbtn{border-color:#2A7F86}
      /* Revisión en recuadros: todo el examen cabe en una pantalla, sin desplazarse */
      .ged-rev-cuerpo>.ged-cuadros,.ged-rev-cuerpo>.ged-leyenda{max-width:1040px}
      .ged-cuadros{list-style:none;padding:0;margin:8px auto;display:grid;grid-template-columns:repeat(auto-fill,minmax(112px,1fr));gap:8px}
      .ged-cuadros button{all:unset;box-sizing:border-box;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;width:100%;min-height:64px;padding:6px 4px;border-radius:10px;cursor:pointer;text-align:center;position:relative;font-family:inherit;line-height:1.15}
      .ged-cuadros .num{font-size:1.35em;font-weight:700}
      .ged-cuadros .est{font-size:.8em;font-weight:700}
      .ged-cuadros .resp{background:#e3f2f1;border:2px solid #2A7F86;color:#1E3A5F}
      .ged-cuadros .pend{background:#fff;border:2px dashed #8a2d12;color:#8a2d12}
      .ged-cuadros .bandera{position:absolute;top:3px;right:6px;font-size:.95em;color:#1E3A5F}
      .ged-cuadros .marc{box-shadow:inset 0 0 0 3px #D9A23B}
      .ged-cuadros button:hover{filter:brightness(.96)}
      .ged-cuadros button:focus-visible{outline:3px solid #D9A23B;outline-offset:2px}
      @media (max-width:600px){.ged-cuadros{grid-template-columns:repeat(auto-fill,minmax(74px,1fr));gap:6px}.ged-cuadros button{min-height:58px;padding:4px 2px}.ged-cuadros .num{font-size:1.15em}.ged-cuadros .est{font-size:.68em}}
      .ged-leyenda{display:flex;flex-wrap:wrap;gap:14px;font-size:.9em;margin:4px auto 0;color:#334}
      .ged-leyenda span::before{content:"";display:inline-block;width:14px;height:14px;border-radius:4px;vertical-align:-2px;margin-right:5px}
      .ged-leyenda .l-resp::before{background:#e3f2f1;border:2px solid #2A7F86}
      .ged-leyenda .l-pend::before{background:#fff;border:2px dashed #8a2d12}
      .ged-leyenda .l-marc::before{background:#fff;box-shadow:inset 0 0 0 3px #D9A23B}
    </style>
"""

EXAMEN = r"""      <!-- ══════════ INTERFAZ DEL EXAMEN (modo GED de LearnGED) ══════════ -->
      <div id="pantallaExamen" class="ged" hidden>
        <header class="ged-top">
          <div class="ged-titulo"><span class="ged-logo">LearnGED</span>· Examen de práctica · __MATERIA__ · <span id="gedAlumno"></span></div>
          <div class="ged-estado">
            <div>⏱ Tiempo restante <span class="reloj" id="reloj" role="timer" aria-live="off">1:30:00</span></div>
            <div id="gedNum">Pregunta 1</div>
            <p class="solo-lectores" id="avisoTiempo" role="status" aria-live="polite"></p>
          </div>
        </header>
        <div class="ged-herr" role="toolbar" aria-label="Herramientas del examen">
          <button type="button" class="gbtn" id="btnResaltar" title="Seleccione texto y pulse aquí (Alt+J). Pulse un resaltado para quitarlo.">🖍 Resaltar <kbd>(J)</kbd></button>
          <button type="button" class="gbtn" data-gph-calculadora>🧮 Calculadora</button>
          <button type="button" class="gbtn" data-gph-hoja="formulas">📐 Hoja de fórmulas</button>
          <button type="button" class="gbtn" id="btnTexto" aria-pressed="false">A+ Texto más grande</button>
          <span class="ged-aviso" id="gedAviso" role="status" aria-live="polite"></span>
          <span class="sep"></span>
          <button type="button" class="gbtn" id="btnMarcar" aria-pressed="false" onclick="alternarMarca()">⚑ Marcar para revisión <kbd>(F)</kbd></button>
        </div>
        <main class="ged-cuerpo" id="tarjetaPregunta" tabindex="-1"></main>
        <nav class="ged-pie" aria-label="Navegación del examen">
          <p class="contadores" id="contadores">Respondidas: 0</p>
          <button type="button" class="gbtn" id="btnAnterior" onclick="irAnterior()">◀ Anterior <kbd>(P)</kbd></button>
          <button type="button" class="gbtn" id="btnNavegador">☰ Navegador <kbd>(G)</kbd></button>
          <button type="button" class="gbtn" id="btnRevision" onclick="abrirRevision()">Revisión</button>
          <button type="button" class="gbtn prim" id="btnSiguiente" onclick="irSiguiente()">Siguiente ▶</button>
          <div class="pista-progreso" role="progressbar" aria-label="Progreso del examen" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0" id="progreso">
            <div class="relleno-progreso" id="rellenoProgreso"></div>
          </div>
        </nav>
      </div>

      <!-- ══════════ NAVEGADOR ══════════ -->
      <div id="gedNav" class="ged-nav" role="dialog" aria-modal="true" aria-labelledby="gedNavTit">
        <div class="ged-nav-caja">
          <div class="ged-nav-cab" id="gedNavTit">☰ Navegador <span>· seleccione una pregunta para ir a ella</span></div>
          <div class="ged-nav-tabla"><table class="ged-tabla"><caption class="solo-lectores">Estado de las preguntas</caption>
            <thead><tr><th scope="col">Pregunta</th><th scope="col">Estado</th><th scope="col">Marcada para revisión</th></tr></thead><tbody id="gedNavFilas"></tbody></table></div>
          <div class="ged-nav-pie"><span id="gedNavResumen"></span><button type="button" class="gbtn" id="gedNavCerrar">Cerrar <kbd>(C)</kbd></button></div>
        </div>
      </div>

"""

REVISION = r"""      <!-- ══════════ PANTALLA DE REVISIÓN (modo GED de LearnGED) ══════════ -->
      <div id="pantallaRevision" class="ged ged-rev" hidden tabindex="-1">
        <header class="ged-top">
          <div class="ged-titulo"><span class="ged-logo">LearnGED</span>· Examen de práctica · __MATERIA__</div>
          <div class="ged-estado"><div>⏱ Tiempo restante <span class="reloj-rev" id="relojRev"></span></div></div>
        </header>
        <div class="ged-rev-cuerpo">
          <h1 style="font-size:1.4em;margin:6px auto 4px">Pantalla de revisión de preguntas</h1>
          <p>Seleccione una pregunta para volver a ella. Cuando haya terminado, pulse <strong>Terminar examen</strong>.</p>
          <p id="resumenRevision" style="font-weight:700"></p>
          <div class="ged-filtros" role="group" aria-label="Qué preguntas mostrar">
            <button type="button" class="gbtn" data-filtro="todas" aria-pressed="true">Revisar todas</button>
            <button type="button" class="gbtn" data-filtro="pendientes" aria-pressed="false">Revisar sin responder</button>
            <button type="button" class="gbtn" data-filtro="marcadas" aria-pressed="false">Revisar marcadas</button>
          </div>
          <div id="rejillaRevision"></div>
        </div>
        <nav class="ged-pie" aria-label="Acciones de la revisión">
          <span class="contadores"></span>
          <button type="button" class="gbtn" onclick="volverAlExamen()">◀ Volver a la pregunta</button>
          <button type="button" class="gbtn prim" onclick="confirmarEntrega()">Terminar examen</button>
        </nav>
      </div>

"""

JS = r"""
<script>
/* ===== Modo GED de LearnGED: envuelve las funciones de presentación del motor ===== */
(function () {
  var vistas = {}, resaltes = {}, filtroRev = "todas";
  var $ = function (id) { return document.getElementById(id); };
  function aviso(t) { var a = $("gedAviso"); if (a) { a.textContent = t; clearTimeout(aviso.t); aviso.t = setTimeout(function () { a.textContent = ""; }, 4000); } }

  // Reloj en h:mm:ss, también en la pantalla de revisión.
  actualizarReloj = function () {
    var h = Math.floor(segundosRestantes / 3600), m = Math.floor(segundosRestantes % 3600 / 60), s = segundosRestantes % 60;
    var txt = h + ":" + String(m).padStart(2, "0") + ":" + String(s).padStart(2, "0");
    [$("reloj"), $("relojRev")].forEach(function (r) { if (r) { r.textContent = txt; r.classList.toggle("alerta", segundosRestantes <= 300); } });
    $("reloj").setAttribute("aria-label", "Tiempo restante: " + (h * 60 + m) + " minutos " + s + " segundos");
  };

  var _iniciar = iniciarExamen;
  iniciarExamen = function () {
    _iniciar.apply(this, arguments);
    var n = $("campoNombreInicio"); if (n && $("gedAlumno")) $("gedAlumno").textContent = n.value.trim();
  };

  function guardarResaltes() {
    var t = $("tarjetaPregunta"); if (actual === null || actual === undefined || !t.firstChild) return;
    var iz = t.querySelector(".ged-izq"), en = t.querySelector(".enunciado");
    var r = {};
    if (iz && iz.querySelector("mark.resaltado") && !iz.querySelector("input,select")) r.iz = iz.innerHTML;
    if (en && en.querySelector("mark.resaltado") && !en.querySelector("input,select")) r.en = en.innerHTML;
    if (r.iz || r.en) resaltes[actual] = r; else delete resaltes[actual];
  }

  function pintarMarca() {
    var b = $("btnMarcar"), on = !!respuestas[actual].marcada;
    b.setAttribute("aria-pressed", on ? "true" : "false");
    b.innerHTML = (on ? "⚑ Marcada para revisión" : "⚑ Marcar para revisión") + " <kbd>(F)</kbd>";
  }

  var _cargar = cargarPregunta;
  cargarPregunta = function (i) {
    guardarResaltes();
    _cargar(i);
    vistas[i] = true;
    var q = preguntas[i], t = $("tarjetaPregunta");
    var cab = t.querySelector(".cabecera-pregunta"); if (cab) cab.remove();
    var ctx = null, est = null;
    Array.prototype.forEach.call(t.children, function (c) { if (c.classList.contains("contexto")) ctx = c; if (c.classList.contains("estimulo")) est = c; });
    var dividir = (ctx || est) && ["opcion-multiple", "completar", "desplegable"].indexOf(q.tipo) >= 0;
    t.classList.toggle("dividida", !!dividir);
    if (dividir) {
      var izq = document.createElement("section"), der = document.createElement("section");
      izq.className = "ged-izq"; izq.setAttribute("aria-label", "Material de la pregunta"); izq.tabIndex = 0;
      der.className = "ged-der-p"; der.setAttribute("aria-label", "Pregunta y opciones");
      [ctx, est].forEach(function (e) { if (e) izq.appendChild(e); });
      while (t.firstChild) der.appendChild(t.firstChild);
      t.appendChild(izq); t.appendChild(der);
    }
    var r = resaltes[i];
    if (r) {
      var iz = t.querySelector(".ged-izq"), en = t.querySelector(".enunciado");
      if (r.iz && iz) iz.innerHTML = r.iz;
      if (r.en && en) en.innerHTML = r.en;
    }
    t.scrollTop = 0;
    $("gedNum").textContent = "Pregunta " + (i + 1) + " de " + preguntas.length;
    $("btnSiguiente").innerHTML = i === preguntas.length - 1 ? "Ir a la revisión ▶" : "Siguiente ▶ <kbd>(N)</kbd>";
    $("btnAnterior").innerHTML = "◀ Anterior <kbd>(P)</kbd>";
    pintarMarca();
  };

  alternarMarca = function () {
    respuestas[actual].marcada = !respuestas[actual].marcada;
    pintarMarca(); actualizarIndicadores();
    aviso(respuestas[actual].marcada ? "Pregunta marcada para revisión." : "Se quitó la marca.");
  };

  function estado(i) { return respondida(i) ? "Completa" : (vistas[i] ? "Incompleta" : "No vista"); }

  // Navegador
  function abrirNav() {
    var h = "";
    preguntas.forEach(function (_, i) {
      var e = estado(i);
      h += '<tr class="' + (i === actual ? "actual" : "") + '"><td><button type="button" data-ir="' + i + '">Pregunta ' + (i + 1) + '</button></td><td><button type="button" data-ir="' + i + '"' +
        (e === "Completa" ? "" : ' class="pend"') + '>' + e + '</button></td><td><button type="button" data-ir="' + i + '">' + (respuestas[i].marcada ? "⚑ Sí" : "") + '</button></td></tr>';
    });
    $("gedNavFilas").innerHTML = h;
    var sin = preguntas.filter(function (_, i) { return !respondida(i); }).length, mar = respuestas.filter(function (r) { return r.marcada; }).length;
    $("gedNavResumen").textContent = sin + " sin responder · " + mar + " marcadas";
    var m = $("gedNav"); m.style.display = "flex";
    var f = m.querySelector("tr.actual button") || m.querySelector("button"); if (f) setTimeout(function () { f.focus(); }, 50);
  }
  function cerrarNav() { $("gedNav").style.display = "none"; var b = $("btnNavegador"); if (b) b.focus(); }
  $("btnNavegador").addEventListener("click", abrirNav);
  $("gedNavCerrar").addEventListener("click", cerrarNav);
  $("gedNavFilas").addEventListener("click", function (e) { var b = e.target.closest("[data-ir]"); if (b) { $("gedNav").style.display = "none"; cargarPregunta(+b.getAttribute("data-ir")); } });

  // Pantalla de revisión en recuadros (todo el examen a la vista), con filtros
  abrirRevision = function () {
    guardarResaltes();
    var h = '<ul class="ged-cuadros" aria-label="Preguntas del examen">', n = 0;
    preguntas.forEach(function (_, i) {
      var resp = respondida(i), mar = !!respuestas[i].marcada;
      if (filtroRev === "pendientes" && resp) return;
      if (filtroRev === "marcadas" && !mar) return;
      n++;
      var etiqueta = "Pregunta " + (i + 1) + ": " + (resp ? "respondida" : "sin responder") + (mar ? ", marcada para revisión" : "");
      h += '<li><button type="button" class="' + (resp ? "resp" : "pend") + (mar ? " marc" : "") + '" onclick="volverA(' + i + ')" aria-label="' + etiqueta + '">' +
        (mar ? '<span class="bandera" aria-hidden="true">⚑</span>' : "") +
        '<span class="num" aria-hidden="true">' + (i + 1) + '</span><span class="est" aria-hidden="true">' + (resp ? "✓ Respondida" : "Sin responder") + '</span></button></li>';
    });
    h += "</ul>";
    h = '<p class="ged-leyenda" aria-hidden="true"><span class="l-resp">Respondida</span><span class="l-pend">Sin responder</span><span class="l-marc">⚑ Marcada para revisión</span></p>' + h;
    if (!n) h = "<p>No hay preguntas en esta lista.</p>";
    $("rejillaRevision").innerHTML = h;
    var sin = preguntas.filter(function (_, i) { return !respondida(i); }).length, mar = respuestas.filter(function (r) { return r.marcada; }).length;
    $("resumenRevision").textContent = "(" + preguntas.length + " preguntas, " + sin + " sin responder, " + mar + " marcadas)";
    document.querySelectorAll(".ged-filtros [data-filtro]").forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-filtro") === filtroRev ? "true" : "false"); });
    actualizarReloj();
    $("pantallaExamen").hidden = true;
    var p = $("pantallaRevision"); p.hidden = false; p.focus();
  };
  document.querySelectorAll(".ged-filtros [data-filtro]").forEach(function (b) {
    b.addEventListener("click", function () { filtroRev = b.getAttribute("data-filtro"); abrirRevision(); });
  });

  // Resaltar: seleccione texto y pulse el botón (o Alt+J). Pulse un resaltado para quitarlo.
  function resaltar() {
    var sel = window.getSelection(), t = $("tarjetaPregunta");
    if (!sel || sel.isCollapsed || !sel.rangeCount) { aviso("Primero seleccione con el ratón el texto que quiere resaltar."); return; }
    var r = sel.getRangeAt(0);
    if (!t.contains(r.commonAncestorContainer)) { aviso("Solo se puede resaltar el texto de la pregunta."); return; }
    var frag = r.cloneContents();
    if (frag.querySelector && frag.querySelector("input,select,button,svg,table")) { aviso("Resalte solo texto, sin incluir tablas ni casillas."); return; }
    var m = document.createElement("mark"); m.className = "resaltado"; m.title = "Pulse para quitar el resaltado";
    try { r.surroundContents(m); } catch (e) { m.appendChild(r.extractContents()); r.insertNode(m); }
    sel.removeAllRanges();
  }
  $("btnResaltar").addEventListener("mousedown", function (e) { e.preventDefault(); });
  $("btnResaltar").addEventListener("click", resaltar);
  $("tarjetaPregunta").addEventListener("click", function (e) {
    var m = e.target.closest("mark.resaltado"); if (!m) return;
    var p = m.parentNode; while (m.firstChild) p.insertBefore(m.firstChild, m); p.removeChild(m); p.normalize();
  });

  // Texto más grande
  $("btnTexto").addEventListener("click", function () {
    var on = $("pantallaExamen").classList.toggle("grande"); this.setAttribute("aria-pressed", on ? "true" : "false");
  });

  // Atajos de teclado, como en el examen oficial: Alt + letra
  document.addEventListener("keydown", function (e) {
    var nav = $("gedNav");
    if (nav.style.display === "flex") { if (e.key === "Escape" || (e.altKey && (e.key || "").toLowerCase() === "c")) { e.preventDefault(); cerrarNav(); } return; }
    if ($("pantallaExamen").hidden || !e.altKey) return;
    var k = (e.key || "").toLowerCase(), hecho = true;
    if (k === "n") irSiguiente(); else if (k === "p") irAnterior(); else if (k === "f") alternarMarca(); else if (k === "j") resaltar(); else if (k === "g") abrirNav(); else hecho = false;
    if (hecho) e.preventDefault();
  });
})();
</script>
"""


PANTALLA = ("            <li><strong>La pantalla, como la del examen oficial.</strong> Arriba verás el tiempo restante y el número de la pregunta. "
            "Si la pregunta trae un texto, una tabla o una gráfica, aparece a la izquierda y la pregunta a la derecha, cada lado con su barra para desplazarte. "
            "Tienes las mismas herramientas: <em>Resaltar</em> (selecciona texto y pulsa el botón), <em>Marcar para revisión</em>, el <em>Navegador</em> para saltar a cualquier pregunta, "
            "la calculadora y la hoja de fórmulas, y además un botón para agrandar el texto. Atajos: Alt+N siguiente, Alt+P anterior, Alt+F marcar, Alt+J resaltar, Alt+G navegador.</li>\n")


def _entre(s, ini, fin):
    a = s.index(ini)
    b = s.index(fin, a)
    return a, b


def aplicar(s, materia, lang="es"):
    """Devuelve el HTML del examen con el modo GED aplicado. Con lang="en", los textos de la interfaz salen en inglés
    (diccionario tools/examen_src/en/examen_ged.*.json)."""
    global EXAMEN, REVISION, JS, PANTALLA
    if lang == "en":
        import traduce
        dic = traduce.cargar("examen_ged.html")
        E, R, J = (traduce.traducir(x, dic) for x in (EXAMEN, REVISION, JS))
        P_ = traduce.traducir("<ul>" + PANTALLA + "</ul>", dic)[4:-5]
        E = E.replace('"Pregunta " + (i + 1) + " de "', '"Question " + (i + 1) + " of "')
        guard = (EXAMEN, REVISION, JS, PANTALLA)
        EXAMEN, REVISION, JS, PANTALLA = E, R, J, P_
        try:
            return aplicar(s, materia, "es")
        finally:
            EXAMEN, REVISION, JS, PANTALLA = guard
    a, b = _entre(s, "      <!-- ══════════ INTERFAZ DEL EXAMEN ══════════ -->", "      <!-- ══════════ PANEL DE REVISIÓN ══════════ -->")
    s = s[:a] + EXAMEN.replace("__MATERIA__", materia) + s[b:]
    a, b = _entre(s, "      <!-- ══════════ PANEL DE REVISIÓN ══════════ -->", "      <!-- ══════════ INFORME ══════════ -->")
    s = s[:a] + REVISION.replace("__MATERIA__", materia) + s[b:]
    s = s.replace("  </head>", CSS + "  </head>", 1)
    i = s.rindex("</body>")
    s = s[:i] + JS + s[i:]
    a = "            <li><strong>Informe al final.</strong>"
    if a in s:
        s = s.replace(a, PANTALLA + a, 1)
    s = s.replace('<link rel="icon"', '<link rel="stylesheet" href="/fonts/fonts.css" />\n    <link rel="icon"', 1)
    return s
