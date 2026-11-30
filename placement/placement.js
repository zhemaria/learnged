/* LearnGED · motor de las pruebas de ubicación («¿Por dónde empiezo?»)
   José M. Fernández · CC BY-NC-SA 4.0
   Traído de las pruebas de GEDparaHispanos (examen/placement_math y examen/placement_leng).

   Cada página define window.UBICACION = {
     modo: "escalera" | "continuo",
     materia: "Math" ...,
     bloques: { 1: fn, 2: fn, 3: fn, 4: fn }   // cada fn devuelve [{p, o:[correcta, d1, d2, d3], c?, texto?}]
     minutos: {1: 10, ...} (escalera) | 30 (continuo)
     paraAvanzar: 8              (escalera: aciertos para abrir el bloque siguiente)
     cortes: [0, 8, 15, 22]      (continuo: puntaje mínimo de cada nivel)
     niveles: {1: {desc, enfoque, enlace}, ...},
     pasos: fn(nivel, todo) → html extra para «Qué hacer ahora»
   }
   El idioma sale de <html lang>. Escalera: un bloque por nivel; con 8 de 10 se abre el siguiente.
   Continuo: las 30 preguntas en un solo bloque de 30 minutos y el nivel sale del total.
   Al acabarse el tiempo, cuentan las respuestas que haya en ese momento (no se puede seguir respondiendo). */
