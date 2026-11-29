# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 4 · Lesson 8.3 · Level 4 final check and your next step.
The practice page is the Level 4 final check: 32 questions (4 per topic) drawn at random on every try from the quizzes of all the lessons
(collected by running their builders; questions that depend on a text in their lesson are left out by MALO). Run it again whenever a quiz changes.
GED facts: GED Testing Service, ged.com, consulted November 2026.
Use: python3 tools/build_rla4_8_3.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
import rla34 as K

LN.level(4)
N = "8-3"
MALO = ["Mrs. Mallard", "Josephine", "Brently", "Buck", "Rosa", "Danny", "Trifles", "the man's", "the man ", "the dog", "London", "Passage 1", "Passage 2", "Text 1", "Text 2", "Sample",
        "Howard", "Cole", "the graph", "the article", "the text", "the letter", "the policy", "Argument 1", "Argument 2", "the recycling", "the model", "paragraph", "this lesson",
        "Great Migration", "the Defender", "antagonist of", "mainly uses", "Who survives", "puts out", "the old-timer", "the four-day", "Trait 1 because", "main problem", "transitions include",
        "Brookfield", "story", "green roof", "the study", "riders", "Seneca Falls changed", "Four score", "Gettysburg Address was", "What season", "Where does she go", "Who walks", "live for herself", "doctors say", "ending ironic", "The man", "grew every", "Which text answers"]


def lesson():
    P = C.Practicas()
    topics = "".join(f'<li><strong>Topic {k}</strong> · {v} (<a href="lesson-{k}-1.html">start</a>)</li>' for k, v in LN.LEVELS[4][1].items() if k < 8)
    s1 = f"""<p>Congratulations: this is the last lesson of the English language arts course. In Level 4 you studied:</p>
<ol>{topics}</ol>
<p>You can now edit like a GED reader, read complex texts from science, history, the workplace, and literature, read the nation's founding documents, compare two passages, and write an extended response that analyzes two arguments.</p>
{C.caja("tip", "Look how far you've come", "<p>Level 1 started with the alphabet. Level 4 ends with the Gettysburg Address and a 45-minute essay. That is the work of many months. Be proud of it.</p>")}"""

    s2 = f"""<p>The <strong>final check</strong> is on the practice page: <strong>32 questions</strong>, 4 from each topic, drawn at random from the quizzes of all the lessons.</p>
<ul><li>No time limit, but try to keep a GED pace: about 1 minute per question.</li><li>Answer all the questions, then press <strong>Check</strong>.</li><li>For each wrong answer you get a link to the lesson to review.</li><li>The goal is <strong>80%</strong> (26 of 32).</li></ul>
<p><a class="btn" href="practice-8-3.html">Go to the Level 4 final check ›</a></p>
<p>The final check does not include an essay. To practice the extended response, write one more with the timer in <a href="lesson-7-2.html#s3">Lesson 7.2</a> and score it in <a href="lesson-7-3.html#s3">Lesson 7.3</a>.</p>
{P("Check", "What is the goal on the final check?", ["80% (26 of 32)", "100%", "50%"], 0, {1: "No one needs a perfect score.", 2: "Higher."}, "<strong>80%</strong>.")}"""

    s3 = f"""<p>When you reach 80% on the final check and feel ready on the extended response, you are close to test day.</p>
<ol><li><strong>Take an official practice test</strong> (GED Ready®, on ged.com). It tells you if you are likely to pass.</li><li><strong>Create your account</strong> on ged.com and schedule the RLA test, at a testing center or, where allowed, online.</li>
<li><strong>Review</strong> the lessons on your final-check list in the weeks before the test.</li><li><strong>Keep reading</strong> in English every day: news, stories, instructions.</li></ol>
{C.caja("ojo", "The other subjects", "<p>The GED has four tests: Reasoning Through Language Arts, Mathematical Reasoning, Science, and Social Studies. What you learned here (evidence, arguments, reading graphs) helps on all of them. LearnGED has courses for the other subjects too: go back to the <a href=\"/\">home page</a>.</p>")}
{LN.puente('''<p>¡Felicidades! Si en algún momento quiere repasar un tema en español, el camino en español de Artes del lenguaje tiene los cuatro niveles: <a href="/es/artes-del-lenguaje/">Artes del lenguaje en español</a>. Y recuerde que puede presentar cada materia del GED en el idioma que prefiera.</p>''')}"""

    sections = [("s1", "What you learned in Level 4", s1), ("s2", "How the final check works", s2), ("s3", "Your next step: the GED test", s3)]
    homework = [("Final check.", "Take the final check and write your score for each topic."), ("Review.", "Review the lessons on your list and take the check again."),
                ("One more essay.", "Write one more extended response with the timer and score it."), ("Schedule.", "When you are ready, create your account on ged.com and schedule the test.")]
    quiz = [
        ("How many tests does the GED have?", ["four", "two", "eight"], 0, {1: "No.", 2: "No."}, "<strong>four</strong>."),
        ("What is the goal on the final check?", ["80%", "50%", "100%"], 0, {1: "Higher.", 2: "No."}, "<strong>80%</strong>."),
        ("What does GED Ready® do?", ["predicts whether you are likely to pass", "replaces the GED test"], 0, {}, "An official practice test."),
        ("Where do you schedule the GED test?", ["on ged.com", "at any bank"], 0, {}, "<strong>ged.com</strong>."),
    ]
    rows_r = [("Final check", "I took it and got 80% or more.", "Less than 80%.", "Not yet (<a href=\"practice-8-3.html\">take it now</a>)."),
              ("Extended response", "I wrote and scored at least two responses.", "One.", "Not yet."), ("Plan", "I know my next steps toward the test.", "Partly.", "Not yet.")]
    closing = "<p>This is the end of the English language arts course. Thank you for your work, and good luck on the GED!</p>"
    glossary = [("GED Ready®", "The official practice test from GED Testing Service."), ("Final check", "A test of the whole level, with links to review.")]
    connection = "<p>This is the last lesson of the course. Look back, take the final check, and plan your test.</p><p><strong>What you need:</strong> about one hour.</p>"
    estd = LN.standards(["R.8.3", "L.1.6"], base=["W.2"])
    return C.pagina_leccion(N, LN.title(N), "The last step before the test.", ["Review", "Final check"],
                            ["<strong>Review</strong> the eight topics of Level 4.", "<strong>Take</strong> the Level 4 final check.", "<strong>Plan</strong> your path to the GED test."],
                            estd, connection, sections, homework, quiz, rows_r, closing,
                            (None, 'Next: <a href="practice-8-3.html">Level 4 final check</a> · <a href="./">All Level 4 lessons</a> · <a href="/">LearnGED home</a>'), glossary, P)


def practice():
    B = K.final_bank(4, MALO)
    return K.final_practice(4, B, "You have completed the language arts course. You are ready for GED Ready® and the test.")


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
