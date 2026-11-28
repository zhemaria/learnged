# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 2 · Lesson 1.3 · Suffixes.
Use: python3 tools/build_rla2_1_3.py
"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C

LN.level(2)
N = "1-3"

SUF = [("-ful", "full of", ["helpful", "careful", "useful", "painful"]), ("-less", "without", ["careless", "homeless", "useless", "painless"]),
       ("-ly", "in a … way (how)", ["slowly", "quickly", "safely", "clearly"]), ("-er / -or", "a person who …", ["teacher", "driver", "worker", "doctor"]),
       ("-able", "can be …", ["washable", "readable", "affordable", "breakable"]), ("-ness", "the state of being …", ["kindness", "sadness", "darkness", "illness"]),
       ("-ment", "the act or result of …", ["payment", "agreement", "treatment", "employment"]), ("-tion", "the act or result of …", ["education", "information", "vacation", "application"])]
PARTS = [("unhelpful", "un + help + ful", "not full of help"), ("careless", "care + less", "without care"), ("teacher", "teach + er", "a person who teaches"),
         ("payment", "pay + ment", "the act of paying"), ("washable", "wash + able", "can be washed"), ("kindness", "kind + ness", "being kind"),
         ("slowly", "slow + ly", "in a slow way"), ("reusable", "re + use + able", "can be used again"), ("employer", "employ + er", "a person who gives you a job"),
         ("unemployment", "un + employ + ment", "not having a job"), ("hopeless", "hope + less", "without hope"), ("disagreement", "dis + agree + ment", "the act of not agreeing")]


