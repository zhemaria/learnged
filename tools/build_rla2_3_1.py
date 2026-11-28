# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 2 · Lesson 3.1 · Subject–verb agreement.
Use: python3 tools/build_rla2_3_1.py
"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C

LN.level(2)
N = "3-1"

# sentence with ___, right, wrong, why
ITEMS = [("My sister ___ at a bank.", "works", "work", "My sister = she: add -s."), ("My sisters ___ at a bank.", "work", "works", "My sisters = they: no -s."),
         ("He ___ two kids.", "has", "have", "he/she/it + has."), ("They ___ a car.", "have", "has", "they + have."), ("The bus ___ late.", "is", "are", "The bus = it: is."),
         ("The buses ___ late.", "are", "is", "The buses = they: are."), ("___ she speak English?", "Does", "Do", "she + does."), ("___ your kids like school?", "Do", "Does", "your kids = they: do."),
         ("Ana and Luis ___ in Chicago.", "live", "lives", "Two people joined with and = they: no -s."), ("The box of apples ___ heavy.", "is", "are", "The subject is the box (one), not the apples."),
         ("The keys on the table ___ mine.", "are", "is", "The subject is the keys (more than one)."), ("Everyone ___ a name tag.", "needs", "need", "everyone is singular: add -s."),
         ("There ___ a problem with my bill.", "is", "are", "a problem = one: there is."), ("There ___ three people in line.", "are", "is", "three people = more than one: there are."),
         ("I ___ ready.", "am", "is", "I + am."), ("The store ___ at nine.", "opens", "open", "The store = it: add -s."), ("Each student ___ a book.", "gets", "get", "each = one: add -s."),
         ("My boss and my coworkers ___ nice.", "are", "is", "Two subjects joined with and: are."), ("The price of the shoes ___ $40.", "is", "are", "The subject is the price (one)."),
         ("She ___ to work every day.", "goes", "go", "she + goes (go → goes).")]


