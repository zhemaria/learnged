# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 2 · Lesson 1.2 · Prefixes.
Use: python3 tools/build_rla2_1_2.py
"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C

LN.level(2)
N = "1-2"

PREF = [("un-", "not, or the opposite", ["unhappy", "unpaid", "unsafe", "unlock", "unfair"]), ("re-", "again, or back", ["redo", "reheat", "repay", "rewrite", "return"]),
        ("pre-", "before", ["preheat", "prepay", "preview", "preschool", "prepaid"]), ("dis-", "not, or the opposite", ["disagree", "dislike", "disconnect", "dishonest", "disappear"]),
        ("mis-", "wrongly, badly", ["misspell", "misread", "misplace", "misunderstand", "mistake"]), ("non-", "not", ["nonstop", "nonprofit", "nonsmoking", "nonfiction"]),
        ("over-", "too much, or above", ["overtime", "overpay", "overdue", "overcook"]), ("under-", "too little, or below", ["underpaid", "undercooked", "underline", "underground"])]
# word, meaning
MEAN = [("unpaid", "not paid"), ("reheat", "heat again"), ("prepay", "pay before"), ("disagree", "not agree"), ("misspell", "spell wrongly"), ("nonstop", "with no stops"),
        ("overcook", "cook too much"), ("underpaid", "paid too little"), ("unlock", "open the lock"), ("rewrite", "write again"), ("preheat", "heat before"),
        ("dislike", "not like"), ("misread", "read wrongly"), ("overdue", "late, after the due date"), ("unsafe", "not safe"), ("repay", "pay back")]


