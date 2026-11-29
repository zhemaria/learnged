# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 3 · Lesson 8.3 · Level 3 final check.
The practice page is the Level 3 final check: 32 questions (4 per topic) drawn at random on every try from the quizzes of all the lessons
(collected by running their builders; questions that depend on a story, an article, a poem, or a model in their lesson are left out by MALO).
Run this builder again whenever a quiz changes. GED facts: GED Testing Service, ged.com, consulted November 2026.
Use: python3 tools/build_rla3_8_3.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
import rla34 as K

LN.level(3)
N = "8-3"
MALO = ["Daniel", "The Interview", "Rosa", "memo", "Aisle", "the article", "the letter", "the report", "the story", "the poem", "Dunbar", "Dickinson", "Hughes", "“Fog,”", "the model",
        "library argument", "bus paragraph", "logbook", "pot ", "Day 0", "procedure", "flowchart", "passage", "Marcus", "K.", "the text", "sentence (", "section", "Source", "the plan",
        "paragraph", "this lesson", "the lesson", "garden", "heat island", "older adults", "training", "Monday", "Second Shift", "mask", "<em>guile</em>", "steps does", "ironed tie", "the pots", "the experiment", "the height"]


def lesson():
    P = C.Practicas()
    topics = "".join(f'<li><strong>Topic {k}</strong> · {v} (<a href="lesson-{k}-1.html">start</a>)</li>' for k, v in LN.LEVELS[3][1].items() if k < 8)
    s1 = f"""<p>Congratulations: you have reached the end of Level 3. Look at everything you have learned:</p>
<ol>{topics}</ol>
<p>You can now build and fix sentences like a GED editor, read academic words, find inferences and evidence, see how texts are organized and why, read literature more deeply, take arguments apart, and write texts of several paragraphs.</p>
{C.caja("tip", "Celebrate", "<p>Level 3 is the level of <strong>analysis</strong>. You don't just read anymore: you ask why, how, and how do I know. That is exactly what the GED asks.</p>")}"""

    s2 = f"""<p>The <strong>final check</strong> is on the practice page of this lesson: <strong>32 questions</strong>, 4 from each topic, chosen at random from the quizzes of all the lessons. They change every time.</p>
<ul><li><strong>No time limit.</strong> Read each question twice.</li><li>Answer all the questions, then press <strong>Check</strong>. You will see your score for each topic.</li>
<li>For every wrong answer you get a <strong>link to the lesson</strong> to review.</li><li>The goal is <strong>80%</strong> (26 of 32).</li></ul>
<p><a class="btn" href="practice-8-3.html">Go to the Level 3 final check ›</a></p>
{P("Check", "What is the goal on the final check?", ["80% (26 of 32)", "100%, or you fail", "50%"], 0, {1: "No one fails: you review and try again.", 2: "The goal is higher."}, "<strong>80%</strong>.")}"""

    s3 = f"""<p>Level 4 is the last level. It prepares you directly for the test:</p>
{C.tabla("What Level 4 adds", ["Topic", "What you will do"], [["Editing like the GED", "modifiers, parallel structure, subordination, wordiness, formal usage"],
        ["Complex texts", "science, history, the workplace, and America's founding documents"], ["Literature", "short stories, longer fiction, and drama"],
        ["Paired passages", "two texts, two views, and text with data"], ["The extended response", "the 45-minute essay, step by step, with the official traits"], ["Test day", "item types, timing, and a final check"]])}
{LN.puente('''<p>Recuerde que el GED también se puede presentar <strong>en español</strong>. Si alguna parte del inglés le resulta muy difícil, el camino en español de LearnGED tiene los cuatro niveles: <a href="/es/artes-del-lenguaje/">Artes del lenguaje en español</a>.</p>''')}"""

    sections = [("s1", "What you learned", s1), ("s2", "How the final check works", s2), ("s3", "What comes next: Level 4", s3)]
    homework = [("Take the final check.", "Do it on the practice page. Write your score for each topic."), ("Review.", "Open the lessons on your review list and do their practice pages again."),
                ("Take it again.", "In a few days, take the final check again."), ("Keep writing.", "Write one paragraph a day about something you read.")]
    quiz = [
        ("How many questions does the final check have?", ["32", "10", "100"], 0, {1: "That is a lesson quiz.", 2: "Fewer."}, "<strong>32</strong>, 4 per topic."),
        ("If you miss a question, you get…", ["a link to the lesson to review", "nothing", "a lower grade forever"], 0, {1: "You get help.", 2: "You can take it again."}, "A <strong>link to the lesson</strong>."),
        ("What is the goal?", ["80%", "100%", "50%"], 0, {1: "No.", 2: "Higher."}, "<strong>80%</strong>."),
        ("Level 4 includes…", ["the extended response", "the alphabet", "short vowels"], 0, {1: "That was Level 1.", 2: "That was Level 1."}, "The <strong>extended response</strong>."),
    ]
    rows_r = [("Final check", "I took it and got 80% or more.", "I took it and got less than 80%.", "I haven't taken it yet (<a href=\"practice-8-3.html\">take it now</a>)."),
              ("Review", "I reviewed the lessons on my list.", "Some of them.", "Not yet."), ("Writing", "I write something every day.", "A few times a week.", "Not yet.")]
    closing = '<p>This is the end of Level 3. Your next step is <a href="../level-4/">Level 4</a>, the last one before the GED test.</p>'
    glossary = [("Final check", "A test of the whole level, to see what you know and what to review."), ("Analysis", "Looking closely at how and why a text works.")]
    connection = "<p>This is the last lesson of Level 3. Look back, then take the final check.</p><p><strong>What you need:</strong> about one hour and your notebook.</p>"
    estd = LN.standards(["R.8.2", "L.2.2"], base=["W.2"])
    return C.pagina_leccion(N, LN.title(N), "Look back, check what you know, and look ahead.", ["Review", "Final check"],
                            ["<strong>Review</strong> the eight topics of Level 3.", "<strong>Take</strong> the Level 3 final check.", "<strong>Plan</strong> your next step: Level 4."],
                            estd, connection, sections, homework, quiz, rows_r, closing,
                            (None, 'Next: <a href="practice-8-3.html">Level 3 final check</a> · Then: <a href="../level-4/">Level 4</a>. <a href="./">All Level 3 lessons</a>'), glossary, P)


def practice():
    B = K.final_bank(3, MALO)
    return K.final_practice(3, B, "You are ready for <a href='../level-4/'>Level 4</a>.")


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