def lesson():
    P = C.Practicas()
    rows = [[f"<strong>{s}</strong>", m, ", ".join(ws)] for s, m, ws in SUF]
    s1 = f"""<p>A <strong>suffix</strong> is a small part added to the <strong>end</strong> of a word. It changes the meaning, or it changes the kind of word: <em>help</em> (a verb) → <em>helpful</em> (a describing word) → <em>helpfully</em> (how).</p>
{C.tabla("Common suffixes", ["Suffix", "Meaning", "Examples"], rows)}
{C.caja("tip", "-ful and -less are opposites", "<p><em>careful</em> (full of care) ↔ <em>careless</em> (without care); <em>useful</em> ↔ <em>useless</em>; <em>painful</em> ↔ <em>painless</em>. Note: the suffix is <strong>-ful</strong> with one l, even though <em>full</em> has two.</p>")}
{P("Check", "What does <strong>homeless</strong> mean?", ["without a home", "full of homes", "a person who builds homes"], 0, {1: "-less means without.", 2: "That would be -er."}, "<strong>Without a home</strong>.")}"""

    s2 = f"""<p>Many long words are just a base word with a prefix and a suffix. Take them apart:</p>
{C.tabla("Taking words apart", ["Word", "Parts", "Meaning"], [[w, p, m] for w, p, m in PARTS[:6]])}
{C.ejemplo("What does <em>unemployment</em> mean?", [("1", "Prefix: <strong>un-</strong> = not."), ("2", "Base word: <strong>employ</strong> = give someone a job."),
        ("3", "Suffix: <strong>-ment</strong> = the state or result."), ("4", "Together: the state of <strong>not having a job</strong>.")])}
{P("Check", "What are the parts of <strong>reusable</strong>?", ["re + use + able", "reus + able", "re + usable + ly"], 0, {1: "reus is not a word.", 2: "There is no -ly."}, "<strong>re + use + able</strong>: can be used again.")}"""

    s3 = f"""<p>Sometimes the base word changes a little when you add a suffix:</p>
{C.tabla("Spelling rules for suffixes", ["Rule", "Examples"], [["Word ends in <strong>silent e</strong> + suffix that starts with a vowel: drop the e", "use → us<strong>able</strong>, write → writ<strong>er</strong>, educate → educa<strong>tion</strong>"],
        ["Silent e + suffix that starts with a consonant: keep the e", "care → care<strong>ful</strong>, hope → hope<strong>less</strong>, safe → safe<strong>ly</strong>"],
        ["Consonant + <strong>y</strong>: change y to i", "happy → happ<strong>i</strong>ness, easy → eas<strong>i</strong>ly, busy → bus<strong>i</strong>ness"],
        ["Short vowel + one consonant: double it before a vowel suffix", "run → ru<strong>nn</strong>er, shop → sho<strong>pp</strong>er"]])}
{LN.puente('''<p>Muchos sufijos tienen gemelos en español:</p>
<table class="tabla-ej"><thead><tr><th scope="col">Inglés</th><th scope="col">Español</th><th scope="col">Ejemplos</th></tr></thead><tbody>
<tr><td>-tion</td><td>-ción</td><td>education / educación, information / información, nation / nación</td></tr>
<tr><td>-ly</td><td>-mente</td><td>rapidly / rápidamente, normally / normalmente</td></tr>
<tr><td>-able / -ible</td><td>-able / -ible</td><td>acceptable / aceptable, possible / posible</td></tr>
<tr><td>-ment</td><td>-mento / -miento</td><td>document / documento, treatment / tratamiento</td></tr>
<tr><td>-ty</td><td>-dad</td><td>city / ciudad, university / universidad</td></tr>
</tbody></table>
<p>Con estas parejas puede adivinar cientos de palabras. Pero cuidado: no todas funcionan (lo verá en la Lección 2.3, sobre los falsos amigos).</p>''')}
{P("Check", "Add <strong>-ness</strong> to <strong>happy</strong>.", ["happiness", "happyness", "hapiness"], 0, {1: "Consonant + y: change y to i.", 2: "Keep both p's."}, "<strong>happiness</strong>.")}"""

    s4 = f"""<p>Choose the right form of the word. The suffix tells you what kind of word fits:</p>
<ul><li>A <strong>person</strong>? Try -er or -or: <em>The <strong>driver</strong> stopped the bus.</em></li>
<li><strong>How</strong> someone does something? Try -ly: <em>Please drive <strong>slowly</strong>.</em></li>
<li>A <strong>thing or an act</strong>? Try -ment, -tion, -ness: <em>The <strong>payment</strong> is due Friday.</em></li>
<li>A <strong>describing word</strong>? Try -ful, -less, -able: <em>This coat is <strong>washable</strong>.</em></li></ul>
{P("Check", "Choose: <em>Please speak ___. The baby is sleeping.</em>", ["quietly", "quiet", "quietness"], 0, {1: "How should you speak? Use -ly.", 2: "That is a thing, not how."}, "<strong>quietly</strong>: -ly tells how.")}
{P("Check", "Choose: <em>The monthly ___ for the car is $300.</em>", ["payment", "pay", "payer"], 0, {1: "After “the monthly” you need a thing.", 2: "A payer is a person."}, "<strong>payment</strong>.")}"""

    sections = [("s1", "What is a suffix?", s1), ("s2", "Take words apart", s2), ("s3", "Spelling changes", s3), ("s4", "Choose the right form", s4)]
    homework = [("Suffix hunt.", "Find five words with suffixes in a letter, an email, or a flyer. Write the parts of each word."),
                ("Opposites.", "Write the -ful and -less forms: care, use, help, hope, pain."),
                ("People.", "Write the person for each action: teach, drive, work, paint, clean, act."),
                ("Spanish twins.", "Find five English words ending in -tion and write the Spanish word for each.")]
    quiz = [
        ("A suffix goes…", ["at the end of a word", "at the start of a word"], 0, {}, "At the <strong>end</strong>."),
        ("What does <strong>-less</strong> mean?", ["without", "full of", "again"], 0, {1: "That is -ful.", 2: "That is re-."}, "<strong>Without</strong>."),
        ("What does <strong>-er</strong> mean in <em>worker</em>?", ["a person who works", "more work", "work again"], 0, {1: "Not here.", 2: "That would be rework."}, "<strong>A person who</strong> works."),
        ("What does <strong>washable</strong> mean?", ["can be washed", "full of water", "a person who washes"], 0, {1: "-able means can be.", 2: "That is washer."}, "<strong>Can be washed</strong>."),
        ("Which word tells <strong>how</strong>?", ["carefully", "careful", "care"], 0, {1: "careful describes a thing or person.", 2: "care is a noun or a verb."}, "<strong>carefully</strong>: -ly tells how."),
        ("What are the parts of <strong>hopeless</strong>?", ["hope + less", "ho + peless", "hopel + ess"], 0, {1: "Find the base word.", 2: "Find the base word."}, "<strong>hope + less</strong>: without hope."),
        ("Add <strong>-able</strong> to <strong>use</strong>.", ["usable", "useable", "usible"], 0, {1: "Drop the silent e before a vowel suffix.", 2: "The suffix is -able."}, "<strong>usable</strong>."),
        ("Add <strong>-ly</strong> to <strong>easy</strong>.", ["easily", "easyly", "easly"], 0, {1: "Change y to i.", 2: "Change y to i and keep it."}, "<strong>easily</strong>."),
        ("Which Spanish ending matches <strong>-tion</strong>?", ["-ción", "-mente", "-dad"], 0, {1: "That matches -ly.", 2: "That matches -ty."}, "<strong>-ción</strong>: information / información."),
        ("Choose: <em>Thank you for your ___.</em>", ["kindness", "kind", "kindly"], 0, {1: "After “your” you need a thing.", 2: "That tells how."}, "<strong>kindness</strong>."),
    ]
    rows = [
        ("Suffix meanings", "I know what -ful, -less, -ly, -er, -able, -ness, -ment, and -tion mean.", "I know some of them.", "I am not sure (<a href=\"#s1\">review section 1</a>)."),
        ("Word parts", "I take long words apart into prefix, base, and suffix.", "I find the base word, but not always the parts.", "Long words still stop me (<a href=\"#s2\">review section 2</a>)."),
        ("Spelling", "I add suffixes with the right spelling.", "I forget the y-to-i rule or the silent e rule.", "I am not sure of the rules (<a href=\"#s3\">review section 3</a>)."),
    ]
    closing = "<p>You finished Topic 1: syllables, prefixes, and suffixes. In Topic 2 you will learn to figure out the <strong>meaning</strong> of new words from the sentence around them, and to use the Spanish you already know.</p>"
    glossary = [("Suffix", "A part added to the end of a word: -ful, -less, -ly, -tion."), ("Base word", "The main word: help in helpful."), ("Word parts", "Prefix + base word + suffix.")]
    connection = ("<p>You know prefixes, the parts at the start of words. Today you will learn the parts at the end, and take long words apart.</p><p><strong>What you need:</strong> your notebook.</p>")
    estd = LN.standards(["R.4.1"], fund=["RF.3"])
    return C.pagina_leccion(N, LN.title(N), "Help, helpful, helpless, helper: one word, many forms.", ["Vocabulary", "Word study"],
                            ["<strong>Know</strong> the meaning of common suffixes.", "<strong>Take apart</strong> long words: prefix, base, suffix.",
                             "<strong>Spell</strong> words with suffixes.", "<strong>Choose</strong> the right form of a word for a sentence."],
                            estd, connection, sections, homework, quiz, rows, closing,
                            (None, 'Next: Topic 2 · Word meaning: context clues, cognates, and false friends (coming soon). <a href="./">All Level 2 lessons</a>'), glossary, P)


