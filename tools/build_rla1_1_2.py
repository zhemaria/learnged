# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 1 · Lesson 1.2 · Consonant sounds and short vowels.
The browser voice reads whole words well but not single sounds, so the five short-vowel sounds and three
sound-by-sound words are recordings (rla/audio/a-short.mp3 … ; see RECORDINGS). Until a file exists, its
button stays hidden and a note asks the student to say the sound out loud.
Use: python3 tools/build_rla1_1_2.py
"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C

LN.level(1)
N = "1-2"

# file in rla/audio/, what you hear
RECORDINGS = [("a-short", "/a/ as in apple"), ("e-short", "/e/ as in egg"), ("i-short", "/i/ as in it"), ("o-short", "/o/ as in on"), ("u-short", "/u/ as in up"),
              ("cat-sounds", "/k/ … /a/ … /t/ … cat!"), ("map-sounds", "/mmm/ … /a/ … /p/ … map!"), ("sun-sounds", "/sss/ … /u/ … /nnn/ … sun!")]

# consonant, key word, emoji, long (can stretch) or quick
CONS = [("m", "map", "🗺️", "long"), ("s", "sun", "☀️", "long"), ("f", "fan", "🪭", "long"), ("l", "leg", "🦵", "long"), ("n", "net", "🥅", "long"),
        ("r", "red", "🔴", "long"), ("v", "van", "🚐", "long"), ("z", "zip", "🤐", "long"), ("h", "hat", "🎩", "quick"), ("b", "bed", "🛏️", "quick"),
        ("c", "cup", "☕", "quick"), ("d", "dog", "🐶", "quick"), ("g", "gum", "🍬", "quick"), ("j", "jet", "✈️", "quick"), ("k", "kid", "🧒", "quick"),
        ("p", "pen", "🖊️", "quick"), ("t", "ten", "🔟", "quick"), ("w", "wet", "💧", "quick"), ("y", "yes", "👍", "quick")]
VOW = [("a", "apple", "🍎", "a-short"), ("e", "egg", "🥚", "e-short"), ("i", "it", "👉", "i-short"), ("o", "on", "🔛", "o-short"), ("u", "up", "⬆️", "u-short")]
FAMILIES = [("-at", ["cat", "hat", "mat", "sat", "bat"]), ("-an", ["can", "man", "pan", "van", "fan"]), ("-et", ["bet", "get", "jet", "net", "wet"]),
            ("-it", ["bit", "fit", "hit", "sit", "kit"]), ("-op", ["hop", "mop", "pop", "top", "shop"][:4]), ("-ug", ["bug", "hug", "mug", "rug", "jug"])]
# word, emoji (for the picture activities)
PICS = [("cat", "🐱"), ("hat", "🎩"), ("van", "🚐"), ("map", "🗺️"), ("bed", "🛏️"), ("pen", "🖊️"), ("ten", "🔟"), ("net", "🥅"), ("pig", "🐷"),
        ("six", "6️⃣"), ("lip", "👄"), ("dog", "🐶"), ("pot", "🍲"), ("box", "📦"), ("sun", "☀️"), ("cup", "☕"), ("bus", "🚌"), ("bug", "🐛"),
        ("rat", "🐀"), ("web", "🕸️"), ("fox", "🦊"), ("pan", "🍳"), ("zip", "🤐"), ("hen", "🐔")]


def tiles(word):
    t = "".join(f'<span class="ft{" v" if ch in "aeiou" else ""}">{ch}</span>' for ch in word)
    return f'<p class="cvc">{t}<span class="igual" aria-hidden="true">→</span>{LN.listen(word, word, 0.75)}</p>'


