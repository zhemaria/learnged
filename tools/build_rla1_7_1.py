# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 1 · Lesson 7.1 · Writing complete sentences.
Uses the writing workshop of rla/leng.js (taller() from build_leng2_7_1.py), now in English too.
Use: python3 tools/build_rla1_7_1.py
"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
import html as H

LN.level(1)
N = "7-1"


def taller(clave, etiqueta, guia, oraciones, palabras, conectores, lista):
    a = lambda x: H.escape(x, quote=True)
    return (f'<div class="taller" data-clave="{clave}" data-etiqueta="{a(etiqueta)}" data-guia="{a(guia)}" data-oraciones="{oraciones}" data-palabras="{palabras}" '
            f'data-conectores="{a("|".join(conectores))}" data-lista="{a("|".join(lista))}"><p>The writing workshop needs JavaScript.</p></div>'
            '<p class="fuente">Your text is saved only in this browser. To use it somewhere else, press “Copy my text.”</p>')


def lesson():
    P = C.Practicas()
    s1 = f"""<p>In Topic 4 you learned that a sentence needs a subject and a verb: <em>I work.</em> That is a complete sentence, but it doesn't say much. Good writers <strong>add details</strong> that answer more questions:</p>
{C.tabla("Building a sentence, one detail at a time", ["Add…", "Sentence"], [["who + does what", "I work."], ["+ where", "I work <strong>at a hotel</strong>."],
        ["+ when", "I work at a hotel <strong>on weekends</strong>."], ["+ what kind", "I work at a <strong>big</strong> hotel on weekends."], ["+ why", "I work at a big hotel on weekends <strong>because I go to school during the week</strong>."]])}
{C.caja("tip", "Don't add too much", "<p>One sentence = one main idea. If a sentence gets very long and you run out of breath reading it out loud, it is time to start a new sentence.</p>")}
{P("Check", "Which detail answers <strong>where</strong>? <em>We eat dinner ___.</em>", ["in the kitchen", "at seven", "because we are hungry"], 0,
   {1: "That answers when.", 2: "That answers why."}, "<strong>in the kitchen</strong> tells where.")}"""

    s2 = f"""<p>Two short sentences about the same topic can be joined into one. Use a <strong>comma</strong> and a joining word:</p>
{C.tabla("Joining words", ["Word", "Use it to…", "Example"], [
        ["<strong>and</strong>", "add a similar idea", "I cook dinner<strong>, and</strong> my son washes the dishes."],
        ["<strong>but</strong>", "show a difference or a surprise", "The job pays well<strong>, but</strong> it is far from home."],
        ["<strong>so</strong>", "show a result", "The bus was late<strong>, so</strong> I took a taxi."],
        ["<strong>because</strong>", "give a reason (no comma before it)", "I took a taxi <strong>because</strong> the bus was late."]])}
{LN.puente('''<p>Dos detalles que cambian respecto al español:</p>
<ul>
<li>En inglés se pone <strong>coma antes de and, but, so</strong> cuando unen dos oraciones completas: <em>I was tired<strong>,</strong> but I went to class.</em> En español casi nunca va coma antes de «y».</li>
<li><strong>Because</strong> (porque) y <strong>so</strong> (así que) van en sentido contrario: <em>I stayed home <strong>because</strong> I was sick</em> (la causa) / <em>I was sick, <strong>so</strong> I stayed home</em> (el resultado).</li>
</ul>''')}
{P("Check", "Choose the joining word: <em>I wanted the job, ___ I didn't get it.</em>", ["but", "and", "so"], 0,
   {1: "The second idea is a surprise, not a similar idea.", 2: "Not getting the job is not a result of wanting it."}, "<strong>but</strong> shows a difference.")}"""

    s3 = f"""<p>A <strong>run-on sentence</strong> is two (or more) sentences stuck together with no end mark and no joining word:</p>
<p class="oracion-ej" style="background:#fff8e1">I got the job I start on Monday.</p>
<p>There are three easy ways to fix it:</p>
{C.tabla("Three ways to fix a run-on", ["Fix", "Sentence"], [["1. Make two sentences", "I got the job. I start on Monday."],
        ["2. Add a comma + and, but, or so", "I got the job, and I start on Monday."], ["3. Add because, when, or after", "I start on Monday because I got the job."]])}
{C.caja("ojo", "A comma alone is not enough", "<p><em>I got the job, I start on Monday.</em> is also wrong: two sentences joined only with a comma. Add a joining word after the comma, or use a period. The GED test checks this mistake.</p>")}
{P("Check", "Which one is <strong>correct</strong>?", ["It was raining, so I took an umbrella.", "It was raining I took an umbrella.", "It was raining, I took an umbrella."], 0,
   {1: "That is a run-on: two sentences with nothing between them.", 2: "A comma alone can't join two sentences."}, "<strong>It was raining, so I took an umbrella.</strong>")}"""

    work = taller("en1-71", "About me", "Write at least five sentences about yourself: your name and where you live, your family, your work or your day, something you like, and why you are studying. Use and, but, so, or because at least two times.",
                  5, 40, ["and", "but", "so", "because"],
                  ["Every sentence starts with a capital letter.", "Every sentence ends with a period or a question mark.", "Every sentence has a subject and a verb.",
                   "I joined at least two sentences with and, but, so, or because.", "I have no run-on sentences.", "I wrote I with a capital letter."])
    s4 = f"""<p>Now write about yourself. The workshop counts your sentences and words and shows the joining words you used. Press <strong>🔊 Listen to my text</strong> to hear it: if a sentence runs on without a stop, you will hear it.</p>
{work}
<details class="transc"><summary>See an example</summary><p class="oracion-ej">My name is Rosa, and I live in Chicago with my two sons. I work at a hotel near the airport. The work is hard, but my coworkers are friendly. On Sundays we go to the park because my boys love soccer. I am studying for the GED because I want a better job.</p></details>"""

    sections = [("s1", "Add details to a sentence", s1), ("s2", "Join sentences: and, but, so, because", s2), ("s3", "Fix run-on sentences", s3), ("s4", "Write about yourself", s4)]
    homework = [("Grow a sentence.", "Start with <em>I study.</em> Add where, when, and why, one at a time. Write each new sentence."),
                ("Join them.", "Write three pairs of short sentences. Join each pair with and, but, or so."),
                ("Fix it.", "Fix these run-ons in two different ways: <em>The store was closed we went home. / My phone died I couldn't call.</em>"),
                ("Share it.", "Copy your text from the workshop and send it to a family member or your teacher.")]
    quiz = [
        ("Which sentence has the most details?", ["I work at a hotel on weekends.", "I work.", "I work at a hotel."], 0, {1: "It has only who + does what.", 2: "It says where, but not when."}, "<strong>I work at a hotel on weekends.</strong> It says where and when."),
        ("Which detail answers <strong>when</strong>?", ["after work", "at the store", "because it is cheap"], 0, {1: "That answers where.", 2: "That answers why."}, "<strong>after work</strong>."),
        ("Which word adds a <strong>similar</strong> idea?", ["and", "but", "so"], 0, {1: "but shows a difference.", 2: "so shows a result."}, "<strong>and</strong>."),
        ("Which word shows a <strong>result</strong>?", ["so", "but", "and"], 0, {1: "but shows a difference.", 2: "and adds a similar idea."}, "<strong>so</strong>."),
        ("Choose: <em>I was hungry, ___ I made a sandwich.</em>", ["so", "but", "because"], 0, {1: "Making a sandwich is not a surprise.", 2: "because gives a reason and has no comma before it."}, "<strong>so</strong>: the sandwich is the result."),
        ("Choose: <em>I made a sandwich ___ I was hungry.</em>", ["because", "so", "but"], 0, {1: "so would put the result after.", 2: "There is no difference here."}, "<strong>because</strong> gives the reason."),
        ("Which is a <strong>run-on</strong>?", ["My son is sick he has a fever.", "My son is sick. He has a fever.", "My son is sick, and he has a fever."], 0,
         {1: "That is two correct sentences.", 2: "That is joined correctly."}, "<strong>My son is sick he has a fever.</strong> Two sentences with nothing between them."),
        ("Which is the correct fix for <em>I called the clinic nobody answered</em>?", ["I called the clinic, but nobody answered.", "I called the clinic, nobody answered."], 0, {}, "Use a comma <strong>and</strong> a joining word."),
        ("Where does the comma go?", ["I like my job, but the hours are long.", "I like my job but, the hours are long."], 0, {}, "The comma goes <strong>before</strong> but."),
        ("“One sentence = one…”", ["main idea", "line of the page", "word"], 0, {1: "A sentence can be longer or shorter than a line.", 2: "Some sentences have many words."}, "<strong>main idea</strong>."),
    ]
    rows_r = [
        ("Details", "I add where, when, and why to my sentences.", "I add one detail sometimes.", "My sentences are very short (<a href=\"#s1\">review section 1</a>)."),
        ("Joining words", "I join sentences with a comma and and, but, or so, and use because.", "I join them but forget the comma.", "I am not sure which word to use (<a href=\"#s2\">review section 2</a>)."),
        ("Run-ons", "I find and fix run-on sentences.", "I find them but don't always fix them.", "They look fine to me (<a href=\"#s3\">review section 3</a>)."),
    ]
    closing = "<p>You can write clear, complete sentences. Next you will use your writing in real life: <strong>filling out a form</strong>, like a job application.</p>"
    glossary = [("Detail", "A word or phrase that tells more: where, when, what kind, why."), ("Joining word (conjunction)", "A word that joins ideas: and, but, so, because."),
                ("Run-on sentence", "Two or more sentences stuck together with no end mark and no joining word.")]
    connection = ("<p>You know what a sentence is and how to start and end it. Today you will write longer, clearer sentences and fix the most common sentence mistake.</p>"
                  "<p><strong>What you need:</strong> your notebook. In section 4 you will write on the screen.</p>")
    estd = LN.standards(["L.2.2", "L.2.4"], base=["W.3"])
    return C.pagina_leccion(N, LN.title(N), "Who, does what, where, when, and why: sentences that say something.", ["Writing", "Sentences"],
                            ["<strong>Add</strong> details to a sentence: where, when, what kind, why.", "<strong>Join</strong> sentences with and, but, so, and because.",
                             "<strong>Find and fix</strong> run-on sentences.", "<strong>Write</strong> a short text about yourself with complete sentences."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("7-2", LN.title("7-2")), glossary, P)


# ---------------------------------------------------------------- practice
def bank_detail():
    items = [("We eat dinner ___.", "where", "in the kitchen", ["at seven", "because we are hungry"]), ("She goes to class ___.", "when", "on Tuesday nights", ["at Truman College", "to learn English"]),
             ("I take the bus ___.", "why", "because I don't have a car", ["every morning", "on Lawrence Avenue"]), ("He works ___.", "where", "at a bakery", ["at night", "because he needs money"]),
             ("The kids play soccer ___.", "when", "after school", ["in the park", "because they love it"]), ("I called the doctor ___.", "why", "because my back hurt", ["yesterday", "at the clinic"]),
             ("My mother lives ___.", "where", "in Texas", ["since 2010", "with my sister"]), ("We go shopping ___.", "when", "on Saturdays", ["at the mall", "because prices are lower"])]
    return [{"enun": f"Which detail answers <strong>{q}</strong>? <em>{s}</em>", "ops": [ok] + w, "ok": 0, "pista": "where = a place; when = a time; why = a reason (often with because).",
             "exp": s.replace("___", f"<strong>{ok}</strong>")} for s, q, ok, w in items]


def bank_join():
    items = [("I was tired, ___ I finished my work.", "but"), ("The store had a sale, ___ I bought two coats.", "so"), ("My wife cooks, ___ I clean the kitchen.", "and"),
             ("I love my job, ___ the pay is low.", "but"), ("It was snowing, ___ the schools closed.", "so"), ("She speaks Spanish, ___ she is learning English.", "and"),
             ("I stayed home ___ I was sick.", "because"), ("The rent went up, ___ we moved.", "so"), ("He studied hard, ___ he didn't pass the first time.", "but"),
             ("We were late ___ the train stopped.", "because")]
    labels = ["and", "but", "so", "because"]
    return [{"enun": f"Choose the joining word: <em>{s}</em>", "ops": labels, "ok": labels.index(ok), "enOrden": True,
             "pista": "and = similar idea; but = difference or surprise; so = result; because = reason.", "exp": s.replace("___", f"<strong>{ok}</strong>")} for s, ok in items]


def bank_runon():
    items = [("The baby is asleep. Please be quiet.", "The baby is asleep please be quiet."), ("I lost my keys, so I called my wife.", "I lost my keys I called my wife."),
             ("The clinic opens at eight. I will be there early.", "The clinic opens at eight, I will be there early."), ("I like this job because the people are nice.", "I like this job the people are nice."),
             ("It's cold outside, so wear a coat.", "It's cold outside wear a coat."), ("My car broke down. I took the bus.", "My car broke down, I took the bus."),
             ("We have a test on Friday, and I need to study.", "We have a test on Friday I need to study."), ("The store is closed, but the pharmacy is open.", "The store is closed, the pharmacy is open.")]
    return [{"enun": "Which one is written correctly?", "ops": [ok, bad], "ok": 0, "exp": f"<strong>{ok}</strong> The other one is a run-on" + (" (a comma alone can't join two sentences)." if "," in bad else ".")} for ok, bad in items]


def bank_fix():
    items = [("My phone died I couldn't call.", "My phone died, so I couldn't call.", ["My phone died, I couldn't call.", "My phone died I couldn't, call."]),
             ("The bus was full we waited.", "The bus was full, so we waited.", ["The bus was full, we waited.", "The bus, was full we waited."]),
             ("I applied for the job I got an interview.", "I applied for the job. I got an interview.", ["I applied for the job, I got an interview.", "I applied for, the job I got an interview."]),
             ("She is sick she can't come.", "She is sick, so she can't come.", ["She is sick, she can't come.", "She is sick so, she can't come."]),
             ("We moved to Chicago we like it here.", "We moved to Chicago, and we like it here.", ["We moved to Chicago, we like it here.", "We moved, to Chicago we like it here."]),
             ("I studied all night I passed the test.", "I studied all night, and I passed the test.", ["I studied all night, I passed the test.", "I studied, all night I passed the test."])]
    return [{"enun": f"How do you fix this run-on? <em>{s}</em>", "ops": [ok] + w, "ok": 0, "pista": "Use a period, or a comma plus and, but, or so. A comma alone is not enough.", "exp": f"<strong>{ok}</strong>"} for s, ok, w in items]


def practice():
    mods = [
        ("details", "Add a detail", C.om("m1", "where, when, or why?")),
        ("join", "Choose the joining word", C.om("m2", "and, but, so, or because?")),
        ("run-on", "Correct or run-on?", C.om("m3", "Two sentences need a period, or a comma plus a joining word.")),
        ("fix", "Fix the run-on", C.om("m4", "Choose the correct fix.")),
    ]
    js = (C.js_datos("DE", bank_detail()) + C.js_datos("JO", bank_join()) + C.js_datos("RO", bank_runon()) + C.js_datos("FX", bank_fix()) +
          'creaBanco("m1", DE);\ncreaBanco("m2", JO);\ncreaBanco("m3", RO);\ncreaBanco("m4", FX);\n')
    return C.pagina_practica(N, LN.title(N), "Four activities · the exercises change every time · two tries on each one", mods, js)


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
