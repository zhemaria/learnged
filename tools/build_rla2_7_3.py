# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 2 · Lesson 7.3 · Transitions: writing a paragraph that flows.
Use: python3 tools/build_rla2_7_3.py
"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
from build_rla1_7_1 import taller

LN.level(2)
N = "7-3"

TR = [("add an idea", "also, in addition, another, besides"), ("give an example", "for example, for instance, such as"), ("show order", "first, second, next, then, finally"),
      ("show contrast", "but, however, on the other hand, although"), ("show cause or result", "because, so, as a result, therefore"), ("conclude", "in short, overall, for these reasons")]
# sentence with ___, right, wrong, purpose
ITEMS = [("The rent is high. ___, the apartment is close to my job.", "However", ["For example", "First"], "contrast"),
         ("I like this job. ___, the hours are flexible.", "For one thing", ["However", "Finally"], "first reason"),
         ("The bus was late. ___, I missed my appointment.", "As a result", ["For example", "In addition"], "result"),
         ("Exercise is good for you. ___, it helps you sleep better.", "In addition", ["However", "As a result"], "add an idea"),
         ("Many fruits are cheap in summer. ___, watermelons cost very little in July.", "For example", ["However", "Finally"], "example"),
         ("___, mix the flour and the eggs. Then add the milk.", "First", ["However", "As a result"], "order"),
         ("He studied hard. ___, he passed the test.", "Therefore", ["For example", "On the other hand"], "result"),
         ("Living in the city is exciting. ___, it can be expensive.", "On the other hand", ["For example", "In addition"], "contrast"),
         ("We visited the museum, the park, and the lake. ___, we went home tired but happy.", "Finally", ["For example", "However"], "order"),
         ("___, a library card gives you many free services.", "In short", ["For example", "However"], "conclude")]