def lesson():
    P = C.Practicas()
    s1 = f"""<p>The subject and the verb must <strong>agree</strong>: a singular subject (one) takes a singular verb, and a plural subject (more than one) takes a plural verb. In the present, the rule is simple: <strong>he, she, it</strong> (or one person or thing) → add <strong>-s</strong> to the verb.</p>
{C.tabla("Present tense: work", ["Subject", "Verb", "Example"], [["I", "work", "I work at a hotel."], ["you", "work", "You work on Sundays."], ["<strong>he / she / it</strong>", "<strong>works</strong>", "She <strong>works</strong> at night."],
        ["we", "work", "We work together."], ["they", "work", "They work in Texas."]])}
<p>Spelling: <em>go → goes, do → does, watch → watches, fix → fixes</em> (add -es after o, s, sh, ch, x); <em>study → studies</em> (consonant + y → ies); <em>have → has</em>.</p>
{LN.puente('''<p>En español el verbo cambia con cada persona: trabajo, trabajas, trabaja, trabajamos, trabajan. En inglés casi no cambia: solo se añade <strong>-s</strong> con <em>he, she, it</em>. Por eso es fácil olvidarla: «<em>She work</em>» es uno de los errores más comunes, y el examen GED lo busca. Cuando escriba sobre <strong>una</strong> persona o cosa, revise la -s.</p>''')}
{P("Check", "Choose: <em>My son ___ to Lincoln School.</em>", ["goes", "go"], 0, {}, "<strong>goes</strong>: my son = he, so add -es.")}"""

    s2 = f"""<p>Three very common verbs are irregular. Learn them well:</p>
{C.tabla("be, have, do in the present", ["Subject", "be", "have", "do"], [["I", "am", "have", "do"], ["you, we, they", "are", "have", "do"], ["he, she, it", "<strong>is</strong>", "<strong>has</strong>", "<strong>does</strong>"]])}
<p>In questions and negatives, <strong>does</strong> takes the -s, and the main verb has no -s: <em>Does she <strong>work</strong>? She doesn't <strong>work</strong> on Sunday.</em></p>
{P("Check", "Which is correct?", ["She doesn't have a car.", "She doesn't has a car."], 0, {}, "<strong>She doesn't have a car.</strong> The -s is already in does.")}"""

    s3 = f"""<p>Sometimes it is harder to find the real subject. Watch out for these traps (the GED test uses them):</p>
{C.tabla("Agreement traps", ["Trap", "Example", "Why"], [
        ["Words between the subject and the verb", "The <strong>box</strong> of apples <strong>is</strong> heavy.", "The subject is box, not apples. Cover “of apples” and read again."],
        ["Two subjects joined with <em>and</em>", "<strong>Ana and Luis live</strong> here.", "Two people = plural."],
        ["<em>There is / there are</em>", "There <strong>are</strong> three <strong>people</strong> in line.", "Look after the verb: three people = plural."],
        ["<em>Everyone, each, everybody, nobody</em>", "<strong>Everyone needs</strong> a name tag.", "These words are singular."]])}
{C.caja("tip", "Cover the extra words", "<p>Put your finger over the words between the subject and the verb: “The keys <s>on the table</s> ___ mine.” Now it is easy: the keys <strong>are</strong>.</p>")}
{P("Check", "Choose: <em>The price of the tickets ___ too high.</em>", ["is", "are"], 0, {}, "<strong>is</strong>: the subject is the price (one), not the tickets.")}"""

    s4 = f"""<p>Read this short paragraph. It has <strong>four</strong> agreement mistakes. Find them in your notebook, then open the answer.</p>
<p class="oracion-ej" style="background:#fff8e1">My neighbor Rosa work at a bakery. She get up at four every morning. The bakery open at six. Rosa and her coworker makes two hundred loaves of bread a day. Everyone in the neighborhood loves her bread.</p>
<details class="transc"><summary>Show the answer</summary><p class="oracion-ej" style="background:#e8f5e9">My neighbor Rosa <strong>works</strong> at a bakery. She <strong>gets</strong> up at four every morning. The bakery <strong>opens</strong> at six. Rosa and her coworker <strong>make</strong> two hundred loaves of bread a day. Everyone in the neighborhood loves her bread. (This last sentence was already correct.)</p></details>"""

    sections = [("s1", "The -s rule", s1), ("s2", "be, have, do", s2), ("s3", "Agreement traps", s3), ("s4", "Find the mistakes", s4)]
    homework = [("About someone.", "Write five sentences about a family member, using he or she. Check every -s."),
                ("Two ways.", "Write each sentence with I and with she: I work at night / She works at night. (work, go, have, study, watch)"),
                ("Traps.", "Write two sentences that start with “The … of the …” and choose the right verb."),
                ("Edit.", "Read something you wrote this week and check every verb for agreement.")]
    quiz = [
        ("In the present, which subjects add -s to the verb?", ["he, she, it", "I, you", "we, they"], 0, {1: "No -s with I and you.", 2: "No -s with we and they."}, "<strong>he, she, it</strong>."),
        ("Choose: <em>The clinic ___ at 8 a.m.</em>", ["opens", "open"], 0, {}, "<strong>opens</strong>: the clinic = it."),
        ("Choose: <em>My parents ___ in Mexico.</em>", ["live", "lives"], 0, {}, "<strong>live</strong>: my parents = they."),
        ("Choose: <em>She ___ a new job.</em>", ["has", "have"], 0, {}, "<strong>has</strong>."),
        ("Choose: <em>___ he work on Saturdays?</em>", ["Does", "Do"], 0, {}, "<strong>Does</strong>."),
        ("Which is correct?", ["Does she like coffee?", "Does she likes coffee?"], 0, {}, "<strong>Does she like coffee?</strong>"),
        ("Choose: <em>The bag of oranges ___ on the table.</em>", ["is", "are"], 0, {}, "<strong>is</strong>: the subject is the bag."),
        ("Choose: <em>There ___ two problems.</em>", ["are", "is"], 0, {}, "<strong>are</strong>: two problems."),
        ("Choose: <em>Everyone ___ to sign in.</em>", ["has", "have"], 0, {}, "<strong>has</strong>: everyone is singular."),
        ("Choose: <em>My wife and I ___ two jobs.</em>", ["have", "has"], 0, {}, "<strong>have</strong>: two people joined with and."),
    ]
    rows = [
        ("The -s rule", "I add -s with he, she, it, and one person or thing.", "I forget the -s sometimes.", "I often forget it (<a href=\"#s1\">review section 1</a>)."),
        ("be, have, do", "I use is/are, has/have, does/do correctly.", "I mix up one of them.", "I am not sure (<a href=\"#s2\">review section 2</a>)."),
        ("Traps", "I find the real subject, even with words in between.", "I get confused with there is/there are.", "The traps trick me (<a href=\"#s3\">review section 3</a>)."),
    ]
    closing = "<p>Your subjects and verbs agree. Next you will talk about the <strong>past</strong>: regular verbs with -ed and the irregular verbs you have to learn by heart.</p>"
    glossary = [("Agreement", "When the subject and the verb match: one → singular verb; more than one → plural verb."), ("Singular", "One: she, the bus, my son."),
                ("Plural", "More than one: they, the buses, my sons.")]
    connection = ("<p>You know that a sentence needs a subject and a verb. Today you will make sure they <strong>match</strong>, one of the most common editing questions on the GED test.</p><p><strong>What you need:</strong> your notebook.</p>")
    estd = LN.standards(["L.1.2", "L.1.7"])
    return C.pagina_leccion(N, LN.title(N), "She works, they work: make the subject and the verb match.", ["Language", "Grammar for editing"],
                            ["<strong>Add</strong> -s to the verb with he, she, it.", "<strong>Use</strong> is/are, has/have, does/do correctly.",
                             "<strong>Find</strong> the real subject, even with words in between.", "<strong>Edit</strong> a paragraph for agreement."],
                            estd, connection, sections, homework, quiz, rows, closing, ("3-2", LN.title("3-2")), glossary, P)


