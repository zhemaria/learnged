# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 3 · Lesson 2.2 · Commas with extra information.
All examples are written for this lesson.
Use: python3 tools/build_rla3_2_2.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
import rla34 as K

LN.level(3)
N = "2-2"


def lesson():
    P = C.Practicas()
    s1 = f"""<p>Some words in a sentence give <strong>extra information</strong>: you could take them out and the sentence would still be complete and mean the same thing. Extra information goes <strong>between commas</strong>, like an aside.</p>
{K.text(["<em>My neighbor<strong>, a retired nurse,</strong> checks on my mother every day.</em>", "Take it out: <em>My neighbor checks on my mother every day.</em> → still complete, same meaning. So: commas."])}
<p>A noun phrase that renames the noun next to it is called an <strong>appositive</strong>: <em>a retired nurse</em> renames <em>my neighbor</em>.</p>
{C.tabla("Appositives", ["Sentence", "The appositive renames…"], [["<em>Chicago<strong>, the third-largest city in the country,</strong> has many free museums.</em>", "Chicago"],
        ["<em>We met Dr. Park<strong>, our new doctor</strong>.</em>", "Dr. Park (at the end: one comma, then the period)"]])}
{C.caja("ojo", "Two commas, not one", "<p>Extra information in the middle of a sentence needs a comma <strong>before and after</strong> it. A common GED error has only one: ✗ <em>My neighbor, a retired nurse checks on my mother.</em></p>")}
{P("Check", "Which is correct?", ["Mr. Ruiz, my English teacher, is from Peru.", "Mr. Ruiz, my English teacher is from Peru.", "Mr. Ruiz my English teacher, is from Peru."], 0,
   {1: "Missing the second comma.", 2: "Missing the first comma."}, "Commas <strong>before and after</strong> the appositive.")}"""

    s2 = f"""<p>Clauses with <strong>who</strong> and <strong>which</strong> can also be extra information. The question is always the same: <strong>Do I need it to know who or what I am talking about?</strong></p>
{C.tabla("Essential or extra?", ["Sentence", "Need it?", "Commas?"], [["<em>The workers <strong>who finished the training</strong> got a raise.</em>", "Yes: it tells <strong>which</strong> workers (only those).", "No commas"],
        ["<em>My father<strong>, who finished the training,</strong> got a raise.</em>", "No: I have only one father. It is extra.", "Commas"],
        ["<em>The bus <strong>that goes downtown</strong> is late.</em>", "Yes: it tells which bus.", "No commas (and use <em>that</em>)"],
        ["<em>The 9 bus<strong>, which goes downtown,</strong> is late.</em>", "No: “the 9 bus” already tells which one.", "Commas (and use <em>which</em>)"]])}
{C.caja("tip", "that vs. which", "<p>In American English: <strong>that</strong> for essential information, no commas. <strong>which</strong> for extra information, with commas.</p>")}
{P("Check", "Which needs commas?", ["My mother who lives in Texas is visiting us.", "Students who arrive late must sign in.", "The car that I bought is blue."], 0,
   {1: "It tells which students: essential.", 2: "It tells which car: essential."}, "<em>My mother<strong>,</strong> who lives in Texas<strong>,</strong> is visiting us.</em> You have only one mother: the clause is extra.")}"""

    s3 = f"""<p>Other extra words also go between commas:</p>
{C.tabla("More extra information", ["Kind", "Example"], [["Words that interrupt", "<em>The test<strong>, however,</strong> is not easy.</em> · <em>This plan<strong>, I think,</strong> will work.</em>"],
        ["Names of people you speak to", "<em><strong>Maria,</strong> please close the door.</em> · <em>Thank you<strong>, Dr. Lee</strong>.</em>"],
        ["Dates and places", "<em>On July 4<strong>,</strong> 1776<strong>,</strong> the Declaration was signed.</em> · <em>She lives in Austin<strong>,</strong> Texas<strong>,</strong> with her son.</em>"]])}
{LN.puente('''<p>En español, las explicativas también van entre comas («Mi padre, que terminó el curso, recibió un aumento»), así que la idea ya la conoce. Lo nuevo en inglés es elegir <em>which</em> (con comas) o <em>that</em> (sin comas), y la coma después del año y del estado: <em>Austin, Texas, is…</em></p>''')}
{P("Check", "Which is correct?", ["Thank you, Ms. Kim, for your help.", "Thank you Ms. Kim for your help.", "Thank you, Ms. Kim for your help."], 0,
   {1: "The name needs commas.", 2: "Missing the second comma."}, "The name of the person you speak to goes between commas.")}"""

    s4 = f"""<p>Add commas where the information is extra. Leave essential information alone. (Five commas are missing.)</p>
{K.text("Our community center which opened in 2019 offers free GED classes. The teacher Ms. Alvarez has taught for twenty years. Students who miss two classes in a row get a phone call. The classroom that is on the second floor has new computers.", "Paragraph written for this lesson.")}
<details class="transc"><summary>Show the answer</summary>
{K.text("Our community center<strong>,</strong> which opened in 2019<strong>,</strong> offers free GED classes. The teacher<strong>,</strong> Ms. Alvarez<strong>,</strong> has taught for twenty years. Students who miss two classes in a row get a phone call. The classroom that is on the second floor has new computers.")}
<p>(Some writers leave <em>The teacher Ms. Alvarez</em> without commas when the school has many teachers and the name tells which one. Both can be correct; on the GED, look at the context.)</p></details>"""

    sections = [("s1", "Appositives", s1), ("s2", "who, which, and that", s2), ("s3", "Interrupters, names, dates, and places", s3), ("s4", "Add the commas", s4)]
    homework = [("People.", "Write five sentences about people you know with an appositive: <em>My cousin, a mechanic, …</em>"),
                ("Essential or extra.", "Write two sentences with <em>who</em>: one essential (no commas), one extra (commas)."), ("Places.", "Write your city and state in a sentence, with both commas."),
                ("Find them.", "Find three sentences with extra information between commas in a news article.")]
    quiz = [
        ("Extra information in the middle of a sentence needs…", ["a comma before and after it", "one comma", "no commas"], 0, {1: "One is not enough.", 2: "It needs commas."}, "Commas <strong>before and after</strong>."),
        ("An appositive is…", ["a noun phrase that renames a noun", "a verb", "a comma splice"], 0, {1: "No.", 2: "No."}, "A phrase that <strong>renames</strong>."),
        ("Which is correct?", ["Rosa, my best friend, lives in Miami.", "Rosa, my best friend lives in Miami."], 0, {}, "Two commas."),
        ("Which is correct?", ["People who exercise sleep better.", "People, who exercise, sleep better."], 0, {}, "Essential: it tells which people. No commas."),
        ("Which is correct?", ["My husband, who works nights, sleeps in the morning.", "My husband who works nights sleeps in the morning."], 0, {}, "You have one husband: extra → commas."),
        ("For essential information, American English uses…", ["that", "which"], 0, {}, "<strong>that</strong>, without commas."),
        ("Which is correct?", ["The store, which is on Main Street, closes at nine.", "The store, that is on Main Street, closes at nine."], 0, {}, "Extra information with commas: <strong>which</strong>."),
        ("Which is correct?", ["The flu shot is free, however, you need an appointment.", "The flu shot is free; however, you need an appointment."], 1, {}, "<em>however</em> between two sentences needs a semicolon before it. Between commas it only works inside one sentence."),
        ("Which is correct?", ["We moved to Denver, Colorado, in May.", "We moved to Denver, Colorado in May."], 0, {}, "A comma after the state too."),
        ("Which is correct?", ["Luis, can you help me?", "Luis can you help me?"], 0, {}, "Comma after the name of the person you speak to."),
    ]
    rows_r = [("Appositives", "I put two commas around an appositive.", "I forget the second comma.", "I am not sure (<a href=\"#s1\">review section 1</a>)."),
              ("Essential or extra", "I know when a who/which clause needs commas.", "I confuse them sometimes.", "I am not sure (<a href=\"#s2\">review section 2</a>)."),
              ("Other commas", "I use commas with names, dates, places, and interrupters.", "I know some of them.", "I am not sure (<a href=\"#s3\">review section 3</a>).")]
    closing = "<p>You know the comma rules the GED tests. Next: <strong>capital letters and apostrophes</strong>, and the traps that catch many test takers.</p>"
    glossary = [("Appositive", "A noun phrase that renames the noun next to it."), ("Essential information", "Words you need to know who or what; no commas."),
                ("Extra (nonessential) information", "Words you could take out without changing the meaning; between commas."), ("Interrupter", "A word or phrase that breaks into a sentence: however, I think, of course.")]
    connection = "<p>You know the basic comma rules. Today you will learn the comma rule that depends on meaning: extra information.</p><p><strong>What you need:</strong> your notebook.</p>"
    estd = LN.standards(["L.2.4"])
    return C.pagina_leccion(N, LN.title(N), "Could you take it out? Then put it between commas.", ["Language", "Punctuation"],
                            ["<strong>Put</strong> commas around appositives.", "<strong>Decide</strong> whether a who/which/that clause is essential.", "<strong>Use</strong> commas with names, dates, places, and interrupters."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("2-3", LN.title("2-3")), glossary, P)


def practice():
    b1 = K.mc([("Which is correct?", "Our landlord, Mr. Diaz, fixed the heater.", ["Our landlord, Mr. Diaz fixed the heater.", "Our landlord Mr. Diaz, fixed the heater."], "Two commas around the appositive."),
               ("Which is correct?", "Texas, the second-largest state, has many cities.", ["Texas, the second-largest state has many cities.", "Texas the second-largest state, has many cities."], "Two commas."),
               ("Which is correct?", "I talked to Ana, the manager.", ["I talked to Ana, the manager,.", "I talked, to Ana the manager."], "At the end: one comma, then the period."),
               ("Which is correct?", "The library, a big brick building, is next to the park.", ["The library, a big brick building is next to the park.", "The library a big brick building, is next to the park."], "Two commas."),
               ("Which is correct?", "Spanish, my first language, helps me with English words.", ["Spanish, my first language helps me with English words.", "Spanish my first language, helps me with English words."], "Two commas.")], "Find the beginning and the end of the extra information.")
    kinds = ["essential: no commas", "extra: commas"]
    items = [("The man who called you left a message.", 0), ("My grandmother who is 90 still cooks every day.", 1), ("Students who pass the test get a certificate.", 0),
             ("The Statue of Liberty which is in New York was a gift from France.", 1), ("The book that you lent me is great.", 0), ("My boss who is very kind gave me Friday off.", 1),
             ("Cars that are parked here will be towed.", 0), ("Our son who lives in Ohio calls every Sunday.", 1)]
    b2 = K.labels([(f"<em>{s}</em>", k, ("It tells which one: essential, no commas." if k == 0 else "We already know who or what: extra, so it goes between commas.")) for s, k in items], kinds,
                  "Do you need the clause to know who or what?")
    b3 = [K.gaps(["The test", (", however,", [" however", ", however"]), " is shorter than I thought."], "An interrupter between two commas."),
          K.gaps(["We moved to Phoenix", (", Arizona,", [" Arizona", ", Arizona"]), " last year."], "Commas before and after the state."),
          K.gaps(["The phone", (" that", [", which", ", that"]), " I bought last week is broken."], "Essential: <strong>that</strong>, no commas."),
          K.gaps(["Lake Michigan", (", which", [" that", " which"]), " is very cold, is beautiful in summer."], "Extra: <strong>, which</strong>."),
          K.gaps([("Doctor,", ["Doctor", "Doctor;"]), " how long will it take?"], "Comma after the name of the person you speak to.")]
    return K.practice(N, [("appositive", "Appositives", "Choose the correct sentence.", "om", b1),
                          ("essential", "Essential or extra?", "Do you need it to know who or what?", "om", b2),
                          ("gaps", "Complete with the right punctuation", "Choose from each menu.", "gaps", b3)])


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
