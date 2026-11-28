# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 2 · Lesson 6.1 · Characters: traits and motives.
"The Promotion" is an original story written for this lesson.
Use: python3 tools/build_rla2_6_1.py
"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C

LN.level(2)
N = "6-1"

STORY = ["Teresa had worked at Midway Grocery for six years. She was always the first to arrive, and she knew the name of almost every customer. When old Mr. Bell couldn't reach the top shelf, Teresa got the coffee for him before he asked.",
         "One Monday, the manager, Mr. Grant, put a notice on the wall: <em>Assistant Manager position open. Apply by Friday.</em> Teresa read it three times. The job paid more, and her daughter would start college in the fall.",
         "But Teresa didn't apply. “My English isn't good enough for the paperwork,” she told her coworker Dennis. “And what if I make a mistake in front of everyone?”",
         "Dennis shook his head. “Teresa, you train every new cashier. You fixed the schedule when Mr. Grant was sick. You already do the job. You just don't get paid for it.”",
         "That night, Teresa sat at her kitchen table with a dictionary and a pencil. She wrote her application slowly, checking every word. On Friday morning, before anyone else arrived, she slid it under Mr. Grant's door.",
         "Two weeks later, Mr. Grant called her into his office. He was smiling."]


def lesson():
    P = C.Practicas()
    story = "".join(f"<p>{x}</p>" for x in STORY)
    plain = " ".join(STORY).replace("<em>", "").replace("</em>", "")
    s1 = f"""<p>In Level 1 you found <strong>who</strong> is in a story. Now you will go deeper: <strong>what kind of person</strong> each character is, and <strong>why</strong> they do what they do.</p>
<div class="texto-lectura"><p class="tit-texto"><strong>The Promotion</strong></p>{story}</div>
<p>{LN.listen(plain, "Listen to the story", 0.9)}</p>
<p class="nota-fina">Original story written for this lesson. Teresa, Dennis, Mr. Grant, and Mr. Bell are invented characters.</p>
{P("Check", "What is Teresa's problem?", ["She wants the job but is afraid to apply.", "She doesn't like her coworkers.", "The store is closing."], 0,
   {1: "She talks with Dennis as a friend.", 2: "Nothing says the store is closing."}, "She wants the promotion, but she is <strong>afraid</strong> her English isn't good enough.")}"""

    s2 = f"""<p><strong>Character traits</strong> are words that describe what a person is like inside: <em>kind, hardworking, shy, honest, brave, stubborn</em>. Stories rarely say the trait directly. You figure it out from what the character <strong>does</strong>, <strong>says</strong>, and <strong>thinks</strong>, and from what <strong>others say</strong> about him or her.</p>
{C.tabla("Teresa's traits and the evidence", ["Trait", "Evidence in the story"], [["hardworking", "“She was always the first to arrive.” She trains new cashiers and fixed the schedule."],
        ["kind, caring", "She gets the coffee for Mr. Bell before he asks."], ["unsure of herself (at first)", "“My English isn't good enough… what if I make a mistake?”"],
        ["brave, determined (at the end)", "She writes the application slowly with a dictionary and turns it in."]])}
{C.caja("tip", "Trait vs. feeling", "<p>A <strong>feeling</strong> changes quickly (nervous, happy, tired). A <strong>trait</strong> is part of who the person is (hardworking, kind). Teresa <em>feels</em> nervous, but she <em>is</em> hardworking.</p>")}
{P("Check", "Which trait describes Dennis best?", ["supportive: he encourages Teresa", "lazy", "jealous"], 0,
   {1: "Nothing in the story shows that.", 2: "He wants her to get the job."}, "<strong>Supportive</strong>: he reminds Teresa of everything she already does.")}"""

    s3 = f"""<p>A <strong>motive</strong> is the reason a character does something. Ask “<strong>Why?</strong>”:</p>
{C.tabla("Motives", ["Action", "Why? (motive)"], [["Teresa wants the job.", "It pays more, and her daughter will start college."], ["At first, she doesn't apply.", "She is afraid her English is not good enough and of making mistakes in public."],
        ["Dennis talks to her.", "He believes in her and thinks it's unfair that she does the work without the pay."], ["She slides the application under the door early.", "She is still a little shy; she doesn't want an audience."]])}
{LN.puente('''<p>Palabras para describir el carácter: <em>hardworking</em> (trabajador), <em>shy</em> (tímido), <em>stubborn</em> (terco), <em>reliable</em> (confiable), <em>caring</em> (atento, cariñoso), <em>proud</em> (orgulloso), <em>brave</em> (valiente), <em>generous</em> (generoso). Cuidado con <em>sensible</em>: en inglés significa «sensato», no «sensible» (que es <em>sensitive</em>).</p>''')}
{P("Check", "Why does Teresa want the promotion?", ["It pays more, and her daughter will go to college.", "She wants to be the boss of Dennis.", "Mr. Grant asked her to apply."], 0,
   {1: "The story doesn't say that.", 2: "He only put a notice on the wall."}, "Her <strong>motive</strong>: more pay for her daughter's college.")}"""

    s4 = f"""<p>Characters often <strong>change</strong> during a story. Compare Teresa at the beginning and at the end:</p>
{C.tabla("How Teresa changes", ["Beginning", "End"], [["afraid to apply; doubts her English", "writes the application and turns it in"], ["sees only her weaknesses", "listens to Dennis and sees her strengths"]])}
{C.caja("tip", "An open ending", "<p>The story ends with Mr. Grant smiling. The writer doesn't say if Teresa got the job, but the clue (he is smiling) suggests good news. This is an <strong>inference</strong>: a conclusion from clues.</p>")}
{P("Check", "What can you infer from the last sentence?", ["Teresa probably got good news.", "Teresa lost her job.", "Mr. Grant is angry."], 0,
   {1: "He is smiling: does that sound like bad news?", 2: "He is smiling."}, "The smile is a clue: <strong>probably good news</strong>.")}"""

    sections = [("s1", "Read the story", s1), ("s2", "Character traits", s2), ("s3", "Motives: why characters act", s3), ("s4", "How characters change", s4)]
    homework = [("Describe someone.", "Choose a person you admire. Write three traits and one piece of evidence for each."),
                ("Motives.", "Think of a decision you made this year. Write what you did and why (your motive)."),
                ("What happened next?", "Write the next scene of “The Promotion”: what does Mr. Grant say?"),
                ("Trait words.", "Make cards with eight trait words in English. Use each in a sentence.")]
    quiz = [
        ("A character <strong>trait</strong> is…", ["what a person is like inside", "how a person looks", "where the story happens"], 0, {1: "That is appearance.", 2: "That is the setting."}, "What a person is like <strong>inside</strong>."),
        ("How do you find a trait?", ["From what the character does, says, and thinks", "Only from the title"], 0, {}, "From <strong>actions, words, and thoughts</strong>."),
        ("Which detail shows Teresa is kind?", ["She gets coffee for Mr. Bell before he asks.", "She reads the notice three times.", "She works at a grocery store."], 0,
         {1: "That shows interest.", 2: "That is just a fact."}, "Helping Mr. Bell shows she is <strong>kind</strong>."),
        ("A <strong>motive</strong> is…", ["the reason a character does something", "the end of the story", "a character's name"], 0, {1: "No.", 2: "No."}, "The <strong>reason</strong> (why)."),
        ("Why didn't Teresa apply at first?", ["She was afraid her English wasn't good enough.", "She didn't want more money.", "Dennis told her not to."], 0,
         {1: "She needed more money.", 2: "Dennis encouraged her."}, "She was <strong>afraid</strong>."),
        ("“Nervous” is a…", ["feeling", "trait"], 0, {}, "A <strong>feeling</strong>: it changes quickly."),
        ("“Hardworking” is a…", ["trait", "feeling"], 0, {}, "A <strong>trait</strong>: part of who she is."),
        ("How does Teresa change?", ["From afraid to brave enough to apply", "From kind to rude"], 0, {}, "From <strong>afraid</strong> to <strong>determined</strong>."),
        ("What does Dennis tell Teresa?", ["She already does the job.", "She should quit.", "Her English is bad."], 0, {1: "No.", 2: "No."}, "“<strong>You already do the job.</strong>”"),
        ("An <strong>inference</strong> is…", ["a conclusion from clues", "a sentence you copy from the text"], 0, {}, "A <strong>conclusion from clues</strong>."),
    ]
    rows_r = [
        ("Traits", "I name a character's traits and give evidence.", "I name traits but forget the evidence.", "I mix traits and feelings (<a href=\"#s2\">review section 2</a>)."),
        ("Motives", "I explain why characters act.", "I explain some actions.", "I am not sure (<a href=\"#s3\">review section 3</a>)."),
        ("Change", "I describe how a character changes.", "I see the change but can't explain it.", "I don't notice it (<a href=\"#s4\">review section 4</a>)."),
    ]
    closing = "<p>You can describe characters and their motives. Next you will study the <strong>plot</strong>: how a story builds to a turning point and then ends.</p>"
    glossary = [("Trait", "A word that describes what a person is like inside: kind, brave."), ("Motive", "The reason a character does something."),
                ("Evidence", "Details from the text that support an answer."), ("Inference", "A conclusion you make from clues.")]
    connection = ("<p>You can find the main idea of informational texts. Now you will read a longer story and think about its characters.</p><p><strong>What you need:</strong> your notebook.</p>")
    estd = LN.standards(["R.3.2", "R.3.3"])
    return C.pagina_leccion(N, LN.title(N), "What kind of person is she, and why does she act that way?", ["Reading", "Literature"],
                            ["<strong>Describe</strong> characters with trait words and evidence.", "<strong>Tell</strong> traits from feelings.",
                             "<strong>Explain</strong> characters' motives.", "<strong>Describe</strong> how a character changes."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("6-2", LN.title("6-2")), glossary, P)


# ---------------------------------------------------------------- practice
SHORT = [("Every Sunday, Mr. Ruiz drives his elderly neighbor to church. He never asks for gas money.", "generous", ["selfish", "lazy"]),
         ("Kim found a $20 bill on the bus floor. She gave it to the driver and asked him to keep it in case someone came back for it.", "honest", ["greedy", "careless"]),
         ("Even after failing the test twice, Omar studied every night and took it again.", "determined", ["lazy", "shy"]),
         ("When the teacher asked a question, Lucy looked down at her desk and didn't raise her hand, even though she knew the answer.", "shy", ["rude", "proud"]),
         ("Jake refused to ask for directions, even after driving in circles for an hour.", "stubborn", ["patient", "humble"]),
         ("Ana listened quietly while her friend cried, then made her a cup of tea.", "caring", ["angry", "bored"]),
         ("Carlos ran into the burning building to save the neighbor's dog.", "brave", ["timid", "lazy"]),
         ("Rita always arrives on time, finishes her work, and keeps her promises.", "reliable", ["careless", "dishonest"])]
MOTIVES = [("Luis works a second job on weekends. He wants to buy his mother a house.", "to buy his mother a house", ["to meet new people", "because he is bored"]),
           ("Sofia took an English class at night. Her son's teacher only speaks English, and Sofia wants to talk with her.", "to talk with her son's teacher", ["to get a new job", "because her friend did"]),
           ("Pedro quit smoking. His doctor warned him about his lungs, and he wants to see his grandchildren grow up.", "to stay healthy for his family", ["to save time", "because smoking is expensive"]),
           ("Mrs. Lee closed her store early. Her daughter's school play started at six.", "to see her daughter's play", ["because she was sick", "to save electricity"])]


def bank_trait():
    return [{"enun": f'<div class="texto-breve"><p>{t}</p></div>Which trait does the character show?', "ops": [ok] + w, "ok": 0, "pista": "What does the action tell you about the person?", "exp": f"<strong>{ok}</strong>."} for t, ok, w in SHORT]


def bank_motive():
    return [{"enun": f'<div class="texto-breve"><p>{t}</p></div>What is the motive?', "ops": [ok] + w, "ok": 0, "pista": "Look for the reason in the text: wants to…, because…", "exp": f"<strong>{ok}</strong>."} for t, ok, w in MOTIVES]


def bank_story():
    plain = "".join(f"<p>{x}</p>" for x in STORY)
    items = [("How long has Teresa worked at Midway Grocery?", "six years", ["six months", "two weeks"]), ("Who encourages Teresa?", "Dennis", ["Mr. Bell", "her daughter"]),
             ("What does Teresa use to write her application?", "a dictionary and a pencil", ["a computer", "Dennis's help"]),
             ("When does she turn it in?", "Friday morning, before anyone arrives", ["Monday at noon", "she never turns it in"]),
             ("What does the new job offer?", "more pay", ["fewer hours", "a car"])]
    return [{"enun": f'<div class="texto-breve">{plain}</div>{q}', "ops": [ok] + w, "ok": 0, "pista": "Find the sentence in the story.", "exp": f"<strong>{ok}</strong>."} for q, ok, w in items]


def practice():
    mods = [
        ("traits", "Which trait?", C.om("m1", "Actions show what a person is like.")),
        ("motives", "What is the motive?", C.om("m2", "Why does the character do it?")),
        ("story", "The Promotion", C.om("m3", "Find the answer in the story.")),
    ]
    js = (C.js_datos("TR", bank_trait()) + C.js_datos("MO", bank_motive()) + C.js_datos("ST", bank_story()) +
          'creaBanco("m1", TR);\ncreaBanco("m2", MO);\ncreaBanco("m3", ST);\n')
    return C.pagina_practica(N, LN.title(N), "Three activities · the exercises change every time · two tries on each one", mods, js)


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
