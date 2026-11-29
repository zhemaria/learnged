# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 3 · Lesson 7.1 · Claims, reasons, and evidence.
"Our City Should Keep Libraries Open on Sundays" is written for this lesson; its numbers are invented and labeled as such.
Use: python3 tools/build_rla3_7_1.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
import rla34 as K

LN.level(3)
N = "7-1"

ARG = [("claim", "Our city should keep its public libraries open on Sundays."),
       ("reason", "First, Sunday is the only day off for many working families."),
       ("evidence", "In a survey of 600 library users last spring, 58% said they work on Saturdays, and most said Sunday is the only day they can bring their children."),
       ("reason", "Second, libraries offer services that many people can't get anywhere else for free."),
       ("evidence", "Every week, about 2,000 people use library computers to apply for jobs, file forms, or do homework."),
       ("counter", "Some council members say Sunday hours would cost too much."),
       ("rebuttal", "However, opening four branches for five hours on Sundays would cost about $300,000 a year, less than one-half of one percent of the library budget."),
       ("close", "For a small cost, the city can serve thousands of residents on the one day they are free.")]
LAB = {"claim": "Claim", "reason": "Reason", "evidence": "Evidence", "counter": "Counterclaim", "rebuttal": "Rebuttal", "close": "Conclusion"}


