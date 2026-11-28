# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 2 · Lesson 3.2 · The past: regular and irregular verbs.
Use: python3 tools/build_rla2_3_2.py
"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C

LN.level(2)
N = "3-2"

IRR = [("be", "was / were"), ("have", "had"), ("do", "did"), ("go", "went"), ("get", "got"), ("make", "made"), ("take", "took"), ("come", "came"), ("see", "saw"),
       ("say", "said"), ("give", "gave"), ("buy", "bought"), ("pay", "paid"), ("eat", "ate"), ("leave", "left"), ("find", "found"), ("tell", "told"), ("know", "knew"),
       ("think", "thought"), ("bring", "brought"), ("write", "wrote"), ("drive", "drove"), ("sleep", "slept"), ("feel", "felt"), ("send", "sent"), ("lose", "lost"),
       ("begin", "began"), ("break", "broke"), ("speak", "spoke"), ("sell", "sold")]
WRONG = {"go": ["goed", "gone"], "buy": ["buyed", "bringed"], "pay": ["payed", "pain"], "eat": ["eated", "eaten"], "think": ["thinked", "thank"], "bring": ["bringed", "brang"],
         "write": ["writed", "written"], "drive": ["drived", "driven"], "sleep": ["sleeped", "slapt"], "take": ["taked", "taken"], "see": ["seed", "seen"], "come": ["comed", "comen"],
         "give": ["gived", "given"], "find": ["finded", "fond"], "tell": ["telled", "tolled"], "know": ["knowed", "known"], "leave": ["leaved", "lefted"], "get": ["getted", "gotten"],
         "make": ["maked", "maded"], "say": ["sayed", "sad"], "feel": ["feeled", "fell"], "send": ["sended", "sand"], "lose": ["losed", "loss"], "begin": ["beginned", "begun"],
         "break": ["breaked", "broken"], "speak": ["speaked", "spoken"], "sell": ["selled", "sale"], "have": ["haved", "has"], "do": ["doed", "done"]}


