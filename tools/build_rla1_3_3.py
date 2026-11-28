# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 1 · Lesson 3.3 · Word endings: -s, -ed, -ing.
The story in section 4 is about a character created for this lesson.
Use: python3 tools/build_rla1_3_3.py
"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C

LN.level(1)
N = "3-3"

ED = [("worked", "t"), ("helped", "t"), ("asked", "t"), ("washed", "t"), ("cooked", "t"), ("stopped", "t"), ("fixed", "t"), ("liked", "t"),
      ("played", "d"), ("called", "d"), ("cleaned", "d"), ("moved", "d"), ("lived", "d"), ("opened", "d"), ("signed", "d"), ("paid", None),
      ("wanted", "id"), ("needed", "id"), ("waited", "id"), ("started", "id"), ("ended", "id"), ("visited", "id"), ("printed", "id"), ("added", "id")]
ED = [x for x in ED if x[1]]
PLURAL = [("cup", "cups"), ("bill", "bills"), ("job", "jobs"), ("day", "days"), ("car", "cars"), ("box", "boxes"), ("bus", "buses"), ("dish", "dishes"),
          ("lunch", "lunches"), ("class", "classes"), ("watch", "watches"), ("glass", "glasses"), ("tax", "taxes"), ("key", "keys")]
ING = [("work", "working", "add"), ("go", "going", "add"), ("read", "reading", "add"), ("play", "playing", "add"), ("make", "making", "e"),
       ("drive", "driving", "e"), ("write", "writing", "e"), ("use", "using", "e"), ("take", "taking", "e"), ("run", "running", "double"),
       ("sit", "sitting", "double"), ("stop", "stopping", "double"), ("shop", "shopping", "double"), ("get", "getting", "double"), ("plan", "planning", "double")]
SOUND = {"t": "/t/, as in worked", "d": "/d/, as in played", "id": "/id/, an extra syllable, as in wanted"}


