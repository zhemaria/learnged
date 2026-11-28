# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 1 · Lesson 2.1 · Long vowels and silent e.
Use: python3 tools/build_rla1_2_1.py
"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C

LN.level(1)
N = "2-1"

# short word, long word with silent e, emoji for the long word (or "")
PAIRS = [("cap", "cape", "🦸"), ("can", "cane", "🦯"), ("mad", "made", ""), ("tap", "tape", "📼"), ("hat", "hate", ""), ("plan", "plane", "✈️"),
         ("pin", "pine", "🌲"), ("kit", "kite", "🪁"), ("bit", "bite", ""), ("dim", "dime", "🪙"), ("rid", "ride", ""), ("fin", "fine", ""),
         ("hop", "hope", ""), ("not", "note", "📝"), ("rob", "robe", "🥋"), ("cod", "code", "🔢"), ("cub", "cube", "🧊"), ("cut", "cute", ""),
         ("tub", "tube", "🧪"), ("us", "use", "")]
PICS = [("cake", "🎂"), ("gate", "🚧"), ("lake", "🏞️"), ("plane", "✈️"), ("snake", "🐍"), ("bike", "🚲"), ("kite", "🪁"), ("five", "5️⃣"), ("nine", "9️⃣"),
        ("smile", "😊"), ("bone", "🦴"), ("home", "🏠"), ("nose", "👃"), ("rose", "🌹"), ("phone", "📱"), ("cube", "🧊"), ("tube", "🧪"), ("mule", "🫏")]
LONG = {"a": "ay (as in cake)", "e": "ee (as in me)", "i": "eye (as in bike)", "o": "oh (as in home)", "u": "you (as in cube)"}


