# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 3 · Lesson 5.1 · Patterns of organization.
All texts are written for this lesson. Dates of the Great Chicago Fire (October 8–10, 1871) are standard historical facts.
Use: python3 tools/build_rla3_5_1.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
import rla34 as K

LN.level(3)
N = "5-1"

PATTERNS = [("Chronological (time order)", "tells events or steps in the order they happen", "first, then, next, after, in 1871, finally"),
            ("Cause and effect", "explains why something happens and what it leads to", "because, since, as a result, therefore, so, led to"),
            ("Compare and contrast", "shows how two things are alike and different", "both, also, similarly, however, but, unlike, on the other hand"),
            ("Problem and solution", "describes a problem and one or more ways to fix it", "the problem is, one solution, to solve this, fixed"),
            ("Description / list", "gives the parts, kinds, or features of a topic", "for example, also, another, in addition")]
SAMPLES = [("The fire started on the night of October 8, 1871. By the next morning, it had crossed the Chicago River. It finally burned out on October 10, after rain began to fall.", 0),
           ("Because the city's buildings were made mostly of wood, and because the summer had been very dry, the fire spread fast. As a result, about one-third of the city's people lost their homes.", 1),
           ("Renting and buying a home both give your family a place to live. However, a renter can move more easily, while an owner builds savings over time.", 2),
           ("Many parents in our building can't find child care at night. One solution is a shared babysitting schedule: each family takes one night a month.", 3),
           ("A good emergency kit has several parts. For example, it should include water, a flashlight, batteries, and a first-aid kit. In addition, keep copies of important papers.", 4)]


