# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 2 · Lesson 7.1 · The topic sentence.
Use: python3 tools/build_rla2_7_1.py
"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
from build_rla1_7_1 import taller

LN.level(2)
N = "7-1"

# paragraph without topic sentence, best TS, too narrow, too broad / announcement
SETS = [("First, a bike costs much less than a car. You don't pay for gas or parking. Riding also gives you exercise every day, and in heavy traffic a bike can even be faster.",
         "Riding a bike to work has many advantages.", "Bikes don't need gas.", "This paragraph is about transportation."),
        ("Bring a copy of your résumé and a list of references. Find out what the company does. Practice answering common questions with a friend. Choose your clothes the night before.",
         "Preparing well before a job interview helps you succeed.", "Bring a copy of your résumé.", "Jobs are important in life."),
        ("The library has free computers and Wi-Fi. It offers English and citizenship classes. Children can join reading clubs, and adults can borrow movies and books for free.",
         "Our public library offers many free services for the whole family.", "The library has free Wi-Fi.", "I am going to write about the library."),
        ("Write down everything you spend for one month. Then decide on a limit for each kind of expense. Pay yourself first by saving a little money every payday. Avoid buying things you don't need.",
         "A few simple habits can help you control your money.", "Write down what you spend.", "Money is a big part of everyone's life.")]


