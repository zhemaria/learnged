# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 4 · Lesson 7.1 · The extended response: the prompt and the two texts.
Texts and sources: tools/er_en.py. GED facts: GED Testing Service, ged.com (45 minutes for the extended response), consulted November 2026.
Use: python3 tools/build_rla4_7_1.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
import rla34 as K
import er_en as E

LN.level(4)
N = "7-1"


def lesson():
    P = C.Practicas()
    s1 = f"""<p>The <strong>extended response</strong> (the GED essay) is part of the RLA test. You get about <strong>45 minutes</strong> to read two texts that take opposite positions on an issue and write a response that explains <strong>which position is better supported</strong>. It is scored on three traits:</p>
{E.rubric_table(C)}
<p>Each trait gets 0, 1, or 2 points (6 in total), and the score counts double in your RLA result. A strong response is usually <strong>four or five paragraphs</strong>, often 300 to 500 words, but quality matters more than length.</p>
{C.caja("ojo", "The most common mistake", "<p>Writing about <strong>your own opinion</strong> on the topic. The prompt never asks what you think about libraries, school uniforms, or taxes. It asks which <strong>argument</strong> is better supported, based on the evidence in the texts.</p>")}
{P("Check", "What does the extended response ask you to do?", ["decide which position is better supported, using both texts", "give your personal opinion on the topic", "summarize only the first text"], 0,
   {1: "Not your opinion.", 2: "Both texts."}, "Analyze <strong>both</strong> texts.")}"""

    s2 = f"""<p>Here is a complete practice set: the prompt and two texts. You will use them in Lessons 7.1, 7.2, and 7.3.</p>
{E.texts_html()}
{C.caja("tip", "Read like a grader", "<p>As you read, mark in your notebook: <strong>C</strong> next to each claim, <strong>E</strong> next to evidence (and write the kind: statistic, expert, example, personal story), and <strong>?</strong> next to weak reasoning (assumptions, fallacies).</p>")}
{P("Check", "What is the claim of Text 2?", ["Brookfield should keep library fines.", "Libraries should be fine-free.", "Libraries should close on weekends."], 0, {1: "That is Text 1.", 2: "Not discussed."}, "Paragraph 1 of Text 2.")}"""

    s3 = f"""<p>Now evaluate each text with the tools from Level 3 (Topic 7) and Lesson 6.3.</p>
{C.tabla("Evaluating the two texts", ["", "Text 1 (fine-free)", "Text 2 (keep fines)"], [["Claim", "Libraries should end fines.", "Brookfield should keep fines."],
        ["Strongest evidence", "Chicago 2019: returns up 240% in the first weeks, according to the library commissioner.", "$95,000 in fines paid for summer programs and books."],
        ["Other evidence", "Blocked cards concentrate in low-income neighborhoods (stated generally, no numbers).", "The author's childhood story about paying fines."],
        ["Weak reasoning", "Says fines are a small part of budgets, but gives no figure.", "Slippery slope in paragraph 4; either-or in paragraph 2 (taxpayers or children lose); one personal story as proof."],
        ["Other side", "Answers the money concern (paragraph 4).", "Does not answer the argument about returns or low-income families."]])}
<p><strong>Likely verdict:</strong> Text 1 is better supported: it uses a real, specific result from a large city and answers the other side; Text 2 relies on a personal story and a slippery slope. (Text 2's $95,000 figure is real evidence, and a good response says so.)</p>
{LN.puente('''<p>Palabras de la consigna: <em>analyze</em> = analizar; <em>determine</em> = determinar, decidir; <em>position</em> = postura; <em>better supported</em> = mejor fundamentada; <em>relevant and specific evidence</em> = evidencia pertinente y concreta. Si usted ya practicó la respuesta extendida en el camino en español, la tarea es exactamente la misma.</p>''')}
{P("Check", "Which fallacy appears in paragraph 4 of Text 2?", ["slippery slope", "ad hominem", "bandwagon"], 0, {1: "It doesn't attack a person.", 2: "It doesn't say everyone does it."}, "<em>they will stop following other rules too</em>.")}"""

    sections = [("s1", "What the extended response asks", s1), ("s2", "The prompt and the two texts", s2), ("s3", "Evaluate the texts", s3)]
    homework = [("Mark the texts.", "Copy the two texts (or print the page) and mark C, E, and ? as in section 2."), ("Your verdict.", "Write one sentence: which text is better supported, and the two main reasons."),
                ("Fair to both.", "Write one sentence about a strength of Text 2."), ("Vocabulary.", "Learn the words of the prompt: analyze, determine, position, relevant, specific.")]
    quiz = [
        ("How long is the extended response?", ["about 45 minutes", "10 minutes", "2 hours"], 0, {1: "No.", 2: "No."}, "<strong>45 minutes</strong>."),
        ("How many traits is the response scored on?", ["three", "five", "one"], 0, {1: "No.", 2: "No."}, "<strong>three</strong>."),
        ("Each trait is worth…", ["0 to 2 points", "0 to 10 points", "1 point"], 0, {1: "No.", 2: "No."}, "<strong>0 to 2</strong>."),
        ("Trait 1 is about…", ["argument and use of evidence", "spelling only", "handwriting"], 0, {1: "That is part of Trait 3.", 2: "No."}, "Argument and evidence."),
        ("Trait 3 is about…", ["clarity and conventions", "the length of the texts"], 0, {}, "Clarity and conventions."),
        ("The most common mistake is…", ["writing your own opinion on the topic", "using transitions", "quoting the texts"], 0, {1: "That helps.", 2: "That helps."}, "Opinion instead of analysis."),
        ("Text 1's strongest evidence is…", ["the Chicago returns result", "the author's childhood", "$95,000 in fines"], 0, {1: "That is Text 2.", 2: "That is Text 2."}, "Chicago, 2019."),
        ("Text 2's personal story is…", ["weak evidence: one case", "a statistic"], 0, {}, "One case."),
        ("Which text answers the other side?", ["Text 1", "Text 2"], 0, {}, "Paragraph 4 of Text 1."),
        ("A strong response uses evidence from…", ["both texts", "only the stronger text"], 0, {}, "<strong>Both</strong>."),
    ]
    rows_r = [("The task", "I know exactly what the prompt asks.", "Mostly.", "Not yet (<a href=\"#s1\">review section 1</a>)."),
              ("Reading", "I mark claims, evidence, and weak reasoning in both texts.", "In one text.", "Not yet (<a href=\"#s2\">review section 2</a>)."),
              ("Evaluating", "I can say which text is better supported and why.", "Partly.", "Not yet (<a href=\"#s3\">review section 3</a>).")]
    closing = "<p>You have read and evaluated the texts. Next lesson: <strong>plan and write</strong> your response.</p>"
    glossary = [("Extended response", "The GED essay: about 45 minutes to analyze two arguments."), ("Prompt", "The instructions for a writing task."), ("Trait", "One of the three areas the response is scored on.")]
    connection = "<p>Topic 7 is the GED essay, in three steps: read and evaluate (today), plan and write, revise and score.</p><p><strong>What you need:</strong> your notebook and about an hour.</p>"
    estd = LN.standards(["R.9.3", "R.8.3", "R.8.5", "W.1"], base=["W.2"])
    return C.pagina_leccion(N, LN.title(N), "Read the prompt, read the texts, judge the evidence.", ["Reading", "Extended response"],
                            ["<strong>Explain</strong> what the extended response asks and how it is scored.", "<strong>Read</strong> two opposing texts like a grader.", "<strong>Decide</strong> which position is better supported."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("7-2", LN.title("7-2")), glossary, P)


def practice():
    kinds = ["claim", "evidence", "weak reasoning"]
    items = [("Libraries should be fine-free.", 0), ("Returns increased by 240% in the first weeks.", 1), ("Brookfield should not follow them.", 0), ("Last year our library collected about $95,000 in fines.", 1),
             ("I paid my own library fines with my allowance, and I never forgot to return a book again.", 2), ("They will stop following other rules too.", 2), ("Either taxpayers will pay more or the children will lose those programs.", 2),
             ("Libraries can still charge for items that are never returned.", 1)]
    b1 = K.labels([(f"<em>{s}</em>", k, f"<strong>{kinds[k]}</strong>.") for s, k in items], kinds, "C, E, or ?")
    b2 = K.mc([("Which text cites a source by name?", "Text 1 (the Chicago library commissioner)", ["Text 2 (the author's allowance)", "Neither text"], "A named source."),
               ("Which is a strength of Text 2?", "It gives a specific figure: $95,000 used for children's programs.", ["Its slippery slope about other rules in paragraph 4.", "It answers Howard's argument about returns in Chicago."], "Be fair."),
               ("Which is a weakness of Text 1?", "It says fines are a small part of budgets but gives no number.", ["It uses no evidence at all, only the author's opinion.", "It attacks Mr. Cole personally instead of his reasons."], "Unsupported detail."),
               ("Why is the either-or in Text 2 weak?", "There may be other ways to pay for the programs.", ["Because taxes are always bad for every city budget.", "Because children don't read books during the summer."], "False choice."),
               ("Overall, which text is better supported?", "Text 1, because of specific results and an answer to the other side", ["Text 2, because it includes a personal story from childhood", "Neither, because both texts mention money and budgets"], "Verdict.")], "Use the texts in the lesson.")
    return K.practice(N, [("mark", "Claim, evidence, or weak reasoning?", "Mark the texts.", "om", b1), ("judge", "Judge the texts", "Strengths and weaknesses.", "om", b2)],
                      "Two activities · the exercises change every time · two tries on each one")


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
