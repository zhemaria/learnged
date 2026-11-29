# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 3 · Lesson 8.2 · Final project: a short argument with evidence.
The two source texts and the model are written for this lesson; their numbers are invented and labeled as such.
Use: python3 tools/build_rla3_8_2.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
import rla34 as K
from build_rla1_7_1 import taller

LN.level(3)
N = "8-2"

SRC_A = ["<strong>Source A · From a report by a community health group</strong>", "In our neighborhood, the nearest full grocery store is 2.5 miles away. About 4 in 10 households here don't own a car. A survey of 300 residents found that 71% buy most of their food at corner stores, where fresh fruits and vegetables are hard to find and prices are about 20% higher.",
         "In a nearby city, a community garden on two empty lots produced over 3,000 pounds of vegetables in one season, shared free among 80 families."]
SRC_B = ["<strong>Source B · From a letter by a city council member</strong>", "The empty lots on Wood Street are city property, and the city could sell them for about $90,000 each. That money could pay for street repairs. A garden also needs water, tools, and volunteers every week. Some gardens in other cities were abandoned after two or three years when volunteers lost interest."]


def lesson():
    P = C.Practicas()
    s1 = f"""<p>Your Level 3 final project is a short <strong>argument</strong> of four or five paragraphs. You will take a side on a real kind of question and support it with evidence from two sources, just like the GED extended response, but with more time and with help.</p>
<div class="texto-lectura"><p><strong>The question:</strong> Should the city turn the empty lots on Wood Street into a community garden, or sell them?</p></div>
{K.text(SRC_A)}
{K.text(SRC_B)}
<p class="nota-fina">Sources written for this lesson; the numbers are invented.</p>
{P("Check", "Which source gives evidence <strong>for</strong> the garden?", ["Source A", "Source B"], 0, {1: "Source B gives reasons against it."}, "Source A: distance to stores, prices, and the garden in a nearby city.")}"""

    s2 = f"""<p>An argument uses the same shape as the explanatory text (Lesson 8.1), with two changes: the thesis is a <strong>claim</strong>, and one paragraph answers the <strong>other side</strong> (Lesson 7.1).</p>
{C.tabla("The plan of your argument", ["Paragraph", "What to write"], [["1. Introduction", "The question, why it matters, and your <strong>claim</strong> with two reasons."], ["2. Reason 1", "Topic sentence + evidence from a source + explanation."],
        ["3. Reason 2", "Topic sentence + evidence from a source + explanation."], ["4. Counterclaim and rebuttal", "<em>Some people argue that… However,…</em> Use the other source fairly."], ["5. Conclusion", "Restate your claim and end with a call to action or a final thought."]])}
<details class="transc"><summary>See a model introduction and reason paragraph</summary>
{K.text(["The empty lots on Wood Street could feed families or fill a budget gap. The city should turn them into a community garden, because the neighborhood has little access to fresh food and because a garden can produce a large amount of food at very low cost.",
         "First, families on Wood Street have little access to fresh food. According to a community health group, the nearest full grocery store is 2.5 miles away, and about 4 in 10 households don't own a car. This means that many families depend on corner stores, where fresh food is hard to find and prices are higher. A garden would put vegetables within walking distance."], "Model written for this lesson.")}</details>
{C.caja("ojo", "Be fair to the other side", "<p>Don't ignore Source B. A strong writer admits the best point of the other side and then answers it: <em>It is true that the lots could be sold for $90,000 each. However, …</em></p>")}
{P("Check", "Where do you answer the other side?", ["paragraph 4", "paragraph 1", "nowhere"], 0, {1: "That is the introduction.", 2: "Answering the other side makes the argument stronger."}, "<strong>Paragraph 4</strong>: counterclaim and rebuttal.")}"""

    work = taller("en3-82", "My argument: garden or sale?", "Write four or five paragraphs: introduction with your claim, two reasons with evidence from the sources, the other side and your answer, and a conclusion. You may argue for the garden or for the sale.",
                  14, 300, ["first", "second", "according to", "this shows", "however", "some people argue", "it is true that", "for these reasons", "in conclusion"],
                  ["My claim is clear in the introduction.", "Each reason has evidence from Source A or Source B.", "I explained how each piece of evidence supports my claim.", "I included the other side and answered it.",
                   "My conclusion restates my claim.", "I used formal language and checked fragments, run-ons, commas, and apostrophes.", "I read my text out loud with the 🔊 button."])
    s3 = f"""<p>Now write your argument. Choose a side, plan your five paragraphs in your notebook, then write. You can come back and continue later: your text is saved in this browser.</p>
{work}
<p>When you finish, copy your text and share it with a teacher, a classmate, or someone at home. Ask them: <em>Is my claim clear? Which piece of evidence convinced you most?</em></p>"""

    sections = [("s1", "The question and the sources", s1), ("s2", "Plan your argument", s2), ("s3", "Write your argument", s3)]
    homework = [("Finish the project.", "Finish your argument and check every item on the list."), ("Switch sides.", "Write one paragraph arguing for the other side. Was it harder or easier?"),
                ("Share it.", "Read your argument to someone and ask for one thing to improve."), ("Revise.", "Rewrite your weakest paragraph using their feedback.")]
    quiz = [
        ("The thesis of an argument is a…", ["claim", "summary", "question"], 0, {1: "No.", 2: "No."}, "A <strong>claim</strong>."),
        ("Each reason paragraph needs…", ["evidence from a source and an explanation", "a new topic", "only your opinion"], 0, {1: "No.", 2: "Not enough."}, "Evidence + explanation."),
        ("Why include the other side?", ["to show you considered it and to answer it", "to change your claim", "to make the text longer"], 0, {1: "No.", 2: "No."}, "To <strong>answer</strong> it."),
        ("Which phrase introduces a counterclaim?", ["Some people argue that", "According to", "First,"], 0, {1: "That introduces evidence.", 2: "That introduces a reason."}, "<strong>Some people argue that</strong>"),
        ("Which phrase begins a rebuttal?", ["However,", "For example,", "In my introduction,"], 0, {1: "No.", 2: "No."}, "<strong>However,</strong>"),
        ("A conclusion can end with…", ["a call to action", "a new reason", "a new source"], 0, {1: "No.", 2: "No."}, "A <strong>call to action</strong> or final thought."),
        ("Being fair to the other side means…", ["admitting its best point and answering it", "ignoring it", "insulting it"], 0, {1: "No.", 2: "That is a fallacy."}, "Admit and answer."),
        ("How many paragraphs does the plan have?", ["five", "one", "ten"], 0, {1: "No.", 2: "No."}, "<strong>five</strong>."),
    ]
    rows_r = [("Claim and reasons", "My claim is clear and supported by two reasons.", "My claim is clear, but my reasons are weak.", "Not yet (<a href=\"#s2\">review section 2</a>)."),
              ("Evidence", "Each reason has evidence and an explanation.", "Some do.", "Not yet (<a href=\"#s2\">review section 2</a>)."),
              ("Other side", "I answered the other side fairly.", "I mentioned it but didn't answer.", "Not yet.")]
    closing = "<p>Congratulations on your final project! The last lesson of Level 3 is the <strong>final check</strong>.</p>"
    glossary = [("Call to action", "An ending that asks the reader to do something."), ("Source", "A text that gives information or evidence."), ("Fair", "Treating the other side honestly.")]
    connection = "<p>This is your Level 3 final project. It uses everything from Topics 4, 7, and 8: evidence, arguments, and writing.</p><p><strong>What you need:</strong> your notebook and one or two hours (you can split it into several days).</p>"
    estd = LN.standards(["W.1", "W.2", "W.3", "R.8.3"])
    return C.pagina_leccion(N, LN.title(N), "Take a side and prove it.", ["Writing", "Arguments", "Final project"],
                            ["<strong>Take</strong> a side on a question.", "<strong>Support</strong> your claim with evidence from two sources.", "<strong>Answer</strong> the other side fairly.", "<strong>Write</strong> a complete argument."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("8-3", LN.title("8-3")), glossary, P)


def practice():
    b1 = K.mc([("Which sentence from the sources supports the <strong>garden</strong>?", "About 4 in 10 households here don't own a car.", ["The city could sell them for about $90,000 each.", "A garden also needs water, tools, and volunteers."], "Source A."),
               ("Which sentence supports the <strong>sale</strong>?", "That money could pay for street repairs.", ["A community garden produced over 3,000 pounds of vegetables.", "71% buy most of their food at corner stores."], "Source B."),
               ("Which is the strongest evidence that a garden can produce a lot of food?", "A garden on two lots produced over 3,000 pounds of vegetables for 80 families.", ["The nearest full grocery store is 2.5 miles away from the neighborhood.", "Some gardens in other cities were abandoned after two or three years."], "Specific and relevant."),
               ("Which is the best rebuttal to “gardens get abandoned”?", "However, a garden run with a local school or church would have steady volunteers.", ["Gardens are always successful everywhere, so there is nothing to worry about.", "People who stop volunteering are lazy, so their opinion doesn't count."], "It answers the concern without a fallacy.")], "Go back to the sources in the lesson.")
    kinds = ["introduction", "reason with evidence", "counterclaim and rebuttal", "conclusion"]
    items = [("The city should keep the lots and build a garden, because families need fresh food and the garden would cost little.", 0),
             ("According to the health group, 71% of residents buy most of their food at corner stores, where prices are about 20% higher.", 1),
             ("Some people argue that the city needs the money from the sale. However, $180,000 is a small part of the street budget.", 2),
             ("For these reasons, the council should vote for the garden this spring.", 3), ("It is true that gardens need volunteers; still, the block club has already offered to help.", 2)]
    b2 = K.labels([(f"<em>{s}</em>", k, f"<strong>{kinds[k]}</strong>.") for s, k in items], kinds)
    b3 = [K.gaps([("According to", ["Because", "However,"]), " Source A, the nearest store is 2.5 miles away. ", ("This shows", ["However,", "Some people argue"]), " that many families can't easily buy fresh food."], "Introduce, then explain."),
          K.gaps([("Some people argue", ["For example,", "In conclusion,"]), " that the lots should be sold. ", ("However,", ["First,", "According to"]), " the money would pay for only a few repairs."], "Counterclaim, then rebuttal."),
          K.gaps([("For these reasons,", ["For example,", "According to"]), " the city should build the garden."], "Conclusion.")]
    return K.practice(N, [("evidence", "Choose the evidence", "Sources A and B.", "om", b1), ("parts", "Which paragraph?", "The plan of the argument.", "om", b2),
                          ("phrases", "Argument phrases", "Choose from each menu.", "gaps", b3)])


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
