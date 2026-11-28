# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 2 · Lesson 6.2 · Plot: problem, turning point, and resolution.
"The Blackout" is an original story written for this lesson. The practice uses creaOrden (science/sci.js).
Use: python3 tools/build_rla2_6_2.py
"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C

LN.level(2)
N = "6-2"

PARTS = [("Exposition (beginning)", "It was the hottest night of July. In apartment 4C, Grace and her two boys were watching TV with the fan on high. Across the hall lived Mr. Novak, an old man who rarely talked to anyone."),
         ("Rising action", "At 9 p.m., the lights went out. The fan stopped. Outside, the whole street was dark. Grace found a flashlight and checked her phone: the power company said it could take all night. The apartment grew hotter and hotter."),
         ("Rising action", "Then Grace remembered Mr. Novak. He was over eighty and lived alone. She hadn't heard a sound from his apartment."),
         ("Climax (turning point)", "She knocked on his door. No answer. She knocked harder. Finally, the door opened slowly. Mr. Novak was sitting in the dark, pale and dizzy from the heat. “I didn't want to bother anyone,” he whispered."),
         ("Falling action", "Grace brought him water and a wet towel. Her son ran to get the neighbor downstairs, who had a car with air conditioning. They drove Mr. Novak to the cooling center at the library, which was open all night."),
         ("Resolution (ending)", "The power came back at 4 a.m. The next week, Mr. Novak knocked on Grace's door with a plate of his famous apple cake. Now he eats dinner with Grace's family every Sunday.")]
ORDER = [("The Blackout", [p for _, p in PARTS]),
         ("A Day at the Lake", ["The family packed a lunch and drove to the lake.", "Dark clouds appeared over the water.", "The storm hit, and they couldn't find the car keys.",
                                "Their daughter found the keys under the picnic table.", "They ran to the car just as the rain got heavy.", "At home, they ate their lunch on the living room floor."]),
         ("The Job Interview", ["Sam had an interview at 10 a.m. at a hotel downtown.", "His bus broke down halfway there.", "He ran twelve blocks in his good shoes.",
                                "He arrived at 10:02, out of breath, and apologized.", "The manager laughed and said she liked people who don't give up.", "Sam started work the next Monday."])]


