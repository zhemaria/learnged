# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 3 · Lesson 2.1 · Commas in series, introductions, and compound sentences.
All examples are written for this lesson.
Use: python3 tools/build_rla3_2_1.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
import rla34 as K

LN.level(3)
N = "2-1"


def lesson():
    P = C.Practicas()
    s1 = f"""<p>A <strong>series</strong> is a list of three or more things. Put a comma after each item except the last:</p>
{K.ok_bad("We need rice, beans, onions, and tomatoes.", "We need rice beans onions and tomatoes.")}
<p>The comma before <em>and</em> or <em>or</em> at the end of a list is called the <strong>serial comma</strong> (or Oxford comma). It is used on the GED and in most school and business writing, and it can prevent confusion:</p>
{K.text(["<em>I thanked my parents, Ana, and Luis.</em> → four or more people.", "<em>I thanked my parents, Ana and Luis.</em> → it can sound as if my parents <strong>are</strong> Ana and Luis."])}
{C.caja("ojo", "Two items: no comma", "<p><em>We need rice and beans.</em> Only two items, so no comma. Commas start at three.</p>")}
{P("Check", "Which is correct?", ["She cleaned, cooked, and did the laundry.", "She cleaned cooked and did the laundry.", "She cleaned, cooked, and, did the laundry."], 0,
   {1: "The series needs commas.", 2: "No comma after <em>and</em>."}, "A comma after each item except the last.")}"""

    s2 = f"""<p>Put a comma after an <strong>introductory</strong> word, phrase, or dependent clause, before the main part of the sentence begins:</p>
{C.tabla("Introductory elements", ["Kind", "Example"], [["A word", "<em>However, the clinic is closed on Sunday.</em> · <em>Yes, I can work Saturday.</em>"],
        ["A phrase", "<em>In the morning, I take my kids to school.</em> · <em>After a long day at work, I study for an hour.</em>"],
        ["A dependent clause", "<em>When the bell rings, the students leave.</em> (Lesson 1.1)"]])}
{C.caja("tip", "Listen for the pause", "<p>Read the sentence out loud. You usually pause after the introduction. That pause is where the comma goes. (Very short phrases like <em>Today we work</em> can skip the comma, but on the GED it is safer to use it.)</p>")}
{P("Check", "Where does the comma go? <em>During the storm the lights went out.</em>", ["after <em>storm</em>", "after <em>During</em>", "after <em>lights</em>"], 0,
   {1: "The introduction is the whole phrase.", 2: "That splits the subject from the verb."}, "<em>During the storm<strong>,</strong> the lights went out.</em>")}"""

    s3 = f"""<p>A <strong>compound sentence</strong> joins two independent clauses with a FANBOYS word (Lesson 1.3). Put the comma <strong>before</strong> the joining word:</p>
{K.ok_bad("I wanted to go, but I had to work.", "I wanted to go but, I had to work.")}
<p>But be careful: if the second part has <strong>no subject</strong>, it is not a second clause, and there is no comma.</p>
{C.tabla("Comma or no comma?", ["Sentence", "Why"], [["<em>She cooked dinner<strong>,</strong> and he washed the dishes.</em>", "Two subjects (she, he): two clauses → comma."],
        ["<em>She cooked dinner and washed the dishes.</em>", "One subject doing two things → <strong>no comma</strong>."]])}
{LN.puente('''<p>En español no se pone coma antes de «y» en una serie («arroz, frijoles y cebolla»). En inglés del GED <strong>sí</strong>: <em>rice, beans, and onions</em>. Es una de las diferencias que más se notan cuando un hispanohablante escribe en inglés.</p>''')}
{P("Check", "Which is correct?", ["Luis fixed the sink and painted the door.", "Luis fixed the sink, and painted the door.", "Luis fixed, the sink and painted the door."], 0,
   {1: "One subject, two verbs: no comma.", 2: "No."}, "One subject (Luis) doing two things: <strong>no comma</strong>.")}"""

    s4 = f"""<p>Add the missing commas. There are <strong>six</strong>.</p>
{K.text("On Saturday mornings my family goes to the farmers market. We buy apples peppers and fresh bread. My husband likes the honey but I prefer the jam. After we shop we eat breakfast at a small cafe and then we go to the park.", "Paragraph written for this lesson.")}
<details class="transc"><summary>Show the answer</summary>
{K.text("On Saturday mornings<strong>,</strong> my family goes to the farmers market. We buy apples<strong>,</strong> peppers<strong>,</strong> and fresh bread. My husband likes the honey<strong>,</strong> but I prefer the jam. After we shop<strong>,</strong> we eat breakfast at a small cafe<strong>,</strong> and then we go to the park.")}</details>"""

    sections = [("s1", "Commas in a series", s1), ("s2", "Commas after an introduction", s2), ("s3", "Commas in compound sentences", s3), ("s4", "Add the commas", s4)]
    homework = [("Lists.", "Write five sentences with a series of three or four items (food, chores, places)."), ("Introductions.", "Write five sentences that start with an introductory phrase: <em>In the evening, …</em>"),
                ("Compound.", "Write three compound sentences with a comma + <em>but</em>, <em>so</em>, or <em>and</em>, and three with one subject and two verbs (no comma)."),
                ("Read aloud.", "Read your sentences out loud and listen for the pauses.")]
    quiz = [
        ("How many items does a series have?", ["three or more", "two", "one"], 0, {1: "Two items need no comma.", 2: "No."}, "<strong>Three or more.</strong>"),
        ("Which is correct?", ["I speak Spanish, English, and some French.", "I speak Spanish English and some French.", "I speak Spanish, English and, some French."], 0, {1: "Missing commas.", 2: "The comma goes before <em>and</em>."}, "Serial comma before <em>and</em>."),
        ("Which is correct?", ["We need eggs and milk.", "We need eggs, and milk."], 0, {}, "Two items: <strong>no comma</strong>."),
        ("Which is correct?", ["After dinner, we watched a movie.", "After, dinner we watched a movie.", "After dinner we, watched a movie."], 0, {1: "No.", 2: "No."}, "Comma after the introduction."),
        ("Which is correct?", ["Yes, the office is open.", "Yes the office, is open."], 0, {}, "Comma after <em>Yes</em>."),
        ("Which is correct?", ["The car is old, but it runs well.", "The car is old but, it runs well."], 0, {}, "The comma goes <strong>before</strong> <em>but</em>."),
        ("Which is correct?", ["Ana took the test and passed it.", "Ana took the test, and passed it."], 0, {}, "One subject, two verbs: no comma."),
        ("Which is correct?", ["Ana took the test, and she passed it.", "Ana took the test and, she passed it."], 0, {}, "Two clauses: comma before <em>and</em>."),
        ("The comma before the last <em>and</em> in a list is called…", ["the serial comma", "the comma splice", "the apostrophe"], 0, {1: "That is an error.", 2: "No."}, "The <strong>serial</strong> (Oxford) comma."),
        ("Which is correct?", ["If you are sick, stay home.", "If you are sick stay, home."], 0, {}, "Comma after the dependent clause."),
    ]
    rows_r = [("Series", "I put commas in a series, with the serial comma.", "I forget the last comma.", "I am not sure (<a href=\"#s1\">review section 1</a>)."),
              ("Introductions", "I put a comma after introductory words, phrases, and clauses.", "I forget sometimes.", "I am not sure (<a href=\"#s2\">review section 2</a>)."),
              ("Compound sentences", "I know when to put a comma before and/but/so.", "I confuse two clauses with two verbs.", "I am not sure (<a href=\"#s3\">review section 3</a>).")]
    closing = "<p>You know three comma rules. Next lesson: commas around <strong>extra information</strong>, the trickiest comma rule on the GED.</p>"
    glossary = [("Series", "A list of three or more items."), ("Serial comma", "The comma before <em>and</em> or <em>or</em> at the end of a list."),
                ("Introductory element", "A word, phrase, or clause that comes before the main part of the sentence."), ("Compound sentence", "Two independent clauses joined by a FANBOYS word.")]
    connection = "<p>Topic 1 taught you how to build sentences. Topic 2 is about punctuation. Today: three comma rules you will use every day.</p><p><strong>What you need:</strong> your notebook.</p>"
    estd = LN.standards(["L.2.4"])
    return C.pagina_leccion(N, LN.title(N), "Three rules for the comma.", ["Language", "Punctuation"],
                            ["<strong>Use</strong> commas in a series.", "<strong>Use</strong> commas after introductory elements.", "<strong>Decide</strong> when a compound sentence needs a comma."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("2-2", LN.title("2-2")), glossary, P)


def practice():
    b1 = [K.gaps(["We visited Texas", (",", ["(no mark)", ";"]), " Arizona", (",", ["(no mark)", ";"]), " and California."], "Commas after each item, including the serial comma."),
          K.gaps(["Bring your ID", (",", ["(no mark)", ";"]), " a pen", (",", ["(no mark)", ";"]), " and your letter."], "<em>Bring your ID, a pen, and your letter.</em>"),
          K.gaps(["I need a hammer", ("(no mark)", [","]), " and some nails."], "Only two items: no comma."),
          K.gaps(["The kids washed", (",", ["(no mark)", ";"]), " dried", (",", ["(no mark)", ";"]), " and put away the dishes."], "Three verbs in a series."),
          K.gaps(["You can pay with cash", (",", ["(no mark)", ";"]), " a card", (",", ["(no mark)", ";"]), " or a check."], "Serial comma before <em>or</em>.")]
    b2 = K.mc([("Which is correct?", "In the summer, we visit my grandmother.", ["In the summer we, visit my grandmother.", "In, the summer we visit my grandmother."], "Comma after the introductory phrase."),
               ("Which is correct?", "Unfortunately, the bus was canceled.", ["Unfortunately the bus, was canceled.", "Unfortunately the bus was, canceled."], "Comma after the introductory word."),
               ("Which is correct?", "As soon as I get paid, I will pay you back.", ["As soon as I get paid I, will pay you back.", "As soon as, I get paid I will pay you back."], "Comma after the dependent clause."),
               ("Which is correct?", "No, I don't need a receipt.", ["No I don't, need a receipt.", "No I don't need, a receipt."], "Comma after <em>No</em>."),
               ("Which is correct?", "To get to the clinic, take the number 9 bus.", ["To get to the clinic take, the number 9 bus.", "To get, to the clinic take the number 9 bus."], "Comma after the introductory phrase."),
               ("Which is correct?", "Before the interview, she practiced her answers.", ["Before the interview she, practiced her answers.", "Before, the interview she practiced her answers."], "Comma after the introduction.")], "Find where the introduction ends.")
    kinds = ["needs a comma before the joining word", "no comma (one subject, two verbs)"]
    items = [("The baby cried all night and I didn't sleep.", 0), ("The baby cried all night and kept us awake.", 1), ("I called but nobody answered.", 0), ("He called the office but didn't leave a message.", 1),
             ("We can eat at home or we can go out.", 0), ("We can eat at home or go out.", 1), ("She studied for weeks so she felt ready.", 0), ("She studied for weeks and felt ready.", 1)]
    b3 = K.labels([(f"<em>{s}</em>", k, ("Two subjects: two clauses, so put a comma before the joining word." if k == 0 else "One subject doing two things: no comma.")) for s, k in items], kinds,
                  "Look for a subject after the joining word.")
    return K.practice(N, [("series", "Commas in a series", "Choose from each menu (“(no mark)” means nothing goes there).", "gaps", b1),
                          ("intro", "Commas after an introduction", "Choose the correct sentence.", "om", b2),
                          ("compound", "Two clauses or two verbs?", "Is there a subject after <em>and, but, or, so</em>?", "om", b3)])


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
