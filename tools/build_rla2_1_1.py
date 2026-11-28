# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 2 · Lesson 1.1 · Syllables: breaking long words into parts.
Use: python3 tools/build_rla2_1_1.py
"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C

LN.level(2)
N = "1-1"

# word, split, number of syllables
WORDS = [("napkin", "nap-kin"), ("basket", "bas-ket"), ("problem", "prob-lem"), ("doctor", "doc-tor"), ("window", "win-dow"), ("contest", "con-test"),
         ("baby", "ba-by"), ("open", "o-pen"), ("paper", "pa-per"), ("music", "mu-sic"), ("tiger", "ti-ger"), ("robot", "ro-bot"),
         ("cabin", "cab-in"), ("lemon", "lem-on"), ("visit", "vis-it"), ("table", "ta-ble"), ("little", "lit-tle"), ("simple", "sim-ple"),
         ("complete", "com-plete"), ("invite", "in-vite"), ("hospital", "hos-pi-tal"), ("important", "im-por-tant"), ("computer", "com-pu-ter"),
         ("family", "fam-i-ly"), ("September", "Sep-tem-ber"), ("vegetable", "veg-e-ta-ble"), ("information", "in-for-ma-tion"), ("application", "ap-pli-ca-tion")]


def lesson():
    P = C.Practicas()
    s1 = f"""<p>Long words can look scary, but every long word is made of short parts called <strong>syllables</strong>. A syllable is a part of a word with <strong>one vowel sound</strong>. If you can read short words, you can read long words one syllable at a time.</p>
{C.tabla("Words and their syllables", ["Word", "Syllables", "How many?"], [[LN.listen(w, w, 0.8), s, str(s.count("-") + 1)] for w, s in
        [("bus", "bus"), ("napkin", "nap-kin"), ("hospital", "hos-pi-tal"), ("information", "in-for-ma-tion")]])}
{LN.VOICE_NOTE}
{C.caja("tip", "Count with your chin", "<p>Put your hand under your chin and say the word slowly. Every time your chin drops, that is one syllable: <em>hos (drop) pi (drop) tal (drop)</em> = 3. Clapping each part works too.</p>")}
{P("Check", "How many syllables are in <strong>computer</strong>?", ["3", "2", "4"], 0, {1: "Say it slowly: com… pu… ter.", 2: "Count the vowel sounds: o, u, e."}, "<strong>3</strong>: com-pu-ter.")}"""

    s2 = f"""<p>Where do you break a long word? Look at the <strong>vowels</strong> and the <strong>consonants between them</strong>. Three patterns work for most words:</p>
{C.tabla("Three ways to split a word", ["Pattern", "Rule", "Examples"], [
        ["<strong>Two consonants between vowels</strong> (VC/CV)", "split between the two consonants; the first vowel is usually short", "nap-kin, bas-ket, prob-lem, win-dow"],
        ["<strong>One consonant between vowels</strong> (V/CV)", "split before the consonant; the first vowel is usually long. If that doesn't sound like a real word, split after it (VC/V) and make the vowel short", "ba-by, o-pen, ti-ger · cab-in, lem-on, vis-it"],
        ["<strong>Consonant + le at the end</strong>", "the consonant goes with -le", "ta-ble, lit-tle, sim-ple, peo-ple"]])}
{C.caja("ojo", "Keep teams together", "<p>Never split a consonant team (sh, ch, th, ck, ph) or a vowel team (ai, ee, oa): <em>teach-er</em>, not <em>teac-her</em>; <em>rain-coat</em>, not <em>ra-incoat</em>.</p>")}
{P("Check", "How do you split <strong>basket</strong>?", ["bas-ket", "ba-sket", "bask-et"], 0, {1: "Two consonants between the vowels: split between them.", 2: "Split between s and k."}, "<strong>bas-ket</strong>.")}
{P("Check", "How do you split <strong>paper</strong>?", ["pa-per", "pap-er"], 0, {}, "<strong>pa-per</strong>: one consonant between the vowels, and the first a is long.")}"""

    s3 = f"""<p>Here is a strategy for any long word you don't know:</p>
{C.ejemplo("Read <em>important</em>", [("1", "Find the vowels: <strong>i</strong>mp<strong>o</strong>rt<strong>a</strong>nt. Three vowel sounds = three syllables."),
        ("2", "Split between the consonants: im-por-tant."), ("3", "Read each part: im… por… tant."), ("4", "Put them together, faster: <strong>important</strong>.")])}
{C.ejemplo("Read <em>vegetable</em>", [("1", "Vowels: v<strong>e</strong>g<strong>e</strong>t<strong>a</strong>bl<strong>e</strong>. The last e goes with -le."),
        ("2", "Split: veg-e-ta-ble."), ("3", "Read each part and put them together: <strong>vegetable</strong>.")])}
{LN.puente('''<p>En español, todas las sílabas suenan claras y la tilde marca cuál se dice más fuerte. En inglés no hay tildes, pero <strong>una sílaba se dice más fuerte que las demás</strong>, y las otras se «apagan»: <em>banana</em> suena «ba-NA-na», casi «bu-NA-nu».</p>
<p>A veces el acento cambia la palabra: <em>REcord</em> (un disco, un registro) y <em>reCORD</em> (grabar). Cuando aprenda una palabra larga, escúchela con el botón 🔊 y fíjese qué sílaba suena más fuerte.</p>''')}
{P("Check", "How many syllables are in <strong>application</strong>?", ["4", "3", "5"], 0, {1: "Count the vowel sounds: a, i, a, io.", 2: "-tion is one syllable."}, "<strong>4</strong>: ap-pli-ca-tion.")}"""

    long_words = ["September", "hospital", "computer", "information", "vegetable", "application", "neighborhood", "appointment", "emergency", "pharmacy"]
    s4 = f"""<p>Read these long words from everyday life. Split each one in your notebook, read it part by part, then check with the 🔊 button.</p>
<p class="frecuentes">{" ".join(f'<strong style="font-size:1.25em">{w}</strong> {LN.listen(w, "", 0.75)}' for w in long_words)}</p>
<details class="transc"><summary>Show the syllables</summary><p>Sep-tem-ber · hos-pi-tal · com-pu-ter · in-for-ma-tion · veg-e-ta-ble · ap-pli-ca-tion · neigh-bor-hood · ap-point-ment · e-mer-gen-cy · phar-ma-cy</p></details>"""

    sections = [("s1", "What is a syllable?", s1), ("s2", "Where to split a word", s2), ("s3", "A strategy for long words", s3), ("s4", "Read long words", s4)]
    homework = [("Chin count.", "Say the names of everyone in your family. How many syllables does each name have?"),
                ("Split them.", "Find five long words on a bill, a form, or a label. Split each one into syllables."),
                ("Strong syllable.", "Listen to three long words with the 🔊 button. Which syllable is the strongest?"),
                ("Read it.", "Read the ten words of section 4 every day this week.")]
    quiz = [
        ("A syllable is…", ["a part of a word with one vowel sound", "a whole sentence", "a single letter"], 0, {1: "It is smaller.", 2: "Usually more than one letter."}, "A part with <strong>one vowel sound</strong>."),
        ("How many syllables are in <strong>doctor</strong>?", ["2", "1", "3"], 0, {1: "doc-tor.", 2: "Count the vowel sounds."}, "<strong>2</strong>: doc-tor."),
        ("How many syllables are in <strong>hospital</strong>?", ["3", "2", "4"], 0, {1: "hos-pi-tal.", 2: "Count the vowel sounds."}, "<strong>3</strong>: hos-pi-tal."),
        ("How do you split <strong>napkin</strong>?", ["nap-kin", "na-pkin", "napk-in"], 0, {1: "Split between the two consonants.", 2: "Split between p and k."}, "<strong>nap-kin</strong>."),
        ("How do you split <strong>music</strong>?", ["mu-sic", "mus-ic"], 0, {}, "<strong>mu-sic</strong>: the u is long."),
        ("How do you split <strong>table</strong>?", ["ta-ble", "tab-le"], 0, {}, "<strong>ta-ble</strong>: consonant + le stay together."),
        ("Which split is <strong>wrong</strong>?", ["teac-her", "teach-er"], 0, {}, "<strong>teac-her</strong> is wrong: never split the team ch."),
        ("In <strong>basket</strong>, the first vowel is…", ["short", "long"], 0, {}, "<strong>Short</strong>: bas- ends in a consonant."),
        ("In <strong>baby</strong>, the first vowel is…", ["long", "short"], 0, {}, "<strong>Long</strong>: ba- ends in a vowel."),
        ("How many syllables are in <strong>information</strong>?", ["4", "3", "5"], 0, {1: "in-for-ma-tion.", 2: "-tion is one syllable."}, "<strong>4</strong>."),
    ]
    rows = [
        ("Counting syllables", "I count syllables by the vowel sounds.", "I count most words correctly.", "I am not sure (<a href=\"#s1\">review section 1</a>)."),
        ("Splitting words", "I split words with the three patterns.", "I split two-consonant words, but not the others.", "I don't know where to split (<a href=\"#s2\">review section 2</a>)."),
        ("Reading long words", "I read long words part by part.", "I need the 🔊 button for many words.", "Long words stop me (<a href=\"#s3\">review section 3</a>)."),
    ]
    closing = "<p>You can break long words into syllables. Next you will learn the <strong>prefixes</strong> at the start of words (un-, re-, pre-…) and what they mean.</p>"
    glossary = [("Syllable", "A part of a word with one vowel sound."), ("Closed syllable", "A syllable that ends in a consonant; its vowel is usually short: nap-."),
                ("Open syllable", "A syllable that ends in a vowel; its vowel is usually long: ba-."), ("Stress", "The syllable you say more strongly: hos-pi-tal.")]
    connection = ("<p>Welcome to Level 2. In Level 1 you learned to read short words, sentences, and everyday texts. Now you will read longer words and longer texts, and write paragraphs.</p>"
                  "<p><strong>What you need:</strong> your notebook and the sound on. The <strong>🔊 Voice</strong> button at the top can read the page for you if you want.</p>")
    estd = LN.standards([], fund=["RF.2", "RF.3"])
    return C.pagina_leccion(N, LN.title(N), "Every long word is made of short parts.", ["Reading foundations", "Word study"],
                            ["<strong>Count</strong> the syllables in a word.", "<strong>Split</strong> words with three patterns.",
                             "<strong>Read</strong> long words one syllable at a time.", "<strong>Notice</strong> the strong syllable in English words."],
                            estd, connection, sections, homework, quiz, rows, closing, ("1-2", LN.title("1-2")), glossary, P)


