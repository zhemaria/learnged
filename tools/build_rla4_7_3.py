# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 4 · Lesson 7.3 · Revising and scoring with the rubric.
Texts: tools/er_en.py. The two sample responses are written for this lesson; the scores are LearnGED's estimates using the three GED traits.
Use: python3 tools/build_rla4_7_3.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
import rla34 as K
import er_en as E

LN.level(4)
N = "7-3"

WEAK = ("I think library fines are bad. When I was a kid I had to pay a fine and I was mad because it was only one day late. Libraries are for everyone and they shouldnt charge money. "
        "The first text says Chicago got rid of fines and its good. The second guy says fines teach responsibility but thats not true, kids dont care. So I agree with the first text because fines are bad and libraries should be free.")
STRONG = ["Should public libraries charge fines for late books? Denise Howard argues that libraries should be fine-free, while Martin Cole argues that Brookfield should keep its fines. Although both authors want strong library services, Howard's position is better supported, because she presents a specific, reliable result and responds fairly to the other side, while Cole depends on a personal story and an unsupported prediction.",
          "First, Howard supports her claim with evidence that directly measures the purpose of fines. She reports that after the Chicago Public Library ended fines in 2019, returns increased by 240% in the first weeks, according to the library commissioner. This is strong evidence because it comes from a named official and shows that removing fines brought books back, which is exactly what fines are meant to do.",
          "In contrast, Cole's main support for the idea that fines teach responsibility is his own childhood: he paid fines with his allowance and “never forgot to return a book again.” One person's experience cannot show what will happen to thousands of library users. He also warns that without fines people “will stop following other rules too,” a slippery slope that he does not support with any evidence.",
          "It is true that Cole offers one specific figure: his library collected about $95,000 in fines, which paid for children's programs. However, he presents only two choices, higher taxes or fewer programs, and ignores other options. Howard, on the other hand, addresses the money question directly, noting that collecting fines costs staff time and that libraries can still charge for items never returned.",
          "Overall, Howard's argument is better supported. Her evidence is specific, relevant, and from a reliable source, and she answers the main objection. Cole's argument, though sincere, rests on one personal story, a false choice, and a prediction without proof."]


