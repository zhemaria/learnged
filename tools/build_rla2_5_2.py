# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 2 · Lesson 5.2 · Supporting details.
Real facts about the Great Chicago Fire from the U.S. Census Bureau, "History and the Census: 1871 Great Chicago Fire" (October 2021),
consulted November 28, 2026: October 8–10, 1871; about 17,500 buildings destroyed; about 100,000 people homeless; as many as 300 dead;
1870 census: 298,977 people in Chicago; July 3 – October 8, 1871, the driest period in Chicago's history, only 3.70 inches of rain.
Use: python3 tools/build_rla2_5_2.py
"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C

LN.level(2)
N = "5-2"

FIRE = [("The Great Chicago Fire of 1871 was one of the worst disasters in the history of the United States.", "main"),
        ("It burned from October 8 to October 10, 1871.", "fact"),
        ("When it was over, about 17,500 buildings were destroyed.", "fact"),
        ("About 100,000 people lost their homes, and as many as 300 people died.", "fact"),
        ("The year before, the census had counted about 299,000 people in Chicago, so roughly one in three people became homeless.", "fact"),
        ("The summer had been very dry: from July 3 to October 8, only 3.70 inches of rain fell.", "reason"),
        ("Most buildings and even many sidewalks were made of wood, so the fire spread fast.", "reason")]


