# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 1 · Lesson 8.1 · Reading with speed and expression.
Uses the reading timer (.crono) of rla/leng.js, now in English too. The reading passages are original texts written for this lesson.
Use: python3 tools/build_rla1_8_1.py
"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C

LN.level(1)
N = "8-1"

PASSAGE = ("Every Saturday morning, the farmers market opens in the parking lot behind the library. By eight o'clock, the tables are full of tomatoes, corn, peppers, "
           "and fresh bread. Mrs. Kim sells honey from her own bees. Mr. Alvarez brings tamales that his wife makes the night before. People walk slowly from table to table. "
           "They taste the fruit, talk with the farmers, and fill their bags. Children run to the man with the balloons. At noon, the farmers pack their trucks, and the parking "
           "lot is quiet again. But next Saturday, it will all start over.")
DIALOGUE = [("Ana", "Did you see the new store on Main Street?"), ("Luis", "No! What kind of store is it?"), ("Ana", "It sells phones. And everything is on sale this week!"),
            ("Luis", "Really? My phone is so old. Let's go after work."), ("Ana", "Great idea. I'll meet you at five.")]


def crono(cid, tid):
    return f'''<div class="crono" id="{cid}" data-texto="{tid}">
<p class="crono-reloj" id="{cid}-tiempo" aria-live="off">0:00</p>
<p><button type="button" class="btn" id="{cid}-empezar">Start</button> <button type="button" class="btn-sec" id="{cid}-terminar" disabled>Stop</button></p>
<p class="fb" id="{cid}-res" role="status" aria-live="polite"></p>
{C.tabla("My readings", ["Reading", "Time", "Words per minute"], [["—", "No readings yet.", ""]])}
<p>The results are erased when you close the page. Write them in your notebook.</p>
</div>'''


