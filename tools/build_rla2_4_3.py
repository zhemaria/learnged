# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 2 · Lesson 4.3 · Confusing words: their, there, they're, and more.
Use: python3 tools/build_rla2_4_3.py
"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C

LN.level(2)
N = "4-3"

GROUPS = [(["their", "there", "they're"], ["belongs to them: <em>their car</em>", "a place, or “there is/are”: <em>over there, there is</em>", "they are: <em>they're late</em>"]),
          (["your", "you're"], ["belongs to you: <em>your phone</em>", "you are: <em>you're right</em>"]),
          (["its", "it's"], ["belongs to it: <em>its color</em>", "it is / it has: <em>it's cold</em>"]),
          (["to", "too", "two"], ["toward, or before a verb: <em>go to work, to eat</em>", "also, or more than enough: <em>me too, too hot</em>", "the number 2: <em>two kids</em>"]),
          (["then", "than"], ["next, after that: <em>and then we left</em>", "in comparisons: <em>taller than me</em>"]),
          (["were", "where", "we're"], ["past of are: <em>they were here</em>", "what place: <em>where is it?</em>", "we are: <em>we're ready</em>"]),
          (["accept", "except"], ["say yes, receive: <em>accept the job</em>", "but, not including: <em>everyone except me</em>"]),
          (["lose", "loose"], ["not find, not win: <em>lose my keys</em>", "not tight: <em>loose pants</em>"])]
ITEMS = [("___ car is in the shop.", "Their", ["There", "They're"]), ("Put the box over ___.", "there", ["their", "they're"]), ("___ coming at six.", "They're", ["Their", "There"]),
         ("___ is a problem with the heater.", "There", ["Their", "They're"]), ("Is this ___ jacket?", "your", ["you're", "you"]), ("___ welcome!", "You're", ["Your", "You"]),
         ("The store changed ___ hours.", "its", ["it's", "its'"]), ("___ raining again.", "It's", ["Its", "Its'"]), ("I want ___ go home.", "to", ["too", "two"]),
         ("The soup is ___ hot.", "too", ["to", "two"]), ("I have ___ jobs.", "two", ["to", "too"]), ("She is older ___ me.", "than", ["then", "that"]),
         ("We ate, and ___ we left.", "then", ["than", "them"]), ("___ is the bathroom?", "Where", ["Were", "We're"]), ("They ___ at home yesterday.", "were", ["where", "we're"]),
         ("___ going to be late!", "We're", ["Were", "Where"]), ("I ___ your offer.", "accept", ["except", "expect"]), ("Everyone came ___ Luis.", "except", ["accept", "expect"]),
         ("Don't ___ your ticket.", "lose", ["loose", "loss"]), ("This belt is too ___.", "loose", ["lose", "lost"])]


