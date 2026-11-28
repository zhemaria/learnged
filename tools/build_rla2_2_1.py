# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 2 · Lesson 2.1 · Context clues.
Use: python3 tools/build_rla2_2_1.py
"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C

LN.level(2)
N = "2-1"

# sentence with the word in bold, word, meaning, kind of clue, two wrong meanings
ITEMS = [("The <strong>landlord</strong>, the person who owns the building, fixed the heater.", "landlord", "the owner of the building", "definition", ["a renter", "a plumber"]),
         ("Please be <strong>punctual</strong>; in other words, arrive on time.", "punctual", "on time", "restatement", ["polite", "quiet"]),
         ("The first job was <strong>temporary</strong>, but the second one is permanent.", "temporary", "for a short time", "contrast", ["very well paid", "far away"]),
         ("Bring <strong>identification</strong>, such as a driver's license or a passport.", "identification", "a document that shows who you are", "example", ["money to pay at the office", "a photo of your whole family"]),
         ("After walking twelve hours with no food, the workers were <strong>famished</strong>.", "famished", "very hungry", "general sense", ["very happy", "very rich"]),
         ("The clinic is <strong>accessible</strong>, which means people in wheelchairs can get in easily.", "accessible", "easy to get into or use", "definition", ["expensive to get into", "closed most of the time"]),
         ("Unlike his <strong>timid</strong> brother, Marco talks to everyone.", "timid", "shy", "contrast", ["tall", "angry"]),
         ("Fruits <strong>perish</strong> quickly, so eat them before they spoil.", "perish", "go bad", "general sense", ["grow", "cost more"]),
         ("Our <strong>supervisor</strong>, or boss, checks the schedule every week.", "supervisor", "boss", "restatement", ["coworker", "customer"]),
         ("The town has many <strong>amenities</strong>, like parks, a library, and a pool.", "amenities", "useful or pleasant places and services", "example", ["problems with roads and parks", "taxes that people must pay"]),
         ("The medicine will <strong>alleviate</strong> the pain; your back will hurt less.", "alleviate", "make less strong", "general sense", ["cause", "find"]),
         ("She was <strong>exhausted</strong>, not just a little tired, after the double shift.", "exhausted", "very tired", "contrast", ["bored", "late"])]
KINDS = ["definition", "restatement", "contrast", "example", "general sense"]


