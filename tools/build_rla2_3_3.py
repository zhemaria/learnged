# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 2 · Lesson 3.3 · Present, past, and future.
Use: python3 tools/build_rla2_3_3.py
"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C

LN.level(2)
N = "3-3"

# sentence, right, wrong options, tense
TIME = [("Every morning, I ___ the bus at 7.", "take", ["took", "will take"], "present (habit)"), ("Right now, she ___ dinner.", "is cooking", ["cooks", "cooked"], "present continuous (now)"),
        ("Yesterday, we ___ the rent.", "paid", ["pay", "will pay"], "past"), ("Tomorrow, I ___ you after work.", "will call", ["called", "call"], "future"),
        ("Next year, they ___ to Texas.", "are going to move", ["moved", "move"], "future (plan)"), ("Last week, he ___ sick.", "was", ["is", "will be"], "past"),
        ("Look! The baby ___.", "is sleeping", ["sleeps", "slept"], "present continuous (now)"), ("She usually ___ at night.", "works", ["worked", "working"], "present (habit)"),
        ("In 2015, my family ___ to Chicago.", "came", ["comes", "will come"], "past"), ("Don't worry. I ___ you with the boxes.", "will help", ["helped", "helps"], "future"),
        ("Two days ago, the store ___ early.", "closed", ["closes", "will close"], "past"), ("We ___ soccer every Sunday.", "play", ["playing", "played"], "present (habit)")]