def lesson():
    P = C.Practicas()
    rows = []
    for ws, ms in GROUPS[:4]:
        for w, m in zip(ws, ms):
            rows.append([f"<strong>{w}</strong>", m])
    s1 = f"""<p>Some English words <strong>sound the same</strong> (or almost the same) but are spelled differently and mean different things. Even people who grew up speaking English mix them up, and the GED test checks them in the editing questions.</p>
{C.tabla("The most confused words", ["Word", "Meaning and example"], rows)}
{C.caja("tip", "The contraction test", "<p>Words with an apostrophe are <strong>contractions</strong>: two words joined. <em>they're</em> = they are; <em>you're</em> = you are; <em>it's</em> = it is. To check, <strong>read the two words</strong> in the sentence: “<s>They're</s> They are car is in the shop” doesn't work, so it's <em>Their car</em>.</p>")}
{P("Check", "Choose: <em>___ a beautiful day.</em>", ["It's", "Its"], 0, {}, "<strong>It's</strong> = it is a beautiful day.")}"""

    rows2 = []
    for ws, ms in GROUPS[4:]:
        for w, m in zip(ws, ms):
            rows2.append([f"<strong>{w}</strong>", m])
    s2 = f"""<p>More pairs and groups that confuse readers and writers:</p>
{C.tabla("More confused words", ["Word", "Meaning and example"], rows2)}
{C.caja("tip", "Memory tricks", "<p><strong>there</strong> has <em>here</em> inside it: both are places. <strong>too</strong> has <em>too many o's</em>. <strong>than</strong> and comp<strong>a</strong>re both have an <em>a</em>. <strong>lose</strong> lost an o.</p>")}
{LN.puente('''<p>Como estas palabras suenan igual, el corrector del teléfono o de la computadora muchas veces <strong>no las marca</strong>: todas están bien escritas, solo que en el lugar equivocado. Por eso hay que revisarlas usted mismo. Truco: lea su texto buscando solo estas palabras, una por una.</p>''')}
{P("Check", "Choose: <em>My son is taller ___ me.</em>", ["than", "then"], 0, {}, "<strong>than</strong>: it compares.")}"""

    s3 = f"""<p>Here is a step-by-step way to choose, for the most common group:</p>
{C.ejemplo("___ going to love ___ new house over ___.", [("1", "First blank: can you say <em>they are</em>? “They are going to love…” Yes → <strong>They're</strong>."),
        ("2", "Second blank: does something belong to them? “their new house.” Yes → <strong>their</strong>."), ("3", "Third blank: a place? “over there.” Yes → <strong>there</strong>."),
        ("4", "<strong>They're going to love their new house over there.</strong>")])}
{P("Check", "Choose: <em>___ house is next to the park.</em>", ["Their", "There", "They're"], 0, {1: "Not a place here.", 2: "“They are house” doesn't work."}, "<strong>Their</strong>: the house belongs to them.")}"""

    s4 = f"""<p>This text message has <strong>six</strong> confused words. Fix them in your notebook.</p>
<div class="chat-en" role="region" aria-label="Text messages with mistakes"><p class="msg yo">Hi! Your invited to Luis's party on Saturday. Its at they're house at 7.</p><p class="msg yo">Were going to bring food to. Can you bring you're guitar?</p></div>
<details class="transc"><summary>Show the answer</summary><p class="oracion-ej" style="background:#e8f5e9">Hi! <strong>You're</strong> invited to Luis's party on Saturday. <strong>It's</strong> at <strong>their</strong> house at 7. <strong>We're</strong> going to bring food <strong>too</strong>. Can you bring <strong>your</strong> guitar?</p></details>"""

    sections = [("s1", "Words that sound the same", s1), ("s2", "More confused words", s2), ("s3", "Step by step", s3), ("s4", "Fix the text messages", s4)]
    homework = [("One sentence each.", "Write one sentence for each word: their, there, they're, your, you're, its, it's, to, too, two."),
                ("All three.", "Write one sentence that uses their, there, and they're."),
                ("Check your phone.", "Read your last ten text messages. Did you mix up any of these words?"),
                ("Memory tricks.", "Make your own memory trick for one pair.")]
    quiz = [
        ("<strong>They're</strong> means…", ["they are", "belongs to them", "a place"], 0, {1: "That is their.", 2: "That is there."}, "<strong>they are</strong>."),
        ("Choose: <em>___ is a bus stop on the corner.</em>", ["There", "Their", "They're"], 0, {1: "Nothing belongs to them.", 2: "“They are is” doesn't work."}, "<strong>There</strong> is…"),
        ("Choose: <em>Thank you for ___ help.</em>", ["your", "you're"], 0, {}, "<strong>your</strong> help: it belongs to you."),
        ("Choose: <em>The dog hurt ___ leg.</em>", ["its", "it's"], 0, {}, "<strong>its</strong>: belongs to it."),
        ("Choose: <em>I'm ___ tired to cook.</em>", ["too", "to", "two"], 0, {1: "too means more than enough here.", 2: "Not a number."}, "<strong>too</strong> tired."),
        ("Choose: <em>The bus is faster ___ the train.</em>", ["than", "then"], 0, {}, "<strong>than</strong>: comparison."),
        ("Choose: <em>___ were you born?</em>", ["Where", "Were", "We're"], 0, {1: "That is the past of are.", 2: "That means we are."}, "<strong>Where</strong>."),
        ("Choose: <em>Everyone is here ___ Ana.</em>", ["except", "accept"], 0, {}, "<strong>except</strong> = but not."),
        ("Choose: <em>Don't ___ your receipt.</em>", ["lose", "loose"], 0, {}, "<strong>lose</strong> = not find."),
        ("Why doesn't the spell checker find these mistakes?", ["Because each word is spelled correctly, just used in the wrong place.", "Because the checker is broken."], 0, {}, "Each word is a <strong>real word</strong>. You have to check the meaning."),
    ]
    rows_r = [
        ("their / there / they're", "I always choose the right one.", "I mix them up sometimes.", "I am not sure (<a href=\"#s1\">review section 1</a>)."),
        ("your / you're, its / it's", "I use the contraction test.", "I forget the test sometimes.", "I am not sure (<a href=\"#s1\">review section 1</a>)."),
        ("Other pairs", "I use to/too/two, then/than, were/where/we're, accept/except, lose/loose correctly.", "I know some of them.", "Many confuse me (<a href=\"#s2\">review section 2</a>)."),
    ]
    closing = "<p>You finished Topic 4: pronouns, possessives, and confused words. In Topic 5 you will read informational texts and find the <strong>main idea</strong> and the details that support it.</p>"
    glossary = [("Homophones", "Words that sound the same but have different spellings and meanings: their, there, they're."),
                ("Contraction", "Two words joined with an apostrophe: they're = they are, it's = it is.")]
    connection = ("<p>You know possessives like <em>their</em> and <em>its</em>. Today you will learn to tell them apart from the words that sound the same.</p><p><strong>What you need:</strong> your notebook and your phone (for the homework).</p>")
    estd = LN.standards(["L.1.1"])
    return C.pagina_leccion(N, LN.title(N), "Same sound, different word: their, there, they're.", ["Language", "Grammar for editing"],
                            ["<strong>Choose</strong> their, there, or they're.", "<strong>Use</strong> the contraction test for your/you're and its/it's.",
                             "<strong>Use</strong> to/too/two, then/than, were/where/we're, accept/except, lose/loose.", "<strong>Edit</strong> a message for confused words."],
                            estd, connection, sections, homework, quiz, rows_r, closing,
                            (None, 'Next: Topic 5 · Main idea and details in informational texts (coming soon). <a href="./">All Level 2 lessons</a>'), glossary, P)


