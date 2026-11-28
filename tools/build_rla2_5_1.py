# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 2 · Lesson 5.1 · The main idea of a paragraph.
Real facts, consulted November 28, 2026: CDC, "About Handwashing" and "Hand Hygiene FAQ" (scrub at least 20 seconds; hum "Happy Birthday"
twice; sanitizer with at least 60% alcohol if there is no soap and water). The other paragraphs are written for this lesson.
Use: python3 tools/build_rla2_5_1.py
"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C

LN.level(2)
N = "5-1"

HANDS = ("Washing your hands is one of the easiest ways to stay healthy. Germs from doorknobs, phones, and money get on your hands, and then into your eyes, nose, and mouth. "
         "Soap and water remove those germs. The Centers for Disease Control and Prevention (CDC) says to scrub your hands for at least 20 seconds, about as long as humming "
         "“Happy Birthday” twice. If there is no soap and water, a hand sanitizer with at least 60% alcohol can help.")
# paragraph, main idea, wrong (too narrow / too broad / not in the text)
PARAS = [("Public libraries offer much more than books. You can use a computer and the internet for free. Many libraries have classes in English, job skills, and citizenship. "
          "Children can join reading programs, and adults can borrow movies and even tools in some cities.",
          "Public libraries offer many free services besides books.", ["You can use a computer at the library.", "Reading is important for everyone."], "stated"),
         ("Before a job interview, find out what the company does. Choose clean, simple clothes the night before. Plan how you will get there and leave early. "
          "Bring a copy of your résumé and a pen.", "There are several ways to prepare for a job interview.", ["Bring a pen to the interview.", "Getting a job is hard."], "implied"),
         ("Many families save money by cooking at home. A meal made at home usually costs much less than the same meal at a restaurant. Buying rice, beans, and vegetables "
          "in larger bags lowers the price even more. Leftovers can become tomorrow's lunch.", "Cooking at home can help families save money.", ["Rice and beans come in large bags.", "Restaurants are expensive and unhealthy."], "stated"),
         ("Maria wakes up at 5 a.m. to make breakfast. She drives her kids to school and then works an eight-hour shift. At night, she studies for the GED after the kids go to bed. "
          "On weekends, she cleans the house and visits her mother.", "Maria has a very busy life.", ["Maria studies for the GED.", "Everyone should wake up early."], "implied"),
         ("Getting enough sleep helps your body and your mind. When you sleep, your body repairs itself. A rested brain remembers more and makes better decisions. "
          "People who sleep well also tend to be in a better mood.", "Getting enough sleep is good for your body and mind.", ["Your body repairs itself when you sleep.", "Some people have trouble sleeping."], "stated"),
         ("The bus was 30 minutes late. When Luis got to work, the parking lot was flooded, and his shoes got wet. His computer would not turn on. At lunch, he spilled coffee on his shirt.",
          "Luis had a bad day.", ["The bus was 30 minutes late.", "Buses in the city are always late."], "implied")]


