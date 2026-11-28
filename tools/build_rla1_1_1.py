# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 1 · Lesson 1.1 · The alphabet.
Written for English (not a translation of the Spanish path). Letter names are read by the browser
voice; letter SOUNDS come in Lesson 1.2.
Use: python3 tools/build_rla1_1_1.py
"""
import json, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C

LN.level(1)
N = "1-1"

# letter, key word, emoji, how the voice should say the letter name
ABC = [("A", "apple", "🍎", "ay"), ("B", "ball", "⚽", "bee"), ("C", "cat", "🐱", "see"), ("D", "dog", "🐶", "dee"), ("E", "egg", "🥚", "ee"),
       ("F", "fish", "🐟", "ef"), ("G", "goat", "🐐", "gee"), ("H", "hat", "🎩", "aitch"), ("I", "ink", "🖋️", "eye"), ("J", "jam", "🍓", "jay"),
       ("K", "key", "🔑", "kay"), ("L", "lamp", "💡", "el"), ("M", "map", "🗺️", "em"), ("N", "nest", "🪺", "en"), ("O", "octopus", "🐙", "oh"),
       ("P", "pig", "🐷", "pee"), ("Q", "queen", "👑", "cue"), ("R", "rug", "🧶", "ar"), ("S", "sun", "☀️", "ess"), ("T", "top", "🔝", "tee"),
       ("U", "umbrella", "☂️", "you"), ("V", "van", "🚐", "vee"), ("W", "web", "🕸️", "double you"), ("X", "fox", "🦊", "ex"), ("Y", "yarn", "🧵", "why"),
       ("Z", "zipper", "🤐", "zee")]
VOWELS = "AEIOU"
LETRAS = "ABDEFGHLMNQRT"   # pairs whose capital and small letters look different


def abc_json():
    return json.dumps([{"M": L, "m": L.lower(), "p": w, "e": e, "n": "", "v": v} for L, w, e, v in ABC], ensure_ascii=False).replace("'", "&#39;")


def spell(word):
    """Button that spells a word letter by letter with the voice (B. U. S.)."""
    say = ". ".join(ABC[ord(c) - 65][3] for c in word.upper()) + "."
    return f'<button type="button" class="btn-voz" data-hablar="{say}" data-vel="0.7"><span aria-hidden="true">🔊</span> Listen to the spelling</button>'


def lesson():
    P = C.Practicas()
    s1 = f"""<p>English uses <strong>26 letters</strong>. Every word you read is made of these letters. Each letter has two shapes:</p>
{C.tabla("Two shapes of each letter", ["Shape", "What it looks like", "Example"], [
        ["Capital letter", "Big. All capital letters are the same height.", "<span class=\"letras-sep\">A&nbsp; B&nbsp; M&nbsp; T</span>"],
        ["Small letter", "Small. Some go up (b, d, h, k, l, t) and some go down (g, j, p, q, y).", "<span class=\"letras-sep\">a&nbsp; b&nbsp; m&nbsp; t</span>"]])}
