# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 3 · Lesson 5.3 · Procedures and graphics: a plant experiment.
The experiment, its logbook, and its photos are by Prof. José M. Fernández (September 14 to October 12, 2026); the same data are used in the
Spanish path (tools/build_leng3_6_3.py), whose photos are reused here (/es/artes-del-lenguaje/nivel-3/img/exp-luz-*.jpg).
English video: https://youtu.be/jH9--ci85OI. English infographic: rla/level-3/img/plant-experiment-infographic.jpg (shown only if the file exists).
The part-by-part guide to the video comes from the summary the professor made of it (Wondershare UniConverter, November 29, 2026).
Use: python3 tools/build_rla3_5_3.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
import rla34 as K

LN.level(3)
N = "5-3"
VIDEO = "jH9--ci85OI"
PHOTOS = "/es/artes-del-lenguaje/nivel-3/img/"
INFO = "img/plant-experiment-infographic.jpg"
STEPS = [("Soak the seeds.", "The night before planting, put the 9 bean seeds in a glass of water for 8 to 12 hours. They will sprout faster and at the same time."),
         ("Prepare and label the pots.", "Fill all three pots with the same amount of soil and label them A, B, and C."),
         ("Plant", "three seeds in each pot, about 1 inch (2 to 3 cm) deep, and cover them with soil."),
         ("Water for the first time", "with the same amount of water in each pot, for example 2 fluid ounces (60 ml). Use that same amount for the whole experiment."),
         ("Let all three pots sprout together,", "in the same place with indirect light, until sprouts come up in all three (5 to 8 days)."),
         ("Measure and move (Day 0).", "Measure each little plant and put each pot in its place: A next to a sunny window; B in a corner far from the window; C inside the closed box."),
         ("Water all three the same way", "every two days, at the same time. For pot C, open the box, water, and close it right away."),
         ("Every two days, before watering, measure and record", "the height from the soil to the highest point of the stem, the color, and the number of leaves. Take a photo with the ruler next to the plant."),
         ("Compare on the last day", "(Day 20 or 21). Put the three pots together, find the average height of each pot, and compare it with your hypothesis.")]
DAYS = [0, 2, 4, 6, 8, 10, 14, 20, 21]
HEIGHT = {"A": [1.2, 1.8, 2.5, 3.4, 4.5, 5.8, 7.5, 9.5, 10.2], "B": [1.1, 2.1, 3.5, 5.0, 7.2, 9.1, 11.5, 13.8, 14.5], "C": [1.3, 2.8, 5.2, 8.5, 11.0, 13.5, 16.2, 18.1, 18.8]}
SRC = "Experiment and photos by Prof. José M. Fernández, September 14 to October 12, 2026."


def photo(f, alt, cap):
    h = 558 if "dia0" in f else 670
    return f'<figure class="foto-exp"><img src="{PHOTOS}{f}" alt="{alt}" loading="lazy" width="1200" height="{h}"><figcaption>{cap}</figcaption></figure>'


def flow():
    return """<ol class="flujo" aria-label="Flowchart of the experiment">
<li>Soak the seeds (8 to 12 hours)</li><li>Prepare pots A, B, and C</li><li>Plant 3 seeds per pot and water 2 fl oz</li><li>Let them sprout together</li>
<li class="decision"><strong>Are there sprouts in all three pots?</strong><ul class="caminos"><li><strong>No, and 10 days have passed:</strong> plant all three again.</li>
<li><strong>No, not yet:</strong> wait and keep the soil moist.</li><li><strong>Yes:</strong> this is Day 0; go on.</li></ul></li>
<li>Measure and move: A window, B corner, C box</li><li class="ciclo"><span aria-hidden="true">↻ </span>Every 2 days: measure, record, photograph, and water<br><small>Repeat until Day 20 or 21.</small></li>
<li>Compare the averages with the hypothesis</li></ol>"""