# ---------------------------------------------------------------- practice
def bank_choose():
    return [{"enun": f"Choose: <em>{s}</em>", "ops": [ok] + w, "ok": 0, "pista": "Try the contraction test: can you say “they are / you are / it is / we are”?",
             "exp": s.replace("___", f"<strong>{ok}</strong>")} for s, ok, w in ITEMS]


def bank_meaning():
    b = []
    for ws, ms in GROUPS:
        for w, m in zip(ws, ms):
            others = [x for x in ms if x != m]
            if len(others) < 2:
                others = others + [random.Random(w).choice([mm for g in GROUPS for mm in g[1] if mm not in ms])]
            b.append({"enun": f"What does <strong class=\"grande\">{w}</strong> mean?", "ops": [m] + others[:2], "ok": 0, "pista": "Think of an example sentence.", "exp": f"<strong>{w}</strong>: {m}."})
    return b


def bank_fix():
    items = [("Your late again!", "You're late again!"), ("The cat licked it's paw.", "The cat licked its paw."), ("There going to the store.", "They're going to the store."),
             ("I want to come to.", "I want to come too."), ("He is younger then his wife.", "He is younger than his wife."), ("Were is my phone?", "Where is my phone?"),
             ("Is this you're bag?", "Is this your bag?"), ("Their is no milk.", "There is no milk.")]
    return [{"enun": "Which is correct?", "ops": [ok, bad], "ok": 0, "exp": f"<strong>{ok}</strong>"} for bad, ok in items]


def practice():
    mods = [
        ("choose", "Choose the right word", C.om("m1", "Use the contraction test and the memory tricks.")),
        ("meaning", "What does it mean?", C.om("m2", "Each word has its own meaning.")),
        ("fix", "Which is correct?", C.om("m3", "Find the confused word.")),
    ]
    js = (C.js_datos("CH", bank_choose()) + C.js_datos("ME", bank_meaning()) + C.js_datos("FX", bank_fix()) +
          'creaBanco("m1", CH);\ncreaBanco("m2", ME);\ncreaBanco("m3", FX);\n')
    return C.pagina_practica(N, LN.title(N), "Three activities · the exercises change every time · two tries on each one", mods, js)


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