def lesson():
    P = C.Practicas()
    rows = [[f'<strong class="grande">{c}</strong>', f'{LN.listen(w, w, 0.8)} <span aria-hidden="true">{e}</span>',
             "you can stretch it" if k == "long" else "quick, like a tap"] for c, w, e, k in CONS]
    s1 = f"""<p>In Lesson 1.1 you learned the <strong>names</strong> of the letters. To <strong>read</strong>, you use their <strong>sounds</strong>. You look at a letter and say the sound it makes. This is called <strong>decoding</strong>.</p>
{C.caja("ojo", "The golden rule", "<p>To read a word, use the <strong>sounds</strong>, not the names. If you say the names of c-a-t (“see-ay-tee”), you get nothing. If you say the sounds, /k/ /a/ /t/, you get <em>cat</em>.</p>")}
<h3>Consonant sounds</h3>
<p>Each consonant below starts a key word. Listen to the word and say only its <strong>first sound</strong>. Some sounds are <strong>long</strong>: you can stretch them (mmm, sss, fff). Others are <strong>quick</strong>: they come out like a tap (b, t, p). Don't add a vowel at the end: the sound of b is a short /b/, not “buh.”</p>
{LN.VOICE_NOTE}
{C.tabla("Consonant sounds with a key word", ["Letter", "Key word", "The sound is…"], rows)}
{C.caja("tip", "Two letters, one sound", "<p><strong>c</strong> and <strong>k</strong> often make the same sound: /k/, as in <em>cup</em> and <em>kid</em>. You will learn more about this in Topic 3.</p>")}
{P("Check", "What is the <strong>first sound</strong> in <strong>sun</strong>?", ["/s/, a long hiss: sss", "the letter name “ess”"], 0, {},
   "The first sound is <strong>/s/</strong>: sss. “Ess” is the name of the letter, not its sound.")}"""

    vrows = []
    for v, w, e, key in VOW:
        vrows.append([f'<strong class="grande">{v}</strong>', f'{LN.listen(w, w, 0.75)} <span aria-hidden="true">{e}</span>', LN.recorded(key, "the sound")])
    s2 = f"""<p>Each vowel can make more than one sound. In this topic you will learn the <strong>short</strong> sound of each vowel. Short vowels are the sounds in the middle of many small words: c<strong>a</strong>t, b<strong>e</strong>d, s<strong>i</strong>t, h<strong>o</strong>t, c<strong>u</strong>p.</p>
{C.tabla("The five short vowels", ["Vowel", "Key word", "Short sound"], vrows)}
<p class="nota-audio" data-nota="a-short e-short i-short o-short u-short">🗣️ <strong>Say the sounds out loud yourself:</strong> say the key word slowly and keep only the first sound. The recorded sounds will be here soon.</p>
<h3>Listen for the vowel</h3>
<p>Listen to each word. Which short vowel do you hear in the middle? Say it, then open the answer.</p>
<ul class="lista-limpia">
<li>{LN.listen("bed", "word 1", 0.7)} <details class="transc"><summary>Answer</summary><p><em>bed</em>: the vowel is <strong>e</strong>, as in <em>egg</em>.</p></details></li>
<li>{LN.listen("pin", "word 2", 0.7)} <details class="transc"><summary>Answer</summary><p><em>pin</em>: the vowel is <strong>i</strong>, as in <em>it</em>.</p></details></li>
<li>{LN.listen("hot", "word 3", 0.7)} <details class="transc"><summary>Answer</summary><p><em>hot</em>: the vowel is <strong>o</strong>, as in <em>on</em>.</p></details></li>
<li>{LN.listen("bus", "word 4", 0.7)} <details class="transc"><summary>Answer</summary><p><em>bus</em>: the vowel is <strong>u</strong>, as in <em>up</em>.</p></details></li>
</ul>
{LN.puente('''<p>El español tiene <strong>cinco sonidos de vocal</strong>, y cada vocal suena siempre igual. El inglés tiene muchos más, y las vocales <strong>cortas</strong> son nuevas para el oído hispano:</p>
<ul>
<li><strong>a corta</strong> (<em>cat, man</em>): está entre nuestra «a» y nuestra «e». Abra bien la boca, como si fuera a sonreír.</li>
<li><strong>i corta</strong> (<em>sit, ship</em>): más relajada y breve que nuestra «i». Si la alarga, sale otra palabra: <em>ship</em> (barco) no es <em>sheep</em> (oveja).</li>
<li><strong>u corta</strong> (<em>cup, bus</em>): suena parecido a una «a» corta y relajada, no a nuestra «u».</li>
<li><strong>o corta</strong> (<em>hot, on</em>): en EE. UU. suena casi como una «a» abierta.</li>
</ul>
<p>Otra diferencia: en inglés <strong>las consonantes finales se pronuncian</strong>. <em>Cat</em>, <em>cap</em> y <em>can</em> son tres palabras distintas; si se come la última letra, no se entiende cuál dijo. Y la <strong>b</strong> y la <strong>v</strong> suenan distinto: <em>van</em> (furgoneta) no es <em>ban</em> (prohibir). Para la v, los dientes de arriba tocan el labio de abajo.</p>''')}
{P("Check", "Which word has the <strong>short a</strong> sound, as in <em>apple</em>?", ["cap", "cup", "cop"], 0,
   {1: "cup has the short u, as in up.", 2: "cop has the short o, as in on."}, "<strong>cap</strong>: c-<strong>a</strong>-p.")}"""

    fam = "".join(f'<li><strong>{f}</strong>: {" ".join(LN.listen(w, w, 0.8) for w in ws)}</li>' for f, ws in FAMILIES)
    s3 = f"""<p>Now you can read words. Say each sound, left to right, then push the sounds together. This is called <strong>blending</strong>.</p>
{tiles("cat")}
<p>Say /k/ … /a/ … /t/. Now say them faster: /k/-/a/-/t/. Faster again: <strong>cat</strong>!</p>
<p>{LN.recorded("cat-sounds", "c-a-t, sound by sound")} {LN.recorded("map-sounds", "m-a-p, sound by sound")} {LN.recorded("sun-sounds", "s-u-n, sound by sound")}</p>
<p class="nota-audio" data-nota="cat-sounds map-sounds sun-sounds">🗣️ <strong>Say it yourself:</strong> stretch the long sounds (mmm, sss, nnn), tap the quick ones (k, t, p), and then say the whole word.</p>
{tiles("map")}
{tiles("sun")}
{tiles("bed")}
{tiles("pig")}
<h3>Word families</h3>
<p>Words that end the same way belong to the same <strong>family</strong>. If you can read <em>cat</em>, you can read <em>hat</em>, <em>mat</em>, and <em>sat</em>: change only the first sound.</p>
<ul class="familias">{fam}</ul>
{C.caja("tip", "One sound changes, the word changes", "<p>Change the first letter: <em>cat → hat → mat</em>. Change the last letter: <em>cap → can → cat</em>. Change the vowel: <em>bat → bet → bit → but</em>. Each time, read the new word out loud.</p>")}
{P("Check", "Blend the sounds: /h/ … /o/ … /p/. What word is it?", ["hip", "hop", "hut"], 1,
   {0: "The vowel is o, not i.", 2: "Look at the vowel and the last sound again."}, "<strong>h-o-p = hop</strong>.")}"""

    sentences = ["The cat sat on a mat.", "Dad has a red van.", "Get the pot and the cup.", "A big bug is on the rug.", "Ten men sit in the sun.", "Can Pam fix the fan?"]
    sl = "".join(f'<li><span class="frase-lect">{x}</span> {LN.listen(x, "", 0.8)}</li>' for x in sentences)
    s4 = f"""<p>These sentences use short-vowel words and three little words you will see in almost everything you read: <strong>the</strong>, <strong>a</strong>, and <strong>is</strong>. Read each sentence out loud. Use the 🔊 button only to check yourself.</p>
<ol class="frases-lect">{sl}</ol>
{C.caja("tip", "Read it three times", "<p>First time: sound out each word slowly. Second time: read the whole sentence. Third time: read it like you are talking to a friend. Your reading gets smoother each time.</p>")}"""

    sections = [("s1", "Letters have sounds: consonants", s1), ("s2", "The five short vowels", s2),
                ("s3", "Blending sounds into words", s3), ("s4", "Read short sentences", s4)]
    homework = [("Sound hunt.", "Find five things in your home whose names start with a consonant from the table (for example: <em>mop, soap, fan</em>). Say the first sound of each."),
                ("Word family list.", "Pick one family (-at, -an, -et, -it, -op, -ug). Write all the words you can make by changing the first letter. Read them out loud."),
                ("Change one letter.", "Start with <em>cat</em>. Change one letter at a time to make a new word: <em>cat → cot → hot → hop…</em> How long can you go?"),
                ("Read to someone.", "Read the six sentences from section 4 to someone at home, or record yourself on your phone.")]
    quiz = [
        ("To read a word, what do you use?", ["the names of the letters", "the sounds of the letters"], 1, {}, "You use the <strong>sounds</strong>: /k/ /a/ /t/ = cat."),
        ("What is the first sound in <strong>map</strong>?", ["/m/", "/a/", "/p/"], 0, {1: "That is the middle sound.", 2: "That is the last sound."}, "<strong>/m/</strong>: mmm-ap."),
        ("What is the last sound in <strong>bus</strong>?", ["/b/", "/u/", "/s/"], 2, {0: "That is the first sound.", 1: "That is the middle sound."}, "<strong>/s/</strong>: bu-sss."),
        ("Which word has the <strong>short e</strong>, as in <em>egg</em>?", ["pen", "pin", "pan"], 0, {1: "pin has the short i.", 2: "pan has the short a."}, "<strong>pen</strong>."),
        ("Which word has the <strong>short u</strong>, as in <em>up</em>?", ["hat", "hut", "hot"], 1, {0: "hat has the short a.", 2: "hot has the short o."}, "<strong>hut</strong>."),
        ("Blend: /s/ … /i/ … /t/", ["sat", "sit", "set"], 1, {0: "The vowel is i.", 2: "The vowel is i, not e."}, "<strong>s-i-t = sit</strong>."),
        ("Blend: /j/ … /e/ … /t/", ["jet", "jot", "get"], 0, {1: "The vowel is e.", 2: "The first sound is /j/."}, "<strong>j-e-t = jet</strong>."),
        ("Which word is in the <strong>-ug</strong> family?", ["rug", "rag", "rig"], 0, {1: "rag ends in -ag.", 2: "rig ends in -ig."}, "<strong>rug</strong>: r + ug."),
        ("Change the first letter of <strong>van</strong> to <strong>m</strong>. What is the new word?", ["man", "vat", "men"], 0, {1: "Change only the first letter.", 2: "The vowel stays the same: a."}, "<strong>man</strong>."),
        ("What is the missing vowel? <strong>c_p</strong> ☕ (you drink from it)", ["a", "u", "o"], 1, {0: "cap is a hat.", 2: "cop is a police officer."}, "<strong>cup</strong>."),
    ]
    rows_r = [
        ("Consonant sounds", "I say the sound of each consonant, without adding a vowel.", "I know most of them.", "I still say the names (<a href=\"#s1\">review section 1</a>)."),
        ("Short vowels", "I hear and say the five short vowels.", "I mix up two of them (often e and i, or o and u).", "I can't tell them apart yet (<a href=\"#s2\">review section 2</a>)."),
        ("Blending", "I read three-letter words by blending the sounds.", "I read them slowly, sound by sound.", "I need help to blend (<a href=\"#s3\">review section 3</a>)."),
    ]
    closing = "<p>You can now read hundreds of short words. Next, you will use your reading on the street: <strong>signs</strong>, the short words that tell you where to go and how to stay safe.</p>"
    glossary = [("Decoding", "Reading a word by turning each letter into its sound and putting the sounds together."), ("Short vowel", "The vowel sound in cat, bed, sit, hot, cup."),
                ("Blending", "Pushing sounds together to say a word: /k/ /a/ /t/ → cat."), ("Word family", "Words that end the same way: cat, hat, mat.")]
    connection = ("<p>You know the names of the 26 letters. Today you will learn what they <strong>say</strong>, and you will read your first words and sentences.</p>"
                  "<p><strong>What you need:</strong> your notebook and the sound on. Say every sound and every word <strong>out loud</strong>: your ears and your mouth help your eyes learn.</p>")
    estd = LN.standards([], fund=["RF.2", "RF.3", "RF.4"])
    return C.pagina_leccion(N, LN.title(N), "Sound by sound, a word is born: c-a-t, cat.", ["Reading foundations", "Phonics"],
                            ["<strong>Say</strong> the sound of each consonant.", "<strong>Hear and say</strong> the five short vowels.",
                             "<strong>Blend</strong> sounds to read three-letter words.", "<strong>Read</strong> word families and short sentences."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("1-3", LN.title("1-3")), glossary, P)


# ---------------------------------------------------------------- practice
def bank_vowel():
    b = []
    for w, e in PICS:
        v = [ch for ch in w if ch in "aeiou"][0]
        others = [x for x in "aeiou" if x != v]
        b.append({"enun": f'<span class="emoji-grande" aria-hidden="true">{e}</span> <strong class="grande">{w.replace(v, "_", 1)}</strong><br>Which vowel is missing?',
                  "ops": [v] + random.Random(w).sample(others, 2), "ok": 0, "pista": "Say the name of the picture slowly. Listen to the middle sound.",
                  "exp": f"<strong>{w}</strong>: the vowel is <strong>{v}</strong>."})
    return b


def bank_picture():
    b = []
    for w, e in PICS:
        others = random.Random(w + "x").sample([p for p in PICS if p[0] != w], 2)
        b.append({"enun": f'Read the word: <strong class="grande">{w}</strong><br>Which picture is it?',
                  "ops": [f'<span class="emoji-grande" role="img" aria-label="{w}">{e}</span>'] +
                         [f'<span class="emoji-grande" aria-hidden="true">{o[1]}</span><span class="cap-oculto">another picture</span>' for o in others],
                  "ok": 0, "pista": "Say each sound, left to right, then blend them.", "exp": f"<strong>{w}</strong> {e}."})
    return b


def bank_blend():
    words = ["bat", "bed", "big", "box", "bug", "cap", "cot", "cut", "dig", "fan", "fit", "fun", "hen", "hit", "hop", "hug", "jam", "jet", "kid", "leg",
             "lip", "log", "map", "mud", "net", "nut", "pan", "pet", "pin", "pot", "rag", "red", "rip", "rub", "sad", "sip", "sun", "tag", "ten", "tub", "van", "web", "wig", "yes"]
    b = []
    for w in words:
        v = w[1]
        same_start = [x for x in words if x[0] == w[0] and x != w]
        swap = w[0] + ("u" if v != "u" else "a") + w[2]
        ops = [w, swap, (same_start[0] if same_start else w[::-1])]
        if len(set(ops)) < 3:
            ops = [w, swap, w[0] + "o" + w[2] if v != "o" else w[0] + "i" + w[2]]
        b.append({"enun": f"Blend the sounds: <strong class=\"grande\">/{w[0]}/ … /{w[1]}/ … /{w[2]}/</strong><br>What word is it?", "ops": ops, "ok": 0,
                  "pista": "Look at the middle sound, the vowel. Then check the first and last sounds.", "exp": f"<strong>{w[0]}-{w[1]}-{w[2]} = {w}</strong>."})
    return b


def bank_family():
    b = []
    rnd = random.Random(3)
    allw = [(f, w) for f, ws in FAMILIES for w in ws]
    for f, ws in FAMILIES:
        for w in ws:
            others = rnd.sample([x for g, x in allw if g != f], 2)
            target = rnd.choice([x for x in ws if x != w])
            b.append({"enun": f"Which word <strong>rhymes</strong> with <strong class=\"grande\">{target}</strong>? (It is in the same family: <strong>{f}</strong>.)",
                      "ops": [w] + others, "ok": 0, "pista": "Rhyming words end the same way. Look at the last two letters.",
                      "exp": f"<strong>{target}</strong> and <strong>{w}</strong> both end in <strong>{f[1:]}</strong>."})
    return b


def practice():
    mods = [
        ("vowel", "Which vowel is missing?", C.om("m1", "Say the name of the picture. Listen for the middle sound.")),
        ("picture", "Read the word, find the picture", C.om("m2", "Sound it out, then blend.")),
        ("blend", "Blend the sounds", C.om("m3", "Say each sound, then push them together.")),
        ("family", "Word families", C.om("m4", "Words in the same family end the same way.")),
    ]
    js = (C.js_datos("VOW", bank_vowel()) + C.js_datos("PIC", bank_picture()) + C.js_datos("BLE", bank_blend()) + C.js_datos("FAM", bank_family()) +
          'creaBanco("m1", VOW);\ncreaBanco("m2", PIC);\ncreaBanco("m3", BLE);\ncreaBanco("m4", FAM);\n')
    return C.pagina_practica(N, LN.title(N), "Four activities · the exercises change every time · two tries on each one", mods, js)


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
