# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 1 · Lesson 4.3 · Statements, questions, and commands.
Use: python3 tools/build_rla1_4_3.py
"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C

LN.level(1)
N = "4-3"

KINDS = [("The pharmacy is on Main Street.", "statement"), ("I need a new job.", "statement"), ("My kids are at school.", "statement"), ("We paid the bill.", "statement"),
         ("Is the pharmacy open?", "question"), ("Where do you live?", "question"), ("Can I pay with cash?", "question"), ("Do you have a pen?", "question"),
         ("Sign your name here.", "command"), ("Please wait in line.", "command"), ("Turn left at the light.", "command"), ("Call me after five.", "command"),
         ("What a great day!", "exclamation"), ("I got the job!", "exclamation"), ("That was so fast!", "exclamation")]
# statement, question with be/can, or with do/does
TURN = [("She is a nurse.", "Is she a nurse?", ["She is a nurse?", "Does she is a nurse?"]),
        ("The bus is late.", "Is the bus late?", ["The bus late is?", "Does the bus late?"]),
        ("You are ready.", "Are you ready?", ["You ready are?", "Do you ready?"]),
        ("They can come.", "Can they come?", ["They can come?", "Do they can come?"]),
        ("You work on Sunday.", "Do you work on Sunday?", ["Work you on Sunday?", "Are you work on Sunday?"]),
        ("He lives here.", "Does he live here?", ["Does he lives here?", "Lives he here?"]),
        ("They speak English.", "Do they speak English?", ["Speak they English?", "Are they speak English?"]),
        ("She needs help.", "Does she need help?", ["Does she needs help?", "Needs she help?"]),
        ("We have time.", "Do we have time?", ["Have we time?", "Are we have time?"]),
        ("The store opens at nine.", "Does the store open at nine?", ["Does the store opens at nine?", "Opens the store at nine?"])]


