# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 4 · Lesson 7.2 · Planning and writing the response.
Texts: tools/er_en.py. The model paragraphs are written for this lesson.
Use: python3 tools/build_rla4_7_2.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
import rla34 as K
import er_en as E
from build_rla1_7_1 import taller

LN.level(4)
N = "7-2"


def lesson():
    P = C.Practicas()
    s1 = f"""<p>Spend the first <strong>10 minutes</strong> planning. A plan saves time and keeps your response organized (Trait 2). Use this five-paragraph plan:</p>
{C.tabla("A plan for the extended response", ["Paragraph", "What to write", "Sentence starters"], [["1. Introduction", "the issue, the two positions, and your <strong>thesis</strong>: which is better supported and why (two reasons)", "<em>The two texts disagree about… Although both authors…, Text 1 is better supported because…</em>"],
        ["2. Reason 1", "the strongest evidence of the better text, and why it works", "<em>First, Text 1 cites… This is strong evidence because…</em>"],
        ["3. Reason 2", "a weakness of the other text (fallacy, weak evidence)", "<em>In contrast, Text 2 relies on… This is weak because…</em>"],
        ["4. Fairness", "admit a strength of the weaker text, then explain why it is not enough", "<em>It is true that Text 2… However,…</em>"], ["5. Conclusion", "restate your verdict in new words", "<em>Overall, … For these reasons, …</em>"]])}
{P("Check", "Where does the thesis go?", ["at the end of the introduction", "in the conclusion only", "in the middle of paragraph 3"], 0, {1: "It should come first.", 2: "No."}, "In the <strong>introduction</strong>.")}"""

    s2 = f"""<p>Read a model introduction and a model body paragraph for the library texts.</p>
{K.text(["<strong>Introduction.</strong> Should public libraries charge fines for late books? Denise Howard, a library director, argues that libraries should be fine-free, while Martin Cole, a city council member, argues that Brookfield should keep its fines. Although both authors care about the library's services, Howard's position is better supported, because she offers a specific, real result and fairly answers the other side, while Cole relies mostly on a personal story and a prediction with no evidence."], "Model written for this lesson.")}
{K.text(["<strong>Body paragraph.</strong> First, Howard supports her claim with a specific result from a large city. She explains that after the Chicago Public Library ended fines in 2019, returns increased by 240% in the first weeks, according to the library commissioner. This evidence is relevant because it measures exactly what fines are supposed to do: get books back. It also comes from a named official source, which makes it more reliable than an opinion. In contrast, Cole offers no evidence that fines make people return books on time; he only tells us that he returned books after paying fines as a child, which is one case and cannot prove what will happen in a whole city."], "Model written for this lesson.")}
{C.caja("tip", "The body paragraph recipe", "<p><strong>Point</strong> (topic sentence) → <strong>Evidence</strong> (quote or paraphrase, with the source) → <strong>Explain</strong> (why it is strong or weak: relevant? specific? reliable? enough?) → <strong>Compare</strong> (one sentence about the other text).</p>")}
{P("Check", "Which sentence in the body paragraph <strong>explains</strong> the evidence?", ["This evidence is relevant because it measures exactly what fines are supposed to do.", "First, Howard supports her claim with a specific result.", "She explains that after the Chicago Public Library ended fines…"], 0,
   {1: "That is the point.", 2: "That is the evidence."}, "<em>This evidence is relevant because…</em>")}"""

    work = taller("en4-72", "My extended response: library fines", "Use the plan: introduction with thesis, two body paragraphs with evidence from both texts, a paragraph that is fair to the weaker text, and a conclusion. Don't give your own opinion about fines: analyze the arguments.",
                  15, 300, ["first", "in contrast", "however", "while", "although", "this shows", "it is true that", "for these reasons", "overall", "according to"],
                  ["My introduction names both positions and states which is better supported.", "Each body paragraph has a point, evidence, explanation, and comparison.", "I used evidence from both texts, with quotation marks for exact words.",
                   "I was fair to the weaker text.", "My conclusion restates my verdict in new words.", "I did not give my own opinion about library fines.", "I used formal language and checked my sentences and punctuation."])
    s3 = f"""<p>Now write your own response to the library texts. Use the timer if you want to practice under test conditions. Your text is saved in this browser.</p>
<details class="transc"><summary>Show the prompt and the texts again</summary>{E.texts_html()}</details>
{E.TIMER}
{work}"""

    sections = [("s1", "Plan in ten minutes", s1), ("s2", "Model paragraphs", s2), ("s3", "Write your response", s3)]
    homework = [("Finish.", "Finish your response and check every item on the list."), ("Plan only.", "Make a plan (not a full response) for the four-day school week texts in Lesson 6.3: five lines, one per paragraph."),
                ("Explain.", "For each piece of evidence you used, write one more sentence that explains why it is strong or weak."), ("Read aloud.", "Read your response out loud with the 🔊 button. Fix anything that sounds wrong.")]
    quiz = [
        ("How long should you plan?", ["about 10 minutes", "no time", "30 minutes"], 0, {1: "Plan first.", 2: "Too long."}, "About <strong>10 minutes</strong>."),
        ("The thesis says…", ["which position is better supported and why", "your opinion on the topic", "the title of Text 1"], 0, {1: "No.", 2: "No."}, "Which is better supported and why."),
        ("A body paragraph's recipe is…", ["point, evidence, explain, compare", "story, joke, question", "title, list, picture"], 0, {1: "No.", 2: "No."}, "Point, evidence, explain, compare."),
        ("The fairness paragraph…", ["admits a strength of the weaker text, then explains why it is not enough", "attacks the weaker author", "repeats the introduction"], 0, {1: "That is a fallacy.", 2: "No."}, "Admit and answer."),
        ("Which starter introduces evidence?", ["According to", "In conclusion", "However"], 0, {1: "No.", 2: "No."}, "<strong>According to</strong>."),
        ("Which starter compares the texts?", ["In contrast,", "First,", "For example,"], 0, {1: "Order.", 2: "Example."}, "<strong>In contrast</strong>."),
        ("Exact words from a text go…", ["in quotation marks", "in capital letters", "in parentheses"], 0, {1: "No.", 2: "No."}, "In <strong>quotation marks</strong>."),
        ("Should you write <em>I think fines are bad</em>?", ["No", "Yes"], 0, {}, "Analyze the arguments, not your opinion."),
        ("Suggested pacing: plan, write, revise =", ["10, 30, 5 minutes", "1, 40, 4 minutes", "20, 20, 5 minutes"], 0, {1: "Too little planning.", 2: "Too little writing."}, "10 + 30 + 5 = 45."),
        ("Why explain the evidence?", ["to show why it makes the argument strong or weak", "to make the response longer"], 0, {}, "Explanation is what graders look for."),
    ]
    rows_r = [("Plan", "I plan five paragraphs in about ten minutes.", "I plan, but slowly.", "Not yet (<a href=\"#s1\">review section 1</a>)."),
              ("Body paragraphs", "I use point, evidence, explain, compare.", "Some parts.", "Not yet (<a href=\"#s2\">review section 2</a>)."),
              ("Writing", "I wrote a complete response.", "I wrote part of it.", "Not yet (<a href=\"#s3\">review section 3</a>).")]
    closing = "<p>You wrote a full response. Next: <strong>revise</strong> it and <strong>score</strong> it with the GED traits.</p>"
    glossary = [("Thesis", "The sentence that states which position is better supported and why."), ("Fairness paragraph", "A paragraph that admits a strength of the weaker text and answers it.")]
    connection = "<p>You evaluated the two library texts. Today you plan and write your response.</p><p><strong>What you need:</strong> 45 to 60 minutes without interruptions.</p>"
    estd = LN.standards(["W.1", "W.2", "W.3"])
    return C.pagina_leccion(N, LN.title(N), "Plan for ten minutes, write for thirty.", ["Writing", "Extended response"],
                            ["<strong>Plan</strong> a five-paragraph response.", "<strong>Write</strong> body paragraphs with point, evidence, explanation, and comparison.", "<strong>Write</strong> a complete extended response."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("7-3", LN.title("7-3")), glossary, P)


def practice():
    b1 = [K.order("Plan of the response", "Put the paragraphs in order.", ["Introduction with thesis", "Reason 1: the strongest evidence of the better text", "Reason 2: a weakness of the other text", "Fairness: a strength of the weaker text, and why it is not enough", "Conclusion"]),
          K.order("A body paragraph", "Put the sentences in order.", ["First, Howard supports her claim with a specific result.", "After Chicago ended fines, returns increased by 240% in the first weeks.", "This evidence is relevant because it measures whether books come back.", "In contrast, Cole offers only one childhood story."])]
    b2 = K.mc([("Best thesis:", "Howard's position is better supported because she uses a specific result and answers the other side.", ["I believe libraries should never charge fines because books are important.", "Both texts talk about libraries and money in different ways."], "A verdict with reasons."),
               ("Best explanation of the Chicago evidence:", "It is relevant because it measures whether books come back, the main purpose of fines.", ["It is good because Chicago is a big, famous city that I like and have visited.", "It is a number, and numbers are always true, so nobody can argue with it."], "Relevance."),
               ("Best fairness sentence:", "It is true that Cole gives a specific figure, $95,000; however, he doesn't show that fines are the only way to fund the programs.", ["Cole is wrong about everything he says, so his text is not worth discussing in this response.", "Cole's text is shorter than Howard's, so it must be weaker in every way that matters."], "Admit, then answer."),
               ("Best conclusion sentence:", "Overall, Howard's specific evidence and fair reasoning make her argument stronger than Cole's.", ["In conclusion, I like libraries and I think everyone should visit them more often.", "That is all I have to say about the two texts and their authors."], "Restate the verdict.")], "Formal, specific, about the arguments.")
    return K.practice(N, [("plan", "Order the plan", "Paragraphs and sentences.", "order", b1), ("best", "Choose the best sentence", "Thesis, explanation, fairness, conclusion.", "om", b2)],
                      "Two activities · the exercises change every time · two tries on each one")


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
