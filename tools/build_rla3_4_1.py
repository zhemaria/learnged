# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 3 · Lesson 4.1 · Making inferences.
"The Interview" and the short passages are written for this lesson.
Use: python3 tools/build_rla3_4_1.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
import rla34 as K

LN.level(3)
N = "4-1"

STORY = ["Daniel checked his watch for the third time. 9:52. The interview was at ten, and the receptionist had said “Have a seat” almost twenty minutes ago.",
         "He smoothed his tie, the blue one his wife had ironed the night before, and read his résumé again. Six years at the warehouse. Forklift certified. Never missed a day.",
         "Across the room, a young man in a gray suit typed on his phone without looking up. He had a leather folder on his knees, and his shoes were so shiny they reflected the lights.",
         "Daniel looked down at his own shoes. He had cleaned them twice, but the left one still had a crack near the toe. He moved that foot behind the other.",
         "“Mr. Torres?” the receptionist called. Daniel stood up so fast that his papers slid to the floor. The young man in the gray suit picked them up and handed them back with a smile. “Good luck,” he said. “You'll do great.”",
         "Daniel took a deep breath and walked toward the door."]


def lesson():
    P = C.Practicas()
    s1 = f"""<p>An <strong>inference</strong> is a logical guess based on <strong>evidence in the text</strong> plus <strong>what you already know</strong>. Writers don't say everything; they leave clues.</p>
{C.tabla("The inference formula", ["Text clue", "+ What I know", "= Inference"], [["<em>She looked at the clock every five minutes.</em>", "People check the time when they are waiting or worried.", "She is waiting for something or someone, and she is impatient."],
        ["<em>He came in shaking an umbrella.</em>", "People use umbrellas in the rain.", "It is raining outside."]])}
{C.caja("ojo", "Inference is not imagination", "<p>A good inference is supported by the text. If you can't point to a clue, it is not an inference; it is a guess. <em>He came in shaking an umbrella</em> → “It is raining” ✓. “He is coming from his mother's house” ✗ (no clue).</p>")}
{P("Check", "<em>Maria's hands were covered in flour, and the kitchen smelled sweet.</em> What can you infer?", ["Maria is baking.", "Maria is sad.", "Maria works at a bank."], 0,
   {1: "No clue about feelings.", 2: "No clue."}, "Flour + sweet smell → she is <strong>baking</strong>.")}"""

    s2 = f"""<p>Read this short story. Watch for clues about how Daniel feels.</p>
{K.text(STORY, "“The Interview,” a story written for this lesson.", "The Interview")}
<p>{LN.listen(" ".join(STORY).replace("“", "").replace("”", ""), "Listen to the story")}</p>
{C.tabla("Clues and inferences", ["Clue in the text", "Inference"], [["<em>checked his watch for the third time</em>", "He is nervous or impatient."],
        ["<em>the blue one his wife had ironed the night before</em>", "His wife supports him; the interview matters to the family."],
        ["<em>He moved that foot behind the other.</em>", "He is embarrassed about his old shoes and worried about how he looks."],
        ["<em>stood up so fast that his papers slid to the floor</em>", "He is very nervous."]])}
{P("Check", "Why does Daniel hide his left foot?", ["He is ashamed of the crack in his shoe.", "His foot hurts.", "He wants to stand up."], 0,
   {1: "No clue about pain.", 2: "He is sitting and waiting."}, "The text says the shoe has a <strong>crack</strong>; he hides it from the young man with shiny shoes.")}"""

    s3 = f"""<p>You can make inferences about characters, places, and also about <strong>ideas</strong> in nonfiction. On the GED, inference questions often say: <em>“Based on the passage, which statement is most likely true?”</em> or <em>“What does the author suggest about…?”</em></p>
{C.caja("tip", "How to answer an inference question", "<ol><li>Read the question first.</li><li>Find the part of the text it is about.</li><li>Look for clues.</li><li>Choose the answer that the clues <strong>support most</strong>, not the one that sounds nicest.</li><li>Eliminate answers that go too far.</li></ol>")}
{P("Check", "What can you infer about the young man in the gray suit?", ["He is kind, even though he is also there for the job.", "He will get the job.", "He is Daniel's son."], 0,
   {1: "The story doesn't say that: it goes too far.", 2: "No clue."}, "He helps Daniel and wishes him luck: he is <strong>kind</strong>.")}
{P("Check", "Which inference goes <strong>too far</strong>?", ["Daniel has never had a job before.", "Daniel is nervous.", "Daniel wants this job."], 0, {1: "Supported.", 2: "Supported."}, "The text says <em>Six years at the warehouse</em>: he has had a job.")}"""

    sections = [("s1", "What is an inference?", s1), ("s2", "Read: “The Interview”", s2), ("s3", "Inference questions on the GED", s3)]
    homework = [("People watching.", "Watch someone on the bus or in a store for one minute. Write three clues and an inference about each."),
                ("Write clues.", "Write three sentences that show a feeling without naming it (show that someone is tired, proud, or scared)."),
                ("Continue the story.", "Write what happens in Daniel's interview. Use clues from the story."), ("TV.", "Watch a TV scene without sound. What can you infer from faces and actions?")]
    quiz = [
        ("An inference is…", ["a logical guess based on clues and what you know", "a fact stated in the text", "an opinion with no support"], 0, {1: "That is stated, not inferred.", 2: "It needs support."}, "Clues + what you know."),
        ("<em>The streets were white, and kids were building a snowman.</em> You can infer that…", ["it snowed", "it is summer", "school is open"], 0, {1: "Snow.", 2: "No clue."}, "<strong>It snowed.</strong>"),
        ("<em>Ana smiled when she opened the letter and called her mother right away.</em> The letter probably had…", ["good news", "bad news", "a bill"], 0, {1: "She smiled.", 2: "She smiled."}, "<strong>good news</strong>."),
        ("Why did Daniel check his watch three times?", ["He was nervous and waiting.", "His watch was broken.", "He was late."], 0, {1: "No clue.", 2: "He arrived early."}, "He was <strong>nervous</strong>."),
        ("What does the ironed tie suggest?", ["His family supports him.", "He works in a laundry.", "He doesn't care about the interview."], 0, {1: "No clue.", 2: "The opposite."}, "His wife <strong>helped</strong> him prepare."),
        ("A good inference is…", ["supported by the text", "the most exciting answer", "what you would do"], 0, {1: "No.", 2: "No."}, "<strong>supported by the text</strong>."),
        ("An answer that “goes too far”…", ["says more than the clues support", "is too short", "is a fact"], 0, {1: "No.", 2: "No."}, "It says <strong>more</strong> than the clues support."),
        ("<em>Luis put on a coat, a hat, and two pairs of socks.</em> You can infer…", ["it is cold", "he is going to the beach", "he is sick"], 0, {1: "No.", 2: "Possible, but the clues point to cold."}, "<strong>It is cold.</strong>"),
        ("GED inference questions often ask…", ["which statement is most likely true", "how to spell a word", "where the comma goes"], 0, {1: "No.", 2: "No."}, "“<strong>Most likely true</strong>.”"),
        ("Which is the first step to answer an inference question?", ["Read the question first.", "Choose the longest answer.", "Skip the text."], 0, {1: "No.", 2: "No."}, "<strong>Read the question first.</strong>"),
    ]
    rows_r = [("Inferences", "I make inferences with clues + what I know.", "Sometimes.", "Not yet (<a href=\"#s1\">review section 1</a>)."),
              ("Characters", "I infer how characters feel from their actions.", "Sometimes.", "Not yet (<a href=\"#s2\">review section 2</a>)."),
              ("Too far", "I eliminate answers that go too far.", "Sometimes.", "Not yet (<a href=\"#s3\">review section 3</a>).")]
    closing = "<p>You can read between the lines. Next lesson: how to <strong>prove</strong> your inferences with evidence from the text.</p>"
    glossary = [("Inference", "A logical guess based on clues in the text and what you know."), ("Clue", "A detail in the text that helps you understand something not said directly."),
                ("Goes too far", "An answer that says more than the text supports.")]
    connection = "<p>Topic 4 is about reading between the lines. Today: inferences, the most common kind of GED reading question.</p><p><strong>What you need:</strong> your notebook.</p>"
    estd = LN.standards(["R.3.2", "R.2.3", "W.1"])
    return C.pagina_leccion(N, LN.title(N), "Clues + what you know = inference.", ["Reading", "Inference"],
                            ["<strong>Make</strong> inferences from clues in a text.", "<strong>Infer</strong> how characters feel from what they do.", "<strong>Eliminate</strong> answers that go too far."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("4-2", LN.title("4-2")), glossary, P)


def practice():
    b1 = K.mc([("<em>Ms. Kim yawned, rubbed her eyes, and poured her third cup of coffee.</em>", "She is tired.", ["She is angry.", "She is on vacation."], "Yawning and coffee → <strong>tired</strong>."),
               ("<em>The parking lot was full, and people were standing in a long line outside the store at 6 a.m.</em>", "There is a big sale or a special event.", ["The store is closed forever.", "Nobody likes the store."], "A line at dawn → something special."),
               ("<em>Carlos read the test results, closed his eyes, and smiled for the first time in weeks.</em>", "The results were good news.", ["The results were bad.", "He didn't understand the results."], "He smiled."),
               ("<em>The teacher's voice got very quiet, and she looked straight at the two boys in the back.</em>", "The boys were misbehaving.", ["The teacher was sick.", "The boys were the best students."], "Her look and voice show she is warning them."),
               ("<em>The house was dark, the mailbox was full, and the grass was knee-high.</em>", "Nobody has been home for a while.", ["A big party is happening.", "The owners just moved in."], "Full mailbox + tall grass."),
               ("<em>When the phone rang, Rosa looked at the number, frowned, and let it ring.</em>", "She didn't want to talk to the caller.", ["She didn't hear the phone.", "She was waiting for this call."], "She looked and chose not to answer."),
               ("<em>The baby pushed the bowl away and turned his head every time his mother brought the spoon close.</em>", "He doesn't want to eat.", ["He is very hungry.", "He is asleep."], "Pushing away and turning his head.")], "Find the clues. What do they add up to?")
    b2 = K.mc([("Which inference is supported? <em>The restaurant's sign said “Closed for renovation,” and workers carried new tables inside.</em>", "The restaurant is being remodeled.", ["The restaurant went out of business.", "The owner is sick."], "<em>renovation</em> + new tables."),
               ("Which inference goes too far? <em>Tom studied for the test every night for a month.</em>", "Tom will get a perfect score.", ["Tom takes the test seriously and prepares for it.", "Tom wants to do well and is willing to work for it."], "Studying doesn't guarantee a perfect score."),
               ("Which inference goes too far? <em>The bus was 20 minutes late again.</em>", "The bus driver is lazy.", ["The bus is often late.", "Riders may be frustrated."], "Nothing about the driver."),
               ("Which inference is supported? <em>Jen bought a crib, tiny socks, and a car seat.</em>", "Jen is expecting a baby or has a new baby in her life.", ["Jen is opening a store that sells used furniture.", "Jen is getting ready for her three teenagers."], "Baby items."),
               ("Which inference goes too far? <em>The company hired 50 new workers this year.</em>", "The company will be the biggest in the country.", ["The company is growing and needed more workers.", "The company had more work than its staff could do."], "Too far.")], "Is it supported, or does it go too far?")
    b3 = K.mc([("In “The Interview,” what does the crack in Daniel's shoe suggest?", "He does not have much money for new clothes.", ["He walks a lot every day to get some exercise.", "He doesn't care at all about how he looks today."], "He cleaned them twice: he cares, but they are old."),
               ("Why does the author describe the young man's shiny shoes?", "To show the contrast with Daniel's old shoes.", ["To show the young man is a shoe seller.", "To show it was raining."], "Contrast."),
               ("What is Daniel's main feeling in the story?", "nervous", ["bored", "angry"], "Watch, papers falling, deep breath."),
               ("What does “Never missed a day” tell you about Daniel?", "He is a responsible worker.", ["He is often sick.", "He doesn't like his job."], "Responsibility."),
               ("What does the last sentence suggest?", "Daniel finds the courage to go in.", ["Daniel leaves the building.", "Daniel gets the job."], "<em>took a deep breath and walked toward the door</em>.")], "Go back to the story.")
    return K.practice(N, [("clues", "What can you infer?", "Clues + what you know.", "om", b1), ("far", "Supported or too far?", "Don't go beyond the text.", "om", b2),
                          ("story", "Inferences about “The Interview”", "Use the story in the lesson.", "om", b3)])


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