def lesson():
    P = C.Practicas()
    s1 = f"""<p>A <strong>paragraph</strong> is a group of sentences about <strong>one main idea</strong>. In Topic 5 you <em>found</em> main ideas when you read. Now you will <em>write</em> them. A good paragraph usually starts with a <strong>topic sentence</strong>: the sentence that states the main idea.</p>
<p>A strong topic sentence has two parts:</p>
<p class="oracion-ej"><span class="suj">Our public library</span> <span class="pred">offers many free services for the whole family.</span></p>
<p class="nota-fina">Straight line: the <strong>topic</strong>. Wavy line: the <strong>controlling idea</strong>, what you will say about the topic.</p>
{C.caja("tip", "The controlling idea is a promise", "<p>The controlling idea tells the reader what the rest of the paragraph will show. If you write “offers many free services,” the next sentences must show those services.</p>")}
{P("Check", "In <em>Riding a bike to work has many advantages</em>, what is the controlling idea?", ["has many advantages", "riding a bike to work"], 0, {}, "<strong>has many advantages</strong>: the paragraph must show them.")}"""

    s2 = f"""<p>A topic sentence should be <strong>not too narrow</strong> and <strong>not too broad</strong>, just like the main ideas you found in Topic 5:</p>
{C.tabla("Good and weak topic sentences", ["Topic sentence", "Problem"], [["Bikes don't need gas.", "<strong>Too narrow</strong>: it's one detail; there's nothing more to say."],
        ["Transportation is important in the world.", "<strong>Too broad</strong>: you'd need a whole book."], ["This paragraph is about bikes.", "<strong>An announcement</strong>: it names the topic but has no controlling idea."],
        ["Riding a bike to work has many advantages.", "✓ <strong>Just right</strong>: a topic and a clear controlling idea."]])}
{C.caja("ojo", "Don't announce", "<p>Avoid “In this paragraph I will talk about…” or “This paragraph is about…”. Just say your main idea directly.</p>")}
{P("Check", "Which topic sentence is <strong>just right</strong>?", ["Cooking at home can save a family money.", "Food is important.", "This paragraph is about cooking."], 0,
   {1: "Too broad.", 2: "An announcement."}, "<strong>Cooking at home can save a family money.</strong>")}"""

    s3 = f"""<p>Read these sentences. They have no topic sentence. What main idea do they all support?</p>
<div class="texto-lectura"><p>{SETS[1][0]}</p></div>
{P("Check", "Which is the best topic sentence for this paragraph?", [SETS[1][1], SETS[1][2], SETS[1][3]], 0,
   {1: "That is one of the details.", 2: "Too broad: the paragraph is only about interviews."}, f"<strong>{SETS[1][1]}</strong>")}
{LN.puente('''<p>En inglés, la oración temática va casi siempre <strong>al principio</strong> del párrafo, y es directa: dice la idea sin rodeos. En español a veces empezamos con una introducción larga («Desde tiempos antiguos, el ser humano…»). En inglés, sobre todo en el GED, vaya directo al punto.</p>''')}"""

    work = taller("en2-71", "My topic sentences", "Write a topic sentence for each topic: (1) your neighborhood, (2) your favorite food, (3) your job or the job you want, (4) learning English. Each one needs a topic and a controlling idea.",
                  4, 30, [], ["Each sentence has a topic and a controlling idea.", "None is too narrow (just one detail).", "None is too broad.", "None is an announcement (“This paragraph is about…”).",
                              "Each sentence starts with a capital letter and ends with a period."])
    s4 = f"""<p>Now write your own topic sentences. Remember: topic + controlling idea.</p>
{work}
<details class="transc"><summary>See examples</summary><ul><li>My neighborhood is a friendly place to raise children.</li><li>Tamales are my favorite food because they bring my family together.</li>
<li>Working as a nurse's assistant would let me help people every day.</li><li>Learning English has opened many doors for me.</li></ul></details>"""

    sections = [("s1", "What is a topic sentence?", s1), ("s2", "Not too narrow, not too broad", s2), ("s3", "Find the topic sentence", s3), ("s4", "Write topic sentences", s4)]
    homework = [("Three more.", "Write topic sentences about your family, your city, and your goals."),
                ("Fix them.", "Rewrite: “This paragraph is about my job.” / “Cars.” / “Life is hard.”"),
                ("Find them.", "In a newspaper or a website, find three topic sentences. Underline the topic and the controlling idea."),
                ("Ask someone.", "Read your topic sentences to someone. Can they guess what the rest of each paragraph will say?")]
    quiz = [
        ("A topic sentence…", ["states the main idea of the paragraph", "is always the last sentence", "is a question"], 0, {1: "It is usually the first.", 2: "It is usually a statement."}, "It <strong>states the main idea</strong>."),
        ("The two parts of a topic sentence are…", ["the topic and the controlling idea", "the title and the date"], 0, {}, "<strong>Topic + controlling idea.</strong>"),
        ("Which is <strong>too narrow</strong>?", ["My car is blue.", "Owning a car has costs and benefits."], 0, {}, "<strong>My car is blue</strong>: there is nothing more to say."),
        ("Which is <strong>too broad</strong>?", ["Animals are interesting.", "Dogs make good pets for families."], 0, {}, "<strong>Animals are interesting</strong>: too big."),
        ("Which is an <strong>announcement</strong>?", ["This paragraph is about my city.", "My city has great parks."], 0, {}, "<strong>This paragraph is about my city</strong>: no controlling idea."),
        ("Where does the topic sentence usually go?", ["at the beginning", "in the middle"], 0, {}, "At the <strong>beginning</strong>."),
        ("What does the controlling idea do?", ["It tells what the paragraph will show about the topic.", "It gives the title."], 0, {}, "It is a <strong>promise</strong> of what comes next."),
        ("Which is just right?", ["Walking every day improves your health.", "Walking."], 0, {}, "<strong>Walking every day improves your health.</strong>"),
        ("<em>Our public library offers many free services.</em> What is the topic?", ["our public library", "many free services"], 0, {}, "The topic: <strong>our public library</strong>."),
        ("After the topic sentence, the next sentences should…", ["support the controlling idea", "talk about a new topic"], 0, {}, "<strong>Support</strong> the controlling idea."),
    ]
    rows_r = [
        ("Two parts", "My topic sentences have a topic and a controlling idea.", "Some of mine have no controlling idea.", "I am not sure (<a href=\"#s1\">review section 1</a>)."),
        ("Just right", "My topic sentences are not too narrow, too broad, or announcements.", "Some are too broad.", "I often announce (<a href=\"#s2\">review section 2</a>)."),
        ("Writing", "I wrote four strong topic sentences.", "I wrote some.", "I need help (<a href=\"#s4\">practice section 4</a>)."),
    ]
    closing = "<p>You can write a strong topic sentence. Next you will build the rest of the paragraph: <strong>supporting sentences</strong> and a <strong>closing sentence</strong>.</p>"
    glossary = [("Paragraph", "A group of sentences about one main idea."), ("Topic sentence", "The sentence that states the main idea of a paragraph."),
                ("Controlling idea", "The part of the topic sentence that says what you will show about the topic.")]
    connection = ("<p>You can find the main idea when you read. Now you will write it, the first step to writing paragraphs and, later, the GED essay.</p><p><strong>What you need:</strong> your notebook. In section 4 you will write on the screen.</p>")
    estd = LN.standards(["W.3"], base=["W.2"])
    return C.pagina_leccion(N, LN.title(N), "One paragraph, one main idea: say it first.", ["Writing", "The paragraph"],
                            ["<strong>Write</strong> a topic sentence with a topic and a controlling idea.", "<strong>Avoid</strong> topic sentences that are too narrow, too broad, or announcements.",
                             "<strong>Choose</strong> the best topic sentence for a group of details.", "<strong>Write</strong> your own topic sentences."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("7-2", LN.title("7-2")), glossary, P)


# ---------------------------------------------------------------- practice
def bank_best():
    return [{"enun": f'<div class="texto-breve"><p>{t}</p></div>Which is the best topic sentence for these details?', "ops": [g, n, b], "ok": 0,
             "pista": "Choose the one that covers all the details, with a clear controlling idea.", "exp": f"<strong>{g}</strong>"} for t, g, n, b in SETS]


def bank_kind():
    labels = ["just right", "too narrow", "too broad", "an announcement"]
    items = [("Riding a bike to work has many advantages.", 0), ("My bike is red.", 1), ("Transportation is important.", 2), ("This paragraph is about bikes.", 3),
             ("Cooking at home can help families save money.", 0), ("Rice costs $2.", 1), ("Food is part of life.", 2), ("I will write about cooking.", 3),
             ("Our neighborhood park needs repairs.", 0), ("The swing is broken.", 1), ("Parks exist in every country.", 2), ("This is about the park.", 3)]
    return [{"enun": f"What kind of topic sentence is this? <strong>{s}</strong>", "ops": labels, "ok": k, "enOrden": True,
             "pista": "Just right: topic + controlling idea. Too narrow: one detail. Too broad: too big. Announcement: “This paragraph is about…”", "exp": f"<strong>{labels[k].capitalize()}</strong>."} for s, k in items]


def bank_ci():
    items = [("Learning to drive takes patience and practice.", "takes patience and practice", "learning to drive"), ("My grandmother is the strongest person I know.", "is the strongest person I know", "my grandmother"),
             ("Working at night has advantages and disadvantages.", "has advantages and disadvantages", "working at night"), ("Chicago winters can be dangerous.", "can be dangerous", "Chicago winters"),
             ("Public transportation saves money and time.", "saves money and time", "public transportation")]
    return [{"enun": f"What is the <strong>controlling idea</strong>? <em>{s}</em>", "ops": [ci, t], "ok": 0, "exp": f"Controlling idea: <strong>{ci}</strong>. Topic: {t}."} for s, ci, t in items]


def practice():
    mods = [
        ("best", "Choose the topic sentence", C.om("m1", "Which one covers all the details?")),
        ("kind", "Just right, narrow, broad, or announcement?", C.om("m2", "Judge each topic sentence.")),
        ("controlling", "Find the controlling idea", C.om("m3", "What will the paragraph show?")),
    ]
    js = (C.js_datos("BE", bank_best()) + C.js_datos("KI", bank_kind()) + C.js_datos("CI", bank_ci()) +
          'creaBanco("m1", BE);\ncreaBanco("m2", KI);\ncreaBanco("m3", CI);\n')
    return C.pagina_practica(N, LN.title(N), "Three activities · the exercises change every time · two tries on each one", mods, js)


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
