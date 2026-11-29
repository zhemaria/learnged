# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 4 · Lesson 6.3 · Two arguments: which is better supported?
Both arguments are written for this lesson; the survey and the study they cite are invented and labeled as such.
Use: python3 tools/build_rla4_6_3.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
import rla34 as K

LN.level(4)
N = "6-3"

FOR = ["<strong>Argument 1 · “A Four-Day School Week Helps Everyone,” by a school board member</strong>",
       "(1) Our district should switch to a four-day school week. (2) Families I talk to love the idea; everybody wants a long weekend. (3) Teachers will be happier, and happy teachers are better teachers. (4) Besides, the district next to ours tried it and nothing bad happened. (5) Anyone who opposes this change simply doesn't want to try anything new."]
AGAINST = ["<strong>Argument 2 · “A Four-Day Week Has Hidden Costs,” by a child-care researcher</strong>",
           "(1) A four-day school week may save a district some money, but the evidence suggests that families pay the price. (2) In a survey of 1,200 working parents in our state, 64% said they would need to pay for child care on the extra day off, at an average cost of $75 a week. (3) A state study of districts that adopted the shorter week found that reading scores in elementary grades grew more slowly than in similar five-day districts. (4) Supporters point out that teacher hiring improved in some four-day districts, and that benefit is real. (5) However, it must be weighed against the costs to the families who can least afford them."]


