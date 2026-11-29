# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 3 · Lesson 8.1 · Writing to explain: a multi-paragraph text.
The model text is written for this lesson.
Use: python3 tools/build_rla3_8_1.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
import rla34 as K
from build_rla1_7_1 import taller

LN.level(3)
N = "8-1"

MODEL = [("intro", "Many adults go back to school to get their GED, and many of them say the hardest part is not the math or the reading: it is finding the time. With a job, a family, and a home to run, an hour of study can feel impossible. Three habits can make it easier: a fixed schedule, short study sessions, and a support team."),
         ("body", "The first habit is a fixed schedule. When study time is written on the calendar, like a doctor's appointment, it is harder to skip. For example, a student who works days can study from 8:00 to 8:45 every night after the children are in bed."),
         ("body", "The second habit is to study in short sessions. Twenty or thirty minutes of focused work is better than three tired hours on Sunday. A short session fits on a lunch break or on the bus, and the brain remembers more when practice is spread out over the week."),
         ("body", "The third habit is building a support team. A partner can take care of dinner twice a week, a friend can quiz you on vocabulary, and a teacher can tell you which lessons to review. Studying alone is hard; studying with help is easier."),
         ("concl", "Finding time to study is a challenge, but it is not impossible. With a schedule, short sessions, and people who support you, an hour a day becomes a habit, and a habit becomes a diploma.")]