def lesson():
    P = C.Practicas()
    s1 = f"""<p>Verbs tell you <strong>when</strong> something happens. Here are the four forms you will use the most:</p>
{C.tabla("Present, past, and future", ["Form", "Use it for…", "Example", "Time words"], [
        ["<strong>Simple present</strong>", "habits and facts", "I <strong>work</strong> on Saturdays. Water <strong>boils</strong> at 212°F.", "every day, usually, always, never"],
        ["<strong>Present continuous</strong> (am/is/are + -ing)", "right now", "She <strong>is cooking</strong> dinner.", "now, right now, look!, today"],
        ["<strong>Simple past</strong>", "finished actions", "We <strong>paid</strong> the rent.", "yesterday, last week, ago, in 2015"],
        ["<strong>Future</strong> (will / going to)", "later", "I <strong>will call</strong> you. They <strong>are going to</strong> move.", "tomorrow, next week, soon, later"]])}
{P("Check", "Choose: <em>Right now, the kids ___ TV.</em>", ["are watching", "watched", "watch"], 0, {1: "Right now = present continuous.", 2: "That is for habits."}, "<strong>are watching</strong>.")}"""

    s2 = f"""<p>There are two common ways to talk about the future:</p>
<ul><li><strong>will</strong> + verb: decisions you make now, promises, predictions: <em>I'll help you. It will rain tomorrow.</em></li>
<li><strong>be going to</strong> + verb: plans you already made: <em>We're going to visit my mother on Sunday.</em></li></ul>
<p>After <em>will</em>, the verb has no -s and no -ed: <em>She will <strong>work</strong></em> (not <em>will works</em>).</p>
{LN.puente('''<p>Tres costumbres del español que en inglés cambian:</p>
<ul>
<li>En español usamos el presente para el futuro: «Mañana <em>voy</em> al médico». En inglés diga <em>Tomorrow I'm <strong>going to</strong> go to the doctor</em> o <em>I <strong>will</strong> go</em>.</li>
<li>La edad, el hambre, el frío y la sed van con <strong>be</strong>, no con <em>have</em>: <em>I <strong>am</strong> 30 years old, I <strong>am</strong> hungry, I <strong>am</strong> cold</em> (no «I have 30 years»).</li>
<li>Para lo que está pasando ahora use <strong>-ing</strong>: «¿Qué haces?» es <em>What <strong>are</strong> you <strong>doing</strong>?</em>, no <em>What do you do?</em> (que pregunta por su trabajo).</li>
</ul>''')}
{P("Check", "Which is correct?", ["I am 35 years old.", "I have 35 years."], 0, {}, "<strong>I am 35 years old.</strong> Age goes with be.")}"""

    s3 = f"""<p>In a paragraph, keep the verbs in the <strong>same time</strong> unless the time really changes. Jumping from past to present without a reason confuses the reader, and the GED test checks it.</p>
<p class="oracion-ej" style="background:#fff8e1">Last summer, we <strong>drove</strong> to Michigan. We <strong>stay</strong> at a small hotel, and the kids <strong>swim</strong> in the lake every day.</p>
<p class="oracion-ej" style="background:#e8f5e9">Last summer, we <strong>drove</strong> to Michigan. We <strong>stayed</strong> at a small hotel, and the kids <strong>swam</strong> in the lake every day.</p>
{C.caja("tip", "Time words are signals", "<p>When the time changes, there is usually a time word that tells you: <em>Last year I worked at a hotel. <strong>Now</strong> I work at a hospital. <strong>Next year</strong> I'm going to study nursing.</em> Here the verbs change, and that is correct.</p>")}
{P("Check", "Which verb fits? <em>Last night, I cooked dinner, and then I ___ the dishes.</em>", ["washed", "wash", "will wash"], 0, {1: "The paragraph is in the past.", 2: "The paragraph is in the past."}, "<strong>washed</strong>: keep the past.")}"""

    s4 = f"""<p>Read about Rosa. The verbs change time three times, and that is correct, because the time words change. Find the time words and the verbs.</p>
<div class="texto-lectura"><p>Ten years ago, Rosa <strong>worked</strong> in a factory. She <strong>didn't like</strong> the job, and she <strong>wanted</strong> to learn English. Today, she <strong>works</strong> at a clinic, and right now she <strong>is studying</strong> for the GED. Next year, she <strong>is going to start</strong> a nursing program. “I <strong>will</strong> never <strong>stop</strong> learning,” she says.</p></div>
<p class="nota-fina">Rosa is a character created for this lesson.</p>
<details class="transc"><summary>Show the answer</summary><p><strong>Past</strong> (ten years ago): worked, didn't like, wanted. <strong>Present</strong> (today, right now): works, is studying, says. <strong>Future</strong> (next year): is going to start, will never stop.</p></details>"""

    sections = [("s1", "Four verb forms", s1), ("s2", "Talking about the future", s2), ("s3", "Keep the same time", s3), ("s4", "Read about Rosa", s4)]
    homework = [("Three times.", "Write three sentences about yourself: one about the past, one about now, one about the future."),
                ("Plans.", "Write three plans with going to and three promises with will."),
                ("Fix it.", "Fix the verbs: <em>Yesterday I go to the store and buy milk. Then I come home.</em>"),
                ("Your story.", "Write a short paragraph like Rosa's: ten years ago, today, next year.")]
    quiz = [
        ("Which form do you use for habits?", ["simple present", "simple past", "future"], 0, {1: "That is for finished actions.", 2: "That is for later."}, "<strong>Simple present</strong>: I work on Saturdays."),
        ("Choose: <em>Yesterday, I ___ my mother.</em>", ["called", "call", "will call"], 0, {1: "Yesterday = past.", 2: "Yesterday = past."}, "<strong>called</strong>."),
        ("Choose: <em>Tomorrow, we ___ the kitchen.</em>", ["will paint", "painted", "paints"], 0, {1: "Tomorrow = future.", 2: "Tomorrow = future."}, "<strong>will paint</strong>."),
        ("Choose: <em>Look! It ___.</em>", ["is snowing", "snowed", "snows"], 0, {1: "Look! = right now.", 2: "That is for habits."}, "<strong>is snowing</strong>."),
        ("Which is correct?", ["She will work tomorrow.", "She will works tomorrow."], 0, {}, "<strong>She will work</strong>: no -s after will."),
        ("Which is correct?", ["I am hungry.", "I have hungry."], 0, {}, "<strong>I am hungry.</strong>"),
        ("“What are you doing?” asks about…", ["what you are doing right now", "your job"], 0, {}, "<strong>Right now</strong>. “What do you do?” asks about your job."),
        ("Which time word goes with the past?", ["ago", "tomorrow", "now"], 0, {1: "Future.", 2: "Present."}, "<strong>ago</strong>: two days ago."),
        ("<em>Last summer, we drove to Michigan and stay at a hotel.</em> What is wrong?", ["stay should be stayed", "drove should be drive"], 0, {}, "Keep the past: <strong>stayed</strong>."),
        ("You already decided to move. You say…", ["We're going to move in June.", "We moved in June next year."], 0, {}, "A plan: <strong>going to</strong>."),
    ]
    rows_r = [
        ("Four forms", "I use simple present, present continuous, past, and future correctly.", "I mix up simple present and present continuous.", "I am not sure (<a href=\"#s1\">review section 1</a>)."),
        ("Future", "I use will and going to.", "I use the present for the future sometimes.", "I don't use the future yet (<a href=\"#s2\">review section 2</a>)."),
        ("Consistency", "I keep the same time in a paragraph unless the time changes.", "I jump between times sometimes.", "My verbs change a lot (<a href=\"#s3\">review section 3</a>)."),
    ]
    closing = "<p>You finished Topic 3: agreement, the past, and the future. In Topic 4 you will study <strong>pronouns</strong> (I or me? he or him?) and the most confused words in English: their, there, they're, and more.</p>"
    glossary = [("Tense", "The form of a verb that shows when: present, past, future."), ("Present continuous", "am/is/are + -ing, for actions happening now."),
                ("Future", "will or going to + verb, for later."), ("Consistent", "Staying the same: keeping the verbs in the same time.")]
    connection = ("<p>You know the present and the past. Today you will put them together with the future, and learn to keep the time consistent.</p><p><strong>What you need:</strong> your notebook.</p>")
    estd = LN.standards(["L.1.2", "L.1.4"])
    return C.pagina_leccion(N, LN.title(N), "Yesterday, today, tomorrow: the verb tells you when.", ["Language", "Verbs"],
                            ["<strong>Use</strong> simple present, present continuous, past, and future.", "<strong>Talk</strong> about the future with will and going to.",
                             "<strong>Keep</strong> the same time in a paragraph.", "<strong>Use</strong> time words as signals."],
                            estd, connection, sections, homework, quiz, rows_r, closing,
                            (None, 'Next: Topic 4 · Pronouns and confusing words (coming soon). <a href="./">All Level 2 lessons</a>'), glossary, P)