def lesson():
    P = C.Practicas()
    s1 = f"""<p>Endings are small pieces at the end of a word. They don't make a new word; they <strong>change</strong> the word a little. The first ending is <strong>-s</strong>. It has two jobs:</p>
<ol>
<li><strong>More than one</strong> (plural): one <em>cup</em>, two <em>cups</em>; one <em>bill</em>, three <em>bills</em>.</li>
<li><strong>He, she, or it</strong> does something now: I <em>work</em> → she <em>works</em>; I <em>pay</em> → he <em>pays</em>.</li>
</ol>
<h3>-s or -es?</h3>
<p>After <strong>s, x, z, sh, ch</strong>, write <strong>-es</strong>. It adds a syllable that you can hear: <em>box → box-es</em>, <em>wash → wash-es</em>, <em>lunch → lunch-es</em>.</p>
{C.tabla("Adding -s or -es", ["One", "More than one", "Why"], [[LN.listen(a, a, 0.8), LN.listen(b, b, 0.8), "ends in s, x, z, sh, or ch: -es" if b.endswith("es") and a[-1] in "sxzh" else "-s"] for a, b in PLURAL[:10]])}
{LN.VOICE_NOTE}
{P("Check", "One box, two ___", ["boxs", "boxes"], 1, {}, "<strong>boxes</strong>: after x, write -es.")}"""

    groups = {k: [w for w, s in ED if s == k] for k in ("t", "d", "id")}
    s2 = f"""<p>The ending <strong>-ed</strong> tells you something already <strong>happened</strong>, in the past: <em>Today I work. Yesterday I work<strong>ed</strong>.</em></p>
<p>-ed is always spelled the same, but it has <strong>three sounds</strong>. Listen:</p>
{C.tabla("The three sounds of -ed", ["Sound", "Words", "When"], [
        ["/t/", " ".join(LN.listen(w, w, 0.8) for w in groups["t"][:5]), "after quiet sounds: k, p, s, sh, ch, f, x"],
        ["/d/", " ".join(LN.listen(w, w, 0.8) for w in groups["d"][:5]), "after other sounds and after vowels"],
        ["/id/ (extra syllable)", " ".join(LN.listen(w, w, 0.8) for w in groups["id"][:5]), "only after t or d"]])}
{C.caja("ojo", "Only after t and d", "<p>-ed adds a syllable <strong>only</strong> after t or d: <em>want-ed, need-ed</em>. In all other words, -ed is just a sound added to the end: <em>worked</em> is one syllable, said “workt.”</p>")}
{LN.puente('''<p>Como en español se pronuncian todas las letras, es muy común decir «work-ed», «help-ed», «call-ed», con una sílaba de más. En inglés, <em>worked</em> se dice «uorkt», <em>called</em> se dice «cold» y <em>helped</em> se dice «helpt». La sílaba extra <strong>solo</strong> aparece después de t o d: <em>wanted</em> («uan-tid»), <em>needed</em> («ni-did»).</p>
<p>Y no olvide decir la terminación: «Yesterday I work» suena a presente. La -ed (aunque sea solo una t o una d al final) es la que dice que fue ayer.</p>''')}
{P("Check", "How many syllables does <strong>worked</strong> have?", ["1: workt", "2: work-ed"], 0, {}, "<strong>1 syllable</strong>. -ed adds a syllable only after t or d.")}"""

    rules = [[f'<strong>{k}</strong>', ex] for k, ex in [
        ("Most words: just add -ing", "work → working, read → reading, play → playing"),
        ("Ends in silent e: drop the e, add -ing", "make → making, drive → driving, use → using"),
        ("Short vowel + one consonant: double it, add -ing", "run → running, sit → sitting, stop → stopping")]]
    s3 = f"""<p>The ending <strong>-ing</strong> tells you something is happening <strong>right now</strong>, or keeps going. It usually comes with <em>am, is, are</em>: <em>I am working. She is driving. They are waiting.</em></p>
<h3>Three spelling rules</h3>
{C.tabla("How to add -ing", ["Rule", "Examples"], rules)}
<p>The last two rules also work for <strong>-ed</strong>: <em>like → liked</em> (just add d), <em>stop → stopped</em> (double the p).</p>
{C.caja("tip", "Why double?", "<p>The doubled consonant keeps the vowel short. <em>hoping</em> (from hope) has a long o; <em>hopping</em> (from hop) has a short o. One letter changes the meaning!</p>")}
{P("Check", "Add -ing to <strong>sit</strong>.", ["siting", "sitting", "siteing"], 1,
   {0: "Short vowel + one consonant: double the consonant.", 2: "There is no silent e in sit."}, "<strong>sitting</strong>: double the t.")}"""

    story = ("Rosa works at a clinic. Every day, she cleans the rooms and helps the nurses. Last week, the clinic needed more help, so Rosa worked on Saturday. "
             "She started at seven and finished at three. Now she is taking a class at night. She is learning to read the charts. She wants a better job, and she is getting closer every day.")
    s4 = f"""<p>Read this short story. It has many words with -s, -ed, and -ing. Read it once for the meaning. Then read it again and find the endings.</p>
<div class="texto-lectura"><p>{story}</p></div>
<p>{LN.listen(story, "Listen to the story", 0.85)}</p>
<p class="nota-fina">Rosa is a character created for this lesson.</p>
<details class="transc"><summary>Show the endings</summary><p><strong>-s:</strong> works, cleans, helps, nurses, rooms, wants, charts. <strong>-ed:</strong> needed, worked, started, finished. <strong>-ing:</strong> taking, learning, getting.</p></details>
{P("Check", "When did Rosa work on Saturday?", ["last week", "every day", "now"], 0, {1: "Every day she cleans the rooms. Look for worked.", 2: "Now she is taking a class."}, "<strong>Last week</strong>: <em>worked</em> tells you it already happened.")}
{P("Check", "What is Rosa doing <strong>now</strong>?", ["taking a class at night", "working on Saturday", "cleaning the rooms"], 0,
   {1: "That was last week.", 2: "She does that every day, but the story says what she is doing now."}, "She <strong>is taking</strong> a class: -ing tells you it is happening now.")}"""

    sections = [("s1", "The ending -s", s1), ("s2", "The ending -ed", s2), ("s3", "The ending -ing", s3), ("s4", "Read a story", s4)]
    homework = [("Three forms.", "Write these words with -s, -ed, and -ing: work, clean, help, play, wait, need. Say each one out loud."),
                ("Sort the -ed sounds.", "Make three columns: /t/, /d/, /id/. Put each word from the first activity in the right column."),
                ("Double or drop?", "Add -ing to: make, run, shop, drive, write, stop, use, get."),
                ("Your day.", "Write three sentences about yesterday (with -ed) and two about what you are doing now (with -ing).")]
    quiz = [
        ("Which ending means <strong>more than one</strong>?", ["-s", "-ed", "-ing"], 0, {1: "-ed is for the past.", 2: "-ing is for now."}, "<strong>-s</strong>: cups, bills."),
        ("One dish, two ___", ["dishs", "dishes"], 1, {}, "<strong>dishes</strong>: after sh, write -es."),
        ("Which sentence is right?", ["She work at a store.", "She works at a store."], 1, {}, "<strong>She works</strong>: with he, she, or it, add -s."),
        ("Which ending tells you something already happened?", ["-ed", "-ing", "-s"], 0, {1: "-ing is happening now.", 2: "-s is for more than one, or he/she/it."}, "<strong>-ed</strong>: worked, played."),
        ("How does the -ed in <strong>called</strong> sound?", ["/d/", "/t/", "/id/"], 0, {1: "Say it slowly: call-d.", 2: "-ed adds a syllable only after t or d."}, "<strong>/d/</strong>: called sounds like “cold.”"),
        ("Which word has an <strong>extra syllable</strong> with -ed?", ["needed", "helped", "played"], 0, {1: "helped is one syllable.", 2: "played is one syllable."}, "<strong>needed</strong>: need-ed, after d."),
        ("Add -ing to <strong>make</strong>.", ["making", "makeing", "makking"], 0, {1: "Drop the silent e first.", 2: "Don't double: make has a long a."}, "<strong>making</strong>."),
        ("Add -ing to <strong>run</strong>.", ["running", "runing", "runeing"], 0, {1: "Short vowel + one consonant: double it.", 2: "There is no e in run."}, "<strong>running</strong>."),
        ("Which word fits? Right now, I am ___ dinner.", ["cooking", "cooked", "cooks"], 0, {1: "cooked is the past.", 2: "After am, use -ing."}, "I am <strong>cooking</strong>."),
        ("Which word fits? Yesterday, we ___ the house.", ["cleaned", "cleaning", "cleans"], 0, {1: "After we, without are, -ing doesn't fit.", 2: "Yesterday is in the past."}, "We <strong>cleaned</strong>."),
    ]
    rows_r = [
        ("-s and -es", "I add -s or -es correctly and read both.", "I forget -es after sh, ch, or x.", "I am not sure when to add -s (<a href=\"#s1\">review section 1</a>)."),
        ("-ed", "I read -ed with the right sound (/t/, /d/, /id/).", "I sometimes add an extra syllable.", "I always say “-ed” as a syllable (<a href=\"#s2\">review section 2</a>)."),
        ("-ing", "I add -ing with the right spelling rule.", "I forget to drop the e or double the consonant.", "I don't know the rules yet (<a href=\"#s3\">review section 3</a>)."),
    ]
    closing = "<p>You finished Topic 3. You can read consonant teams, blends, and endings, so you can now read most words in everyday texts. In Topic 4 you will put words together into <strong>sentences</strong>: capital letters, end marks, subjects, and verbs.</p>"
    glossary = [("Ending (suffix)", "A small part added to the end of a word that changes it: -s, -ed, -ing."), ("Plural", "More than one: cups, boxes."),
                ("Past", "Something that already happened: worked, played."), ("Syllable", "A part of a word with one vowel sound: want-ed has two.")]
    connection = ("<p>You can read many words. Today you will learn three small endings that change them: <em>-s</em> (more than one), <em>-ed</em> (the past), and <em>-ing</em> (right now).</p>"
                  "<p><strong>What you need:</strong> your notebook and the sound on.</p>")
    estd = LN.standards(["L.1.2"], fund=["RF.3", "RF.4"])
    return C.pagina_leccion(N, LN.title(N), "Works, worked, working: small endings, big changes.", ["Reading foundations", "Word endings"],
                            ["<strong>Read and write</strong> words with -s and -es.", "<strong>Say</strong> -ed with its three sounds: /t/, /d/, /id/.",
                             "<strong>Add</strong> -ing with the right spelling rule.", "<strong>Use</strong> endings to know when something happens."],
                            estd, connection, sections, homework, quiz, rows_r, closing,
                            (None, 'Next: Topic 4 · The sentence: capital letters, end marks, subject and verb (coming soon). <a href="./">All Level 1 lessons</a>'), glossary, P)