def lesson():
    P = C.Practicas()
    s1 = f"""<p>An <strong>argument</strong> tries to convince the reader. A good argument has three basic parts:</p>
{C.tabla("The parts of an argument", ["Part", "Question it answers", "Example"], [["<strong>Claim</strong>", "What does the author want me to believe or do?", "<em>The city should keep libraries open on Sundays.</em>"],
        ["<strong>Reasons</strong>", "Why?", "<em>Sunday is the only day off for many families.</em>"], ["<strong>Evidence</strong>", "How do I know the reason is true?", "<em>In a survey, 58% of users said they work on Saturdays.</em>"]])}
<p>Stronger arguments add two more parts: a <strong>counterclaim</strong> (what the other side says) and a <strong>rebuttal</strong> (the author's answer to it).</p>
{C.caja("tip", "Claim vs. fact", "<p>A <strong>claim</strong> can be argued: some people agree, others don't. A <strong>fact</strong> can be checked. <em>The library is open six days a week</em> is a fact. <em>The library should open seven days</em> is a claim.</p>")}
{P("Check", "Which is a <strong>claim</strong>?", ["Every school should have a full-time nurse.", "The school has 450 students.", "The nurse works on Tuesdays."], 0,
   {1: "That is a fact you can check.", 2: "That is a fact."}, "It can be argued: <strong>should</strong>.")}"""

    txt = " ".join(f'<span class="sb sb-{"s" if k == "claim" else ("a" if k in ("reason", "evidence") else "d")}" data-t="{LAB[k]}">{t}</span>' for k, t in ARG)
    s2 = f"""<p>Read this argument. Then press the button to see its parts.</p>
<p><button type="button" class="btn-sec" id="btn-arg" aria-pressed="false">Show the parts</button></p>
<div class="articulo lectura-sub" id="arg"><p><strong>Our City Should Keep Libraries Open on Sundays</strong></p><p>{txt}</p></div>
<script>(function(){{var b=document.getElementById("btn-arg"),t=document.getElementById("arg");b.addEventListener("click",function(){{var on=t.classList.toggle("sub-on");b.setAttribute("aria-pressed",on?"true":"false");b.textContent=on?"Hide the parts":"Show the parts";}});}})();</script>
<p class="nota-fina">Argument written for this lesson; the survey and the figures are invented.</p>
{C.tabla("The argument, part by part", ["Part", "Sentence"], [[f"<strong>{LAB[k]}</strong>", f"<em>{t}</em>"] for k, t in ARG])}
{P("Check", "Which sentence is a <strong>counterclaim</strong>?", ["Some council members say Sunday hours would cost too much.", "Our city should keep its public libraries open on Sundays.", "Every week, about 2,000 people use library computers."], 0,
   {1: "That is the claim.", 2: "That is evidence."}, "It gives the <strong>other side</strong>.")}
{P("Check", "What evidence supports the reason about free services?", ["About 2,000 people use library computers every week.", "58% work on Saturdays.", "The cost is about $300,000."], 0,
   {1: "That supports the first reason.", 2: "That is part of the rebuttal."}, "It shows people <strong>use</strong> the free services.")}"""

    s3 = f"""<p>On the GED, you will be asked to find the claim, the reasons, and the evidence, and to decide how well they fit together. Follow the chain: <strong>claim ← reason ← evidence</strong>. Each piece should hold up the one above it.</p>
{C.caja("tip", "Signal words in arguments", "<p>Claim: <em>should, must, need to, I believe</em>. Reasons: <em>first, because, one reason, in addition</em>. Evidence: <em>according to, a study, for example, in 2025, 58%</em>. Counterclaim: <em>some people say, critics argue, opponents</em>. Rebuttal: <em>however, but, although, in fact</em>.</p>")}
{LN.puente('''<p>Vocabulario útil: <em>claim</em> = afirmación o tesis; <em>evidence</em> = evidencia, pruebas (en inglés es incontable: <em>a piece of evidence</em>, nunca <em>evidences</em>); <em>counterclaim</em> = contraargumento; <em>rebuttal</em> = refutación. Ojo: <em>argument</em> en inglés es un razonamiento para convencer; no es el «argumento» de una película (eso es <em>plot</em>).</p>''')}
{P("Check", "Which word usually introduces a <strong>rebuttal</strong>?", ["However,", "First,", "According to"], 0, {1: "That introduces a reason.", 2: "That introduces evidence."}, "<strong>However</strong>.")}"""

    sections = [("s1", "Claim, reasons, and evidence", s1), ("s2", "Read an argument", s2), ("s3", "Following the chain", s3)]
    homework = [("Your claim.", "Write a claim about something in your neighborhood that should change."), ("Reasons.", "Write two reasons for your claim and one piece of evidence for each."),
                ("Other side.", "Write a counterclaim and a rebuttal for your claim."), ("Find one.", "Find a letter to the editor or an opinion article. Mark the claim, the reasons, and the evidence.")]
    quiz = [
        ("A claim is…", ["what the author wants you to believe or do", "a fact anyone can check", "the title"], 0, {1: "That is a fact.", 2: "No."}, "What the author wants you to <strong>believe</strong>."),
        ("Reasons answer the question…", ["Why?", "When?", "Who wrote it?"], 0, {1: "No.", 2: "No."}, "<strong>Why?</strong>"),
        ("Evidence…", ["shows that a reason is true", "is the author's opinion"], 0, {}, "It <strong>proves</strong> the reason."),
        ("A counterclaim is…", ["what the other side says", "the author's main claim", "a fact"], 0, {1: "No.", 2: "No."}, "The <strong>other side</strong>."),
        ("A rebuttal is…", ["the author's answer to the other side", "the first reason", "the title"], 0, {1: "No.", 2: "No."}, "The <strong>answer</strong> to the counterclaim."),
        ("Which is a fact?", ["The library has 12 branches.", "The library should have more branches."], 0, {}, "It can be <strong>checked</strong>."),
        ("Which word usually signals a claim?", ["should", "for example", "according to"], 0, {1: "Evidence.", 2: "Evidence."}, "<strong>should</strong>."),
        ("In the library argument, what is the claim?", ["Libraries should open on Sundays.", "2,000 people use computers.", "Sunday hours cost too much."], 0, {1: "Evidence.", 2: "Counterclaim."}, "Open on <strong>Sundays</strong>."),
        ("<em>Evidence</em> in English is…", ["uncountable: a piece of evidence", "countable: two evidences"], 0, {}, "Never <em>evidences</em>."),
        ("Why add a counterclaim and rebuttal?", ["to make the argument stronger", "to change sides", "to make it longer"], 0, {1: "No.", 2: "No."}, "It shows the author has considered the other side."),
    ]
    rows_r = [("Parts", "I can find the claim, reasons, and evidence.", "I find some parts.", "Not yet (<a href=\"#s1\">review section 1</a>)."),
              ("Other side", "I can find the counterclaim and the rebuttal.", "Sometimes.", "Not yet (<a href=\"#s2\">review section 2</a>)."),
              ("Signal words", "I use signal words to find the parts.", "Sometimes.", "Not yet (<a href=\"#s3\">review section 3</a>).")]
    closing = "<p>You can take an argument apart. Next lesson: how to decide if the evidence is <strong>strong or weak</strong>.</p>"
    glossary = [("Argument", "A text that tries to convince the reader."), ("Claim", "The author's main point, which can be argued."), ("Reason", "Why the claim is true."),
                ("Evidence", "Facts, numbers, examples, or expert opinions that support a reason."), ("Counterclaim", "The other side's view."), ("Rebuttal", "The author's answer to the counterclaim.")]
    connection = "<p>Topic 7 prepares you for the most important skill on the GED RLA test: analyzing arguments. Today: the parts.</p><p><strong>What you need:</strong> your notebook.</p>"
    estd = LN.standards(["R.8.1", "R.8.2", "R.6.2"])
    return C.pagina_leccion(N, LN.title(N), "What does the author want, and why should I believe it?", ["Reading", "Arguments"],
                            ["<strong>Identify</strong> the claim, the reasons, and the evidence.", "<strong>Find</strong> a counterclaim and a rebuttal.", "<strong>Tell</strong> a claim from a fact."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("7-2", LN.title("7-2")), glossary, P)


def practice():
    kinds = ["claim", "reason", "evidence", "counterclaim", "rebuttal"]
    sets = [[("Schools should start later in the morning.", 0), ("Teenagers need more sleep than adults.", 1), ("Doctors recommend 8 to 10 hours of sleep for teens.", 2),
             ("Some parents say a later start makes it hard to get to work.", 3), ("However, many schools offer early drop-off programs.", 4)],
            [("Our city needs more bike lanes.", 0), ("Bike lanes make cycling safer.", 1), ("After the city added lanes on Elm Street, bike crashes there fell by a third.", 2),
             ("Drivers argue that bike lanes slow traffic.", 3), ("In fact, travel times on Elm Street changed by less than a minute.", 4)],
            [("Companies should offer paid sick days.", 0), ("Sick workers who come in spread illness to others.", 1), ("A study of one restaurant chain found fewer outbreaks after it added paid sick days.", 2),
             ("Business owners say paid sick days are too expensive.", 3), ("But losing several workers to an outbreak can cost even more.", 4)]]
    b1 = K.labels([(f"What part of the argument is this? <em>{s}</em>", k, f"<strong>{kinds[k]}</strong>.") for st in sets for s, k in st], kinds, "Use the signal words.")
    kinds2 = ["fact", "claim"]
    items = [("The park closes at 9 p.m.", 0), ("The park should stay open later in summer.", 1), ("Chicago is in Illinois.", 0), ("Chicago is the best city in the Midwest.", 1),
             ("The minimum wage in our state is $15.", 0), ("The minimum wage must go up.", 1), ("Smoking is banned in restaurants here.", 0), ("Smoking should be banned in parks too.", 1)]
    b2 = K.labels([(f"<em>{s}</em>", k, ("Can be checked: a fact." if k == 0 else "Can be argued: a claim.")) for s, k in items], kinds2)
    b3 = K.mc([("Claim: <em>The city should plant more trees.</em> Which is the best reason?", "Trees cool hot neighborhoods.", ["Trees are green.", "Some trees are tall."], "It answers <em>why</em>."),
               ("Claim: <em>Every adult should learn CPR.</em> Which is the best reason?", "CPR can save a life before an ambulance arrives.", ["CPR classes are on Saturdays.", "CPR stands for cardiopulmonary resuscitation."], "It explains why it matters."),
               ("Reason: <em>Walking to school is healthy.</em> Which is the best evidence?", "Doctors recommend 60 minutes of activity a day for children.", ["Many kids carry heavy backpacks to school.", "Some schools are far away from kids' homes."], "It supports health."),
               ("Counterclaim: <em>Some say free GED classes waste tax money.</em> Which is the best rebuttal?", "However, people with a GED earn more and pay more taxes over time.", ["GED classes are fun, and students make new friends there.", "Many GED classes are at night, after people finish work."], "It answers the cost concern.")], "Does it hold up the part above it?")
    return K.practice(N, [("parts", "Name the part", "Claim, reason, evidence, counterclaim, rebuttal.", "om", b1), ("fact", "Fact or claim?", "Can you check it or argue it?", "om", b2),
                          ("chain", "Build the chain", "Choose the best support.", "om", b3)])


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
