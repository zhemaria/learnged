# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 3 · Lesson 7.3 · Faulty reasoning: common fallacies.
All examples are written for this lesson.
Use: python3 tools/build_rla3_7_3.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
import rla34 as K

LN.level(3)
N = "7-3"

FALL = [("Hasty generalization", "a big conclusion from too few cases", "<em>I met two rude people from that town. Everyone there is rude.</em>"),
        ("Attack on the person (ad hominem)", "attacks the person instead of the argument", "<em>Don't listen to her plan for the park. She can't even keep her own yard clean.</em>"),
        ("Either-or (false choice)", "says there are only two options when there are more", "<em>Either we close the library or we raise taxes.</em>"),
        ("Bandwagon", "says something is right because many people do it", "<em>Everyone is buying this phone, so it must be the best.</em>"),
        ("Slippery slope", "says one step will lead to a chain of disasters, with no proof", "<em>If we let students use phones at lunch, soon they'll use them in every class, and nobody will learn anything.</em>"),
        ("False cause", "says that because B came after A, A caused B", "<em>I wore my lucky shirt and we won. The shirt made us win.</em>"),
        ("Appeal to emotion only", "uses feelings instead of evidence", "<em>Think of the poor puppies! You must vote for this law.</em> (with no facts about the law)")]


