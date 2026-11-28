# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 1 · Lesson 4.2 · Capital letters and end marks.
The note in section 4 is written by a character created for this lesson.
Use: python3 tools/build_rla1_4_2.py
"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C

LN.level(1)
N = "4-2"

CAPS = [("the first word of a sentence", "<strong>T</strong>he bus is late."), ("the word I", "Can <strong>I</strong> help you?"),
        ("names of people", "<strong>M</strong>aria <strong>L</strong>opez, <strong>D</strong>r. <strong>K</strong>im"),
        ("names of places", "<strong>C</strong>hicago, <strong>T</strong>exas, <strong>M</strong>exico, <strong>M</strong>ain <strong>S</strong>treet"),
        ("days and months", "<strong>M</strong>onday, <strong>F</strong>riday, <strong>J</strong>anuary, <strong>J</strong>uly"),
        ("holidays", "<strong>T</strong>hanksgiving, <strong>N</strong>ew <strong>Y</strong>ear's <strong>D</strong>ay"),
        ("languages and nationalities", "<strong>E</strong>nglish, <strong>S</strong>panish, <strong>M</strong>exican, <strong>A</strong>merican"),
        ("names of companies and schools", "<strong>T</strong>ruman <strong>C</strong>ollege, <strong>T</strong>arget, <strong>C</strong>ity <strong>C</strong>olleges")]
# wrong, right, rule
FIX_CAPS = [("i work on monday.", "I work on Monday.", "the first word, the word I, and days"), ("my son lives in texas.", "My son lives in Texas.", "the first word and places"),
            ("We speak spanish at home.", "We speak Spanish at home.", "languages"), ("the clinic is closed in july.", "The clinic is closed in July.", "the first word and months"),
            ("can i call you on friday?", "Can I call you on Friday?", "the first word, the word I, and days"), ("She works at target.", "She works at Target.", "companies"),
            ("dr. kim is my doctor.", "Dr. Kim is my doctor.", "names of people"), ("We moved to chicago in march.", "We moved to Chicago in March.", "places and months"),
            ("My Mother lives with us.", "My mother lives with us.", "mother is not a name here"), ("I like Summer.", "I like summer.", "seasons don't take a capital")]
# sentence without mark, mark, kind
ENDS = [("I work at a hotel", ".", "statement"), ("Where do you work", "?", "question"), ("Watch out", "!", "strong feeling"), ("The store is closed", ".", "statement"),
        ("Is the clinic open today", "?", "question"), ("We won", "!", "strong feeling"), ("Can you help me", "?", "question"), ("My kids go to school", ".", "statement"),
        ("What time is it", "?", "question"), ("Fire", "!", "strong feeling"), ("Please sign here", ".", "statement or command"), ("Do you have a pen", "?", "question")]


