# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 1 · Lesson 8.2 · Final project: my story, my goals.
Uses the writing workshop (.taller) and the recorder (.grabadora) of rla/leng.js. Nothing is sent to a server.
The model text is written for this lesson about an invented person.
Use: python3 tools/build_rla1_8_2.py
"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
from build_rla1_7_1 import taller

LN.level(1)
N = "8-2"

MODEL = [("Who I am", "My name is Elena Ramos. I am 38 years old, and I live in Chicago with my husband and our three children."),
         ("My story", "I grew up in a small town. I left school when I was fifteen because my family needed help. Later, I moved to Chicago, and I worked in a factory for ten years."),
         ("Where I am now", "Now I work at a grocery store. I like my coworkers, but the pay is low. Last year, I started classes to improve my English and earn my GED."),
         ("My goals", "My first goal is to pass the GED by next December. My second goal is to study to become a medical assistant."),
         ("My steps", "First, I will study one hour every night after the kids go to bed. Then I will take a practice test every month. Finally, I will talk to a counselor at the college about the medical assistant program."),
         ("Closing", "It is not easy, but I know I can do it, one step at a time.")]


def lesson():
    P = C.Practicas()
    model_html = "".join(f'<p><span class="co-tag">{lab}</span> {txt}</p>' for lab, txt in MODEL)
    s1 = f"""<p>Your final project puts together everything you learned in Level 1: complete sentences, capital letters and end marks, sequence words, and joining words. You will write a short text about <strong>your story and your goals</strong>, and then present it out loud.</p>
<p>Read Elena's text. Each paragraph has a job:</p>
<div class="texto-lectura correo"><div class="co-b"><p class="tit-texto"><strong>My Story, My Goals</strong></p>{model_html}</div></div>
<p>{LN.listen(" ".join(t for _, t in MODEL), "Listen to Elena's text", 0.9)}</p>
<p class="nota-fina">Model text written for this lesson. Elena is an invented person.</p>
{C.caja("tip", "What makes it good", "<p>Every sentence is complete. Elena uses joining words (<em>and, but, because</em>) and sequence words (<em>First, Then, Finally</em>). Her goals have a <strong>date</strong> (<em>by next December</em>) and clear <strong>steps</strong>.</p>")}
{P("Check", "Which sentence is one of Elena's <strong>steps</strong>?", ["I will study one hour every night.", "I grew up in a small town.", "I like my coworkers."], 0,
   {1: "That is part of her story.", 2: "That is about where she is now."}, "<strong>I will study one hour every night.</strong> A step is something she will do.")}"""

    s2 = f"""<p>A good goal is <strong>clear</strong>, has a <strong>date</strong>, and has <strong>steps</strong>. Compare:</p>
{C.tabla("Weak goals and strong goals", ["Weak goal", "Strong goal"], [["I want a better life.", "I want to pass the GED by next December."], ["I want to learn English.", "I want to read a short newspaper article by myself by June."],
        ["I want a good job.", "I want to become a certified nursing assistant in two years."]])}
<p>Plan your own goals in your notebook with this table:</p>
{C.tabla("My goal plan", ["", "My answer"], [["My goal", "<em>(what, and by when)</em>"], ["Why it matters to me", ""], ["Step 1", ""], ["Step 2", ""], ["Step 3", ""], ["Who can help me", ""]])}
{LN.puente('''<p>Frases útiles para escribir sus metas:</p>
<ul>
<li><em>My goal is to…</em> = Mi meta es…</li>
<li><em>I want to… by (date).</em> = Quiero… para (fecha).</li>
<li><em>I will…</em> = Voy a… (para los pasos: <em>I will study every night</em>).</li>
<li><em>It is important to me because…</em> = Es importante para mí porque…</li>
</ul>
<p>Ojo: en inglés se dice <em>I want <strong>to</strong> learn</em>, con <em>to</em>; no <em>I want learn</em>.</p>''')}
{P("Check", "Which goal is the strongest?", ["I will earn my GED by December 2027.", "I want to be better.", "Someday I will study."], 0,
   {1: "Better at what? By when?", 2: "When is someday?"}, "<strong>I will earn my GED by December 2027.</strong> It is clear and has a date.")}"""

    work = taller("en1-82", "My Story, My Goals", "Write six short paragraphs, one or two sentences each: who I am, my story, where I am now, my goals, my steps, and a closing. Use joining words and sequence words.",
                  8, 80, ["and", "but", "because", "so", "first", "then", "finally"],
                  ["I wrote all six parts: who I am, my story, where I am now, my goals, my steps, and a closing.", "Every sentence is complete, with a subject and a verb.",
                   "Every sentence starts with a capital letter and ends with an end mark.", "My goals are clear and have a date.", "I used sequence words for my steps (first, then, finally).",
                   "I used at least two joining words (and, but, because, so).", "I read my text out loud and fixed any run-on sentences."])
    s3 = f"""<p>Now write your text. The workshop counts your sentences and words and shows the joining and sequence words you used. Use the checklist before you finish. Your text is saved only in this browser.</p>
{work}"""

    s4 = f"""<p>The last step is to <strong>present</strong> your text out loud: to your family, your class, or yourself. Use the recorder to practice. Then listen to yourself.</p>
<div class="grabadora" data-nombre="my-story-my-goals"></div>
<p class="fuente">The recording stays on your device. Nothing is sent to any server.</p>
{C.tabla("Tips for your presentation", ["Before", "While you speak", "After"], [["Read your text out loud three times.", "Look up from the paper when you can.", "Listen to your recording."],
        ["Mark the pauses with a slash (/).", "Speak slowly and clearly.", "What will you do better next time?"], ["Practice the hard words.", "Smile: this is your story!", "Record it again if you want."]])}
<fieldset class="tl-lista"><legend>Final project checklist</legend>
<label><input type="checkbox"> I wrote my text with all six parts.</label><label><input type="checkbox"> I checked it with the workshop list.</label>
<label><input type="checkbox"> I practiced reading it out loud three times.</label><label><input type="checkbox"> I recorded myself or presented it to someone.</label>
<label><input type="checkbox"> I copied my text and saved it, or sent it to my teacher.</label></fieldset>"""

    sections = [("s1", "Read a model", s1), ("s2", "Plan your goals", s2), ("s3", "Write your story", s3), ("s4", "Present it", s4)]
    homework = [("Finish your text.", "Complete the six parts and check them with the list."), ("Present it.", "Read your text to someone at home, or record it two times and compare."),
                ("Put it on the wall.", "Copy your goals and your steps on a card. Put it where you will see it every day."),
                ("Check in.", "In one month, read your text again. Did you take your first step?")]
    quiz = [
        ("A strong goal is…", ["clear and has a date", "a wish with no date", "something someone else wants for you"], 0, {1: "Add a date.", 2: "It must be your goal."}, "<strong>Clear, with a date.</strong>"),
        ("Which is a <strong>step</strong> toward a goal?", ["I will study one hour every night.", "I want a better life.", "I grew up in Mexico."], 0, {1: "That is a wish.", 2: "That is your story."}, "<strong>I will study one hour every night.</strong>"),
        ("Which words help you list your steps in order?", ["first, then, finally", "and, but, so", "in, on, at"], 0, {1: "Those join sentences.", 2: "Those tell where and when."}, "<strong>first, then, finally</strong>."),
        ("Which sentence is correct?", ["I want to learn English.", "I want learn English."], 0, {}, "<strong>I want to learn English.</strong>"),
        ("In the model, why did Elena leave school?", ["Her family needed help.", "She moved to Chicago.", "She got a job at a grocery store."], 0, {1: "That was later.", 2: "That is now."}, "<strong>Her family needed help.</strong>"),
        ("What is Elena's first goal?", ["to pass the GED by next December", "to work in a factory", "to move to Chicago"], 0, {1: "That was her past.", 2: "That was her past."}, "<strong>To pass the GED by next December.</strong>"),
        ("Before you present, you should…", ["read your text out loud three times", "never look at it again", "make it much longer"], 0, {1: "Practice helps.", 2: "Length is not the goal."}, "<strong>Practice out loud.</strong>"),
        ("While you present, you should…", ["speak slowly and clearly", "read as fast as you can", "look only at the paper"], 0, {1: "Slow down.", 2: "Look up when you can."}, "<strong>Speak slowly and clearly.</strong>"),
        ("Where does your recording go?", ["It stays on your device.", "It is sent to the GED office.", "It is posted online."], 0, {1: "Nothing is sent.", 2: "Nothing is posted."}, "It <strong>stays on your device</strong>."),
        ("The last part of your text is…", ["a closing", "your phone number", "a question"], 0, {1: "This is not a form.", 2: "End with a strong sentence."}, "<strong>A closing</strong>."),
    ]
    rows_r = [
        ("Writing", "My text has six parts, complete sentences, and correct punctuation.", "One part is missing or some sentences need fixing.", "I need help to start (<a href=\"#s1\">review the model</a>)."),
        ("Goals", "My goals are clear, have a date, and have steps.", "My goals are clear but have no date or steps.", "My goals are wishes (<a href=\"#s2\">review section 2</a>)."),
        ("Presenting", "I presented or recorded my text clearly.", "I recorded it, but read too fast.", "I haven't presented it yet (<a href=\"#s4\">section 4</a>)."),
    ]
    closing = "<p>You finished your final project. The last step of Level 1 is the <strong>final check</strong>: 32 questions from all the topics, to see what you know and what to review.</p>"
    glossary = [("Goal", "Something you want to do, with a date."), ("Step", "One action that moves you toward your goal."), ("Present", "Share your work out loud with others."),
                ("Model", "An example to learn from.")]
    connection = ("<p>This is the project that closes Level 1. You will use your reading, writing, and speaking skills to tell your own story.</p>"
                  "<p><strong>What you need:</strong> your notebook, about an hour to write, and a quiet place to record.</p>")
    estd = LN.standards(["L.2.2"], base=["W.3"], fund=["SL.4"])
    return C.pagina_leccion(N, LN.title(N), "Where you come from, where you are going: write it, say it.", ["Writing", "Final project"],
                            ["<strong>Plan</strong> clear goals with dates and steps.", "<strong>Write</strong> a six-part text about your story and your goals.",
                             "<strong>Check</strong> your writing with a list.", "<strong>Present</strong> your text out loud."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("8-3", LN.title("8-3")), glossary, P)


# ---------------------------------------------------------------- practice
def bank_goal():
    items = [("I will pass the GED math test by June 2027.", True), ("I want to be happy.", False), ("I will read one book a month this year.", True), ("Someday I'll get a job.", False),
             ("I will save $50 every week until December.", True), ("I want more money.", False), ("I will finish Level 1 by the end of next month.", True), ("I want to speak better.", False)]
    return [{"enun": f"Is this a strong goal? <em>{g}</em>", "ops": ["yes: it is clear and has a date or a time", "no: it is not clear or has no date"], "ok": 0 if ok else 1, "enOrden": True,
             "exp": ("<strong>Yes.</strong> It says what and by when." if ok else "<strong>No.</strong> Make it clear and add a date.")} for g, ok in items]


def bank_part():
    labels = ["who I am", "my story", "where I am now", "my goals", "my steps"]
    items = [("My name is Juan, and I am from Puebla.", 0), ("I came to the U.S. in 2010 and worked in construction.", 1), ("Now I drive a truck for a moving company.", 2),
             ("I want to open my own moving company in five years.", 3), ("First, I will take a small business class at the college.", 4), ("I have two daughters and live in Cicero.", 0),
             ("When I was young, I helped my father on his farm.", 1), ("Today I study English three nights a week.", 2), ("My goal is to get my commercial driver's license by spring.", 3),
             ("Then I will save money for my own truck.", 4)]
    return [{"enun": f"Which part of the final project is this sentence? <em>{s}</em>", "ops": labels, "ok": k, "enOrden": True, "pista": "Past = my story; now = where I am; future wish = goal; action = step.",
             "exp": f"It is <strong>{labels[k]}</strong>."} for s, k in items]


def bank_fix():
    items = [("i want to pass the GED", "I want to pass the GED."), ("My goal is to be a nurse I will study hard.", "My goal is to be a nurse, so I will study hard."),
             ("I want learn to drive.", "I want to learn to drive."), ("First I will take a class, then i will find a job.", "First, I will take a class. Then I will find a job."),
             ("Because I want a better job.", "I study because I want a better job."), ("In two years. I want to be a cook.", "In two years, I want to be a cook.")]
    return [{"enun": f"Which is the correct way to write it? <em>{bad}</em>", "ops": [ok, bad], "ok": 0, "exp": f"<strong>{ok}</strong>"} for bad, ok in items]


def practice():
    mods = [
        ("goals", "Strong goal or weak goal?", C.om("m1", "Clear, with a date.")),
        ("parts", "Parts of the project", C.om("m2", "Who I am, my story, now, goals, or steps?")),
        ("fix", "Fix the sentence", C.om("m3", "Capital letters, end marks, complete sentences, and no run-ons.")),
    ]
    js = (C.js_datos("GO", bank_goal()) + C.js_datos("PT", bank_part()) + C.js_datos("FX", bank_fix()) +
          'creaBanco("m1", GO);\ncreaBanco("m2", PT);\ncreaBanco("m3", FX);\n')
    return C.pagina_practica(N, LN.title(N), "Three activities · the exercises change every time · two tries on each one", mods, js)


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
