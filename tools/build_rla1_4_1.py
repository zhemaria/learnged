# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 1 · Lesson 4.1 · What is a sentence? Subject and verb.
Use: python3 tools/build_rla1_4_1.py
"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C

LN.level(1)
N = "4-1"

# subject, verb part (predicate)
SENT = [("My sister", "works at a bank."), ("The bus", "is late."), ("We", "live on Pine Street."), ("Carlos", "fixes cars."), ("The baby", "sleeps a lot."),
        ("I", "need a new job."), ("The store", "opens at nine."), ("My boss", "called me."), ("They", "play soccer on Sunday."), ("The rent", "is due on Friday."),
        ("Ana and Luis", "have two kids."), ("The nurse", "checked my blood pressure."), ("You", "can sign here."), ("It", "is cold today.")]
FRAGS = [("At the store.", "who? what happens?"), ("My friend from work.", "what does the friend do?"), ("Went to the clinic.", "who went?"),
         ("Because I was sick.", "it needs another part: what happened?"), ("The big red truck.", "what does the truck do?"), ("Is very hot today.", "what is hot? (It is…)"),
         ("After dinner.", "who? what happens?"), ("Need a ride.", "who needs a ride?"), ("Every Monday morning.", "who does what?"), ("Running to the bus.", "who is running?")]


def mark(s, p):
    return f'<p class="oracion-ej"><span class="suj">{s}</span> <span class="pred">{p}</span></p>'