def lesson():
    P = C.Practicas()
    s1 = f"""<p>Every sentence <strong>starts with a capital letter</strong> and <strong>ends with an end mark</strong>. These two signals tell the reader where one sentence stops and the next one starts.</p>
<p class="oracion-ej"><strong>T</strong>he bus is late<strong>.</strong> <strong>W</strong>here is it<strong>?</strong> <strong>O</strong>h no<strong>!</strong></p>
{C.tabla("The three end marks", ["Mark", "Name", "Use it for…", "Example"], [
        ["<strong class=\"grande\">.</strong>", "period", "a statement: it tells something", "I work at a hotel."],
        ["<strong class=\"grande\">?</strong>", "question mark", "a question: it asks something", "Where do you work?"],
        ["<strong class=\"grande\">!</strong>", "exclamation point", "a strong feeling or a warning", "Watch out!"]])}
{C.caja("tip", "Don't overuse !", "<p>In messages to friends, people use many exclamation points. In work emails, forms, and on the GED test, use <strong>!</strong> very little. Most sentences end with a <strong>period</strong>.</p>")}
{P("Check", "Which end mark goes here? <em>What time does the bank open</em>", [".", "?", "!"], 1, {0: "Does the sentence tell or ask?", 2: "Is it a strong feeling?"},
   "It asks something, so it ends with a <strong>question mark</strong>.")}"""

    crows = [[r, ex] for r, ex in CAPS]
    s2 = f"""<p>Capital letters also go at the start of <strong>names</strong>. Use a capital letter for:</p>
{C.tabla("When to use a capital letter", ["Use a capital for…", "Examples"], crows)}
<h3>No capital letter for…</h3>
<ul>
<li><strong>seasons</strong>: spring, summer, fall, winter;</li>
<li><strong>family words</strong> when they come after <em>my, your, his</em>: <em>my mother, his uncle</em> (but: “Thank you, <strong>M</strong>om,” when Mom is used as her name);</li>
<li><strong>jobs</strong> when they are not part of a name: <em>the doctor</em>, but <em><strong>D</strong>r. Kim</em>.</li>
</ul>
{LN.puente('''<p>El inglés usa más mayúsculas que el español:</p>
<table class="tabla-ej"><thead><tr><th scope="col">En español</th><th scope="col">En inglés</th></tr></thead><tbody>
<tr><td>yo trabajo</td><td><strong>I</strong> work (siempre mayúscula)</td></tr>
<tr><td>el lunes, en julio</td><td>on <strong>M</strong>onday, in <strong>J</strong>uly</td></tr>
<tr><td>hablo español</td><td>I speak <strong>S</strong>panish</td></tr>
<tr><td>soy mexicano</td><td>I am <strong>M</strong>exican</td></tr>
</tbody></table>
<p>Y una diferencia de puntuación: en inglés <strong>no hay signos de apertura</strong>. Las preguntas y exclamaciones solo llevan el signo al final: <em>Where do you work?</em>, no <em>¿Where do you work?</em></p>''')}
{P("Check", "Which sentence is written correctly?", ["We moved to Chicago in March.", "We moved to chicago in march.", "we moved to Chicago in march."], 0,
   {1: "Chicago is a place and March is a month: both need a capital.", 2: "The first word needs a capital, and so does March."}, "<strong>We moved to Chicago in March.</strong>")}"""

    s3 = f"""<p>When there are no capitals and no end marks, sentences run into each other and the reader gets lost. Read this:</p>
<p class="oracion-ej" style="background:#fff8e1">my name is ana i live in chicago i work at a hotel on monday i start at seven</p>
<p>Now with capitals and periods:</p>
<p class="oracion-ej" style="background:#e8f5e9">My name is Ana. I live in Chicago. I work at a hotel. On Monday I start at seven.</p>
<h3>How to find where a sentence ends</h3>
<ol>
<li>Read the words out loud. Your voice drops and stops at the end of a thought.</li>
<li>Ask: do I have a <strong>who</strong> and a <strong>does what</strong>? (Lesson 4.1.)</li>
<li>Put the end mark there, and a capital letter on the next word.</li>
</ol>
{P("Check", "How many sentences are in: <em>my bus is late i will call my boss</em>?", ["one", "two", "three"], 1,
   {0: "Read it out loud: where does your voice stop?", 2: "Look for who + does what: my bus is late / I will call my boss."}, "<strong>Two</strong>: My bus is late. I will call my boss.")}"""

    note_bad = "hi mrs. brown, my son luis is sick today. he has a fever can he stay home on thursday and friday i will send a note from dr. patel. thank you maria"
    note_good = "Hi Mrs. Brown,<br>My son Luis is sick today. He has a fever. Can he stay home on Thursday and Friday? I will send a note from Dr. Patel.<br>Thank you,<br>Maria"
    s4 = f"""<p>Maria wrote this note to her son's teacher in a hurry. It has no capital letters and is missing some end marks. Copy it in your notebook and fix it. Then open the answer.</p>
<p class="oracion-ej" style="background:#fff8e1">{note_bad}</p>
<p class="nota-fina">Maria, Luis, Mrs. Brown, and Dr. Patel are characters created for this lesson.</p>
<details class="transc"><summary>Show the fixed note</summary><p class="oracion-ej" style="background:#e8f5e9">{note_good}</p>
<p>Capitals: the first word of each sentence, the names (Mrs. Brown, Luis, Dr. Patel, Maria), and the days (Thursday, Friday). End marks: a period after <em>fever</em> and a question mark after <em>Friday</em>, because it asks.</p></details>"""

    sections = [("s1", "Start with a capital, end with a mark", s1), ("s2", "Capital letters for names", s2), ("s3", "Where does a sentence end?", s3), ("s4", "Fix a note", s4)]
    homework = [("Your information.", "Write your name, your street, your city, your state, and your birthday month, all with capitals where they belong."),
                ("Three marks.", "Write one statement, one question, and one exclamation about your weekend."),
                ("Fix it.", "Fix this: <em>my daughter goes to roosevelt high school she likes english and math</em>."),
                ("Look around.", "Find capital letters on mail or on a store sign. Why does each one have a capital?")]
    quiz = [
        ("Every sentence starts with…", ["a capital letter", "a small letter", "an end mark"], 0, {1: "The first word gets a capital.", 2: "End marks go at the end."}, "A <strong>capital letter</strong>."),
        ("Which end mark goes after a question?", ["?", ".", "!"], 0, {1: "A period ends a statement.", 2: "! is for strong feelings."}, "<strong>?</strong>"),
        ("Which end mark goes here? <em>The pharmacy closes at nine</em>", [".", "?", "!"], 0, {1: "It does not ask.", 2: "It is not a strong feeling."}, "A <strong>period</strong>: it tells something."),
        ("Which word always has a capital letter?", ["I", "me", "my"], 0, {1: "me only has a capital at the start of a sentence.", 2: "my only has a capital at the start of a sentence."}, "<strong>I</strong>."),
        ("Which is written correctly?", ["on Friday", "on friday"], 0, {}, "<strong>Friday</strong>: days of the week take a capital."),
        ("Which is written correctly?", ["in the summer", "in the Summer"], 0, {}, "<strong>summer</strong>: seasons don't take a capital."),
        ("Which is written correctly?", ["I speak Spanish.", "I speak spanish.", "i speak Spanish."], 0, {1: "Languages take a capital.", 2: "The word I always takes a capital."}, "<strong>I speak Spanish.</strong>"),
        ("Which is written correctly?", ["my mother", "my Mother"], 0, {}, "<strong>my mother</strong>: after my, it is not used as a name."),
        ("Which question is written correctly in English?", ["Where is the exit?", "¿Where is the exit?"], 0, {}, "In English, the question mark goes <strong>only at the end</strong>."),
        ("How many sentences? <em>the store is open come in</em>", ["two", "one", "three"], 0, {1: "Read it out loud: there are two thoughts.", 2: "Count who + does what."}, "<strong>Two</strong>: The store is open. Come in."),
    ]
    rows_r = [
        ("Capital at the start, mark at the end", "Every sentence I write starts with a capital and ends with a mark.", "I sometimes forget the end mark.", "I often forget both (<a href=\"#s1\">review section 1</a>)."),
        ("Capitals for names", "I use capitals for names, places, days, months, and languages.", "I forget some (often days or languages).", "I am not sure when (<a href=\"#s2\">review section 2</a>)."),
        ("Sentence boundaries", "I can split a run of words into sentences.", "I find some of the stops.", "I can't tell where sentences end (<a href=\"#s3\">review section 3</a>)."),
    ]
    closing = "<p>Your sentences now start and end the right way. Next you will learn the three main kinds of sentences, <strong>statements, questions, and commands</strong>, and how to build a question in English.</p>"
    glossary = [("Capital letter", "The big form of a letter, used at the start of sentences and names."), ("Period (.)", "The end mark for a statement."),
                ("Question mark (?)", "The end mark for a question."), ("Exclamation point (!)", "The end mark for a strong feeling or a warning."),
                ("Proper noun", "The name of a person, place, day, month, or company. It takes a capital letter.")]
    connection = ("<p>You know that a sentence has a subject and a verb. Today you will learn the two signals that frame every sentence: the capital letter at the start and the end mark.</p>"
                  "<p><strong>What you need:</strong> your notebook and a pen.</p>")
    estd = LN.standards(["L.2.1", "L.2.4"], fund=["RF.4"])
    return C.pagina_leccion(N, LN.title(N), "A capital to start, a mark to stop.", ["Language", "Capital letters and punctuation"],
                            ["<strong>Start</strong> every sentence with a capital letter.", "<strong>End</strong> every sentence with the right mark: . ? !",
                             "<strong>Use</strong> capitals for names, places, days, months, and languages.", "<strong>Split</strong> a run of words into sentences."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("4-3", LN.title("4-3")), glossary, P)


# ---------------------------------------------------------------- practice
def bank_end():
    labels = {".": "a period (.)", "?": "a question mark (?)", "!": "an exclamation point (!)"}
    return [{"enun": f"Which end mark goes here? <strong>{s}</strong>___", "ops": [labels["."], labels["?"], labels["!"]], "ok": [".", "?", "!"].index(m), "enOrden": True,
             "pista": "Does it tell, ask, or show a strong feeling?", "exp": f"<strong>{s}{m}</strong> It is a {k}."} for s, m, k in ENDS]


def bank_caps():
    b = []
    for wrong, right, rule in FIX_CAPS:
        alt = right.lower().capitalize() if right != right.lower().capitalize() else right.upper()
        ops = [right, wrong] + ([alt] if alt not in (right, wrong) else [])
        b.append({"enun": "Which sentence is written correctly?", "ops": ops, "ok": 0, "pista": "Check the first word, the word I, and every name, place, day, month, and language.",
                  "exp": f"<strong>{right}</strong> Capitals: {rule}."})
    return b


def bank_word():
    items = [("monday", "Monday", True), ("summer", "Summer", False), ("spanish", "Spanish", True), ("doctor", "Doctor", False), ("texas", "Texas", True),
             ("mother", "Mother", False), ("july", "July", True), ("street", "Street", False), ("thanksgiving", "Thanksgiving", True), ("winter", "Winter", False),
             ("mexican", "Mexican", True), ("city", "City", False)]
    return [{"enun": f"In the middle of a sentence, how do you write this word? (<em>{w}</em>)", "ops": [w, cap], "ok": 1 if yes else 0, "enOrden": True,
             "exp": f"<strong>{cap if yes else w}</strong>: " + ("it is a name (day, month, place, holiday, or language), so it takes a capital." if yes else "it is a common word, not a name, so no capital.")}
            for w, cap, yes in items]


def bank_count():
    items = [("the bus is late i will walk", 2, "The bus is late. I will walk."), ("my name is ana", 1, "My name is Ana."),
             ("i am hungry let's eat we can go to the store", 3, "I am hungry. Let's eat. We can go to the store."), ("call me after work", 1, "Call me after work."),
             ("the clinic is open come in please sign here", 3, "The clinic is open. Come in. Please sign here."), ("it is cold take a coat", 2, "It is cold. Take a coat."),
             ("where is the bank it is on main street", 2, "Where is the bank? It is on Main Street."), ("we live in chicago my kids go to school here", 2, "We live in Chicago. My kids go to school here.")]
    return [{"enun": f"How many sentences are here? <em>{t}</em>", "ops": ["1", "2", "3"], "ok": n - 1, "enOrden": True,
             "pista": "Read it out loud. Where does your voice stop? Count who + does what.", "exp": f"<strong>{n}</strong>: {fixed}"} for t, n, fixed in items]


def practice():
    mods = [
        ("end-marks", "Which end mark?", C.om("m1", "Tell, ask, or strong feeling?")),
        ("capitals", "Capital letters in sentences", C.om("m2", "Check the first word, I, and every name.")),
        ("names", "Name or common word?", C.om("m3", "Names of days, months, places, and languages take a capital.")),
        ("count", "How many sentences?", C.om("m4", "Find where each sentence ends.")),
    ]
    js = (C.js_datos("EN", bank_end()) + C.js_datos("CA", bank_caps()) + C.js_datos("WO", bank_word()) + C.js_datos("CO", bank_count()) +
          'creaBanco("m1", EN);\ncreaBanco("m2", CA);\ncreaBanco("m3", WO);\ncreaBanco("m4", CO);\n')
    return C.pagina_practica(N, LN.title(N), "Four activities · the exercises change every time · two tries on each one", mods, js)


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