def lesson():
    P = C.Practicas()
    s1 = f"""<p>A recipe, the directions to put together a bookshelf, how to take a medicine, a science experiment: all of these are <strong>procedures</strong>. If you skip a step or change the order, the result goes wrong. On the GED, both the Reasoning Through Language Arts and the Science tests have questions about procedures: what was done first, what is measured, what stays the same. In this lesson you will read a real experiment, one that the author of this course did at home with three pots of beans, and you will see it in a text, an infographic, a video, photos, and a graph.</p>
{C.tabla("The parts of a science procedure", ["Part", "Answers the question…", "How to recognize it"],
         [["Question or purpose", "What do we want to find out?", "At the beginning, often as a question."], ["Materials", "What do I need?", "A list with exact amounts."],
          ["Steps", "What do I do, and in what order?", "Numbers, command verbs (<em>soak, plant, measure</em>), and time words (<em>the night before, Day 0, every two days</em>)."],
          ["Measurements", "How much? When? How?", "Numbers with units: 2 fl oz, 1 inch, 8 to 12 hours."], ["Warnings and notes", "What can go wrong?", "Boxes with ⚠️, or words like <em>caution, important, if…</em>"]])}
<h3>The variables of an experiment</h3>
<p>A <strong>controlled experiment</strong> changes only one thing at a time, so you know what caused the result.</p>
<ul><li><strong>Independent variable:</strong> what you change on purpose. Here: the amount of light.</li><li><strong>Dependent variable:</strong> what you measure to see the effect. Here: the height of the plant.</li>
<li><strong>Controlled variables:</strong> what stays the same so the comparison is fair: the seeds, the soil, the pots, the water, the temperature.</li></ul>
{P("Variables 1", "What is the <strong>independent</strong> variable, the one changed on purpose?", ["the amount of light each pot gets", "the height of each plant", "the amount of water in each watering"], 0,
   {1: "That is measured: dependent.", 2: "That stays the same: controlled."}, "<strong>Light</strong>: A gets full sun, B low light, and C darkness.")}
{P("Variables 2", "Why do all three pots get <strong>the same</strong> amount of water?", ["so that light is the only difference", "because beans need exactly 2 ounces", "so the plants grow faster"], 0,
   {1: "The amount could be different; it must be equal.", 2: "That is not the reason."}, "Water is a <strong>controlled variable</strong>. If it changed, you wouldn't know whether the effect came from light or water.")}"""

    steps = "".join(f"<li><strong>{a}</strong> {b}</li>" for a, b in STEPS)
    plain = ("The effect of light on plant growth. Question: How does the amount of light affect the growth of a bean plant? Materials: 9 bean seeds from the same package, 3 identical pots with saucers, potting soil from the same bag, a measuring cup, a ruler with centimeters, a cardboard box with a lid, tape and a marker, and the record sheet. Procedure. "
             + " ".join(f"Step {i}. {a} {b}" for i, (a, b) in enumerate(STEPS, 1)) + " Caution: if no seed comes up in a pot after ten days, plant all three pots again at the same time.")
    s2 = f"""<p>Read the whole procedure before you start, as scientists do. As you read, notice the verb at the beginning of each step and the measurements.</p>
<p>{LN.listen(plain, "Listen to the procedure")}</p>
<div class="articulo"><p><strong>The Effect of Light on Plant Growth</strong></p>
<p><strong>Question:</strong> How does the amount of light affect the growth of a bean plant?</p>
<p><strong>Materials:</strong> 9 bean seeds from the same package · 3 identical pots with saucers · potting soil from the same bag · a measuring cup · a ruler with centimeters · a cardboard box with a lid · tape and a marker · the record sheet.</p>
<p><strong>Procedure:</strong></p><ol class="pasos">{steps}</ol>
<p>⚠️ <strong>Caution:</strong> if no seed comes up in a pot after ten days, plant all three pots again at the same time. It is better to start over than to compare plants of different ages.</p>
<p>⚠️ <strong>A result that may surprise you:</strong> the plant in pot C (darkness) often grows <strong>taller</strong> than the others, but thin, with a weak stem and pale or yellow leaves: it stretches, looking for light. This is not a mistake in the experiment.</p></div>
<p class="fuente">Procedure written by Prof. José M. Fernández for this lesson. The ruler measures in centimeters, as scientists do (1 inch is about 2.5 cm).</p>
{C.caja("tip", "Commands", "<p>Procedures give orders with the base form of the verb and no subject: <em>Soak the seeds. Fill the pots. Measure each plant.</em> These are commands (Level 1): the subject <em>you</em> is understood.</p>")}"""

    s3 = f"""<p>Following a procedure means picturing what you have after each step. Before you do something, ask: What comes before? What do I have when I finish this step? What would happen if I skipped it?</p>
{P("Follow 1", "Which step comes right <strong>after</strong> planting the seeds?", ["watering for the first time", "measuring the little plants", "putting pot C in the box"], 0,
   {1: "That is step 6, when there are sprouts.", 2: "That happens on Day 0, step 6."}, "<strong>Step 4</strong>: water for the first time.")}
{P("Follow 2", "When you finish step 5, what do you have?", ["three pots with sprouts, together in one place", "three pots in three different places", "nine seeds in a glass of water"], 0,
   {1: "They are moved in step 6.", 2: "That is after step 1."}, "<strong>Three pots with sprouts, together.</strong>")}
{P("Follow 3", "Why do the three pots sprout <strong>together</strong> before they are moved?", ["so all three start the experiment equal", "because the box isn't ready", "to use less water"], 0,
   {1: "Not because of the box.", 2: "The water is the same anyway."}, "Otherwise you would compare plants that didn't start in the same conditions.")}
{P("Follow 4", "What could happen if you measured <strong>after</strong> watering instead of before?", ["Wet soil could move the plants and change the measurement.", "Nothing: the order doesn't matter.", "The plants would grow faster that day."], 0,
   {1: "Step 8 says “before watering” for a reason.", 2: "Water doesn't make a plant grow in minutes."}, "That is why step 8 says <strong>before watering</strong>: always measure in the same conditions.")}
{P("Follow 5", "One seed in pot B did not sprout, but the other two did. What does the procedure say?", ["Nothing requires starting over: only if no seed comes up in ten days.", "Start all three pots over.", "Move a plant from pot A to pot B."], 0,
   {1: "The caution is about when no seed comes up.", 2: "That would change the conditions."}, "The caution is about a pot where <strong>no</strong> seed comes up.")}"""

    s4 = f"""<p>A <strong>flowchart</strong> shows a procedure with boxes and arrows: each box is a step, and each arrow means “then.” A box with a question is a <strong>decision</strong>: the path goes one way or another depending on the answer.</p>
{flow()}
{P("Flowchart 1", "Which part of the text became the <strong>decision</strong> box?", ["the caution about seeds that don't sprout", "the list of materials", "the question of the experiment"], 0,
   {1: "Materials have no paths.", 2: "The experiment's question is not a decision."}, "The ⚠️ in the text becomes a question with different paths.")}
{P("Flowchart 2", "What does the <strong>cycle</strong> box (↻) show?", ["those steps repeat every two days", "the whole experiment starts over", "that step can be skipped"], 0,
   {1: "Only those steps repeat.", 2: "It is not skipped."}, "Measure, record, photograph, and water: repeated until Day 20 or 21.")}"""

    info = ""
    if os.path.exists(os.path.join(C.ROOT, "rla", "level-3", INFO)):
        info = f"""<h3>The infographic</h3>
<figure class="foto-exp"><a href="{INFO}" target="_blank" rel="noopener"><img src="{INFO}" alt="Infographic titled How to Design a Plant Growth Experiment: Step-by-Step Protocol, in two phases. Phase 1, preparation and setup: 1, soak 9 seeds overnight and plant 3 per pot; 2, water equally and keep the pots together until sprouts come up; 3, assign the environments: pot A full sun by a window, pot B low light in a room corner, pot C darkness in a closed box, with the same soil, seed count, and water for all. Phase 2, execution and data collection: 4, keep equal conditions while each pot stays in its place; 5, record height, leaf count, and photos every two days; 6, calculate the average height of each pot and test it against the hypothesis, with a bar graph." loading="lazy" width="1375" height="768"></a>
<figcaption>Step-by-step guide to the experiment. Tap the image to see it larger.</figcaption></figure>
{C.tabla("Comparing the text and the infographic", ["Question", "The text", "The infographic"], [["How many steps?", "9 numbered steps.", "6 steps in two phases."],
        ["How much water?", "Gives the amount: 2 fl oz (60 ml).", "Says “equal water amount,” but not how much."], ["Where does each pot go?", "Says it in one sentence.", "Shows it: the window, the corner, the box."],
        ["What if seeds don't sprout?", "Explains it in the caution.", "Doesn't say."]])}
{P("Formats 1", "What information does the <strong>text</strong> give that the infographic does <strong>not</strong>?", ["what to do if no seed comes up", "that pot C goes in a box", "that the seeds are soaked"], 0,
   {1: "The infographic shows the box.", 2: "The infographic says it too."}, "Only the text has the <strong>caution</strong>.")}"""
    s5 = f"""<p>The same experiment can be shown in different <strong>formats</strong>. Each one shows some things better than others. Comparing them is a GED skill: What does the text give that the picture doesn't? What does the picture give that the text doesn't?</p>
{info}
<h3>The video</h3>
<p>Now watch the procedure in a short video with slides and a voice that explains each step. Watch it all, and notice three things: what matches the text, what it adds, and what does <strong>not</strong> match.</p>
<div class="video-caja"><iframe src="https://www.youtube-nocookie.com/embed/{VIDEO}" title="Video: The effect of light on plant growth, step-by-step procedure" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture; fullscreen" allowfullscreen></iframe></div>
<p>If the video doesn't play here, <a href="https://youtu.be/{VIDEO}" target="_blank" rel="noopener noreferrer">open it on YouTube</a> (it opens in a new tab). You can turn on captions with the <strong>CC</strong> button.</p>
<details class="caja caja-tip"><summary><strong>What the video shows, part by part</strong></summary>
<p><strong>1 · Materials and rules.</strong> The rules can't be broken: always 3 pots, always 9 seeds, pots of the same color, and nothing missing from the list: 9 seeds, three identical pots, a glass of water, soil, labels A, B, and C, a ruler, a camera, and a closed box or a dark closet. Changing anything (the color of a pot, the number of seeds) adds a new variable and ruins the comparison.</p>
<p><strong>2 · Preparation and planting.</strong> Soak the nine seeds overnight (8 to 12 hours). Fill the three pots with the same amount of soil, stopping 2 cm (almost 1 inch) from the rim. Make three holes 2 to 3 cm deep in each pot, one seed per hole, cover them, and water. Write down the first amount of water (for example, 60 ml, or ¼ cup) and use exactly that amount for all 21 days.</p>
<p><strong>3 · Day 0.</strong> After 5 to 8 days in indirect light, with damp (not flooded) soil, the sprouts come up: that is Day 0. Measure each plant, write it down, and take a photo of the three pots with the ruler. Then the only change begins: A in a sunny window, B in a far corner of the same room, C in a closed box or closet. Keeping all three in the same room keeps the temperature the same.</p>
<p><strong>4 · Days 1 to 21.</strong> Every two days, at the same time, water the three pots with the same amount; for pot C, open, water quickly, and close. On even days (2, 4, 6 … 20), before watering, measure the height, note the color, count the leaves, and photograph each pot with the ruler. No exceptions, no missed days.</p>
<p><strong>5 · The last day.</strong> Put the three pots side by side with the ruler, take a final photo, and find the average height of each pot. The video ends with a question: will pot C be tiny and withered, or will it have stretched out looking for light?</p></details>
{P("Formats 2", "The video ends with a question about pot C. Which source in this lesson <strong>answers</strong> it?", ["the procedure's caution and the logbook in section 6", "the list of materials", "the flowchart"], 0,
   {1: "The materials don't show results.", 2: "The flowchart shows steps, not results."}, "The caution (“A result that may surprise you”) and the real data in section 6: pot C stretched to 18.8 cm, but weak and pale.")}
{P("Formats 3", "The video says “No exceptions and no missed days.” What does the real logbook show?", ["Day 12 was not measured: real experiments are not always perfect.", "Every even day was measured.", "The logbook has no dates."], 0,
   {1: "Look at the days in the graph: 10, then 14.", 2: "It has dates."}, "The logbook jumps from Day 10 to Day 14. A good report says so honestly.")}
{C.tabla("What each format does best", ["Format", "Best at…", "Missing or to check"], [["Text", "All the measurements and the caution.", "It doesn't show what each step looks like."],
        ["Infographic", "The whole process at a glance, on one page.", "Fewer details; no caution."], ["Video", "A voice explains each step while you see it.", "You can't scan it quickly; pictures may not match the text."]])}
{C.caja("ojo", "Look with a critical eye", "<p>The pictures in the infographic and the video were made with artificial intelligence, and pictures made that way can have mistakes: a wrong number of pots, a word with strange letters, or a bar on a graph that doesn't match the data. A good reader doesn't believe an image just because it looks nice: compare it with the text and with the data in section 6.</p>")}"""

    spec = {"tipo": "linea", "xEtq": "Day of the experiment", "yEtq": "Average height (cm)", "px": 2,
            "series": [{"nombre": n, "puntos": [[d, h] for d, h in zip(DAYS, HEIGHT[k])]} for k, n in (("A", "A · full sun"), ("B", "B · low light"), ("C", "C · darkness"))]}
    aria = ("Line graph of the average height of the plants in each pot, in centimeters, by day. " +
            "; ".join(f"Pot {k}: " + ", ".join(f"day {d} {h} cm" for d, h in zip(DAYS, HEIGHT[k])) for k in "ABC") + ".")
    s6 = f"""<p>The author of this course did the experiment at home between September 14 and October 12, 2026. He followed the procedure, wrote everything in a <strong>logbook</strong> (a diary of the experiment), and took photos. Look at them in order and compare them with the steps in section 2.</p>
<div class="fotos-exp">
{photo("exp-luz-preparacion.jpg", "A glass of water with bean seeds at the bottom, next to three pots of soil labeled A (full light), B (low light), and C (darkness), on a wooden table.", "<strong>Steps 1 and 2</strong> (September 14): seeds soaking and pots labeled. The labels are in Spanish: <em>luz plena</em> = full light, <em>poca luz</em> = low light, <em>oscuridad</em> = darkness.")}
{photo("exp-luz-germinacion.jpg", "The three pots together on the table. Small green sprouts are coming up in A and C; none yet in B.", "<strong>Step 5</strong> (September 20): the first sprouts appear in A and C; one more day of waiting.")}
{photo("exp-luz-dia0.jpg", "The three pots with two-leaf plants, next to a ruler. Pot C is inside an open cardboard box.", "<strong>Step 6, Day 0</strong> (September 21): measuring and the photo with the ruler before the pots are moved.")}
{photo("exp-luz-ubicacion.jpg", "Three photos side by side: pot A by a window, with green plants and wide leaves; pot B in a corner, with long thin stems that lean; pot C inside a box, with very long, white, bent stems.", "<strong>Steps 7 and 8</strong>: each pot in its place. Look at the color and shape of the stems.")}
{photo("exp-luz-final.jpg", "The three pots together on the last day, with a ruler. A: short, dark green plants with many leaves. B: taller, thin, light green stems. C: the tallest, with white and yellow stems that can't stand up.", "<strong>Step 9, last day</strong> (October 12): the three pots together for comparison.")}
</div>
<h3>The data in the logbook</h3>
{C.grafica(spec, aria, ancho=620, alto=360)}
<p class="nota-fina">{SRC}</p>
{C.tabla("Results on the last day (Day 21), from the logbook", ["Pot", "Average height", "Leaves", "How the plants looked"],
         [["A · full sun", "10.2 cm (about 4 in)", "12 to 14", "The shortest, but with thick stems, big leaves, and dark green color."], ["B · low light", "14.5 cm (about 5¾ in)", "6 to 8", "Long, thin stem leaning toward the light. Small, light green leaves."],
          ["C · darkness", "18.8 cm (about 7½ in)", "2, very small", "The tallest, but it can't stand up alone. White and yellow, with no chlorophyll."]])}
<div class="texto-lectura"><p><strong>Conclusion in the logbook</strong> (translated): “The lack of light makes the plant grow quickly in search of the sun, but it weakens its structure and keeps it from producing chlorophyll.”</p></div>
{C.caja("tip", "A new word: etiolation", "<p>The logbook calls what happened to pot C <strong>etiolation</strong>: a plant without light stretches very fast, with a long, weak stem, and loses its green color. That is exactly what the caution “A result that may surprise you” predicted.</p>")}
{P("Results 1", "Which pot grew the <strong>tallest</strong>?", ["C, in the closed box", "A, by the window", "B, in the corner"], 0, {1: "A was the shortest: 10.2 cm.", 2: "B was in the middle: 14.5 cm."}, "<strong>C</strong>: 18.8 cm. But taller doesn't mean healthier.")}
{P("Results 2", "Which conclusion do the data and the photos support?", ["The plant with the most light grew the least but was the healthiest.", "Darkness is the best way to grow a bean plant.", "All three plants grew the same because they got the same water."], 0,
   {1: "It grew taller, but weak, white, and unable to stand.", 2: "The heights are very different."}, "A was the shortest, but the greenest, with the most leaves and the strongest stem.")}
{P("Results 3", "Between Day 10 and Day 14 there are four days, not two. Which step was not followed exactly?", ["Step 8: measure every two days", "Step 6: measure and move", "Step 9: compare on the last day"], 0,
   {1: "Day 0 was measured.", 2: "The last day was compared."}, "Step 8 says <strong>every two days</strong>. In a real experiment a measurement is sometimes missed; a good report says so.")}"""

    sections = [("s1", "How a procedure is built", s1), ("s2", "Read: the effect of light on a plant", s2), ("s3", "Follow the steps", s3), ("s4", "From text to flowchart", s4),
                ("s5", "Text, infographic, and video", s5), ("s6", "The results of the experiment", s6)]
    homework = [("Your hypothesis.", "Before you look at the results again, write which pot you expected to grow tallest and which healthiest, in a sentence that starts with “If…, then…, because…”. Were you right?"),
                ("Your procedure.", "Write numbered steps for something you know how to do well (a recipe, changing a tire). Use command verbs and at least two exact measurements."),
                ("Your flowchart.", "Turn your procedure into a flowchart with at least one decision box."), ("If you want.", "Do the experiment at home and compare your results with the logbook.")]
    quiz = [
        ("What is the <strong>first</strong> step of the procedure?", ["soak the seeds", "plant three seeds per pot", "label the pots"], 0, {1: "That is step 3.", 2: "That is step 2."}, "<strong>Soak</strong> the seeds."),
        ("Which step comes right <strong>before</strong> measuring and moving the pots?", ["letting the pots sprout together", "watering for the first time", "comparing the averages"], 0, {1: "That is step 4.", 2: "That is the last step."}, "Step 5: let them <strong>sprout</strong>."),
        ("What is <strong>Day 0</strong>?", ["the day all three pots have sprouts", "the day the seeds go into water", "the day you compare results"], 0, {1: "That is the night before planting.", 2: "That is the last day."}, "When all three have <strong>sprouts</strong>."),
        ("Where does pot B go?", ["in a corner, far from the window", "next to a sunny window", "inside a closed box"], 0, {1: "That is A.", 2: "That is C."}, "In a <strong>corner</strong>."),
        ("Which is a <strong>controlled</strong> variable?", ["the amount of water", "the amount of light", "the final height"], 0, {1: "Independent.", 2: "Dependent."}, "<strong>Water</strong>: the same in all three."),
        ("Why does the experiment change <strong>only the light</strong>?", ["to know the effect comes from light", "to finish faster", "because light is easy to measure"], 0, {1: "No.", 2: "Light is changed, not measured."}, "So the effect can be linked to <strong>light</strong>."),
        ("How is the height measured?", ["from the soil to the highest point of the stem", "from the saucer to the tallest leaf", "from the rim of the pot to a leaf"], 0, {1: "Not from the saucer.", 2: "Not from the rim."}, "From the <strong>soil</strong> to the top of the <strong>stem</strong>."),
        ("In a flowchart, a box with a question shows…", ["a decision with two or more paths", "a step that repeats", "a material to buy"], 0, {1: "That is the cycle.", 2: "No."}, "A <strong>decision</strong>."),
        ("According to the logbook, which pot had the most leaves at the end?", ["A, full sun", "B, low light", "C, darkness"], 0, {1: "B had 6 to 8.", 2: "C had only 2."}, "<strong>A</strong>: 12 to 14 leaves."),
        ("What is <strong>etiolation</strong>?", ["what happens to a plant without light: it stretches and loses its green", "the moment a seed sprouts", "measuring a plant with a ruler"], 0, {1: "That is sprouting.", 2: "That is measuring."}, "A plant without light <strong>stretches</strong> and turns <strong>pale</strong>."),
    ]
    rows_r = [("Parts and variables", "I recognize the parts of a procedure and the three kinds of variables.", "I sometimes confuse independent and dependent.", "Not yet (<a href=\"#s1\">review section 1</a>)."),
              ("Following steps", "I know what comes before and after, and what happens if a step is skipped.", "I follow the order but don't see the consequences.", "I get lost (<a href=\"#s3\">review section 3</a>)."),
              ("Formats and data", "I compare text, images, and data, and I notice when they don't match.", "I compare some things.", "Not yet (<a href=\"#s5\">review section 5</a>).")]
    closing = "<p>Topic 5 is complete: structure, purpose, and graphics. Topic 6 turns to literature: <strong>theme, point of view, and figurative language</strong>.</p>"
    glossary = [("Procedure", "A set of steps in a fixed order."), ("Independent variable", "What you change on purpose in an experiment."), ("Dependent variable", "What you measure to see the effect."),
                ("Controlled variable", "What stays the same so the comparison is fair."), ("Flowchart", "A diagram of a procedure with boxes and arrows."), ("Etiolation", "What happens to a plant that grows without light: long, weak, and pale.")]
    connection = ("<p>You know patterns of organization and the author's purpose. Today you will read a real science procedure and compare it in five formats.</p>"
                  "<p><strong>What you need:</strong> your notebook, about an hour, and sound for the video.</p>")
    estd = LN.standards(["R.3.1", "R.5.1", "R.7.2", "R.9.1/R.7.1", "R.2.8"])
    return C.pagina_leccion(N, LN.title(N), "One experiment, five ways to show it.", ["Reading", "Science texts", "Graphics"],
                            ["<strong>Identify</strong> the parts of a procedure and its variables.", "<strong>Follow</strong> the steps and predict what happens if one is skipped.",
                             "<strong>Compare</strong> a text with a flowchart, an infographic, a video, photos, and a graph.", "<strong>Draw</strong> a conclusion from real data."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("6-1", LN.title("6-1")), glossary, P)


def practice():
    b1 = [K.order("The plant experiment", "Put the steps in order with ▲ and ▼.", ["Soak the seeds.", "Prepare and label the pots.", "Plant three seeds per pot.", "Water for the first time.",
                                                                                  "Let the pots sprout together.", "Measure and move the pots (Day 0).", "Measure, record, and water every two days.", "Compare the averages."]),
          K.order("Making rice", "Put the steps in order.", ["Rinse the rice in cold water.", "Put the rice and water in a pot.", "Bring the water to a boil.", "Cover and cook on low heat for 18 minutes.", "Let it rest for 5 minutes, then serve."]),
          K.order("Changing a flat tire", "Put the steps in order.", ["Park on flat ground and turn on the hazard lights.", "Loosen the lug nuts a little.", "Lift the car with the jack.", "Remove the flat tire and put on the spare.", "Tighten the lug nuts and lower the car."])]
    kinds = ["independent variable", "dependent variable", "controlled variable"]
    items = [("Light experiment: the amount of light", 0), ("Light experiment: the height of the plant", 1), ("Light experiment: the kind of soil", 2), ("Light experiment: the amount of water", 2),
             ("Does fertilizer help tomatoes grow? The amount of fertilizer", 0), ("Does fertilizer help tomatoes grow? The number of tomatoes", 1), ("Does fertilizer help tomatoes grow? The size of the pots", 2),
             ("Does salt make water boil faster? The amount of salt", 0), ("Does salt make water boil faster? The time until it boils", 1), ("Does salt make water boil faster? The amount of water", 2)]
    b2 = K.labels([(s, k, f"<strong>{kinds[k]}</strong>.") for s, k in items], kinds, "Changed on purpose, measured, or kept the same?")
    b3 = K.mc([("According to the logbook, how tall was pot B on Day 10?", "9.1 cm", ["5.8 cm", "13.5 cm"], "B on Day 10: 9.1 cm (A was 5.8, C was 13.5)."),
               ("Which pot grew the fastest between Day 0 and Day 10?", "C", ["A", "B"], "C went from 1.3 to 13.5 cm."),
               ("How much taller was pot C than pot A on Day 21?", "8.6 cm", ["4.3 cm", "18.8 cm"], "18.8 − 10.2 = 8.6 cm."),
               ("Which day is missing between Day 10 and Day 14?", "Day 12", ["Day 11", "Day 16"], "Measurements were every two days: Day 12 is missing."),
               ("Which statement do the photos support but the heights alone do not?", "Pot A was the healthiest.", ["Pot C was the tallest.", "Pot B was taller than A."], "Height alone can't show health; color and leaves can."),
               ("A friend says, “The box helped the plant grow, so darkness is good for plants.” What is wrong?", "Taller is not healthier: the plant in the dark was weak and pale.", ["Nothing: she is right, darkness helps plants grow.", "The box was too small for the plant to grow well."], "Look at the photos and the leaves.")],
              "Use the graph, the table, and the photos in section 6 of the lesson.")
    return K.practice(N, [("order", "Put the steps in order", "Procedures.", "order", b1), ("variables", "Which variable?", "Independent, dependent, or controlled?", "om", b2),
                          ("data", "Read the data", "The logbook.", "om", b3)])


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
