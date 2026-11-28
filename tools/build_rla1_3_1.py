# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 1 · Lesson 3.1 · Consonant teams: sh, ch, th, wh, ck, ng.
Use: python3 tools/build_rla1_3_1.py
"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C

LN.level(1)
N = "3-1"

TEAMS = [("sh", "the “quiet” sound: shhh", ["shop", "ship", "fish", "cash", "wash", "shut"]),
         ("ch", "a quick “ch,” like a sneeze: ah-choo", ["chair", "check", "chip", "lunch", "much", "rich"]),
         ("th", "tongue between your teeth", ["thank", "think", "math", "bath", "this", "that"]),
         ("wh", "usually like w", ["what", "when", "where", "which", "while", "white"]),
         ("ck", "/k/, only after a short vowel", ["back", "neck", "sick", "lock", "truck", "check"]),
         ("ng", "a sound made in the back of the nose", ["sing", "long", "ring", "thing", "bring", "young"])]
PICS = [("ship", "🚢"), ("fish", "🐟"), ("shoe", "👟"), ("sheep", "🐑"), ("chair", "🪑"), ("cheese", "🧀"), ("chick", "🐥"), ("watch", "⌚"),
        ("thumb", "👍"), ("three", "3️⃣"), ("teeth", "🦷"), ("whale", "🐋"), ("wheel", "🛞"), ("duck", "🦆"), ("clock", "🕰️"), ("sock", "🧦"),
        ("ring", "💍"), ("king", "🤴"), ("swing", "🛝"), ("truck", "🚚")]


def team_of(w):
    for t, _, _ in TEAMS:
        if t in w:
            return t