def lesson():
    P = C.Practicas()
    rows = [[f"<strong>{p}</strong>", m, ", ".join(ws)] for p, m, ws in PREF]
    s1 = f"""<p>A <strong>prefix</strong> is a small part added to the <strong>start</strong> of a word. It changes the meaning. If you know what the prefix means and you know the base word, you can figure out the new word:</p>
<p class="oracion-ej"><strong>re</strong> (again) + <strong>heat</strong> = <strong>reheat</strong>: heat again</p>
{C.tabla("Common prefixes", ["Prefix", "Meaning", "Examples"], rows)}
{P("Check", "What does <strong>re-</strong> mean in <em>rewrite</em>?", ["again", "not", "before"], 0, {1: "That is un- or dis-.", 2: "That is pre-."}, "<strong>re-</strong> = again: rewrite = write again.")}"""

    s2 = f"""<p>Use the prefix to figure out a new word. Cover the prefix, read the base word, then add the meaning of the prefix:</p>
{C.ejemplo("What does <em>misunderstand</em> mean?", [("1", "Find the prefix: <strong>mis-</strong> = wrongly."), ("2", "Find the base word: <strong>understand</strong>."), ("3", "Put them together: understand wrongly.")])}
{C.ejemplo("What does <em>overdue</em> mean on a bill?", [("1", "Prefix: <strong>over-</strong> = too much, or past."), ("2", "Base word: <strong>due</strong> = the day you must pay."), ("3", "Together: past the due date, <strong>late</strong>.")])}
{C.caja("ojo", "Not every un- or re- is a prefix", "<p>In <em>uncle</em>, <em>under</em>, <em>ready</em>, and <em>real</em>, the first letters are just part of the word, not a prefix. Test it: if you take them off, is there a real word left? <em>un-cle</em>: no. <em>un-safe</em>: yes.</p>")}
{P("Check", "A library book is <strong>overdue</strong>. What does that mean?", ["It is late: you passed the return date.", "It is a very good book.", "You can keep it longer."], 0,
   {1: "The word is about time, not quality.", 2: "It means the time is over."}, "<strong>Overdue</strong> = late.")}"""

    s3 = f"""<p>Some prefixes mean <strong>not</strong>: <em>un-, dis-, non-, in-, im-</em>. They are very common on forms, signs, and documents:</p>
{C.tabla("Prefixes that mean “not”", ["Word", "Meaning"], [["unemployed", "not working (without a job)"], ["unavailable", "not available"], ["disconnected", "not connected (a phone or a service)"],
        ["nonrefundable", "you can't get the money back"], ["incomplete", "not complete"], ["impossible", "not possible"], ["illegal", "not legal"], ["irregular", "not regular"]])}
{LN.puente('''<p>¡Buenas noticias! Muchos prefijos del inglés son los mismos del español porque vienen del latín:</p>
<ul>
<li><strong>re-</strong>: <em>rewrite</em> / reescribir; <strong>pre-</strong>: <em>prepay</em> / prepagar.</li>
<li><strong>dis-</strong> ≈ <em>des-</em>: <em>disconnect</em> / desconectar; <em>disagree</em> / estar en desacuerdo.</li>
<li><strong>in-, im-, il-, ir-</strong>: <em>incomplete</em> / incompleto; <em>impossible</em> / imposible; <em>illegal</em> / ilegal; <em>irregular</em> / irregular.</li>
</ul>
<p>El que no tenemos es <strong>un-</strong>, el más común del inglés: <em>unhappy</em> (infeliz), <em>unfair</em> (injusto), <em>unlock</em> (abrir con llave).</p>''')}
{P("Check", "Your ticket says <strong>nonrefundable</strong>. What does it mean?", ["You can't get your money back.", "You can get your money back.", "The ticket is free."], 0,
   {1: "non- means not.", 2: "It is about getting money back."}, "<strong>Non</strong> + refundable = <strong>not</strong> refundable.")}"""

    s4 = f"""<p>Now build words. Add a prefix to make a word that fits each sentence. Write them in your notebook, then open the answers.</p>
<ol>
<li>The food is cold. Please ___heat it. </li><li>I can't open the door. Can you ___lock it?</li><li>She worked 50 hours, so she got ___time pay.</li>
<li>I ___placed my keys. I can't find them.</li><li>We ___agree about the plan. I think it's a bad idea.</li><li>Pay now and save: ___pay your bill online.</li></ol>
<details class="transc"><summary>Show the answers</summary><p>1. <strong>re</strong>heat · 2. <strong>un</strong>lock · 3. <strong>over</strong>time · 4. <strong>mis</strong>placed · 5. <strong>dis</strong>agree · 6. <strong>pre</strong>pay</p></details>"""

    sections = [("s1", "What is a prefix?", s1), ("s2", "Figure out new words", s2), ("s3", "Prefixes that mean “not”", s3), ("s4", "Build words", s4)]
    homework = [("Prefix hunt.", "Find five words with prefixes on bills, forms, or signs (overdue, prepaid, nonrefundable…). Write what each one means."),
                ("Opposites.", "Make the opposite with un-, dis-, or in-: happy, agree, complete, lock, connect, fair."),
                ("Again.", "Write five words with re-. Use two of them in sentences."),
                ("Spanish link.", "Find three English words with prefixes that look like Spanish words.")]
    quiz = [
        ("A prefix goes…", ["at the start of a word", "at the end of a word", "in the middle of a word"], 0, {1: "That is a suffix.", 2: "It goes before the base word."}, "At the <strong>start</strong>."),
        ("What does <strong>pre-</strong> mean?", ["before", "again", "not"], 0, {1: "That is re-.", 2: "That is un- or dis-."}, "<strong>Before</strong>."),
        ("What does <strong>unpaid</strong> mean?", ["not paid", "paid again", "paid before"], 0, {1: "That would be repaid.", 2: "That would be prepaid."}, "<strong>Not paid</strong>."),
        ("What does <strong>misread</strong> mean?", ["read wrongly", "read again", "not read"], 0, {1: "That is reread.", 2: "mis- means wrongly."}, "<strong>Read wrongly</strong>."),
        ("What does <strong>underpaid</strong> mean?", ["paid too little", "paid too much", "paid again"], 0, {1: "That is overpaid.", 2: "That is repaid."}, "<strong>Paid too little</strong>."),
        ("Which word means “not connected”?", ["disconnected", "reconnected", "preconnected"], 0, {1: "re- means again.", 2: "pre- means before."}, "<strong>disconnected</strong>."),
        ("In which word is <strong>un</strong> a prefix?", ["unfair", "uncle", "under"], 0, {1: "Take off un: cle is not a word.", 2: "Take off un: der is not a word."}, "<strong>unfair</strong> = not fair."),
        ("Which word fits? <em>The food is cold. Please ___ it.</em>", ["reheat", "preheat", "overheat"], 0, {1: "pre- is before cooking.", 2: "over- is too much."}, "<strong>reheat</strong> = heat again."),
        ("What is the opposite of <strong>possible</strong>?", ["impossible", "unpossible", "dispossible"], 0, {1: "This word uses im-.", 2: "This word uses im-."}, "<strong>impossible</strong>."),
        ("Your bill is <strong>overdue</strong>. You should…", ["pay it now: it is late", "wait: it is early"], 0, {}, "<strong>Overdue</strong> = late."),
    ]
    rows = [
        ("Prefix meanings", "I know what un-, re-, pre-, dis-, mis-, non-, over-, and under- mean.", "I know some of them.", "I am not sure (<a href=\"#s1\">review section 1</a>)."),
        ("New words", "I figure out new words with prefix + base word.", "I can do it with help.", "New words stop me (<a href=\"#s2\">review section 2</a>)."),
        ("Building words", "I add the right prefix to fit a sentence.", "I mix up some prefixes.", "I am not sure which to use (<a href=\"#s4\">review section 4</a>)."),
    ]
    closing = "<p>You can read and build words with prefixes. Next you will learn <strong>suffixes</strong>, the parts at the end of words: -ful, -less, -ly, -er, -tion…</p>"
    glossary = [("Prefix", "A part added to the start of a word that changes its meaning: un-, re-, pre-."), ("Base word", "The main word, before you add a prefix or suffix: heat in reheat."),
                ("Overdue", "Late; past the date it was due.")]
    connection = ("<p>You can split long words into syllables. Today you will learn the first part of many long words: the prefix.</p><p><strong>What you need:</strong> your notebook.</p>")
    estd = LN.standards(["R.4.1"], fund=["RF.3"])
    return C.pagina_leccion(N, LN.title(N), "One small part at the start, a whole new meaning.", ["Vocabulary", "Word study"],
                            ["<strong>Know</strong> the meaning of common prefixes.", "<strong>Figure out</strong> new words with prefix + base word.",
                             "<strong>Read</strong> words that mean “not” on forms and signs.", "<strong>Build</strong> words with prefixes."],
                            estd, connection, sections, homework, quiz, rows, closing, ("1-3", LN.title("1-3")), glossary, P)


