# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 1 · Lesson 2.2 · Vowel teams: ai, ay, ee, ea, oa.
Use: python3 tools/build_rla1_2_2.py
"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C

LN.level(1)
N = "2-2"

TEAMS = [("ai", "long a", ["rain", "mail", "paid", "wait", "train", "paint"]), ("ay", "long a", ["day", "pay", "say", "may", "play", "stay"]),
         ("ee", "long e", ["see", "feet", "week", "need", "green", "sleep"]), ("ea", "long e", ["eat", "read", "team", "clean", "seat", "meal"]),
         ("oa", "long o", ["boat", "road", "soap", "coat", "goal", "loan"])]
PICS = [("rain", "🌧️"), ("mail", "📬"), ("train", "🚆"), ("paint", "🎨"), ("tray", "🍽️"), ("hay", "🌾"), ("tree", "🌳"), ("feet", "🦶"), ("bee", "🐝"),
        ("sheep", "🐑"), ("leaf", "🍃"), ("peach", "🍑"), ("tea", "🍵"), ("boat", "⛵"), ("goat", "🐐"), ("soap", "🧼"), ("coat", "🧥"), ("toast", "🍞")]


def lesson():
    P = C.Practicas()
    rows = [[f'<strong class="grande">{t}</strong>', snd, " ".join(LN.listen(w, w, 0.8) for w in ws[:4])] for t, snd, ws in TEAMS]
    s1 = f"""<p>Sometimes two vowels sit next to each other and work as a <strong>team</strong>. Together they make <strong>one</strong> sound, and it is usually a <strong>long</strong> sound. A common way to remember it:</p>
<p class="cita-gran">When two vowels go walking, the first one does the talking.</p>
<p>In <em>rain</em>, the <strong>a</strong> talks (it says its name, “ay”) and the <strong>i</strong> is quiet. In <em>boat</em>, the <strong>o</strong> talks and the <strong>a</strong> is quiet.</p>
{C.tabla("Five vowel teams", ["Team", "Sound", "Words"], rows)}
{LN.VOICE_NOTE}
{C.caja("ojo", "A helper, not a law", "<p>The “two vowels go walking” saying works for these five teams most of the time, but not always. For example, <em>bread</em> and <em>head</em> have <strong>ea</strong> with a short e. When a word does not sound right, try the other sound and ask yourself: is it a word I know?</p>")}
{P("Check", "In <strong>boat</strong>, which vowel do you hear?", ["the o, saying its name", "the a, saying its name"], 0, {},
   "In <strong>oa</strong>, the first vowel talks: you hear a long o.")}"""

    s2 = f"""<p><strong>ai</strong> and <strong>ay</strong> make the same sound, long a. How do you know which one to write? Look at <strong>where</strong> the sound is:</p>
<ul>
<li><strong>ai</strong> goes in the <strong>middle</strong> of a word: r<strong>ai</strong>n, m<strong>ai</strong>l, p<strong>ai</strong>d, w<strong>ai</strong>t.</li>
<li><strong>ay</strong> goes at the <strong>end</strong> of a word: d<strong>ay</strong>, p<strong>ay</strong>, s<strong>ay</strong>, st<strong>ay</strong>.</li>
</ul>
<p>The same thing happens with the days of the week, which all end in <strong>ay</strong>:</p>
<p class="frecuentes">{" ".join(LN.listen(d, d, 0.8) for d in ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"])}</p>
{C.caja("tip", "Payday", "<p>Two words you will see at work: <em>pay</em> and <em>paid</em>. “I get <strong>paid</strong> on Friday.” “What is the <strong>pay</strong>?” Same sound, different team: ay at the end, ai in the middle.</p>")}
{P("Check", "Which spelling is right? I will ___ for you.", ["wait", "wayt"], 0, {}, "<strong>wait</strong>: the long a is in the middle, so it is <strong>ai</strong>.")}"""

    s3 = f"""<p><strong>ee</strong> and <strong>ea</strong> both usually say long e, as in <em>see</em> and <em>eat</em>. Many words that sound the same are spelled differently and mean different things. You will find them on signs and in messages:</p>
{C.tabla("Same sound, different spelling", ["Word", "Meaning", "Word", "Meaning"], [
        [LN.listen("meet", "meet", 0.8), "to see someone: <em>Let's meet at 3.</em>", LN.listen("meat", "meat", 0.8), "food from an animal: <em>meat and rice</em>"],
        [LN.listen("week", "week", 0.8), "seven days", LN.listen("weak", "weak", 0.8), "not strong"],
        [LN.listen("see", "see", 0.8), "to look", LN.listen("sea", "sea", 0.8), "the ocean"],
        [LN.listen("feet", "feet", 0.8), "more than one foot", LN.listen("feat", "feat", 0.8), "a great thing someone did"]])}
<p>The meaning of the sentence tells you which word it is: “Meet me at the store” is about seeing someone; “Buy meat at the store” is about food.</p>
{LN.puente('''<p>Los grupos <strong>ee</strong> y <strong>ea</strong> suelen sonar como una <strong>i</strong> larga del español, pero un poco más estirada. Es la diferencia entre <em>sheep</em> (oveja, i larga) y <em>ship</em> (barco, i corta), o <em>leave</em> (irse) y <em>live</em> (vivir). Si la acorta, puede decir otra palabra sin querer.</p>
<p>Otra trampa: <em>read</em> se escribe igual en presente y en pasado, pero suena distinto: «I <strong>read</strong> every day» (como <em>reed</em>) y «I <strong>read</strong> it yesterday» (como <em>red</em>). El contexto le dice cuál es.</p>''')}
{P("Check", "Which word fits? I work five days a ___.", ["week", "weak"], 0, {}, "<strong>week</strong> = seven days. <em>Weak</em> means not strong.")}"""

    sentences = ["I need to pay the rent on Monday.", "We will meet at the main gate.", "Wait for the train in the rain.", "Clean your feet on the mat.", "The boat is on the lake.", "I read the mail each week."]
    sl = "".join(f'<li><span class="frase-lect">{x}</span> {LN.listen(x, "", 0.8)}</li>' for x in sentences)
    s4 = f"""<p>Read each sentence out loud. Find the vowel teams first: ai, ay, ee, ea, oa. Then read the whole sentence.</p>
<ol class="frases-lect">{sl}</ol>
<details class="transc"><summary>Show the vowel teams</summary><p>need, pay, Monday · meet, main · wait, train, rain · clean, feet · boat · read, mail, week.</p></details>"""

    sections = [("s1", "Two vowels, one sound", s1), ("s2", "ai or ay?", s2), ("s3", "ee and ea", s3), ("s4", "Read sentences", s4)]
    homework = [("Team list.", "Make five columns in your notebook: ai, ay, ee, ea, oa. Write three words in each."),
                ("Days of the week.", "Write the seven days of the week. Circle <strong>ay</strong> in each one."),
                ("Same sound, different word.", "Write a sentence with <em>meet</em> and another with <em>meat</em>."),
                ("At home.", "Find vowel-team words on things at home: <em>soap, tea, cream, beans, oats</em>. Write the ones you find.")]
    quiz = [
        ("In a vowel team like <strong>ai</strong>, which vowel usually talks?", ["the first one", "the second one"], 0, {}, "The <strong>first</strong> one: in rain you hear the a."),
        ("Which word has the <strong>long a</strong> sound?", ["rain", "ran", "run"], 0, {1: "ran has a short a.", 2: "run has a short u."}, "<strong>rain</strong>."),
        ("Which spelling is right?", ["play", "plai"], 0, {}, "<strong>play</strong>: at the end of a word, long a is spelled <strong>ay</strong>."),
        ("Which spelling is right?", ["maid", "mayd"], 0, {}, "<strong>maid</strong>: in the middle of a word, long a is spelled <strong>ai</strong>."),
        ("Which word has the <strong>long o</strong>?", ["road", "rod", "red"], 0, {1: "rod has a short o.", 2: "red has a short e."}, "<strong>road</strong>."),
        ("Which word fits? I want to ___ you.", ["meet", "meat"], 0, {}, "<strong>meet</strong>: to see someone."),
        ("Which word fits? Do you want rice and ___?", ["beans", "bens", "bans"], 0, {1: "Look for the vowel team ea.", 2: "bans is a different word."}, "<strong>beans</strong>."),
        ("Which word does <strong>not</strong> follow the rule (the ea is short)?", ["bread", "bead", "beach"], 0, {1: "bead has a long e.", 2: "beach has a long e."}, "<strong>bread</strong>: the ea says a short e."),
        ("What do all the days of the week end with?", ["-ay", "-ai", "-ee"], 0, {1: "ai goes in the middle of a word.", 2: "Look again: Monday, Friday…"}, "They all end in <strong>-ay</strong>."),
        ("Which word has a vowel team?", ["soap", "sop", "stop"], 0, {1: "sop has one vowel.", 2: "stop has one vowel."}, "<strong>soap</strong>: oa."),
    ]
    rows_r = [
        ("Vowel teams", "I read words with ai, ay, ee, ea, and oa.", "I read them slowly or mix up some.", "I read each vowel separately (<a href=\"#s1\">review section 1</a>)."),
        ("ai or ay", "I know ai goes in the middle and ay at the end.", "I sometimes mix them up.", "I don't know when to use each (<a href=\"#s2\">review section 2</a>)."),
        ("Same sound, different word", "I use the sentence to choose meet or meat, week or weak.", "I need to think about it.", "I can't tell them apart (<a href=\"#s3\">review section 3</a>)."),
    ]
    closing = "<p>You can read long vowels with a silent e and with vowel teams. Next you will learn the <strong>sight words</strong>: the small words you see in almost every sentence, some of which don't follow the rules at all.</p>"
    glossary = [("Vowel team", "Two vowels together that make one sound: ai, ay, ee, ea, oa."), ("Long vowel", "A vowel that says its own name."),
                ("Homophones", "Words that sound the same but are spelled differently and mean different things: meet, meat.")]
    connection = ("<p>You know that a silent e makes a vowel long. Today you will learn another way to write long vowels: two vowels together, as in <em>rain</em>, <em>see</em>, and <em>boat</em>.</p>"
                  "<p><strong>What you need:</strong> your notebook and the sound on.</p>")
    estd = LN.standards(["L.1.1"], fund=["RF.3", "RF.4"])
    return C.pagina_leccion(N, LN.title(N), "Two vowels walk together, and the first one talks.", ["Reading foundations", "Phonics"],
                            ["<strong>Read</strong> words with the vowel teams ai, ay, ee, ea, and oa.", "<strong>Choose</strong> ai or ay by where the sound is.",
                             "<strong>Tell apart</strong> words that sound the same: meet and meat, week and weak.", "<strong>Read</strong> sentences with vowel teams."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("2-3", LN.title("2-3")), glossary, P)


# ---------------------------------------------------------------- practice
def bank_team():
    b = []
    for t, snd, ws in TEAMS:
        for w in ws:
            gap = w.replace(t, "__", 1)
            others = [x for x in ("ai", "ay", "ee", "ea", "oa") if x != t and x[0] != t[0]][:2]
            if t in ("ee", "ea"):
                others = ["ai", "oa"]
            b.append({"enun": f'{LN.listen(w, "Listen", 0.8)} Which vowel team is missing? <strong class="grande">{gap}</strong>', "ops": [t] + others, "ok": 0,
                      "pista": f"Listen to the word: the sound is a {snd}.", "exp": f"<strong>{w}</strong>: the team is <strong>{t}</strong>, {snd}."})
    return b


def bank_pic():
    b = []
    for w, e in PICS:
        others = random.Random(w).sample([p[0] for p in PICS if p[0] != w], 2)
        b.append({"enun": f'Read the word: <strong class="grande">{w}</strong><br>Which picture is it?',
                  "ops": [f'<span class="emoji-grande" role="img" aria-label="{w}">{e}</span>'] +
                         [f'<span class="emoji-grande" aria-hidden="true">{dict(PICS)[o]}</span><span class="cap-oculto">another picture</span>' for o in others],
                  "ok": 0, "pista": "Find the vowel team, say its long sound, then read the whole word.", "exp": f"<strong>{w}</strong> {e}."})
    return b


def bank_ai_ay():
    words = ["rain", "mail", "paid", "wait", "train", "paint", "main", "tail", "chain", "day", "pay", "say", "may", "play", "stay", "tray", "gray", "away", "today"]
    b = []
    for w in words:
        good = w
        bad = w.replace("ai", "ay") if "ai" in w else w.replace("ay", "ai")
        b.append({"enun": "Which spelling is right?", "ops": [good, bad], "ok": 0,
                  "exp": f"<strong>{good}</strong>: " + ("the long a is in the middle, so it is <strong>ai</strong>." if "ai" in good else "the long a is at the end, so it is <strong>ay</strong>.")})
    return b


def bank_homo():
    items = [("Let's ___ at the bus stop.", "meet", "meat"), ("I don't eat ___.", "meat", "meet"), ("I get paid every ___.", "week", "weak"), ("I feel tired and ___.", "weak", "week"),
             ("I can't ___ the sign.", "see", "sea"), ("The boat is on the ___.", "sea", "see"), ("I need to ___ the bill.", "pay", "pey"), ("Please ___ here.", "wait", "weight"),
             ("What is your ___? Write it in pounds.", "weight", "wait"), ("___ the form before you sign it.", "Read", "Reed")]
    return [{"enun": f"Choose the word that fits: <strong>{s}</strong>", "ops": [ok, bad], "ok": 0, "exp": s.replace("___", f"<strong>{ok}</strong>")} for s, ok, bad in items]


def practice():
    mods = [
        ("team", "Which team is missing?", C.om("m1", "Listen to the word and find the team that makes its long sound.")),
        ("picture", "Read the word, find the picture", C.om("m2", "Find the team first, then read the word.")),
        ("ai-ay", "ai or ay?", C.om("m3", "ai in the middle, ay at the end.")),
        ("same-sound", "Same sound, different word", C.om("m4", "The sentence tells you which word it is.")),
    ]
    js = (C.js_datos("TE", bank_team()) + C.js_datos("PI", bank_pic()) + C.js_datos("AY", bank_ai_ay()) + C.js_datos("HO", bank_homo()) +
          'creaBanco("m1", TE);\ncreaBanco("m2", PI);\ncreaBanco("m3", AY);\ncreaBanco("m4", HO);\n')
    return C.pagina_practica(N, LN.title(N), "Four activities · the exercises change every time · two tries on each one", mods, js)


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