# ---------------------------------------------------------------- practice
def bank_count():
    b = []
    for w, s in WORDS:
        n = s.count("-") + 1
        ops = sorted({n, n + 1, max(1, n - 1)} | ({n + 2} if n == 1 else set()))[:3]
        b.append({"enun": f'{LN.listen(w, "Listen", 0.75)} How many syllables are in <strong class="grande">{w}</strong>?', "ops": [str(x) for x in ops], "ok": ops.index(n), "enOrden": True,
                  "pista": "Count the vowel sounds, or say it slowly with your hand under your chin.", "exp": f"<strong>{n}</strong>: {s}."})
    return b


def bank_split():
    b = []
    for w, s in WORDS[:18]:
        parts = s.split("-")
        a = parts[0]
        wrong1 = "-".join([a[:-1], a[-1] + parts[1]]) if len(a) > 1 else s.replace("-", "")
        wrong2 = "-".join([a + parts[1][0], parts[1][1:]]) if len(parts[1]) > 1 else w
        ops = [s] + [x for x in [wrong1, wrong2] if x != s]
        b.append({"enun": f"How do you split <strong class=\"grande\">{w}</strong>?", "ops": ops[:3], "ok": 0, "pista": "Two consonants: split between them. One consonant: try before it. Consonant + le: keep together.",
                  "exp": f"<strong>{s}</strong>."})
    return b


def bank_vowel():
    b = []
    for w, s in WORDS[:15]:
        first = s.split("-")[0]
        long_ = first[-1].lower() in "aeiouy"
        b.append({"enun": f"In <strong>{s}</strong>, is the first vowel short or long?", "ops": ["short", "long"], "ok": 1 if long_ else 0, "enOrden": True,
                  "exp": f"<strong>{'Long' if long_ else 'Short'}</strong>: the first syllable ({first}) ends in a {'vowel' if long_ else 'consonant'}."})
    return b


def practice():
    mods = [
        ("count", "Count the syllables", C.om("m1", "One vowel sound = one syllable.")),
        ("split", "Split the word", C.om("m2", "Use the three patterns.")),
        ("vowel", "Short or long?", C.om("m3", "A syllable that ends in a consonant usually has a short vowel; one that ends in a vowel, a long one.")),
    ]
    js = (C.js_datos("CO", bank_count()) + C.js_datos("SP", bank_split()) + C.js_datos("VO", bank_vowel()) +
          'creaBanco("m1", CO);\ncreaBanco("m2", SP);\ncreaBanco("m3", VO);\n')
    return C.pagina_practica(N, LN.title(N), "Three activities · the exercises change every time · two tries on each one", mods, js)


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
