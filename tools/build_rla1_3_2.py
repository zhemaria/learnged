# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 1 · Lesson 3.2 · Blends: st, bl, tr, and more.
Use: python3 tools/build_rla1_3_2.py
"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C

LN.level(1)
N = "3-2"

START = [("l blends", ["bl", "cl", "fl", "gl", "pl", "sl"], ["black", "clock", "flag", "glass", "plan", "slip"]),
         ("r blends", ["br", "cr", "dr", "fr", "gr", "pr", "tr"], ["bring", "crash", "drive", "from", "green", "price", "train"]),
         ("s blends", ["sc", "sk", "sm", "sn", "sp", "st", "sw"], ["scan", "skin", "small", "snack", "spot", "stop", "swim"])]
END = [("st", ["last", "best", "must", "first"]), ("nd", ["hand", "send", "kind", "end"]), ("nt", ["rent", "want", "paint", "front"]),
       ("mp", ["lamp", "jump", "camp", "stamp"]), ("lk", ["milk", "silk"]), ("ft", ["left", "gift", "soft", "lift"])]
THREE = [("str", ["street", "strong", "stress"]), ("spr", ["spring", "spray"]), ("scr", ["screen", "scrub"]), ("spl", ["split", "splash"])]
PICS = [("flag", "🚩"), ("clock", "🕰️"), ("plane", "✈️"), ("glass", "🥛"), ("frog", "🐸"), ("tree", "🌳"), ("train", "🚆"), ("drum", "🥁"),
        ("crab", "🦀"), ("grapes", "🍇"), ("star", "⭐"), ("snake", "🐍"), ("spoon", "🥄"), ("skate", "⛸️"), ("swim", "🏊"), ("hand", "✋"),
        ("lamp", "💡"), ("gift", "🎁"), ("tent", "⛺")]


