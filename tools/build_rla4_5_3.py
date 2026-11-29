# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 4 · Lesson 5.3 · Drama: reading a play.
The scene "The Raise" is written for this lesson. Discussion of Susan Glaspell, Trifles (1916), public domain, with two short quotations.
Use: python3 tools/build_rla4_5_3.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
import rla34 as K

LN.level(4)
N = "5-3"

SCENE = [("dir", "A small kitchen, late at night. A pile of bills on the table. ROSA, 40s, sits with a calculator. Her son DANNY, 17, enters in his work uniform."),
         ("DANNY", "You're still up?"), ("ROSA", "(covering the bills with a newspaper) Just reading."), ("DANNY", "At midnight. With a calculator."),
         ("ROSA", "How was the store?"), ("DANNY", "(he sits, then pushes an envelope across the table) My manager gave me a raise. Two dollars more an hour."),
         ("ROSA", "(she doesn't open it) That money is for your college."), ("DANNY", "Mom. College is next year. The rent is next week."), ("dir", "Silence. ROSA lifts the newspaper and looks at the bills. She slowly opens the envelope.")]


def scene_html():
    out = []
    for who, t in SCENE:
        if who == "dir":
            out.append(f'<p class="acot"><em>{t}</em></p>')
        else:
            t = t.replace("(", "<em>(").replace(")", ")</em>")
            out.append(f'<p><span class="pj">{who}:</span> {t}</p>')
    return '<div class="drama texto-lectura">' + "".join(out) + "</div>"