# ---------------------------------------------------------------- practice
def bank_suf():
    b = []
    for s, m, ws in SUF:
        for w in ws[:3]:
            others = random.Random(w).sample([x[1] for x in SUF if x[1] != m], 2)
            b.append({"enun": f"What does the suffix <strong>{s}</strong> mean in <strong class=\"grande\">{w}</strong>?", "ops": [m] + others, "ok": 0, "pista": "Cover the suffix and read the base word.",
                      "exp": f"<strong>{s}</strong> = {m}."})
    return b


def bank_parts():
    b = []
    for w, p, m in PARTS:
        others = random.Random(w).sample([x[2] for x in PARTS if x[2] != m], 2)
        b.append({"enun": f"<strong class=\"grande\">{w}</strong> = {p}. What does it mean?", "ops": [m] + others, "ok": 0, "pista": "Put the meanings of the parts together.", "exp": f"<strong>{w}</strong> = {m}."})
    return b


def bank_form():
    items = [("Please drive ___.", "slowly", ["slow", "slowness"]), ("The ___ was late today.", "driver", ["drive", "driving"]), ("Thank you for your ___.", "help", ["helpful", "helpfully"]),
             ("Be ___ with the knife.", "careful", ["carefully", "careless"]), ("I need more ___ about the job.", "information", ["inform", "informer"]),
             ("The ___ is due on the 1st.", "payment", ["pay", "payable"]), ("We signed the ___ yesterday.", "agreement", ["agree", "agreeable"]),
             ("This shirt is ___. You can put it in the machine.", "washable", ["washer", "washing"]), ("He answered ___.", "politely", ["polite", "politeness"]),
             ("The ___ gave us our grades.", "teacher", ["teach", "teaching"])]
    return [{"enun": f"Choose the right form: <em>{s}</em>", "ops": [ok] + w, "ok": 0, "pista": "Do you need a person, a thing, a describing word, or how?", "exp": s.replace("___", f"<strong>{ok}</strong>")} for s, ok, w in items]


def bank_spell():
    items = [("happy + ness", "happiness", ["happyness", "hapiness"]), ("use + able", "usable", ["useable", "usible"]), ("care + ful", "careful", ["carful", "carefull"]),
             ("easy + ly", "easily", ["easyly", "easely"]), ("run + er", "runner", ["runer", "runnr"]), ("hope + less", "hopeless", ["hopless", "hopeles"]),
             ("busy + ness", "business", ["busines", "bussiness"]), ("write + er", "writer", ["writeer", "writter"]), ("safe + ly", "safely", ["safly", "safelly"]),
             ("shop + er", "shopper", ["shoper", "shopeer"])]
    return [{"enun": f"Spell it: <strong>{p}</strong>", "ops": [ok] + w, "ok": 0, "pista": "Silent e? y after a consonant? Short vowel + one consonant?", "exp": f"<strong>{ok}</strong>."} for p, ok, w in items]


def practice():
    mods = [
        ("suffix", "What does the suffix mean?", C.om("m1", "-ful, -less, -ly, -er, -able, -ness, -ment, -tion")),
        ("parts", "Word parts", C.om("m2", "Put the parts together.")),
        ("form", "Choose the right form", C.om("m3", "Person, thing, describing word, or how?")),
        ("spell", "Spell it right", C.om("m4", "Use the spelling rules.")),
    ]
    js = (C.js_datos("SU", bank_suf()) + C.js_datos("PA", bank_parts()) + C.js_datos("FO", bank_form()) + C.js_datos("SP", bank_spell()) +
          'creaBanco("m1", SU);\ncreaBanco("m2", PA);\ncreaBanco("m3", FO);\ncreaBanco("m4", SP);\n')
    return C.pagina_practica(N, LN.title(N), "Four activities · the exercises change every time · two tries on each one", mods, js)


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