def lesson():
    P = C.Practicas()
    rows = [[k, what, ex, mark] for k, what, ex, mark in [
        ("Statement", "tells something", "The pharmacy is on Main Street.", "."), ("Question", "asks something", "Is the pharmacy open?", "?"),
        ("Command", "tells someone to do something", "Sign your name here.", ". (or ! if it is urgent)"), ("Exclamation", "shows a strong feeling", "I got the job!", "!")]]
    s1 = f"""<p>Sentences do different jobs. There are four kinds:</p>
{C.tabla("Four kinds of sentences", ["Kind", "What it does", "Example", "End mark"], rows)}
{LN.VOICE_NOTE}
<p>Listen to how the voice changes: {LN.listen("The pharmacy is open.", "statement", 0.85)} {LN.listen("Is the pharmacy open?", "question", 0.85)}</p>
{P("Check", "What kind of sentence is this? <em>Turn left at the light.</em>", ["statement", "question", "command"], 2,
   {0: "Does it tell something, or tell you to do something?", 1: "It does not ask."}, "A <strong>command</strong>: it tells you what to do.")}"""

    s2 = f"""<p>Commands are everywhere: on forms, in directions, on medicine labels, at work. In a command, the subject is <strong>you</strong>, but it is not written. The sentence starts with the verb:</p>
<ul>
<li><em><strong>Print</strong> your name in capital letters.</em> (You print your name.)</li>
<li><em><strong>Take</strong> one tablet with food.</em></li>
<li><em><strong>Do not</strong> park here.</em> / <em><strong>Don't</strong> park here.</em></li>
<li><em><strong>Please</strong> wait here.</em> (Please makes it polite.)</li>
</ul>
{C.caja("ojo", "The one exception", "<p>In Lesson 4.1 you learned that every sentence needs a subject. Commands are the only exception: <em>you</em> is understood. “Sign here” means “<em>You</em> sign here.”</p>")}
{P("Check", "Which sentence is a <strong>command</strong>?", ["Take one tablet with food.", "She takes one tablet with food.", "Does she take it with food?"], 0,
   {1: "This tells about her: it is a statement.", 2: "This asks: it is a question."}, "<strong>Take one tablet with food.</strong> It starts with the verb and tells you what to do.")}"""

    s3 = f"""<p>English questions often change the <strong>order</strong> of the words. There are two main ways:</p>
<h3>1. With <em>is, are, am, can, will</em>: move it to the front</h3>
{C.ejemplo("She <strong>is</strong> a nurse. → ?", [("1", "Find is, are, am, can, or will: <strong>is</strong>."), ("2", "Move it to the front: <strong>Is</strong> she a nurse?")])}
{C.ejemplo("They <strong>can</strong> come. → ?", [("1", "Find <strong>can</strong>."), ("2", "Move it to the front: <strong>Can</strong> they come?")])}
<h3>2. With other verbs: add <em>do</em> or <em>does</em></h3>
{C.ejemplo("You work on Sunday. → ?", [("1", "There is no is/are/can. Add <strong>Do</strong> at the front."), ("2", "<strong>Do</strong> you work on Sunday?")])}
{C.ejemplo("He lives here. → ?", [("1", "With he, she, or it, use <strong>Does</strong>."), ("2", "The -s moves to does, so the verb has no -s: <strong>Does</strong> he <strong>live</strong> here?")])}
<p>Question words go first: <em><strong>Where</strong> do you live? <strong>What</strong> time is it? <strong>When</strong> does the bus come?</em></p>
{LN.puente('''<p>En español, muchas veces una pregunta es igual que la afirmación, solo cambia la entonación: «¿Trabajas el domingo?». En inglés eso suena incompleto. Hace falta <strong>cambiar el orden</strong> o <strong>añadir do/does</strong>:</p>
<ul>
<li><em>You work on Sunday?</em> → <em><strong>Do</strong> you work on Sunday?</em></li>
<li><em>She is a nurse?</em> → <em><strong>Is</strong> she a nurse?</em></li>
<li><em>Where you live?</em> → <em>Where <strong>do</strong> you live?</em></li>
</ul>
<p>Y ojo con la s: <em>Does he <strong>live</strong>?</em>, no <em>Does he lives?</em> La s ya está en <em>does</em>.</p>''')}
{P("Check", "Make a question: <em>He lives here.</em>", ["Does he live here?", "Does he lives here?", "He lives here?"], 0,
   {1: "The -s moves to does: live, not lives.", 2: "In writing, a question needs does."}, "<strong>Does he live here?</strong>")}"""

    dialogue = [("Clerk", "Good morning. Can I help you?"), ("Mr. Diaz", "Yes. I need to pay my water bill."), ("Clerk", "Do you have your account number?"),
                ("Mr. Diaz", "Here it is."), ("Clerk", "Thank you. Sign here, please."), ("Mr. Diaz", "Can I pay with a card?"), ("Clerk", "Yes, you can. Insert your card in the machine."),
                ("Mr. Diaz", "Great! Thank you so much.")]
    dl = "".join(f'<p class="linea-dialogo"><strong>{who}:</strong> {line}</p>' for who, line in dialogue)
    s4 = f"""<p>Read this conversation at a city office. Find one sentence of each kind: a statement, a question, a command, and an exclamation.</p>
<div class="texto-lectura">{dl}</div>
<p>{LN.listen(" ".join(l for _, l in dialogue), "Listen to the conversation", 0.85)}</p>
<p class="nota-fina">Mr. Diaz and the clerk are characters created for this lesson.</p>
<details class="transc"><summary>Show the answer</summary><p><strong>Statements:</strong> I need to pay my water bill. Here it is. Yes, you can. <strong>Questions:</strong> Can I help you? Do you have your account number? Can I pay with a card? <strong>Commands:</strong> Sign here, please. Insert your card in the machine. <strong>Exclamation:</strong> Great!</p></details>"""

    sections = [("s1", "Four kinds of sentences", s1), ("s2", "Commands", s2), ("s3", "How to ask a question", s3), ("s4", "Read a conversation", s4)]
    homework = [("One of each.", "Write one statement, one question, one command, and one exclamation about your job or your home."),
                ("Questions with do and does.", "Turn into questions: <em>You like coffee. She works at night. They live in Chicago. He has a car.</em>"),
                ("Find commands.", "Look at a medicine box, a form, or a set of directions. Copy three commands."),
                ("Ask out loud.", "Practice asking these questions out loud: <em>Where is the restroom? Do you take cash? Can I have a receipt?</em>")]
    quiz = [
        ("What kind of sentence is this? <em>Where do you live?</em>", ["question", "statement", "command"], 0, {1: "It asks something.", 2: "It doesn't tell you to do something."}, "A <strong>question</strong>."),
        ("What kind of sentence is this? <em>Please wait in line.</em>", ["command", "question", "statement"], 0, {1: "It does not ask.", 2: "It tells you to do something."}, "A <strong>command</strong>."),
        ("What kind of sentence is this? <em>I got the job!</em>", ["exclamation", "command", "question"], 0, {1: "It doesn't tell anyone to do something.", 2: "It does not ask."}, "An <strong>exclamation</strong>: strong feeling."),
        ("In a command, who is the subject?", ["you, but it is not written", "I", "there is no subject"], 0, {1: "The command is for the other person.", 2: "The subject is understood."}, "<strong>You</strong>, understood."),
        ("Make a question: <em>She is a nurse.</em>", ["Is she a nurse?", "She is a nurse?", "Does she is a nurse?"], 0, {1: "Move is to the front.", 2: "With is, don't add does."}, "<strong>Is she a nurse?</strong>"),
        ("Make a question: <em>You work on Sunday.</em>", ["Do you work on Sunday?", "Work you on Sunday?", "Are you work on Sunday?"], 0,
         {1: "Add do at the front.", 2: "Don't use are with work."}, "<strong>Do you work on Sunday?</strong>"),
        ("Which question is correct?", ["Does he live here?", "Does he lives here?"], 0, {}, "<strong>Does he live here?</strong> The -s is already in does."),
        ("Which question is correct?", ["Where do you live?", "Where you live?"], 0, {}, "<strong>Where do you live?</strong>"),
        ("Which end mark does a command usually have?", ["a period", "a question mark"], 0, {}, "A <strong>period</strong> (or ! if it is urgent)."),
        ("Which is a command?", ["Do not park here.", "He does not park here.", "Does he park here?"], 0, {1: "This is a statement about him.", 2: "This is a question."}, "<strong>Do not park here.</strong>"),
    ]
    rows_r = [
        ("Four kinds of sentences", "I can tell statements, questions, commands, and exclamations apart.", "I mix up commands and statements.", "I am not sure (<a href=\"#s1\">review section 1</a>)."),
        ("Commands", "I read and follow commands on forms and labels.", "I understand most of them.", "Commands confuse me (<a href=\"#s2\">review section 2</a>)."),
        ("Questions", "I make questions with is/are/can and with do/does.", "I forget do or does sometimes.", "My questions sound like statements (<a href=\"#s3\">review section 3</a>)."),
    ]
    closing = "<p>You finished Topic 4: subjects and verbs, capitals and end marks, and the four kinds of sentences. In Topic 5 you will use all your skills on <strong>everyday reading</strong>: labels, schedules, notices, and forms.</p>"
    glossary = [("Statement", "A sentence that tells something. It ends with a period."), ("Question", "A sentence that asks something. It ends with a question mark."),
                ("Command", "A sentence that tells someone to do something. The subject you is understood."), ("Exclamation", "A sentence that shows a strong feeling. It ends with !")]
    connection = ("<p>You know how a sentence starts and ends. Today you will see that sentences have different jobs: to tell, to ask, to give directions, and to show feelings.</p>"
                  "<p><strong>What you need:</strong> your notebook, and for the homework, a form or a medicine box.</p>")
    estd = LN.standards(["L.2.4"], fund=["RF.4"])
    return C.pagina_leccion(N, LN.title(N), "Tell, ask, direct, or exclaim: every sentence has a job.", ["Language", "Kinds of sentences"],
                            ["<strong>Tell apart</strong> statements, questions, commands, and exclamations.", "<strong>Read and follow</strong> commands on forms and labels.",
                             "<strong>Make</strong> questions with is, are, can, do, and does.", "<strong>Use</strong> the right end mark for each kind."],
                            estd, connection, sections, homework, quiz, rows_r, closing,
                            (None, 'Next: Topic 5 · Everyday reading: labels, schedules, notices, and forms (coming soon). <a href="./">All Level 1 lessons</a>'), glossary, P)