def lesson():
    P = C.Practicas()
    rows = [[f'<strong class="grande">{t}</strong>', how, " ".join(LN.listen(w, w, 0.8) for w in ws[:4])] for t, how, ws in TEAMS]
    s1 = f"""<p>Some pairs of consonants work as a <strong>team</strong>. The two letters make <strong>one new sound</strong>, different from the sound of each letter alone. In <em>shop</em>, you don't say /s/ and then /h/: you say <strong>sh</strong>.</p>
{C.tabla("Six consonant teams", ["Team", "How it sounds", "Words"], rows)}
{LN.VOICE_NOTE}
{C.caja("tip", "Read the team as one sound", "<p>When you see two consonants together, ask: is this a team? Read <em>s-h-i-p</em> as <strong>sh-i-p</strong>: three sounds, not four. Draw a line under the team before you read: <u>sh</u>ip, <u>ch</u>ip, <u>th</u>in.</p>")}
{P("Check", "How many sounds are there in <strong>shop</strong>?", ["3: sh-o-p", "4: s-h-o-p"], 0, {}, "<strong>3 sounds</strong>: sh is a team, so it is one sound.")}"""

    s2 = f"""<p>Three of these teams sound close to each other, and it is easy to mix them up when you read and when you write. Listen to each pair:</p>
{C.tabla("Pairs that sound close", ["", "", "What changes"], [
        [LN.listen("ship", "ship", 0.8), LN.listen("chip", "chip", 0.8), "sh is soft and long; ch is quick"],
        [LN.listen("shop", "shop", 0.8), LN.listen("chop", "chop", 0.8), "sh is soft and long; ch is quick"],
        [LN.listen("wash", "wash", 0.8), LN.listen("watch", "watch", 0.8), "sh at the end, or tch at the end"],
        [LN.listen("thin", "thin", 0.8), LN.listen("tin", "tin", 0.8), "th: put your tongue between your teeth"],
        [LN.listen("think", "think", 0.8), LN.listen("sink", "sink", 0.8), "th is not s"]])}
<p>There are two <strong>th</strong> sounds. One has only air (<em>think, thank, math</em>). The other has voice, and you can feel your throat buzz (<em>this, that, the, they, mother</em>). Put your hand on your throat and say <em>thin</em> and <em>this</em>.</p>
{LN.puente('''<p>Estos sonidos dan trabajo a muchos hispanohablantes:</p>
<ul>
<li><strong>sh</strong> no existe en casi ningún español (se parece al «sh» de quien pide silencio). Si lo dice como <strong>ch</strong>, cambia la palabra: <em>share</em> (compartir) suena como <em>chair</em> (silla), y <em>wash</em> (lavar) como <em>watch</em> (reloj, mirar).</li>
<li><strong>th</strong>: en América Latina no tenemos este sonido. Se pone la punta de la lengua entre los dientes y se sopla. Si lo cambia por t o s, <em>think</em> (pensar) suena como <em>sink</em> (fregadero) y <em>three</em> (tres) como <em>tree</em> (árbol). En España, la z de <em>zapato</em> se parece al th de <em>think</em>.</li>
<li><strong>ng</strong> al final (<em>sing, long</em>) suena como la n de <em>tengo</em>: no se pronuncia una g aparte.</li>
</ul>''')}
{P("Check", "Which word means a small piece you eat, like a potato ___?", ["chip", "ship"], 0, {}, "<strong>chip</strong>. A <em>ship</em> is a big boat.")}"""

    s3 = f"""<p><strong>wh</strong> usually sounds like w. Many question words start with wh: you saw them as sight words in Lesson 2.3.</p>
<p class="frecuentes">{" ".join(LN.listen(w, w, 0.8) for w in ["what", "when", "where", "which", "why", "who"])}</p>
<p>(<em>who</em> is different: it sounds like “hoo.”)</p>
<h3>ck and ng at the end</h3>
<p><strong>ck</strong> makes the /k/ sound. It comes right after a <strong>short vowel</strong>, at the end of a word or a syllable: <em>back, neck, sick, lock, truck</em>. After a long vowel or a consonant, the /k/ is just k: <em>bake, milk, bank</em>.</p>
<p><strong>ng</strong> often comes after i, a, o, or u: <em>sing, bang, long, hung</em>. With k, it makes <strong>nk</strong>: <em>think, bank, pink, drink</em>.</p>
{P("Check", "Which spelling is right?", ["back", "bak"], 0, {}, "<strong>back</strong>: after a short vowel at the end of a word, /k/ is spelled <strong>ck</strong>.")}"""

    sentences = ["Thank you for the fish and chips.", "Where is the check?", "I wash my shirt with a white sock.", "Which bus goes to the shop?", "This truck is long and black.", "Bring a chair to the bench."]
    sl = "".join(f'<li><span class="frase-lect">{x}</span> {LN.listen(x, "", 0.8)}</li>' for x in sentences)
    s4 = f"""<p>Read each sentence out loud. First underline the consonant teams in your notebook. Then read the whole sentence.</p>
<ol class="frases-lect">{sl}</ol>
<details class="transc"><summary>Show the teams</summary><p><u>Th</u>ank, fi<u>sh</u>, <u>ch</u>ips · <u>Wh</u>ere, <u>th</u>e, <u>ch</u>e<u>ck</u> · wa<u>sh</u>, <u>sh</u>irt, <u>wh</u>ite, so<u>ck</u> · <u>Wh</u>i<u>ch</u>, <u>th</u>e, <u>sh</u>op · <u>Th</u>is, tru<u>ck</u>, lo<u>ng</u>, bla<u>ck</u> · bri<u>ng</u>, <u>ch</u>air, <u>th</u>e, ben<u>ch</u>.</p></details>"""

    sections = [("s1", "Two letters, one sound", s1), ("s2", "sh, ch, and th", s2), ("s3", "wh, ck, and ng", s3), ("s4", "Read sentences", s4)]
    homework = [("Team chart.", "Make six columns: sh, ch, th, wh, ck, ng. Write four words in each column."),
                ("Pairs out loud.", "Say these pairs out loud, slowly: ship/chip, wash/watch, think/sink, three/tree."),
                ("Question words.", "Write five questions that start with what, when, where, which, and why."),
                ("At the store.", "Look for consonant teams on receipts and labels: <em>cash, check, chicken, shampoo, thank you</em>.")]
    quiz = [
        ("A consonant team is…", ["two consonants that make one new sound", "two vowels together", "a word with no vowels"], 0, {1: "That is a vowel team.", 2: "Words almost always have vowels."}, "Two consonants, <strong>one sound</strong>: sh, ch, th…"),
        ("Which word starts with <strong>sh</strong>?", ["shirt", "chair", "think"], 0, {1: "chair starts with ch.", 2: "think starts with th."}, "<strong>shirt</strong>."),
        ("Which word ends with <strong>ch</strong>?", ["lunch", "fish", "bath"], 0, {1: "fish ends with sh.", 2: "bath ends with th."}, "<strong>lunch</strong>."),
        ("For <strong>th</strong>, where does your tongue go?", ["between your teeth", "behind your lips", "at the back of your mouth"], 0, {1: "That is not th.", 2: "That is closer to k or g."}, "<strong>Between your teeth</strong>."),
        ("Which word fits? I need to ___ my car.", ["wash", "watch"], 0, {}, "<strong>wash</strong> = clean with water."),
        ("Which word fits? I ___ about you a lot.", ["think", "sink"], 0, {}, "<strong>think</strong>. A <em>sink</em> is where you wash dishes."),
        ("Which spelling is right?", ["sick", "sik", "sic"], 0, {1: "After a short vowel at the end, /k/ is ck.", 2: "After a short vowel at the end, /k/ is ck."}, "<strong>sick</strong>."),
        ("Which word does <strong>not</strong> sound like it starts with w?", ["who", "what", "when"], 0, {1: "what starts with a w sound.", 2: "when starts with a w sound."}, "<strong>who</strong> sounds like “hoo.”"),
        ("Which word ends with <strong>ng</strong>?", ["bring", "bridge", "brick"], 0, {1: "bridge ends with dge.", 2: "brick ends with ck."}, "<strong>bring</strong>."),
        ("How many sounds are there in <strong>chip</strong>?", ["3", "4", "2"], 0, {1: "ch is one sound.", 2: "Count again: ch-i-p."}, "<strong>3</strong>: ch-i-p."),
    ]
    rows_r = [
        ("Reading consonant teams", "I read sh, ch, th, wh, ck, and ng as one sound.", "I sometimes read the two letters apart.", "I read each letter separately (<a href=\"#s1\">review section 1</a>)."),
        ("sh, ch, and th", "I hear and say the difference: ship/chip, think/sink.", "I hear it, but it is hard to say.", "They sound the same to me (<a href=\"#s2\">review section 2</a>)."),
        ("Spelling ck and ng", "I know when to write ck and ng.", "I sometimes forget the c in ck.", "I am not sure (<a href=\"#s3\">review section 3</a>)."),
    ]
    closing = "<p>You can read the six consonant teams. Next you will read <strong>blends</strong>: two or three consonants together where you still hear each one, as in <em>stop, black, train, street</em>.</p>"
    glossary = [("Consonant team (digraph)", "Two consonants that make one new sound: sh, ch, th, wh, ck, ng."), ("Voiced", "A sound that makes your throat buzz, like the th in this."),
                ("Unvoiced", "A sound made only with air, like the th in think.")]
    connection = ("<p>You know the sounds of single letters and of vowel teams. Today two consonants will work together to make a new sound.</p>"
                  "<p><strong>What you need:</strong> your notebook, a pencil to underline, and the sound on. A small mirror helps to see your tongue for th.</p>")
    estd = LN.standards([], fund=["RF.2", "RF.3", "RF.4"])
    return C.pagina_leccion(N, LN.title(N), "Two letters, one sound: sh, ch, th.", ["Reading foundations", "Phonics"],
                            ["<strong>Read</strong> words with sh, ch, th, wh, ck, and ng.", "<strong>Hear the difference</strong> between sh, ch, and th.",
                             "<strong>Spell</strong> /k/ with ck after a short vowel.", "<strong>Read</strong> sentences with consonant teams."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("3-2", LN.title("3-2")), glossary, P)


# ---------------------------------------------------------------- practice
def bank_team():
    b = []
    for t, how, ws in TEAMS:
        for w in ws:
            gap = w.replace(t, "__", 1)
            others = {"sh": ["ch", "th"], "ch": ["sh", "th"], "th": ["sh", "ch"], "wh": ["th", "sh"], "ck": ["ch", "ng"], "ng": ["ck", "nk"]}[t]
            b.append({"enun": f'{LN.listen(w, "Listen", 0.8)} Which team is missing? <strong class="grande">{gap}</strong>', "ops": [t] + others, "ok": 0,
                      "pista": "Listen to the word again and say it slowly.", "exp": f"<strong>{w}</strong>: {t}."})
    return b


def bank_pic():
    d = dict(PICS)
    b = []
    for w, e in PICS:
        others = random.Random(w).sample([p[0] for p in PICS if p[0] != w], 2)
        b.append({"enun": f'Read the word: <strong class="grande">{w}</strong><br>Which picture is it?',
                  "ops": [f'<span class="emoji-grande" role="img" aria-label="{w}">{e}</span>'] +
                         [f'<span class="emoji-grande" aria-hidden="true">{d[o]}</span><span class="cap-oculto">another picture</span>' for o in others],
                  "ok": 0, "pista": "Find the consonant team, then read the whole word.", "exp": f"<strong>{w}</strong> {e}."})
    return b


def bank_pairs():
    items = [("I go to the ___ to buy food.", "shop", "chop"), ("___ the onions into small pieces.", "Chop", "Shop"), ("Can I ___ your pen?", "share", "chair"),
             ("Sit on this ___.", "chair", "share"), ("I ___ my hands before I eat.", "wash", "watch"), ("We ___ TV at night.", "watch", "wash"),
             ("I ___ you are right.", "think", "sink"), ("Put the cups in the ___.", "sink", "think"), ("I have ___ kids.", "three", "tree"),
             ("A bird is in the ___.", "tree", "three"), ("___ you for your help.", "Thank", "Tank"), ("Fill the gas ___.", "tank", "thank"),
             ("The ___ is on the sea.", "ship", "chip"), ("I want a bag of ___s.", "chip", "ship")]
    return [{"enun": f"Choose the word that fits: <strong>{s}</strong>", "ops": [ok, bad], "ok": 0, "exp": s.replace("___", f"<strong>{ok}</strong>")} for s, ok, bad in items]


def bank_spell():
    items = [("back", ["bak", "bac"]), ("neck", ["nek", "nec"]), ("lock", ["lok", "loc"]), ("truck", ["truk", "truc"]), ("black", ["blak", "blac"]),
             ("long", ["lon", "longg"]), ("thing", ["thign", "theeng"]), ("fish", ["fich", "fis"]), ("much", ["mutch", "muhc"]), ("math", ["maff", "matth"]),
             ("white", ["wite", "whyte"]), ("check", ["chek", "shek"])]
    return [{"enun": "Which word is spelled right?", "ops": [ok] + w, "ok": 0, "pista": "Say the word slowly. Which team makes each sound?",
             "exp": f"The right spelling is <strong>{ok}</strong>."} for ok, w in items]


def practice():
    mods = [
        ("team", "Which team is missing?", C.om("m1", "Listen to the word and find the team.")),
        ("picture", "Read the word, find the picture", C.om("m2", "Find the team first, then read the word.")),
        ("pairs", "sh, ch, or th?", C.om("m3", "Close sounds, different words: the sentence tells you which one.")),
        ("spell", "Spell it right", C.om("m4", "Which spelling is the real word?")),
    ]
    js = (C.js_datos("TE", bank_team()) + C.js_datos("PI", bank_pic()) + C.js_datos("PA", bank_pairs()) + C.js_datos("SP", bank_spell()) +
          'creaBanco("m1", TE);\ncreaBanco("m2", PI);\ncreaBanco("m3", PA);\ncreaBanco("m4", SP);\n')
    return C.pagina_practica(N, LN.title(N), "Four activities · the exercises change every time · two tries on each one", mods, js)


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
