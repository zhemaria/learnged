# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 1 · Lesson 6.1 · Who and what: characters and events.
"First Day" is an original story written for this lesson. "The Ant and the Grasshopper" is a retelling, in simple English,
of the Aesop fable (public domain).
Use: python3 tools/build_rla1_6_1.py
"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C

LN.level(1)
N = "6-1"

STORY = ["Marco got a job at Rosie's Diner. On his first day, he came in early. He was nervous, and his hands were cold.",
         "Rosie, the owner, gave him an apron. “You will wash dishes and clean the tables,” she said.",
         "At noon, the diner was full. A boy knocked a glass off a table. Milk went everywhere. The boy's mother looked upset.",
         "Marco ran over with a mop. He smiled at the boy and said, “Don't worry. It happens to everybody.” He cleaned the floor fast and brought the boy a new glass of milk.",
         "After lunch, Rosie came to the kitchen. “The mother told me what you did,” she said. “You are going to do fine here.”",
         "Marco took the bus home. He was tired, but he was not nervous anymore."]
FABLE = ["All summer, the ant worked. Every day she carried food to her home under the ground.",
         "The grasshopper laughed at her. “Why do you work so hard? Come and sing with me!” he said. But the ant kept working.",
         "Then winter came. The ground was cold and white with snow. The grasshopper had no food, and he was very hungry.",
         "He went to the ant's home. “Please give me something to eat,” he said.",
         "“What did you do all summer?” asked the ant. “I sang,” said the grasshopper.",
         "The ant gave him a little food. “Next summer, work first and sing later,” she said."]


def para(lines):
    return "".join(f"<p>{x}</p>" for x in lines)