# ---------------------------------------------------------------- practice
def bank_kind():
    labels = ["statement", "question", "command", "exclamation"]
    return [{"enun": f"What kind of sentence is this? <strong>{s}</strong>", "ops": labels, "ok": labels.index(k), "enOrden": True,
             "pista": "Does it tell, ask, tell someone what to do, or show a strong feeling?", "exp": f"<strong>{s}</strong> is a {k}."} for s, k in KINDS]


def bank_question():
    return [{"enun": f"Make a question: <em>{s}</em>", "ops": [q] + w, "ok": 0,
             "pista": "With is, are, can: move it to the front. With other verbs: add do or does, and take the -s off the verb.", "exp": f"<strong>{q}</strong>"} for s, q, w in TURN]


def bank_command():
    items = [("You need to sign the form. Which is the command?", "Sign the form.", ["She signs the form.", "Did you sign the form?"]),
             ("The label says to take the pill with water. Which is the command?", "Take one pill with water.", ["He takes one pill with water.", "Do you take one pill with water?"]),
             ("The sign tells drivers not to park. Which is the command?", "Do not park here.", ["They do not park here.", "Can I park here?"]),
             ("The form asks you to print your name. Which is the command?", "Print your name.", ["I print my name.", "Who prints the name?"]),
             ("The nurse wants you to wait. Which is the command?", "Please wait here.", ["She waits here.", "Can she wait here?"]),
             ("The directions tell you to turn right. Which is the command?", "Turn right on Elm Street.", ["We turn right on Elm.", "Is it right on Elm Street?"])]
    return [{"enun": e, "ops": [ok] + w, "ok": 0, "pista": "A command starts with the verb (or with please) and tells you what to do.", "exp": f"<strong>{ok}</strong>"} for e, ok, w in items]