def lesson():
    P = C.Practicas()
    s1 = f"""<p>In Topic 1 you learned the <strong>short</strong> vowel sounds: c<strong>a</strong>t, b<strong>e</strong>d, s<strong>i</strong>t, h<strong>o</strong>t, c<strong>u</strong>p. Each vowel also has a <strong>long</strong> sound. The long sound is easy to remember: <strong>the vowel says its own name</strong>.</p>
{C.tabla("Short and long vowel sounds", ["Vowel", "Short sound", "Long sound: it says its name"], [
        ["<strong class=\"grande\">a</strong>", f'{LN.listen("cat", "cat", 0.8)}', f'{LN.listen("cake", "cake", 0.8)}'],
        ["<strong class=\"grande\">e</strong>", f'{LN.listen("bed", "bed", 0.8)}', f'{LN.listen("me", "me", 0.8)}'],
        ["<strong class=\"grande\">i</strong>", f'{LN.listen("sit", "sit", 0.8)}', f'{LN.listen("bike", "bike", 0.8)}'],
        ["<strong class=\"grande\">o</strong>", f'{LN.listen("hot", "hot", 0.8)}', f'{LN.listen("home", "home", 0.8)}'],
        ["<strong class=\"grande\">u</strong>", f'{LN.listen("cup", "cup", 0.8)}', f'{LN.listen("cube", "cube", 0.8)}']])}
{LN.VOICE_NOTE}
<p>Listen to each pair. Say both words out loud. Can you hear the vowel change?</p>
{P("Check", "In which word does the vowel <strong>say its name</strong>?", ["hop", "hope"], 1, {},
   "<strong>hope</strong>: the o says “oh,” its name. In <em>hop</em>, the o is short.")}"""

    pr = "".join(f'<tr><td>{LN.listen(a, a, 0.8)}</td><td aria-hidden="true">+ e →</td><td>{LN.listen(b, b, 0.8)} <span aria-hidden="true">{e}</span></td></tr>' for a, b, e in PAIRS[:14])
    s2 = f"""<p>Here is one of the most useful rules in English reading. Look at the end of the word:</p>
{C.caja("ojo", "The silent e rule", "<p>When a word ends in <strong>vowel + consonant + e</strong>, the <strong>e is silent</strong> (you don't say it), and the first vowel is <strong>long</strong>: it says its name.</p><p class=\"cvc\"><span class=\"ft\">k</span><span class=\"ft v\">i</span><span class=\"ft\">t</span><span class=\"ft\">e</span></p><p>k-<strong>i</strong>-t-e → <em>kite</em>: the i says “eye,” and the e makes no sound.</p>")}
<p>Some people call it the “magic e,” because adding one letter changes the whole word. Read each pair:</p>
<div class="tabla-scroll" role="region" tabindex="0" aria-label="Pairs of words (table you can scroll sideways)"><table class="tabla-trad"><caption class="cap-oculto">Short word, plus e, long word</caption>
<thead><tr><th scope="col">Short</th><th scope="col"><span class="cap-oculto">add e</span></th><th scope="col">Long</th></tr></thead><tbody>{pr}</tbody></table></div>
{LN.puente('''<p>En español casi todas las letras se pronuncian. En inglés, la <strong>e final casi nunca suena</strong>: <em>cake</em> se dice «keik», no «ca-ke»; <em>note</em> se dice «nout», no «no-te». Esa e muda no está de adorno: avisa que la vocal de antes es <strong>larga</strong>.</p>
<p>Las vocales largas del inglés se parecen a diptongos del español: la <strong>a</strong> larga suena como «ei» (<em>cake</em>), la <strong>i</strong> larga como «ai» (<em>bike</em>), la <strong>o</strong> larga como «ou» (<em>home</em>) y la <strong>u</strong> larga como «iu» (<em>cube</em>).</p>''')}
{P("Check", "Add an <strong>e</strong> to <strong>tap</strong>. What is the new word, and how does the a sound?", ["tape: the a says its name", "tape: the a stays short"], 0, {},
   "<strong>tape</strong>: with the silent e, the a is long and says “ay.”")}"""

    s3 = f"""<p>The silent e is not the only way to make a long vowel. When a short word <strong>ends in a vowel</strong>, that vowel is usually long too:</p>
<p class="frecuentes">{" ".join(LN.listen(w, w, 0.8) for w in ["me", "he", "we", "be", "she", "go", "no", "so", "hi"])}</p>
<p>These little words are everywhere. Read them out loud until you know them at a glance.</p>
{C.caja("tip", "Watch out for these", "<p>A few very common words break the rule: <em>have, give, live, come, some, done, one</em>. They end in e, but the vowel is not long. You will practice them as <strong>sight words</strong> in Lesson 2.3: words you learn by heart.</p>")}
{P("Check", "Which word has a <strong>long</strong> vowel?", ["got", "go", "gut"], 1,
   {0: "In got, the o is short.", 2: "In gut, the u is short."}, "<strong>go</strong>: it ends in a vowel, so the o says its name.")}"""

    sentences = ["I like to ride my bike.", "Kate made a cake for the game.", "We hope he is fine.", "Close the gate at five.", "Pete has a note on his phone.", "Use the tape on the box."]
    sl = "".join(f'<li><span class="frase-lect">{x}</span> {LN.listen(x, "", 0.8)}</li>' for x in sentences)
    s4 = f"""<p>These sentences mix short vowels, long vowels, and silent e. Read them out loud. First, find the words with a silent e. Then read the whole sentence.</p>
<ol class="frases-lect">{sl}</ol>
<details class="transc"><summary>Show the silent-e words</summary><p>like, ride, bike · Kate, made, cake, game · hope, fine · close, gate, five · Pete, note, phone · use, tape.</p></details>"""

    sections = [("s1", "Long vowels say their name", s1), ("s2", "The silent e rule", s2), ("s3", "Long vowels at the end of a word", s3), ("s4", "Read sentences", s4)]
    homework = [("Pairs.", "Write five pairs like <em>cap → cape</em>. Read each pair out loud and listen to the vowel change."),
                ("Silent e hunt.", "Find five words with a silent e on food labels, mail, or signs (for example: <em>rice, Coke, sale, store</em>)."),
                ("Little words.", "Write the words me, he, we, she, go, no, so, hi. Use three of them in a short sentence."),
                ("Read to someone.", "Read the six sentences from section 4 to someone at home, or record yourself.")]
    quiz = [
        ("A long vowel…", ["says its own name", "is always at the start of the word", "is never in short words"], 0, {1: "Long vowels can be anywhere.", 2: "go and me are short words with long vowels."}, "A long vowel <strong>says its name</strong>."),
        ("In <strong>cake</strong>, what does the final e do?", ["It makes no sound and makes the a long.", "It sounds like the e in egg."], 0, {}, "The e is <strong>silent</strong> and makes the a long."),
        ("Add e to <strong>kit</strong>.", ["kite", "kitt", "kiet"], 0, {1: "Add the e at the end.", 2: "Add the e at the end, not in the middle."}, "<strong>kite</strong>."),
        ("Which word has a <strong>long</strong> vowel?", ["not", "note", "nut"], 1, {0: "not has a short o.", 2: "nut has a short u."}, "<strong>note</strong>."),
        ("Which word has a <strong>short</strong> vowel?", ["cube", "cub", "cute"], 1, {0: "cube has a silent e: the u is long.", 2: "cute has a silent e: the u is long."}, "<strong>cub</strong>."),
        ("How do you say <strong>home</strong>?", ["with a long o, and no sound for the e", "with two syllables: ho-me"], 0, {}, "<strong>home</strong> has one syllable: the e is silent."),
        ("Which word fits? I need ___ dollars.", ["fiv", "five", "fife"], 1, {0: "Without the e, the i would be short.", 2: "Look at the consonant: it is v."}, "<strong>five</strong>."),
        ("Which word ends in a <strong>long</strong> vowel?", ["she", "shed", "shell"], 0, {1: "shed has a short e.", 2: "shell has a short e."}, "<strong>she</strong>."),
        ("Which word breaks the silent e rule?", ["have", "gave", "cave"], 0, {1: "gave follows the rule: long a.", 2: "cave follows the rule: long a."}, "<strong>have</strong>: the a is short. It is a sight word."),
        ("Read: <em>Close the gate.</em> Which word does NOT have a silent e?", ["the", "close", "gate"], 0, {1: "close ends in a silent e.", 2: "gate ends in a silent e."}, "<strong>the</strong>: its e makes a sound."),
    ]
    rows = [
        ("Short and long", "I hear the difference between short and long vowels.", "I hear it in some pairs.", "They sound the same to me (<a href=\"#s1\">review section 1</a>)."),
        ("Silent e", "I read words with silent e and make the vowel long.", "I sometimes say the e out loud.", "I don't know the rule yet (<a href=\"#s2\">review section 2</a>)."),
        ("Reading sentences", "I read the sentences of section 4 smoothly.", "I read them slowly.", "I need help with many words (<a href=\"#s4\">review section 4</a>)."),
    ]
    closing = "<p>You can read long vowels with a silent e. Next you will meet the <strong>vowel teams</strong>: two vowels that work together to make one long sound, as in <em>rain, see, boat</em>.</p>"
    glossary = [("Long vowel", "A vowel that says its own name: a in cake, i in bike, o in home."), ("Silent e", "An e at the end of a word that makes no sound and makes the vowel before it long."),
                ("Short vowel", "The vowel sound in cat, bed, sit, hot, cup.")]
    connection = ("<p>You can read short words like <em>cap</em>, <em>kit</em>, and <em>hop</em>. Today one small letter, the silent e, will turn them into new words: <em>cape</em>, <em>kite</em>, <em>hope</em>.</p>"
                  "<p><strong>What you need:</strong> your notebook and the sound on.</p>")
    estd = LN.standards([], fund=["RF.2", "RF.3", "RF.4"])
    return C.pagina_leccion(N, LN.title(N), "One silent letter changes the whole word: cap, cape.", ["Reading foundations", "Phonics"],
                            ["<strong>Tell</strong> short vowels from long vowels.", "<strong>Use</strong> the silent e rule to read words.",
                             "<strong>Read</strong> short words that end in a long vowel (me, go, hi).", "<strong>Read</strong> sentences with short and long vowels."],
                            estd, connection, sections, homework, quiz, rows, closing, ("2-2", LN.title("2-2")), glossary, P)