<p>Capital letters are also called <strong>uppercase</strong> letters. Small letters are also called <strong>lowercase</strong> letters.</p>
<h3>The alphabet with pictures</h3>
<p>Tap a letter. You will hear its <strong>name</strong> and a word that starts with it. Go through it three times:</p>
<ol>
<li><strong>First time:</strong> tap the letters one by one and listen.</li>
<li><strong>Second time:</strong> press “Listen to the whole alphabet” and say each letter with the voice.</li>
<li><strong>Third time:</strong> say the alphabet by yourself. Check the screen when you are not sure.</li>
</ol>
{LN.VOICE_NOTE}
<p><button type="button" class="btn-voz" id="abc1-todo"><span aria-hidden="true">🔊</span> Listen to the whole alphabet</button>
<button type="button" class="btn-voz" id="abc1-parar"><span aria-hidden="true">⏹</span> Stop</button></p>
<div class="abc" id="abc1" data-abc='{abc_json()}'></div>
{C.caja("tip", "Look at X", "<p>Very few words start with X. That is why the picture for X is a <em>fox</em>: the X is at the end. You will see X at the end of many short words: <em>box, six, tax, mix</em>.</p>")}
{LN.puente('''<p>El inglés tiene <strong>26 letras</strong>: las del español sin la <strong>ñ</strong>. Las letras son casi las mismas, pero los <strong>nombres</strong> cambian, y eso confunde al deletrear (por teléfono, en una oficina, en el banco):</p>
<table class="tabla-ej"><thead><tr><th scope="col">Letra</th><th scope="col">En inglés suena como…</th><th scope="col">Cuidado</th></tr></thead><tbody>
<tr><th scope="row">A</th><td>«ei»</td><td>No es «a».</td></tr>
<tr><th scope="row">E</th><td>«i»</td><td>Se confunde con la I del español.</td></tr>
<tr><th scope="row">I</th><td>«ai»</td><td>No es «i».</td></tr>
<tr><th scope="row">G</th><td>«yi»</td><td>Se confunde con la J.</td></tr>
<tr><th scope="row">J</th><td>«yei»</td><td>Se confunde con la G.</td></tr>
<tr><th scope="row">H</th><td>«eich»</td><td>No es «hache».</td></tr>
<tr><th scope="row">R</th><td>«ar»</td><td></td></tr>
<tr><th scope="row">W</th><td>«dabliu»</td><td></td></tr>
<tr><th scope="row">Y</th><td>«uai»</td><td></td></tr>
<tr><th scope="row">Z</th><td>«zi»</td><td>En Inglaterra, «zed».</td></tr>
</tbody></table>
<p>Truco para deletrear sin confusiones: diga una palabra con cada letra, como hacen las operadoras: «<em>G as in goat, J as in jam</em>».</p>''')}
{P("Check", "How many letters are there in the English alphabet?", ["24", "26", "27"], 1,
   {0: "Count again with the alphabet above: from A to Z.", 2: "27 is the Spanish alphabet, which has one more letter (ñ)."},
   "There are <strong>26</strong> letters, from A to Z.")}"""

    s2 = f"""<p>Every letter has a <strong>name</strong> and a <strong>sound</strong>.</p>
<ul>
<li>The <strong>name</strong> is what you say when you <strong>spell</strong> a word: B is “bee.”</li>
<li>The <strong>sound</strong> is what the letter says <strong>inside a word</strong>: in <em>ball</em>, B says /b/.</li>
</ul>
<p>Today you will use the names. In Lesson 1.2 you will use the sounds to read words.</p>
<h3>Vowels and consonants</h3>
<p>Five letters are <strong>vowels</strong>: <strong>A, E, I, O, U</strong>. Sometimes Y works like a vowel too (<em>my, gym</em>). All the other letters are <strong>consonants</strong>. Almost every word has at least one vowel.</p>
<p class="fila-letras" aria-label="The alphabet. Vowels: A, E, I, O, U.">{" ".join(f'<strong>{L}</strong>' if L in VOWELS else f'<span>{L}</span>' for L, *_ in ABC)}</p>
<p class="nota-fina">The vowels are in <strong>bold</strong>.</p>
<h3>Spelling out loud</h3>
<p>People ask you to spell things all the time: “Can you spell your last name?” “What is your email?” To spell, you say the <strong>names</strong> of the letters, one by one.</p>
<p>Listen to the spelling. What word is it? Say it, then open the answer.</p>
<ul class="lista-limpia">
<li>{spell("bus")} <details class="transc"><summary>Answer</summary><p>B-U-S spells <strong>bus</strong>.</p></details></li>
<li>{spell("milk")} <details class="transc"><summary>Answer</summary><p>M-I-L-K spells <strong>milk</strong>.</p></details></li>
<li>{spell("job")} <details class="transc"><summary>Answer</summary><p>J-O-B spells <strong>job</strong>.</p></details></li>
</ul>
{C.caja("ojo", "Letters that are easy to mix up", "<p>Look closely at <strong>b d p q</strong>. They are the same shape turned around. A trick for b and d: make a fist with each hand, thumbs up. The left hand looks like <strong>b</strong>, the right hand looks like <strong>d</strong>, like the word <em>bed</em>.</p>")}
{P("Check", "Which of these letters are <strong>all vowels</strong>?", ["A, B, C", "A, E, O", "M, N, S"], 1,
   {0: "B and C are consonants.", 2: "M, N, and S are all consonants."}, "<strong>A, E, O</strong> are vowels. The five vowels are A, E, I, O, U.")}"""

    s3 = f"""<p><strong>ABC order</strong> (alphabetical order) means putting words in the order of the alphabet. You use it more than you think:</p>