# ---------------------------------------------------------------- practice
def bank_ed():
    labels = [SOUND["t"], SOUND["d"], SOUND["id"]]
    return [{"enun": f'{LN.listen(w, "Listen", 0.8)} How does -ed sound in <strong class="grande">{w}</strong>?', "ops": labels, "ok": ["t", "d", "id"].index(s), "enOrden": True,
             "pista": "Is there a t or d before -ed? If not, is the sound before it quiet (k, p, s, sh, ch, f, x)?",
             "exp": f"<strong>{w}</strong>: {SOUND[s]}."} for w, s in ED]


def bank_plural():
    b = []
    for a, z in PLURAL:
        wrong = a + ("s" if z.endswith("es") else "es")
        b.append({"enun": f"One <strong>{a}</strong>, two ___", "ops": [z, wrong], "ok": 0,
                  "exp": f"<strong>{z}</strong>: " + ("after s, x, z, sh, or ch, write -es." if z.endswith("es") else "just add -s.")})
    return b


def bank_ing():
    b = []
    for base, ing, rule in ING:
        wrong = {"add": [base + base[-1] + "ing", base[:-1] + "ing" if len(base) > 2 else base + "eing"],
                 "e": [base + "ing", base[:-1] + base[-2] + "ing"],
                 "double": [base + "ing", base + "eing"]}[rule]
        why = {"add": "just add -ing.", "e": "drop the silent e, then add -ing.", "double": "short vowel + one consonant: double it, then add -ing."}[rule]
        b.append({"enun": f"Add -ing to <strong class=\"grande\">{base}</strong>.", "ops": [ing] + wrong, "ok": 0,
                  "pista": "Look at the end of the word. Is there a silent e? Is it short vowel + one consonant?", "exp": f"<strong>{ing}</strong>: {why}"})
    return b