# ---------------------------------------------------------------- practice
def bank_choose():
    return [{"enun": f"Choose the right verb: <em>{s}</em>", "ops": [ok, bad], "ok": 0, "exp": s.replace("___", f"<strong>{ok}</strong>") + f" {why}"} for s, ok, bad, why in ITEMS]


def bank_correct():
    b = []
    for s, ok, bad, why in ITEMS:
        good = s.replace("___", ok)
        wrong = s.replace("___", bad)
        b.append({"enun": "Which sentence is correct?", "ops": [good, wrong], "ok": 0, "exp": f"<strong>{good}</strong> {why}"})
    return b[::2]


def bank_subject():
    items = [("The box of apples is heavy.", "box", ["apples", "heavy"]), ("The keys on the table are mine.", "keys", ["table", "mine"]),
             ("The price of the shoes is $40.", "price", ["shoes", "$40"]), ("One of my friends lives in Ohio.", "One", ["friends", "Ohio"]),
             ("The workers in the office need a break.", "workers", ["office", "break"]), ("The list of names is on the door.", "list", ["names", "door"])]
    return [{"enun": f"What is the real subject? <em>{s}</em>", "ops": [ok] + w, "ok": 0, "pista": "Cover the words that start with of, in, or on. What is left before the verb?",
             "exp": f"The subject is <strong>{ok}</strong>."} for s, ok, w in items]


def practice():
    mods = [
        ("choose", "Choose the verb", C.om("m1", "One → singular verb; more than one → plural verb.")),
        ("correct", "Which sentence is correct?", C.om("m2", "Check the subject and the verb.")),
        ("subject", "Find the real subject", C.om("m3", "Cover the extra words.")),
    ]
    js = (C.js_datos("CH", bank_choose()) + C.js_datos("CO", bank_correct()) + C.js_datos("SU", bank_subject()) +
          'creaBanco("m1", CH);\ncreaBanco("m2", CO);\ncreaBanco("m3", SU);\n')
    return C.pagina_practica(N, LN.title(N), "Three activities · the exercises change every time · two tries on each one", mods, js)


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