<ul>
<li>the <strong>contacts</strong> in your phone,</li>
<li>a <strong>list of names</strong> at a clinic or a school office,</li>
<li>a <strong>dictionary</strong> and the index of a book,</li>
<li>the <strong>aisles</strong> and shelves in some stores and libraries.</li>
</ul>
<h3>How to put words in ABC order</h3>
{C.ejemplo("Put these words in ABC order: <em>milk, bread, eggs</em>", [
        ("1", "Look at the <strong>first letter</strong> of each word: <strong>m</strong>ilk, <strong>b</strong>read, <strong>e</strong>ggs."),
        ("2", "Find those letters in the alphabet: B comes first, then E, then M."),
        ("3", "Write the words in that order: <strong>bread, eggs, milk</strong>.")])}
{C.ejemplo("What if two words start with the same letter? <em>bus, bank</em>", [
        ("1", "Both start with <strong>b</strong>. Look at the <strong>second letter</strong>: b<strong>u</strong>s, b<strong>a</strong>nk."),
        ("2", "A comes before U, so <strong>bank</strong> goes first: <strong>bank, bus</strong>.")])}
{P("Check", "Which word comes <strong>first</strong> in ABC order?", ["rent", "food", "work"], 1,
   {0: "R comes after F in the alphabet.", 2: "W is near the end of the alphabet."}, "<strong>food</strong>: F comes before R and W.")}"""

    s4 = f"""<p>When you read, you see capital letters and small letters mixed together. Your eyes need to know that <strong>G</strong> and <strong>g</strong> are the same letter.</p>