def lesson():
    P = C.Practicas()
    s1 = f"""<p>The GED extended response gives you <strong>two arguments on opposite sides</strong> of an issue. Your task is not to give your own opinion: it is to decide <strong>which argument is better supported</strong> and explain why. This lesson practices that skill.</p>
{K.text(FOR)}
{K.text(AGAINST)}
<p class="nota-fina">Both arguments are written for this lesson; the survey and the study are invented.</p>
{P("Check", "What is the claim of Argument 2?", ["A four-day week has costs for families that outweigh its savings.", "Teachers should get a raise.", "Schools should close on Fridays."], 0,
   {1: "Not discussed.", 2: "That is the policy being argued about."}, "Sentence 1 and sentence 5.")}"""

    s2 = f"""<p>Evaluate each argument with the tools of Level 3 (Topic 7): kind of evidence, relevance, sufficiency, and fallacies.</p>
{C.tabla("Evaluating the two arguments", ["", "Argument 1", "Argument 2"], [["Evidence", "families he talks to (anecdote); a neighboring district where “nothing bad happened” (vague)", "a survey of 1,200 parents with numbers; a state study of reading scores"],
        ["Reasoning", "<em>everybody wants</em> (bandwagon, hasty generalization); <em>happy teachers are better teachers</em> (unsupported assumption)", "clear chain from evidence to claim"],
        ["Other side", "attacks opponents: <em>simply doesn't want to try anything new</em> (ad hominem)", "admits a real benefit (teacher hiring) and answers it"], ["Tone", "enthusiastic, dismissive", "measured, careful (<em>may, suggests</em>)"]])}
<p><strong>Verdict:</strong> Argument 2 is <strong>better supported</strong>. That doesn't mean it is right or that you agree with it; it means its evidence and reasoning are stronger.</p>
{C.caja("ojo", "Better supported ≠ what I believe", "<p>You might love the idea of a four-day week. On the GED, it doesn't matter. Graders score how well you analyze the <strong>arguments</strong>, not which side you prefer. Never write <em>I think the four-day week is good because…</em> as your main point.</p>")}
{P("Check", "Which fallacy is in sentence 5 of Argument 1?", ["attack on the person", "false cause", "slippery slope"], 0, {1: "No cause–effect claim.", 2: "No chain of events."}, "It attacks opponents instead of their reasons.")}"""

    s3 = f"""<p>To explain your verdict, compare the arguments <strong>point by point</strong>, with evidence from <strong>both</strong> texts:</p>
{K.text(["Argument 2 is better supported than Argument 1. While the board member relies on what “families I talk to” say, the researcher cites a survey of 1,200 working parents, 64% of whom would need to pay for extra child care. In addition, Argument 2 fairly admits that teacher hiring improved in some districts, whereas Argument 1 dismisses anyone who disagrees as someone who “doesn't want to try anything new.”"], "Model paragraph written for this lesson.")}
{C.caja("tip", "Comparison words", "<p><em>while, whereas, in contrast, unlike, on the other hand, however, similarly, both</em>. They help you discuss both texts in the same paragraph.</p>")}
{LN.puente('''<p>Frases útiles para el ensayo: <em>X is better supported than Y</em>; <em>The author relies on…</em> (se apoya en…); <em>The author cites…</em> (cita…); <em>This evidence is relevant because…</em>; <em>The claim is not supported by…</em>. Fíjese en que el modelo nunca dice <em>I think</em>: habla de los textos.</p>''')}
{P("Check", "Which sentence would fit a GED response?", ["The researcher cites a state study, while the board member gives only a vague example.", "I personally love long weekends, so Argument 1 wins.", "Both arguments are bad and boring."], 0,
   {1: "Personal opinion, not analysis.", 2: "No evidence and informal."}, "It compares <strong>evidence</strong> from both texts.")}"""

    sections = [("s1", "Two arguments", s1), ("s2", "Which is better supported?", s2), ("s3", "Explaining your verdict", s3)]
    homework = [("Score them.", "Give each argument a score from 1 to 5 for evidence, reasoning, and fairness. Explain each score."), ("Your paragraph.", "Write your own paragraph comparing the arguments, using two comparison words."),
                ("Switch.", "Rewrite Argument 1 so it is better supported. What evidence would it need?"), ("Real debate.", "Find two opinion pieces on opposite sides of a local issue. Which is better supported?")]
    quiz = [
        ("On the GED extended response, you decide…", ["which argument is better supported", "which side you agree with", "which text is longer"], 0, {1: "Not your opinion.", 2: "No."}, "Which is <strong>better supported</strong>."),
        ("Argument 1's evidence is mainly…", ["anecdotes and vague examples", "a large survey", "a state study"], 0, {1: "That is Argument 2.", 2: "That is Argument 2."}, "Anecdotes."),
        ("Argument 2 cites…", ["a survey and a study", "only the author's feelings", "a famous athlete"], 0, {1: "No.", 2: "No."}, "Survey + study."),
        ("<em>everybody wants a long weekend</em> is an example of…", ["bandwagon / hasty generalization", "strong evidence", "a rebuttal"], 0, {1: "No.", 2: "No."}, "A fallacy."),
        ("How does Argument 2 treat the other side?", ["It admits a real benefit and answers it.", "It attacks the people who disagree.", "It ignores it."], 0, {1: "That is Argument 1.", 2: "No."}, "Fairly."),
        ("Better supported means…", ["stronger evidence and reasoning", "what I believe", "more exciting"], 0, {1: "No.", 2: "No."}, "Stronger evidence and reasoning."),
        ("Which comparison word shows contrast?", ["whereas", "similarly", "also"], 0, {1: "Similarity.", 2: "Addition."}, "<strong>whereas</strong>."),
        ("Should your main point be <em>I think…</em>?", ["No: analyze the arguments.", "Yes: give your opinion."], 0, {}, "Analyze, don't opine."),
        ("<em>happy teachers are better teachers</em> is…", ["an unsupported assumption", "a statistic"], 0, {}, "No evidence given."),
        ("A strong response uses evidence from…", ["both texts", "only the better text", "neither text"], 0, {1: "Compare both.", 2: "No."}, "<strong>Both</strong> texts."),
    ]
    rows_r = [("Evaluate", "I evaluate evidence, reasoning, and fairness in both arguments.", "Partly.", "Not yet (<a href=\"#s2\">review section 2</a>)."),
              ("Verdict", "I decide which is better supported without giving my opinion.", "Sometimes.", "Not yet (<a href=\"#s2\">review section 2</a>)."),
              ("Explain", "I write a comparison paragraph with evidence from both texts.", "Partly.", "Not yet (<a href=\"#s3\">review section 3</a>).")]
    closing = "<p>Topic 6 is complete. You are ready for Topic 7: the <strong>extended response</strong>, step by step.</p>"
    glossary = [("Better supported", "Backed by stronger evidence and reasoning."), ("Verdict", "Your decision about which argument is stronger."), ("Anecdote", "A short personal story used as evidence.")]
    connection = "<p>This lesson connects everything about arguments to the GED essay: two opposite arguments, and your judgment about which is better supported.</p><p><strong>What you need:</strong> your notebook.</p>"
    estd = LN.standards(["R.9.3", "R.8.3", "R.8.5", "W.1"])
    return C.pagina_leccion(N, LN.title(N), "Not who is right, but who proves it better.", ["Reading", "Arguments", "Paired texts"],
                            ["<strong>Evaluate</strong> two opposing arguments.", "<strong>Decide</strong> which is better supported.", "<strong>Explain</strong> the verdict with evidence from both texts."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("7-1", LN.title("7-1")), glossary, P)


def practice():
    b1 = K.mc([("Topic: a soda tax. A says <em>A city study found soda sales fell 20% after the tax.</em> B says <em>Taxes are always bad; everyone knows that.</em> Better supported:", "A", ["B", "Both equally"], "A cites a study; B uses a generalization."),
               ("Topic: a new park. A says <em>My kids would love it.</em> B says <em>The city's survey of 900 residents found 70% would use a park weekly.</em> Better supported:", "B", ["A", "Both equally"], "Survey vs. anecdote."),
               ("Topic: school uniforms. A says <em>Uniforms cost families an average of $250 a year, according to a parent group.</em> B says <em>Opponents of uniforms just want kids to be messy.</em> Better supported:", "A", ["B", "Both equally"], "B attacks people."),
               ("Topic: longer library hours. A cites usage data and costs. B cites usage data, costs, and answers an objection. Better supported:", "B", ["A", "Neither"], "B also addresses the other side.")], "Evidence, reasoning, fairness.")
    kinds = ["strength", "weakness"]
    items = [("cites a survey with a clear number of people", 0), ("says “everyone knows”", 1), ("admits the other side's best point and answers it", 0), ("attacks the people who disagree", 1),
             ("uses careful words like “suggests” and “may”", 0), ("relies on one personal story", 1), ("gives a source for its data", 0), ("predicts a disaster with no evidence", 1)]
    b2 = K.labels([(f"An argument that <em>{s}</em>: strength or weakness?", k, f"<strong>{kinds[k]}</strong>.") for s, k in items], kinds)
    b3 = K.mc([("Which sentence best states a GED-style verdict?", "Argument 2 is better supported because it uses data from a survey and a study.", ["I agree with Argument 2 because I have kids and I need child care.", "Argument 1 is wrong because it is short and the author is on the board."], "Analysis, not opinion."),
               ("Which sentence compares both texts?", "While Argument 1 relies on anecdotes, Argument 2 cites a state study.", ["Argument 2 cites a state study about reading scores.", "Argument 1 is enthusiastic about a four-day week."], "<em>While…</em>"),
               ("Which is the best evidence to quote from Argument 2?", "64% said they would need to pay for child care", ["a four-day school week may save a district some money", "that benefit is real"], "Specific and strong."),
               ("Which is the best way to mention Argument 1's weakness?", "It dismisses opponents instead of answering their concerns.", ["It is a stupid argument written by someone who doesn't care.", "The writer is probably lazy and wants a long weekend."], "Formal and specific.")], "Write like a GED response.")
    return K.practice(N, [("which", "Which is better supported?", "Compare quickly.", "om", b1), ("strength", "Strength or weakness?", "Evaluate arguments.", "om", b2),
                          ("write", "Write the verdict", "GED-style sentences.", "om", b3)])


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