def lesson():
    P = C.Practicas()
    s1 = f"""<p>A <strong>play</strong> (drama) is written to be performed. It has no narrator to tell you what characters think. You learn everything from:</p>
{C.tabla("The parts of a script", ["Part", "What it does", "How it looks"], [["Character names", "who is speaking", "in capitals or bold, before the line: <strong>ROSA:</strong>"],
        ["Dialogue", "what characters say", "after the name"], ["Stage directions", "setting, actions, tone of voice", "<em>in italics, often in parentheses</em>"]])}
<p>Read this short scene.</p>
{scene_html()}
<p class="nota-fina">“The Raise,” a scene written for this lesson.</p>
{P("Check", "What do the stage directions tell us at the start?", ["the place, the time, and the problem (the bills)", "what Danny is thinking", "how the play ends"], 0,
   {1: "Plays don't tell thoughts directly.", 2: "No."}, "Setting and situation.")}"""

    s2 = f"""<p>In drama, what characters <strong>do</strong> and <strong>don't say</strong> is as important as their words. This hidden meaning is called <strong>subtext</strong>.</p>
{C.tabla("Text and subtext", ["What happens", "What it means"], [["Rosa covers the bills and says <em>Just reading</em>.", "She is hiding money problems to protect her son."],
        ["Danny answers <em>At midnight. With a calculator.</em>", "He sees through her; he knows."], ["Danny pushes the envelope across the table.", "He offers his raise to help pay the rent."],
        ["Rosa doesn't open it, then slowly does.", "She resists, then accepts help from her son."]])}
{P("Check", "Why does Rosa say <em>That money is for your college</em>?", ["She wants to protect her son's future.", "She doesn't need money.", "She is angry about the raise."], 0, {1: "The bills say otherwise.", 2: "No sign of anger."}, "She puts his future first.")}"""

    s3 = f"""<p>A famous American one-act play, <strong><em>Trifles</em></strong> by Susan Glaspell (1916), is built on subtext. A farmer has been killed, and the men (the sheriff and the county attorney) search the house for clues while two women wait in the kitchen. The men ignore the kitchen. As the sheriff says:</p>
<div class="texto-lectura"><p><span class="pj">SHERIFF:</span> Nothing here but kitchen things.</p><p><span class="pj">HALE:</span> Well, women are used to worrying over trifles.</p></div>
<p class="nota-fina">Susan Glaspell, <em>Trifles</em>, 1916. Public domain.</p>
<p>A <strong>trifle</strong> is something small and unimportant. But the women, looking at the “trifles” of the kitchen (unfinished sewing, a broken birdcage), understand the lonely, hard life of the farmer's wife and find the truth the men miss. The title is <strong>ironic</strong>: the “trifles” are the most important clues.</p>
{LN.puente('''<p>En inglés, el texto teatral se llama <em>script</em> o <em>play</em>; las acotaciones son <em>stage directions</em>; el diálogo, <em>dialogue</em>; un acto, <em>act</em>; una escena, <em>scene</em>. Al leer una obra, imagínese el escenario: las acotaciones son las instrucciones para «ver» la obra.</p>''')}
{P("Check", "Why is the title <em>Trifles</em> ironic?", ["The small things the men ignore are the key clues.", "The play is very short.", "The women talk about food."], 0,
   {1: "Not the point.", 2: "Not the point."}, "What seems unimportant is the most important.")}"""

    sections = [("s1", "How a play is written", s1), ("s2", "Subtext: what is not said", s2), ("s3", "Trifles, 1916", s3)]
    homework = [("Write a scene.", "Write a short scene (6–8 lines) between two people with stage directions. Let one character hide something."), ("Subtext.", "Write the subtext of three lines from a movie or TV show you watched."),
                ("Read Trifles.", "<em>Trifles</em> is in the public domain and takes about 30 minutes to read. Find the birdcage. What does it mean?"), ("Perform.", "Read “The Raise” out loud with someone.")]
    quiz = [
        ("Stage directions tell…", ["the setting, actions, and tone", "the author's biography", "the price of tickets"], 0, {1: "No.", 2: "No."}, "Setting, actions, tone."),
        ("In a script, stage directions are usually…", ["in italics or parentheses", "in bold capitals", "in footnotes"], 0, {1: "That is for names.", 2: "No."}, "Italics or parentheses."),
        ("Subtext is…", ["the meaning under the words", "the title", "a list of characters"], 0, {1: "No.", 2: "No."}, "The meaning <strong>under</strong> the words."),
        ("Plays have no…", ["narrator", "dialogue", "characters"], 0, {1: "They do.", 2: "They do."}, "No <strong>narrator</strong>."),
        ("Why does Rosa cover the bills?", ["to hide money problems from her son", "to keep them dry", "to read the newspaper"], 0, {1: "No.", 2: "That is her excuse."}, "To hide the problem."),
        ("What does Danny offer?", ["his raise, to help with rent", "to quit school", "to move out"], 0, {1: "No.", 2: "No."}, "His <strong>raise</strong>."),
        ("A <em>trifle</em> is…", ["something small and unimportant", "a weapon", "a kind of bird"], 0, {1: "No.", 2: "No."}, "Small and unimportant."),
        ("Who ignores the kitchen in <em>Trifles</em>?", ["the men", "the women", "the farmer's wife"], 0, {1: "The opposite.", 2: "She is not there."}, "The <strong>men</strong>."),
        ("<em>Trifles</em> was written in…", ["1916", "1776", "2016"], 0, {1: "No.", 2: "No."}, "<strong>1916</strong>."),
        ("In drama, you learn about characters from…", ["what they say and do", "what the narrator explains"], 0, {}, "Words and actions."),
    ]
    rows_r = [("Script", "I can read dialogue and stage directions.", "Partly.", "Not yet (<a href=\"#s1\">review section 1</a>)."),
              ("Subtext", "I can explain what is not said.", "Partly.", "Not yet (<a href=\"#s2\">review section 2</a>)."),
              ("Trifles", "I can explain the irony of the title.", "Partly.", "Not yet (<a href=\"#s3\">review section 3</a>).")]
    closing = "<p>Topic 5 is complete. Topic 6 prepares a key GED skill: reading <strong>two passages</strong> together.</p>"
    glossary = [("Script", "The written text of a play."), ("Stage directions", "Instructions about setting, actions, and tone."), ("Subtext", "The meaning under the words."), ("Trifle", "Something small and unimportant.")]
    connection = "<p>You read short and long fiction. Today: drama, where everything comes from dialogue and stage directions.</p><p><strong>What you need:</strong> your notebook; a partner to read with, if possible.</p>"
    estd = LN.standards(["R.3.2", "R.3.3", "R.5.1", "R.4.3"])
    return C.pagina_leccion(N, LN.title(N), "Read what is said, and what is not.", ["Reading", "Literature", "Drama"],
                            ["<strong>Read</strong> dialogue and stage directions.", "<strong>Infer</strong> subtext from actions and silences.", "<strong>Explain</strong> irony in a classic play."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("6-1", LN.title("6-1")), glossary, P)


def practice():
    kinds = ["dialogue", "stage direction", "character name"]
    items = [("(she looks away)", 1), ("I told you I'd be late.", 0), ("MARCUS:", 2), ("A bus stop in the rain. Night.", 1), ("Don't worry about me.", 0), ("(slamming the door)", 1), ("GRANDMOTHER:", 2), ("Is that what you really think?", 0)]
    b1 = K.labels([(f"<em>{s}</em>", k, f"<strong>{kinds[k]}</strong>.") for s, k in items], kinds)
    b2 = K.mc([("<em>MOM: (smiling, but her hands shake) Everything's fine.</em> The subtext:", "She is worried but hiding it.", ["She is completely calm.", "She is angry at someone."], "Shaking hands."),
               ("<em>BOSS: Great idea. (He puts the paper in a drawer without reading it.)</em> The subtext:", "He doesn't really care about the idea.", ["He loves the idea.", "He will read it right away."], "Action vs. words."),
               ("<em>LUIS: (looking at his shoes) Sure, I studied a lot.</em> The subtext:", "He probably didn't study much.", ["He studied all night.", "He is proud of his work."], "Looking down."),
               ("<em>ANA: (after a long pause) Congratulations on the new job… in Texas.</em> The subtext:", "She is sad that he is moving away.", ["She is happy he is leaving.", "She wants to go to Texas too."], "The pause and <em>in Texas</em>."),
               ("<em>DAD: (handing over the car keys slowly) Be home by ten.</em> The subtext:", "He is nervous about letting his child drive.", ["He doesn't care what time she comes home.", "He wants to sell the car."], "Slowly.")], "What do actions and pauses tell you?")
    b3 = K.mc([("In “The Raise,” what does the envelope represent?", "Danny's wish to help his mother", ["a bill from the landlord", "a letter from the college"], "It holds his raise."),
               ("What does <em>At midnight. With a calculator.</em> show about Danny?", "He knows his mother is worried about money.", ["He is bad at math and needs his mother's help.", "He is tired and wants to go to sleep right away."], "He sees through her."),
               ("What is the main conflict of the scene?", "A mother's pride versus her family's need for money.", ["A fight between mother and son about the TV.", "A problem with Danny's manager at the store."], "Inner and family conflict."),
               ("What does the final stage direction suggest?", "Rosa decides to accept her son's help.", ["Rosa throws the money away.", "Rosa leaves the house."], "She opens the envelope.")], "Use the scene in the lesson.")
    return K.practice(N, [("parts", "Parts of a script", "Dialogue, directions, names.", "om", b1), ("subtext", "Subtext", "What is not said.", "om", b2),
                          ("scene", "“The Raise”", "Use the scene.", "om", b3)])


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