def lesson():
    P = C.Practicas()
    s1 = f"""<p><strong>Fluency</strong> means reading smoothly, the way you talk. A fluent reader doesn't stop at every word, so the brain has energy left to <strong>understand</strong>. Fluency has three parts:</p>
{C.tabla("The three parts of fluency", ["Part", "What it means", "How to practice"], [
        ["<strong>Accuracy</strong>", "reading the words correctly", "sound out new words; learn sight words (Topics 1–3)"],
        ["<strong>Rate</strong>", "reading at a good speed, not too slow and not too fast", "read the same text several times"],
        ["<strong>Expression</strong>", "reading with feeling: your voice goes up, down, and pauses", "read out loud; pay attention to punctuation"]])}
{C.caja("ojo", "Faster is not always better", "<p>The goal is not to race. If you read very fast but don't understand, you are not reading fluently. Read at the speed you talk, and stop to think when you need to.</p>")}
{P("Check", "What are the three parts of fluency?", ["accuracy, rate, and expression", "speed, speed, and more speed", "spelling, grammar, and handwriting"], 0,
   {1: "Speed is only one part.", 2: "Those are writing skills."}, "<strong>Accuracy, rate, and expression.</strong>")}"""

    s2 = f"""<p>Punctuation tells your voice what to do:</p>
{C.tabla("Punctuation and your voice", ["Mark", "Your voice…"], [["<strong>.</strong> period", "stops and goes down a little"], ["<strong>,</strong> comma", "makes a short pause"],
        ["<strong>?</strong> question mark", "goes up at the end (for yes/no questions)"], ["<strong>!</strong> exclamation point", "shows strong feeling"], ["<strong>“ ”</strong> quotation marks", "speaks like the character"]])}
<p>Read this conversation out loud. Make your voice go up for the questions and show feeling for the exclamations.</p>
<div class="texto-lectura">{"".join(f'<p class="linea-dialogo"><strong>{w}:</strong> {l}</p>' for w, l in DIALOGUE)}</div>
<p>{LN.listen(" ".join(l for _, l in DIALOGUE), "Listen to it", 0.9)}</p>
<p class="nota-fina">Ana and Luis are characters created for this lesson.</p>
<h3>Read in phrases</h3>
<p>Fluent readers read in <strong>phrases</strong> (groups of words that go together), not word by word:</p>
<p class="oracion-ej">Every Saturday morning / the farmers market opens / in the parking lot / behind the library.</p>
{P("Check", "What does your voice do at a comma?", ["makes a short pause", "stops completely", "goes up"], 0, {1: "That is a period.", 2: "That is a question."}, "A <strong>short pause</strong>.")}"""

    s3 = f"""<p>The best way to build fluency is <strong>repeated reading</strong>: read the same text three times and time yourself. Each time, you will read more smoothly.</p>
<ol><li>Press <strong>Start</strong> and read the text <strong>out loud</strong>.</li><li>Press <strong>Stop</strong> when you finish. The page shows your time and your words per minute.</li>
<li>Read it two more times. Compare your three results.</li></ol>
{crono("cr1", "pasaje-81")}
<div class="texto-lectura" id="pasaje-81"><p class="tit-texto"><strong>Saturday Market</strong></p><p>{PASSAGE}</p></div>
<p class="nota-fina">Original text written for this lesson. Mrs. Kim and Mr. Alvarez are invented.</p>
{C.caja("tip", "Don't stop at mistakes", "<p>If you read a word wrong, fix it and keep going. On the second and third readings, you will know the hard words. Write the words that stopped you in your notebook and practice them.</p>")}"""

    s4 = f"""<p>Check that you understood the text, not just read it fast.</p>
{P("Check", "Where is the farmers market?", ["in the parking lot behind the library", "inside the library", "on Main Street"], 0,
   {1: "It is behind the library, outside.", 2: "Main Street is in the conversation, not in the market text."}, "<strong>In the parking lot behind the library.</strong>")}
{P("Check", "What does Mrs. Kim sell?", ["honey", "tamales", "balloons"], 0, {1: "Mr. Alvarez brings tamales.", 2: "A man has the balloons."}, "<strong>Honey</strong> from her own bees.")}
{P("Check", "What happens at noon?", ["The farmers pack their trucks.", "The market opens.", "The children go to school."], 0,
   {1: "It opens in the morning.", 2: "It is Saturday."}, "<strong>The farmers pack their trucks</strong>, and the lot is quiet again.")}
{C.caja("tip", "Read every day", "<p>Ten minutes of reading out loud every day builds fluency faster than anything else. Read anything: the news, a recipe, a children's book with your kids, the Bible or a prayer book, song lyrics you like.</p>")}"""

    sections = [("s1", "What is fluency?", s1), ("s2", "Read with expression", s2), ("s3", "Repeated reading with a timer", s3), ("s4", "Did you understand?", s4)]
    homework = [("Three readings.", "Read “Saturday Market” three times this week with the timer. Write your words per minute each time."),
                ("Read to someone.", "Read the conversation in section 2 with someone at home. Each person reads one character."),
                ("Phrases.", "Copy two sentences from any text and mark the phrases with a slash (/)."),
                ("Ten minutes a day.", "Read out loud for ten minutes every day. Write what you read in your notebook.")]
    quiz = [
        ("Fluency means reading…", ["smoothly, the way you talk", "as fast as possible", "without understanding"], 0, {1: "Speed is only one part.", 2: "Understanding is the goal."}, "<strong>Smoothly</strong>, like talking."),
        ("<strong>Accuracy</strong> means…", ["reading the words correctly", "reading very fast", "reading with feeling"], 0, {1: "That is rate.", 2: "That is expression."}, "Reading the words <strong>correctly</strong>."),
        ("<strong>Expression</strong> means…", ["reading with feeling, with ups, downs, and pauses", "reading silently", "reading every word slowly"], 0, {1: "Expression is heard when you read out loud.", 2: "Slow is about rate."}, "Reading <strong>with feeling</strong>."),
        ("At a period, your voice…", ["stops and goes down a little", "goes up", "doesn't change"], 0, {1: "That is a yes/no question.", 2: "A period is a stop."}, "<strong>Stops and goes down.</strong>"),
        ("At a yes/no question mark, your voice…", ["goes up", "goes down", "stops for a long time"], 0, {1: "That is a period.", 2: "It is not a long stop."}, "It <strong>goes up</strong>."),
        ("Reading in <strong>phrases</strong> means…", ["reading groups of words that go together", "reading one word at a time", "skipping words"], 0, {1: "That is word-by-word reading.", 2: "Don't skip words."}, "<strong>Groups of words</strong> that go together."),
        ("The best way to build fluency is…", ["repeated reading", "reading only once", "reading in your head only"], 0, {1: "Once is not enough.", 2: "Out loud helps more."}, "<strong>Repeated reading.</strong>"),
        ("You read a word wrong. What do you do?", ["Fix it and keep going.", "Stop reading.", "Start the whole text again."], 0, {1: "Keep going.", 2: "Just fix that word."}, "<strong>Fix it and keep going.</strong>"),
        ("If you read very fast but don't understand…", ["you are not reading fluently", "you are a great reader"], 0, {}, "Fluency includes <strong>understanding</strong>."),
        ("How often should you practice reading out loud?", ["a little every day", "once a month", "only before a test"], 0, {1: "Too little.", 2: "Daily practice works best."}, "<strong>A little every day.</strong>"),
    ]
    rows_r = [
        ("Accuracy", "I read most words correctly the first time.", "I stop at some words.", "I stop at many words (review Topics 1–3)."),
        ("Expression", "My voice follows the punctuation.", "I pause at periods but not at commas.", "I read in a flat voice (<a href=\"#s2\">review section 2</a>)."),
        ("Rate", "My words per minute went up in each reading.", "They went up a little.", "I didn't use the timer (<a href=\"#s3\">practice section 3</a>)."),
    ]
    closing = "<p>You can read with accuracy, a good rate, and expression. Next you will put all your skills together in your <strong>final project</strong>: your story and your goals.</p>"
    glossary = [("Fluency", "Reading smoothly, with accuracy, a good rate, and expression."), ("Accuracy", "Reading the words correctly."), ("Rate", "How fast you read, in words per minute."),
                ("Expression", "Reading with feeling, following the punctuation."), ("Phrase", "A group of words that go together.")]
    connection = ("<p>You can read words, sentences, everyday texts, and stories. Today you will work on reading them <strong>smoothly</strong>.</p>"
                  "<p><strong>What you need:</strong> a quiet place where you can read out loud, and your notebook to write your times.</p>")
    estd = LN.standards([], fund=["RF.4"])
    return C.pagina_leccion(N, LN.title(N), "Smooth, clear, and with feeling: read like you talk.", ["Reading foundations", "Fluency"],
                            ["<strong>Explain</strong> the three parts of fluency.", "<strong>Read</strong> with expression, following the punctuation.",
                             "<strong>Read</strong> in phrases.", "<strong>Measure</strong> your progress with repeated reading."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("8-2", LN.title("8-2")), glossary, P)


# ---------------------------------------------------------------- practice
def bank_voice():
    items = [("Are you ready?", "goes up at the end"), ("I am ready.", "goes down and stops"), ("Watch out!", "shows strong feeling"), ("When you get home, call me.", "makes a short pause at the comma"),
             ("Is the store open?", "goes up at the end"), ("We won the game!", "shows strong feeling"), ("The bus is late.", "goes down and stops"), ("After lunch, we went back to work.", "makes a short pause at the comma")]
    labels = ["goes down and stops", "goes up at the end", "shows strong feeling", "makes a short pause at the comma"]
    return [{"enun": f"Read it out loud: <strong>{s}</strong><br>What does your voice do?", "ops": labels, "ok": labels.index(k), "enOrden": True,
             "pista": "Look at the punctuation.", "exp": f"<strong>{s}</strong>: your voice {k}."} for s, k in items]


def bank_phrase():
    items = [("I go to work / on the bus / every morning.", ["I go / to work on / the bus every / morning.", "I / go to / work on the / bus every morning."]),
             ("My sister / lives in Texas / with her two kids.", ["My / sister lives in / Texas with her / two kids.", "My sister lives / in / Texas with her two / kids."]),
             ("After dinner, / we watch the news / on TV.", ["After / dinner, we watch / the / news on TV.", "After dinner, we / watch the news on / TV."]),
             ("The clinic / opens at eight / on weekdays.", ["The / clinic opens / at eight on / weekdays.", "The clinic opens at / eight on / weekdays."]),
             ("Please sign your name / at the bottom / of the form.", ["Please / sign your / name at the bottom of / the form.", "Please sign / your name at / the bottom of the / form."])]
    return [{"enun": "Which way of reading in phrases sounds the most natural?", "ops": [ok] + w, "ok": 0, "pista": "Read each one out loud. Which groups of words go together?", "exp": f"<strong>{ok}</strong>"} for ok, w in items]


def bank_parts():
    items = [("Maria reads every word correctly, but very slowly.", "rate", "She needs to work on her speed."), ("Tom reads fast, but he skips little words like the and a.", "accuracy", "He needs to read every word correctly."),
             ("Ana reads correctly and at a good speed, but in a flat voice with no pauses.", "expression", "She needs to follow the punctuation."),
             ("Luis stops at many words he doesn't know.", "accuracy", "He needs to work on reading the words correctly."),
             ("Rosa's voice goes up for questions and pauses at commas, but she reads one word per second.", "rate", "She needs to read faster, in phrases."),
             ("Pedro reads the dialogue like a list, with no feeling.", "expression", "He needs to read with feeling.")]
    labels = ["accuracy", "rate", "expression"]
    return [{"enun": f"{s} Which part of fluency does this reader need to practice?", "ops": labels, "ok": labels.index(k), "enOrden": True,
             "pista": "accuracy = correct words; rate = speed; expression = feeling and pauses.", "exp": f"<strong>{k.capitalize()}</strong>. {why}"} for s, k, why in items]


def practice():
    mods = [
        ("voice", "Punctuation and your voice", C.om("m1", "Read each sentence out loud.")),
        ("phrases", "Read in phrases", C.om("m2", "Which groups of words go together?")),
        ("parts", "Accuracy, rate, or expression?", C.om("m3", "What does each reader need to practice?")),
    ]
    js = (C.js_datos("VO", bank_voice()) + C.js_datos("PH", bank_phrase()) + C.js_datos("PA", bank_parts()) +
          'creaBanco("m1", VO);\ncreaBanco("m2", PH);\ncreaBanco("m3", PA);\n')
    return C.pagina_practica(N, LN.title(N), "Three activities · the exercises change every time · two tries on each one", mods, js)


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