def lesson():
    P = C.Practicas()
    s1 = f"""<p>When you find a word you don't know, you don't always need a dictionary. The other words in the sentence, the <strong>context</strong>, often give you <strong>clues</strong>. On the GED test, many questions ask what a word means <em>in the text</em>: context clues are the key.</p>
{C.tabla("Five kinds of context clues", ["Clue", "Signal words", "Example"], [
        ["<strong>Definition</strong>: the sentence explains the word", "is, means, which means, the person who", "The <strong>landlord</strong>, the person who owns the building, fixed the heater."],
        ["<strong>Restatement</strong>: the word is said again in easier words", "or, in other words, that is, commas or dashes", "Please be <strong>punctual</strong>; in other words, arrive on time."],
        ["<strong>Contrast</strong>: an opposite word is nearby", "but, unlike, however, instead of, not", "The first job was <strong>temporary</strong>, but the second one is permanent."],
        ["<strong>Example</strong>: examples show what the word means", "such as, like, for example, including", "Bring <strong>identification</strong>, such as a driver's license."],
        ["<strong>General sense</strong>: the whole situation helps", "(no signal words)", "After twelve hours with no food, the workers were <strong>famished</strong>."]])}
{P("Check", "In the last example, what does <strong>famished</strong> mean?", ["very hungry", "very happy", "very rich"], 0, {1: "Twelve hours with no food: how would you feel?", 2: "Think about the food."}, "<strong>Very hungry</strong>.")}"""

    s2 = f"""<p>Use these steps with any new word:</p>
<ol><li><strong>Read the whole sentence</strong>, and the sentences before and after.</li><li><strong>Look for signal words</strong>: or, means, but, unlike, such as.</li>
<li><strong>Guess</strong> a meaning. Is the word positive or negative? A person, a thing, an action, or a description?</li>
<li><strong>Test it</strong>: put your guess in place of the word. Does the sentence still make sense?</li></ol>
{C.ejemplo("Read: <em>Unlike his <strong>timid</strong> brother, Marco talks to everyone.</em>", [
        ("1", "Signal word: <strong>unlike</strong> = contrast. Timid is the opposite of “talks to everyone.”"),
        ("2", "Guess: timid means <strong>shy</strong>."), ("3", "Test it: “Unlike his shy brother, Marco talks to everyone.” It makes sense!")])}
{P("Check", "<em>The town has many <strong>amenities</strong>, like parks, a library, and a pool.</em> What kind of clue helps you?", ["example", "contrast", "definition"], 0,
   {1: "There is no opposite.", 2: "The sentence doesn't explain the word directly."}, "<strong>Example</strong>: like parks, a library, and a pool.")}"""

    passage = ("<p>Last spring, Ms. Ortiz decided to <strong>renovate</strong> her small restaurant. She painted the walls, bought new tables, and fixed the old kitchen. "
               "The work was <strong>costly</strong>; it took almost all of her savings. At first, some customers were <strong>skeptical</strong>. They doubted that the new place would be as good as the old one. "
               "But the food was the same, and soon the restaurant was more <strong>popular</strong> than ever, with a line of people outside every Friday night.</p>")
    s3 = f"""<p>Read this short text. Use context clues to figure out the words in bold.</p>
<div class="texto-lectura"><p class="tit-texto"><strong>A New Look</strong></p>{passage}</div>
<p class="nota-fina">Original text written for this lesson. Ms. Ortiz is an invented character.</p>
{P("Check", "What does <strong>renovate</strong> mean?", ["fix up and make like new", "sell", "close for good"], 0,
   {1: "She painted and fixed things: was she selling?", 2: "Soon the restaurant was popular again."}, "<strong>Fix up and make like new</strong>: the next sentence gives examples.")}
{P("Check", "What does <strong>skeptical</strong> mean?", ["doubtful, not sure", "happy and excited", "hungry"], 0,
   {1: "The next sentence says they doubted.", 2: "Read the next sentence."}, "<strong>Doubtful</strong>: “They doubted…” restates it.")}
{P("Check", "What does <strong>costly</strong> mean?", ["expensive", "cheap", "fast"], 0, {1: "It took almost all of her savings.", 2: "The clue is about money."}, "<strong>Expensive</strong>.")}"""

    s4 = f"""<p>Context clues don't always give you the exact meaning, but they give you enough to keep reading. If the word is important and the clues are not enough, then use a dictionary.</p>
{C.caja("tip", "On the GED test", "<p>A question might say: “As used in paragraph 2, what does <em>costly</em> mean?” Go back to the paragraph, find the word, and read the sentences around it. Then test each answer in place of the word. The answer that fits <strong>in that text</strong> is right, even if the word has other meanings.</p>")}
{LN.puente('''<p>Cuando una palabra se parece a una del español, ¡úsela como pista! <em>Renovate</em> se parece a «renovar»; <em>costly</em> viene de <em>cost</em> (costo). Pero confirme siempre con el contexto, porque algunas palabras engañan. En las Lecciones 2.2 y 2.3 verá cuáles sí y cuáles no.</p>''')}
{P("Check", "When should you use a dictionary?", ["when the word is important and the clues are not enough", "for every new word", "never"], 0,
   {1: "That would make reading very slow.", 2: "Sometimes the clues are not enough."}, "When the word is <strong>important</strong> and the clues <strong>are not enough</strong>.")}"""

    sections = [("s1", "Five kinds of context clues", s1), ("s2", "Four steps for a new word", s2), ("s3", "Read and figure it out", s3), ("s4", "Clues on the GED test", s4)]
    homework = [("Clue hunt.", "Read a news article or a letter. Find three new words and write the clues that helped you."),
                ("Your own clues.", "Write one sentence for each kind of clue, using a word you know well."),
                ("Test it.", "For each new word, write your guess and test it in the sentence."),
                ("Check.", "Look up your three words in a dictionary. Were your guesses close?")]
    quiz = [
        ("Context clues are…", ["the words around a new word that help you understand it", "the answers in the back of the book", "pictures only"], 0, {1: "They are in the text.", 2: "Words around it also help."}, "The <strong>words around</strong> the new word."),
        ("Which signal word shows <strong>contrast</strong>?", ["but", "such as", "or"], 0, {1: "That shows examples.", 2: "That often restates."}, "<strong>but</strong>."),
        ("Which signal words show <strong>examples</strong>?", ["such as, like", "but, unlike", "means, is"], 0, {1: "Those show contrast.", 2: "Those show a definition."}, "<strong>such as, like</strong>."),
        ("<em>Our <strong>supervisor</strong>, or boss, checks the schedule.</em> Supervisor means…", ["boss", "coworker", "customer"], 0, {1: "Look after “or.”", 2: "Look after “or.”"}, "<strong>Boss</strong>."),
        ("<em>The first job was <strong>temporary</strong>, but the second one is permanent.</em> Temporary means…", ["for a short time", "for life", "well paid"], 0, {1: "That is permanent, the opposite.", 2: "The clue is about time."}, "<strong>For a short time</strong>."),
        ("<em>Fruits <strong>perish</strong> quickly, so eat them before they spoil.</em> Perish means…", ["go bad", "grow", "cost more"], 0, {1: "Eat them before they spoil.", 2: "The clue is about spoiling."}, "<strong>Go bad</strong>."),
        ("<em>She was <strong>exhausted</strong>, not just a little tired.</em> Exhausted means…", ["very tired", "a little tired", "bored"], 0, {1: "“Not just a little.”", 2: "The clue is about being tired."}, "<strong>Very tired</strong>."),
        ("After you guess a meaning, you should…", ["test it in the sentence", "stop reading", "write it in capital letters"], 0, {1: "Keep reading.", 2: "That doesn't help."}, "<strong>Test it</strong> in the sentence."),
        ("On the GED test, “as used in paragraph 2” means…", ["find the meaning in that paragraph", "use any meaning from the dictionary"], 0, {}, "The meaning <strong>in that text</strong>."),
        ("<em>The clinic is <strong>accessible</strong>, which means people in wheelchairs can get in easily.</em> What kind of clue is it?", ["definition", "contrast", "example"], 0,
         {1: "There is no opposite.", 2: "There are no examples."}, "<strong>Definition</strong>: “which means…”"),
    ]
    rows = [
        ("Kinds of clues", "I know the five kinds of clues and their signal words.", "I know some of them.", "I am not sure (<a href=\"#s1\">review section 1</a>)."),
        ("Figuring out words", "I guess a meaning and test it in the sentence.", "I guess, but I don't test.", "I stop at new words (<a href=\"#s2\">review section 2</a>)."),
        ("Meaning in the text", "I choose the meaning that fits the text.", "I sometimes choose a meaning that doesn't fit.", "I need help (<a href=\"#s4\">review section 4</a>)."),
    ]
    closing = "<p>You can use context clues to figure out new words. Next you will discover a huge shortcut: <strong>cognates</strong>, English words that look and mean the same as Spanish words.</p>"
    glossary = [("Context", "The words and sentences around a word."), ("Context clue", "A hint in the text that helps you understand a word."),
                ("Signal word", "A word that tells you what kind of clue is coming: or, but, such as.")]
    connection = ("<p>You can take long words apart. Today you will use the words <em>around</em> a new word to understand it.</p><p><strong>What you need:</strong> your notebook.</p>")
    estd = LN.standards(["R.4.1"], fund=["RF.4"])
    return C.pagina_leccion(N, LN.title(N), "The sentence knows: let the other words help you.", ["Vocabulary", "Context clues"],
                            ["<strong>Name</strong> five kinds of context clues.", "<strong>Use</strong> signal words to find clues.",
                             "<strong>Figure out</strong> new words and test your guess.", "<strong>Choose</strong> the meaning that fits the text."],
                            estd, connection, sections, homework, quiz, rows, closing, ("2-2", LN.title("2-2")), glossary, P)


