# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 2 · Lesson 4.1 · Pronouns: I or me, he or him, they or them.
Use: python3 tools/build_rla2_4_1.py
"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C

LN.level(2)
N = "4-1"

PAIRS = [("I", "me"), ("you", "you"), ("he", "him"), ("she", "her"), ("it", "it"), ("we", "us"), ("they", "them")]
ITEMS = [("___ went to the store.", "She", "Her"), ("Call ___ after work.", "me", "I"), ("My wife and ___ live in Chicago.", "I", "me"), ("The boss gave ___ a raise.", "him", "he"),
         ("___ are my neighbors.", "They", "Them"), ("Please send the forms to my husband and ___.", "me", "I"), ("Between you and ___, the food was cold.", "me", "I"),
         ("___ and his brother work together.", "He", "Him"), ("The teacher helped ___ with the test.", "us", "we"), ("Can you give ___ a ride?", "them", "they"),
         ("Luis and ___ are cousins.", "she", "her"), ("The letter was for ___.", "her", "she")]


def lesson():
    P = C.Practicas()
    rows = [[a, b] for a, b in PAIRS]
    s1 = f"""<p>A <strong>pronoun</strong> takes the place of a noun, so you don't repeat it: <em>Maria works at night. <strong>She</strong> likes <strong>it</strong>.</em> English pronouns have two forms:</p>
{C.tabla("Subject and object pronouns", ["Subject (does the action, before the verb)", "Object (after the verb or after to, for, with…)"], rows)}
<p class="oracion-ej"><strong>She</strong> called <strong>me</strong>. <strong>I</strong> called <strong>her</strong>. <strong>They</strong> helped <strong>us</strong>. <strong>We</strong> thanked <strong>them</strong>.</p>
{P("Check", "Choose: <em>The doctor called ___ yesterday.</em>", ["me", "I"], 0, {}, "<strong>me</strong>: after the verb, use the object form.")}"""

    s2 = f"""<p>The hardest cases are when there are <strong>two people</strong>: <em>My friend and I / My friend and me</em>. Use this test: <strong>take out the other person</strong> and read the sentence again.</p>
{C.ejemplo("My friend and ___ went to the movies.", [("1", "Take out “my friend and”: ___ went to the movies."), ("2", "<em>I went</em> sounds right; <em>me went</em> doesn't."), ("3", "So: <strong>My friend and I</strong> went to the movies.")])}
{C.ejemplo("The teacher gave the books to Ana and ___.", [("1", "Take out “Ana and”: The teacher gave the books to ___."), ("2", "<em>to me</em>, not <em>to I</em>."), ("3", "So: to <strong>Ana and me</strong>.")])}
{C.caja("tip", "Be polite: the other person first", "<p>In English, it is polite to put yourself last: <em>my wife and I</em>, <em>Ana and me</em>, not <em>I and my wife</em>.</p>")}
{P("Check", "Which is correct?", ["My sister and I cleaned the house.", "Me and my sister cleaned the house."], 0, {}, "<strong>My sister and I</strong>: “I cleaned,” and the other person goes first.")}"""

    s3 = f"""<p>A pronoun must match the noun it replaces (one or many; a man, a woman, or a thing), and it must be <strong>clear</strong> which noun it means.</p>
{C.tabla("Pronoun problems", ["Problem", "Unclear or wrong", "Clear and correct"], [
        ["Wrong number", "The <strong>workers</strong> brought <strong>his</strong> badges.", "The <strong>workers</strong> brought <strong>their</strong> badges."],
        ["Who is it?", "Ana told Rosa that <strong>she</strong> got the job. (Who got it?)", "Ana told Rosa, “I got the job.” / Ana got the job, and she told Rosa."],
        ["Things are <em>it</em>", "My car is old. <strong>He</strong> doesn't start.", "My car is old. <strong>It</strong> doesn't start."]])}
<p class="nota-fina">Note: today many people use <em>they</em> for one person when they don't know or don't want to say if it is a man or a woman: <em>Someone left their phone.</em> This is accepted in everyday English.</p>
{LN.puente('''<ul>
<li>En inglés las cosas no son masculinas ni femeninas: <em>the car</em>, <em>the table</em>, <em>the house</em> son siempre <strong>it</strong>. Decir «<em>my car… he</em>» es un error típico de hispanohablantes.</li>
<li>El sujeto no se omite (Nivel 1): «Es tarde» → <em><strong>It</strong> is late</em>.</li>
<li>Después de una preposición va la forma de objeto: «para mí» → <em>for <strong>me</strong></em>, «con ellos» → <em>with <strong>them</strong></em>.</li>
</ul>''')}
{P("Check", "Which is correct?", ["The washing machine is broken. It makes a loud noise.", "The washing machine is broken. She makes a loud noise."], 0, {}, "Things are <strong>it</strong>.")}"""

    s4 = f"""<p>Fix the pronouns in this message. There are <strong>four</strong> mistakes.</p>
<p class="oracion-ej" style="background:#fff8e1">Hi Ms. Lee, me and my husband can't come to the meeting on Friday. Him has to work late, and our car is at the shop. He broke last week. Could you send the notes to my husband and I? Thank you, Elena</p>
<p class="nota-fina">Elena and Ms. Lee are characters created for this lesson.</p>
<details class="transc"><summary>Show the answer</summary><p class="oracion-ej" style="background:#e8f5e9">Hi Ms. Lee, <strong>my husband and I</strong> can't come to the meeting on Friday. <strong>He</strong> has to work late, and our car is at the shop. <strong>It</strong> broke last week. Could you send the notes to my husband and <strong>me</strong>? Thank you, Elena</p></details>"""

    sections = [("s1", "Subject and object pronouns", s1), ("s2", "Two people: the take-out test", s2), ("s3", "Clear pronouns", s3), ("s4", "Fix the message", s4)]
    homework = [("Replace.", "Write five sentences about people you know. Then rewrite them with pronouns."),
                ("Two people.", "Write three sentences with “… and I” and three with “… and me.” Use the take-out test."),
                ("Things.", "Write three sentences about things in your home, using it."),
                ("Edit.", "Check a message you wrote this week. Are all the pronouns clear?")]
    quiz = [
        ("Which pronoun goes <strong>before</strong> the verb, as the subject?", ["they", "them"], 0, {}, "<strong>they</strong>."),
        ("Choose: <em>Please call ___.</em>", ["him", "he"], 0, {}, "<strong>him</strong>: after the verb."),
        ("Choose: <em>___ and Rosa are friends.</em>", ["She", "Her"], 0, {}, "<strong>She</strong>: “She is a friend,” the subject form."),
        ("Choose: <em>The gift is from my wife and ___.</em>", ["me", "I"], 0, {}, "<strong>me</strong>: “from me.”"),
        ("Choose: <em>My son and ___ play soccer.</em>", ["I", "me"], 0, {}, "<strong>I</strong>: “I play.”"),
        ("Which is correct?", ["Between you and me", "Between you and I"], 0, {}, "<strong>Between you and me</strong>: after between, the object form."),
        ("Which pronoun replaces <em>the table</em>?", ["it", "she", "he"], 0, {1: "Things are it.", 2: "Things are it."}, "<strong>it</strong>."),
        ("Which pronoun replaces <em>my parents</em>?", ["they", "he", "it"], 0, {1: "More than one person.", 2: "They are people."}, "<strong>they</strong>."),
        ("<em>Ana told Rosa that she won.</em> What is the problem?", ["We don't know who won.", "There is no problem."], 0, {}, "The pronoun is <strong>unclear</strong>."),
        ("How do you say “para mí” in English?", ["for me", "for I"], 0, {}, "<strong>for me</strong>."),
    ]
    rows_r = [
        ("Subject and object", "I use I/he/she/we/they before the verb and me/him/her/us/them after it.", "I mix them up sometimes.", "I am not sure (<a href=\"#s1\">review section 1</a>)."),
        ("Two people", "I use the take-out test.", "I need to think about it.", "I say “me and my friend went” (<a href=\"#s2\">review section 2</a>)."),
        ("Clear pronouns", "My pronouns match their nouns and are clear.", "Sometimes it is not clear who I mean.", "I use he or she for things (<a href=\"#s3\">review section 3</a>)."),
    ]
    closing = "<p>You can use pronouns correctly. Next you will learn how to show who <strong>owns</strong> something: my, your, their, and the apostrophe 's.</p>"
    glossary = [("Pronoun", "A word that takes the place of a noun: she, it, them."), ("Subject pronoun", "I, you, he, she, it, we, they: before the verb."),
                ("Object pronoun", "me, you, him, her, it, us, them: after the verb or a preposition.")]
    connection = ("<p>You know subjects and verbs. Today you will use the small words that replace nouns, another favorite of the GED editing questions.</p><p><strong>What you need:</strong> your notebook.</p>")
    estd = LN.standards(["L.1.3"])
    return C.pagina_leccion(N, LN.title(N), "She called me; I called her: choose the right form.", ["Language", "Grammar for editing"],
                            ["<strong>Use</strong> subject and object pronouns.", "<strong>Choose</strong> “… and I” or “… and me” with the take-out test.",
                             "<strong>Make</strong> pronouns match their nouns and be clear.", "<strong>Edit</strong> a message for pronoun mistakes."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("4-2", LN.title("4-2")), glossary, P)


# ---------------------------------------------------------------- practice
def bank_choose():
    return [{"enun": f"Choose: <em>{s}</em>", "ops": [ok, bad], "ok": 0, "exp": s.replace("___", f"<strong>{ok}</strong>") + " Use the take-out test if there are two people."} for s, ok, bad in ITEMS]


def bank_replace():
    items = [("my mother", "she", ["it", "they"]), ("the bus", "it", ["he", "they"]), ("my brothers", "they", ["he", "it"]), ("my wife and I", "we", ["they", "us"]),
             ("the doctor (a man)", "he", ["it", "she"]), ("the keys", "they", ["it", "them"]), ("Rosa", "she", ["her", "it"]), ("the letter", "it", ["she", "they"])]
    return [{"enun": f"Which subject pronoun replaces <strong>{n}</strong>?", "ops": [ok] + w, "ok": 0, "pista": "One or many? A man, a woman, or a thing?", "exp": f"<strong>{n}</strong> → <strong>{ok}</strong>."} for n, ok, w in items]


def bank_fix():
    items = [("Me and my friend went to the park.", "My friend and I went to the park."), ("The teacher talked to Luis and I.", "The teacher talked to Luis and me."),
             ("My phone is old. She doesn't charge.", "My phone is old. It doesn't charge."), ("Him and his wife have three kids.", "He and his wife have three kids."),
             ("Can you help we?", "Can you help us?"), ("Them are my cousins.", "They are my cousins."), ("This is for she.", "This is for her.")]
    return [{"enun": "Which is correct?", "ops": [ok, bad], "ok": 0, "exp": f"<strong>{ok}</strong>"} for bad, ok in items]


def practice():
    mods = [
        ("choose", "Choose the pronoun", C.om("m1", "Subject before the verb; object after it.")),
        ("replace", "Replace the noun", C.om("m2", "Match one or many, person or thing.")),
        ("fix", "Fix the sentence", C.om("m3", "Which one is correct?")),
    ]
    js = (C.js_datos("CH", bank_choose()) + C.js_datos("RE", bank_replace()) + C.js_datos("FX", bank_fix()) +
          'creaBanco("m1", CH);\ncreaBanco("m2", RE);\ncreaBanco("m3", FX);\n')
    return C.pagina_practica(N, LN.title(N), "Three activities · the exercises change every time · two tries on each one", mods, js)


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