# ---------------------------------------------------------------- practice
def bank_long_short():
    b = []
    for a, z, _ in PAIRS:
        for w, long_ in ((a, False), (z, True)):
            b.append({"enun": f'{LN.listen(w, "Listen", 0.8)} Is the vowel in <strong class="grande">{w}</strong> short or long?', "ops": ["short", "long"], "ok": 1 if long_ else 0, "enOrden": True,
                      "exp": f"<strong>{w}</strong>: " + ("it ends in vowel + consonant + silent e, so the vowel is <strong>long</strong>." if long_ else "no silent e, so the vowel is <strong>short</strong>.")})
    return b


def bank_add_e():
    b = []
    for a, z, _ in PAIRS:
        wrong = [a + a[-1] + "e", a[:-1] + "e" + a[-1]]
        b.append({"enun": f"Add a silent e to <strong class=\"grande\">{a}</strong>. What is the new word?", "ops": [z] + wrong, "ok": 0,
                  "pista": "The e goes at the very end of the word.", "exp": f"<strong>{a} + e = {z}</strong>."})
    return b


def bank_picture():
    b = []
    for w, e in PICS:
        short = None
        for x, y, _ in PAIRS:
            if y == w:
                short = x
        others = random.Random(w).sample([p for p in PICS if p[0] != w], 2)
        ops = [w] + ([short] if short else []) + [o[0] for o in others]
        ops = ops[:3]
        b.append({"enun": f'<span class="emoji-grande" role="img" aria-label="picture">{e}</span><br>Which word names the picture?', "ops": ops, "ok": 0,
                  "pista": "Say the name of the picture. Listen for the long vowel, then find the word with a silent e.", "exp": f"<strong>{w}</strong> {e}."})
    return b


