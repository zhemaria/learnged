# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 3 · Lesson 5.2 · Author's purpose and point of view.
All texts are written for this lesson.
Use: python3 tools/build_rla3_5_2.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
import rla34 as K

LN.level(3)
N = "5-2"

TWO = [("Letter from a parent", "Our children deserve a safe walk to school. Every morning, I watch kids dodge cars at the corner of Grand and Pulaski, where there is no crosswalk and no crossing guard. "
        "Last month, a fourth grader was nearly hit. How many close calls will it take? I urge the city council to install a traffic light before someone gets hurt."),
       ("City traffic report", "The intersection of Grand Avenue and Pulaski Road had 14 reported crashes last year, compared with 9 the year before. "
        "About 1,200 pedestrians cross there each weekday, many of them between 7:30 and 8:30 a.m. A traffic light would cost an estimated $250,000 to install.")]


def lesson():
    P = C.Practicas()
    s1 = f"""<p>Every author writes for a <strong>purpose</strong>, a reason. The three main purposes are easy to remember:</p>
{C.tabla("Three main purposes", ["Purpose", "The author wants to…", "Examples"], [["<strong>Inform</strong> (or explain)", "give facts, teach, explain how or why", "news report, textbook, instructions, report"],
        ["<strong>Persuade</strong>", "convince you to believe or do something", "letter to the editor, ad, speech, review"], ["<strong>Entertain</strong>", "tell a story, make you feel, make you laugh", "short story, novel, poem, play"]])}
{C.caja("tip", "Look at the verbs", "<p>Authors who persuade use words like <em>should, must, need to, urge, I believe</em>. Authors who inform use numbers, dates, and neutral words. Authors who entertain use characters, dialogue, and description.</p>")}
{P("Check", "A pamphlet that tells you how to fill out a tax form has the purpose to…", ["inform", "persuade", "entertain"], 0, {1: "It doesn't try to convince you.", 2: "No story."}, "<strong>inform</strong>: it explains how.")}"""

    t = "".join(f'<div class="texto-lectura"><p><strong>{a}</strong></p><p>{b}</p></div>' for a, b in TWO)
    s2 = f"""<p>The <strong>point of view</strong> of an author is his or her position or attitude on the topic. Two authors can write about the same topic with different purposes and points of view. Read these two texts about the same corner:</p>
{t}
<p class="nota-fina">Both texts are written for this lesson; the numbers are invented.</p>
{C.tabla("Comparing the two texts", ["", "Letter", "Report"], [["Purpose", "persuade", "inform"], ["Point of view", "The city must act now; it is dangerous.", "None stated: only facts."],
        ["Words", "<em>deserve, dodge, nearly hit, I urge, before someone gets hurt</em>", "<em>14 reported crashes, about 1,200, an estimated $250,000</em>"], ["What it includes", "a story about a fourth grader", "crash numbers and the cost"]])}
{P("Check", "Which detail is in the report but <strong>not</strong> in the letter?", ["the cost of a traffic light", "a child who was nearly hit", "the name of the corner"], 0,
   {1: "That is only in the letter.", 2: "Both name the corner."}, "The <strong>cost</strong>: an author who persuades may leave out facts that don't help the argument.")}"""

    s3 = f"""<p>Sometimes the purpose is not stated. You have to <strong>infer</strong> it from the details the author chose and the ones the author left out. On the GED, questions ask: <em>“The author includes the story of the fourth grader most likely to…”</em></p>
{C.caja("ojo", "Purpose of a detail", "<p>Ask: why did the author put this here? The fourth grader's story is there to make readers <strong>feel</strong> the danger, so they will support the traffic light. The crash numbers in the report are there to <strong>inform</strong> decision makers.</p>")}
{LN.puente('''<p>En inglés, la carta de opinión se llama <em>letter to the editor</em> o <em>op-ed</em>, y el texto informativo, <em>report</em>. En el GED se usan mucho los verbos <em>to inform, to persuade, to entertain, to explain, to describe, to argue</em>: apréndalos, porque aparecen en las opciones de respuesta.</p>''')}
{P("Check", "Why does the parent ask “How many close calls will it take?”", ["to make readers feel that action is overdue", "to get a number from the city", "to entertain readers"], 0,
   {1: "It doesn't really expect a number.", 2: "It is serious."}, "It is a question to <strong>persuade</strong>: action is overdue.")}"""

    sections = [("s1", "Inform, persuade, entertain", s1), ("s2", "Two texts, two points of view", s2), ("s3", "The purpose of a detail", s3)]
    homework = [("Your mail.", "Look at three pieces of mail or email. What is the purpose of each one?"), ("Two versions.", "Write about something in your neighborhood twice: once to inform, once to persuade."),
                ("Left out.", "Find an ad. What facts might the company have left out?"), ("Questions.", "Find a question in an article that doesn't expect an answer. Why did the author use it?")]
    quiz = [
        ("The three main purposes are…", ["inform, persuade, entertain", "read, write, speak", "start, middle, end"], 0, {1: "No.", 2: "No."}, "<strong>Inform, persuade, entertain.</strong>"),
        ("A short story's main purpose is usually to…", ["entertain", "persuade", "inform"], 0, {1: "Not usually.", 2: "Not usually."}, "<strong>entertain</strong>."),
        ("An ad's main purpose is to…", ["persuade", "inform", "entertain"], 0, {1: "It informs to sell.", 2: "It may be funny, but it wants you to buy."}, "<strong>persuade</strong>."),
        ("Which words show a persuasive purpose?", ["should, must, I urge", "in 1990, 14 crashes", "once upon a time"], 0, {1: "Facts.", 2: "A story."}, "<strong>should, must, I urge</strong>."),
        ("Point of view is…", ["the author's position on the topic", "the number of pages", "the title"], 0, {1: "No.", 2: "No."}, "The author's <strong>position</strong>."),
        ("What is the letter's purpose?", ["to persuade the city to install a light", "to report crash numbers", "to tell a funny story"], 0, {1: "That is the report.", 2: "No."}, "To <strong>persuade</strong>."),
        ("What is the report's purpose?", ["to inform", "to persuade", "to entertain"], 0, {1: "It takes no side.", 2: "No."}, "To <strong>inform</strong>."),
        ("Why might the letter leave out the cost?", ["It doesn't help the argument.", "The parent forgot.", "It is a secret."], 0, {1: "We can't know; the likely reason is the argument.", 2: "No."}, "A cost could make readers hesitate."),
        ("A question that doesn't expect an answer is used to…", ["make a point", "get information", "end the text"], 0, {1: "No.", 2: "No."}, "To <strong>make a point</strong>."),
        ("To find an unstated purpose, look at…", ["the details the author chose and left out", "the page numbers", "the font"], 0, {1: "No.", 2: "No."}, "The <strong>details</strong>."),
    ]
    rows_r = [("Purpose", "I can tell if a text informs, persuades, or entertains.", "Sometimes.", "Not yet (<a href=\"#s1\">review section 1</a>)."),
              ("Point of view", "I can describe the author's point of view.", "Sometimes.", "Not yet (<a href=\"#s2\">review section 2</a>)."),
              ("Details", "I can explain why an author included a detail.", "Sometimes.", "Not yet (<a href=\"#s3\">review section 3</a>).")]
    closing = "<p>You can ask why an author wrote something. Next lesson puts everything together with a real science procedure: text, infographic, video, photos, and data.</p>"
    glossary = [("Purpose", "The author's reason for writing: to inform, persuade, or entertain."), ("Point of view", "The author's position or attitude on a topic."),
                ("Persuade", "To convince someone to believe or do something."), ("Rhetorical question", "A question asked to make a point, not to get an answer.")]
    connection = "<p>You know how texts are organized. Today: <strong>why</strong> authors write and how their point of view shapes the text.</p><p><strong>What you need:</strong> your notebook.</p>"
    estd = LN.standards(["R.6.1", "R.6.3", "R.9.2"])
    return C.pagina_leccion(N, LN.title(N), "Why did the author write this?", ["Reading", "Author's purpose"],
                            ["<strong>Identify</strong> whether a text informs, persuades, or entertains.", "<strong>Describe</strong> the author's point of view.", "<strong>Explain</strong> why an author included or left out a detail."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("5-3", LN.title("5-3")), glossary, P)


def practice():
    p = ["inform", "persuade", "entertain"]
    items = [("a bus schedule", 0), ("a campaign speech", 1), ("a funny story about a lost cat", 2), ("a weather report", 0), ("a letter asking neighbors to vote for a new park", 1),
             ("a poem about the ocean", 2), ("an encyclopedia article about volcanoes", 0), ("a TV commercial for a phone", 1), ("a mystery novel", 2), ("the instructions for a microwave", 0),
             ("a movie review that says “Don't miss it!”", 1), ("a children's picture book about a brave mouse", 2)]
    b1 = K.labels([(f"What is the main purpose of <strong>{s}</strong>?", k, f"<strong>{p[k]}</strong>.") for s, k in items], p, "What does the author want the reader to do or feel?")
    b2 = K.mc([("<em>Everyone in this community deserves clean water, and the city must replace these lead pipes now.</em> The author's point of view:", "The city must replace the pipes immediately.", ["The pipes are fine and nothing needs to change.", "The author has no opinion about the pipes."], "<em>must… now</em>."),
               ("<em>The new phone has a larger screen, but its battery life is shorter than the old model's.</em> The author's point of view:", "The new phone has good and bad points.", ["The new phone is better in every way.", "Nobody should buy a new phone this year."], "Balanced."),
               ("<em>Small businesses are the heart of our neighborhood; shopping at big chains is slowly killing them.</em> The author's point of view:", "People should support small businesses.", ["Big chains are better.", "The author likes all stores equally."], "<em>heart</em>, <em>killing them</em>."),
               ("<em>The museum is open from 10 to 5 and is free for Illinois residents on Wednesdays.</em> The author's point of view:", "None: the author only gives facts.", ["The museum is too expensive.", "Wednesdays are the best day."], "Neutral."),
               ("<em>Year-round school would rob children of the summers that teach them independence.</em> The author's point of view:", "Against year-round school.", ["For year-round school.", "Neutral."], "<em>rob</em> is negative.")], "Look at the strong words.")
    b3 = K.mc([("A newspaper story about a fire quotes a family who lost everything. The quote is most likely there to…", "help readers feel the human cost", ["give the exact cause of the fire", "entertain readers"], "It makes the event personal."),
               ("A health article includes a chart of flu cases by month. The chart is there to…", "show the facts clearly", ["make readers laugh", "sell a product"], "Inform."),
               ("An ad for a gym shows a famous athlete. The athlete is there to…", "make the gym look attractive", ["explain how muscles work", "give a schedule"], "Persuade."),
               ("A speech against a new highway starts with the story of a family whose house would be torn down. The story is there to…", "make listeners feel the cost and oppose the highway", ["give listeners the exact cost of the highway", "describe the route the new highway will take"], "Persuade with emotion."),
               ("A manual includes a warning in red letters. The warning is there to…", "keep users safe", ["entertain users", "persuade users to buy more"], "Inform and protect.")], "Why did the author put it there?")
    return K.practice(N, [("purpose", "Inform, persuade, or entertain?", "Think about the kind of text.", "om", b1), ("pov", "What is the point of view?", "Look at the word choice.", "om", b2),
                          ("detail", "Why is this detail here?", "The purpose of a detail.", "om", b3)])


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