def lesson():
    P = C.Practicas()
    s1 = f"""<p><strong>Transitions</strong> are words and phrases that connect sentences and ideas. They show the reader how one idea relates to the next, so the paragraph <strong>flows</strong>. Compare:</p>
<p class="oracion-ej" style="background:#fff8e1">I want to move. My apartment is small. The rent went up. There is a nice apartment near my job. It has two bedrooms.</p>
<p class="oracion-ej" style="background:#e8f5e9">I want to move <strong>for two reasons</strong>. <strong>First</strong>, my apartment is small. <strong>In addition</strong>, the rent went up. <strong>Luckily</strong>, there is a nice apartment near my job, <strong>and</strong> it has two bedrooms.</p>
{C.tabla("Transitions and their jobs", ["To…", "Use…"], [[a, f"<em>{b}</em>"] for a, b in TR])}
{P("Check", "Which transition shows <strong>contrast</strong>?", ["however", "for example", "in addition"], 0, {1: "That gives an example.", 2: "That adds an idea."}, "<strong>however</strong>.")}"""

    s2 = f"""<p>Choose the transition by the <strong>relationship</strong> between the ideas:</p>
{C.ejemplo("The job pays well. ___, it is far from home.", [("1", "What is the relationship? The second idea is a <strong>problem</strong>, the opposite of good news: contrast."),
        ("2", "Contrast transitions: however, but, on the other hand."), ("3", "<strong>The job pays well. However, it is far from home.</strong>")])}
{C.caja("ojo", "Punctuation", "<p>When a transition starts a sentence, put a <strong>comma</strong> after it: <em>However, it is far.</em> <em>For example, …</em> <em>As a result, …</em> Short joining words like <em>and, but, so</em> join two sentences with a comma <strong>before</strong> them: <em>It pays well, but it is far.</em></p>")}
{LN.puente('''<p>Equivalencias útiles: <em>however</em> = sin embargo; <em>therefore</em> = por lo tanto; <em>in addition</em> = además; <em>for example</em> = por ejemplo; <em>as a result</em> = como resultado, por eso; <em>on the other hand</em> = por otro lado; <em>although</em> = aunque. Ojo: <em>actually</em> no es «actualmente» (Lección 2.3).</p>''')}
{P("Check", "Choose: <em>I studied every night. ___, I passed the GED math test.</em>", ["As a result", "However", "For example"], 0,
   {1: "Passing is not the opposite of studying.", 2: "It isn't an example."}, "<strong>As a result</strong>: passing is the result of studying.")}"""

    s3 = f"""<p>Here is a complete paragraph with all the parts and transitions. Read it, and notice how the transitions guide you.</p>
<div class="texto-lectura"><p>Learning English as an adult is hard, but it is worth it. <strong>First</strong>, it opens doors at work. I can talk with customers and read the safety rules. <strong>In addition</strong>, it helps my family. <strong>For example</strong>, I can now talk with my son's teacher without an interpreter. <strong>Of course</strong>, there are difficult days, when I am tired after work and the words don't come. <strong>However</strong>, every small step makes me prouder. <strong>In short</strong>, learning English has changed my life, one word at a time.</p></div>
<p class="nota-fina">Model paragraph written for this lesson.</p>
{P("Check", "What does “Of course, there are difficult days” do in the paragraph?", ["It admits a problem before answering it with “However.”", "It is the topic sentence.", "It gives an example."], 0,
   {1: "The topic sentence is the first one.", 2: "It isn't an example of an advantage."}, "It <strong>admits a problem</strong>; then <em>However</em> answers it. This makes the paragraph stronger.")}"""

    work = taller("en2-73", "My paragraph with transitions", "Write a paragraph about something that changed your life (a move, a job, a person, a decision). Use a topic sentence, three supporting sentences, and a closing sentence. Use at least four different transitions.",
                  6, 80, ["first", "second", "also", "in addition", "for example", "however", "on the other hand", "as a result", "therefore", "finally", "in short", "because"],
                  ["My topic sentence has a controlling idea.", "I have at least three supporting sentences with details.", "I used at least four different transitions.",
                   "I put a comma after transitions at the start of a sentence.", "My closing sentence restates the idea or gives a final thought.", "I checked capitals, end marks, and run-ons."])
    s4 = f"""<p>Now write your own paragraph. The workshop shows the transitions you use.</p>
{work}"""

    sections = [("s1", "What are transitions?", s1), ("s2", "Choose the right transition", s2), ("s3", "A model paragraph", s3), ("s4", "Write a paragraph that flows", s4)]
    homework = [("Finish your paragraph.", "Complete the paragraph in section 4 and check the list."), ("Add transitions.", "Rewrite this with transitions: <em>I like my job. The pay is good. My boss is fair. The bus ride is long.</em>"),
                ("Find them.", "In an article, circle five transitions. What job does each one do?"), ("Share it.", "Copy your paragraph and send it to your teacher or a family member.")]
    quiz = [
        ("Transitions…", ["connect ideas and show how they relate", "are always at the end of a paragraph"], 0, {}, "They <strong>connect ideas</strong>."),
        ("Which transition adds an idea?", ["in addition", "however", "as a result"], 0, {1: "Contrast.", 2: "Result."}, "<strong>in addition</strong>."),
        ("Which transition gives an example?", ["for example", "therefore", "finally"], 0, {1: "Result.", 2: "Order."}, "<strong>for example</strong>."),
        ("Which transition shows a result?", ["therefore", "however", "for instance"], 0, {1: "Contrast.", 2: "Example."}, "<strong>therefore</strong>."),
        ("Choose: <em>The store is cheap. ___, it is always crowded.</em>", ["However", "For example", "First"], 0, {1: "Not an example.", 2: "Not order."}, "<strong>However</strong>: contrast."),
        ("Where does the comma go?", ["However, the rent is high.", "However the rent, is high."], 0, {}, "<strong>After</strong> the transition."),
        ("Which transition concludes?", ["in short", "first", "for example"], 0, {1: "That starts a list.", 2: "That gives an example."}, "<strong>in short</strong>."),
        ("<em>However</em> means…", ["sin embargo", "además"], 0, {}, "<strong>sin embargo</strong>."),
        ("<em>Therefore</em> means…", ["por lo tanto", "por ejemplo"], 0, {}, "<strong>por lo tanto</strong>."),
        ("Why use transitions?", ["So the paragraph flows and the reader follows the ideas", "To make the paragraph longer"], 0, {}, "So the paragraph <strong>flows</strong>."),
    ]
    rows_r = [
        ("Kinds of transitions", "I know transitions to add, give examples, order, contrast, show results, and conclude.", "I know some kinds.", "I am not sure (<a href=\"#s1\">review section 1</a>)."),
        ("Choosing", "I choose the transition by the relationship between ideas.", "I sometimes choose the wrong one.", "I use only and (<a href=\"#s2\">review section 2</a>)."),
        ("Writing", "My paragraph flows, with four or more transitions and correct commas.", "I used a few transitions.", "I need help (<a href=\"#s4\">practice section 4</a>)."),
    ]
    closing = "<p>You finished Topic 7: you can write a complete paragraph that flows. In Topic 8, the last of Level 2, you will read texts from work (emails, memos, graphs), write your final project, and take the Level 2 final check.</p>"
    glossary = [("Transition", "A word or phrase that connects ideas: however, for example, as a result."), ("Flow", "When sentences connect smoothly and the reader can follow easily.")]
    connection = ("<p>You can write a complete paragraph. Today you will connect its sentences so it reads smoothly.</p><p><strong>What you need:</strong> your notebook. In section 4 you will write on the screen.</p>")
    estd = LN.standards(["L.1.9", "W.3"], base=["W.2"])
    return C.pagina_leccion(N, LN.title(N), "First, also, however, as a result: connect your ideas.", ["Writing", "The paragraph"],
                            ["<strong>Know</strong> the jobs of common transitions.", "<strong>Choose</strong> the right transition for the relationship between ideas.",
                             "<strong>Punctuate</strong> transitions correctly.", "<strong>Write</strong> a paragraph that flows."],
                            estd, connection, sections, homework, quiz, rows_r, closing,
                            (None, 'Next: Topic 8 · Reading at work (graphs, emails, memos) and final project (coming soon). <a href="./">All Level 2 lessons</a>'), glossary, P)


