# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 4 · Lesson 2.3 · Transitions and conjunctive adverbs.
All examples are written for this lesson.
Use: python3 tools/build_rla4_2_3.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
import rla34 as K

LN.level(4)
N = "2-3"

ADV = [("addition", "moreover, furthermore, in addition, also"), ("contrast", "however, nevertheless, on the other hand, instead"), ("result", "therefore, consequently, as a result, thus"),
       ("example", "for example, for instance, in particular"), ("time / sequence", "meanwhile, then, afterward, finally"), ("emphasis", "in fact, indeed, of course")]


def lesson():
    P = C.Practicas()
    s1 = f"""<p>A <strong>conjunctive adverb</strong> is a transition word that connects the ideas of <strong>two sentences</strong>: <em>however, therefore, moreover, consequently, nevertheless, instead</em>. They are more formal than <em>but</em> and <em>so</em>, and they are common in GED texts and essays.</p>
{C.tabla("Formal transitions", ["Relationship", "Words"], [[f"<strong>{a}</strong>", f"<em>{b}</em>"] for a, b in ADV])}
{P("Check", "Which transition shows a <strong>result</strong>?", ["consequently", "nevertheless", "for instance"], 0, {1: "Contrast.", 2: "Example."}, "<strong>consequently</strong> = as a result.")}"""

    s2 = f"""<p>Conjunctive adverbs are <strong>not</strong> FANBOYS (Level 3, Lesson 1.3). A comma alone can't join two sentences with them. Use one of these patterns:</p>
{C.tabla("How to punctuate them", ["Pattern", "Example"], [["Sentence. <strong>However,</strong> sentence.", "<em>The plan is expensive. <strong>However,</strong> it will save money over time.</em>"],
        ["Sentence<strong>; however,</strong> sentence.", "<em>The plan is expensive<strong>; however,</strong> it will save money over time.</em>"],
        ["Inside one clause, between commas", "<em>The plan<strong>, however,</strong> will save money over time.</em>"]])}
{K.ok_bad("The store closed early; therefore, we went home.", "The store closed early, therefore we went home.", "Wrong version: a comma splice. This is one of the most common errors in GED essays.")}
{P("Check", "Which is punctuated correctly?", ["The rent went up; however, we decided to stay.", "The rent went up, however we decided to stay.", "The rent went up however, we decided to stay."], 0,
   {1: "Comma splice.", 2: "Missing the mark before however."}, "Semicolon before, comma after.")}"""

    s3 = f"""<p>The GED tests whether the transition makes <strong>logical sense</strong>. Read the two sentences and decide the relationship first; then choose the word.</p>
{K.text("Many families in our area cannot afford child care. ___, parents miss work or turn down better jobs. The county could help by offering free programs at the libraries. ___, some churches already run after-school programs that could be expanded.", "Paragraph written for this lesson.")}
<details class="transc"><summary>Show the answers</summary><p>1. <strong>As a result</strong> (result). 2. <strong>In addition</strong> or <strong>Moreover</strong> (addition).</p></details>
{LN.puente('''<p>Equivalencias útiles: <em>however</em> = sin embargo; <em>therefore</em> = por lo tanto; <em>moreover / furthermore</em> = además; <em>nevertheless</em> = no obstante; <em>instead</em> = en cambio; <em>meanwhile</em> = mientras tanto. Ojo: <em>actually</em> no es «actualmente» (eso es <em>currently</em>); <em>actually</em> significa «en realidad».</p>''')}
{P("Check", "Choose: <em>The car is old. ___, it has never broken down.</em>", ["Nevertheless", "Therefore", "For example"], 0, {1: "Not a result.", 2: "Not an example."}, "Contrast: <strong>Nevertheless</strong>.")}"""

    sections = [("s1", "Formal transitions", s1), ("s2", "Punctuating however, therefore…", s2), ("s3", "Choosing the logical transition", s3)]
    homework = [("Six sentences.", "Write one pair of sentences for each row of the table in section 1."), ("Three patterns.", "Write the same idea with <em>however</em> in the three patterns."),
                ("Fix.", "Look at your Level 3 writing. Did you write <em>, however</em> between two sentences? Fix it."), ("Read.", "Find five conjunctive adverbs in a newspaper. How are they punctuated?")]
    quiz = [
        ("<em>however</em> shows…", ["contrast", "result", "example"], 0, {1: "No.", 2: "No."}, "<strong>contrast</strong>."),
        ("<em>therefore</em> shows…", ["result", "contrast", "time"], 0, {1: "No.", 2: "No."}, "<strong>result</strong>."),
        ("<em>moreover</em> shows…", ["addition", "contrast", "example"], 0, {1: "No.", 2: "No."}, "<strong>addition</strong>."),
        ("Is <em>however</em> a FANBOYS word?", ["No", "Yes"], 0, {}, "It needs a period or semicolon before it between two sentences."),
        ("Which is correct?", ["It rained; nevertheless, we played.", "It rained, nevertheless we played."], 0, {}, "Semicolon + comma."),
        ("Which is correct?", ["We missed the bus. As a result, we were late.", "We missed the bus, as a result we were late."], 0, {}, "Period + comma."),
        ("Which is correct?", ["The test, however, was easy.", "The test however was easy."], 0, {}, "Inside one clause: between commas."),
        ("Choose: <em>He studied hard. ___, he passed.</em>", ["Consequently", "However", "Instead"], 0, {1: "Not contrast.", 2: "No."}, "Result."),
        ("Choose: <em>Many jobs require a GED. ___, most factory jobs do.</em>", ["For example", "Nevertheless", "Instead"], 0, {1: "No.", 2: "No."}, "Example."),
        ("<em>actually</em> means…", ["in reality", "currently"], 0, {}, "<em>actually</em> = en realidad."),
    ]
    rows_r = [("Words", "I know formal transitions for each relationship.", "Some.", "Not yet (<a href=\"#s1\">review section 1</a>)."),
              ("Punctuation", "I punctuate however/therefore correctly.", "Sometimes.", "Not yet (<a href=\"#s2\">review section 2</a>)."),
              ("Logic", "I choose the transition that fits the logic.", "Sometimes.", "Not yet (<a href=\"#s3\">review section 3</a>).")]
    closing = "<p>Topic 2 is complete. Topic 3 moves to <strong>reading</strong> complex nonfiction: science, social studies, and the workplace.</p>"
    glossary = [("Conjunctive adverb", "A transition that connects two sentences: however, therefore, moreover."), ("Transition", "A word or phrase that shows how ideas connect.")]
    connection = "<p>You can write concise, standard English. Today: the formal transitions of academic writing, and how to punctuate them.</p><p><strong>What you need:</strong> your notebook.</p>"
    estd = LN.standards(["L.1.9", "L.2.4", "R.5.3"])
    return C.pagina_leccion(N, LN.title(N), "however, therefore, moreover: use them right.", ["Language", "Editing", "Writing"],
                            ["<strong>Choose</strong> formal transitions by their logic.", "<strong>Punctuate</strong> conjunctive adverbs correctly.", "<strong>Avoid</strong> comma splices with however and therefore."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("3-1", LN.title("3-1")), glossary, P)


def practice():
    b1 = K.mc([("<em>The library is closed on Sunday. ___, it opens late on Monday.</em>", "In addition", ["Instead", "For instance"], "Addition."),
               ("<em>The factory added a night shift. ___, it hired 40 new workers.</em>", "As a result", ["Nevertheless", "For example"], "Result."),
               ("<em>The medicine helps most patients. ___, it can cause headaches.</em>", "However", ["Therefore", "Furthermore"], "Contrast."),
               ("<em>Don't drive to the game. ___, take the train.</em>", "Instead", ["Therefore", "Moreover"], "Replacement."),
               ("<em>The city has many free activities. ___, the museums are free on Wednesdays.</em>", "For example", ["However", "Consequently"], "Example."),
               ("<em>The workers were tired. ___, they finished the job on time.</em>", "Nevertheless", ["Therefore", "For instance"], "Contrast."),
               ("<em>He forgot to pay the bill. ___, the power was cut off.</em>", "Consequently", ["However", "Meanwhile"], "Result.")], "Decide the relationship first.")
    b2 = [K.gaps(["The apartment is small", ("; however,", [", however", " however,"]), " it is close to work."], "Semicolon before, comma after."),
          K.gaps(["She saved for two years", (". Therefore,", [", therefore", " therefore"]), " she could pay cash for the car."], "Period + capital + comma."),
          K.gaps(["The bus", (", however,", [" however", ", however"]), " was on time today."], "Inside one clause: two commas."),
          K.gaps(["We didn't win", ("; nevertheless,", [", nevertheless", " nevertheless"]), " we played well."], "Semicolon + comma.")]
    kinds = ["correct", "comma splice"]
    items = [("The test is long, however it is fair.", 1), ("The test is long; however, it is fair.", 0), ("Prices rose, therefore people bought less.", 1), ("Prices rose. Therefore, people bought less.", 0),
             ("The plan, moreover, saves money.", 0), ("It snowed all night, consequently school was canceled.", 1), ("It snowed all night, so school was canceled.", 0)]
    b3 = K.labels([(f"<em>{s}</em>", k, ("Correct punctuation." if k == 0 else "A comma alone can't join two sentences with a conjunctive adverb.")) for s, k in items], kinds)
    return K.practice(N, [("logic", "Choose the transition", "Logic first.", "om", b1), ("punct", "Punctuate the transition", "Choose from each menu.", "gaps", b2),
                          ("splice", "Correct or comma splice?", "Look before the transition.", "om", b3)])


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