def lesson():
    P = C.Practicas()
    rows = [[k, " ".join(f"<strong>{b}</strong>" for b in bl), " ".join(LN.listen(w, w, 0.8) for w in ws)] for k, bl, ws in START]
    s1 = f"""<p>In Lesson 3.1, two consonants made <strong>one new sound</strong> (sh, ch, th). In a <strong>blend</strong> it is different: two or three consonants sit together, but <strong>you still hear each one</strong>. In <em>stop</em> you hear /s/ and /t/, said quickly, one right after the other.</p>
{C.tabla("Blends at the start of a word", ["Group", "Blends", "Words"], rows)}
{LN.VOICE_NOTE}
{C.caja("tip", "Slide, don't stop", "<p>To read a blend, start the first sound and <strong>slide</strong> into the second one without a pause: <em>s-s-s-t-op → stop</em>. Don't put a vowel between them: <em>stop</em>, not “sa-top”; <em>blue</em>, not “ba-lue.”</p>")}
{P("Check", "In <strong>train</strong>, what do you hear at the start?", ["/t/ and /r/, said together quickly", "one new sound, like sh"], 0, {},
   "<strong>tr</strong> is a blend: you hear both letters, t and r.")}"""

    er = "".join(f'<li><strong>-{e}</strong>: {" ".join(LN.listen(w, w, 0.8) for w in ws)}</li>' for e, ws in END)
    s2 = f"""<p>Blends also come at the <strong>end</strong> of words. Many of these words are about money, work, and home: <em>rent, last, first, want, send</em>. Say <strong>both</strong> final sounds. If you drop the last one, it may become another word: <em>bend</em> is not <em>Ben</em>; <em>rent</em> is not <em>ren</em>.</p>
<ul class="familias">{er}</ul>
{LN.puente('''<p>Dos costumbres del español causan errores con las combinaciones del inglés:</p>
<ul>
<li><strong>La e de apoyo antes de s</strong>: en español ninguna palabra empieza con <em>s</em> + consonante, así que la boca añade una «e»: «estop», «espanish», «escul». En inglés se empieza directamente con la s: <em>stop, Spanish, school</em>. Practique alargando la s: «sssstop».</li>
<li><strong>Comerse la última consonante</strong>: en español casi ninguna palabra termina en dos consonantes. En inglés, <em>rent, hand, last, first</em> se pronuncian completas. Si dice «firs», no se entiende <em>first</em>.</li>
</ul>''')}
{P("Check", "Which word ends with a blend?", ["hand", "hat", "ham"], 0, {1: "hat ends with one consonant: t.", 2: "ham ends with one consonant: m."}, "<strong>hand</strong>: n + d.")}"""

    tr = "".join(f'<li><strong>{t}</strong>: {" ".join(LN.listen(w, w, 0.8) for w in ws)}</li>' for t, ws in THREE)
    s3 = f"""<p>Some blends have <strong>three</strong> consonants. They always start with <strong>s</strong>. Slide through all three sounds: <em>s-t-r-eet → street</em>.</p>
<ul class="familias">{tr}</ul>
<h3>Long words, step by step</h3>
<p>Blends and teams can be in the same word. Break long words into parts you know:</p>
{C.ejemplo("Read <em>stretch</em>", [("1", "Find the blend at the start: <strong>str</strong>."), ("2", "Find the vowel: <strong>e</strong> (short)."),
                                     ("3", "Find the team at the end: <strong>tch</strong> says “ch.”"), ("4", "Put it together: str-e-tch → <strong>stretch</strong>.")])}
{C.ejemplo("Read <em>splash</em>", [("1", "Three-letter blend: <strong>spl</strong>."), ("2", "Short vowel: <strong>a</strong>."), ("3", "Team at the end: <strong>sh</strong>."), ("4", "spl-a-sh → <strong>splash</strong>.")])}
{P("Check", "Which word starts with <strong>three</strong> consonants?", ["street", "seat", "set"], 0, {1: "seat starts with s and a vowel.", 2: "set starts with s and a vowel."}, "<strong>street</strong>: s-t-r.")}"""

    sentences = ["Stop at the red light on Grand Street.", "I must pay the rent first.", "Bring a snack and a drink to class.", "The train is fast, but the bus is slow.", "Send me a text when you land.", "Please print your name and sign here."]
    sl = "".join(f'<li><span class="frase-lect">{x}</span> {LN.listen(x, "", 0.8)}</li>' for x in sentences)
    s4 = f"""<p>Read each sentence out loud. Slide through every blend, and say the last sound of each word.</p>
<ol class="frases-lect">{sl}</ol>
<details class="transc"><summary>Show the blends</summary><p>Stop, Grand, Street · must, rent, first · Bring, snack, drink, class · train, fast, slow · Send, text, land · Please, print, and, sign (gn: the g is silent).</p></details>"""

    sections = [("s1", "Blends at the start", s1), ("s2", "Blends at the end", s2), ("s3", "Three-letter blends and long words", s3), ("s4", "Read sentences", s4)]
    homework = [("Blend list.", "Write two words for each of these blends: bl, cl, fl, br, dr, tr, st, sp, sw."),
                ("Say the end.", "Say these words slowly and make sure you hear the last sound: rent, hand, first, want, milk, gift."),
                ("Street names.", "Write the names of three streets near you. Do they have blends? (<em>Grand, Clark, State, Broadway</em>…)"),
                ("Read to someone.", "Read the six sentences from section 4 to someone, or record yourself.")]
    quiz = [
        ("In a blend…", ["you hear each consonant", "the consonants make one new sound", "there are no consonants"], 0, {1: "That is a consonant team, like sh.", 2: "Blends are made of consonants."}, "You <strong>hear each one</strong>."),
        ("Which word starts with a blend?", ["black", "back", "bake"], 0, {1: "back starts with one consonant.", 2: "bake starts with one consonant."}, "<strong>black</strong>: b + l."),
        ("Which word starts with an <strong>s blend</strong>?", ["snack", "sack", "shack"], 0, {1: "sack starts with s and a vowel.", 2: "sh is a team, not a blend."}, "<strong>snack</strong>: s + n."),
        ("How do you say <strong>school</strong>?", ["starting right with the s: school", "with an e first: eschool"], 0, {}, "Start with the <strong>s</strong>: school."),
        ("Which word ends with a blend?", ["rent", "red", "rot"], 0, {1: "red ends with one consonant.", 2: "rot ends with one consonant."}, "<strong>rent</strong>: n + t."),
        ("Which word fits? I paid the ___ today.", ["rent", "ren", "red"], 0, {1: "Don't drop the last sound.", 2: "red is a color."}, "<strong>rent</strong>."),
        ("Which word starts with <strong>three</strong> consonants?", ["spring", "sing", "ring"], 0, {1: "sing starts with s and a vowel.", 2: "ring starts with r and a vowel."}, "<strong>spring</strong>: s-p-r."),
        ("Which is a blend, and not a consonant team?", ["tr", "th", "sh"], 0, {1: "th makes one new sound.", 2: "sh makes one new sound."}, "<strong>tr</strong>: you hear t and r."),
        ("Which word fits? Turn ___ at the corner.", ["left", "lef", "let"], 0, {1: "Say both final sounds: f and t.", 2: "let means allow."}, "<strong>left</strong>."),
        ("Which word fits? Please ___ your name.", ["print", "pint", "prin"], 0, {1: "Look for the blend pr at the start.", 2: "Say the last sound: t."}, "<strong>print</strong>."),
    ]
    rows_r = [
        ("Blends at the start", "I slide through blends without adding a vowel.", "I add a vowel sometimes (“estop”).", "I can't read most blends yet (<a href=\"#s1\">review section 1</a>)."),
        ("Blends at the end", "I say both final sounds: rent, hand, first.", "I sometimes drop the last sound.", "I drop it most of the time (<a href=\"#s2\">review section 2</a>)."),
        ("Long words", "I break long words into blends, vowels, and teams.", "I need time with long words.", "Long words stop me (<a href=\"#s3\">review section 3</a>)."),
    ]
    closing = "<p>You can read blends at the start and at the end of words. Next you will learn three endings that change words all the time: <strong>-s</strong>, <strong>-ed</strong>, and <strong>-ing</strong> (<em>works, worked, working</em>).</p>"
    glossary = [("Blend", "Two or three consonants together where you hear each one: st, bl, str."),
                ("Consonant team (digraph)", "Two consonants that make one new sound: sh, ch, th.")]
    connection = ("<p>You can read consonant teams like sh and th. Today you will read words where two or three consonants come together and you hear every one: <em>stop, black, street</em>.</p>"
                  "<p><strong>What you need:</strong> your notebook and the sound on.</p>")
    estd = LN.standards([], fund=["RF.2", "RF.3", "RF.4"])
    return C.pagina_leccion(N, LN.title(N), "Slide through the sounds: s-t-op, stop.", ["Reading foundations", "Phonics"],
                            ["<strong>Read</strong> words that start with a blend: bl, tr, st…", "<strong>Read</strong> and say words that end with a blend: rent, hand, first.",
                             "<strong>Read</strong> three-letter blends: str, spr, scr, spl.", "<strong>Break</strong> long words into parts you know."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("3-3", LN.title("3-3")), glossary, P)


# ---------------------------------------------------------------- practice
def bank_start():
    b = []
    for _, bls, ws in START:
        for w in ws:
            bl = w[:2]
            others = random.Random(w).sample([x for g in START for x in g[1] if x != bl and x[0] != bl[0]], 2)
            b.append({"enun": f'{LN.listen(w, "Listen", 0.8)} Which blend is missing? <strong class="grande">__{w[2:]}</strong>', "ops": [bl] + others, "ok": 0,
                      "pista": "Listen again: what are the first two sounds?", "exp": f"<strong>{w}</strong>: {bl}."})
    return b


def bank_end():
    b = []
    for e, ws in END:
        for w in ws:
            stem = w[:-2]
            others = random.Random(w).sample([x for x, _ in END if x != e], 2)
            b.append({"enun": f'{LN.listen(w, "Listen", 0.8)} Which blend is missing at the end? <strong class="grande">{stem}__</strong>', "ops": [e] + others, "ok": 0,
                      "pista": "Say the word slowly and listen to the last two sounds.", "exp": f"<strong>{w}</strong>: -{e}."})
    return b


def bank_pic():
    d = dict(PICS)
    b = []
    for w, e in PICS:
        others = random.Random(w).sample([p[0] for p in PICS if p[0] != w and p[1] != e], 2)
        b.append({"enun": f'Read the word: <strong class="grande">{w}</strong><br>Which picture is it?',
                  "ops": [f'<span class="emoji-grande" role="img" aria-label="{w}">{e}</span>'] +
                         [f'<span class="emoji-grande" aria-hidden="true">{d[o]}</span><span class="cap-oculto">another picture</span>' for o in others],
                  "ok": 0, "pista": "Slide through the blend, then read the rest.", "exp": f"<strong>{w}</strong> {e}."})
    return b


def bank_sentence():
    items = [("I ___ go to work now.", "must", ["mus", "mist"]), ("This is my ___ job.", "first", ["firs", "fist"]), ("Can you ___ me a text?", "send", ["sen", "sand"]),
             ("I ___ a cup of coffee.", "want", ["wan", "went"]), ("Wait at the bus ___.", "stop", ["top", "stamp"]), ("Wash your ___ before you eat.", "hands", ["hans", "hats"]),
             ("The ___ is late again.", "train", ["rain", "tray"]), ("Please ___ slowly.", "drive", ["dive", "drove"]), ("I live on Main ___.", "Street", ["Steel", "Sweet"]),
             ("Turn on the ___.", "lamp", ["lap", "lamb"]), ("What is the ___ of the shoes?", "price", ["prize", "rice"]), ("I have a ___ for you.", "gift", ["gif", "lift"])]
    return [{"enun": f"Choose the word that fits: <strong>{s}</strong>", "ops": [ok] + w, "ok": 0, "pista": "Read each word, sound by sound. Which one makes sense?",
             "exp": s.replace("___", f"<strong>{ok}</strong>")} for s, ok, w in items]


def practice():
    mods = [
        ("start", "Blends at the start", C.om("m1", "Listen to the first two sounds.")),
        ("end", "Blends at the end", C.om("m2", "Listen to the last two sounds.")),
        ("picture", "Read the word, find the picture", C.om("m3", "Slide through the blend.")),
        ("sentences", "Words in sentences", C.om("m4", "Don't drop the last sound!")),
    ]
    js = (C.js_datos("ST", bank_start()) + C.js_datos("EN", bank_end()) + C.js_datos("PI", bank_pic()) + C.js_datos("SE", bank_sentence()) +
          'creaBanco("m1", ST);\ncreaBanco("m2", EN);\ncreaBanco("m3", PI);\ncreaBanco("m4", SE);\n')
    return C.pagina_practica(N, LN.title(N), "Four activities · the exercises change every time · two tries on each one", mods, js)


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