def lesson():
    P = C.Practicas()
    story = para(STORY)
    s1 = f"""<p>Every story has <strong>characters</strong>: the people (or animals) in it. The most important one is the <strong>main character</strong>. The story is mostly about him or her. Read this story:</p>
<div class="texto-lectura"><p class="tit-texto"><strong>First Day</strong></p>{story}</div>
<p>{LN.listen(" ".join(STORY), "Listen to the story", 0.85)}</p>
<p class="nota-fina">Original story written for this lesson. Marco, Rosie, and the diner are invented.</p>
{C.tabla("The characters in “First Day”", ["Character", "Who is he or she?"], [["Marco", "the <strong>main character</strong>: a man on his first day at a new job"],
        ["Rosie", "the owner of the diner, Marco's boss"], ["the boy and his mother", "customers at the diner"]])}
{C.caja("tip", "How to find the main character", "<p>Ask: <strong>Who is in most of the story?</strong> <strong>Who has a problem or changes?</strong> Marco is there from the first line to the last, and he changes: he starts nervous and ends calm.</p>")}
{P("Check", "Who is the main character?", ["Marco", "Rosie", "the boy"], 0, {1: "Rosie is important, but the story is mostly about someone else.", 2: "The boy is in one part only."},
   "<strong>Marco</strong>: the story is about his first day.")}"""

    s2 = f"""<p>The <strong>events</strong> are what happens in the story. Most stories have the same shape:</p>
{C.tabla("The shape of a story", ["Part", "In “First Day”"], [
        ["<strong>Beginning</strong>: who, where, and what is going on", "Marco starts a new job at a diner. He is nervous."],
        ["<strong>Problem</strong>: something goes wrong or someone wants something", "A boy spills milk. His mother is upset."],
        ["<strong>Solution</strong>: how the problem is solved", "Marco cleans it fast, is kind to the boy, and brings new milk."],
        ["<strong>Ending</strong>: how things are at the end", "Rosie praises Marco. He goes home calm and happy."]])}
{P("Check", "What is the <strong>problem</strong> in the story?", ["A boy spills milk, and his mother is upset.", "Marco takes the bus home.", "Rosie gives Marco an apron."], 0,
   {1: "That is the ending.", 2: "That is part of the beginning."}, "The problem: <strong>a boy spills milk</strong>.")}"""

    s3 = f"""<p>Stories don't always say how a character feels. You can figure it out from <strong>clues</strong>: what the character does, says, and how the body reacts.</p>
{C.tabla("Clues about feelings", ["Clue in the story", "Feeling"], [["“his hands were cold”", "nervous"], ["“He smiled at the boy and said, Don't worry.”", "kind, calm"],
        ["“The boy's mother looked upset.”", "upset, worried"], ["“He was tired, but he was not nervous anymore.”", "tired but calm, maybe proud"]])}
{LN.puente('''<p>Palabras de sentimientos que confunden:</p>
<ul>
<li><strong>Embarrassed</strong> = <em>avergonzado, apenado</em>. ¡No significa «embarazada»! (que es <em>pregnant</em>).</li>
<li><strong>Upset</strong> = <em>molesto, disgustado</em>.</li>
<li><strong>Nervous</strong> = <em>nervioso</em>, igual que en español.</li>
<li><strong>Excited</strong> = <em>emocionado, entusiasmado</em>.</li>
<li><strong>Proud</strong> = <em>orgulloso</em> (en sentido bueno).</li>
</ul>
<p><strong>Un chiste para no olvidarlo.</strong> Un estadounidense recién mudado a un barrio hispano sale en ropa interior a recoger el periódico, y la puerta se le cierra. Justo pasa su vecina, doña Marta, que habla muy poco inglés. Él, rojo como un tomate y tapándose con el periódico, le grita: «<span lang="en">Oh, no! I'm so embarrassed!</span>». Doña Marta se lleva las manos a la boca, emocionada: «¡Ay, mijo, felicidades! ¿Y de cuántos meses estás?».</p>''')}
{P("Check", "Why does Rosie say, “You are going to do fine here”?", ["Because Marco was kind and helped fast.", "Because Marco came late.", "Because Marco broke a glass."], 0,
   {1: "The story says he came in early.", 2: "The boy knocked the glass, not Marco."}, "The mother told Rosie <strong>what Marco did</strong>: he was kind and helpful.")}"""

    s4 = f"""<p>A <strong>fable</strong> is a very short story, often with animals, that teaches a <strong>lesson</strong>. This one comes from Aesop, a storyteller from ancient Greece. Read it and find the characters, the problem, and the lesson.</p>
<div class="texto-lectura"><p class="tit-texto"><strong>The Ant and the Grasshopper</strong></p>{para(FABLE)}</div>
<p>{LN.listen(" ".join(FABLE), "Listen to the fable", 0.85)}</p>
<p class="nota-fina">Retold in simple English for this lesson from Aesop's fable (public domain).</p>
{P("Check", "What is the grasshopper's problem?", ["He has no food in winter.", "The ant laughs at him.", "He can't sing."], 0,
   {1: "It is the other way around: the grasshopper laughed at the ant.", 2: "He sang all summer."}, "In winter, <strong>he has no food</strong>.")}
{P("Check", "What lesson does the fable teach?", ["Work first and plan ahead.", "Singing is bad.", "Ants are better than grasshoppers."], 0,
   {1: "The ant says “sing later,” not “never sing.”", 2: "The lesson is for people, not about animals."}, "<strong>Work first, plan ahead</strong>: then there is time to enjoy.")}"""

    sections = [("s1", "Characters: who is in the story", s1), ("s2", "Events: what happens", s2), ("s3", "How characters feel", s3), ("s4", "Read a fable", s4)]
    homework = [("Retell it.", "Tell “First Day” to someone in your own words. Use: beginning, problem, solution, ending."),
                ("Your story.", "Write four sentences about a first day in your life (a job, a school, a new city): one for each part of a story."),
                ("Feelings.", "Write three sentences with clues about a feeling, without naming the feeling. Can someone at home guess it?"),
                ("Another fable.", "Ask someone at home for a fable or a story with a lesson. What is the lesson?")]
    quiz = [
        ("The <strong>characters</strong> of a story are…", ["the people or animals in it", "the places in it", "the words in the title"], 0, {1: "That is the setting.", 2: "The title is the name of the story."}, "The <strong>people or animals</strong>."),
        ("The <strong>main character</strong> is…", ["the one the story is mostly about", "the oldest character", "the last character you meet"], 0, {1: "Age doesn't matter.", 2: "Order doesn't matter."}, "The one the story is <strong>mostly about</strong>."),
        ("In “First Day,” who is Rosie?", ["the owner of the diner", "Marco's wife", "a customer"], 0, {1: "Read the second paragraph.", 2: "Read the second paragraph."}, "<strong>The owner</strong>."),
        ("How does Marco feel at the start?", ["nervous", "angry", "bored"], 0, {1: "No clue in the story says angry.", 2: "No clue says bored."}, "<strong>Nervous</strong>: his hands were cold."),
        ("What does Marco do to solve the problem?", ["He cleans the floor and brings new milk.", "He calls Rosie.", "He goes home."], 0, {1: "He does it himself.", 2: "He goes home at the end of the day."}, "He <strong>cleans and brings new milk</strong>."),
        ("The <strong>solution</strong> of a story is…", ["how the problem is solved", "the first event", "the title"], 0, {1: "That is the beginning.", 2: "The title is the name."}, "<strong>How the problem is solved</strong>."),
        ("How does Marco feel at the end?", ["tired but not nervous", "very nervous", "angry with Rosie"], 0, {1: "The last line says he was not nervous anymore.", 2: "Rosie praised him."}, "<strong>Tired but calm</strong>."),
        ("A <strong>fable</strong> is…", ["a short story that teaches a lesson", "a long news article", "a list of rules"], 0, {1: "It is not news.", 2: "It is a story."}, "A short story <strong>with a lesson</strong>."),
        ("In the fable, what did the ant do all summer?", ["She worked and carried food.", "She sang.", "She slept."], 0, {1: "That was the grasshopper.", 2: "Read the first line."}, "<strong>She worked.</strong>"),
        ("<strong>Embarrassed</strong> means…", ["avergonzado (ashamed, uncomfortable)", "embarazada (pregnant)"], 0, {}, "<strong>Embarrassed</strong> = avergonzado. <em>Pregnant</em> = embarazada."),
    ]
    rows_r = [
        ("Characters", "I name the characters and the main character.", "I name them but am not sure who is the main one.", "I am not sure (<a href=\"#s1\">review section 1</a>)."),
        ("Events", "I find the beginning, problem, solution, and ending.", "I find the problem, but not always the solution.", "I can't tell the parts (<a href=\"#s2\">review section 2</a>)."),
        ("Feelings", "I use clues to tell how a character feels.", "I need the feeling word to be written.", "I am not sure (<a href=\"#s3\">review section 3</a>)."),
    ]
    closing = "<p>You can find who is in a story and what happens. Next you will look at <strong>where and when</strong> a story happens: the setting.</p>"
    glossary = [("Character", "A person or animal in a story."), ("Main character", "The character the story is mostly about."), ("Event", "Something that happens in a story."),
                ("Problem", "What goes wrong or what someone wants in a story."), ("Solution", "How the problem is solved."), ("Fable", "A short story, often with animals, that teaches a lesson.")]
    connection = ("<p>You can read everyday texts. Now you will read short stories and learn to talk about them: who is in them and what happens.</p>"
                  "<p><strong>What you need:</strong> your notebook. Read each story two times: once for fun, once to answer the questions.</p>")
    estd = LN.standards(["R.3.1", "R.3.2"], fund=["RF.4"])
    return C.pagina_leccion(N, LN.title(N), "Who is in the story, and what happens to them?", ["Reading", "Stories"],
                            ["<strong>Name</strong> the characters and the main character of a story.", "<strong>Find</strong> the beginning, problem, solution, and ending.",
                             "<strong>Use</strong> clues to tell how a character feels.", "<strong>Find</strong> the lesson of a fable."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("6-2", LN.title("6-2")), glossary, P)


# ---------------------------------------------------------------- practice
SHORT = [
    ("Lena waited at the bus stop for twenty minutes. The bus did not come. She looked at her watch again and again. Her interview was at nine. At last, she called a taxi.",
     [("Who is the main character?", "Lena", ["the taxi driver", "the bus driver"]), ("What is Lena's problem?", "The bus does not come, and she has an interview.", ["She lost her watch on the way to work.", "She does not like to ride in taxis."]),
      ("How does Lena feel?", "worried", ["sleepy", "happy"]), ("What is the solution?", "She calls a taxi.", ["She goes home.", "She waits all day."])]),
    ("Mr. Ortiz found a wallet on the sidewalk. Inside there was a driver's license and forty dollars. He looked at the address. It was only two blocks away. He walked there and knocked on the door.",
     [("Who is the main character?", "Mr. Ortiz", ["the owner of the wallet", "a police officer"]), ("What does Mr. Ortiz find?", "a wallet", ["a phone", "a dog"]),
      ("What does he decide to do?", "return the wallet", ["keep the money", "call the bank"]), ("What kind of person is Mr. Ortiz?", "honest", ["lazy", "rude"])]),
    ("Kim's little boy had a fever. It was late at night, and the clinic was closed. Kim called the nurse line on the back of her insurance card. The nurse told her what to do, and by morning the boy felt better.",
     [("Who is the main character?", "Kim", ["the nurse", "the doctor"]), ("What is the problem?", "Her son is sick at night, and the clinic is closed.", ["Kim lost her insurance card at home.", "Kim is late for work in the morning."]),
      ("How does Kim solve the problem?", "She calls the nurse line.", ["She waits for the clinic.", "She calls her mother."]), ("How does the story end?", "The boy feels better in the morning.", ["The boy goes to the hospital.", "The clinic opens at night."])]),
    ("Pedro wanted to learn to read English. Every night after work, he read one page of a children's book to his daughter. She helped him with the hard words. After six months, he read a whole newspaper article by himself.",
     [("Who is the main character?", "Pedro", ["his daughter", "his boss"]), ("What does Pedro want?", "to learn to read English", ["to find a new job", "to write a book"]),
      ("Who helps him?", "his daughter", ["his teacher", "his boss"]), ("How does the story end?", "He reads a newspaper article by himself.", ["He stops reading after one month.", "He writes a book for his daughter."])]),
]


def bank_stories():
    b = []
    for text, qs in SHORT:
        for q, ok, w in qs:
            b.append({"enun": f'<div class="texto-breve"><p>{text}</p></div>{q}', "ops": [ok] + w, "ok": 0, "pista": "Read the story again and look for the sentence that answers.", "exp": f"<strong>{ok}</strong>" + ("" if ok[-1] in ".?!" else ".")})
    return b


def bank_parts():
    labels = ["beginning", "problem", "solution", "ending"]
    items = [("Marco starts a new job at a diner.", 0), ("A boy spills milk, and his mother is upset.", 1), ("Marco cleans the floor and brings new milk.", 2),
             ("Marco goes home calm and happy.", 3), ("All summer, the ant works and the grasshopper sings.", 0), ("In winter, the grasshopper has no food.", 1),
             ("The ant gives him a little food.", 2), ("The ant tells him to work first next summer.", 3)]
    return [{"enun": f"Which part of the story is this? <em>{s}</em>", "ops": labels, "ok": k, "enOrden": True, "pista": "Beginning: who and what is going on. Problem: what goes wrong. Solution: how it is fixed. Ending: how things are at the end.",
             "exp": f"It is the <strong>{labels[k]}</strong>."} for s, k in items]


def bank_feel():
    items = [("Tom's face turned red, and he looked at the floor.", "embarrassed", ["proud", "hungry"]), ("Ana jumped up and down and shouted, “I passed!”", "excited", ["tired", "sad"]),
             ("Luis yawned and closed his eyes on the bus.", "tired", ["angry", "excited"]), ("Maria cried when she read the letter.", "sad", ["proud", "bored"]),
             ("Sam crossed his arms and shouted, “That's not fair!”", "angry", ["calm", "sleepy"]), ("Grandma smiled when her grandson got his diploma.", "proud", ["scared", "angry"]),
             ("Jin's hands shook before the test.", "nervous", ["bored", "happy"]), ("Rita looked at the clock again and again. Nothing happened all day.", "bored", ["excited", "scared"])]
    return [{"enun": f"How does the character feel? <em>{s}</em>", "ops": [ok] + w, "ok": 0, "pista": "Look at what the character does, says, or how the body reacts.", "exp": f"<strong>{ok}</strong>" + ("" if ok[-1] in ".?!" else ".")} for s, ok, w in items]


def practice():
    mods = [
        ("stories", "Read a short story", C.om("m1", "Who is in it, and what happens?")),
        ("parts", "Parts of a story", C.om("m2", "Beginning, problem, solution, or ending?")),
        ("feelings", "How does the character feel?", C.om("m3", "Use the clues.")),
    ]
    js = (C.js_datos("ST", bank_stories()) + C.js_datos("PA", bank_parts()) + C.js_datos("FE", bank_feel()) +
          'creaBanco("m1", ST);\ncreaBanco("m2", PA);\ncreaBanco("m3", FE);\n')
    return C.pagina_practica(N, LN.title(N), "Three activities · the exercises change every time · two tries on each one", mods, js)


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