def lesson():
    P = C.Practicas()
    lab = {"intro": "Introduction", "body": "Body paragraph", "concl": "Conclusion"}
    model = "".join(f'<p><span class="sb sb-{"s" if k == "intro" else ("a" if k == "body" else "d")}" data-t="{lab[k]}">{t}</span></p>' for k, t in MODEL)
    s1 = f"""<p>An <strong>explanatory</strong> (or informative) text teaches the reader about a topic: how something works, why something happens, or how to do something. In Level 2 you wrote one paragraph. Now you will write several, organized like this:</p>
{C.tabla("The shape of an explanatory text", ["Part", "What it does"], [["<strong>Introduction</strong>", "Hooks the reader, introduces the topic, and ends with a <strong>thesis</strong>: one sentence with the main idea and the points you will explain."],
        ["<strong>Body paragraphs</strong> (usually 2 or 3)", "Each one explains <strong>one</strong> point from the thesis, with a topic sentence, details, and examples."], ["<strong>Conclusion</strong>", "Restates the main idea in new words and ends with a final thought."]])}
<p><button type="button" class="btn-sec" id="btn-m81" aria-pressed="false">Show the parts of the model</button></p>
<div class="articulo lectura-sub" id="m81"><p><strong>Making Time to Study</strong></p>{model}</div>
<script>(function(){{var b=document.getElementById("btn-m81"),t=document.getElementById("m81");b.addEventListener("click",function(){{var on=t.classList.toggle("sub-on");b.setAttribute("aria-pressed",on?"true":"false");b.textContent=on?"Hide the parts":"Show the parts of the model";}});}})();</script>
<p class="nota-fina">Model written for this lesson.</p>
{P("Check", "Which sentence is the <strong>thesis</strong> of the model?", ["Three habits can make it easier: a fixed schedule, short study sessions, and a support team.", "Many adults go back to school to get their GED.", "Studying alone is hard; studying with help is easier."], 0,
   {1: "That is the hook.", 2: "That ends a body paragraph."}, "It gives the main idea and the <strong>three points</strong>.")}"""

    s2 = f"""<p>A good thesis is like a map: it tells the reader where the text will go. The body paragraphs follow the map in the same order.</p>
{C.tabla("From thesis to body", ["Thesis point", "Topic sentence of the body paragraph"], [["a fixed schedule", "<em>The first habit is a fixed schedule.</em>"], ["short study sessions", "<em>The second habit is to study in short sessions.</em>"],
        ["a support team", "<em>The third habit is building a support team.</em>"]])}
<p>Inside each body paragraph, use the <strong>TEE</strong> pattern: <strong>T</strong>opic sentence → <strong>E</strong>xplanation → <strong>E</strong>xample.</p>
{C.caja("tip", "Transitions between paragraphs", "<p>Connect the paragraphs: <em>The first…, The second…, Finally,…</em> · <em>Another way…</em> · <em>In addition,…</em> · <em>Most important,…</em> And for the conclusion: <em>In short,… · For these reasons,… · Overall,…</em></p>")}
{LN.puente('''<p>En inglés académico, la tesis va casi siempre al <strong>final de la introducción</strong>, y cada párrafo empieza con su idea principal. En español a veces se «da la vuelta» antes de llegar a la idea; en inglés se prefiere ir directo: primero la idea, después la explicación.</p>''')}
{P("Check", "In TEE, what comes right after the topic sentence?", ["an explanation", "the conclusion", "a new topic"], 0, {1: "No.", 2: "No."}, "<strong>Explanation</strong>, then an example.")}"""

    work = taller("en3-81", "My explanatory text", "Choose one topic: How to save money on groceries · How to prepare for a job interview · How to help a child with homework · A topic you know well. Write an introduction with a thesis (three points), three body paragraphs (one point each), and a conclusion.",
                  12, 250, ["first", "second", "third", "finally", "for example", "in addition", "another", "in short", "for these reasons"],
                  ["My introduction ends with a thesis that names three points.", "Each body paragraph explains one point, in the same order as the thesis.", "Each body paragraph has a topic sentence, an explanation, and an example.",
                   "I used transitions between paragraphs.", "My conclusion restates the main idea in new words.", "I checked for fragments, run-ons, and commas.", "My language is formal: no slang or text abbreviations."])
    s3 = f"""<p>Plan first: write your thesis and the three topic sentences in your notebook. Then write the whole text here. The workshop counts your sentences and words and saves your text in this browser.</p>
{work}"""

    sections = [("s1", "The shape of an explanatory text", s1), ("s2", "Thesis, body, and TEE", s2), ("s3", "Write your explanatory text", s3)]
    homework = [("Finish.", "Finish your explanatory text. Read it out loud with the 🔊 button and check the list."), ("Outline.", "Before writing, make an outline: thesis + three topic sentences."),
                ("Peer review.", "Ask someone to read your text. Can they name your three points?"), ("Model.", "Find an article that explains something. Underline its thesis and its topic sentences.")]
    quiz = [
        ("An explanatory text…", ["teaches the reader about a topic", "tells a made-up story", "attacks the other side"], 0, {1: "That is a narrative.", 2: "No."}, "It <strong>teaches</strong>."),
        ("The thesis usually goes…", ["at the end of the introduction", "in the middle of the conclusion", "in the title only"], 0, {1: "No.", 2: "No."}, "At the <strong>end of the introduction</strong>."),
        ("A good thesis…", ["names the main idea and the points", "asks a question", "tells a joke"], 0, {1: "No.", 2: "No."}, "Main idea + <strong>points</strong>."),
        ("Each body paragraph explains…", ["one point from the thesis", "all the points", "a new topic"], 0, {1: "No.", 2: "No."}, "<strong>One</strong> point."),
        ("TEE means…", ["topic sentence, explanation, example", "title, end, edit", "text, essay, email"], 0, {1: "No.", 2: "No."}, "Topic sentence, Explanation, Example."),
        ("The conclusion should…", ["restate the main idea in new words", "add a new point", "copy the thesis word for word"], 0, {1: "No new points.", 2: "Use new words."}, "<strong>Restate</strong> in new words."),
        ("Which is a transition between paragraphs?", ["In addition,", "Because", "The"], 0, {1: "That joins clauses.", 2: "No."}, "<strong>In addition,</strong>"),
        ("In the model, how many habits are explained?", ["three", "two", "five"], 0, {1: "No.", 2: "No."}, "<strong>three</strong>."),
        ("The body paragraphs should follow…", ["the same order as the thesis", "any order"], 0, {}, "The <strong>same order</strong>."),
        ("What should you do before writing?", ["make a plan or outline", "nothing", "write the conclusion first"], 0, {1: "No.", 2: "No."}, "Make a <strong>plan</strong>."),
    ]
    rows_r = [("Structure", "My text has an introduction, body paragraphs, and a conclusion.", "Some parts are missing.", "Not yet (<a href=\"#s1\">review section 1</a>)."),
              ("Thesis", "My thesis names my points, and my body follows it.", "My thesis is unclear.", "Not yet (<a href=\"#s2\">review section 2</a>)."),
              ("Paragraphs", "Each body paragraph uses TEE.", "Some do.", "Not yet (<a href=\"#s2\">review section 2</a>).")]
    closing = "<p>You can explain a topic in several paragraphs. Next: your final project, a short <strong>argument</strong> with evidence.</p>"
    glossary = [("Explanatory text", "A text that teaches the reader about a topic."), ("Thesis", "The sentence with the main idea of the whole text."),
                ("Body paragraph", "A paragraph that explains one point of the thesis."), ("TEE", "Topic sentence, explanation, example.")]
    connection = "<p>Topic 8 puts everything together in writing. Today: an explanatory text of several paragraphs.</p><p><strong>What you need:</strong> your notebook and about an hour to write.</p>"
    estd = LN.standards(["W.2", "W.3", "L.1.9"])
    return C.pagina_leccion(N, LN.title(N), "From one paragraph to a full text.", ["Writing"],
                            ["<strong>Write</strong> a thesis that names your points.", "<strong>Organize</strong> body paragraphs with TEE.", "<strong>Write</strong> a complete explanatory text of five paragraphs."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("8-2", LN.title("8-2")), glossary, P)


def practice():
    b1 = K.mc([("Topic: <em>staying healthy on a budget</em>. Best thesis:", "You can stay healthy on a budget by cooking at home, walking every day, and using free clinics.", ["Health is important, and money is important too, for every family.", "Many people want to stay healthy and save money at the same time."], "It names three points."),
               ("Topic: <em>how to prepare for a job interview</em>. Best thesis:", "To prepare for an interview, research the company, practice your answers, and plan your trip.", ["Interviews make many people nervous, even when they are ready.", "I had an interview once, and it went better than I expected."], "Three clear points."),
               ("Topic: <em>why people move to cities</em>. Best thesis:", "People move to cities for jobs, schools, and services.", ["Cities are big and full of people.", "Chicago is a big city in Illinois."], "Main idea + points."),
               ("Topic: <em>how to save on electricity</em>. Best thesis:", "Families can lower their electric bill by using LED bulbs, unplugging devices, and washing clothes in cold water.", ["Electricity costs money, and every family has to pay a bill each month.", "My bill was high last month, and I don't know why it went up so much."], "Specific points.")], "Main idea + the points you will explain.")
    b2 = [K.order("Paragraph about short study sessions", "Put the sentences in TEE order.", ["The second habit is to study in short sessions.", "Twenty minutes of focused work is better than three tired hours.", "For example, you can review vocabulary on the bus to work."]),
          K.order("Paragraph about cooking at home", "Put the sentences in TEE order.", ["Cooking at home is the first way to eat well on a budget.", "Restaurant meals cost more and often have more salt and fat.", "For example, a pot of beans and rice can feed a family for two days."]),
          K.order("The parts of an explanatory text", "Put the parts in order.", ["Hook", "Thesis", "First body paragraph", "Second body paragraph", "Third body paragraph", "Conclusion"])]
    kinds = ["introduction", "body paragraph", "conclusion"]
    items = [("In short, a little planning can turn an interview from scary to successful.", 2), ("Have you ever walked into an interview with your hands shaking?", 0),
             ("The first step is to research the company.", 1), ("For these reasons, small changes at home can make a big difference in your bill.", 2),
             ("Every month, many families open their electric bill and wonder why it is so high.", 0), ("Another way to save is to unplug devices you are not using.", 1)]
    b3 = K.labels([(f"Where does this sentence belong? <em>{s}</em>", k, f"<strong>{kinds[k]}</strong>.") for s, k in items], kinds)
    return K.practice(N, [("thesis", "Choose the best thesis", "Main idea + points.", "om", b1), ("tee", "Put it in order", "TEE and the parts of the text.", "order", b2),
                          ("where", "Introduction, body, or conclusion?", "Where does it belong?", "om", b3)])


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