<p>Tap a capital letter on the left. Then tap its small letter on the right.</p>
<div class="emparejar" id="emp1" data-letras="{LETRAS}" data-n="7">
<div class="emp-cols"></div>
<p class="fb emp-estado" role="status" aria-live="polite"></p>
<p><button type="button" class="btn-sec emp-otra">More letters</button></p>
</div>
{C.caja("tip", "Your name, your letters", "<p>Write your first name and your last name with a capital letter at the start and small letters after: <em>Maria Lopez</em>, not <em>MARIA LOPEZ</em> or <em>maria lopez</em>. On many forms, though, you will be asked to write in <strong>all capitals</strong> (“PLEASE PRINT IN CAPITAL LETTERS”). You will practice forms in Topic 7.</p>")}
{P("Check", "Which is the small letter for <strong>Q</strong>?", ["p", "q", "g"], 1,
   {0: "p goes down on the left side. Q's small letter goes down on the right side.", 2: "g has a curl at the bottom. Look again."}, "<strong>Q q</strong>.")}"""

    sections = [("s1", "26 letters, two shapes", s1), ("s2", "Letter names, vowels, and consonants", s2),
                ("s3", "ABC order", s3), ("s4", "Match capital and small letters", s4)]
    homework = [("Say it, write it.", "Say the alphabet out loud two times. Then write it in capital letters and in small letters."),
                ("Spell your name.", "Spell your first and last name out loud, using the letter names. Then spell your street name."),
                ("Five words in ABC order.", "Write five things from your kitchen (for example: <em>salt, rice, eggs, milk, bread</em>). Put them in ABC order."),
                ("Find it in your phone.", "Open your phone contacts. See how the names are in ABC order. Find one name that starts with each vowel: A, E, I, O, U.")]
    quiz = [
        ("How many letters are in the English alphabet?", ["26", "24", "27"], 0, {1: "Count from A to Z.", 2: "That is the Spanish alphabet."}, "<strong>26</strong> letters."),
        ("Which letter is a <strong>vowel</strong>?", ["T", "O", "S"], 1, {0: "T is a consonant.", 2: "S is a consonant."}, "<strong>O</strong>. The vowels are A, E, I, O, U."),
        ("Which is the <strong>capital</strong> letter for <strong>r</strong>?", ["P", "R", "B"], 1, {0: "P is the capital for p.", 2: "B is the capital for b."}, "<strong>R r</strong>."),
        ("Which is the <strong>small</strong> letter for <strong>D</strong>?", ["b", "d", "p"], 1, {0: "b has its round part on the right. Look at the round part of d.", 2: "p goes down."}, "<strong>D d</strong>."),
        ("What do you say when you <strong>spell</strong> a word?", ["The names of the letters", "The sounds of the letters"], 0, {}, "To spell, you say the <strong>names</strong>: B-U-S."),
        ("Which word comes <strong>first</strong> in ABC order?", ["cash", "bill", "pay"], 1, {0: "C comes after B.", 2: "P comes after B and C."}, "<strong>bill</strong>: B comes first."),
        ("Which word comes <strong>first</strong> in ABC order?", ["sun", "sale", "shop"], 1, {0: "All start with s. Look at the second letter: u, a, h.", 2: "All start with s. Look at the second letter: h comes after a."}, "<strong>sale</strong>: s-<strong>a</strong> comes before s-<strong>h</strong> and s-<strong>u</strong>."),
        ("Which list is in ABC order?", ["dog, cat, egg", "cat, dog, egg", "egg, dog, cat"], 1, {0: "C comes before D.", 2: "This list is backward."}, "<strong>cat, dog, egg</strong>: C, D, E."),
        ("Which letter usually <strong>ends</strong> a word, not starts it?", ["X", "B", "M"], 0, {1: "Many words start with B: bus, ball.", 2: "Many words start with M: map, milk."}, "<strong>X</strong>: box, six, fox."),
        ("A form says: PLEASE PRINT IN CAPITAL LETTERS. How do you write your city?", ["chicago", "CHICAGO", "Chicago"], 1, {0: "These are small letters.", 2: "This mixes capital and small letters."}, "<strong>CHICAGO</strong>: all capital letters."),
    ]
    rows = [
        ("Capital and small letters", "I match every capital letter with its small letter.", "I mix up a few (b, d, p, q).", "I mix up many letters (<a href=\"#s1\">review section 1</a>)."),
        ("Letter names and spelling", "I spell my name and short words out loud.", "I spell slowly and need to check some names.", "I don't know many letter names yet (<a href=\"#s2\">review section 2</a>)."),
        ("ABC order", "I put words in ABC order, even when they start with the same letter.", "I can do it with the first letter only.", "I am not sure yet (<a href=\"#s3\">review section 3</a>)."),
    ]
    closing = "<p>You know the 26 letters, their two shapes, and their names. Next you will learn what each letter <strong>says</strong> inside a word, and you will read your first words: <em>cat, map, sun</em>.</p>"
    glossary = [("Alphabet", "The 26 letters of English, in order from A to Z."), ("Capital letter (uppercase)", "The big shape of a letter: A, B, C."),
                ("Small letter (lowercase)", "The small shape of a letter: a, b, c."), ("Vowel", "A, E, I, O, U (and sometimes Y)."),
                ("Consonant", "Any letter that is not a vowel: B, C, D, F…"), ("ABC order", "Putting words in the order of the alphabet (also called alphabetical order).")]
    connection = ("<p>Welcome to reading and writing in English. In this first lesson you will get to know the 26 letters: how they look, what they are called, and how to put words in ABC order.</p>"
                  "<p><strong>What you need:</strong> a notebook, a pencil, and the sound on. The <strong>🔊 Voice</strong> button at the top reads the page out loud for you. Turn it off if you don't need it.</p>")
    estd = LN.standards([], fund=["RF.1", "RF.3"])
    return C.pagina_leccion(N, LN.title(N), "Twenty-six letters: everything you will read is made of them.", ["Reading foundations", "The alphabet"],
                            ["<strong>Name</strong> the 26 letters of the alphabet.", "<strong>Match</strong> each capital letter with its small letter.",
                             "<strong>Tell</strong> vowels from consonants.", "<strong>Spell</strong> words out loud with the letter names.", "<strong>Put</strong> words in ABC order."],
                            estd, connection, sections, homework, quiz, rows, closing, ("1-2", LN.title("1-2")), glossary, P)


# ---------------------------------------------------------------- practice
def bank_match():
    look = {"b": "dpq", "d": "bpq", "p": "qbd", "q": "pgd", "g": "qjy", "h": "nkb", "n": "mhu", "m": "nwh", "e": "aco", "a": "eod",
            "f": "tlj", "t": "fli", "l": "itj", "r": "nvt", "i": "jlt", "j": "igy", "y": "vgj", "u": "vnw", "w": "vmu"}
    b = []
    for small, wrong in look.items():
        L = small.upper()
        b.append({"enun": f"Which is the <strong>small</strong> letter for <strong class=\"grande\">{L}</strong>?", "ops": [small] + list(wrong[:2]), "ok": 0,
                  "pista": "Look at the shape. Picture the letter in a word you know.", "exp": f"<strong>{L} {small}</strong>."})
        b.append({"enun": f"Which is the <strong>capital</strong> letter for <strong class=\"grande\">{small}</strong>?", "ops": [L] + [w.upper() for w in wrong[:2]], "ok": 0,
                  "pista": "Find the big shape of the same letter.", "exp": f"<strong>{L} {small}</strong>."})
    return b


def bank_order():
    rnd = random.Random(11)
    words = ["apple", "bank", "bread", "bus", "cash", "clinic", "coffee", "doctor", "egg", "family", "fish", "gas", "home", "job", "key", "lamp",
             "milk", "money", "nurse", "office", "pay", "rice", "rent", "salt", "school", "shop", "sun", "table", "time", "van", "water", "work", "yes"]
    b = []
    for _ in range(30):
        w = rnd.sample(words, 3)
        first = sorted(w)[0]
        b.append({"enun": "Which word comes <strong>first</strong> in ABC order?", "ops": [first] + [x for x in w if x != first], "ok": 0,
                  "pista": "Look at the first letter of each word. If two are the same, look at the second letter.",
                  "exp": f"In ABC order: <strong>{', '.join(sorted(w))}</strong>."})
    return b


def bank_spell():
    words = ["bus", "job", "map", "cup", "red", "ten", "sun", "hat", "pen", "box", "milk", "rent", "home", "food", "help", "name"]
    rnd = random.Random(5)
    b = []
    for w in words:
        say = ". ".join(ABC[ord(c) - 65][3] for c in w.upper()) + "."
        others = rnd.sample([x for x in words if x != w and len(x) == len(w)], 2)
        b.append({"enun": f'<button type="button" class="btn-voz" data-hablar="{say}" data-vel="0.7"><span aria-hidden="true">🔊</span> Listen</button> '
                          f'The voice spells a word: <strong>{"-".join(w.upper())}</strong>. Which word is it?',
                  "ops": [w] + others, "ok": 0, "pista": "Read the letters one by one, then look for the word with those letters in that order.",
                  "exp": f"{'-'.join(w.upper())} spells <strong>{w}</strong>."})
    return b


def bank_vowel():
    b = []
    for L, *_ in ABC:
        v = L in VOWELS
        b.append({"enun": f"Is <strong class=\"grande\">{L} {L.lower()}</strong> a vowel or a consonant?", "ops": ["a vowel", "a consonant"], "ok": 0 if v else 1, "enOrden": True,
                  "exp": f"<strong>{L}</strong> is a {'vowel' if v else 'consonant'}. The vowels are A, E, I, O, U."})
    return b


def practice():
    mods = [
        ("match", "Capital and small letters", C.om("m1", "Find the other shape of the same letter.")),
        ("order", "ABC order", C.om("m2", "Look at the first letter. If two are the same, look at the second letter.")),
        ("spell", "What word is spelled?", C.om("m3", "Listen to the spelling or read the letters.")),
        ("vowels", "Vowel or consonant?", C.om("m4", "Remember: A, E, I, O, U are the vowels.")),
    ]
    js = (C.js_datos("MAT", bank_match()) + C.js_datos("ORD", bank_order()) + C.js_datos("SPE", bank_spell()) + C.js_datos("VOW", bank_vowel()) +
          'creaBanco("m1", MAT);\ncreaBanco("m2", ORD);\ncreaBanco("m3", SPE);\ncreaBanco("m4", VOW);\n')
    return C.pagina_practica(N, LN.title(N), "Four activities · the exercises change every time · two tries on each one", mods, js)


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
