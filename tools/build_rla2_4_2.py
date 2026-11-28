# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 2 · Lesson 4.2 · Possessives: my, your, their, and 's.
Use: python3 tools/build_rla2_4_2.py
"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C

LN.level(2)
N = "4-2"

APOS = [("the car of my brother (one brother)", "my brother's car", ["my brothers car", "my brothers' car"]),
        ("the toys of the children", "the children's toys", ["the childrens' toys", "the childrens toys"]),
        ("the office of the doctor", "the doctor's office", ["the doctors office", "the doctor office's"]),
        ("the cars of my brothers (two brothers)", "my brothers' cars", ["my brother's cars", "my brothers cars'"]),
        ("the name of the company", "the company's name", ["the companys name", "the company name's"]),
        ("the uniforms of the workers", "the workers' uniforms", ["the worker's uniforms", "the workers uniform's"]),
        ("the house of Maria", "Maria's house", ["Marias house", "Maria house's"]),
        ("the room of the women", "the women's room", ["the womens' room", "the womens room"])]


def lesson():
    P = C.Practicas()
    s1 = f"""<p><strong>Possessive</strong> words show who <strong>owns</strong> something or who it belongs to.</p>
{C.tabla("Possessive words", ["Pronoun", "Before a noun", "Alone (no noun after it)"], [["I", "my car", "It's mine."], ["you", "your car", "It's yours."], ["he", "his car", "It's his."],
        ["she", "her car", "It's hers."], ["it", "its color", "—"], ["we", "our car", "It's ours."], ["they", "their car", "It's theirs."]])}
{C.caja("ojo", "No apostrophe here", "<p>Possessive pronouns <strong>never</strong> have an apostrophe: <em>its, yours, hers, ours, theirs</em>. <em>It's</em> with an apostrophe means <em>it is</em> (Lesson 4.3).</p>")}
{LN.puente('''<p>En español «su» sirve para todo: su carro (de él, de ella, de ellos, de usted). En inglés hay que elegir según <strong>quién es el dueño</strong>, no según la cosa:</p>
<ul><li>de él → <strong>his</strong>: <em>Luis and his daughter</em> (su hija, de Luis).</li><li>de ella → <strong>her</strong>: <em>Ana and her son</em> (su hijo, de Ana).</li>
<li>de ellos → <strong>their</strong>: <em>the Garcías and their house</em>.</li><li>de una cosa → <strong>its</strong>: <em>The store changed its hours</em>.</li></ul>
<p>Un error típico es «<em>Ana and his son</em>» porque «hijo» es masculino. ¡Pero el dueño es Ana!</p>''')}
{P("Check", "Choose: <em>Maria lives with ___ two sons.</em>", ["her", "his", "their"], 0, {1: "The owner is Maria, a woman.", 2: "The owner is one person."}, "<strong>her</strong>: the owner is Maria.")}"""

    s2 = f"""<p>To show that a <strong>noun</strong> owns something, add an <strong>apostrophe</strong> (’) and <strong>s</strong>:</p>
{C.tabla("Adding 's", ["Owner", "Rule", "Example"], [["One person or thing", "add <strong>'s</strong>", "my brother<strong>'s</strong> car, the company<strong>'s</strong> name"],
        ["More than one, ending in s", "add only <strong>'</strong>", "my brothers<strong>'</strong> cars, the workers<strong>'</strong> uniforms"],
        ["More than one, NOT ending in s", "add <strong>'s</strong>", "the children<strong>'s</strong> toys, the women<strong>'s</strong> room"]])}
{LN.puente('''<p>El español dice «el carro <strong>de</strong> mi hermano»; el inglés pone primero al dueño con 's: <em>my brother<strong>'s</strong> car</em>. Fíjese en el orden: <strong>dueño + 's + cosa</strong>.</p>''')}
{P("Check", "How do you write “la oficina del doctor”?", ["the doctor's office", "the office's doctor", "the doctors office"], 0,
   {1: "The owner goes first.", 2: "You need the apostrophe."}, "<strong>the doctor's office</strong>.")}"""

    s3 = f"""<p>The most common mistake is putting an apostrophe on a word that is just <strong>plural</strong> (more than one), not possessive:</p>
<p class="oracion-ej" style="background:#fff8e1">✗ Fresh apple's for sale. ✗ We have two car's. ✗ The Garcia's live here.</p>
<p class="oracion-ej" style="background:#e8f5e9">✓ Fresh apples for sale. ✓ We have two cars. ✓ The Garcias live here.</p>
{C.caja("tip", "Ask: does it own something?", "<p>Before you write an apostrophe, ask: is there something that belongs to this word right after it? <em>my sister's phone</em>: yes, the phone belongs to her. <em>my sisters live in Texas</em>: no, nothing belongs to them; it's just more than one sister.</p>")}
{P("Check", "Which is correct?", ["The tomatoes are on sale.", "The tomato's are on sale."], 0, {}, "<strong>tomatoes</strong>: plural, nothing belongs to them, so no apostrophe.")}"""

    s4 = f"""<p>Fix the possessives in this short note. There are <strong>five</strong> mistakes.</p>
<p class="oracion-ej" style="background:#fff8e1">Ana and his husband are looking for a new apartment. There current apartment is too small for they're three kids. The kids bedroom has no window. The building's elevator is broken, and it's door doesn't close.</p>
<details class="transc"><summary>Show the answer</summary><p class="oracion-ej" style="background:#e8f5e9">Ana and <strong>her</strong> husband are looking for a new apartment. <strong>Their</strong> current apartment is too small for <strong>their</strong> three kids. The <strong>kids'</strong> bedroom has no window. The building's elevator is broken, and <strong>its</strong> door doesn't close.</p>
<p>(<em>The building's</em> was already correct.)</p></details>"""

    sections = [("s1", "my, your, his, her, its, our, their", s1), ("s2", "The apostrophe: 's and s'", s2), ("s3", "Plural is not possessive", s3), ("s4", "Fix the note", s4)]
    homework = [("Family.", "Write five sentences about your family with his, her, and their: <em>My sister and her husband…</em>"),
                ("Owners.", "Write five phrases with 's: my mother's kitchen, the doctor's name…"),
                ("Signs.", "Look at signs and menus. Find one with a wrong apostrophe (<em>taco's</em>, <em>apple's</em>) and fix it."),
                ("Plural or owner?", "Write three plurals and three possessives with the same words: <em>workers / workers'</em>.")]
    quiz = [
        ("Choose: <em>Luis and ___ wife have a store.</em>", ["his", "her"], 0, {}, "<strong>his</strong>: the owner is Luis."),
        ("Choose: <em>The kids forgot ___ coats.</em>", ["their", "there", "they're"], 0, {1: "That is a place.", 2: "That means they are."}, "<strong>their</strong>."),
        ("Which is correct?", ["The book is hers.", "The book is her's."], 0, {}, "<strong>hers</strong>: no apostrophe."),
        ("Choose: <em>The store changed ___ hours.</em>", ["its", "it's"], 0, {}, "<strong>its</strong>: possessive, no apostrophe."),
        ("How do you write “el teléfono de mi hermana”?", ["my sister's phone", "the phone's my sister", "my sisters phone"], 0, {1: "Owner first.", 2: "Add the apostrophe."}, "<strong>my sister's phone</strong>."),
        ("The uniforms of many workers:", ["the workers' uniforms", "the worker's uniforms"], 0, {}, "More than one worker, ending in s: <strong>workers'</strong>."),
        ("The toys of the children:", ["the children's toys", "the childrens' toys"], 0, {}, "<strong>children's</strong>: plural not ending in s."),
        ("Which is correct?", ["We have three cars.", "We have three car's."], 0, {}, "<strong>cars</strong>: just plural."),
        ("Which is correct?", ["The Lopezes live upstairs.", "The Lopez's live upstairs."], 0, {}, "<strong>The Lopezes</strong>: just plural, no apostrophe."),
        ("<em>Ours</em> means…", ["the thing that belongs to us", "our is"], 0, {}, "It's <strong>ours</strong> = it belongs to us."),
    ]
    rows_r = [
        ("Possessive words", "I choose his, her, its, their by who owns the thing.", "I sometimes choose by the thing, like in Spanish.", "I am not sure (<a href=\"#s1\">review section 1</a>)."),
        ("Apostrophes", "I write 's and s' correctly.", "I forget the rule for plurals.", "I don't use apostrophes yet (<a href=\"#s2\">review section 2</a>)."),
        ("Plural vs. possessive", "I never put an apostrophe on a simple plural.", "I do it sometimes.", "I am not sure (<a href=\"#s3\">review section 3</a>)."),
    ]
    closing = "<p>You can show who owns something. Next you will learn the words that confuse everyone, even native speakers: <strong>their, there, they're; your, you're; its, it's; to, too, two</strong>.</p>"
    glossary = [("Possessive", "A word that shows who owns something: my, her, Maria's."), ("Apostrophe", "The mark ’ used in possessives (Maria's) and contractions (it's)."),
                ("Plural", "More than one: cars, workers.")]
    connection = ("<p>You know pronouns. Today you will learn the words that show who owns something, and how to use the apostrophe.</p><p><strong>What you need:</strong> your notebook.</p>")
    estd = LN.standards(["L.1.3", "L.2.3"])
    return C.pagina_leccion(N, LN.title(N), "Whose is it? my, her, their, and the apostrophe.", ["Language", "Grammar for editing"],
                            ["<strong>Use</strong> my, your, his, her, its, our, their correctly.", "<strong>Choose</strong> his or her by the owner, not by the thing.",
                             "<strong>Write</strong> possessives with 's and s'.", "<strong>Avoid</strong> apostrophes on simple plurals."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("4-3", LN.title("4-3")), glossary, P)


# ---------------------------------------------------------------- practice
def bank_pos():
    items = [("Ana called ___ mother.", "her", ["his", "their"]), ("Luis lost ___ keys.", "his", ["her", "its"]), ("The kids ate ___ lunch.", "their", ["his", "its"]),
             ("We sold ___ old car.", "our", ["us", "ours"]), ("The dog wagged ___ tail.", "its", ["it's", "his"]), ("Is this pen ___?", "yours", ["your", "you're"]),
             ("My parents and ___ friends came.", "their", ["there", "they're"]), ("Rosa and ___ son went to the clinic.", "her", ["his", "its"]),
             ("The company raised ___ prices.", "its", ["it's", "their's"]), ("This seat is ___.", "mine", ["my", "me"])]
    return [{"enun": f"Choose: <em>{s}</em>", "ops": [ok] + w, "ok": 0, "pista": "Who is the owner? One or many? Man, woman, or thing?", "exp": s.replace("___", f"<strong>{ok}</strong>")} for s, ok, w in items]


def bank_apos():
    return [{"enun": f"How do you write <strong>{d}</strong>?", "ops": [ok] + w, "ok": 0, "pista": "One owner: 's. Many owners ending in s: '. Many not ending in s: 's.",
             "exp": f"<strong>{ok}</strong>."} for d, ok, w in APOS]


def bank_plural():
    items = [("Two ___ are in the parking lot.", "cars", "car's"), ("My ___ name is Ana.", "sister's", "sisters"), ("We sell fresh ___.", "tomatoes", "tomato's"),
             ("The ___ are closed on Sunday.", "banks", "bank's"), ("The ___ hours changed.", "bank's", "banks"), ("I have three ___.", "brothers", "brother's"),
             ("My ___ wife is a nurse.", "brother's", "brothers"), ("The ___ live next door.", "Garcias", "Garcia's")]
    return [{"enun": f"Choose: <em>{s}</em>", "ops": [ok, bad], "ok": 0, "exp": s.replace("___", f"<strong>{ok}</strong>") + (" Possessive: something belongs to it." if "'" in ok else " Just plural: no apostrophe.")} for s, ok, bad in items]


def practice():
    mods = [
        ("possessive-words", "my, his, her, its, their", C.om("m1", "Choose by the owner.")),
        ("apostrophe", "Write the possessive", C.om("m2", "'s or s'?")),
        ("plural", "Plural or possessive?", C.om("m3", "Does something belong to it?")),
    ]
    js = (C.js_datos("PO", bank_pos()) + C.js_datos("AP", bank_apos()) + C.js_datos("PL", bank_plural()) +
          'creaBanco("m1", PO);\ncreaBanco("m2", AP);\ncreaBanco("m3", PL);\n')
    return C.pagina_practica(N, LN.title(N), "Three activities · the exercises change every time · two tries on each one", mods, js)


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