def lesson():
    P = C.Practicas()
    story = "".join(f"<p>{t}</p>" for _, t in PARTS)
    plain = " ".join(t for _, t in PARTS)
    s1 = f"""<p>The <strong>plot</strong> is the series of events in a story. Most plots follow the same shape: things are calm, a problem grows, everything changes at the most exciting moment, and then the problem is solved.</p>
<div class="texto-lectura"><p class="tit-texto"><strong>The Blackout</strong></p>{story}</div>
<p>{LN.listen(plain, "Listen to the story", 0.9)}</p>
<p class="nota-fina">Original story written for this lesson. Grace, her sons, and Mr. Novak are invented characters.</p>
{P("Check", "What is the main problem in the story?", ["The power goes out on a very hot night, and an old neighbor is in danger.", "The TV breaks.", "Grace loses her job."], 0,
   {1: "The TV stops, but that is not the main problem.", 2: "Nothing says that."}, "The <strong>blackout</strong> in the heat puts Mr. Novak in danger.")}"""

    diag = "".join(f'<li class="pl-{i}"><strong>{n}</strong></li>' for i, (n, _) in enumerate([PARTS[0], PARTS[1], PARTS[3], PARTS[4], PARTS[5]]))
    s2 = f"""<p>The parts of a plot are often drawn like a mountain:</p>
<ol class="trama-montana" aria-label="Plot diagram: exposition, rising action, climax, falling action, resolution">{diag}</ol>
{C.tabla("The parts of the plot in “The Blackout”", ["Part", "What it is", "In the story"], [
        ["<strong>Exposition</strong>", "introduces the characters, setting, and situation", "a hot July night; Grace, her boys, and Mr. Novak"],
        ["<strong>Rising action</strong>", "the problem appears and grows", "the power goes out; it gets hotter; Grace thinks of Mr. Novak"],
        ["<strong>Climax</strong> (turning point)", "the most exciting or important moment; things change", "Mr. Novak opens the door, dizzy from the heat"],
        ["<strong>Falling action</strong>", "events after the climax, leading to the end", "water, a towel, the drive to the cooling center"],
        ["<strong>Resolution</strong>", "how the problem is solved; how things end", "the power comes back; Mr. Novak becomes part of the family's Sundays"]])}
{P("Check", "What is the <strong>climax</strong> of the story?", ["Mr. Novak opens the door, pale and dizzy.", "The power comes back at 4 a.m.", "Grace watches TV."], 0,
   {1: "That is the resolution.", 2: "That is the exposition."}, "The <strong>turning point</strong>: Grace finds Mr. Novak in danger.")}"""

    s3 = f"""<p>Plots are driven by <strong>conflict</strong>: a struggle or problem. There are a few common kinds:</p>
{C.tabla("Kinds of conflict", ["Conflict", "Example"], [["Person vs. nature", "a character against heat, a storm, a flood (Grace and Mr. Novak against the heat)"],
        ["Person vs. person", "two characters want different things (a worker and an unfair boss)"], ["Person vs. self", "a character struggles with fear or a hard decision (Teresa in Lesson 6.1)"],
        ["Person vs. society", "a character against rules or unfair treatment"]])}
{LN.puente('''<p>Vocabulario de la trama: <em>plot</em> = trama, argumento; <em>climax</em> = clímax; <em>turning point</em> = punto de giro; <em>resolution</em> = desenlace; <em>conflict</em> = conflicto. Recuerde el falso amigo de la Lección 2.3: el «argumento» de una película es su <em>plot</em>; en inglés <em>argument</em> suele ser una discusión.</p>''')}
{P("Check", "What kind of conflict is in “The Blackout”?", ["person vs. nature", "person vs. person", "person vs. society"], 0,
   {1: "No one fights another person.", 2: "It isn't about rules."}, "The characters struggle against the <strong>heat</strong>: person vs. nature.")}"""

    s4 = f"""<p>Stories don't always say everything. Use the plot to make <strong>inferences</strong>:</p>
{P("Check", "Why did Mr. Novak say, “I didn't want to bother anyone”?", ["He lived alone and didn't like to ask for help.", "He was angry with Grace.", "He was busy."], 0,
   {1: "Nothing shows anger.", 2: "He was sitting in the dark."}, "The story says he <strong>rarely talked to anyone</strong>: he didn't want to ask for help.")}
{P("Check", "What does the apple cake show at the end?", ["Mr. Novak is grateful.", "Mr. Novak wants money.", "Mr. Novak is moving."], 0,
   {1: "He brings a gift, not a bill.", 2: "He stays and comes every Sunday."}, "The cake shows he is <strong>grateful</strong>.")}"""

    sections = [("s1", "Read the story", s1), ("s2", "The parts of the plot", s2), ("s3", "Conflict", s3), ("s4", "Read between the lines", s4)]
    homework = [("Plot mountain.", "Draw the plot mountain for a movie or a TV show you like. Write one sentence for each part."),
                ("Your story.", "Write a short story (5–6 sentences) about a problem in your neighborhood. Include a climax."),
                ("Conflict.", "Think of three stories or movies. What kind of conflict does each one have?"),
                ("Cooling centers.", "Find out where the cooling and warming centers are in your city. Write the address of the closest one.")]
    quiz = [
        ("The <strong>plot</strong> is…", ["the series of events in a story", "the main character", "the place"], 0, {1: "That is a character.", 2: "That is the setting."}, "The <strong>series of events</strong>."),
        ("The <strong>exposition</strong>…", ["introduces the characters and the setting", "is the most exciting moment", "ends the story"], 0, {1: "That is the climax.", 2: "That is the resolution."}, "It <strong>introduces</strong> the story."),
        ("In the rising action…", ["the problem grows", "the problem is solved"], 0, {}, "The problem <strong>grows</strong>."),
        ("The climax is…", ["the turning point, the most important moment", "the first sentence"], 0, {}, "The <strong>turning point</strong>."),
        ("The resolution…", ["shows how the problem is solved", "introduces the characters"], 0, {}, "It shows <strong>how it ends</strong>."),
        ("When did the power come back?", ["4 a.m.", "9 p.m.", "noon"], 0, {1: "That's when it went out.", 2: "Read the end."}, "<strong>4 a.m.</strong>"),
        ("Where did they take Mr. Novak?", ["to the cooling center at the library", "to the hospital", "to Grace's apartment"], 0, {1: "Read the falling action.", 2: "Read the falling action."}, "The <strong>cooling center</strong> at the library."),
        ("A character struggles with fear. That is…", ["person vs. self", "person vs. nature"], 0, {}, "<strong>Person vs. self.</strong>"),
        ("A flood threatens a town. That is…", ["person vs. nature", "person vs. person"], 0, {}, "<strong>Person vs. nature.</strong>"),
        ("What changed between Grace and Mr. Novak?", ["They became friends.", "They stopped talking."], 0, {}, "Now he eats with her family every Sunday: they became <strong>friends</strong>."),
    ]
    rows_r = [
        ("Plot parts", "I find the exposition, rising action, climax, falling action, and resolution.", "I find the problem and the end.", "I am not sure (<a href=\"#s2\">review section 2</a>)."),
        ("Conflict", "I name the kind of conflict.", "I find the problem but not its kind.", "I am not sure (<a href=\"#s3\">review section 3</a>)."),
        ("Inferences", "I explain things the story doesn't say directly.", "I need help with inferences.", "I only find what is written (<a href=\"#s4\">review section 4</a>)."),
    ]
    closing = "<p>You can follow a plot from beginning to end. Next you will find the <strong>theme</strong>: the message or lesson about life that a story teaches.</p>"
    glossary = [("Plot", "The series of events in a story."), ("Climax", "The turning point: the most exciting or important moment."), ("Resolution", "How the problem is solved at the end."),
                ("Conflict", "The struggle or problem that drives the plot.")]
    connection = ("<p>You know how to describe characters. Today you will follow the events of a story from the calm beginning to the turning point and the ending.</p><p><strong>What you need:</strong> your notebook.</p>")
    estd = LN.standards(["R.3.1", "R.3.3"])
    return C.pagina_leccion(N, LN.title(N), "Calm, problem, turning point, ending: the shape of a story.", ["Reading", "Literature"],
                            ["<strong>Name</strong> the parts of a plot.", "<strong>Find</strong> the climax of a story.",
                             "<strong>Name</strong> the kind of conflict.", "<strong>Make</strong> inferences from the events."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("6-3", LN.title("6-3")), glossary, P)


# ---------------------------------------------------------------- practice
def bank_order():
    b = []
    for ti, steps in ORDER:
        ini = list(range(len(steps)))
        r = random.Random(ti)
        while ini == sorted(ini):
            r.shuffle(ini)
        b.append({"titulo": ti, "intro": "Put the events in order with ▲ and ▼: beginning, rising action, climax, falling action, resolution.", "pasos": steps, "inicio": ini, "cons": {},
                  "general": "Follow the plot mountain."})
    return b


def bank_part():
    labels = ["exposition", "rising action", "climax", "falling action", "resolution"]
    items = [("Sam had an interview at 10 a.m. at a hotel downtown.", 0), ("His bus broke down halfway there.", 1), ("He arrived at 10:02, out of breath, and apologized; the manager looked at him.", 2),
             ("The manager laughed and said she liked people who don't give up.", 3), ("Sam started work the next Monday.", 4),
             ("The family packed a lunch and drove to the lake.", 0), ("Dark clouds appeared over the water.", 1), ("The storm hit, and they couldn't find the car keys.", 2),
             ("They ran to the car just as the rain got heavy.", 3), ("At home, they ate their lunch on the living room floor.", 4)]
    return [{"enun": f"Which part of the plot is this? <em>{s}</em>", "ops": labels, "ok": k, "enOrden": True, "pista": "Beginning, problem growing, turning point, after the turning point, or ending?",
             "exp": f"It is the <strong>{labels[k]}</strong>."} for s, k in items]


def bank_conflict():
    labels = ["person vs. nature", "person vs. person", "person vs. self", "person vs. society"]
    items = [("A fisherman fights to get home through a storm.", 0), ("Two brothers argue over who will keep their father's house.", 1),
             ("A woman can't decide if she should move to a new city for a job.", 2), ("A worker fights a company rule that is unfair to immigrants.", 3),
             ("A family's house is in the path of a wildfire.", 0), ("A man tries to stop drinking.", 2), ("A tenant and a landlord disagree about repairs.", 1),
             ("A student protests a law that closes her school.", 3)]
    return [{"enun": f"What kind of conflict is this? <em>{s}</em>", "ops": labels, "ok": k, "enOrden": True, "pista": "Who or what is the character struggling against?", "exp": f"<strong>{labels[k]}</strong>."} for s, k in items]


def practice():
    mods = [
        ("order", "Put the plot in order", C.orden("m1", "Move each event up or down.")),
        ("part", "Which part of the plot?", C.om("m2", "Use the plot mountain.")),
        ("conflict", "What kind of conflict?", C.om("m3", "Against nature, another person, self, or society?")),
    ]
    js = (C.js_datos("OR", bank_order()) + C.js_datos("PA", bank_part()) + C.js_datos("CO", bank_conflict()) +
          'creaOrden("m1", OR);\ncreaBanco("m2", PA);\ncreaBanco("m3", CO);\n')
    return C.pagina_practica(N, LN.title(N), "Three activities · the exercises change every time · two tries on each one", mods, js)


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