def lesson():
    P = C.Practicas()
    s1 = f"""<p>A <strong>fallacy</strong> is a mistake in reasoning. A fallacy can make an argument <strong>sound</strong> convincing even when it isn't. Ads, political speeches, and social media are full of them. On the GED, you may be asked to find the faulty reasoning in an argument.</p>
{C.tabla("Seven common fallacies", ["Fallacy", "What it does", "Example"], [[f"<strong>{a}</strong>", b, c] for a, b, c in FALL])}
{P("Check", "<em>My uncle smoked and lived to 95, so smoking isn't dangerous.</em> This is a…", ["hasty generalization", "bandwagon", "either-or"], 0,
   {1: "Not about what everyone does.", 2: "Not two choices."}, "One case can't outweigh large studies: <strong>hasty generalization</strong>.")}"""

    s2 = f"""<p>Here is a short letter with several fallacies. Read it and find them.</p>
{K.text(["To the editor:", "(1) The plan to build a bus lane on Main Street is a disaster. (2) The man who proposed it, Councilman Reyes, drives a fancy car himself, so why should we trust him? (3) If we give one lane to buses, next they will take all the lanes, and soon nobody will be able to drive downtown. (4) We must either keep Main Street the way it is or watch our businesses close. (5) Most of my neighbors are against it, so it must be a bad idea.", "— A worried shop owner"],
          "Letter written for this lesson.")}
<details class="transc"><summary>Show the answers</summary>{C.tabla("The fallacies in the letter", ["Sentence", "Fallacy"], [["(2)", "Attack on the person: his car has nothing to do with the plan."], ["(3)", "Slippery slope: one lane → all lanes, with no proof."],
        ["(4)", "Either-or: there are other options (a lane only at rush hour, a different street…)."], ["(5)", "Bandwagon (and a hasty generalization): what neighbors think doesn't prove the plan is bad."]])}
<p>Notice: the letter has <strong>no evidence</strong> about buses, traffic, or businesses. It may still be right, but these sentences don't prove it.</p></details>
{P("Check", "What is wrong with sentence (2)?", ["It attacks the person, not the plan.", "It gives too many numbers.", "It is a fact."], 0, {1: "No numbers.", 2: "It is an attack."}, "<strong>Attack on the person.</strong>")}"""

    s3 = f"""<p>An argument can also depend on an <strong>unstated assumption</strong>: something the author believes but doesn't say. Ask: <em>What must be true for this argument to work?</em></p>
{K.text("<em>The city should build a new parking garage downtown. Then more people will shop at downtown stores.</em>")}
<p>Unstated assumption: <strong>people don't shop downtown because they can't find parking.</strong> If the real reason is high prices or the stores people want aren't there, the garage won't help. The assumption needs evidence too.</p>
{C.caja("tip", "Fallacy or weak argument?", "<p>Not every weak argument has a famous name. On the GED, focus on the question: <em>Does the evidence really prove the claim?</em> Naming the fallacy helps you explain <strong>why</strong> it doesn't.</p>")}
{LN.puente('''<p>Muchas falacias tienen el mismo nombre en español: <em>ad hominem</em>, falsa disyuntiva (<em>either-or</em>), pendiente resbaladiza (<em>slippery slope</em>), generalización apresurada (<em>hasty generalization</em>), falsa causa (<em>false cause</em>), y la del «efecto arrastre» o «todo el mundo lo hace» (<em>bandwagon</em>).</p>''')}
{P("Check", "<em>We should hire more police. Then crime will go down.</em> What is the unstated assumption?", ["More police officers reduce crime.", "Police officers are expensive.", "Crime is rising everywhere."], 0,
   {1: "That is a different point.", 2: "That is not needed for the argument."}, "The argument works only if more police <strong>reduce crime</strong>, and that needs evidence.")}"""

    sections = [("s1", "Seven fallacies", s1), ("s2", "Find the fallacies", s2), ("s3", "Unstated assumptions", s3)]
    homework = [("Ad hunt.", "Find two ads that use bandwagon or appeal to emotion. What evidence is missing?"), ("Write them.", "Write your own example of three fallacies."),
                ("Fix one.", "Rewrite sentence (3) of the letter so it uses evidence instead of a slippery slope."), ("Assumptions.", "Write the unstated assumption of: <em>Kids who play video games get bad grades, so we should ban video games.</em>")]
    quiz = [
        ("A fallacy is…", ["a mistake in reasoning", "a strong piece of evidence", "a kind of poem"], 0, {1: "No.", 2: "No."}, "A <strong>mistake in reasoning</strong>."),
        ("<em>Everyone uses this app, so you should too.</em>", ["bandwagon", "slippery slope", "false cause"], 0, {1: "No chain.", 2: "No cause."}, "<strong>bandwagon</strong>."),
        ("<em>You're too young to have a real opinion about taxes.</em>", ["attack on the person", "either-or", "bandwagon"], 0, {1: "No.", 2: "No."}, "It attacks the <strong>person</strong>."),
        ("<em>Either you're with us or you're against us.</em>", ["either-or", "hasty generalization", "false cause"], 0, {1: "No.", 2: "No."}, "<strong>either-or</strong>."),
        ("<em>After the new mayor took office, it rained for a week. She brought bad luck.</em>", ["false cause", "bandwagon", "ad hominem"], 0, {1: "No.", 2: "No."}, "<strong>false cause</strong>."),
        ("<em>If we allow one food truck, soon the whole street will be food trucks and restaurants will close.</em>", ["slippery slope", "either-or", "bandwagon"], 0, {1: "No.", 2: "No."}, "<strong>slippery slope</strong>."),
        ("<em>I tried one vegetarian meal and was still hungry. Vegetarian food never fills you up.</em>", ["hasty generalization", "false cause", "ad hominem"], 0, {1: "No.", 2: "No."}, "One meal → <em>never</em>."),
        ("An unstated assumption is…", ["something the author believes but doesn't say", "the title", "a quote"], 0, {1: "No.", 2: "No."}, "Believed but <strong>not stated</strong>."),
        ("An appeal to emotion is a fallacy when…", ["it replaces evidence", "it is in a story", "it uses numbers"], 0, {1: "No.", 2: "No."}, "When it <strong>replaces</strong> evidence."),
        ("Why learn fallacies for the GED?", ["to explain why an argument is weak", "to write longer essays", "to spell better"], 0, {1: "No.", 2: "No."}, "To explain <strong>why</strong> it's weak."),
    ]
    rows_r = [("Fallacies", "I can name and explain the seven fallacies.", "Some of them.", "Not yet (<a href=\"#s1\">review section 1</a>)."),
              ("Find them", "I can find fallacies in a real text.", "Sometimes.", "Not yet (<a href=\"#s2\">review section 2</a>)."),
              ("Assumptions", "I can state an unstated assumption.", "Sometimes.", "Not yet (<a href=\"#s3\">review section 3</a>).")]
    closing = "<p>Topic 7 is complete: you can take apart and judge an argument. Topic 8 turns it around: you will <strong>write</strong> to explain and to argue.</p>"
    glossary = [("Fallacy", "A mistake in reasoning."), ("Ad hominem", "Attacking the person instead of the argument."), ("Either-or", "A false choice between only two options."),
                ("Bandwagon", "Something is right because many people do it."), ("Slippery slope", "One step will lead to disaster, with no proof."), ("Assumption", "Something believed but not stated or proved.")]
    connection = "<p>You can judge evidence. Today: reasoning that sounds good but isn't.</p><p><strong>What you need:</strong> your notebook.</p>"
    estd = LN.standards(["R.8.5", "R.8.6", "R.8.4"])
    return C.pagina_leccion(N, LN.title(N), "It sounds right, but is it?", ["Reading", "Arguments"],
                            ["<strong>Recognize</strong> seven common fallacies.", "<strong>Find</strong> faulty reasoning in a real text.", "<strong>State</strong> the unstated assumption of an argument."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("8-1", LN.title("8-1")), glossary, P)


def practice():
    names = [f[0].split(" (")[0] for f in FALL]
    items = [("Nine out of ten families in our building signed up, so you should too.", 3), ("He failed math in high school, so his budget plan must be wrong.", 1),
             ("We either cut the bus routes or close the schools.", 2), ("I ate fish and got a headache. Fish gives me headaches.", 5),
             ("If we let the kids stay up until ten tonight, they'll want to stay up all night every night.", 4), ("Two of my coworkers from that company were lazy. That company only hires lazy people.", 0),
             ("Imagine your own child crying in the cold. Vote yes!", 6), ("Since the new manager came, sales went down. He is ruining the store.", 5),
             ("Millions of people watch this show, so it must be good.", 3), ("Don't trust the doctor's advice; she's overweight herself.", 1)]
    b1 = K.labels([(f"<em>{s}</em>", k, f"<strong>{names[k]}</strong>.") for s, k in items], names, "What is the mistake in the reasoning?")
    b2 = K.mc([("<em>We should ban phones in class. Students who use phones get lower grades.</em> Assumption:", "The phones cause the lower grades.", ["Phones are expensive.", "All students have phones."], "Maybe something else explains both."),
               ("<em>The store should stay open until midnight. It will make more money.</em> Assumption:", "Enough customers will shop late at night.", ["The store has good products at fair prices.", "Workers like night shifts more than day shifts."], "Without customers, more hours cost money."),
               ("<em>Hire more teachers, and test scores will rise.</em> Assumption:", "Smaller classes improve learning.", ["Teachers are paid well.", "Tests are fair."], "The argument depends on it."),
               ("<em>Lower the speed limit, and there will be fewer crashes.</em> Assumption:", "Drivers will obey the new limit.", ["Cars are faster today.", "Roads are wide."], "If nobody obeys, nothing changes.")], "What must be true for the argument to work?")
    b3 = K.mc([("Which is the best answer to <em>Everyone is against the new park, so it's a bad idea</em>?", "What people think doesn't show whether the park is good; we need evidence about its costs and benefits.", ["You're right: if almost everyone is against the park, the city should drop the plan.", "The people who are against the park are selfish and shouldn't be listened to at all."], "Point out the missing evidence."),
               ("Which is the best answer to <em>Either we raise taxes or close the clinic</em>?", "There may be other options, like grants or cutting other costs.", ["Then the city should close the clinic, because raising taxes would hurt families.", "Then taxes should go up, because the clinic matters more than anything else."], "Show more options."),
               ("Which is the best answer to <em>His idea is bad because he dropped out of school</em>?", "We should judge the idea on its evidence, not on his past.", ["You're right: someone who dropped out of school can't understand this issue.", "He should finish school first, and then people will listen to his ideas."], "Separate the person from the argument."),
               ("Which is the best answer to <em>After the cell tower went up, more people got colds</em>?", "Coming after doesn't prove it caused it; colds also rise in winter.", ["The tower must be the cause, so the city should take it down right away.", "Colds have nothing to do with anything, so there is nothing to discuss."], "False cause.")], "Respond with reasoning, not another fallacy.")
    return K.practice(N, [("name", "Name the fallacy", "Seven fallacies.", "om", b1), ("assume", "Find the unstated assumption", "What must be true?", "om", b2),
                          ("answer", "Answer the fallacy", "Respond with good reasoning.", "om", b3)])


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