def lesson():
    P = C.Practicas()
    s1 = f"""<p>Graders read your response once and give 0, 1, or 2 points for each trait. Read two sample responses to the library texts and compare them.</p>
<h3>Sample A</h3>
{K.text(WEAK, "Sample written for this lesson.")}
{C.tabla("Estimated score of Sample A", ["Trait", "Points", "Why"], [["1 · Argument and evidence", "0–1", "It gives the writer's opinion about fines, not an analysis of the arguments; almost no evidence from the texts."],
        ["2 · Development and organization", "0", "One paragraph, no plan, no explanation of evidence."], ["3 · Clarity and conventions", "1", "Understandable, but informal (<em>the second guy</em>, <em>kids dont care</em>), missing apostrophes, and run-ons."]])}
<h3>Sample B</h3>
{K.text(STRONG, "Sample written for this lesson.")}
{C.tabla("Estimated score of Sample B", ["Trait", "Points", "Why"], [["1 · Argument and evidence", "2", "Clear verdict; specific evidence from both texts; explains why the evidence is strong or weak."],
        ["2 · Development and organization", "2", "Introduction with thesis, three developed body paragraphs, conclusion; transitions (<em>First, In contrast, However, Overall</em>)."], ["3 · Clarity and conventions", "2", "Formal, varied sentences; quotations punctuated correctly; very few errors."]])}
<p class="nota-fina">Scores are LearnGED's estimates using the three GED traits; official graders use the full GED rubric.</p>
{P("Check", "What is the biggest problem in Sample A?", ["It gives the writer's opinion instead of analyzing the arguments.", "It is too long.", "It uses too many quotations."], 0, {1: "It is short.", 2: "It has almost none."}, "Trait 1: <strong>analysis</strong>, not opinion.")}"""

    s2 = f"""<p>Save your last <strong>five minutes</strong> to revise. Read your response once for each question:</p>
{C.tabla("A five-minute revision checklist", ["Question", "If not…"], [["Does my introduction say which position is better supported?", "Add a thesis sentence."], ["Does each piece of evidence have an explanation?", "Add <em>This shows… / This is strong because…</em>"],
        ["Did I use both texts?", "Add one sentence about the other text."], ["Any opinion words (<em>I think, I feel</em>)?", "Rewrite as analysis."], ["Fragments, run-ons, comma splices?", "Fix them (Level 3, Topic 1)."],
        ["Apostrophes and quotation marks?", "<em>doesn't, Howard's</em>; quotes with marks and the period inside."]])}
{C.caja("tip", "Don't start over", "<p>With five minutes left, don't rewrite your whole response. Fix the biggest problem first (usually a missing thesis or unexplained evidence), then the small errors.</p>")}
{P("Check", "You have five minutes left and no thesis. What should you do first?", ["Add a thesis sentence to the introduction.", "Start the response again.", "Check every comma."], 0, {1: "No time.", 2: "Biggest problem first."}, "Fix the <strong>biggest</strong> problem first.")}"""

    s3 = f"""<p>Now score <strong>your own</strong> response from Lesson 7.2. Open it in another tab (<a href="lesson-7-2.html#s3" target="_blank" rel="noopener noreferrer">Lesson 7.2, section 3</a>), read it, and choose one level for each trait.</p>
{E.self_score(E.LEVELS)}
{LN.puente('''<p>Errores frecuentes de hispanohablantes en el ensayo: olvidar el sujeto (<em>Is important to…</em> → <em>It is important to…</em>); <em>the people is</em> → <em>the people are</em>; adjetivos en plural (<em>importants reasons</em> → <em>important reasons</em>); y comas en lugar de punto entre dos oraciones (comma splice). Revíselos uno por uno.</p>''')}"""

    sections = [("s1", "Two sample responses", s1), ("s2", "Revise in five minutes", s2), ("s3", "Score your own response", s3)]
    homework = [("Revise.", "Revise your Lesson 7.2 response using the checklist, then score it again. Did it go up?"), ("Rewrite Sample A.", "Rewrite Sample A as a two-paragraph analysis."),
                ("Second set.", "Write a full response to the four-day school week texts in Lesson 6.3 in 45 minutes."), ("Partner.", "Exchange responses with a classmate and score each other's.")]
    quiz = [
        ("Sample A's main problem is…", ["opinion instead of analysis", "too many transitions", "too many quotations"], 0, {1: "No.", 2: "No."}, "Opinion."),
        ("Sample B scores high on Trait 1 because…", ["it explains why the evidence is strong or weak", "it is very long", "it uses big words"], 0, {1: "Length is not the reason.", 2: "No."}, "Explained evidence."),
        ("How many minutes should you save for revision?", ["about five", "none", "twenty"], 0, {1: "Revise.", 2: "Too many."}, "About <strong>five</strong>."),
        ("With little time, fix…", ["the biggest problem first", "only commas", "the title"], 0, {1: "Not first.", 2: "No title needed."}, "Biggest problem first."),
        ("Which revision fixes opinion language?", ["I think fines are bad → Cole's argument relies on one personal story.", "I think fines are bad → I really think fines are bad."], 0, {}, "Analysis."),
        ("<em>Is important to read.</em> should be…", ["It is important to read.", "Is importants to read."], 0, {}, "English needs the subject <em>it</em>."),
        ("<em>importants reasons</em> should be…", ["important reasons", "importants reason"], 0, {}, "Adjectives don't take -s."),
        ("The highest total score is…", ["6", "10", "3"], 0, {1: "No.", 2: "No."}, "3 traits × 2 = <strong>6</strong>."),
        ("Where does the period go with a quotation?", ["inside the quotation marks", "outside, always"], 0, {}, "American English: inside."),
        ("Sample B's transitions include…", ["First, In contrast, However, Overall", "LOL, anyway, so yeah"], 0, {}, "Formal transitions."),
    ]
    rows_r = [("Scoring", "I can explain why a response gets 0, 1, or 2 on each trait.", "Partly.", "Not yet (<a href=\"#s1\">review section 1</a>)."),
              ("Revising", "I revise in five minutes with a checklist.", "Partly.", "Not yet (<a href=\"#s2\">review section 2</a>)."),
              ("Self-score", "I scored my own response honestly.", "I started.", "Not yet (<a href=\"#s3\">review section 3</a>).")]
    closing = "<p>Topic 7 is complete. Topic 8 prepares you for <strong>test day</strong>: item types, pacing, and the final check.</p>"
    glossary = [("Revise", "To improve the content and organization of a text."), ("Edit", "To fix errors in grammar, spelling, and punctuation."), ("Rubric", "The list of traits and levels used to score writing.")]
    connection = "<p>You wrote a full response. Today: see how responses are scored, revise yours, and score it yourself.</p><p><strong>What you need:</strong> your response from Lesson 7.2.</p>"
    estd = LN.standards(["W.2", "W.3", "L.1.8"])
    return C.pagina_leccion(N, LN.title(N), "See it the way the graders see it.", ["Writing", "Extended response"],
                            ["<strong>Score</strong> sample responses with the three traits.", "<strong>Revise</strong> a response in five minutes.", "<strong>Score</strong> your own response honestly."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("8-1", LN.title("8-1")), glossary, P)


def practice():
    kinds = ["Trait 1 · argument and evidence", "Trait 2 · development and organization", "Trait 3 · clarity and conventions"]
    items = [("The response never says which text is better supported.", 0), ("The response has no paragraphs.", 1), ("The response has many run-on sentences.", 2), ("Evidence is quoted but never explained.", 0),
             ("Ideas jump from one point to another with no transitions.", 1), ("The writer uses slang like “the other guy.”", 2), ("The response uses evidence from only one text.", 0), ("There is no conclusion.", 1)]
    b1 = K.labels([(f"<em>{s}</em> Which trait does this hurt most?", k, f"<strong>{kinds[k]}</strong>.") for s, k in items], kinds)
    b2 = K.mc([("Revise: <em>I think the first text is right.</em>", "The first text is better supported because it cites a specific result.", ["I really, really think that the first text is right about everything.", "The first text is right, I think, and that's all there is to say."], "Analysis with a reason."),
               ("Revise: <em>Cole says fines teach responsibility, thats not true.</em>", "Cole claims that fines teach responsibility, but he supports this only with his own childhood.", ["Cole says fines teach responsibility, that's not true at all for most people.", "Cole is wrong, fines don't teach nothing to nobody, everybody knows it."], "Analysis + punctuation."),
               ("Revise: <em>The second guy uses a slippery slope.</em>", "Cole uses a slippery slope when he predicts that people will stop following other rules.", ["The second guy totally uses a slippery slope thing in his last part.", "The other dude uses a slope when he talks about the rules and stuff."], "Formal and specific."),
               ("Revise: <em>Howard says returns went up 240%.</em> (add explanation)", "Howard says returns went up 240%, which shows that ending fines brought books back.", ["Howard says returns went up 240%. 240% is a lot, a really big number.", "Howard says returns went up 240%, and that's that, end of the story."], "Explain the evidence.")], "Analysis, formal language, explanation.")
    return K.practice(N, [("trait", "Which trait?", "What each problem hurts.", "om", b1), ("revise", "Revise the sentence", "Make it stronger.", "om", b2)],
                      "Two activities · the exercises change every time · two tries on each one")


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