def lesson():
    P = C.Practicas()
    s1 = f"""<p>A <strong>sentence</strong> is a group of words that tells a <strong>complete thought</strong>. It makes sense by itself. A complete sentence answers two questions:</p>
<ol>
<li><strong>Who or what</strong> is it about? This part is the <strong>subject</strong>.</li>
<li><strong>What does</strong> the subject do, or what <strong>is</strong> it? This part has the <strong>verb</strong>.</li>
</ol>
<p>In these examples, the subject has a straight line under it, and the verb part has a wavy line:</p>
{mark("My sister", "works at a bank.")}
{mark("The bus", "is late.")}
{mark("We", "live on Pine Street.")}
<p class="nota-fina">Straight line: the subject (who or what). Wavy line: what the subject does or is.</p>
{C.caja("tip", "Ask the two questions", "<p>To check a sentence, ask: <strong>Who or what?</strong> and <strong>Does what?</strong> “My sister works at a bank.” Who? <em>My sister</em>. Does what? <em>works at a bank</em>. Both answers are there, so it is a complete sentence.</p>")}
{P("Check", "In <em>The store opens at nine.</em>, what is the subject?", ["The store", "opens", "at nine"], 0,
   {1: "opens is the verb: what the store does.", 2: "at nine tells when."}, "<strong>The store</strong>: it tells what the sentence is about.")}"""

    vrows = [[w, f"<em>{ex}</em>"] for w, ex in [("Action verbs: something you do", "work, eat, drive, call, pay, read, go"),
                                                  ("Being verbs: what something is or how it is", "am, is, are, was, were"),
                                                  ("Helping verbs: they go with another verb", "can, will, do, does, have, has + another verb")]]
    s2 = f"""<p>The <strong>verb</strong> is the heart of the sentence. Without a verb, there is no sentence. There are three kinds:</p>
{C.tabla("Kinds of verbs", ["Kind", "Examples"], vrows)}
<p>A quick test: put <em>I</em>, <em>you</em>, or <em>they</em> in front of the word. If it makes sense, it is probably a verb: <em>I work, they pay, you can</em>. Not verbs: <em>I table, they green</em>.</p>
{LN.puente('''<p>En español podemos omitir el sujeto porque el verbo lo dice todo: «Trabajo en un banco», «Está lloviendo», «Es tarde». En inglés <strong>el sujeto es obligatorio</strong>, aunque sea una palabrita:</p>
<ul>
<li>«Trabajo en un banco» → <em><strong>I</strong> work at a bank</em> (no <em>Work at a bank</em>).</li>
<li>«Está lloviendo» → <em><strong>It</strong> is raining</em> (no <em>Is raining</em>).</li>
<li>«Es tarde» → <em><strong>It</strong> is late</em>.</li>
<li>«Hay un problema» → <em><strong>There</strong> is a problem</em>.</li>
</ul>
<p>Es uno de los errores más frecuentes de los hispanohablantes al escribir en inglés, y el examen GED lo busca. Antes de entregar, pregúntese en cada oración: ¿dónde está el <em>who or what</em>?</p>''')}
{P("Check", "Which word is the <strong>verb</strong>? <em>Carlos fixes cars.</em>", ["fixes", "Carlos", "cars"], 0,
   {1: "Carlos is the subject: who.", 2: "cars is what he fixes, not the action."}, "<strong>fixes</strong>: it is what Carlos does.")}"""

    frs = "".join(f'<li><span class="frase-lect">{f}</span> <span class="nota-fina">Missing: {why}</span></li>' for f, why in FRAGS[:5])
    s3 = f"""<p>A group of words that starts with a capital letter and ends with a period, but is <strong>not</strong> a complete thought, is called a <strong>fragment</strong>. A fragment is missing the subject, the verb, or a part that finishes the idea.</p>
<ul class="lista-limpia">{frs}</ul>
<h3>How to fix a fragment</h3>
{C.ejemplo("Fix: <em>Went to the clinic.</em>", [("1", "Ask: Who or what? There is no answer. The subject is missing."), ("2", "Add a subject: <strong>I went to the clinic.</strong>")])}
{C.ejemplo("Fix: <em>The big red truck.</em>", [("1", "Ask: Does what? There is no answer. The verb is missing."), ("2", "Add a verb part: <strong>The big red truck is parked outside.</strong>")])}
{C.ejemplo("Fix: <em>Because I was sick.</em>", [("1", "It has a subject (I) and a verb (was), but the idea is not finished: because… what?"),
                                                  ("2", "Add the rest: <strong>I stayed home because I was sick.</strong>")])}
{P("Check", "Which one is a <strong>complete sentence</strong>?", ["Need a ride.", "I need a ride.", "A ride to work."], 1,
   {0: "Who needs a ride? The subject is missing.", 2: "There is no verb."}, "<strong>I need a ride.</strong> It has a subject (I) and a verb (need).")}"""

    s4 = f"""<p>Writing your own sentences is the best practice. Use the pattern <strong>who + does what</strong>. Write five sentences about your day in your notebook. Here are some starts:</p>
<ul>
<li><em>I work…</em> / <em>I go…</em> / <em>I need…</em></li>
<li><em>My family…</em> / <em>My kids…</em> / <em>My boss…</em></li>
<li><em>The bus…</em> / <em>The store…</em> / <em>It is…</em></li>
</ul>
<p>Then check each one: draw a straight line under the subject and a wavy line under the verb part. If you can't find one of them, fix it.</p>
<details class="transc"><summary>See five example sentences</summary>
{mark("I", "take the bus at seven.")}{mark("My kids", "go to Lincoln School.")}{mark("The store", "closes at ten.")}{mark("It", "is my day off.")}{mark("My mom", "lives with us.")}</details>"""

    sections = [("s1", "What is a sentence?", s1), ("s2", "The verb: the heart of the sentence", s2), ("s3", "Fragments: not a complete sentence", s3), ("s4", "Write your own sentences", s4)]
    homework = [("Five sentences.", "Write five sentences about your week. Mark the subject (straight line) and the verb part (wavy line)."),
                ("Fix the fragments.", "Turn these into complete sentences: <em>At the bank. / Called my doctor. / Because it was late.</em>"),
                ("Find the verb.", "Take a short text (a flyer, a message). Circle five verbs."),
                ("It and there.", "Write two sentences that start with <em>It is…</em> and two with <em>There is…</em>")]
    quiz = [
        ("A complete sentence has…", ["a subject and a verb, and tells a complete thought", "at least ten words", "only a verb"], 0,
         {1: "Short sentences can be complete: I work.", 2: "It needs a subject too."}, "A <strong>subject</strong>, a <strong>verb</strong>, and a <strong>complete thought</strong>."),
        ("What is the subject? <em>The nurse checked my blood pressure.</em>", ["The nurse", "checked", "my blood pressure"], 0,
         {1: "checked is the verb.", 2: "That is what she checked."}, "<strong>The nurse</strong>."),
        ("What is the verb? <em>We live on Pine Street.</em>", ["live", "We", "Pine Street"], 0, {1: "We is the subject.", 2: "That is where."}, "<strong>live</strong>."),
        ("Which is a <strong>fragment</strong>?", ["After dinner.", "We eat after dinner.", "Dinner is ready."], 0,
         {1: "This has a subject and a verb.", 2: "This has a subject and a verb."}, "<strong>After dinner.</strong> Who? Does what?"),
        ("What is missing? <em>Went to the bank.</em>", ["the subject", "the verb", "nothing"], 0, {1: "went is the verb.", 2: "Who went?"}, "The <strong>subject</strong>: who went?"),
        ("What is missing? <em>My friend from work.</em>", ["the verb", "the subject", "nothing"], 0, {1: "My friend is the subject.", 2: "What does the friend do?"}, "The <strong>verb</strong>."),
        ("Which sentence is correct?", ["It is raining.", "Is raining."], 0, {}, "<strong>It is raining.</strong> In English, the subject is needed."),
        ("Which sentence is correct?", ["There is a problem.", "Is a problem."], 0, {}, "<strong>There is a problem.</strong>"),
        ("Which word is a verb?", ["pay", "green", "table"], 0, {1: "“I green” makes no sense.", 2: "“I table” makes no sense."}, "<strong>pay</strong>: I pay."),
        ("How do you fix <em>Because I was sick.</em>?", ["I stayed home because I was sick.", "Because I was very sick that day."], 0, {}, "Add the part that finishes the idea."),
    ]
    rows_r = [
        ("Subject and verb", "I find the subject and the verb in a sentence.", "I find one of them, but not always both.", "I am not sure (<a href=\"#s1\">review section 1</a>)."),
        ("Fragments", "I can tell a fragment from a sentence and fix it.", "I see something is wrong but can't fix it.", "Fragments look fine to me (<a href=\"#s3\">review section 3</a>)."),
        ("Writing sentences", "I write sentences that always have a subject.", "I sometimes forget the subject (It is…).", "I need help (<a href=\"#s4\">review section 4</a>)."),
    ]
    closing = "<p>You know what makes a sentence complete. Next you will learn how a sentence <strong>starts and ends</strong>: capital letters and end marks (. ? !).</p>"
    glossary = [("Sentence", "A group of words with a subject and a verb that tells a complete thought."), ("Subject", "Who or what the sentence is about."),
                ("Verb", "The word that tells what the subject does or is."), ("Fragment", "A piece of a sentence that is not a complete thought.")]
    connection = ("<p>You can read most everyday words. Now you will put words together into sentences, the building blocks of everything you read and write.</p>"
                  "<p><strong>What you need:</strong> your notebook and two colored pencils, one for the subject and one for the verb part.</p>")
    estd = LN.standards(["L.2.2"], fund=["RF.4"])
    return C.pagina_leccion(N, LN.title(N), "Who or what, and does what: that is a sentence.", ["Language", "The sentence"],
                            ["<strong>Find</strong> the subject and the verb of a sentence.", "<strong>Tell</strong> a complete sentence from a fragment.",
                             "<strong>Fix</strong> fragments by adding what is missing.", "<strong>Write</strong> complete sentences with a subject and a verb."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("4-2", LN.title("4-2")), glossary, P)


# ---------------------------------------------------------------- practice
def bank_subject():
    b = []
    for s, p in SENT:
        words = p.rstrip(".").split()
        verb = words[0]
        rest = " ".join(words[1:]) or "the whole sentence"
        b.append({"enun": f"What is the <strong>subject</strong>? <em>{s} {p}</em>", "ops": [s, verb, rest], "ok": 0, "pista": "Ask: who or what is the sentence about?",
                  "exp": f"<strong>{s}</strong>."})
    return b


def bank_verb():
    b = []
    for s, p in SENT:
        words = p.rstrip(".").split()
        verb = words[0] if words[0] not in ("can",) else " ".join(words[:2])
        rest = " ".join(words[1:]) if words[0] != "can" else " ".join(words[2:])
        b.append({"enun": f"What is the <strong>verb</strong>? <em>{s} {p}</em>", "ops": [verb, s, rest or s.lower()], "ok": 0,
                  "pista": "Ask: what does the subject do, or what is it?", "exp": f"<strong>{verb}</strong>."})
    return b


def bank_frag():
    b = []
    for (f, why), (s, p) in zip(FRAGS, SENT):
        b.append({"enun": "Which one is a <strong>complete sentence</strong>?", "ops": [f"{s} {p}", f], "ok": 0,
                  "exp": f"<strong>{s} {p}</strong> is complete. <em>{f}</em> is a fragment: {why}"})
    return b


def bank_fix():
    items = [("Went to the clinic.", "I went to the clinic.", ["Went to the clinic today.", "To the clinic on Monday."]),
             ("Is very hot today.", "It is very hot today.", ["Very hot today and humid.", "Is very, very hot today."]),
             ("Need a ride to work.", "We need a ride to work.", ["Need a ride to work today.", "A good ride to work today."]),
             ("My friend from work.", "My friend from work called me.", ["My good friend from work today.", "My best friend from my work."]),
             ("Because the bus was late.", "I was late because the bus was late.", ["Because the bus was so very late.", "Because the bus was late again today."]),
             ("Is a problem with my bill.", "There is a problem with my bill.", ["A big problem with my bill again.", "Is a big problem with my bill."]),
             ("After work on Friday.", "We can meet after work on Friday.", ["After work on Friday or Saturday.", "Right after work on Friday night."]),
             ("Running to catch the bus.", "She is running to catch the bus.", ["Running fast to catch the city bus.", "Running to catch the bus at six."])]
    return [{"enun": f"How do you fix this fragment? <em>{f}</em>", "ops": [ok] + w, "ok": 0, "pista": "Ask: who or what? does what? Is the idea finished?",
             "exp": f"<strong>{ok}</strong>" + ("" if ok[-1] in ".?!" else ".")} for f, ok, w in items]


def practice():
    mods = [
        ("subject", "Find the subject", C.om("m1", "Ask: who or what?")),
        ("verb", "Find the verb", C.om("m2", "Ask: does what? is what?")),
        ("complete", "Sentence or fragment?", C.om("m3", "A complete sentence has a subject, a verb, and a complete thought.")),
        ("fix", "Fix the fragment", C.om("m4", "Add what is missing.")),
    ]
    js = (C.js_datos("SU", bank_subject()) + C.js_datos("VE", bank_verb()) + C.js_datos("FR", bank_frag()) + C.js_datos("FI", bank_fix()) +
          'creaBanco("m1", SU);\ncreaBanco("m2", VE);\ncreaBanco("m3", FR);\ncreaBanco("m4", FI);\n')
    return C.pagina_practica(N, LN.title(N), "Four activities · the exercises change every time · two tries on each one", mods, js)


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