# ---------------------------------------------------------------- practice
def bank_choose():
    return [{"enun": f"Choose the transition: <em>{s}</em>", "ops": [ok] + w, "ok": 0, "pista": "What is the relationship: add, example, order, contrast, result, or conclusion?",
             "exp": s.replace("___", f"<strong>{ok}</strong>") + f" ({k})"} for s, ok, w, k in ITEMS]


def bank_job():
    labels = ["add an idea", "give an example", "show order", "show contrast", "show a result"]
    items = [("in addition", 0), ("also", 0), ("for instance", 1), ("such as", 1), ("next", 2), ("finally", 2), ("however", 3), ("on the other hand", 3), ("therefore", 4), ("as a result", 4)]
    return [{"enun": f"What job does <strong class=\"grande\">{w}</strong> do?", "ops": labels, "ok": k, "enOrden": True, "pista": "Think of a sentence that uses it.", "exp": f"<strong>{w}</strong>: {labels[k]}."} for w, k in items]


def bank_comma():
    items = [("However, the store was closed.", "However the store, was closed."), ("For example, rice is cheap.", "For example rice, is cheap."),
             ("As a result, we were late.", "As a result we, were late."), ("It was cold, but we went out.", "It was cold but, we went out."),
             ("In short, the trip was great.", "In short the trip, was great."), ("I was tired, so I went to bed.", "I was tired so, I went to bed.")]
    return [{"enun": "Which is punctuated correctly?", "ops": [ok, bad], "ok": 0, "exp": f"<strong>{ok}</strong>"} for ok, bad in items]


def practice():
    mods = [
        ("choose", "Choose the transition", C.om("m1", "Find the relationship between the ideas.")),
        ("job", "What job does it do?", C.om("m2", "Add, example, order, contrast, or result?")),
        ("comma", "Commas with transitions", C.om("m3", "A comma after a transition at the start of a sentence.")),
    ]
    js = (C.js_datos("CH", bank_choose()) + C.js_datos("JO", bank_job()) + C.js_datos("CO", bank_comma()) +
          'creaBanco("m1", CH);\ncreaBanco("m2", JO);\ncreaBanco("m3", CO);\n')
    return C.pagina_practica(N, LN.title(N), "Three activities · the exercises change every time · two tries on each one", mods, js)


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
