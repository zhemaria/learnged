/* LearnGED · Road to College · Reading to Write practice (English)
   José M. Fernández · CC BY-NC-SA 4.0
   Article → 7 questions (checked together, with explanations) → planned essay with an optional 90-minute
   clock and a saved draft → 1–6 guide and optional AI feedback with the student's own Groq key
   (the same key as the LearnGED extended response scorer: localStorage "ged_re_groq_clave"). */
(function () {
  "use strict";
  var R = window.RTW, art = 0, $ = function (id) { return document.getElementById(id); };
  function alm(k, v) { try { if (v === undefined) return localStorage.getItem(k); if (v === null) localStorage.removeItem(k); else localStorage.setItem(k, v); } catch (e) { return null; } }
  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  function baraja(l) { var c = l.slice(); for (var i = c.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), x = c[i]; c[i] = c[j]; c[j] = x; } return c; }
  var orden = [], listo = false;

  function elige(i) {
    guarda(); art = i; alm("learnged-rtw-art", String(i));
    document.querySelectorAll("[data-art]").forEach(function (b) { b.setAttribute("aria-pressed", String(+b.dataset.art === i)); });
    var a = R.arts[i];
    $("articulo").innerHTML = "<h3>" + esc(a.titulo) + "</h3>" + a.texto.map(function (p, k) { return '<p><span class="pn" aria-hidden="true">' + (k + 1) + "</span>" + esc(p) + "</p>"; }).join("");
    orden = a.preguntas.map(function (q) { return baraja([0, 1, 2, 3]); });
    $("preguntas").innerHTML = a.preguntas.map(function (q, k) {
      return '<fieldset class="preg" id="q' + k + '"><legend><span class="qn">' + String.fromCharCode(65 + k) + "</span> " + esc(q.p) + "</legend>" +
        orden[k].map(function (o) { return '<label class="opcion"><input type="radio" name="r' + k + '" value="' + o + '"><span>' + esc(q.o[o]) + "</span></label>"; }).join("") +
        '<p class="exp" id="x' + k + '" role="status"></p></fieldset>';
    }).join("");
    $("res-q").textContent = ""; $("btn-revisar").disabled = false;
    ["pl-idea", "pl-por", "pl-yo", "pl-ej", "ensayo"].forEach(function (id) { $(id).value = alm("learnged-rtw-" + a.id + "-" + id) || ""; });
    cuenta(); $("informe").hidden = true; $("ia-estado").textContent = ""; listo = true;
  }
  function guarda() {
    var a = R.arts[art]; if (!a || !listo) return;
    ["pl-idea", "pl-por", "pl-yo", "pl-ej", "ensayo"].forEach(function (id) { alm("learnged-rtw-" + a.id + "-" + id, $(id).value); });
    alm("learnged-rtw-auto", $("auto").value);
  }
  function cuenta() {
    var t = $("ensayo").value.trim(), w = t ? t.split(/\s+/).length : 0, p = t ? t.split(/\n\s*\n|\n/).filter(function (x) { return x.trim(); }).length : 0;
    $("contador").textContent = w + " words · " + p + " paragraph" + (p === 1 ? "" : "s") + (w && w < 250 ? " · A strong placement essay is usually 400 words or more." : "");
  }

  /* ---------- questions ---------- */
  $("btn-revisar").addEventListener("click", function () {
    var a = R.arts[art], ok = 0, falta = 0;
    a.preguntas.forEach(function (q, k) {
      var c = document.querySelector('input[name="r' + k + '"]:checked'), f = $("q" + k), x = $("x" + k);
      f.classList.remove("bien", "mal");
      if (!c) { falta++; x.textContent = "Not answered. "; x.className = "exp mal"; return; }
      var bien = c.value === "0"; if (bien) ok++;
      f.classList.add(bien ? "bien" : "mal"); x.className = "exp " + (bien ? "bien" : "mal");
      x.innerHTML = (bien ? "<strong>Correct.</strong> " : "<strong>Not this time.</strong> The answer is: “" + esc(q.o[0]) + ".” ") + esc(q.x);
    });
    $("res-q").textContent = ok + " of " + a.preguntas.length + " correct." + (falta ? " " + falta + " not answered." : "") + (ok >= 6 ? " Well done: now write the essay." : " Read the explanations, then reread the article before you write.");
  });

  /* ---------- 90-minute clock ---------- */
  var fin = null, tic = null;
  $("btn-reloj").addEventListener("click", function () {
    if (tic) { clearInterval(tic); tic = null; fin = null; $("reloj").textContent = ""; this.textContent = "⏱ Start the 90-minute clock"; return; }
    fin = Date.now() + 90 * 60000; this.textContent = "⏹ Stop the clock";
    tic = setInterval(function () { var s = Math.max(0, Math.round((fin - Date.now()) / 1000)); $("reloj").textContent = Math.floor(s / 60) + ":" + ("0" + s % 60).slice(-2) + " left";
      if (s === 900) $("reloj").textContent += " · 15 minutes left: start revising."; if (!s) { clearInterval(tic); tic = null; $("reloj").textContent = "Time is up. Finish your sentence and revise."; } }, 1000);
  });
  ["pl-idea", "pl-por", "pl-yo", "pl-ej", "ensayo", "auto"].forEach(function (id) { $(id).addEventListener("input", function () { guarda(); if (id === "ensayo") cuenta(); }); });
  $("auto").value = alm("learnged-rtw-auto") || "";

  /* ---------- AI feedback (Groq) ---------- */
  var CLAVE = "ged_re_groq_clave", MODELO = "ged_re_groq_modelo";
  if (!alm(CLAVE)) $("ia-clave").hidden = false;
  function puntaje(id) { var p = 100, t = (id.match(/(\d+(?:\.\d+)?)\s*b(?![a-z0-9])/) || [])[1]; if (t) p += Math.min(parseFloat(t), 250);
    [[/gpt-oss/, 70], [/kimi/, 70], [/deepseek/, 65], [/qwen/, 55], [/llama-?4/, 50], [/llama/, 25]].some(function (f) { if (f[0].test(id)) { p += f[1]; return true; } return false; });
    if (/mini|instant|lite|nano|tiny|small/.test(id)) p -= 45; if (/whisper|tts|guard|embed|speech|audio|playai|distil/.test(id)) p -= 1000; return p; }
  function modelo(clave) {
    var m = alm(MODELO); if (m && m !== "auto") return Promise.resolve(m);
    return fetch("https://api.groq.com/openai/v1/models", { headers: { Authorization: "Bearer " + clave } }).then(function (r) { return r.json().then(function (j) { if (!r.ok) throw new Error((j.error && j.error.message) || "Error " + r.status); return j; }); })
      .then(function (j) { var l = (j.data || []).filter(function (x) { return x.active !== false; }).map(function (x) { return x.id; }).sort(function (a, b) { return puntaje(b) - puntaje(a); }); if (!l.length) throw new Error("No models available."); return l[0]; });
  }
  $("btn-ia").addEventListener("click", function () {
    var clave = (alm(CLAVE) || $("clave").value.trim()), ensayo = $("ensayo").value.trim(), est = $("ia-estado"), btn = this;
    if (!clave) { $("ia-clave").hidden = false; est.textContent = "Paste your Groq key first."; $("clave").focus(); return; }
    if (ensayo.split(/\s+/).length < 120) { est.textContent = "Write at least 120 words before asking for feedback."; return; }
    if (!alm(CLAVE) && /^gsk_/.test(clave)) alm(CLAVE, clave);
    var a = R.arts[art], es = $("resumen-es").checked;
    var guia = R.guia.map(function (g) { return g[0] + ": " + g[1]; }).join("\n");
    var sistema = "You are an experienced community college English instructor who scores placement essays for adult students. Score the student's essay written in response to the article, using this holistic 1-6 guide:\n" + guia +
      "\nBe fair and encouraging, but honest. Judge only the essay. Answer ONLY with a JSON object with these keys: score (integer 1-6), summary (2-3 sentences in English), strengths (array of 2-3 short strings), improve (array of 3 short, concrete suggestions, each pointing to a part of the essay), example (one sentence from the essay rewritten better, as {\"before\": \"...\", \"after\": \"...\"})" + (es ? ", resumen_es (2-3 sentences in Spanish, using usted, explaining the score and the most important next step)" : "") + ".";
    var consulta = "ARTICLE: " + a.titulo + "\n\n" + a.texto.join("\n\n") + "\n\nPROMPT: " + R.prompt + "\n\nSTUDENT ESSAY:\n" + ensayo;
    btn.disabled = true; est.textContent = "Scoring… this can take up to a minute.";
    modelo(clave).then(function (m) {
      return fetch("https://api.groq.com/openai/v1/chat/completions", { method: "POST", headers: { "Content-Type": "application/json", Authorization: "Bearer " + clave },
        body: JSON.stringify({ model: m, temperature: 0.2, response_format: { type: "json_object" }, messages: [{ role: "system", content: sistema }, { role: "user", content: consulta }] }) })
        .then(function (r) { return r.json().then(function (j) { if (!r.ok) throw new Error((j.error && j.error.message) || "Error " + r.status); return j; }); });
    }).then(function (j) {
      var t = (((j.choices || [])[0] || {}).message || {}).content || "{}", d;
      try { d = JSON.parse(t); } catch (e) { d = JSON.parse((t.match(/\{[\s\S]*\}/) || ["{}"])[0]); }
      var h = '<p class="nota-ia"><span class="grande">' + esc(d.score) + '</span> / 6</p><p>' + esc(d.summary || "") + "</p>";
      if (d.strengths) h += "<h4>Strengths</h4><ul>" + d.strengths.map(function (s) { return "<li>" + esc(s) + "</li>"; }).join("") + "</ul>";
      if (d.improve) h += "<h4>To improve</h4><ul>" + d.improve.map(function (s) { return "<li>" + esc(s) + "</li>"; }).join("") + "</ul>";
      if (d.example && d.example.before) h += '<h4>One sentence, rewritten</h4><p class="antes">' + esc(d.example.before) + '</p><p class="despues">' + esc(d.example.after) + "</p>";
      if (d.resumen_es) h += '<h4 lang="es">Resumen en español</h4><p lang="es">' + esc(d.resumen_es) + "</p>";
      h += '<p class="fecha">AI feedback is a guide, not an official score. Compare it with your own reading of the scoring guide.</p>';
      $("informe").innerHTML = h; $("informe").hidden = false; est.textContent = "";
    }).catch(function (e) {
      var m = String(e.message || e);
      est.textContent = /invalid api key|401/i.test(m) ? "The key was not accepted. Check it in the extended response scorer." :
        /rate|limit|quota|TPM|RPM/i.test(m) ? "The free Groq quota was reached. Wait a minute and try again." : "Could not score the essay: " + m;
      if (/invalid api key|401/i.test(m)) { alm(CLAVE, null); $("ia-clave").hidden = false; }
    }).then(function () { btn.disabled = false; });
  });

  document.querySelectorAll("[data-art]").forEach(function (b) { b.addEventListener("click", function () { elige(+b.dataset.art); }); });
  var g = +(alm("learnged-rtw-art") || 0); elige(g >= 0 && g < R.arts.length ? g : 0);
})();