def lesson():
    P = C.Practicas()
    s1 = f"""<p>The <strong>topic</strong> is what a paragraph is about, in one or two words. The <strong>main idea</strong> is the most important point the writer makes <strong>about</strong> the topic, in a complete sentence.</p>
<div class="texto-lectura"><p>{HANDS}</p></div>
<p class="nota-fina">Source of the facts: CDC, <em>About Handwashing</em> and <em>Hand Hygiene Frequently Asked Questions</em>, consulted November 28, 2026.</p>
{C.tabla("Topic and main idea", ["", "Answer"], [["Topic (a few words)", "washing your hands"], ["Main idea (a sentence)", "Washing your hands is one of the easiest ways to stay healthy."]])}
{P("Check", "What is the <strong>topic</strong> of the paragraph?", ["washing your hands", "germs on money", "the CDC"], 0, {1: "That is a detail.", 2: "The CDC is a source, not the topic."}, "<strong>Washing your hands.</strong>")}"""

    s2 = f"""<p>Often the main idea is <strong>stated</strong> in one sentence called the <strong>topic sentence</strong>. It is usually the <strong>first</strong> sentence, but it can also be the last. The other sentences give details that support it.</p>
{C.caja("tip", "The umbrella test", "<p>The main idea is like an umbrella: it covers all the details. Ask: does this sentence cover every other sentence in the paragraph? A detail covers only part of it. A sentence that is too big talks about things the paragraph doesn't.</p>")}
{C.tabla("Three kinds of answers", ["Answer", "Why"], [["Washing your hands is one of the easiest ways to stay healthy.", "✓ <strong>Main idea</strong>: it covers everything."],
        ["Scrub for 20 seconds.", "✗ <strong>Too narrow</strong>: it is only one detail."], ["Health is the most important thing in life.", "✗ <strong>Too broad</strong>: the paragraph doesn't talk about all of health."]])}
{P("Check", "In the handwashing paragraph, where is the topic sentence?", ["the first sentence", "the last sentence", "there is none"], 0, {1: "The last sentence is about sanitizer.", 2: "Look at the first sentence."}, "The <strong>first</strong> sentence.")}"""

    p = PARAS[1]
    s3 = f"""<p>Sometimes the writer doesn't say the main idea in one sentence. It is <strong>implied</strong>: you have to figure it out by asking “What do all these details have in common?”</p>
<div class="texto-lectura"><p>{p[0]}</p></div>
{C.ejemplo("Find the implied main idea", [("1", "List the details: learn about the company, choose clothes, plan the trip, bring a résumé."),
        ("2", "What do they have in common? They are all things to do <strong>before an interview</strong>."), ("3", "Write it as a sentence: <strong>There are several ways to prepare for a job interview.</strong>")])}
{LN.puente('''<p>En inglés, los textos informativos suelen decir la idea principal <strong>al principio</strong> del párrafo, de forma directa. En español a veces se da un rodeo antes de llegar al punto. Cuando lea en inglés, preste atención especial a la primera oración; cuando escriba en inglés, ¡empiece por la idea principal!</p>''')}
{P("Check", "Read these details about Luis: <em>The bus was late. The parking lot was flooded. His computer didn't turn on. He spilled coffee.</em> What is the implied main idea?", ["Luis had a bad day.", "The bus was late.", "Buses are always late."], 0,
   {1: "That is one detail.", 2: "That is too broad and not in the text."}, "<strong>Luis had a bad day</strong>: all the details are problems.")}"""

    s4 = f"""<p>On the GED test, many questions ask for the main idea of a paragraph or a whole text. The wrong answers are usually <strong>too narrow</strong> (one detail), <strong>too broad</strong>, or <strong>not in the text</strong>. Use the umbrella test on every answer.</p>
<div class="texto-lectura"><p>{PARAS[0][0]}</p></div>
{P("Check", "What is the main idea?", ["Public libraries offer many free services besides books.", "You can use a computer at the library.", "Reading is important for everyone."], 0,
   {1: "Too narrow: it's one service.", 2: "Too broad: the paragraph is about libraries' services."}, "<strong>Public libraries offer many free services besides books.</strong>")}"""

    sections = [("s1", "Topic and main idea", s1), ("s2", "The topic sentence", s2), ("s3", "Implied main idea", s3), ("s4", "Main idea on the GED test", s4)]
    homework = [("News.", "Read a short news article. Write its topic and its main idea in one sentence."),
                ("Your paragraph.", "Write a paragraph of four sentences about your job or your neighborhood. Start with the main idea."),
                ("Implied.", "Write four details about a day (good or bad) without saying the main idea. Ask someone to guess it."),
                ("Umbrella.", "For one paragraph, write one main idea, one too-narrow answer, and one too-broad answer.")]
    quiz = [
        ("The <strong>topic</strong> is…", ["what the paragraph is about, in a few words", "the most important detail", "the last sentence"], 0, {1: "A detail is smaller.", 2: "It is not a position."}, "What it is about, <strong>in a few words</strong>."),
        ("The <strong>main idea</strong> is…", ["the most important point about the topic, in a sentence", "one example", "the title only"], 0, {1: "Examples are details.", 2: "The title may help, but the main idea is a full sentence."}, "The most important point, <strong>in a sentence</strong>."),
        ("Where is the topic sentence usually?", ["at the beginning", "in the middle", "it never exists"], 0, {1: "Usually not.", 2: "It often exists."}, "At the <strong>beginning</strong> (sometimes at the end)."),
        ("A wrong answer that is only one detail is…", ["too narrow", "too broad"], 0, {}, "<strong>Too narrow.</strong>"),
        ("A wrong answer that talks about much more than the paragraph is…", ["too broad", "too narrow"], 0, {}, "<strong>Too broad.</strong>"),
        ("An <strong>implied</strong> main idea is…", ["not written in one sentence; you figure it out", "always the first sentence"], 0, {}, "You <strong>figure it out</strong> from the details."),
        ("How long does the CDC say to scrub your hands?", ["at least 20 seconds", "5 seconds", "2 minutes"], 0, {1: "Read the paragraph again.", 2: "Read the paragraph again."}, "<strong>At least 20 seconds.</strong>"),
        ("To find an implied main idea, ask…", ["What do all the details have in common?", "What is the longest sentence?"], 0, {}, "What they <strong>have in common</strong>."),
        ("The main idea should cover…", ["all the details", "only the first detail"], 0, {}, "<strong>All</strong> the details: the umbrella test."),
        ("<em>Cooking at home saves money. Home meals cost less. Big bags of rice are cheaper. Leftovers become lunch.</em> Main idea?", ["Cooking at home saves money.", "Big bags of rice are cheaper.", "Restaurants are unhealthy."], 0,
         {1: "Too narrow.", 2: "Not in the text."}, "<strong>Cooking at home saves money.</strong>"),
    ]
    rows_r = [
        ("Topic and main idea", "I tell the topic from the main idea.", "I sometimes write a topic instead of a sentence.", "I am not sure (<a href=\"#s1\">review section 1</a>)."),
        ("Stated main idea", "I find the topic sentence and use the umbrella test.", "I choose a detail sometimes.", "I can't find it (<a href=\"#s2\">review section 2</a>)."),
        ("Implied main idea", "I figure out a main idea that isn't written.", "I need help to put it in a sentence.", "I am not sure (<a href=\"#s3\">review section 3</a>)."),
    ]
    closing = "<p>You can find the main idea. Next you will look closely at the <strong>details</strong> that support it, and tell important details from less important ones.</p>"
    glossary = [("Topic", "What a text is about, in a few words."), ("Main idea", "The most important point about the topic, in a sentence."),
                ("Topic sentence", "The sentence that states the main idea."), ("Implied", "Not said directly; you figure it out.")]
    connection = ("<p>You can read sentences and short texts. Now you will read paragraphs and find their most important point, a skill the GED test checks again and again.</p><p><strong>What you need:</strong> your notebook.</p>")
    estd = LN.standards(["R.2.1", "R.2.4", "R.2.5"])
    return C.pagina_leccion(N, LN.title(N), "What is the most important point? Find the umbrella.", ["Reading", "Informational texts"],
                            ["<strong>Tell</strong> the topic from the main idea.", "<strong>Find</strong> the topic sentence.",
                             "<strong>Figure out</strong> an implied main idea.", "<strong>Avoid</strong> answers that are too narrow or too broad."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("5-2", LN.title("5-2")), glossary, P)


# ---------------------------------------------------------------- practice
def bank_main():
    return [{"enun": f'<div class="texto-breve"><p>{t}</p></div>What is the main idea?', "ops": [m] + w, "ok": 0, "pista": "Use the umbrella test: which answer covers every sentence?",
             "exp": f"<strong>{m}</strong>" + (" (It is stated in the first sentence.)" if k == "stated" else " (It is implied: you figure it out from the details.)")} for t, m, w, k in PARAS]


def bank_kind():
    labels = ["main idea", "too narrow (a detail)", "too broad"]
    b = []
    for t, m, w, k in PARAS:
        for ans, lab in ((m, 0), (w[0], 1), (w[1], 2)):
            b.append({"enun": f'<div class="texto-breve"><p>{t}</p></div>What kind of answer is this? <strong>{ans}</strong>', "ops": labels, "ok": lab, "enOrden": True,
                      "pista": "Main idea: covers everything. Too narrow: only one detail. Too broad: much more than the paragraph says.", "exp": f"It is <strong>{labels[lab]}</strong>."})
    return b


def bank_topic():
    items = [("Germs from doorknobs get on your hands. Soap removes them. Scrub for 20 seconds.", "washing your hands", ["doorknobs", "soap brands"]),
             ("Libraries have computers, classes, and reading programs for children.", "library services", ["children", "computers"]),
             ("Plan your trip, choose your clothes, and bring your résumé.", "preparing for an interview", ["clothes", "résumés"]),
             ("Sleep repairs the body, helps memory, and improves mood.", "the benefits of sleep", ["memory", "bedtime"]),
             ("Bring your ID, proof of address, and your Social Security card to the office.", "documents to bring", ["the office", "addresses"])]
    return [{"enun": f'<div class="texto-breve"><p>{t}</p></div>What is the topic?', "ops": [ok] + w, "ok": 0, "pista": "What is the whole text about, in a few words?", "exp": f"<strong>{ok}</strong>."} for t, ok, w in items]


def practice():
    mods = [
        ("main-idea", "Find the main idea", C.om("m1", "Stated or implied: use the umbrella test.")),
        ("kind", "Main idea, too narrow, or too broad?", C.om("m2", "Learn to spot the wrong answers.")),
        ("topic", "Find the topic", C.om("m3", "A few words.")),
    ]
    js = (C.js_datos("MA", bank_main()) + C.js_datos("KI", bank_kind()) + C.js_datos("TO", bank_topic()) +
          'creaBanco("m1", MA);\ncreaBanco("m2", KI);\ncreaBanco("m3", TO);\n')
    return C.pagina_practica(N, LN.title(N), "Three activities · the exercises change every time · two tries on each one", mods, js)


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