def bank_mark():
    labels = [". (period)", "? (question mark)", "! (exclamation point)"]
    items = [("Do you take credit cards", 1), ("Close the door, please", 0), ("We won the game", 2), ("The office opens at eight", 0), ("Can I have a receipt", 1),
             ("Help", 2), ("Where is the exit", 1), ("Fill out both sides of the form", 0), ("Does the bus stop here", 1), ("My son graduated today", 2)]
    return [{"enun": f"Which end mark? <strong>{s}</strong>___", "ops": labels, "ok": k, "enOrden": True, "pista": "Statement and command: period. Question: question mark. Strong feeling: !",
             "exp": f"<strong>{s}{labels[k][0]}</strong>"} for s, k in items]


def practice():
    mods = [
        ("kind", "What kind of sentence?", C.om("m1", "Tell, ask, direct, or exclaim?")),
        ("questions", "Make a question", C.om("m2", "Move is/are/can to the front, or add do/does.")),
        ("commands", "Find the command", C.om("m3", "A command starts with the verb.")),
        ("marks", "Which end mark?", C.om("m4", "Each kind of sentence has its mark.")),
    ]
    js = (C.js_datos("KI", bank_kind()) + C.js_datos("QU", bank_question()) + C.js_datos("CM", bank_command()) + C.js_datos("MK", bank_mark()) +
          'creaBanco("m1", KI);\ncreaBanco("m2", QU);\ncreaBanco("m3", CM);\ncreaBanco("m4", MK);\n')
    return C.pagina_practica(N, LN.title(N), "Four activities · the exercises change every time · two tries on each one", mods, js)


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
