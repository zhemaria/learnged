/* LearnGED · Piezas comunes de la rana, el ahorcado y las palabras revueltas:
   idioma (?lang=es|en), materia (?materia=), cabecera, sonido, texto grande, diálogos y utilidades.
   José M. Fernández · CC BY-NC-SA 4.0 */
(function () {
  "use strict";
  var q = {}; try { q = Object.fromEntries(new URLSearchParams(location.search)); } catch (e) {}
  var guardado = null; try { guardado = localStorage.getItem("learnged-lang"); } catch (e) {}
  var LANG = q.lang === "en" || q.lang === "es" ? q.lang :
    (guardado === "en" || guardado === "es" ? guardado : ((navigator.language || "en").toLowerCase().indexOf("es") === 0 ? "es" : "en"));
  var BANCOS = window.LEARNGED_BANCOS || {}, PAL = window.LEARNGED_PALABRAS || {};
  var MAT = PAL[q.materia] ? q.materia : "matematicas";
  var $ = function (id) { return document.getElementById(id); };

  var MARCA = {
    es: "GED® es una marca registrada del American Council on Education (ACE), administrada exclusivamente por GED Testing Service LLC bajo licencia. LearnGED no está afiliado a ACE ni a GED Testing Service.",
    en: "GED® is a registered trademark of the American Council on Education (ACE) and administered exclusively by GED Testing Service LLC under license. LearnGED is not affiliated with ACE or GED Testing Service."
  };
  var BASE = {
    es: { ayuda: "❓ Cómo se juega", grande: "A+ Texto más grande", son_si: "🔊 Sonido", son_no: "🔇 Sin sonido", curso: "← Curso", cerrar: "Cerrar", otro_idioma: "English" },
    en: { ayuda: "❓ How to play", grande: "A+ Larger text", son_si: "🔊 Sound", son_no: "🔇 Sound off", curso: "← Course", cerrar: "Close", otro_idioma: "Español" }
  };

  // Quita tildes (pero no la Ñ) y pasa a mayúsculas: así se compara sin castigar los acentos
  function base(s) {
    return String(s).toUpperCase().replace(/Ñ/g, "\u0001").normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/\u0001/g, "Ñ");
  }
  function barajar(a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)); var t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  function azar(a, b) { return a + Math.floor(Math.random() * (b - a + 1)); }
  function elegir(a) { return a[Math.floor(Math.random() * a.length)]; }

  // ── Sonidos (los mismos del rosco) ──
  var ctx = null, sonido = true;
  try { sonido = localStorage.getItem("learnged_sonido") !== "no"; } catch (e) {}
  function tono(f, d, tipo, vol) {
    if (!sonido) return;
    try {
      if (!ctx) ctx = new (window.AudioContext || window.webkitAudioContext)();
      if (ctx.state === "suspended") ctx.resume();
      var o = ctx.createOscillator(), g = ctx.createGain(), t = ctx.currentTime;
      o.connect(g); g.connect(ctx.destination); o.type = tipo || "sine"; o.frequency.setValueAtTime(f, t);
      g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(vol || 0.25, t + 0.01); g.gain.linearRampToValueAtTime(0, t + d);
      o.start(t); o.stop(t + d);
    } catch (e) {}
  }
  function serie(n, paso, d) { n.forEach(function (f, i) { setTimeout(function () { tono(f, d || 0.18); }, i * paso); }); }
  var SND = {
    acierto: function () { serie([523.25, 659.25, 783.99, 1046.5], 90, 0.14); },
    salto: function () { serie([392, 523.25, 783.99], 70, 0.12); },
    fallo: function () { tono(220, 0.45, "sawtooth", 0.15); },
    pista: function () { serie([440, 554.37], 140); },
    letra: function () { tono(880, 0.08, "triangle", 0.15); },
    exito: function () { serie([523.25, 659.25, 783.99, 1046.5, 1318.51], 140, 0.28); },
    fin: function () { serie([440, 523.25, 659.25], 190, 0.28); }
  };

  // ── Diálogos dentro de la página (nunca los del navegador) ──
  var volverFoco = null;
  function abrir(id) { volverFoco = document.activeElement; var d = $(id); d.classList.add("abierto"); var b = d.querySelector("button"); if (b) setTimeout(function () { b.focus(); }, 30); }
  function cerrar(d) { if (typeof d === "string") d = $(d); d.classList.remove("abierto"); if (volverFoco && volverFoco.focus) volverFoco.focus(); }

  // Prepara la cabecera común. T son los textos propios del juego; se mezclan con los básicos.
  function montar(T) {
    var t = Object.assign({}, BASE[LANG], T);
    document.documentElement.lang = LANG;
    document.querySelectorAll("[data-tx]").forEach(function (e) { if (typeof t[e.dataset.tx] === "string") e.textContent = t[e.dataset.tx]; });
    var B = BANCOS[MAT] || { nombre: { es: "Matemáticas", en: "Math" }, curso: { es: "/es/#bases", en: "/#foundation" } };
    var titulo = t.juego + (t.sin_materia ? "" : " · " + B.nombre[LANG]);
    $("titulo").textContent = titulo; document.title = titulo + " · LearnGED";
    if ($("ayudaCuerpo")) $("ayudaCuerpo").innerHTML = t.ayuda_html;
    $("lnkInicio").href = LANG === "en" ? "/" : "/es/";
    // Si se llegó desde un índice o una lección del sitio, «← Curso» vuelve allí; si no, al curso de la materia
    var curso = B.curso[LANG];
    try { var ref = new URL(document.referrer); if (ref.origin === location.origin && /\/(level|nivel)-\d\//.test(ref.pathname) && (ref.pathname.indexOf("/es/") === 0) === (LANG === "es")) curso = ref.pathname + ref.hash; } catch (e) {}
    $("lnkCurso").href = curso; $("lnkCurso").textContent = t.curso + ": " + B.nombre[LANG];
    var otro = $("lnkIdioma");
    if (otro) {
      var p = new URLSearchParams(location.search); p.set("lang", LANG === "en" ? "es" : "en"); if (!p.get("materia")) p.set("materia", MAT);
      otro.href = location.pathname + "?" + p.toString(); otro.textContent = t.otro_idioma; otro.lang = LANG === "en" ? "es" : "en";
      otro.addEventListener("click", function () { try { localStorage.setItem("learnged-lang", LANG === "en" ? "es" : "en"); } catch (e) {} });
    }
    $("pieMarca").textContent = MARCA[LANG];
    function rotulo() { $("btnSonido").textContent = sonido ? t.son_si : t.son_no; $("btnSonido").setAttribute("aria-pressed", sonido ? "true" : "false"); }
    $("btnSonido").onclick = function () { sonido = !sonido; try { localStorage.setItem("learnged_sonido", sonido ? "si" : "no"); } catch (e) {} rotulo(); };
    rotulo();
    var grande = false; try { grande = localStorage.getItem("learnged-big") === "1"; } catch (e) {}
    function ponGrande(g) { document.body.classList.toggle("grande", g); $("btnGrande").setAttribute("aria-pressed", g ? "true" : "false"); }
    ponGrande(grande);
    $("btnGrande").onclick = function () { var g = !document.body.classList.contains("grande"); ponGrande(g); try { localStorage.setItem("learnged-big", g ? "1" : "0"); } catch (e) {} };
    document.querySelectorAll(".dlg-fondo").forEach(function (d) {
      d.addEventListener("click", function (ev) { if (ev.target === d || ev.target.hasAttribute("data-cerrar")) cerrar(d); });
      d.addEventListener("keydown", function (ev) { if (ev.key === "Escape") cerrar(d); });
    });
    if ($("btnAyuda")) $("btnAyuda").onclick = function () { abrir("dlgAyuda"); };
    return t;
  }

  // Lista de palabras de la materia (con tildes) y sus definiciones
  function vocabulario() { return ((PAL[MAT] || PAL.matematicas)[LANG] || []).slice(); }

  window.LGJ = { q: q, LANG: LANG, MAT: MAT, $: $, base: base, barajar: barajar, azar: azar, elegir: elegir,
    SND: SND, abrir: abrir, cerrar: cerrar, montar: montar, vocabulario: vocabulario, BANCOS: BANCOS };
})();