def lesson():
    P = C.Practicas()
    text = " ".join(s for s, _ in FIRE)
    s1 = f"""<p><strong>Supporting details</strong> are the sentences that explain, prove, or give examples of the main idea. They answer questions like <em>how? why? how many? for example?</em></p>
<div class="texto-lectura"><p class="tit-texto"><strong>The Great Chicago Fire</strong></p><p>{text}</p></div>
<p class="nota-fina">Facts from the U.S. Census Bureau, <em>History and the Census: 1871 Great Chicago Fire</em>, consulted November 28, 2026. The wooden buildings and sidewalks are described in many histories of the fire.</p>
{C.tabla("Main idea and details", ["Part", "Sentence"], [["Main idea", FIRE[0][0]], ["Detail: when", FIRE[1][0]], ["Detail: how big (numbers)", FIRE[2][0] + " " + FIRE[3][0]],
        ["Detail: why it spread", FIRE[5][0] + " " + FIRE[6][0]]])}
{P("Check", "Which detail supports the idea that the fire was a terrible disaster?", ["About 100,000 people lost their homes.", "It started in October.", "Chicago is in Illinois."], 0,
   {1: "That says when, but not how bad.", 2: "That is not in the text and doesn't show how bad it was."}, "<strong>100,000 people lost their homes</strong>: it shows how big the disaster was.")}"""

    s2 = f"""<p>Writers use different kinds of details:</p>
{C.tabla("Kinds of supporting details", ["Kind", "Example from the text"], [["<strong>Facts and numbers</strong>", "about 17,500 buildings were destroyed"],
        ["<strong>Reasons</strong> (why)", "the summer had been very dry; most buildings were made of wood"], ["<strong>Examples</strong>", "even many sidewalks were made of wood"],
        ["<strong>Comparisons</strong>", "roughly one in three people became homeless"]])}
{C.caja("tip", "Major and minor details", "<p><strong>Major</strong> details support the main idea directly. <strong>Minor</strong> details add color or explain a major detail. A detail that doesn't support the main idea at all doesn't belong in the paragraph.</p>")}
{P("Check", "Which kind of detail is “from July 3 to October 8, only 3.70 inches of rain fell”?", ["a reason, with a fact", "an opinion", "the main idea"], 0,
   {1: "It can be checked: it's a fact.", 2: "The main idea is the first sentence."}, "A <strong>reason</strong> (why the fire spread), supported by a <strong>fact</strong>.")}"""

    s3 = f"""<p>Sometimes a sentence is interesting, but it <strong>doesn't support</strong> the main idea. Good writers leave it out. On the GED test, you may be asked which sentence doesn't belong.</p>
<div class="texto-lectura"><p>(1) Our neighborhood park needs repairs. (2) Two of the swings are broken. (3) The water fountain hasn't worked since spring. (4) My cousin likes to play basketball in Ohio. (5) At night, the lights are out, so families don't feel safe.</p></div>
{P("Check", "Which sentence does <strong>not</strong> support the main idea?", ["sentence 4", "sentence 2", "sentence 5"], 0,
   {1: "Broken swings show the park needs repairs.", 2: "Broken lights show the park needs repairs."}, "<strong>Sentence 4</strong>: it's about a cousin in Ohio, not the park.")}
{LN.puente('''<p>Palabras útiles para encontrar detalles en inglés: <em>for example</em> (por ejemplo), <em>such as</em> (como), <em>because</em> (porque), <em>also</em> (también), <em>in addition</em> (además), <em>first, second</em>. Estas señales suelen anunciar un detalle de apoyo.</p>''')}"""

    s4 = f"""<p>On the GED test, questions about details often ask you to find the <strong>evidence</strong> in the text. Go back to the text and find the exact sentence: don't answer from memory.</p>
{P("Check", "According to the text, why did the fire spread fast?", ["Most buildings and many sidewalks were made of wood.", "The firefighters were on vacation.", "It was very cold."], 0,
   {1: "The text doesn't say that.", 2: "The text talks about a dry summer, not cold."}, "The text says most buildings and many sidewalks were <strong>made of wood</strong>.")}
{P("Check", "About how many people lived in Chicago before the fire?", ["about 299,000", "about 100,000", "about 17,500"], 0,
   {1: "That is how many lost their homes.", 2: "That is the number of buildings."}, "The census counted about <strong>299,000</strong> people.")}"""

    sections = [("s1", "Details support the main idea", s1), ("s2", "Kinds of details", s2), ("s3", "Details that don't belong", s3), ("s4", "Find the evidence", s4)]
    homework = [("Your paragraph.", "Write a main idea about your city. Add three details: one fact, one reason, one example."),
                ("Doesn't belong.", "Write a paragraph of five sentences where one sentence doesn't belong. Ask someone to find it."),
                ("News details.", "In a news article, find two facts with numbers that support the main idea."),
                ("Chicago history.", "Find one more fact about the Great Chicago Fire in a library book or a museum website. Write where you found it.")]
    quiz = [
        ("Supporting details…", ["explain, prove, or give examples of the main idea", "are always the first sentence", "are opinions only"], 0, {1: "That is often the main idea.", 2: "Details can be facts, reasons, examples."}, "They <strong>explain, prove, or give examples</strong>."),
        ("When did the Great Chicago Fire burn?", ["October 8–10, 1871", "July 3, 1871", "1971"], 0, {1: "That is when the dry period started.", 2: "Check the century."}, "<strong>October 8–10, 1871.</strong>"),
        ("About how many buildings were destroyed?", ["17,500", "100,000", "300"], 0, {1: "That is the number of people who lost their homes.", 2: "That is the number of deaths."}, "About <strong>17,500</strong>."),
        ("Which is a <strong>reason</strong> the fire spread?", ["The summer was very dry.", "It burned for three days.", "300 people died."], 0, {1: "That says how long.", 2: "That is a result."}, "The summer was <strong>very dry</strong>."),
        ("A detail that doesn't support the main idea should…", ["be left out", "go first"], 0, {}, "<strong>Be left out.</strong>"),
        ("Which signal word often introduces an example?", ["for example", "however", "finally"], 0, {1: "That shows contrast.", 2: "That shows the end."}, "<strong>for example</strong>."),
        ("“Roughly one in three people became homeless” is a…", ["comparison", "title", "question"], 0, {1: "It isn't a title.", 2: "It isn't a question."}, "A <strong>comparison</strong> that shows how big the disaster was."),
        ("To answer a detail question on the GED, you should…", ["go back to the text and find the sentence", "answer from memory"], 0, {}, "<strong>Go back to the text.</strong>"),
        ("<em>The park needs repairs. The swings are broken. My cousin lives in Ohio.</em> Which doesn't belong?", ["My cousin lives in Ohio.", "The swings are broken."], 0, {}, "<strong>My cousin lives in Ohio.</strong>"),
        ("A <strong>major</strong> detail…", ["supports the main idea directly", "is always the longest sentence"], 0, {}, "It supports the main idea <strong>directly</strong>."),
    ]
    rows_r = [
        ("Finding details", "I find the details that support the main idea.", "I find some of them.", "I mix them up with the main idea (<a href=\"#s1\">review section 1</a>)."),
        ("Kinds of details", "I tell facts, reasons, examples, and comparisons apart.", "I know some kinds.", "I am not sure (<a href=\"#s2\">review section 2</a>)."),
        ("Evidence", "I go back to the text to find the exact detail.", "I answer from memory sometimes.", "I guess (<a href=\"#s4\">review section 4</a>)."),
    ]
    closing = "<p>You can find the main idea and its details. Next you will use the <strong>text features</strong>, like headings, bold words, captions, and lists, to find information fast.</p>"
    glossary = [("Supporting detail", "A sentence that explains, proves, or gives an example of the main idea."), ("Evidence", "The facts or details in a text that support an answer."),
                ("Major detail", "A detail that supports the main idea directly."), ("Minor detail", "A detail that explains or adds to a major detail.")]
    connection = ("<p>You can find the main idea of a paragraph. Today you will study the sentences that hold it up: the supporting details.</p><p><strong>What you need:</strong> your notebook.</p>")
    estd = LN.standards(["R.2.1", "R.2.5", "R.8.2"])
    return C.pagina_leccion(N, LN.title(N), "How do you know? The details tell you.", ["Reading", "Informational texts"],
                            ["<strong>Find</strong> the details that support the main idea.", "<strong>Tell</strong> facts, reasons, examples, and comparisons apart.",
                             "<strong>Spot</strong> a detail that doesn't belong.", "<strong>Go back</strong> to the text to find evidence."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("5-3", LN.title("5-3")), glossary, P)


# ---------------------------------------------------------------- practice
SETS = [("Exercise is good for your health.", ["Walking 30 minutes a day makes your heart stronger.", "Exercise helps you sleep better.", "Moving your body can improve your mood."],
         ["My favorite color is blue.", "The gym opens at 6 a.m. on Mondays."]),
        ("Our city needs more bus routes.", ["Many workers wait an hour for a bus.", "Some neighborhoods have no bus at all.", "Without a car, it's hard to reach the hospital."],
         ["My uncle drives a red truck.", "Trains are faster than buses in New York."]),
        ("Learning a second language has many benefits.", ["It can help you get a better job.", "It lets you talk with more people.", "It exercises your brain."],
         ["English has 26 letters.", "My teacher's name is Mr. Park."]),
        ("Saving money takes planning.", ["Write down what you spend each week.", "Put a little money aside on payday.", "Compare prices before you buy."],
         ["Banks close at 5 p.m.", "My brother bought a new phone last week."])]


def bank_support():
    b = []
    for main, good, bad in SETS:
        for g in good:
            b.append({"enun": f"Main idea: <strong>{main}</strong><br>Which sentence supports it?", "ops": [g] + bad, "ok": 0, "pista": "Does the sentence explain, prove, or give an example of the main idea?",
                      "exp": f"<strong>{g}</strong>"})
    return b


def bank_belong():
    b = []
    for main, good, bad in SETS:
        for x in bad:
            ops = [x] + good[:2]
            b.append({"enun": f"Main idea: <strong>{main}</strong><br>Which sentence does <strong>not</strong> belong?", "ops": ops, "ok": 0, "pista": "Which one is not about the main idea?",
                      "exp": f"<strong>{x}</strong> doesn't support the main idea."})
    return b


def bank_fire():
    items = [("When did the fire start?", "October 8, 1871", ["October 10, 1871", "July 3, 1871"]), ("About how many people lost their homes?", "100,000", ["300", "17,500"]),
             ("How much rain fell from July 3 to October 8?", "3.70 inches", ["17 inches", "no rain at all"]), ("What were most buildings made of?", "wood", ["brick", "stone"]),
             ("What is the main idea of the text?", "The fire was one of the worst disasters in U.S. history.", ["The summer of 1871 was dry.", "Chicago had many sidewalks."])]
    text = " ".join(s for s, _ in FIRE)
    return [{"enun": f'<div class="texto-breve"><p>{text}</p></div>{q}', "ops": [ok] + w, "ok": 0, "pista": "Find the sentence in the text.", "exp": f"<strong>{ok}</strong>."} for q, ok, w in items]


def practice():
    mods = [
        ("support", "Which detail supports it?", C.om("m1", "Explain, prove, or give an example.")),
        ("belong", "Which doesn't belong?", C.om("m2", "Find the sentence that is off topic.")),
        ("evidence", "Find the evidence", C.om("m3", "Go back to the text.")),
    ]
    js = (C.js_datos("SU", bank_support()) + C.js_datos("BE", bank_belong()) + C.js_datos("EV", bank_fire()) +
          'creaBanco("m1", SU);\ncreaBanco("m2", BE);\ncreaBanco("m3", EV);\n')
    return C.pagina_practica(N, LN.title(N), "Three activities · the exercises change every time · two tries on each one", mods, js)


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
