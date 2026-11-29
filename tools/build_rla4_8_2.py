# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 4 · Lesson 8.2 · Pacing yourself on test day.
GED facts: GED Testing Service, ged.com (RLA: 150 minutes in three sections, a 10-minute break, about 45 minutes for the extended response;
scores 100–200, 145 to pass, 165–174 College Ready, 175–200 College Ready + Credit), consulted November 2026.
Use: python3 tools/build_rla4_8_2.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
import rla34 as K
import er_en as E

LN.level(4)
N = "8-2"


def lesson():
    P = C.Practicas()
    s1 = f"""<p>The RLA test lasts <strong>150 minutes</strong> in three sections, with a <strong>10-minute break</strong>. The extended response takes about <strong>45 minutes</strong>; the rest of the time is for reading and editing questions.</p>
{C.tabla("The RLA test at a glance", ["", ""], [["Total time", "150 minutes, in three sections"], ["Break", "10 minutes"], ["Extended response", "about 45 minutes"], ["Score scale", "100 to 200"],
        ["Passing score", "145"], ["College Ready", "165 to 174"], ["College Ready + Credit", "175 to 200 (may earn college credit)"]])}
<p class="nota-fina">Source: GED Testing Service, ged.com, consulted November 2026. Check ged.com before you test: details can change.</p>
{P("Check", "What score passes each GED test?", ["145", "100", "200"], 0, {1: "That is the lowest score.", 2: "That is the highest."}, "<strong>145</strong>.")}"""

    s2 = f"""<p><strong>Pacing</strong> means using your time so you finish every question. A simple rule for the reading and editing questions: about <strong>1 to 1½ minutes per question</strong>, more for long passages, less for short editing items. Check the clock on the screen at regular points, not after every question.</p>
{C.tabla("A pacing plan", ["When", "What to do"], [["Start of each section", "Note the time and the number of questions."], ["Halfway through the time", "You should be about halfway through the questions. If not, speed up and flag hard items."],
        ["Last 5 minutes of a section", "Answer every flagged or blank question, even with a guess."], ["Extended response", "10 minutes plan · 30 write · 5 revise."]])}
{C.caja("tip", "Long passages", "<p>Don't try to memorize a long passage. Skim it once for the main idea (one or two minutes), then go back to the parts each question asks about.</p>")}
{P("Check", "Halfway through the time, you are only a third of the way through the questions. What should you do?", ["Speed up and flag the hardest items.", "Stop and start the section again.", "Spend more time on each question."], 0,
   {1: "You can't.", 2: "The opposite."}, "Speed up and <strong>flag</strong>.")}"""

    s3 = f"""<p>Test day is also about your body and your mind:</p>
<ul><li><strong>The night before:</strong> sleep; don't study late. Prepare your ID and know how to get to the testing center (or test your computer if you test online at home).</li><li><strong>The morning:</strong> eat breakfast; arrive early.</li>
<li><strong>During the test:</strong> if you feel stuck or nervous, breathe slowly three times and go on to the next question.</li><li><strong>At the break:</strong> drink water, stretch, and don't think about the questions you already answered.</li></ul>
{LN.puente('''<p>Recuerde: usted puede presentar el GED en inglés o en español, y puede elegir el idioma de cada materia. Si el inglés todavía le cuesta en una materia, puede presentar esa en español y las demás en inglés. Infórmese en ged.com.</p>''')}
<p>Now practice the extended response once more, with the timer and a new prompt from Lesson 6.3 (the four-day school week), or with the library texts from Topic 7.</p>
<details class="transc"><summary>Show the library texts and the prompt</summary>{E.texts_html()}</details>
{E.TIMER}
{P("Check", "What should you do the night before the test?", ["Sleep well and prepare your ID.", "Study all night.", "Nothing at all."], 0, {1: "Tired minds make mistakes.", 2: "Prepare."}, "Rest and prepare.")}"""

    sections = [("s1", "The RLA test at a glance", s1), ("s2", "A pacing plan", s2), ("s3", "Test day", s3)]
    homework = [("Timed practice.", "Do a practice page with a timer: one minute per question."), ("Full essay.", "Write a full extended response in 45 minutes with the timer."),
                ("Plan your day.", "Write your test-day plan: what you'll bring, when you'll leave, what you'll eat."), ("GED Ready.", "Consider taking the official practice test (GED Ready®) from ged.com: it predicts whether you are likely to pass.")]
    quiz = [
        ("How long is the RLA test?", ["150 minutes", "45 minutes", "90 minutes"], 0, {1: "That is the essay.", 2: "No."}, "<strong>150 minutes</strong>."),
        ("How long is the break?", ["10 minutes", "1 hour", "no break"], 0, {1: "No.", 2: "No."}, "<strong>10 minutes</strong>."),
        ("What score is College Ready?", ["165 to 174", "145", "100"], 0, {1: "Passing.", 2: "Lowest."}, "<strong>165–174</strong>."),
        ("A good pace for reading and editing questions is about…", ["1 to 1½ minutes per question", "10 minutes per question", "10 seconds per question"], 0, {1: "Too slow.", 2: "Too fast."}, "1 to 1½ minutes."),
        ("Halfway through the time, you should be…", ["about halfway through the questions", "finished", "on the first question"], 0, {1: "No.", 2: "No."}, "Halfway."),
        ("In the last 5 minutes of a section, you should…", ["answer every blank question, even with a guess", "start reviewing the first question slowly"], 0, {}, "No blanks."),
        ("For a long passage, first…", ["skim it for the main idea", "memorize it"], 0, {}, "Skim."),
        ("If you feel nervous during the test…", ["breathe slowly and go on", "leave the test"], 0, {}, "Breathe."),
        ("The extended response plan is…", ["10 plan, 30 write, 5 revise", "45 write, 0 plan"], 0, {}, "10 + 30 + 5."),
        ("Can you take the GED in Spanish?", ["Yes", "No"], 0, {}, "<strong>Yes</strong>, by subject."),
    ]
    rows_r = [("The test", "I know the time, the break, and the scores.", "Some of it.", "Not yet (<a href=\"#s1\">review section 1</a>)."),
              ("Pacing", "I have a pacing plan and I practiced it.", "I have a plan.", "Not yet (<a href=\"#s2\">review section 2</a>)."),
              ("Test day", "I have a test-day plan.", "Partly.", "Not yet (<a href=\"#s3\">review section 3</a>).")]
    closing = "<p>Next: the <strong>Level 4 final check</strong>, the last step of the language arts course.</p>"
    glossary = [("Pacing", "Using your time so you finish every question."), ("Skim", "To read quickly for the main idea."), ("GED Ready®", "The official GED practice test.")]
    connection = "<p>You know the item types. Today: how to manage your time and yourself on test day.</p><p><strong>What you need:</strong> a clock or the timer on this page.</p>"
    estd = LN.standards(["W.2", "R.2.1"])
    return C.pagina_leccion(N, LN.title(N), "Use every minute well.", ["Test skills"],
                            ["<strong>Know</strong> the format and scoring of the RLA test.", "<strong>Use</strong> a pacing plan.", "<strong>Prepare</strong> for test day."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("8-3", LN.title("8-3")), glossary, P)


def practice():
    b1 = K.mc([("The test has 150 minutes. The essay takes 45. About how many minutes are left for the other questions (with no break)?", "105", ["45", "195"], "150 − 45 = 105."),
               ("A section has 30 minutes and 24 questions. About how long per question?", "about 1¼ minutes", ["about 5 minutes", "about 10 seconds"], "30 ÷ 24 = 1.25."),
               ("You have 20 minutes and 20 questions left. Your pace should be…", "about 1 minute per question", ["about 3 minutes per question", "no time limit"], "20 ÷ 20."),
               ("Your score is 168. That is…", "College Ready", ["not passing", "College Ready + Credit"], "165–174."),
               ("Your score is 150. That is…", "passing", ["not passing", "College Ready + Credit"], "145 or more passes.")], "Use the facts in the lesson.")
    b2 = K.mc([("At the halfway point you are ahead of schedule. You should…", "keep your pace and check your flagged items later", ["rush even faster through the rest of the section", "stop answering and wait for the time to end"], "Steady."),
               ("A long passage has six questions. Best first step:", "skim it for the main idea", ["memorize every sentence", "skip it"], "Skim first."),
               ("You don't know a word in a question. You should…", "use context clues and roots", ["leave the question blank", "stop the test"], "Level 2 and 3 skills."),
               ("With 5 minutes left in the essay, you have no conclusion. You should…", "write a short conclusion that restates your verdict", ["start a new essay from the beginning", "leave it as is and close the test"], "Finish the structure.")], "Decide like a test taker.")
    return K.practice(N, [("time", "Time and scores", "Do the math.", "om", b1), ("decide", "Decisions on test day", "Pacing.", "om", b2)],
                      "Two activities · the exercises change every time · two tries on each one")


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