# ---------------------------------------------------------------- practice
def bank_mean():
    return [{"enun": f"{s}<br>What does <strong>{w}</strong> mean?", "ops": [m] + wr, "ok": 0, "pista": "Look for signal words: or, means, but, unlike, such as. Then test your answer in the sentence.",
             "exp": f"<strong>{w}</strong> = {m}. (Clue: {k}.)"} for s, w, m, k, wr in ITEMS]


def bank_kind():
    return [{"enun": f"{s}<br>What kind of clue helps you with <strong>{w}</strong>?", "ops": KINDS, "ok": KINDS.index(k), "enOrden": True,
             "pista": "Definition: explains it. Restatement: says it again. Contrast: opposite. Example: examples. General sense: the whole situation.", "exp": f"<strong>{k.capitalize()}</strong>."} for s, w, m, k, wr in ITEMS]


def bank_test():
    items = [("The <strong>vacant</strong> apartment has no furniture and nobody lives there.", "empty", ["crowded", "expensive"]),
             ("The soup was <strong>bland</strong>; it needed salt and spices.", "without much taste", ["too hot to eat", "much too salty"]),
             ("He was <strong>reluctant</strong> to sign, so he read the contract three times first.", "not eager, unsure", ["very excited about it", "in a big hurry"]),
             ("Unlike the <strong>noisy</strong> street, the library was quiet.", "loud", ["dark", "clean"]),
             ("Bring your <strong>essentials</strong>, such as your keys, your phone, and your wallet.", "the things you really need", ["gifts for your family", "old clothes you don't use"]),
             ("The heat was <strong>intense</strong>: 102 degrees in the shade.", "very strong", ["very weak", "pleasant"]),
             ("The boss <strong>praised</strong> her work and said she did a great job.", "said good things about", ["complained about", "forgot"]),
             ("The road was <strong>hazardous</strong> because of the ice, so many cars crashed.", "dangerous", ["safe", "new"])]
    return [{"enun": f"{s}<br>What does the word in bold mean?", "ops": [ok] + w, "ok": 0, "pista": "Put each answer in place of the word. Which one makes sense?", "exp": f"<strong>{ok}</strong>."} for s, ok, w in items]


def practice():
    mods = [
        ("meaning", "What does the word mean?", C.om("m1", "Use the context clues.")),
        ("kind", "What kind of clue?", C.om("m2", "Definition, restatement, contrast, example, or general sense?")),
        ("test", "Test the meaning", C.om("m3", "Put each answer in place of the word.")),
    ]
    js = (C.js_datos("ME", bank_mean()) + C.js_datos("KI", bank_kind()) + C.js_datos("TE", bank_test()) +
          'creaBanco("m1", ME);\ncreaBanco("m2", KI);\ncreaBanco("m3", TE);\n')
    return C.pagina_practica(N, LN.title(N), "Three activities · the exercises change every time · two tries on each one", mods, js)


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
