# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 2 · Lesson 8.3 · Level 2 final check.
The practice page of this lesson is the Level 2 final check: 32 questions (4 per topic), drawn at random on every try from the
quizzes of all the lessons (collected by running their builders; questions that depend on a story, a label, a schedule, or a
form shown in their lesson are left out by the MALO list). Run this builder again whenever a quiz changes.
GED facts (time, sections, passing score): GED Testing Service, ged.com, consulted November 2026.
Use: python3 tools/build_rla2_8_3.py
"""
import os, sys, importlib, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
import leng_es as LE
from leng_en import C

LN.level(2)
N = "8-3"
MALO = ["The Promotion", "The Blackout", "The Gift", "the story", "the fable", "the article", "the model", "In the model", "the email", "the memo", "the graph", "the paragraph",
        "Teresa", "Grace", "Mr. Novak", "Della", "Jim", "Rosa", "Ms. Ortiz", "Mrs. Lin", "Mario", "Linda", "the fire", "this text", "this lesson", "section", "the text",
        "Lakeside", "the garden", "the chart", "the table", "the sample", "the passage", "Albany",
        "CDC", "Great Chicago Fire", "buildings were destroyed", "one in three", "power come back", "new badge", "on Friday", "final project", "your recording"]


def bank():
    """Collect the quiz questions of every Level 2 lesson (English path)."""
    cap, orig = [], LE._quiz_original

    def capture(items):
        cap.extend(items)
        return orig(items)
    out = []
    for t in range(1, 9):
        for n in range(1, 4):
            if (t, n) == (8, 3):
                continue
            try:
                m = importlib.import_module(f"build_rla2_{t}_{n}")
            except ModuleNotFoundError:
                continue
            LN.level(2)
            cap.clear()
            before = C.quiz_html
            C.quiz_html = capture
            try:
                m.lesson()
            finally:
                C.quiz_html = before
            for q, ops, ok, hints, sol in cap:
                if any(x in q for x in MALO):
                    continue
                out.append({"t": t, "l": f"{t}-{n}", "q": q, "o": list(ops), "c": ok, "s": sol})
    LN.level(2)
    return out


def lesson():
    P = C.Practicas()
    topics = "".join(f'<li><strong>Topic {k}</strong> · {v} (<a href="lesson-{k}-1.html">start</a>)</li>' for k, v in LN.LEVELS[2][1].items() if k < 8)
    s1 = f"""<p>Congratulations: you have reached the end of Level 2. Look at how far you have come:</p>
<ol>{topics}</ol>
<p>You can now break long words into syllables and word parts, use context to find meanings, avoid false friends, use verbs and pronouns correctly, find the main idea and details, follow a story's plot, and write a complete paragraph with transitions. You can also read emails, memos, and graphs at work.</p>
{C.caja("tip", "Celebrate", "<p>You finished two levels. You went from sounds and words to complete paragraphs. Tell someone about it, and share your final project!</p>")}"""

    s2 = f"""<p>The <strong>final check</strong> is on the practice page of this lesson. It has <strong>32 questions</strong>, 4 from each topic, chosen at random from the quizzes of all the lessons. Every time you take it, the questions change.</p>
<ul>
<li>There is <strong>no time limit</strong>. Take your time and read each question twice.</li>
<li>Answer all the questions, then press <strong>Check</strong>. You will see your score for each topic.</li>
<li>For every wrong answer, you will get a <strong>link to the lesson</strong> to review.</li>
<li>The goal is <strong>80%</strong> (26 of 32). If you get less, review the lessons on your list and try again.</li>
</ul>
<p><a class="btn" href="practice-8-3.html">Go to the Level 2 final check ›</a></p>
{P("Check", "What is the goal on the final check?", ["80% (26 of 32)", "100%, or you fail", "50%"], 0, {1: "No one fails: you review and try again.", 2: "The goal is higher."}, "<strong>80%</strong>.")}"""

    s3 = f"""<p>Everything you are learning prepares you for the GED test. Here is what the <strong>Reasoning Through Language Arts</strong> (RLA) test looks like:</p>
{C.tabla("The GED Reasoning Through Language Arts test", ["", ""], [["Time", "150 minutes, in three sections, with a 10-minute break"],
        ["What it asks", "reading texts (stories, articles, documents), editing sentences, and writing an essay"], ["The essay (extended response)", "45 minutes to read two texts and explain which argument is better supported"],
        ["Passing score", "145 (on a scale from 100 to 200)"]])}
