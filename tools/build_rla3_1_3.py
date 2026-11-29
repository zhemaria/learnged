# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 3 · Lesson 1.3 · Run-ons and comma splices.
All examples are written for this lesson.
Use: python3 tools/build_rla3_1_3.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
import rla34 as K

LN.level(3)
N = "1-3"


def lesson():
    P = C.Practicas()
    s1 = f"""<p>A fragment has too little. A <strong>run-on</strong> has too much: two or more independent clauses joined <strong>without</strong> the right punctuation. There are two kinds:</p>
{C.tabla("Two kinds of run-ons", ["Kind", "What happens", "Example"], [["<strong>Fused sentence</strong>", "Two sentences with nothing between them.", "<em>The store is closed we can go tomorrow.</em>"],
        ["<strong>Comma splice</strong>", "Two sentences joined only by a comma.", "<em>The store is closed, we can go tomorrow.</em>"]])}
<p>A comma is too weak to hold two sentences together. It is like using tape to hold up a shelf.</p>
{P("Check", "What kind of error is <em>I called the office, nobody answered.</em>?", ["a comma splice", "a fragment", "no error"], 0, {1: "Both parts are complete.", 2: "A comma alone can't join two sentences."}, "A <strong>comma splice</strong>: two independent clauses joined only by a comma.")}"""

    s2 = f"""<p>There are four ways to fix a run-on. All four are correct; good writers use all of them.</p>
{C.tabla("Four fixes", ["Fix", "Example"], [["1. A <strong>period</strong>: make two sentences.", "<em>The store is closed. We can go tomorrow.</em>"],
        ["2. A <strong>comma + FANBOYS</strong> word (for, and, nor, but, or, yet, so).", "<em>The store is closed, <strong>so</strong> we can go tomorrow.</em>"],
        ["3. A <strong>semicolon</strong> (;) between two closely related sentences.", "<em>The store is closed; we can go tomorrow.</em>"],
        ["4. A <strong>subordinating word</strong> to make one clause dependent.", "<em><strong>Since</strong> the store is closed, we can go tomorrow.</em>"]])}
{C.caja("tip", "FANBOYS", "<p>The seven joining words that can follow a comma: <strong>F</strong>or, <strong>A</strong>nd, <strong>N</strong>or, <strong>B</strong>ut, <strong>O</strong>r, <strong>Y</strong>et, <strong>S</strong>o. Words like <em>however, therefore, then</em> are <strong>not</strong> FANBOYS: <em>It rained, however we played.</em> is still a comma splice. (Level 4 shows how to use <em>however</em> correctly.)</p>")}
{P("Check", "Which sentence is correct?", ["I was tired, but I finished the report.", "I was tired, I finished the report.", "I was tired I finished the report."], 0,
   {1: "Comma splice.", 2: "Fused sentence."}, "Comma + <strong>but</strong>.")}"""

    s3 = f"""<p>How do you find run-ons in your own writing? Read each sentence and ask: <strong>How many subject–verb pairs that could stand alone are here?</strong> If there are two and nothing strong joins them, it is a run-on.</p>
{K.text("<em>My son plays soccer, his team practices on Tuesdays.</em>")}
<p>Pair 1: <em>My son plays</em> (can stand alone). Pair 2: <em>his team practices</em> (can stand alone). Joined by only a comma → <strong>comma splice</strong>.</p>
{C.caja("ojo", "Long is not the same as run-on", "<p>A long sentence can be correct: <em>When my son finished practice on Tuesday, we stopped at the store for milk, bread, and eggs before we drove home.</em> It has only one independent clause. A short sentence can be a run-on: <em>I ran I fell.</em></p>")}
{LN.puente('''<p>En español a veces se unen dos oraciones con una coma («Llegué tarde, el autobús no pasó») y muchos lectores lo aceptan en textos informales. En inglés formal y en el GED es un error siempre: hace falta punto, punto y coma, o coma + <em>and, but, so…</em></p>''')}
{P("Check", "Is this a run-on? <em>After the long meeting with the new manager, the workers went back to their desks and finished the day.</em>", ["No, it has one independent clause.", "Yes, it is too long.", "Yes, it needs a semicolon."], 0,
   {1: "Long is not the same as run-on.", 2: "There is only one clause that can stand alone."}, "Correct: long, but only <strong>one independent clause</strong>.")}"""

    s4 = f"""<p>This paragraph has <strong>four</strong> run-ons. Fix each one with a different method.</p>
{K.text("Last year I decided to get my GED, it was not easy. I work full time I have two kids. My sister offered to help, she watches the kids on Tuesday nights. I study at the library, it is quiet there. Now I am almost ready for the test.", "Paragraph written for this lesson.")}
<details class="transc"><summary>Show one possible answer</summary>
{K.text("Last year I decided to get my GED<strong>, but</strong> it was not easy. I work full time<strong>. I</strong> have two kids. My sister offered to help<strong>;</strong> she watches the kids on Tuesday nights. I study at the library <strong>because</strong> it is quiet there. Now I am almost ready for the test.")}</details>"""

    sections = [("s1", "Fused sentences and comma splices", s1), ("s2", "Four ways to fix them", s2), ("s3", "Finding run-ons in your writing", s3), ("s4", "Fix the paragraph", s4)]
    homework = [("FANBOYS.", "Write seven sentences, each joined with a comma and a different FANBOYS word."), ("Four fixes.", "Write one run-on. Fix it four ways."),
                ("Your writing.", "Look at something you wrote in Level 2. Count the subject–verb pairs in each sentence. Did you find any run-ons?"),
                ("Semicolons.", "Write three pairs of closely related sentences joined with a semicolon.")]
    quiz = [
        ("A comma splice is…", ["two sentences joined only by a comma", "a sentence with no comma", "a fragment"], 0, {1: "That can be correct.", 2: "No."}, "Two sentences joined <strong>only by a comma</strong>."),
        ("Which is a fused sentence?", ["The phone rang nobody answered.", "The phone rang, but nobody answered.", "The phone rang."], 0, {1: "Correct.", 2: "Correct."}, "Nothing between the two sentences."),
        ("Which is correct?", ["The rent is due, so I paid it.", "The rent is due, I paid it.", "The rent is due I paid it."], 0, {1: "Comma splice.", 2: "Fused."}, "Comma + <strong>so</strong>."),
        ("Which is a FANBOYS word?", ["yet", "however", "then"], 0, {1: "Not a FANBOYS word.", 2: "Not a FANBOYS word."}, "<strong>yet</strong>."),
        ("Which is correct?", ["It was late; we went home.", "It was late, we went home.", "It was late we went home."], 0, {1: "Comma splice.", 2: "Fused."}, "The <strong>semicolon</strong> joins them."),
        ("Is <em>It rained, however, we played.</em> correct?", ["No, it is a comma splice.", "Yes, it has commas.", "Yes, however is a FANBOYS word."], 0, {1: "Commas are not enough.", 2: "It is not."}, "It is a <strong>comma splice</strong>."),
        ("Fix: <em>I like my job, the pay is low.</em>", ["I like my job, but the pay is low.", "I like my job, the pay, is low.", "I like my job the pay is low."], 0, {1: "No.", 2: "Fused."}, "<strong>, but</strong> shows contrast."),
        ("Fix: <em>The baby was sick we stayed home.</em>", ["Because the baby was sick, we stayed home.", "The baby was sick, we stayed home.", "The baby, was sick we stayed home."], 0, {1: "Comma splice.", 2: "No."}, "A <strong>subordinating word</strong> fixes it."),
        ("Is a long sentence always a run-on?", ["No", "Yes"], 0, {}, "<strong>No.</strong> Count the independent clauses."),
        ("How many fixes for run-ons did you learn?", ["four", "two", "one"], 0, {1: "More.", 2: "More."}, "<strong>Four</strong>: period, comma + FANBOYS, semicolon, subordinating word."),
    ]
    rows_r = [("Find run-ons", "I can find fused sentences and comma splices.", "I find some of them.", "I don't see them yet (<a href=\"#s1\">review section 1</a>)."),
              ("Four fixes", "I can fix a run-on four ways.", "I know one or two ways.", "I am not sure (<a href=\"#s2\">review section 2</a>)."),
              ("My writing", "I check my sentences by counting subject–verb pairs.", "I check sometimes.", "I don't check yet (<a href=\"#s3\">review section 3</a>).")]
    closing = "<p>Topic 1 is complete: you can build sentences that are not too short (fragments) and not joined wrong (run-ons). Next, Topic 2: <strong>commas</strong>, the punctuation mark the GED tests the most.</p>"
    glossary = [("Run-on", "Two or more independent clauses joined without correct punctuation."), ("Fused sentence", "Two sentences with nothing between them."),
                ("Comma splice", "Two sentences joined only by a comma."), ("FANBOYS", "for, and, nor, but, or, yet, so."), ("Semicolon", "The mark ; that can join two closely related sentences.")]
    connection = "<p>You can fix fragments. Today you will fix the opposite error: sentences that run together.</p><p><strong>What you need:</strong> your notebook.</p>"
    estd = LN.standards(["L.2.2", "L.2.4"])
    return C.pagina_leccion(N, LN.title(N), "Two sentences need a strong joint.", ["Language", "Sentence structure"],
                            ["<strong>Recognize</strong> fused sentences and comma splices.", "<strong>Fix</strong> run-ons in four ways.", "<strong>Check</strong> your own writing for run-ons."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("2-1", LN.title("2-1")), glossary, P)


def practice():
    kinds = ["correct", "comma splice", "fused sentence"]
    items = [("My car broke down, I took the bus.", 1), ("My car broke down, so I took the bus.", 0), ("My car broke down I took the bus.", 2), ("The class starts at six; don't be late.", 0),
             ("The class starts at six, don't be late.", 1), ("We need milk we need bread.", 2), ("Although it was cold, we walked to church.", 0), ("It was cold, we walked to church anyway.", 1),
             ("She called her mother she was worried.", 2), ("She called her mother because she was worried.", 0)]
    b1 = K.labels([(f"<em>{s}</em>", k, f"<strong>{kinds[k]}</strong>.") for s, k in items], kinds, "Count the independent clauses. What joins them?")
    b2 = [K.gaps(["The bus was full", (", so", [",", " so,"]), " we waited for the next one."], "Comma + <strong>so</strong>."),
          K.gaps(["I wanted to call you", (", but", [",", " but,"]), " my phone died."], "Comma + <strong>but</strong>."),
          K.gaps(["The office is closed today", (";", [",", ", however"]), " it opens again tomorrow."], "A <strong>semicolon</strong>."),
          K.gaps([("Because", ["However", "So"]), " the rent went up, we moved."], "A subordinating word: <strong>Because</strong>."),
          K.gaps(["You can pay online", (", or", [",", " or,"]), " you can pay in person."], "Comma + <strong>or</strong>."),
          K.gaps(["He studied hard", (". He", [", he", " he"]), " passed the test."], "Two sentences: <strong>period</strong>.")]
    b3 = K.mc([("Which version of <em>The test is hard you can pass it.</em> is correct?", "The test is hard, but you can pass it.", ["The test is hard, you can pass it.", "The test is hard, however you can pass it."], "Comma + <strong>but</strong>."),
               ("Which version of <em>I love to cook, my husband loves to eat.</em> is correct?", "I love to cook, and my husband loves to eat.", ["I love to cook my husband loves to eat.", "I love to cook, then my husband loves to eat."], "Comma + <strong>and</strong>."),
               ("Which version of <em>The roads were icy school was canceled.</em> is correct?", "The roads were icy, so school was canceled.", ["The roads were icy, school was canceled.", "The roads were icy so, school was canceled."], "Comma + <strong>so</strong>."),
               ("Which version of <em>Maria speaks Spanish, she is learning English.</em> is correct?", "Maria speaks Spanish; she is learning English.", ["Maria speaks Spanish she is learning English.", "Maria speaks Spanish, therefore she is learning English."], "A semicolon joins them."),
               ("Which version of <em>Call me, I will be home.</em> is correct?", "Call me. I will be home.", ["Call me I will be home.", "Call me, then I will be home."], "Two sentences.")], "Look for a strong joint between the two clauses.")
    return K.practice(N, [("kind", "Correct, comma splice, or fused?", "Count the independent clauses.", "om", b1),
                          ("fix", "Join the sentences", "Choose from each menu.", "gaps", b2),
                          ("edit", "Choose the correct version", "Like the GED editing questions.", "om", b3)])


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
