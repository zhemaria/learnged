# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 4 · Lesson 8.1 · GED item types and strategies.
GED facts: GED Testing Service, ged.com (item types of the RLA test), consulted November 2026. Practice items are written for this lesson.
Use: python3 tools/build_rla4_8_1.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
import rla34 as K

LN.level(4)
N = "8-1"

PASSAGE = ["(1) The city's new recycling program begins on March 1. (2) Every household will receive a blue cart for paper, cans, and plastic bottles. (3) Glass ___ be placed in the blue cart, because broken glass injures workers at the sorting center. (4) Carts should be at the curb by 7 a.m. on your collection day."]


def lesson():
    P = C.Practicas()
    s1 = f"""<p>The GED is taken on a computer. On the RLA test you will mostly see four kinds of items:</p>
{C.tabla("RLA item types", ["Item type", "What you do", "Strategy"], [["<strong>Multiple choice</strong>", "choose one of four answers", "read the question first; eliminate wrong answers; watch absolute words (always, never)"],
        ["<strong>Drop-down</strong>", "choose the correct word or phrase from a menu inside a sentence (editing)", "read the whole sentence with each option; listen for what sounds correct and formal"],
        ["<strong>Drag-and-drop</strong>", "move words or sentences into boxes or into order", "sort the ones you are sure of first"], ["<strong>Extended response</strong>", "type a response in about 45 minutes", "plan, write, revise (Topic 7)"]])}
<p class="nota-fina">Source: GED Testing Service, ged.com, consulted November 2026.</p>
{P("Check", "In a drop-down item, what should you do?", ["Read the whole sentence with each option.", "Choose the longest option.", "Choose the first option."], 0, {1: "Length is not a clue.", 2: "No."}, "Try each option in the sentence.")}"""

    s2 = f"""<p>Try one item of each kind. This is a drop-down item based on a notice:</p>
{K.text(PASSAGE, "Notice written for this lesson.")}
{P("Drop-down", "Choose the word for the blank in sentence 3.", ["should not", "should", "can always"], 0, {1: "The reason says glass injures workers.", 2: "The opposite."}, "<em>Glass <strong>should not</strong> be placed in the blue cart, because…</em>")}
<p>Multiple choice items often ask about the <strong>purpose</strong> or the <strong>main idea</strong>:</p>
{P("Multiple choice", "What is the main purpose of the notice?", ["to explain how the new recycling program works", "to persuade people to buy blue carts", "to tell a story about a worker"], 0,
   {1: "Carts are given out.", 2: "No story."}, "To <strong>inform</strong>.")}
{C.caja("tip", "Process of elimination", "<p>Even if you don't know the answer, you can usually eliminate one or two choices. Cross out (in your mind or on the erasable board) answers that are off-topic, too extreme, or not in the text. Then choose among the rest. <strong>Never leave a question blank</strong>: there is no penalty for guessing.</p>")}"""

    s3 = f"""<p>Some strategies work for every item:</p>
<ol><li><strong>Read the question first</strong>, then the passage, so you know what to look for.</li><li><strong>Go back to the text.</strong> The answer is in the text, not in your memory or opinion.</li>
<li><strong>Watch the key words</strong> in the question: <em>main, best, most likely, NOT, EXCEPT</em>.</li><li><strong>Flag and move on.</strong> If a question takes too long, mark it for review and come back.</li><li><strong>Check every part</strong> of drag-and-drop and multi-blank items before you move on.</li></ol>
{LN.puente('''<p>Palabras de las instrucciones: <em>select</em> (seleccione), <em>drag</em> (arrastre), <em>drop</em> (suelte), <em>flag for review</em> (marcar para revisar), <em>next</em> (siguiente), <em>previous</em> (anterior), <em>which of the following</em> (cuál de las siguientes). Las preguntas con <em>NOT</em> o <em>EXCEPT</em> piden la opción que <strong>no</strong> cumple: léalas dos veces.</p>''')}
{P("Check", "A question says: <em>All of the following are in the notice EXCEPT…</em> What do you look for?", ["the one choice that is NOT in the notice", "the choice that is in the notice", "the longest choice"], 0, {1: "That is the opposite.", 2: "No."}, "<strong>EXCEPT</strong> = the one that is not.")}"""

    sections = [("s1", "The four item types", s1), ("s2", "Try each type", s2), ("s3", "Strategies for every item", s3)]
    homework = [("Practice online.", "On ged.com you can see sample questions of each type. Try them."), ("Eliminate.", "In your next quiz, write which answers you eliminated and why."),
                ("Key words.", "Make a list of key question words (main, best, NOT, EXCEPT) and what each one asks."), ("Review.", "Redo the practice pages of the lessons where you scored lowest.")]
    quiz = [
        ("A drop-down item asks you to…", ["choose a word or phrase from a menu inside a sentence", "type an essay", "draw a picture"], 0, {1: "That is the extended response.", 2: "No."}, "Choose from a menu."),
        ("A drag-and-drop item asks you to…", ["move words or sentences into boxes or order", "choose one of four answers"], 0, {}, "Move items."),
        ("Is there a penalty for guessing on the GED?", ["No", "Yes"], 0, {}, "Never leave a question blank."),
        ("Process of elimination means…", ["crossing out answers you know are wrong", "skipping hard questions forever"], 0, {}, "Eliminate wrong answers."),
        ("A question with EXCEPT asks for…", ["the one choice that does not fit", "the best example"], 0, {}, "The one that doesn't fit."),
        ("Before reading the passage, you should…", ["read the question", "write your essay", "close the test"], 0, {1: "No.", 2: "No."}, "Read the question first."),
        ("If a question takes too long, you should…", ["flag it and come back", "stop the test", "guess without reading"], 0, {1: "No.", 2: "Read first."}, "Flag and move on."),
        ("The answer to a reading question comes from…", ["the text", "your opinion"], 0, {}, "The <strong>text</strong>."),
        ("Absolute words like <em>always</em> and <em>never</em> in answers are…", ["often wrong", "always right"], 0, {}, "Often too extreme."),
        ("In the recycling notice, glass should…", ["not go in the blue cart", "go in the blue cart"], 0, {}, "It injures workers."),
    ]
    rows_r = [("Item types", "I know the four RLA item types.", "Some.", "Not yet (<a href=\"#s1\">review section 1</a>)."),
              ("Elimination", "I eliminate wrong answers before choosing.", "Sometimes.", "Not yet (<a href=\"#s2\">review section 2</a>)."),
              ("Strategies", "I read the question first and watch key words.", "Sometimes.", "Not yet (<a href=\"#s3\">review section 3</a>).")]
    closing = "<p>Next: <strong>pacing</strong>. How to use the 150 minutes of the RLA test well.</p>"
    glossary = [("Drop-down item", "A menu of choices inside a sentence."), ("Drag-and-drop item", "An item where you move words or sentences into place."), ("Flag for review", "Mark a question to come back to it.")]
    connection = "<p>Topic 8 prepares you for test day. Today: the kinds of items on the RLA test and how to handle each one.</p><p><strong>What you need:</strong> your notebook.</p>"
    estd = LN.standards(["R.2.1", "L.1.1", "R.6.1"])
    return C.pagina_leccion(N, LN.title(N), "Know the format before test day.", ["Test skills"],
                            ["<strong>Recognize</strong> the four RLA item types.", "<strong>Use</strong> process of elimination.", "<strong>Apply</strong> strategies that work for every item."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("8-2", LN.title("8-2")), glossary, P)


def practice():
    b1 = [K.gaps(["Applicants ", ("must", ["must to", "musts"]), " submit the form by Friday."], "Modal + base verb: <em>must submit</em>."),
          K.gaps(["The manager, along with her two assistants, ", ("is", ["are", "were being"]), " attending the meeting."], "Subject: <em>the manager</em>."),
          K.gaps(["The clinic is open late on Thursdays", ("; however,", [", however", " however"]), " it closes early on Fridays."], "Semicolon + comma."),
          K.gaps(["Neither the buses nor the train ", ("was", ["were", "be"]), " on time this morning."], "Closer subject: <em>the train</em>."),
          K.gaps([("Having finished the report, Ana", ["Having finished the report, the computer", "Having finished the report, it"]), " went home."], "Dangling modifier."),
          K.gaps(["The class teaches reading, writing, and ", ("speaking", ["to speak", "how you speak"]), "."], "Parallel structure.")]
    b2 = [K.order("Steps for a reading question", "Put the steps in order.", ["Read the question.", "Read the passage, looking for what the question asks.", "Eliminate the answers that are clearly wrong.", "Go back to the text to check the remaining answers.", "Choose the best answer."]),
          K.order("Steps for the extended response", "Put the steps in order.", ["Read the prompt.", "Read and mark both texts.", "Decide which position is better supported.", "Plan five paragraphs.", "Write.", "Revise."])]
    b3 = K.mc([("A question asks for the <strong>main</strong> idea. Choice A is a detail from paragraph 2. You should…", "eliminate A", ["choose A", "skip the question"], "A detail is not the main idea."),
               ("A choice says the author <strong>always</strong> opposes new taxes, but the text discusses one tax. You should…", "be suspicious: it is probably too extreme", ["choose it, because strong words are usually right", "ignore the word always and read the rest"], "Absolute words."),
               ("You are stuck on a question after two minutes. You should…", "flag it and move on", ["stay until you know it", "leave it blank forever"], "Flag and return."),
               ("You have one minute left and three unanswered questions. You should…", "guess on all three", ["leave them blank", "start the essay"], "No penalty for guessing."),
               ("A question says <em>Which of the following is NOT a reason the author gives?</em> You should look for…", "the choice the author does not give", ["the author's main reason", "the longest choice"], "NOT.")], "Strategies.")
    return K.practice(N, [("dropdown", "Drop-down editing", "Like the GED.", "gaps", b1), ("steps", "Put the steps in order", "Drag-and-drop style.", "order", b2),
                          ("strategy", "Strategies", "What should you do?", "om", b3)])


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
