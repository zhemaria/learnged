# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 1 · Lesson 2.3 · Sight words.
Fact cited: the first 100 most common words make up about half of all written material
(Fry, Kress & Fountoukidis, The Reading Teacher's Book of Lists, 4th ed., Prentice Hall, 2000), consulted November 28, 2026.
The word groups are LearnGED's own selection of very common words; they do not copy any published list.
Use: python3 tools/build_rla1_2_3.py
"""
import json, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C

LN.level(1)
N = "2-3"

GROUPS = [("Group 1 · the glue words", ["the", "a", "and", "to", "of", "in", "is", "it", "for", "on", "with", "at"]),
          ("Group 2 · people", ["I", "you", "he", "she", "we", "they", "me", "my", "your", "his", "her", "our"]),
          ("Group 3 · questions", ["what", "where", "when", "who", "why", "how", "which", "do", "does", "can", "will", "are"]),
          ("Group 4 · tricky words", ["said", "was", "were", "one", "two", "could", "would", "should", "people", "again", "any", "many"]),
          ("Group 5 · everyday", ["have", "has", "come", "some", "there", "their", "from", "because", "work", "day", "time", "about"])]
# tricky word, the part that does not follow the rules, how it sounds
TRICKY = [("said", "ai", "sounds like “sed”"), ("was", "a", "sounds like “wuz”"), ("of", "f", "sounds like “uv”"), ("one", "o", "sounds like “won”"),
          ("two", "w", "sounds like “too”: the w is silent"), ("does", "oe", "sounds like “duz”"), ("could", "l", "the l is silent: “cood”"),
          ("would", "l", "the l is silent: “wood”"), ("should", "l", "the l is silent: “shood”"), ("people", "eo", "sounds like “peepul”"),
          ("were", "e", "sounds like “wur”"), ("come", "o", "the o sounds like the u in up")]


def lesson():
    P = C.Practicas()
    flash = f'''<div class="destello" id="d1" data-grupos='{json.dumps([{"n": n, "p": p} for n, p in GROUPS], ensure_ascii=False)}'>
<p><label for="d1-grupo">Word group:</label> <select id="d1-grupo"></select>
<label for="d1-vel">Time for each word:</label> <select id="d1-vel"><option value="4000">Very slow · 4 seconds</option><option value="3000" selected>Slow · 3 seconds</option><option value="2000">Normal · 2 seconds</option><option value="1000">Fast · 1 second</option></select></p>
<p class="destello-tarjeta" id="d1-palabra" aria-live="polite"></p>
<p><button type="button" class="btn" id="d1-pasar">Show the words</button> <button type="button" class="btn-sec" id="d1-pausa" disabled>Pause</button></p>
<p class="fb" id="d1-estado" role="status"></p>
<p><strong>All the words in the group</strong> (tap one to hear it):</p><div class="destello-todas" id="d1-todas"></div>
</div>'''
    s1 = f"""<p>A few small words show up in almost every sentence: <em>the, a, and, to, of, is, you, it</em>. If you stop to sound out each one, reading becomes slow and tiring. It is better to <strong>know them at a glance</strong>, the way you know a friend's face without thinking. These are called <strong>sight words</strong>.</p>
<p>How common are they? Reading researchers who counted words in books, newspapers, and magazines found that <strong>the 100 most common words make up about half of everything we read</strong>.</p>
<p class="nota-fina">Source: Fry, E. B., Kress, J. E., and Fountoukidis, D. L. (2000). <cite>The Reading Teacher's Book of Lists</cite> (4th ed.). Prentice Hall. Consulted November 28, 2026.</p>
{LN.VOICE_NOTE}
<p>Tap each word to hear it. Read the words several times, until your eyes know them right away:</p>
<p class="frecuentes">{" ".join(LN.listen(w, w, 0.8) for w in GROUPS[0][1])}</p>
{P("Check", "Why is it good to know sight words at a glance?", ["They appear in almost every sentence, so you read faster.", "They are the longest words in English."], 0, {},
   "Sight words are short and <strong>very common</strong>. Knowing them at a glance makes your reading faster and smoother.")}"""

    rows = [[f'<strong class="grande">{w.replace(part, "<mark>" + part + "</mark>", 1)}</strong>', how, LN.listen(w, "", 0.8)] for w, part, how in TRICKY]
    s2 = f"""<p>Many sight words follow the rules you know (<em>can, it, he, see</em>). But some of the most common words <strong>break the rules</strong>. You can't sound them out letter by letter: you have to learn them by heart. The part that doesn't follow the rules is marked:</p>
{C.tabla("Tricky words: the part that breaks the rules", ["Word", "How it sounds", "Listen"], rows)}
{C.caja("tip", "Look, say, cover, write, check", "<p>For each tricky word: <strong>look</strong> at it, <strong>say</strong> it out loud, <strong>cover</strong> it with your hand, <strong>write</strong> it from memory, and <strong>check</strong> it. Do it three times for each word.</p>")}
{LN.puente('''<p>En español, si sabe leer las letras, puede leer cualquier palabra. En inglés, algunas de las palabras más frecuentes <strong>no se leen como se escriben</strong>: <em>one</em> se dice «uan», <em>two</em> se dice «tu», <em>said</em> se dice «sed», <em>could</em> se dice «cud». No es que usted lea mal: es que esas palabras hay que aprenderlas de memoria, como una cara conocida.</p>
<p>Cuidado también con <em>there</em> (allí) y <em>their</em> (de ellos): suenan igual. Las verá a fondo en el Nivel 2.</p>''')}
{P("Check", "Which word has a <strong>silent l</strong>?", ["would", "will", "well"], 0, {1: "You hear the l in will.", 2: "You hear the l in well."}, "<strong>would</strong> sounds like “wood”: the l is silent.")}"""

    s3 = f"""<p>Now train your eyes. Choose a group and a speed, and press <strong>Show the words</strong>. A word appears every few seconds: read it out loud before the next one comes. Start slow. When you can read a whole group without stopping, go faster.</p>
{flash}
{C.caja("tip", "A little every day", "<p>Five minutes a day is better than one hour once a week. Read one group each day; on the weekend, read all five.</p>")}"""

    sentences = ["Where is the bus stop?", "They said they would come at one.", "We have two people in our family.", "Could you help me with my work?",
                 "What time does the store open?", "Some of the people were there again."]
    sl = "".join(f'<li><span class="frase-lect">{x}</span> {LN.listen(x, "", 0.8)}</li>' for x in sentences)
    s4 = f"""<p>These sentences are made almost only of sight words. Read each one out loud. Try to read it in one go, like you are talking.</p>
<ol class="frases-lect">{sl}</ol>"""

    sections = [("s1", "The words you see every day", s1), ("s2", "Tricky words", s2), ("s3", "Train your eyes", s3), ("s4", "Read sentences", s4)]
    homework = [("Word cards.", "Write the 12 tricky words on small cards. Read the cards every day this week. Put the ones you know in one pile, and practice the others."),
                ("Look, say, cover, write, check.", "Do it for six tricky words: said, was, one, two, could, people."),
                ("Count them.", "Take a short text (a flyer, a message, a label). Circle every <em>the</em>, <em>a</em>, <em>and</em>, <em>to</em>, and <em>is</em>. How many did you find?"),
                ("Your sentences.", "Write three sentences using at least two sight words each.")]
    quiz = [
        ("Sight words are words that…", ["you know at a glance because they are so common", "are always long", "you only see on signs"], 0,
         {1: "Most sight words are short.", 2: "They appear everywhere, not only on signs."}, "Words you <strong>know at a glance</strong>."),
        ("About how much of what we read is made of the 100 most common words?", ["about half", "about one in ten", "almost none"], 0, {1: "It is much more.", 2: "They are everywhere!"}, "<strong>About half</strong>."),
        ("How does <strong>said</strong> sound?", ["like “sed”", "like “sayd”"], 0, {}, "<strong>said</strong> sounds like “sed.”"),
        ("Which word sounds like “too”?", ["two", "tow", "toe"], 0, {1: "tow rhymes with go.", 2: "toe rhymes with go."}, "<strong>two</strong>: the w is silent."),
        ("Which word has a <strong>silent l</strong>?", ["should", "sell", "still"], 0, {1: "You hear the l in sell.", 2: "You hear the l in still."}, "<strong>should</strong>."),
        ("Which word fits? ___ is the clinic?", ["Where", "Were", "Wear"], 0, {1: "were is a form of be: they were.", 2: "wear is for clothes."}, "<strong>Where</strong> asks about a place."),
        ("Which word fits? They ___ at work yesterday.", ["were", "where", "we"], 0, {1: "where asks about a place.", 2: "Read it again: They we at work?"}, "They <strong>were</strong> at work."),
        ("Which word fits? I have ___ son and two daughters.", ["one", "won", "on"], 0, {1: "won is the past of win.", 2: "on tells where something is."}, "<strong>one</strong> son."),
        ("Which word fits? ___ you help me?", ["Could", "Cold", "Cloud"], 0, {1: "cold is about temperature.", 2: "cloud is in the sky."}, "<strong>Could</strong> you help me?"),
        ("What is the best way to learn a tricky word?", ["Look, say, cover, write, check, many times.", "Sound it out letter by letter once."], 0, {}, "Tricky words are learned <strong>by heart</strong>, with practice."),
    ]
    rows_r = [
        ("Common sight words", "I read the words of groups 1–3 at a glance.", "I read most of them; some take a moment.", "I sound out many of them (<a href=\"#s1\">review section 1</a>)."),
        ("Tricky words", "I read and spell the 12 tricky words.", "I read them but can't spell some.", "I try to sound them out (<a href=\"#s2\">review section 2</a>)."),
        ("Reading sentences", "I read the sentences of section 4 in one go.", "I stop at one or two words.", "I stop at many words (<a href=\"#s3\">practice section 3</a>)."),
    ]
    closing = "<p>You finished Topic 2: long vowels, vowel teams, and sight words. In Topic 3 you will read letter teams like <strong>sh, ch, th</strong> (<em>shop, chair, thank</em>) and word endings like <strong>-s, -ed, -ing</strong> (<em>works, worked, working</em>).</p>"
    glossary = [("Sight word", "A very common word that you learn to read at a glance."), ("Tricky word", "A word that does not follow the usual sound rules, like said or one."),
                ("Silent letter", "A letter you write but don't say, like the l in could.")]
    connection = ("<p>You can sound out many words. Today you will learn the small words that appear everywhere, including some that you can't sound out at all.</p>"
                  "<p><strong>What you need:</strong> your notebook, some small pieces of paper for word cards, and the sound on.</p>")
    estd = LN.standards([], fund=["RF.3", "RF.4"])
    return C.pagina_leccion(N, LN.title(N), "Half of what you read is made of a hundred little words.", ["Reading foundations", "Fluency"],
                            ["<strong>Read</strong> very common words at a glance.", "<strong>Learn</strong> tricky words that don't follow the rules.",
                             "<strong>Read</strong> sentences made of sight words smoothly."],
                            estd, connection, sections, homework, quiz, rows_r, closing,
                            (None, 'Next: Topic 3 · Sound teams (sh, ch, th, wh) and endings -s, -ed, -ing (coming soon). <a href="./">All Level 1 lessons</a>'), glossary, P)


# ---------------------------------------------------------------- practice
def bank_find():
    words = [w for _, ws in GROUPS for w in ws if w != "I" and len(w) > 1]
    b = []
    for w in words:
        lookalikes = {"the": ["then", "they"], "was": ["saw", "wax"], "said": ["sad", "sand"], "were": ["where", "wear"], "from": ["form", "farm"],
                      "there": ["three", "their"], "their": ["there", "then"], "one": ["on", "own"], "two": ["too", "tow"], "of": ["off", "for"],
                      "what": ["that", "wait"], "who": ["how", "why"], "how": ["who", "now"], "come": ["came", "some"], "some": ["same", "come"]}
        same = [x for x in words if x != w and x[0] == w[0]]
        others = lookalikes.get(w) or random.Random(w).sample(same if len(same) >= 2 else [x for x in words if x != w], 2)
        b.append({"enun": f'{LN.listen(w, "Listen", 0.8)} Listen to the word. Which one is it?', "ops": [w] + list(others)[:2], "ok": 0,
                  "pista": "Look at the first and last letters of each word.", "exp": f"The word is <strong>{w}</strong>."})
    return b


def bank_fill():
    items = [("___ is your name?", "What", ["Want", "That"]), ("___ do you live?", "Where", ["Were", "Wear"]), ("She ___ she is late.", "said", ["sad", "sand"]),
             ("I ___ at home last night.", "was", ["saw", "has"]), ("We ___ at the park.", "were", ["where", "wear"]), ("I have ___ kids.", "two", ["too", "to"]),
             ("___ you like some tea?", "Would", ["Wood", "World"]), ("He ___ not work today.", "does", ["dose", "goes"]), ("Many ___ came to the meeting.", "people", ["purple", "paper"]),
             ("Can you say that ___?", "again", ["agent", "against"]), ("I am late ___ the bus was late.", "because", ["became", "behind"]),
             ("The letter is ___ my boss.", "from", ["form", "farm"]), ("I ___ a job.", "have", ["hive", "hove"]), ("Please ___ here.", "come", ["came", "comb"])]
    return [{"enun": f"Choose the word that fits: <strong>{s}</strong>", "ops": [ok] + w, "ok": 0, "pista": "Read the sentence with each word. Which one makes sense?",
             "exp": s.replace("___", f"<strong>{ok}</strong>")} for s, ok, w in items]


def bank_tricky():
    b = []
    for w, part, how in TRICKY:
        others = random.Random(w).sample([x[2] for x in TRICKY if x[0] != w], 2)
        b.append({"enun": f"How does <strong class=\"grande\">{w}</strong> sound?", "ops": [how] + others, "ok": 0,
                  "pista": "Tricky words don't follow the rules. Think of how you say it when you talk.", "exp": f"<strong>{w}</strong> {how}."})
    return b


def bank_spell():
    items = [("said", ["sed", "sayd"]), ("was", ["wuz", "waz"]), ("one", ["wun", "wone"]), ("two", ["tu", "twoo"]), ("could", ["cood", "cud"]), ("would", ["wuld", "wud"]),
             ("people", ["peeple", "pepul"]), ("because", ["becuz", "becaus"]), ("again", ["agen", "agin"]), ("does", ["duz", "dus"]), ("were", ["wer", "wur"]),
             ("there", ["thair", "ther"]), ("what", ["wat", "whut"]), ("their", ["thier", "thear"])]
    return [{"enun": "Which word is spelled right?", "ops": [ok] + w, "ok": 0, "pista": "Picture the word as you saw it in the lesson.",
             "exp": f"The right spelling is <strong>{ok}</strong>."} for ok, w in items]


def practice():
    mods = [
        ("listen", "Listen and find the word", C.om("m1", "Listen, then look closely at each word.")),
        ("fill", "Sight words in sentences", C.om("m2", "Choose the word that makes sense.")),
        ("tricky", "How does it sound?", C.om("m3", "Tricky words don't sound the way they look.")),
        ("spell", "Spell it right", C.om("m4", "Which spelling is the real word?")),
    ]
    js = (C.js_datos("FI", bank_find()) + C.js_datos("FL", bank_fill()) + C.js_datos("TR", bank_tricky()) + C.js_datos("SP", bank_spell()) +
          'creaBanco("m1", FI);\ncreaBanco("m2", FL);\ncreaBanco("m3", TR);\ncreaBanco("m4", SP);\n')
    return C.pagina_practica(N, LN.title(N), "Four activities · the exercises change every time · two tries on each one", mods, js)


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