def lesson():
    P = C.Practicas()
    s1 = f"""<p>To talk about something that <strong>already happened</strong>, use the <strong>past</strong>. Most verbs add <strong>-ed</strong> (you learned the three sounds of -ed in Level 1): <em>work → worked, call → called, need → needed</em>.</p>
<p>The good news: in the past, the verb is <strong>the same for every subject</strong>. No -s to worry about: <em>I worked, she worked, they worked</em>.</p>
{C.tabla("Spelling of -ed", ["Rule", "Examples"], [["Most verbs: add -ed", "work → worked, clean → cleaned"], ["Ends in e: add -d", "live → lived, use → used"],
        ["Consonant + y: change y to i, add -ed", "study → studied, carry → carried (but play → played)"], ["Short vowel + one consonant: double it", "stop → stopped, plan → planned"]])}
{P("Check", "What is the past of <strong>study</strong>?", ["studied", "studyed", "studed"], 0, {1: "Consonant + y: change y to i.", 2: "Keep the i."}, "<strong>studied</strong>.")}"""

    rows = [[f"<strong>{a}</strong>", f"<strong>{b}</strong>", LN.listen(f"{a}, {b}".replace(" / ", ", "), "", 0.8)] for a, b in IRR]
    s2 = f"""<p>Some of the most common verbs are <strong>irregular</strong>: they don't add -ed. You have to learn them by heart. Here are 30 you will use every day:</p>
{C.tabla("30 irregular verbs", ["Verb", "Past", "Listen"], rows)}
{C.caja("tip", "Learn them in groups", "<p>Some change in the same way: <em>buy → bought, bring → brought, think → thought</em> (-ought); <em>sleep → slept, feel → felt, leave → left, send → sent</em> (-t); <em>speak → spoke, break → broke, drive → drove, write → wrote</em> (-o-).</p>")}
{P("Check", "What is the past of <strong>pay</strong>?", ["paid", "payed", "pay"], 0, {1: "pay is irregular.", 2: "That is the present."}, "<strong>paid</strong>.")}"""

    s3 = f"""<p>To make a <strong>question</strong> or a <strong>negative</strong> in the past, use <strong>did</strong>. Then the main verb goes back to its <strong>base form</strong> (no -ed, no irregular past):</p>
{C.tabla("Questions and negatives with did", ["", "Example"], [["Statement", "She <strong>went</strong> to work."], ["Negative", "She <strong>didn't go</strong> to work."], ["Question", "<strong>Did</strong> she <strong>go</strong> to work?"],
        ["Question word", "Where <strong>did</strong> she <strong>go</strong>?"]])}
{C.caja("ojo", "One past is enough", "<p><em>Did</em> already shows the past. Don't put the past twice: <em>Did you <s>went</s>?</em> → <em>Did you <strong>go</strong>?</em> · <em>I didn't <s>paid</s>.</em> → <em>I didn't <strong>pay</strong>.</em></p>")}
{LN.puente('''<p>El español tiene dos pasados, el pretérito («trabajé») y el imperfecto («trabajaba»). El inglés usa casi siempre uno solo, el <strong>simple past</strong>: <em>I worked</em>. Para hablar de costumbres del pasado («trabajaba en una fábrica»), se puede usar <strong>used to</strong>: <em>I used to work in a factory</em>.</p>''')}
{P("Check", "Which is correct?", ["Did you see the news?", "Did you saw the news?"], 0, {}, "<strong>Did you see the news?</strong> After did, use the base form.")}"""

    s4 = f"""<p>Read this paragraph. It has <strong>five</strong> mistakes with the past. Find them, then open the answer.</p>
<p class="oracion-ej" style="background:#fff8e1">Last Saturday, I goed to the market with my daughter. We buyed tomatoes, rice, and chicken. Then we taked the bus home. I didn't brought my umbrella, and it started to rain. When we got home, we maked dinner together.</p>
<details class="transc"><summary>Show the answer</summary><p class="oracion-ej" style="background:#e8f5e9">Last Saturday, I <strong>went</strong> to the market with my daughter. We <strong>bought</strong> tomatoes, rice, and chicken. Then we <strong>took</strong> the bus home. I didn't <strong>bring</strong> my umbrella, and it started to rain. When we got home, we <strong>made</strong> dinner together.</p></details>"""

    sections = [("s1", "Regular verbs: -ed", s1), ("s2", "Irregular verbs", s2), ("s3", "Questions and negatives: did", s3), ("s4", "Find the mistakes", s4)]
    homework = [("Your weekend.", "Write six sentences about last weekend. Use at least four irregular verbs."),
                ("Flash cards.", "Make cards for the 30 irregular verbs: base form on one side, past on the other. Practice ten a day."),
                ("Questions.", "Write five questions with did to ask a friend about last week. Ask them!"),
                ("Used to.", "Write three things you used to do when you were a child.")]
    quiz = [
        ("In the past, does the verb change for he, she, it?", ["No: I worked, she worked.", "Yes: she workeds."], 0, {}, "<strong>No</strong>. The past is the same for every subject."),
        ("What is the past of <strong>go</strong>?", ["went", "goed", "gone"], 0, {1: "go is irregular.", 2: "gone is used with have: I have gone."}, "<strong>went</strong>."),
        ("What is the past of <strong>buy</strong>?", ["bought", "buyed", "brought"], 0, {1: "buy is irregular.", 2: "brought is the past of bring."}, "<strong>bought</strong>."),
        ("What is the past of <strong>plan</strong>?", ["planned", "planed", "plant"], 0, {1: "Double the n.", 2: "That is a different word."}, "<strong>planned</strong>."),
        ("What is the past of <strong>think</strong>?", ["thought", "thinked", "thank"], 0, {1: "think is irregular.", 2: "That is a different word."}, "<strong>thought</strong>."),
        ("Which is correct?", ["I didn't pay the bill.", "I didn't paid the bill."], 0, {}, "<strong>I didn't pay</strong>: after did, the base form."),
        ("Which is correct?", ["Where did you go?", "Where did you went?"], 0, {}, "<strong>Where did you go?</strong>"),
        ("Choose: <em>Yesterday she ___ me a message.</em>", ["sent", "send", "sended"], 0, {1: "Yesterday = past.", 2: "send is irregular."}, "<strong>sent</strong>."),
        ("Choose: <em>We ___ at home last night.</em>", ["were", "was", "are"], 0, {1: "We takes were.", 2: "Last night = past."}, "<strong>were</strong>."),
        ("<em>I used to work in a factory.</em> means…", ["I worked there in the past, but not now.", "I work there now."], 0, {}, "<strong>Used to</strong> = a past habit."),
    ]
    rows_r = [
        ("Regular past", "I spell -ed verbs correctly.", "I forget the spelling rules sometimes.", "I am not sure (<a href=\"#s1\">review section 1</a>)."),
        ("Irregular verbs", "I know the 30 irregular verbs.", "I know about half of them.", "I add -ed to every verb (<a href=\"#s2\">review section 2</a>)."),
        ("did", "I make questions and negatives with did + base form.", "I sometimes put the past twice.", "I am not sure how (<a href=\"#s3\">review section 3</a>)."),
    ]
    closing = "<p>You can talk about the past. Next you will put the three times together, <strong>present, past, and future</strong>, and keep them consistent in your writing.</p>"
    glossary = [("Past tense", "The verb form for something that already happened: worked, went."), ("Regular verb", "A verb that adds -ed in the past: worked."),
                ("Irregular verb", "A verb that changes in another way in the past: go → went."), ("Base form", "The simple form of the verb: go, pay, see.")]
    connection = ("<p>Your subjects and verbs agree in the present. Today you will talk about what already happened: the past.</p><p><strong>What you need:</strong> your notebook and small cards for the irregular verbs.</p>")
    estd = LN.standards(["L.1.4"])
    return C.pagina_leccion(N, LN.title(N), "Yesterday I went, I saw, I paid: the past, regular and irregular.", ["Language", "Verbs"],
                            ["<strong>Spell</strong> regular verbs in the past.", "<strong>Use</strong> 30 common irregular verbs.",
                             "<strong>Make</strong> questions and negatives with did.", "<strong>Edit</strong> a paragraph in the past."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("3-3", LN.title("3-3")), glossary, P)


# ---------------------------------------------------------------- practice
def bank_irr():
    b = []
    for a, p in IRR:
        if a == "be":
            continue
        b.append({"enun": f"What is the past of <strong class=\"grande\">{a}</strong>?", "ops": [p] + WRONG[a], "ok": 0, "pista": "Is it regular or irregular? Say it in a sentence: Yesterday I …",
                  "exp": f"<strong>{a} → {p}</strong>."})
    return b


def bank_reg():
    items = [("stop", "stopped", ["stoped", "stopt"]), ("study", "studied", ["studyed", "studed"]), ("live", "lived", ["liveed", "livd"]), ("play", "played", ["plaied", "playd"]),
             ("carry", "carried", ["carryed", "caried"]), ("plan", "planned", ["planed", "plannd"]), ("use", "used", ["useed", "usd"]), ("try", "tried", ["tryed", "trid"]),
             ("clean", "cleaned", ["cleanned", "clened"]), ("shop", "shopped", ["shoped", "shopt"])]
    return [{"enun": f"What is the past of <strong class=\"grande\">{a}</strong>?", "ops": [ok] + w, "ok": 0, "pista": "Ends in e? Consonant + y? Short vowel + one consonant?", "exp": f"<strong>{ok}</strong>."} for a, ok, w in items]


def bank_did():
    items = [("Did you ___ the doctor?", "see", ["saw", "seen"]), ("She didn't ___ to work.", "go", ["went", "goes"]), ("What did he ___?", "say", ["said", "says"]),
             ("We didn't ___ the rent yet.", "pay", ["paid", "pays"]), ("Did they ___ the bus?", "take", ["took", "taken"]), ("I didn't ___ my keys.", "find", ["found", "finded"]),
             ("Where did you ___ the shoes?", "buy", ["bought", "buys"]), ("Did she ___ the letter?", "write", ["wrote", "writes"])]
    return [{"enun": f"Choose: <em>{s}</em>", "ops": [ok] + w, "ok": 0, "pista": "After did or didn't, use the base form.", "exp": s.replace("___", f"<strong>{ok}</strong>")} for s, ok, w in items]


def practice():
    mods = [
        ("irregular", "Irregular verbs", C.om("m1", "Learn them by heart.")),
        ("regular", "Spell the regular past", C.om("m2", "Use the spelling rules.")),
        ("did", "Questions and negatives with did", C.om("m3", "After did, the base form.")),
    ]
    js = (C.js_datos("IR", bank_irr()) + C.js_datos("RE", bank_reg()) + C.js_datos("DI", bank_did()) +
          'creaBanco("m1", IR);\ncreaBanco("m2", RE);\ncreaBanco("m3", DI);\n')
    return C.pagina_practica(N, LN.title(N), "Three activities · the exercises change every time · two tries on each one", mods, js)


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