(function () {
  "use strict";
  var U = window.UBICACION;
  var ES = (document.documentElement.lang || "").indexOf("es") === 0;
  function T(en, es) { return ES ? es : en; }
  function $(id) { return document.getElementById(id); }
  function barajar(l) { var c = l.slice(); for (var i = c.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), x = c[i]; c[i] = c[j]; c[j] = x; } return c; }
  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  function anunciar(t) { var a = $("anuncio"); a.textContent = ""; setTimeout(function () { a.textContent = t; }, 50); }
  function reloj(s) { var m = Math.floor(s / 60), r = s % 60; return m + ":" + (r < 10 ? "0" : "") + r; }
  function usado(s) { var m = Math.floor(s / 60), r = s % 60; return m + " min " + (r < 10 ? "0" : "") + r + " s"; }
  var ESC = U.modo === "escalera";

  var nivel = 1, bloque = null, historial = [], actual = 0, segundos = 0, intervalo = null, enCurso = false, nombre = "";

  function mostrar(id) {
    ["p-inicio", "p-intro", "p-pregunta", "p-revision", "p-bloque", "p-resultados"].forEach(function (x) { $(x).hidden = x !== id; });
    window.scrollTo(0, 0);
  }

  /* ---------- confirmación dentro de la página (nunca el cuadro del navegador) ---------- */
  function confirmar(titulo, texto, si, no, accion) {
    var d = $("dlg"); $("dlg-t").textContent = titulo; $("dlg-x").textContent = texto;
    $("dlg-si").textContent = si; $("dlg-no").textContent = no;
    d.hidden = false; $("dlg-no").focus();
    function cierra() { d.hidden = true; $("dlg-si").onclick = $("dlg-no").onclick = null; }
    $("dlg-si").onclick = function () { cierra(); accion(); };
    $("dlg-no").onclick = function () { cierra(); $("btn-entregar").focus(); };
  }
  document.addEventListener("keydown", function (e) { if (e.key === "Escape" && !$("dlg").hidden) $("dlg-no").click(); });

  /* ---------- armar ---------- */
  function preparar(q, lvl) {
    var orden = barajar([0, 1, 2, 3].slice(0, q.o.length));
    return { p: q.p, c: q.c || "", texto: q.texto || null, nivel: lvl, opciones: orden.map(function (k) { return q.o[k]; }), correcta: orden.indexOf(0) };
  }
  function armar() {
    var lista = [];
    if (ESC) lista = U.bloques[nivel]().map(function (q) { return preparar(q, nivel); });
    else [1, 2, 3, 4].forEach(function (n) { U.bloques[n]().forEach(function (q) { lista.push(preparar(q, n)); }); });
    bloque = { preguntas: lista, resp: lista.map(function () { return null; }), marc: lista.map(function () { return false; }) };
  }
  function minutos() { return ESC ? U.minutos[nivel] : U.minutos; }

  /* ---------- pantallas ---------- */
  function intro() {
    var n = U.bloques[nivel]().length;
    $("t-intro").textContent = T("Level " + nivel + " block", "Bloque del Nivel " + nivel);
    var txt = T("This block has " + n + " questions and " + minutos() + " minutes. The clock starts when you press the button.",
                "Este bloque tiene " + n + " preguntas y " + minutos() + " minutos. El reloj empieza cuando pulse el botón.");
    if (U.introBloque) txt = U.introBloque(nivel, n, minutos()) ;
    if (nivel > 1) txt = T("Well done! You passed the Level " + (nivel - 1) + " block. ", "¡Muy bien! Aprobó el bloque del Nivel " + (nivel - 1) + ". ") + txt;
    $("intro-texto").textContent = txt;
    $("btn-bloque").textContent = T("Start the Level " + nivel + " block", "Empezar el bloque del Nivel " + nivel);
    mostrar("p-intro"); $("t-intro").focus();
  }
  function pinta() {
    var q = bloque.preguntas[actual], tot = bloque.preguntas.length;
    $("num").innerHTML = "<strong>" + T("Question ", "Pregunta ") + (actual + 1) + T(" of ", " de ") + tot + "</strong>";
    $("barra").style.width = (100 * (actual + 1) / tot) + "%";
    var lec = $("lectura");
    if (q.texto) { lec.hidden = false; lec.innerHTML = '<p class="rotulo">' + T("Read the text", "Lea el texto") + '</p><h2 id="lectura-t">' + q.texto.titulo + "</h2>" + q.texto.html; }
    else { lec.hidden = true; lec.innerHTML = ""; }
    $("zona").classList.toggle("con-texto", !!q.texto);
    $("tipo").textContent = q.texto ? T("About the text", "Sobre el texto") : (U.rotulo ? U.rotulo(q) : "");
    var c = $("cita"); c.hidden = !q.c; c.textContent = q.c || "";
    $("enunciado").innerHTML = q.p;
    var h = "";
    q.opciones.forEach(function (op, i) {
      var id = "op-" + actual + "-" + i;
      h += '<label class="opcion" for="' + id + '"><input type="radio" name="resp" id="' + id + '" value="' + i + '"' + (bloque.resp[actual] === i ? " checked" : "") + "><span>" + op + "</span></label>";
    });
    $("opciones").innerHTML = h;
    $("opciones").querySelectorAll("input").forEach(function (inp) { inp.addEventListener("change", function () { bloque.resp[actual] = +inp.value; }); });
    $("btn-ant").disabled = actual === 0;
    $("btn-sig").textContent = actual === tot - 1 ? T("Finish and review", "Terminar y revisar") : T("Next", "Siguiente");
    var m = $("btn-marcar"), mk = bloque.marc[actual];
    m.setAttribute("aria-pressed", String(mk));
    m.textContent = mk ? T("🚩 Flagged: remove the flag", "🚩 Marcada: quitar la marca") : T("🚩 Flag for review", "🚩 Marcar para revisar");
    var nm = bloque.marc.filter(Boolean).length;
    $("marcadas").textContent = nm ? nm + T(nm === 1 ? " flagged" : " flagged", nm === 1 ? " marcada" : " marcadas") : "";
  }
  function irA(i) { actual = i; mostrar("p-pregunta"); pinta(); $("num").focus(); }
  function revision() {
    var n = bloque.preguntas.length, sin = bloque.resp.filter(function (r) { return r === null; }).length, nm = bloque.marc.filter(Boolean).length;
    $("rev-resumen").textContent = T("You answered " + (n - sin) + " of " + n + " questions.", "Respondió " + (n - sin) + " de " + n + " preguntas.") +
      (sin ? T(" " + sin + " left.", " Le " + (sin === 1 ? "falta " : "faltan ") + sin + ".") : "") +
      (nm ? T(" " + nm + " flagged for review.", " " + nm + (nm === 1 ? " marcada" : " marcadas") + " para revisar.") : "");
    var h = "";
    bloque.preguntas.forEach(function (q, i) {
      var r = bloque.resp[i] !== null, mk = bloque.marc[i];
      var cl = mk ? "marc" : (r ? "resp" : ""), s = mk ? "🚩" : (r ? "✓" : "—");
      var lee = mk ? T("flagged", "marcada") : (r ? T("answered", "respondida") : T("not answered", "sin responder"));
      h += '<button type="button" class="' + cl + '" data-i="' + i + '" aria-label="' + T("Question ", "Pregunta ") + (i + 1) + ", " + lee + '">' + (i + 1) + '<span class="est" aria-hidden="true">' + s + "</span></button>";
    });
    $("rejilla").innerHTML = h;
    $("rejilla").querySelectorAll("button").forEach(function (b) { b.addEventListener("click", function () { irA(+b.dataset.i); }); });
    mostrar("p-revision"); $("t-rev").focus();
  }

  /* ---------- reloj ---------- */
  function arrancaReloj() {
    segundos = minutos() * 60;
    $("estado").hidden = false;
    $("chip-nivel").textContent = ESC ? T("Level " + nivel + " block", "Bloque del Nivel " + nivel) : U.materia;
    $("reloj").classList.remove("urgente"); $("reloj-t").textContent = reloj(segundos);
    clearInterval(intervalo);
    intervalo = setInterval(function () {
      segundos--;
      $("reloj-t").textContent = reloj(Math.max(segundos, 0));
      if (segundos === 300 && !ESC) { anunciar(T("5 minutes left.", "Quedan 5 minutos.")); $("reloj").classList.add("urgente"); }
      if (segundos === 120 && ESC) { anunciar(T("2 minutes left in this block.", "Quedan 2 minutos para terminar este bloque.")); $("reloj").classList.add("urgente"); }
      if (segundos === 60) anunciar(T("1 minute left.", "Queda 1 minuto."));
      if (segundos <= 0) cierra(true);
    }, 1000);
  }
  function paraReloj() { clearInterval(intervalo); $("reloj-t").textContent = T("Clock stopped", "Reloj detenido"); $("reloj").classList.remove("urgente"); }

  /* ---------- cierre ---------- */
  function cierra(porTiempo) {
    if (!enCurso) return;
    enCurso = false; $("dlg").hidden = true;
    var usados = minutos() * 60 - Math.max(segundos, 0);
    paraReloj();
    var ac = 0, porNivel = { 1: [0, 0], 2: [0, 0], 3: [0, 0], 4: [0, 0] };
    bloque.preguntas.forEach(function (q, i) { var ok = bloque.resp[i] === q.correcta; if (ok) ac++; porNivel[q.nivel][1]++; if (ok) porNivel[q.nivel][0]++; });
    if (!ESC) {
      historial = [{ total: ac, n: bloque.preguntas.length, usados: usados, porTiempo: porTiempo, porNivel: porNivel }];
      window.removeEventListener("beforeunload", salir);
      $("aviso-tiempo-final").hidden = !porTiempo;
      resultados(); return;
    }
    historial.push({ nivel: nivel, aciertos: ac, n: bloque.preguntas.length, usados: usados, porTiempo: porTiempo });
    var aprobo = ac >= U.paraAvanzar;
    if (porTiempo) anunciar(T("Time is up for this block.", "Se terminó el tiempo de este bloque."));
    $("aviso-tiempo").hidden = !porTiempo;
    $("t-bloque").textContent = T("Level " + nivel + " block: result", "Resultado del bloque del Nivel " + nivel);
    $("bloque-detalle").textContent = T("You got " + ac + " of " + bloque.preguntas.length + " right in " + usado(usados) + ".", "Acertó " + ac + " de " + bloque.preguntas.length + " preguntas en " + usado(usados) + ".");
    var sello = $("sello");
    if (aprobo && nivel < 4) {
      sello.className = "sello bien";
      $("bloque-grande").textContent = T("Passed! Level " + (nivel + 1) + " opens.", "¡Aprobado! Se abre el Nivel " + (nivel + 1) + ".");
      $("bloque-sig").textContent = T("The clock is stopped. You can rest before you go on; the next block starts when you decide.", "El reloj está detenido. Puede descansar antes de seguir; el bloque siguiente empieza cuando usted lo decida.");
      $("btn-cont").textContent = T("Go to the Level " + (nivel + 1) + " block", "Ir al bloque del Nivel " + (nivel + 1));
    } else if (aprobo) {
      sello.className = "sello bien";
      $("bloque-grande").textContent = T("You passed all four blocks!", "¡Aprobó los cuatro bloques!");
      $("bloque-sig").textContent = T("You finished the test. Let’s see your results.", "Completó la prueba. Veamos sus resultados.");
      $("btn-cont").textContent = T("See my results", "Ver mis resultados");
    } else {
      sello.className = "sello alto";
      $("bloque-grande").textContent = T("Here is your starting point: Level " + nivel + ".", "Aquí está su punto de partida: el Nivel " + nivel + ".");
      $("bloque-sig").textContent = T("You needed " + U.paraAvanzar + " right answers to open the next block. That is not a failure: it means Level " + nivel + " has things that will help you.",
        "Para abrir el bloque siguiente hacían falta " + U.paraAvanzar + " aciertos. Eso no es un fracaso: significa que el Nivel " + nivel + " tiene cosas que le van a servir.");
      $("btn-cont").textContent = T("See my results", "Ver mis resultados");
    }
    $("btn-cont").dataset.accion = (aprobo && nivel < 4) ? "sig" : "fin";
    if (!(aprobo && nivel < 4)) window.removeEventListener("beforeunload", salir);
    mostrar("p-bloque"); $("t-bloque").focus();
  }

  function nivelContinuo(total) { var n = 1; U.cortes.forEach(function (c, i) { if (total >= c) n = i + 1; }); return n; }

  function resultados() {
    var ubic, todo, filas = "";
    if (ESC) {
      var u = historial[historial.length - 1];
      todo = u.nivel === 4 && u.aciertos >= U.paraAvanzar; ubic = u.nivel;
      $("res-resumen").textContent = todo ? T("You passed all four blocks.", "Aprobó los cuatro bloques.") :
        (ubic === 1 ? T("You took the Level 1 block.", "Presentó el bloque del Nivel 1.") :
          T("You passed " + (ubic - 1) + (ubic - 1 === 1 ? " block" : " blocks") + " and stopped at Level " + ubic + ".", "Aprobó " + (ubic - 1) + (ubic - 1 === 1 ? " bloque" : " bloques") + " y se detuvo en el Nivel " + ubic + "."));
      [1, 2, 3, 4].forEach(function (n) {
        var h = historial.filter(function (x) { return x.nivel === n; })[0];
        if (!h) { filas += "<tr><td>" + T("Level ", "Nivel ") + n + "</td><td>—</td><td>—</td><td>" + T("Not taken", "No presentado") + "</td></tr>"; return; }
        filas += "<tr><td>" + T("Level ", "Nivel ") + n + "</td><td>" + h.aciertos + T(" of ", " de ") + h.n + "</td><td>" + usado(h.usados) + (h.porTiempo ? T(" (time ran out)", " (se acabó el tiempo)") : "") + "</td><td>" +
          (h.aciertos >= U.paraAvanzar ? T("Passed", "Aprobado") : T("Not passed", "No aprobado")) + "</td></tr>";
      });
      $("cab-tabla").innerHTML = "<tr><th scope='col'>" + T("Block", "Bloque") + "</th><th scope='col'>" + T("Correct", "Correctas") + "</th><th scope='col'>" + T("Time used", "Tiempo usado") + "</th><th scope='col'>" + T("Result", "Resultado") + "</th></tr>";
    } else {
      var h = historial[0]; ubic = nivelContinuo(h.total); todo = h.total >= U.cortes[3] + 4;
      $("res-resumen").textContent = T(h.total + " of " + h.n + " correct (" + Math.round(100 * h.total / h.n) + "%) in " + usado(h.usados) + ".", h.total + " de " + h.n + " correctas (" + Math.round(100 * h.total / h.n) + "%) en " + usado(h.usados) + ".");
      [1, 2, 3, 4].forEach(function (n) {
        var p = h.porNivel[n];
        filas += "<tr><td>" + T("Level ", "Nivel ") + n + "</td><td>" + p[0] + T(" of ", " de ") + p[1] + "</td><td>" + Math.round(100 * p[0] / p[1]) + "%</td></tr>";
      });
      $("cab-tabla").innerHTML = "<tr><th scope='col'>" + T("Questions of", "Preguntas del") + "</th><th scope='col'>" + T("Correct", "Correctas") + "</th><th scope='col'>%</th></tr>";
    }
    var fecha = new Date().toLocaleDateString(ES ? "es-US" : "en-US", { year: "numeric", month: "long", day: "numeric" });
    $("res-meta").textContent = (nombre ? nombre + " · " : "") + U.materia + " · " + T("Taken on ", "Prueba realizada el ") + fecha + ".";
    $("res-nivel").textContent = T("Level ", "Nivel ") + ubic;
    var N = U.niveles[ubic];
    $("res-desc").textContent = N.desc; $("res-enfoque").textContent = N.enfoque;
    var pasos = "<ul><li>" + T("Write down your level: <strong>Level " + ubic + "</strong>.", "Anote su nivel: <strong>Nivel " + ubic + "</strong>.") + "</li>" +
      "<li>" + T("Start here: ", "Empiece aquí: ") + '<a href="' + N.enlace + '">' + N.nombre + "</a>.</li>" + (U.pasos ? U.pasos(ubic, todo) : "") + "</ul>";
    $("res-pasos").innerHTML = pasos;
    $("res-tabla").innerHTML = filas;
    $("estado").hidden = true;
    mostrar("p-resultados"); $("t-res").focus();
  }
  function textoRes() {
    return ["LearnGED · " + document.title.split(" · ")[0], $("res-meta").textContent, T("Recommended starting point: ", "Punto de partida recomendado: ") + $("res-nivel").textContent, $("res-resumen").textContent,
      Array.prototype.map.call($("res-tabla").rows, function (r) { return Array.prototype.map.call(r.cells, function (c) { return c.textContent; }).join(" · "); }).join("\n")].join("\n");
  }
  function salir(e) { e.preventDefault(); e.returnValue = ""; }

  /* ---------- botones ---------- */
  $("btn-empezar").addEventListener("click", function () {
    nombre = $("nombre").value.trim(); nivel = 1; historial = [];
    window.addEventListener("beforeunload", salir);
    if (ESC) intro(); else { armar(); enCurso = true; arrancaReloj(); irA(0); }
  });
  $("btn-bloque").addEventListener("click", function () { armar(); enCurso = true; arrancaReloj(); irA(0); });
  $("btn-ant").addEventListener("click", function () { if (actual > 0) irA(actual - 1); });
  $("btn-sig").addEventListener("click", function () { if (actual < bloque.preguntas.length - 1) irA(actual + 1); else revision(); });
  $("btn-marcar").addEventListener("click", function () { bloque.marc[actual] = !bloque.marc[actual]; pinta(); });
  $("btn-rev").addEventListener("click", revision);
  $("btn-seguir").addEventListener("click", function () { var i = bloque.resp.indexOf(null); if (i < 0) i = bloque.marc.indexOf(true); irA(i < 0 ? 0 : i); });
  $("btn-entregar").addEventListener("click", function () {
    var sin = bloque.resp.filter(function (r) { return r === null; }).length, que = ESC ? T("this block", "este bloque") : T("the test", "la prueba");
    confirmar(ESC ? T("Hand in the block?", "¿Entregar el bloque?") : T("Hand in the test?", "¿Entregar la prueba?"),
      sin ? T("You still have " + sin + " unanswered " + (sin === 1 ? "question" : "questions") + " in " + que + ". Hand it in anyway?", "Le " + (sin === 1 ? "falta 1 pregunta" : "faltan " + sin + " preguntas") + " por responder en " + que + ". ¿Quiere entregar de todos modos?")
          : T("After you hand in " + que + ", you cannot change your answers.", "Después de entregar " + que + " no podrá cambiar sus respuestas."),
      T("Yes, hand it in", "Sí, entregar"), T("No, keep working", "No, seguir respondiendo"), function () { cierra(false); });
  });
  $("btn-cont").addEventListener("click", function () { if (this.dataset.accion === "sig") { nivel++; intro(); } else resultados(); });
  $("btn-imprimir").addEventListener("click", function () { window.print(); });
  $("btn-copiar").addEventListener("click", function () {
    var t = textoRes(), e = $("copia-estado");
    function manual() { var a = $("copia-manual"); a.hidden = false; a.value = t; a.focus(); a.select(); e.textContent = T("Select the text in the box and copy it (Ctrl+C or Cmd+C).", "Seleccione el texto del recuadro y cópielo (Ctrl+C o Cmd+C)."); }
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(t).then(function () { e.textContent = T("Results copied. You can paste them into an email or a document.", "Resultados copiados. Puede pegarlos en un correo o un documento."); }, manual);
    else manual();
  });
  window._ubicacion = { cierra: cierra, estado: function () { return { nivel: nivel, bloque: bloque, historial: historial }; } };  // para las pruebas automáticas
})();