# ---------------------------------------------------------------- practice
def bank_pref():
    b = []
    for p, m, ws in PREF:
        for w in ws[:3]:
            others = random.Random(w).sample([x[1] for x in PREF if x[1] != m], 2)
            b.append({"enun": f"What does the prefix <strong>{p}</strong> mean in <strong class=\"grande\">{w}</strong>?", "ops": [m] + others, "ok": 0, "pista": "Cover the prefix, read the base word, and think.",
                      "exp": f"<strong>{p}</strong> = {m}."})
    return b


def bank_mean():
    b = []
    for w, m in MEAN:
        others = random.Random(w).sample([x[1] for x in MEAN if x[1] != m], 2)
        b.append({"enun": f"What does <strong class=\"grande\">{w}</strong> mean?", "ops": [m] + others, "ok": 0, "pista": "Prefix meaning + base word.", "exp": f"<strong>{w}</strong> = {m}."})
    return b


def bank_fit():
    items = [("I didn't hear you. Can you ___ that?", "repeat", ["prepeat", "unpeat"]), ("The door is locked. I need the key to ___ it.", "unlock", ["relock", "mislock"]),
             ("Turn the oven on to ___ it before you bake.", "preheat", ["unheat", "misheat"]), ("I ___ my words. Let me check the dictionary.", "misspelled", ["prespelled", "unspelled"]),
             ("We don't agree. We ___.", "disagree", ["preagree", "reagree"]), ("He worked extra hours and got ___ pay.", "overtime", ["undertime", "pretime"]),
             ("The steak is pink inside. It's ___.", "undercooked", ["overcooked", "precooked"]), ("The store is open all day, with ___ service.", "nonstop", ["restop", "misstop"]),
             ("Your answer is not complete. It is ___.", "incomplete", ["uncomplete", "discomplete"]), ("This job is not fair. It's ___.", "unfair", ["disfair", "nonfair"])]
    return [{"enun": f"Choose the word that fits: <em>{s}</em>", "ops": [ok] + w, "ok": 0, "pista": "Think about what the prefix means.", "exp": s.replace("___", f"<strong>{ok}</strong>")} for s, ok, w in items]


def practice():
    mods = [
        ("prefix", "What does the prefix mean?", C.om("m1", "un-, re-, pre-, dis-, mis-, non-, over-, under-")),
        ("meaning", "What does the word mean?", C.om("m2", "Prefix + base word.")),
        ("fit", "Choose the word", C.om("m3", "Which prefix makes sense in the sentence?")),
    ]
    js = (C.js_datos("PR", bank_pref()) + C.js_datos("ME", bank_mean()) + C.js_datos("FI", bank_fit()) +
          'creaBanco("m1", PR);\ncreaBanco("m2", ME);\ncreaBanco("m3", FI);\n')
    return C.pagina_practica(N, LN.title(N), "Three activities · the exercises change every time · two tries on each one", mods, js)


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