def lesson():
    P = C.Practicas()
    s1 = f"""<p>Authors <strong>organize</strong> their ideas in patterns. If you recognize the pattern, the text is easier to follow, and you can predict what comes next. Signal words (Level 2) are your clues.</p>
{C.tabla("Five patterns of organization", ["Pattern", "What it does", "Signal words"], [[f"<strong>{a}</strong>", b, f"<em>{c}</em>"] for a, b, c in PATTERNS])}
{P("Check", "A text with <em>both, similarly, unlike, however</em> is probably…", ["compare and contrast", "chronological", "problem and solution"], 0, {1: "Time words would show that.", 2: "Problem words would show that."}, "<strong>Compare and contrast.</strong>")}"""

    ex = "".join(f'<div class="texto-lectura"><p><strong>Text {i + 1}.</strong> {t}</p></div>' for i, (t, _) in enumerate(SAMPLES))
    s2 = f"""<p>Read the five short texts. Each one uses a different pattern. Which is which? (Two of them are about the same event: the Great Chicago Fire.)</p>
{ex}
<p class="nota-fina">Texts written for this lesson.</p>
<details class="transc"><summary>Show the answers</summary><ol>{"".join(f"<li>{PATTERNS[k][0]}</li>" for _, k in SAMPLES)}</ol></details>
{C.caja("tip", "Same topic, different pattern", "<p>Texts 1 and 2 are both about the fire. Text 1 tells <strong>when</strong> things happened (chronological). Text 2 tells <strong>why</strong> it spread and what happened because of it (cause and effect). The pattern depends on the author's question, not on the topic.</p>")}
{P("Check", "Text 4 is organized as…", ["problem and solution", "chronological", "description"], 0, {1: "No dates or steps.", 2: "It names a problem and a fix."}, "<strong>Problem and solution</strong>: no child care at night → shared schedule.")}"""

    s3 = f"""<p>Long texts often mix patterns, but one is usually the main structure. On the GED you may be asked how a paragraph fits into the whole text, or why the author organized it a certain way.</p>
{C.tabla("Why authors choose a pattern", ["If the author wants to…", "they often use…"], [["tell a story or explain a process", "chronological order"], ["explain why something happened", "cause and effect"],
        ["help you choose between two options", "compare and contrast"], ["convince you to fix something", "problem and solution"], ["teach you about the parts of something", "description"]])}
{LN.puente('''<p>Los conectores en inglés y español se corresponden casi uno a uno: <em>as a result</em> = como resultado; <em>however</em> = sin embargo; <em>on the other hand</em> = por otro lado; <em>therefore</em> = por lo tanto. Si reconoce el conector, reconoce el patrón en los dos idiomas.</p>''')}
{P("Check", "An article titled “Should You Lease or Buy a Car?” will most likely use…", ["compare and contrast", "chronological order", "description"], 0, {1: "No events in order.", 2: "It compares two options."}, "<strong>Compare and contrast</strong>.")}"""

    sections = [("s1", "Five patterns", s1), ("s2", "Name the pattern", s2), ("s3", "Why authors choose a pattern", s3)]
    homework = [("Five paragraphs.", "Write a short paragraph about your job or your city in each of the five patterns."), ("Signal words.", "Find a news article. Circle the signal words. Which pattern is the main one?"),
                ("Predict.", "Read only the first paragraph of an article. Predict the pattern. Read the rest: were you right?"), ("Graphic organizers.", "Draw a timeline, a Venn diagram, and a cause → effect chain for three texts.")]
    quiz = [
        ("Which pattern uses <em>first, next, finally</em>?", ["chronological", "compare and contrast", "description"], 0, {1: "No.", 2: "No."}, "<strong>chronological</strong>."),
        ("Which pattern uses <em>as a result, therefore</em>?", ["cause and effect", "chronological", "description"], 0, {1: "No.", 2: "No."}, "<strong>cause and effect</strong>."),
        ("Which pattern uses <em>unlike, on the other hand</em>?", ["compare and contrast", "problem and solution", "chronological"], 0, {1: "No.", 2: "No."}, "<strong>compare and contrast</strong>."),
        ("A text that explains why prices went up uses…", ["cause and effect", "description", "chronological order"], 0, {1: "No.", 2: "It explains why."}, "<strong>cause and effect</strong>."),
        ("A recipe uses…", ["chronological order", "compare and contrast", "problem and solution"], 0, {1: "No.", 2: "No."}, "Steps in <strong>order</strong>."),
        ("<em>The roof leaks. To fix it, we need new shingles.</em> The pattern is…", ["problem and solution", "chronological", "description"], 0, {1: "No.", 2: "No."}, "<strong>problem and solution</strong>."),
        ("A text about the parts of a car engine uses…", ["description", "cause and effect", "compare and contrast"], 0, {1: "No.", 2: "No."}, "<strong>description</strong>."),
        ("Can two texts on the same topic use different patterns?", ["yes", "no"], 0, {}, "<strong>Yes</strong>: it depends on the author's purpose."),
        ("Signal words help you…", ["recognize the pattern", "spell words", "find the title"], 0, {1: "No.", 2: "No."}, "Recognize the <strong>pattern</strong>."),
        ("<em>Both cats and dogs make good pets, but dogs need more exercise.</em> The pattern is…", ["compare and contrast", "chronological", "problem and solution"], 0, {1: "No.", 2: "No."}, "<strong>compare and contrast</strong>."),
    ]
    rows_r = [("Patterns", "I know the five patterns and their signal words.", "I know some.", "Not yet (<a href=\"#s1\">review section 1</a>)."),
              ("Name the pattern", "I can name the pattern of a paragraph.", "Sometimes.", "Not yet (<a href=\"#s2\">review section 2</a>)."),
              ("Why", "I can explain why an author chose a pattern.", "Sometimes.", "Not yet (<a href=\"#s3\">review section 3</a>).")]
    closing = "<p>You can see how a text is built. Next lesson: <strong>why</strong> authors write, and from what point of view.</p>"
    glossary = [("Pattern of organization", "The way an author arranges ideas: time order, cause and effect, and so on."), ("Signal word", "A word that shows how ideas connect: first, because, however."),
                ("Chronological", "In time order.")]
    connection = "<p>Topic 5 is about how texts are built. Today: the five patterns authors use most.</p><p><strong>What you need:</strong> your notebook and colored pencils.</p>"
    estd = LN.standards(["R.5.1", "R.5.3", "R.5.4"])
    return C.pagina_leccion(N, LN.title(N), "Every text has a shape.", ["Reading", "Text structure"],
                            ["<strong>Recognize</strong> five patterns of organization.", "<strong>Use</strong> signal words to identify the pattern.", "<strong>Explain</strong> why an author chose a pattern."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("5-2", LN.title("5-2")), glossary, P)


def practice():
    names = [p[0] for p in PATTERNS]
    more = [("Water the plant. Then wait two days. After that, check the soil.", 0), ("The storm knocked down power lines, so thousands of homes lost power.", 1),
            ("Unlike the old phone, the new one has a long-lasting battery. Both have good cameras.", 2), ("Our street floods every spring. The city could add more drains.", 3),
            ("The kit includes a hammer, a level, and two screwdrivers. It also has a tape measure.", 4), ("In 1903, the Wright brothers flew. Twenty-four years later, Lindbergh crossed the Atlantic.", 0),
            ("Since gas prices rose, more people are riding the train.", 1), ("Both jobs pay $18 an hour. However, one is closer to home.", 2), ("Too many students miss the bus. A second bus at 7:45 would help.", 3)]
    b1 = K.labels([(f"<em>{t}</em>", k, f"<strong>{names[k]}</strong>.") for t, k in SAMPLES + more], names, "Look for the signal words.")
    sig = [("as a result", 1), ("on the other hand", 2), ("finally", 0), ("one solution", 3), ("for example", 4), ("therefore", 1), ("similarly", 2), ("next", 0), ("to solve this", 3), ("in addition", 4)]
    b2 = K.labels([(f"The signal words <strong>{w}</strong> usually show…", k, f"<strong>{names[k]}</strong>.") for w, k in sig], names)
    b3 = K.mc([("An author wants readers to choose between two health plans. Best pattern:", "compare and contrast", ["chronological", "description"], "Two options."),
               ("An author explains how to apply for a library card, step by step. Best pattern:", "chronological", ["cause and effect", "compare and contrast"], "Steps in order."),
               ("An author explains why bees are disappearing. Best pattern:", "cause and effect", ["description", "chronological"], "Why."),
               ("An author wants the city to fix a dangerous corner. Best pattern:", "problem and solution", ["description", "compare and contrast"], "A problem and a fix."),
               ("An author describes the parts of the human heart. Best pattern:", "description", ["problem and solution", "compare and contrast"], "Parts of a topic.")], "What does the author want to do?")
    return K.practice(N, [("name", "Name the pattern", "Read the short text.", "om", b1), ("signals", "Signal words", "Which pattern do they show?", "om", b2),
                          ("choose", "Choose the best pattern", "Think about the purpose.", "om", b3)])


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
