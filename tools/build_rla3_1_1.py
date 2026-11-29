# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 3 · Lesson 1.1 · Clauses: independent and dependent.
All example sentences are written for this lesson.
Use: python3 tools/build_rla3_1_1.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
import rla34 as K

LN.level(3)
N = "1-1"

SUBS = ["because", "although", "when", "if", "after", "before", "since", "while", "until", "unless"]


def lesson():
    P = C.Practicas()
    s1 = f"""<p>A <strong>clause</strong> is a group of words with a <strong>subject</strong> and a <strong>verb</strong>. Every sentence has at least one clause. There are two kinds:</p>
{C.tabla("Two kinds of clauses", ["Kind", "What it does", "Example"], [["<strong>Independent</strong> clause", "It has a subject and a verb and <strong>makes sense alone</strong>. It can be a sentence.", "<em>The clinic opens at eight.</em>"],
        ["<strong>Dependent</strong> clause", "It has a subject and a verb but <strong>does not make sense alone</strong>. It starts with a word like <em>because, when, if, although</em>.", "<em>because the clinic opens at eight</em>"]])}
<p>Read the dependent clause out loud: <em>because the clinic opens at eight</em>. Your ear waits for more: <em>because the clinic opens at eight… what?</em> That feeling of “wait, there’s more” is how you recognize a dependent clause.</p>
{P("Check", "Which group of words is an <strong>independent</strong> clause?", ["My sister works nights.", "When my sister works nights", "Working nights at the hospital"], 0,
   {1: "It starts with <em>when</em> and leaves you waiting.", 2: "There is no subject doing the action."}, "<strong>My sister works nights.</strong> It has a subject and a verb and makes sense alone.")}"""

    s2 = f"""<p>The words that start a dependent clause are called <strong>subordinating conjunctions</strong>. They show a relationship: time, cause, condition, or contrast.</p>
{C.tabla("Common subordinating conjunctions", ["Relationship", "Words"], [["Time", "when, after, before, while, until, since, as soon as"], ["Cause", "because, since, so that"],
        ["Condition", "if, unless, even if, as long as"], ["Contrast", "although, even though, though, whereas"]])}
<p>The words <strong>who, which, that,</strong> and <strong>where</strong> can also start a dependent clause: <em>the nurse <strong>who helped me</strong></em>, <em>the form <strong>that you signed</strong></em>.</p>
{C.caja("tip", "One word changes everything", "<p><em>The store closed early.</em> is a complete sentence. Add one word and it is not: <em><strong>Because</strong> the store closed early.</em> The word <em>because</em> turns the clause into a dependent clause that needs a partner.</p>")}
{LN.puente('''<p>El español funciona igual: «porque la tienda cerró temprano» no es una oración completa. Pero en la conversación los hispanohablantes dicen a menudo «¿Por qué no fuiste? —Porque llovió». En una respuesta oral está bien; en un texto escrito para el GED, la proposición con <em>because</em> siempre necesita la principal: <em>I didn't go because it rained.</em></p>''')}
{P("Check", "Which word makes a clause <strong>dependent</strong>?", ["although", "and", "the"], 0, {1: "<em>And</em> joins two equal parts.", 2: "<em>The</em> is an article."}, "<strong>although</strong> is a subordinating conjunction.")}"""

    s3 = f"""<p>A sentence with one independent clause and one or more dependent clauses is a <strong>complex sentence</strong>. The dependent clause can go first or last:</p>
{C.tabla("Where the dependent clause goes", ["Order", "Example", "Comma?"], [["Dependent first", "<em><strong>When the bus is late</strong>, I walk to work.</em>", "<strong>Yes</strong>: put a comma after the dependent clause."],
        ["Dependent last", "<em>I walk to work <strong>when the bus is late</strong>.</em>", "<strong>Usually no comma.</strong>"]])}
{C.caja("ojo", "The comma rule", "<p>Dependent clause first → comma. Dependent clause last → usually no comma. (An exception: a clause with <em>although</em> or <em>even though</em> at the end can take a comma because it shows contrast.)</p>")}
{P("Check", "Which sentence has the comma in the right place?", ["If you need help, call me.", "If you need, help call me.", "Call me, if you need help."], 0,
   {1: "The comma goes after the whole dependent clause.", 2: "When the dependent clause is last, you usually don't need a comma."}, "<strong>If you need help, call me.</strong>")}"""

    s4 = f"""<p>Find the clauses. In each sentence, the dependent clause is in a box. Read each one out loud and listen for the “wait, there’s more” feeling.</p>
{K.text(["<span class='hb-apo'>Although Rosa was tired</span>, she went to her GED class.", "The man <span class='hb-apo'>who fixed our sink</span> charged forty dollars.",
         "We stayed inside <span class='hb-apo'>until the storm passed</span>.", "<span class='hb-apo'>Since the price went up</span>, we buy rice in big bags."], "Sentences written for this lesson.")}
{P("Check", "In <em>We stayed inside until the storm passed</em>, which part could be a sentence alone?", ["We stayed inside", "until the storm passed", "the storm"], 0,
   {1: "It starts with <em>until</em>.", 2: "It has no verb."}, "<strong>We stayed inside</strong>: the independent clause.")}"""

    sections = [("s1", "Independent and dependent clauses", s1), ("s2", "The words that start a dependent clause", s2), ("s3", "Complex sentences and the comma", s3), ("s4", "Find the clauses", s4)]
    homework = [("Ten words.", "Write ten sentences, each with a different word from this list: " + ", ".join(SUBS) + "."),
                ("Both orders.", "Take three of your sentences and write them again with the dependent clause in the other position. Check the comma."),
                ("Hunt.", "Find three complex sentences in a news article or a letter. Underline the independent clause once and the dependent clause twice."),
                ("Read aloud.", "Read your sentences to someone. Can they hear where the comma goes?")]
    quiz = [
        ("A clause always has…", ["a subject and a verb", "a comma", "a capital letter in the middle"], 0, {1: "Not always.", 2: "No."}, "A <strong>subject and a verb</strong>."),
        ("Which is a <strong>dependent</strong> clause?", ["because the rent went up", "the rent went up", "we moved"], 0, {1: "It makes sense alone.", 2: "It makes sense alone."}, "<strong>because the rent went up</strong>: it needs a partner."),
        ("Which is an <strong>independent</strong> clause?", ["The children are asleep.", "While the children are asleep", "If the children are asleep"], 0, {1: "It starts with <em>while</em>.", 2: "It starts with <em>if</em>."}, "<strong>The children are asleep.</strong>"),
        ("Which word shows <strong>contrast</strong>?", ["although", "when", "because"], 0, {1: "Time.", 2: "Cause."}, "<strong>although</strong>."),
        ("Which word shows a <strong>condition</strong>?", ["unless", "after", "since"], 0, {1: "Time.", 2: "Time or cause."}, "<strong>unless</strong> = if not."),
        ("Choose the correct punctuation.", ["After we ate, we washed the dishes.", "After we ate we, washed the dishes.", "After, we ate we washed the dishes."], 0, {1: "The comma goes after the clause.", 2: "The comma goes after the clause, not after <em>after</em>."}, "<strong>After we ate, we washed the dishes.</strong>"),
        ("Choose the correct punctuation.", ["We washed the dishes after we ate.", "We washed the dishes, after, we ate.", "We washed, the dishes after we ate."], 0, {1: "Too many commas.", 2: "No comma there."}, "Dependent clause last: <strong>no comma</strong>."),
        ("A sentence with one independent and one dependent clause is…", ["a complex sentence", "a fragment", "a list"], 0, {1: "A fragment is incomplete.", 2: "No."}, "A <strong>complex sentence</strong>."),
        ("In <em>The form that you signed is on my desk</em>, the dependent clause is…", ["that you signed", "The form is on my desk", "on my desk"], 0, {1: "That is the independent clause.", 2: "No verb."}, "<strong>that you signed</strong>."),
        ("What happens when you add <em>because</em> to <em>The bus was late</em>?", ["It becomes a dependent clause.", "It stays a complete sentence.", "It becomes a question."], 0, {1: "Now it needs a partner.", 2: "No question mark."}, "It becomes a <strong>dependent clause</strong>."),
    ]
    rows_r = [("Two kinds of clauses", "I can tell an independent clause from a dependent clause.", "I sometimes confuse them.", "I am not sure yet (<a href=\"#s1\">review section 1</a>)."),
              ("Subordinating words", "I know the words that start a dependent clause and what they mean.", "I know some of them.", "I don't know them yet (<a href=\"#s2\">review section 2</a>)."),
              ("The comma", "I put a comma after a dependent clause that comes first.", "I forget sometimes.", "I am not sure (<a href=\"#s3\">review section 3</a>).")]
    closing = "<p>You can see the building blocks of every sentence: clauses. Next you will use them to find and fix <strong>fragments</strong>, one of the most common errors on the GED test.</p>"
    glossary = [("Clause", "A group of words with a subject and a verb."), ("Independent clause", "A clause that makes sense alone and can be a sentence."),
                ("Dependent clause", "A clause that cannot stand alone; it starts with a word like because, when, if, or who."),
                ("Subordinating conjunction", "A word that starts a dependent clause: because, although, when, if…"), ("Complex sentence", "One independent clause plus one or more dependent clauses.")]
    connection = ("<p>Welcome to Level 3. In Levels 1 and 2 you wrote sentences and paragraphs. Now you will look inside sentences, the way GED editors do. The first tool is the <strong>clause</strong>.</p>"
                  "<p><strong>What you need:</strong> your notebook and a pencil.</p>")
    estd = LN.standards(["L.2.2", "L.1.6"])
    return C.pagina_leccion(N, LN.title(N), "Every sentence is built from clauses.", ["Language", "Sentence structure"],
                            ["<strong>Tell</strong> independent clauses from dependent clauses.", "<strong>Use</strong> subordinating conjunctions to show time, cause, condition, and contrast.",
                             "<strong>Write</strong> complex sentences with the comma in the right place."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("1-2", LN.title("1-2")), glossary, P)


def practice():
    kinds = ["independent clause", "dependent clause"]
    items = [("my brother drives a truck", 0), ("because my brother drives a truck", 1), ("when the baby wakes up", 1), ("the baby woke up early", 0), ("if you sign here", 1),
             ("please sign here", 0), ("although the job pays well", 1), ("the job pays well", 0), ("who lives next door", 1), ("our neighbor lives next door", 0),
             ("until the doctor calls", 1), ("the doctor called", 0)]
    b1 = K.labels([(f"Is this an independent or a dependent clause? <em>{s}</em>", k, f"<strong>{kinds[k]}</strong>." + (" It starts with a word that leaves you waiting." if k else " It makes sense alone."))
                   for s, k in items], kinds, "Read it out loud. Does it make sense alone, or does it leave you waiting?")
    b2 = K.mc([("<em>___ it was raining, we went to the park.</em> (contrast)", "Although", ["Because", "When"], "<strong>Although</strong> shows contrast: rain usually stops people."),
               ("<em>I can't go out ___ I finish my homework.</em> (time)", "until", ["although", "unless"], "<strong>until</strong> shows time."),
               ("<em>We took a taxi ___ the bus was late.</em> (cause)", "because", ["although", "until"], "<strong>because</strong> shows cause."),
               ("<em>You will miss the bus ___ you hurry.</em> (condition)", "unless", ["because", "while"], "<strong>unless</strong> = if you don't."),
               ("<em>She listens to music ___ she cooks.</em> (time)", "while", ["although", "unless"], "<strong>while</strong> = at the same time."),
               ("<em>___ he moved to Chicago, he has worked at a bakery.</em> (time)", "Since", ["Unless", "Although"], "<strong>Since</strong> = from that time."),
               ("<em>Call the office ___ you will be late.</em> (condition)", "if", ["although", "until"], "<strong>if</strong>."),
               ("<em>He passed the test ___ he studied every night.</em> (cause)", "because", ["unless", "although"], "<strong>because</strong>.")], "What relationship do you need: time, cause, condition, or contrast?")
    b3 = K.mc([("Which is punctuated correctly?", "When the light turns green, you can cross.", ["When the light turns green you, can cross.", "When, the light turns green you can cross."], "Dependent clause first: comma after it."),
               ("Which is punctuated correctly?", "You can cross when the light turns green.", ["You can cross, when the light, turns green.", "You can cross when, the light turns green."], "Dependent clause last: no comma."),
               ("Which is punctuated correctly?", "If it snows, school will close.", ["If it snows school, will close.", "If, it snows school will close."], "Comma after the dependent clause."),
               ("Which is punctuated correctly?", "Before you leave, turn off the lights.", ["Before you leave turn, off the lights.", "Before, you leave turn off the lights."], "Comma after <em>Before you leave</em>."),
               ("Which is punctuated correctly?", "I will call you after I get home.", ["I will call you, after, I get home.", "I will call, you after I get home."], "Dependent clause last: no comma."),
               ("Which is punctuated correctly?", "Because the line was long, we came back later.", ["Because the line was long we, came back later.", "Because, the line was long we came back later."], "Comma after the dependent clause.")],
              "Find the end of the dependent clause.")
    return K.practice(N, [("kind", "Independent or dependent?", "Read each clause out loud.", "om", b1),
                          ("words", "Choose the right word", "Time, cause, condition, or contrast?", "om", b2),
                          ("comma", "Where does the comma go?", "Dependent clause first → comma.", "om", b3)])


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
