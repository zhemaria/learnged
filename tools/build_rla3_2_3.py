# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 3 · Lesson 2.3 · Capital letters, apostrophes, and other punctuation traps.
All examples are written for this lesson.
Use: python3 tools/build_rla3_2_3.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
import rla34 as K

LN.level(3)
N = "2-3"


def lesson():
    P = C.Practicas()
    s1 = f"""<p>English uses <strong>capital letters</strong> for the first word of a sentence and for <strong>proper nouns</strong>: the names of specific people, places, and things.</p>
{C.tabla("Capitalize or not?", ["Capitalize (specific name)", "Lowercase (general word)"], [["<em>Truman College</em>", "<em>a college</em>"], ["<em>Lake Michigan</em>", "<em>a lake</em>"],
        ["<em>Aunt Rosa</em>, <em>Mom</em> (used as a name: <em>Call Mom.</em>)", "<em>my aunt</em>, <em>my mom</em>"], ["<em>Doctor Lee</em>, <em>President Lincoln</em>", "<em>the doctor</em>, <em>the president of the club</em>"],
        ["<em>Monday, July, Thanksgiving</em>", "<em>summer, winter</em> (seasons)"], ["<em>English, Spanish, Mexican, Catholic</em>", "<em>math, science</em> (school subjects, except languages)"],
        ["<em>the Midwest</em> (a region)", "<em>drive north</em> (a direction)"]])}
{LN.puente('''<p>Aquí el inglés y el español son muy distintos. En inglés llevan mayúscula los <strong>días, los meses, los idiomas y las nacionalidades</strong>: <em>Monday, July, Spanish, Mexican</em>. En español no («lunes, julio, español, mexicano»). Y el pronombre <strong>I</strong> siempre va en mayúscula, aunque esté en medio de la oración.</p>''')}
{P("Check", "Which is correct?", ["My aunt moved to Florida in June.", "My Aunt moved to Florida in june.", "my aunt moved to florida in June."], 0,
   {1: "<em>aunt</em> after <em>my</em> is general; months are capitalized.", 2: "The first word and <em>Florida</em> need capitals."}, "<strong>My aunt moved to Florida in June.</strong>")}"""

    s2 = f"""<p>In titles of books, articles, movies, and organizations, capitalize the <strong>important</strong> words. Small words (<em>a, an, the, and, but, or, of, in, on, to, for</em>) stay lowercase unless they are first:</p>
{K.ok_bad("<em>The Story of an Hour</em> · <em>Department of Labor</em>", "<em>The Story Of An Hour</em> · <em>department of labor</em>")}
{P("Check", "Which title is capitalized correctly?", ["A Guide to the GED Test", "A Guide To The GED Test", "a guide to the GED test"], 0, {1: "<em>to</em> and <em>the</em> are small words.", 2: "Capitalize the important words."}, "<strong>A Guide to the GED Test</strong>.")}"""

    s3 = f"""<p>The <strong>apostrophe</strong> has two jobs (you learned them in Level 2): <strong>possession</strong> (<em>Maria's car, the workers' lounge</em>) and <strong>contractions</strong> (<em>it's = it is, don't = do not</em>). The GED tests the confusing pairs:</p>
{C.tabla("The apostrophe traps", ["Contraction (apostrophe)", "Possessive (no apostrophe)"], [["<em>it's</em> = it is / it has", "<em>its</em>: <em>The company changed its name.</em>"],
        ["<em>you're</em> = you are", "<em>your</em>: <em>your car</em>"], ["<em>they're</em> = they are", "<em>their</em>: <em>their house</em>"], ["<em>who's</em> = who is", "<em>whose</em>: <em>Whose coat is this?</em>"]])}
{C.caja("tip", "The expand test", "<p>Read the word as two words. <em>The dog wagged it is tail</em> makes no sense, so it is <em>its</em>. <em>It is raining</em> makes sense, so it is <em>it's</em>.</p>")}
{P("Check", "Choose: <em>The store will change ___ hours next week.</em>", ["its", "it's"], 0, {1: "The store will change it is hours? No."}, "<strong>its</strong>: possessive.")}"""

    s4 = f"""<p>Other punctuation marks you will see on the GED:</p>
{C.tabla("More punctuation", ["Mark", "Use", "Example"], [["Colon <strong>:</strong>", "after a complete sentence, to introduce a list or an explanation", "<em>Bring three things: your ID, a pen, and your letter.</em>"],
        ["Quotation marks <strong>“ ”</strong>", "around someone's exact words; the period and comma go <strong>inside</strong>", "<em>The nurse said, “Please wait here.”</em>"],
        ["Question mark <strong>?</strong>", "only for direct questions", "<em>Where is the office?</em> but <em>I asked where the office is.</em>"]])}
{C.caja("ojo", "Colon trap", "<p>Don't put a colon right after a verb or a preposition: ✗ <em>We need: eggs, milk, and bread.</em> ✓ <em>We need eggs, milk, and bread.</em> ✓ <em>We need three things: eggs, milk, and bread.</em></p>")}
{P("Check", "Which is correct?", ["She asked when the bus leaves.", "She asked when the bus leaves?", "She asked, when does the bus leave."], 0,
   {1: "It is not a direct question.", 2: "Mixed: an indirect question doesn't use question order."}, "An indirect question ends with a <strong>period</strong>.")}"""

    sections = [("s1", "Capital letters", s1), ("s2", "Capitals in titles", s2), ("s3", "Apostrophe traps", s3), ("s4", "Colons, quotation marks, and question marks", s4)]
    homework = [("My world in capitals.", "Write ten proper nouns from your life (your school, street, church, a store, a holiday) and the general word for each."),
                ("Pairs.", "Write a sentence for each: its/it's, your/you're, their/they're, whose/who's."),
                ("Titles.", "Write the titles of three books, movies, or songs you like with correct capitals."), ("Quotes.", "Write two sentences with someone's exact words in quotation marks.")]
    quiz = [
        ("Which is correct?", ["We have class on Monday and Wednesday.", "We have class on monday and wednesday."], 0, {}, "Days are capitalized in English."),
        ("Which is correct?", ["She speaks Spanish and English.", "She speaks spanish and english."], 0, {}, "Languages are capitalized."),
        ("Which is correct?", ["I love the fall.", "I love the Fall."], 0, {}, "Seasons are lowercase."),
        ("Which is correct?", ["I called my doctor.", "I called my Doctor."], 0, {}, "<em>my doctor</em> is general."),
        ("Which is correct?", ["We drove south to visit Grandma.", "We drove South to visit grandma."], 0, {}, "Direction: lowercase. <em>Grandma</em> used as a name: capital."),
        ("Choose: <em>___ going to rain today.</em>", ["It's", "Its"], 0, {}, "<strong>It's</strong> = It is."),
        ("Choose: <em>Is this ___ jacket?</em>", ["your", "you're"], 0, {}, "<strong>your</strong>: possessive."),
        ("Choose: <em>___ phone is ringing?</em>", ["Whose", "Who's"], 0, {}, "<strong>Whose</strong>: possessive."),
        ("Which is correct?", ["You need two things: a photo and a form.", "You need: a photo and a form."], 0, {}, "A colon comes after a complete sentence."),
        ("Which is correct?", ["He said, “I'll be there.”", "He said, “I'll be there”."], 0, {}, "In American English, the period goes <strong>inside</strong> the quotation marks."),
    ]
    rows_r = [("Capitals", "I capitalize proper nouns, days, months, and languages.", "I forget some.", "I am not sure (<a href=\"#s1\">review section 1</a>)."),
              ("Apostrophes", "I use its/it's, your/you're, their/they're correctly.", "I confuse them sometimes.", "I am not sure (<a href=\"#s3\">review section 3</a>)."),
              ("Other marks", "I use colons, quotation marks, and question marks correctly.", "I know some rules.", "I am not sure (<a href=\"#s4\">review section 4</a>).")]
    closing = "<p>Topic 2 is complete. You now edit sentences like a GED reader. Topic 3 moves from punctuation to <strong>words</strong>: roots, word choice, and tone.</p>"
    glossary = [("Proper noun", "The name of a specific person, place, or thing; it takes a capital letter."), ("Contraction", "Two words joined with an apostrophe: it's, don't."),
                ("Colon", "The mark : that introduces a list or explanation after a complete sentence."), ("Indirect question", "A question reported inside a statement; it ends with a period.")]
    connection = "<p>You know the comma rules. Today you will review capital letters and apostrophes, and learn three more marks.</p><p><strong>What you need:</strong> your notebook.</p>"
    estd = LN.standards(["L.2.1", "L.2.3", "L.1.1", "L.2.4"])
    return C.pagina_leccion(N, LN.title(N), "Small marks, big differences.", ["Language", "Punctuation"],
                            ["<strong>Capitalize</strong> proper nouns, titles, days, months, and languages.", "<strong>Choose</strong> correctly between its/it's, your/you're, their/they're, whose/who's.",
                             "<strong>Use</strong> colons, quotation marks, and question marks correctly."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("3-1", LN.title("3-1")), glossary, P)


def practice():
    b1 = K.mc([("Which is correct?", "My cousin works at Mercy Hospital.", ["My Cousin works at Mercy hospital.", "my cousin works at mercy hospital."], "<em>Mercy Hospital</em> is a name; <em>my cousin</em> is general."),
               ("Which is correct?", "Thanksgiving is in November.", ["thanksgiving is in november.", "Thanksgiving is in november."], "Holidays and months are capitalized."),
               ("Which is correct?", "Our family is Mexican and Catholic.", ["Our family is mexican and catholic.", "Our Family is Mexican and Catholic."], "Nationalities and religions: capitals."),
               ("Which is correct?", "I am taking math and English this spring.", ["I am taking Math and English this Spring.", "I am taking math and english this spring."], "Subjects lowercase except languages; seasons lowercase."),
               ("Which is correct?", "Last week Mom and I visited the Grand Canyon.", ["Last week mom and i visited the grand canyon.", "Last Week Mom and I visited the Grand canyon."], "<em>Mom</em> as a name, <em>I</em>, and the name of the place."),
               ("Which is correct?", "We read “The Gift of the Magi” in class.", ["We read “The Gift Of The Magi” in class.", "We read “the gift of the magi” in class."], "Small words in titles stay lowercase.")], "Is it a specific name or a general word?")
    pairs = [("___ late; let's go.", "It's", "Its", "It is late."), ("The dog hurt ___ paw.", "its", "it's", "Possessive."), ("___ welcome to join us.", "You're", "Your", "You are welcome."),
             ("Please sign ___ name here.", "your", "you're", "Possessive."), ("The kids left ___ bikes outside.", "their", "they're", "Possessive."), ("___ coming at six.", "They're", "Their", "They are coming."),
             ("___ turn is it?", "Whose", "Who's", "Possessive."), ("___ at the door?", "Who's", "Whose", "Who is at the door?")]
    b2 = K.mc([(f"Choose: <em>{s}</em>", ok, [bad], f"<strong>{ok}</strong>. {why}") for s, ok, bad, why in pairs], "Read it as two words. Does it make sense?")
    b3 = K.mc([("Which is correct?", "Bring the following: a photo, a bill, and your ID.", ["Bring: a photo, a bill, and your ID.", "Bring the following, a photo: a bill, and your ID."], "A colon after a complete sentence."),
               ("Which is correct?", "The sign said, “No parking.”", ["The sign said, “No parking”.", "The sign said “No parking.”."], "The period goes inside."),
               ("Which is correct?", "I wonder if the store is open.", ["I wonder if the store is open?", "I wonder, is the store open."], "Indirect question: period."),
               ("Which is correct?", "Can you tell me where the exit is?", ["Can you tell me where is the exit?", "Can you tell me, where the exit is."], "The question is <em>Can you tell me…?</em>; inside, use statement order: <em>where the exit is</em>."),
               ("Which is correct?", "We need two things: time and money.", ["We need: time and money.", "We need two things, time: and money."], "Colon after a complete sentence.")], "Look at what comes before the mark.")
    return K.practice(N, [("capitals", "Capital letters", "Specific name or general word?", "om", b1),
                          ("apostrophes", "Apostrophe pairs", "Read it as two words.", "om", b2),
                          ("marks", "Colons, quotes, and questions", "Choose the correct sentence.", "om", b3)])


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