# ---------------------------------------------------------------- practice
def bank_time():
    return [{"enun": f"Choose: <em>{s}</em>", "ops": [ok] + w, "ok": 0, "pista": "Look for the time word: every, now, yesterday, ago, tomorrow, next.",
             "exp": s.replace("___", f"<strong>{ok}</strong>") + f" ({k})"} for s, ok, w, k in TIME]


def bank_kind():
    labels = ["past", "present", "future"]
    items = [("I paid the bill.", 0), ("She works at night.", 1), ("We will call you.", 2), ("They are going to move.", 2), ("He is sleeping.", 1), ("I didn't go.", 0),
             ("Do you like rice?", 1), ("Did you like the movie?", 0), ("It will rain later.", 2), ("My kids go to school here.", 1)]
    return [{"enun": f"When does it happen? <em>{s}</em>", "ops": labels, "ok": k, "enOrden": True, "pista": "Look at the verb: -ed, did, will, going to, -ing…", "exp": f"<strong>{labels[k].capitalize()}</strong>."} for s, k in items]


def bank_fix():
    items = [("Yesterday I go to the store.", "Yesterday I went to the store."), ("I have 40 years.", "I am 40 years old."), ("Tomorrow she will works late.", "Tomorrow she will work late."),
             ("Last year we live in Ohio.", "Last year we lived in Ohio."), ("Look! The bus come.", "Look! The bus is coming."), ("I have cold. Close the window, please.", "I am cold. Close the window, please."),
             ("Next week I visit my mother, I already have the tickets.", "Next week I'm going to visit my mother. I already have the tickets.")]
    return [{"enun": f"Which is correct?", "ops": [ok, bad], "ok": 0, "exp": f"<strong>{ok}</strong>"} for bad, ok in items]


def practice():
    mods = [
        ("time", "Choose the right time", C.om("m1", "Time words are signals.")),
        ("when", "Past, present, or future?", C.om("m2", "Look at the verb.")),
        ("fix", "Fix the verb", C.om("m3", "Common mistakes.")),
    ]
    js = (C.js_datos("TI", bank_time()) + C.js_datos("KI", bank_kind()) + C.js_datos("FX", bank_fix()) +
          'creaBanco("m1", TI);\ncreaBanco("m2", KI);\ncreaBanco("m3", FX);\n')
    return C.pagina_practica(N, LN.title(N), "Three activities · the exercises change every time · two tries on each one", mods, js)


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