<p class="nota-fina">Source: GED Testing Service, ged.com, consulted November 2026.</p>
<p>Level 2 connected ideas: paragraphs, main ideas, plots, and real texts from work. Levels 3 and 4 will add longer texts, arguments, and the essay, step by step, until you are ready for the test.</p>
{P("Check", "How long is the GED RLA test?", ["150 minutes", "45 minutes", "3 days"], 0, {1: "That is only the essay part.", 2: "It is one test, on one day."}, "<strong>150 minutes</strong>, in three sections.")}"""

    s4 = f"""<p>After the final check:</p>
<ul>
<li>If you scored <strong>80% or more</strong>, you are ready for <a href="../level-3/"><strong>Level 3</strong></a>.</li>
<li>If you scored less, review the lessons on your list and take the check again. There is no limit.</li>
<li>Keep reading every day: news, emails, stories. Keep writing one paragraph a week.</li>
</ul>
{LN.puente('''<p>Si todavía le cuesta el inglés, recuerde que el GED también se puede presentar <strong>en español</strong>. LearnGED tiene el camino completo de Artes del lenguaje en español, de los Niveles 1 a 4: <a href="/es/artes-del-lenguaje/">Artes del lenguaje en español</a>. Puede estudiar en los dos idiomas a la vez: lo que aprende en uno le ayuda en el otro.</p>''')}"""

    sections = [("s1", "What you learned", s1), ("s2", "How the final check works", s2), ("s3", "The road to the GED", s3), ("s4", "What comes next", s4)]
    homework = [("Take the final check.", "Do it on the practice page. Write your score for each topic."), ("Review.", "Open the lessons on your review list and do their practice pages again."),
                ("Take it again.", "In a few days, take the final check again. Did your score go up?"), ("Keep reading.", "Read out loud ten minutes a day.")]
    quiz = [
        ("How many questions does the final check have?", ["32", "10", "100"], 0, {1: "That is a lesson quiz.", 2: "Fewer."}, "<strong>32</strong>, 4 per topic."),
        ("If you miss a question on the final check, you get…", ["a link to the lesson to review", "nothing", "a lower grade forever"], 0, {1: "You get help.", 2: "You can take it again."}, "A <strong>link to the lesson</strong>."),
        ("What is the passing score of each GED test?", ["145", "100", "200"], 0, {1: "That is the lowest score on the scale.", 2: "That is the highest score."}, "<strong>145</strong>."),
        ("How much time do you have for the GED essay?", ["45 minutes", "10 minutes", "150 minutes"], 0, {1: "That is the break.", 2: "That is the whole RLA test."}, "<strong>45 minutes</strong>."),
        ("What should you do every day to keep improving?", ["read something in English", "nothing until Level 3", "only take tests"], 0, {1: "Daily practice matters.", 2: "Reading is the best practice."}, "<strong>Read out loud</strong> every day."),
    ]
    rows_r = [
        ("Final check", "I took the final check and got 80% or more.", "I took it and got less than 80%.", "I haven't taken it yet (<a href=\"practice-8-3.html\">take it now</a>)."),
        ("Review", "I reviewed the lessons on my list.", "I reviewed some of them.", "I haven't reviewed yet."),
        ("Daily reading", "I read something in English every day.", "I read a few times a week.", "I don't read every day yet."),
    ]
    closing = "<p>This is the end of Level 2. Thank you for your work. Your next step is Level 3, where you will read longer texts, compare ideas, and write more than one paragraph.</p>"
    glossary = [("Final check", "A test of the whole level, to see what you know and what to review."), ("Extended response", "The essay on the GED RLA test."),
                ("Passing score", "The lowest score that passes the test: 145 on each GED test.")]
    connection = ("<p>This is the last lesson of Level 2. Look back at what you learned, then take the final check.</p>"
                  "<p><strong>What you need:</strong> about one hour, a quiet place, and your notebook to write your results.</p>")
    estd = LN.standards(["R.2.1", "L.1.9"], base=["W.2"])
    return C.pagina_leccion(N, LN.title(N), "Look back, check what you know, and look ahead.", ["Review", "Final check"],
                            ["<strong>Review</strong> the eight topics of Level 2.", "<strong>Take</strong> the Level 2 final check.",
                             "<strong>Know</strong> what the GED RLA test looks like.", "<strong>Plan</strong> your next step."],
                            estd, connection, sections, homework, quiz, rows_r, closing,
                            (None, 'Next: <a href="practice-8-3.html">Level 2 final check</a> · Then: <a href="../level-3/">Level 3</a>. <a href="./">All Level 2 lessons</a>'), glossary, P)


def practice():
    B = bank()
    topics = {str(k): v for k, v in LN.LEVELS[2][1].items()}
    titles = {k: v for k, v in LN.LESSONS[2].items()}
    cont = """<div id="evf" class="evaluacion">