def bank_sentence():
    items = [("I like to ___ my bike.", "ride", ["rid", "red"]), ("Please ___ the door.", "close", ["clos", "clue"]), ("The ___ is late.", "plane", ["plan", "plant"]),
             ("I ___ you can come.", "hope", ["hop", "hip"]), ("We ate ___ at the party.", "cake", ["cak", "kak"]), ("My ___ is on the table.", "phone", ["fon", "phon"]),
             ("Put the ___ in the box.", "tape", ["tap", "tip"]), ("He is ___ years old.", "nine", ["nin", "nun"]), ("___ the blue pen.", "Use", ["Us", "Is"]),
             ("She has a big ___.", "smile", ["smil", "small"]), ("The dog has a ___.", "bone", ["bon", "ban"]), ("I am at ___.", "home", ["hom", "hum"])]
    return [{"enun": f"Choose the word that fits: <strong>{s}</strong>", "ops": [ok] + w, "ok": 0, "pista": "Read the sentence with each word. Which one is a real word that makes sense?",
             "exp": s.replace("___", f"<strong>{ok}</strong>")} for s, ok, w in items]


def practice():
    mods = [
        ("long-short", "Short or long?", C.om("m1", "Look at the end of the word. Is there a silent e?")),
        ("add-e", "Add a silent e", C.om("m2", "One letter at the end makes a new word.")),
        ("picture", "Name the picture", C.om("m3", "Say the name. Find the word that matches.")),
        ("sentences", "Words in sentences", C.om("m4", "Choose the word that makes sense.")),
    ]
    js = (C.js_datos("LS", bank_long_short()) + C.js_datos("AE", bank_add_e()) + C.js_datos("PI", bank_picture()) + C.js_datos("SE", bank_sentence()) +
          'creaBanco("m1", LS);\ncreaBanco("m2", AE);\ncreaBanco("m3", PI);\ncreaBanco("m4", SE);\n')
    return C.pagina_practica(N, LN.title(N), "Four activities · the exercises change every time · two tries on each one", mods, js)


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