def bank_time():
    items = [("Yesterday, I ___ my mom.", "called", ["calling", "calls"]), ("Right now, she is ___ the bus.", "waiting for", ["waited for", "waits for"]),
             ("Every day, he ___ to work.", "walks", ["walked", "walking"]), ("Last night, we ___ a movie.", "watched", ["watching", "watches"]),
             ("Look! The baby is ___.", "sleeping", ["slept", "sleeps"]), ("Last year, they ___ to Chicago.", "moved", ["moving", "moves"]),
             ("She ___ at a bank every weekday.", "works", ["working", "worked"]), ("I am ___ for a new job now.", "looking", ["looked", "looks"]),
             ("Two days ago, I ___ the rent.", "paid", ["paying", "pays"]), ("He is ___ dinner for the family right now.", "cooking", ["cooked", "cooks"])]
    return [{"enun": f"Choose the word that fits: <strong>{s}</strong>", "ops": [ok] + w, "ok": 0,
             "pista": "Look for the time words: yesterday, last, ago (past); now, look! (happening now); every day (always).",
             "exp": s.replace("___", f"<strong>{ok}</strong>")} for s, ok, w in items]


def practice():
    mods = [
        ("ed-sounds", "The three sounds of -ed", C.om("m1", "Listen to the word and choose the sound of -ed.")),
        ("plural", "-s or -es?", C.om("m2", "After s, x, z, sh, or ch: -es.")),
        ("ing", "Adding -ing", C.om("m3", "Just add, drop the e, or double the consonant?")),
        ("time", "When does it happen?", C.om("m4", "The time words tell you which ending to use.")),
    ]
    js = (C.js_datos("ED", bank_ed()) + C.js_datos("PL", bank_plural()) + C.js_datos("IN", bank_ing()) + C.js_datos("TI", bank_time()) +
          'creaBanco("m1", ED);\ncreaBanco("m2", PL);\ncreaBanco("m3", IN);\ncreaBanco("m4", TI);\n')
    return C.pagina_practica(N, LN.title(N), "Four activities · the exercises change every time · two tries on each one", mods, js)


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