<p>Answer the 32 questions and press <strong>Check</strong> at the end. The questions change every time.</p>
<ol id="evf-lista" class="evf-lista"></ol>
<p><button type="button" class="btn" id="evf-corregir">✅ Check</button> <button type="button" class="btn-sec" id="evf-otra">🔄 New final check</button> <button type="button" class="btn-sec" id="evf-imp" hidden>🖨️ Print or save as PDF</button></p>
<div id="evf-res" aria-live="polite"></div></div>"""
    js = (f"var EVB = {json.dumps(B, ensure_ascii=False)};\nvar EVT = {json.dumps(topics, ensure_ascii=False)};\nvar EVL = {json.dumps(titles, ensure_ascii=False)};\n" + r"""
(function () {
  var lista = document.getElementById("evf-lista"), res = document.getElementById("evf-res"), sel = [], cor = false;
  function baraja(a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), x = a[i]; a[i] = a[j]; a[j] = x; } return a; }
  function nueva() {
    sel = []; cor = false;
    for (var t = 1; t <= 8; t++) { var p = baraja(EVB.filter(function (q) { return q.t === t; })).slice(0, 4); sel = sel.concat(p); }
    lista.innerHTML = "";
    sel.forEach(function (q, i) {
      var orden = baraja(q.o.map(function (o, k) { return k; }));
      q._elegida = null;
      var li = document.createElement("li"); li.className = "evf-p";
      li.innerHTML = '<p class="evf-tema">Topic ' + q.t + '</p><p class="evf-q" id="evf-q' + i + '">' + q.q + '</p><div class="opciones" role="radiogroup" aria-labelledby="evf-q' + i + '">' +
        orden.map(function (k) { return '<button type="button" class="opcion" role="radio" aria-checked="false" data-k="' + k + '">' + q.o[k] + '</button>'; }).join("") + '</div><div class="evf-fb"></div>';
      li.querySelectorAll(".opcion").forEach(function (b) {
        b.addEventListener("click", function () { if (cor) return; li.querySelectorAll(".opcion").forEach(function (x) { x.classList.remove("elegida"); x.setAttribute("aria-checked", "false"); });
          b.classList.add("elegida"); b.setAttribute("aria-checked", "true"); q._elegida = +b.getAttribute("data-k"); li.classList.remove("evf-falta"); });
      });
      lista.appendChild(li);
    });
    res.innerHTML = ""; document.getElementById("evf-imp").hidden = true; document.getElementById("evf-corregir").disabled = false;
  }
  function corregir() {
    var faltan = sel.filter(function (q) { return q._elegida === null; }).length;
    if (faltan && !cor) {
      lista.querySelectorAll(".evf-p").forEach(function (li, i) { li.classList.toggle("evf-falta", sel[i]._elegida === null); });
      res.innerHTML = '<p class="fb pista">' + faltan + ' question' + (faltan > 1 ? 's are' : ' is') + ' not answered yet (marked in yellow).</p>'; return;
    }
    cor = true; document.getElementById("evf-corregir").disabled = true;
    var porTema = {}, total = 0, malas = [];
    sel.forEach(function (q, i) {
      var li = lista.children[i], bien = q._elegida === q.c;
      porTema[q.t] = porTema[q.t] || [0, 0]; porTema[q.t][1]++; if (bien) { porTema[q.t][0]++; total++; } else malas.push(q);
      li.classList.add(bien ? "evf-bien" : "evf-mal");
      li.querySelectorAll(".opcion").forEach(function (b) { var k = +b.getAttribute("data-k"); if (k === q.c) b.classList.add("correcta"); else if (k === q._elegida) b.classList.add("incorrecta"); b.disabled = true; });
      li.querySelector(".evf-fb").innerHTML = (bien ? "✅ " : "❌ ") + q.s + (bien ? "" : ' <a href="lesson-' + q.l + '.html">Review Lesson ' + q.l.replace("-", ".") + '</a>');
    });
    var pct = Math.round(total / sel.length * 100), filas = "";
    for (var t = 1; t <= 8; t++) { var p = porTema[t] || [0, 0];
      filas += '<tr><th scope="row">Topic ' + t + ' · ' + EVT[t] + '</th><td>' + p[0] + ' of ' + p[1] + '</td><td>' + (p[1] && p[0] / p[1] >= 0.75 ? "✅ Got it" : "📚 Review") + '</td></tr>'; }
    var rep = {}; malas.forEach(function (q) { rep[q.l] = 1; });
    var links = Object.keys(rep).sort(function (a, b) { var x = a.split("-"), y = b.split("-"); return x[0] - y[0] || x[1] - y[1]; })
      .map(function (l) { return '<li><a href="lesson-' + l + '.html">Lesson ' + l.replace("-", ".") + ' · ' + (EVL[l] || "") + '</a></li>'; }).join("");
    res.innerHTML = '<div class="evf-resumen"><p class="evf-total">' + total + ' of ' + sel.length + ' (' + pct + '%)</p><p>' +
      (pct >= 80 ? "🎉 <strong>You have mastered Level 2!</strong> You are ready for Level 3." : "You are on the right track. Review the topics marked below and take the check again: the goal is 80% (26 questions).") +
      '</p><table class="tabla-ej"><caption>Results by topic</caption><thead><tr><th scope="col">Topic</th><th scope="col">Correct</th><th scope="col">Status</th></tr></thead><tbody>' + filas + '</tbody></table>' +
      (links ? '<p><strong>Lessons to review:</strong></p><ul>' + links + '</ul>' : '') + '</div>';
    document.getElementById("evf-imp").hidden = false; res.scrollIntoView({ behavior: "smooth", block: "start" });
  }
  document.getElementById("evf-corregir").addEventListener("click", corregir);
  document.getElementById("evf-otra").addEventListener("click", function () { nueva(); window.scrollTo({ top: lista.getBoundingClientRect().top + window.scrollY - 90 }); });
  document.getElementById("evf-imp").addEventListener("click", function () { window.print(); });
  nueva();
})();
""")
    mods = [("final-check", "Level 2 final check", cont)]
    return C.pagina_practica(N, "Level 2 final check", f"32 questions · 4 from each topic · drawn from {len(B)} · goal: 80%", mods, js)


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
