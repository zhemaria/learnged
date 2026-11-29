# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 3 · Lesson 4.3 · Drawing conclusions and making generalizations.
The memo and the short texts are written for this lesson.
Use: python3 tools/build_rla3_4_3.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
import rla34 as K

LN.level(3)
N = "4-3"

MEMO = ["<strong>To:</strong> All warehouse staff<br><strong>From:</strong> Linda Brooks, Safety Manager<br><strong>Date:</strong> March 3<br><strong>Subject:</strong> Back injuries",
        "In January and February, five workers reported back injuries. Four of the five injuries happened while lifting boxes from the bottom shelves in Aisle 7. All four of those workers were lifting alone.",
        "Starting Monday, boxes over 50 pounds may not be lifted by one person. Two new lifting carts will be placed in Aisle 7. Every worker must complete a 30-minute safe-lifting training by March 31.",
        "Questions? Stop by my office or call extension 214."]


def lesson():
    P = C.Practicas()
    s1 = f"""<p>A <strong>conclusion</strong> is a decision you reach by putting <strong>several</strong> pieces of information together. An inference (Lesson 4.1) can come from one clue; a conclusion usually needs more than one.</p>
{K.text(MEMO, "Memo written for this lesson.")}
{C.tabla("Putting the facts together", ["Fact 1", "Fact 2", "Fact 3", "Conclusion"], [["Four of five injuries were in Aisle 7.", "They happened while lifting from the bottom shelves.", "All four workers were lifting alone.", "Lifting heavy boxes alone from low shelves in Aisle 7 is causing injuries."]])}
{P("Check", "Why will the lifting carts go to Aisle 7?", ["Most of the injuries happened there.", "Aisle 7 is the biggest aisle.", "The manager's office is there."], 0,
   {1: "The memo doesn't say that.", 2: "No."}, "Four of five injuries happened in <strong>Aisle 7</strong>.")}"""

    s2 = f"""<p>A <strong>generalization</strong> is a broad statement about a group or about many cases: <em>most, many, usually, often, all, never</em>. A <strong>valid</strong> generalization is supported by enough evidence. A <strong>faulty</strong> one goes beyond the evidence.</p>
{C.tabla("Valid or faulty?", ["Generalization", "Why"], [["<em>In this warehouse, most back injuries this year happened in Aisle 7.</em>", "<strong>Valid</strong>: 4 of 5 is most."],
        ["<em>All warehouse jobs are dangerous.</em>", "<strong>Faulty</strong>: one memo from one warehouse can't prove something about all warehouses."],
        ["<em>Workers in Aisle 7 are careless.</em>", "<strong>Faulty</strong>: the memo shows they were lifting alone, not that they were careless."]])}
{C.caja("ojo", "Watch the absolute words", "<p>Words like <em>all, every, never, always, none</em> make a generalization very hard to prove. On the GED, answers with these words are often wrong. Words like <em>many, most, often, some, tends to</em> are safer, if the evidence supports them.</p>")}
{P("Check", "Which generalization is valid based on the memo?", ["Lifting alone caused most of the injuries this year.", "Nobody should ever lift a box.", "All injuries happen on Mondays."], 0,
   {1: "Too absolute.", 2: "No evidence."}, "The memo supports it: four of five, all lifting alone.")}"""

    s3 = f"""<p>The GED also asks you to <strong>apply</strong> what a text says to a new situation: <em>“Based on the memo, what would the manager most likely do if…?”</em></p>
{C.caja("tip", "How to apply", "<p>1. Find the rule or the main idea in the text. 2. Ask: does the new situation fit the rule? 3. Choose what the author would most likely do or say.</p>")}
{P("Check", "On April 5, a worker who did not take the training asks to work in Aisle 7. Based on the memo, the manager would most likely…", ["require the training first", "give the worker a raise", "close Aisle 7"], 0,
   {1: "No connection.", 2: "Too extreme; the memo uses carts and rules."}, "Everyone had to complete the training by March 31.")}
{P("Check", "A worker needs to move a 70-pound box. What should she do?", ["get a coworker or a cart", "lift it alone carefully", "leave it on the floor"], 0, {1: "Over 50 pounds: not alone.", 2: "No."}, "Over 50 pounds may not be lifted by <strong>one person</strong>.")}"""

    sections = [("s1", "Drawing conclusions", s1), ("s2", "Valid and faulty generalizations", s2), ("s3", "Applying ideas to new situations", s3)]
    homework = [("Detective.", "Write three facts about your week. What conclusion can you draw from them?"), ("Fix it.", "Rewrite three faulty generalizations so they are valid: <em>All teenagers are lazy</em> → <em>Some teenagers…</em>"),
                ("Apply.", "Find a rule at your job, school, or building. Write two new situations and what the rule says to do."), ("Ads.", "Find a generalization in an ad (<em>Everyone loves…</em>). Is it valid?")]
    quiz = [
        ("A conclusion is…", ["a decision based on several facts", "the first sentence", "a guess with no clues"], 0, {1: "No.", 2: "No."}, "Several facts put <strong>together</strong>."),
        ("A generalization is…", ["a broad statement about many cases", "a specific fact", "a question"], 0, {1: "No.", 2: "No."}, "A <strong>broad</strong> statement."),
        ("Which word makes a generalization hard to prove?", ["always", "often", "some"], 0, {1: "Safer.", 2: "Safer."}, "<strong>always</strong>."),
        ("How many injuries happened in Aisle 7?", ["four", "five", "two"], 0, {1: "That is the total.", 2: "No."}, "<strong>four</strong> of five."),
        ("What will happen starting Monday?", ["Boxes over 50 pounds may not be lifted by one person.", "Aisle 7 will close.", "Workers will get a raise."], 0, {1: "No.", 2: "No."}, "The new 50-pound rule."),
        ("Which generalization is faulty?", ["Every worker in the country lifts boxes alone.", "Most injuries this year were in Aisle 7."], 0, {}, "It goes far beyond one memo."),
        ("To apply an idea means to…", ["use it in a new situation", "copy it", "ignore it"], 0, {1: "No.", 2: "No."}, "Use it in a <strong>new situation</strong>."),
        ("<em>Three restaurants on Main Street closed this year after rents doubled.</em> A valid conclusion is…", ["High rents may be pushing restaurants out of Main Street.", "All restaurants in the city will close.", "People don't like to eat out."], 0, {1: "Too far.", 2: "No evidence."}, "Supported by the facts."),
        ("A valid generalization is…", ["supported by enough evidence", "always true everywhere", "the longest answer"], 0, {1: "Too absolute.", 2: "No."}, "Supported by <strong>enough evidence</strong>."),
        ("Why are workers taking training?", ["to learn to lift safely", "to learn to drive", "to become managers"], 0, {1: "No.", 2: "No."}, "Safe-lifting training."),
    ]
    rows_r = [("Conclusions", "I put facts together to draw a conclusion.", "Sometimes.", "Not yet (<a href=\"#s1\">review section 1</a>)."),
              ("Generalizations", "I can tell valid from faulty generalizations.", "Sometimes.", "Not yet (<a href=\"#s2\">review section 2</a>)."),
              ("Apply", "I apply a text's ideas to new situations.", "Sometimes.", "Not yet (<a href=\"#s3\">review section 3</a>).")]
    closing = "<p>Topic 4 is complete: you can infer, prove, and conclude. Topic 5 looks at how texts are <strong>organized</strong> and <strong>why</strong> authors write them.</p>"
    glossary = [("Conclusion", "A decision reached by putting several facts together."), ("Generalization", "A broad statement about many people or cases."),
                ("Valid", "Supported by the evidence."), ("Faulty", "Not supported; it goes beyond the evidence."), ("Apply", "To use an idea in a new situation.")]
    connection = "<p>You can make inferences and support them. Today you will put several pieces of evidence together.</p><p><strong>What you need:</strong> your notebook.</p>"
    estd = LN.standards(["R.2.8", "R.2.7", "R.8.4"])
    return C.pagina_leccion(N, LN.title(N), "Put the facts together, and don't go too far.", ["Reading", "Reasoning"],
                            ["<strong>Draw</strong> conclusions from several facts.", "<strong>Tell</strong> valid from faulty generalizations.", "<strong>Apply</strong> a text's ideas to a new situation."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("5-1", LN.title("5-1")), glossary, P)


def practice():
    b1 = K.mc([("<em>The library's computer room is full every evening. People wait up to an hour. Many use it to apply for jobs.</em> Conclusion:", "The library needs more computers.", ["Nobody uses the library.", "The library should close at night."], "Full room + long wait."),
               ("<em>Sales of umbrellas went up in April. April had 18 rainy days. Last April had 6.</em> Conclusion:", "The rain probably increased umbrella sales.", ["Umbrellas got cheaper in stores.", "People like to shop more in April."], "Facts point to rain."),
               ("<em>Maria's plants by the window are green. The ones in the hallway are yellow. She waters them all the same.</em> Conclusion:", "The hallway plants may need more light.", ["The hallway plants need more water.", "Maria doesn't like plants."], "Water is the same; light is different."),
               ("<em>The team lost its three best players in May. It has lost 8 of 10 games since then.</em> Conclusion:", "Losing the players hurt the team.", ["The coach is new.", "The team will win next year."], "Before and after."),
               ("<em>Since the factory added a night shift, the diner across the street has started opening at 5 a.m.</em> Conclusion:", "The diner wants to serve the night-shift workers.", ["The diner owner can't sleep at night.", "The factory owns the diner across the street."], "Timing.")], "Put all the facts together.")
    kinds = ["valid", "faulty"]
    items = [("Five of my six coworkers drive to work. → <em>Most of my coworkers drive.</em>", 0), ("My neighbor's dog bit me. → <em>All dogs are dangerous.</em>", 1),
             ("It rained the last three Saturdays. → <em>It always rains on Saturdays.</em>", 1), ("In the survey, 82% of parents wanted a later start time. → <em>Many parents want school to start later.</em>", 0),
             ("One student failed the test. → <em>The test is impossible.</em>", 1), ("Prices at this store were higher on 9 of the 10 items I checked. → <em>This store is usually more expensive.</em>", 0),
             ("A movie star used this shampoo. → <em>Everyone who uses it will look like a star.</em>", 1)]
    b2 = K.labels([s for s in [(f"{s}", k, ("Supported by the facts." if k == 0 else "It goes far beyond the evidence.")) for s, k in items]], kinds, "Is there enough evidence for the broad statement?")
    b3 = K.mc([("Rule: <em>Library books are due in 21 days. Late fees are not charged, but you cannot borrow more until you return them.</em> Ana's book is 5 days late. What happens?", "She can't borrow a new book until she returns it.", ["She has to pay a late fee for each day.", "She loses her library card forever."], "No fees; no new books."),
               ("Rule: <em>Apartment quiet hours are 10 p.m. to 7 a.m.</em> Your neighbor plays loud music at 11:30 p.m. He is…", "breaking the rule", ["following the rule", "not covered by the rule"], "11:30 p.m. is in quiet hours."),
               ("Rule: <em>Employees who work more than 6 hours get a 30-minute meal break.</em> Luis works 8 hours. He gets…", "a 30-minute meal break", ["no break", "two hours off"], "8 > 6."),
               ("Rule: <em>Children under 12 must ride in the back seat.</em> Your 10-year-old wants to sit in front. Based on the rule…", "she must sit in the back", ["she can sit in front", "she should not ride"], "10 is under 12."),
               ("Memo: <em>Boxes over 50 pounds may not be lifted by one person.</em> A 40-pound box…", "can be lifted by one person", ["needs two people", "can't be moved"], "40 is not over 50.")], "Find the rule, then check if the situation fits.")
    return K.practice(N, [("conclude", "Draw a conclusion", "Use all the facts.", "om", b1), ("general", "Valid or faulty?", "Watch the absolute words.", "om", b2),
                          ("apply", "Apply the rule", "Does the situation fit?", "om", b3)])


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
