/* LearnGED · Road to College · Writing practice in the style of ACCUPLACER (English)
   José M. Fernández · CC BY-NC-SA 4.0
   Each set: a passage with numbered underlined parts and 5 questions. Feedback as in LearnGED:
   first mistake → a hint and another try; second mistake → the explanation. */
(function () {
  "use strict";
  var S = window.WR, $ = function (id) { return document.getElementById(id); }, serie = 0, est = [];
  function alm(k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { return null; } }
  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  function baraja(l) { var c = l.slice(); for (var i = c.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), x = c[i]; c[i] = c[j]; c[j] = x; } return c; }
  function marcador() {
    var hechas = est.filter(function (e) { return e.fin; }), pri = est.filter(function (e) { return e.fin && e.ok && e.intentos === 1; }).length, seg = est.filter(function (e) { return e.fin && e.ok && e.intentos === 2; }).length;
    $("w-res").textContent = hechas.length ? (pri + seg) + " of " + est.length + " correct (" + pri + " on the first try)." + (hechas.length === est.length ? (pri + seg >= 4 ? " Well done. Try another set." : " Review the rules below, then try another set.") : "") : "";
  }
  function elige(i) {
    serie = i; alm("learnged-writing-serie", String(i));
    document.querySelectorAll("[data-serie]").forEach(function (b) { b.setAttribute("aria-pressed", String(+b.dataset.serie === i)); });
    var s = S[i];
    $("pasaje").innerHTML = "<h3>" + esc(s.titulo) + "</h3><p>" + s.html + "</p>";
    est = s.preguntas.map(function () { return { intentos: 0, fin: false, ok: false }; });
    $("w-preguntas").innerHTML = s.preguntas.map(function (q, k) {
      var ord = q.o[0] === "NO CHANGE" ? [0].concat(baraja([1, 2, 3])) : baraja([0, 1, 2, 3]);
      var nc = ord.indexOf(q.o.indexOf("NO CHANGE")); if (nc > 0) { var x = ord.splice(nc, 1)[0]; ord.unshift(x); }   /* NO CHANGE always first, as on the test */
      return '<div class="w-preg" id="w' + k + '"><p class="w-enun"><span class="qn">' + q.n + "</span> Choose the best version of underlined part " + q.n + ".</p><div class=\"w-ops\" role=\"group\" aria-label=\"Part " + q.n + "\">" +
        ord.map(function (o) { return '<button type="button" class="opcion" data-o="' + o + '">' + esc(q.o[o]) + "</button>"; }).join("") + '</div><p class="exp" id="wx' + k + '" role="status"></p></div>';
    }).join("");
    s.preguntas.forEach(function (q, k) {
      var cont = $("w" + k);
      cont.querySelectorAll("button").forEach(function (b) {
        b.addEventListener("focus", function () { var u = document.getElementById("s" + i + "-u" + q.n); document.querySelectorAll(".sub.act").forEach(function (z) { z.classList.remove("act"); }); if (u) u.classList.add("act"); });
        b.addEventListener("click", function () {
          var e = est[k]; if (e.fin || b.disabled) return; e.intentos++;
          var ok = b.dataset.o === "0", x = $("wx" + k);
          if (ok) { e.fin = true; e.ok = true; b.classList.add("correcta"); x.className = "exp bien"; x.innerHTML = "<strong>Correct.</strong> " + esc(q.x); cont.querySelectorAll("button").forEach(function (z) { z.disabled = true; }); }
          else if (e.intentos === 1) { b.classList.add("incorrecta"); b.disabled = true; x.className = "exp pista"; x.innerHTML = "<strong>Not yet.</strong> " + esc(q.h) + " <strong>Try again.</strong>"; }
          else { e.fin = true; b.classList.add("incorrecta"); cont.querySelectorAll("button").forEach(function (z) { z.disabled = true; if (z.dataset.o === "0") z.classList.add("correcta"); }); x.className = "exp mal"; x.innerHTML = "<strong>Here is why.</strong> " + esc(q.x); }
          marcador();
        });
      });
    });
    marcador();
  }
  document.querySelectorAll("[data-serie]").forEach(function (b) { b.addEventListener("click", function () { elige(+b.dataset.serie); }); });
  var g = +(alm("learnged-writing-serie") || 0); elige(g >= 0 && g < S.length ? g : 0);
})();
