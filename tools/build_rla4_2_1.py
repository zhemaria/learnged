# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 4 · Lesson 2.1 · Wordiness and awkward sentences.
All examples are written for this lesson.
Use: python3 tools/build_rla4_2_1.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
import rla34 as K

LN.level(4)
N = "2-1"

WORDY = [("due to the fact that", "because"), ("at this point in time", "now"), ("in order to", "to"), ("in the event that", "if"), ("has the ability to", "can"),
         ("a large number of", "many"), ("each and every", "every"), ("the reason why is because", "because"), ("in spite of the fact that", "although"), ("make a decision", "decide")]
REDUND = [("past history", "history"), ("free gift", "gift"), ("end result", "result"), ("repeat again", "repeat"), ("advance planning", "planning"), ("true facts", "facts"),
          ("return back", "return"), ("completely finished", "finished"), ("12 noon", "noon"), ("each individual person", "each person")]


def lesson():
    P = C.Practicas()
    s1 = f"""<p><strong>Wordiness</strong> means using more words than you need. Wordy writing is slower to read and sounds less confident. The GED asks you to choose the version that says the same thing <strong>clearly and concisely</strong> (in few words).</p>
{C.tabla("Wordy phrases and their short forms", ["Wordy", "Concise"], [[f"<em>{a}</em>", f"<em>{b}</em>"] for a, b in WORDY])}
{K.ok_bad("Because the bus was late, we missed the start.", "Due to the fact that the bus was late, we missed the start of the beginning.")}
{P("Check", "Concise version of <em>In order to apply, you have to fill out the form.</em>", ["To apply, fill out the form.", "In order to be able to apply, you need to fill out the form completely.", "Applying in order to fill out the form."], 0,
   {1: "Even wordier.", 2: "The meaning changed."}, "<strong>To apply, fill out the form.</strong>")}"""

    s2 = f"""<p>A <strong>redundancy</strong> says the same thing twice: <em>free gift</em> (all gifts are free), <em>return back</em> (return already means go back).</p>
{C.tabla("Redundant phrases", ["Redundant", "Concise"], [[f"<em>{a}</em>", f"<em>{b}</em>"] for a, b in REDUND])}
{C.caja("ojo", "Concise does not mean incomplete", "<p>Don't cut words that carry meaning. <em>The meeting is at noon on Tuesday in Room 4</em> is long, but every word is needed. Cut only what repeats or adds nothing.</p>")}
{P("Check", "Which is <strong>not</strong> redundant?", ["We will return at noon.", "We will return back at 12 noon.", "We will return back again at noon."], 0, {1: "<em>back</em> and <em>12</em> repeat.", 2: "<em>back again</em> repeats."}, "<strong>We will return at noon.</strong>")}"""

    s3 = f"""<p>An <strong>awkward</strong> sentence is grammatically possible but hard to follow: the order is strange, the verb is hidden, or the sentence is passive for no reason.</p>
{C.tabla("Three fixes for awkward sentences", ["Problem", "Awkward", "Better"], [["Hidden verb (a noun instead of a verb)", "<em>The committee made a decision to give consideration to the plan.</em>", "<em>The committee decided to consider the plan.</em>"],
        ["Unneeded passive voice", "<em>The report was written by Ana, and it was read by the manager.</em>", "<em>Ana wrote the report, and the manager read it.</em>"],
        ["Empty openers", "<em>There are many students who work at night.</em> · <em>It is important to note that the clinic is closed.</em>", "<em>Many students work at night.</em> · <em>The clinic is closed.</em>"]])}
{LN.puente('''<p>En español escrito se valora a veces el estilo largo y adornado («Por medio de la presente me permito informarle que…»). En inglés profesional y en el GED se valora lo directo: <em>I am writing to tell you that…</em> o simplemente la noticia. Más corto suele sonar más seguro y más respetuoso del tiempo del lector.</p>''')}
{P("Check", "Better version of <em>The letter was signed by the director.</em> (if the director is what matters)", ["The director signed the letter.", "The letter, it was signed by the director.", "It was the director by whom the letter was signed."], 0,
   {1: "Extra pronoun.", 2: "Awkward."}, "Active voice: <strong>The director signed the letter.</strong>")}"""

    sections = [("s1", "Wordy phrases", s1), ("s2", "Redundancy", s2), ("s3", "Awkward sentences", s3)]
    homework = [("Cut it.", "Write a 60-word paragraph about your day. Rewrite it in 40 words without losing any information."), ("Hunt.", "Find three wordy phrases in letters from a bank, a school, or the government. Rewrite them."),
                ("Active.", "Rewrite five passive sentences in the active voice."), ("Your writing.", "Go back to your Level 3 argument and cut ten unnecessary words.")]
    quiz = [
        ("Concise means…", ["saying it clearly in few words", "using long words", "leaving out important facts"], 0, {1: "No.", 2: "No."}, "Clear and <strong>short</strong>."),
        ("<em>due to the fact that</em> =", ["because", "although", "unless"], 0, {1: "No.", 2: "No."}, "<strong>because</strong>."),
        ("<em>at this point in time</em> =", ["now", "later", "then"], 0, {1: "No.", 2: "No."}, "<strong>now</strong>."),
        ("<em>has the ability to</em> =", ["can", "must", "should"], 0, {1: "No.", 2: "No."}, "<strong>can</strong>."),
        ("Which is redundant?", ["free gift", "free class", "small gift"], 0, {1: "Not every class is free.", 2: "Not every gift is small."}, "All gifts are free."),
        ("Which is redundant?", ["repeat again", "repeat the question"], 0, {}, "<em>repeat</em> already means again."),
        ("<em>The decision was made by the board.</em> Active voice:", ["The board made the decision.", "The decision, the board made it."], 0, {}, "Subject does the action."),
        ("<em>There are many people who think…</em> Concise:", ["Many people think…", "There are people, many, who think…"], 0, {}, "Cut the empty opener."),
        ("<em>make a decision</em> =", ["decide", "think", "choose later"], 0, {1: "No.", 2: "No."}, "<strong>decide</strong>."),
        ("Should you cut words that carry meaning?", ["No", "Yes"], 0, {}, "Cut only what adds nothing."),
    ]
    rows_r = [("Wordiness", "I replace wordy phrases with short ones.", "Sometimes.", "Not yet (<a href=\"#s1\">review section 1</a>)."),
              ("Redundancy", "I find and cut redundancies.", "Sometimes.", "Not yet (<a href=\"#s2\">review section 2</a>)."),
              ("Awkward", "I fix hidden verbs, unneeded passives, and empty openers.", "Some.", "Not yet (<a href=\"#s3\">review section 3</a>).")]
    closing = "<p>You can make sentences lean. Next: replacing <strong>informal and nonstandard</strong> English with standard English.</p>"
    glossary = [("Wordiness", "Using more words than needed."), ("Concise", "Clear and brief."), ("Redundancy", "Saying the same thing twice."),
                ("Passive voice", "The subject receives the action: The letter was signed."), ("Active voice", "The subject does the action: The director signed.")]
    connection = "<p>Topic 2 is about clear, formal writing. Today: cutting the words you don't need.</p><p><strong>What you need:</strong> your notebook and a pencil to cross out words.</p>"
    estd = LN.standards(["L.1.8", "W.3"])
    return C.pagina_leccion(N, LN.title(N), "Say more with less.", ["Language", "Editing", "Writing"],
                            ["<strong>Replace</strong> wordy phrases.", "<strong>Cut</strong> redundancies.", "<strong>Fix</strong> awkward sentences with active verbs."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("2-2", LN.title("2-2")), glossary, P)


def practice():
    allw = [b for _, b in WORDY]
    b1 = K.mc([(f"Concise form of <em>{a}</em>:", b, [x for x in allw if x != b][i % 6:i % 6 + 2], f"<strong>{b}</strong>.") for i, (a, b) in enumerate(WORDY)], "Say it in one or two words.")
    alln = [b for _, b in REDUND]
    b2 = K.mc([(f"Concise form of <em>{a}</em>:", b, [a + " again", "the " + a], f"<strong>{b}</strong>.") for a, b in REDUND[:8]], "Which word already says it?")
    b3 = K.mc([("Which version is best?", "The city will repair the bridge next year.", ["The bridge will be repaired by the city at some point next year.", "The city, next year the bridge."], "Active and concise."),
               ("Which version is best?", "Many parents asked for a later start time.", ["There were many parents who made requests for a later start time.", "Many parents a later start time."], "Concise."),
               ("Which version is best?", "We need to decide by Friday.", ["We need to make a decision about this by the day of Friday.", "Deciding by Friday, we."], "Verb, not noun."),
               ("Which version is best?", "Because prices rose, sales fell.", ["Due to the fact that prices went up, there was a fall in sales.", "Because prices rose sales."], "Concise."),
               ("Which version is best?", "The nurse explained the results clearly.", ["The results were explained by the nurse in a way that was clear.", "The nurse, clearly the results."], "Active."),
               ("Which version is best?", "Please reply by Monday.", ["Please be so kind as to reply back to us by Monday.", "Reply Monday please back."], "Concise and polite.")], "Same meaning, fewer words, active verbs, and still a complete, correct sentence.")
    return K.practice(N, [("wordy", "Wordy phrases", "Choose the short form.", "om", b1), ("redundant", "Redundancies", "Cut the repetition.", "om", b2),
                          ("best", "Choose the best version", "Like a GED editing item.", "om", b3)])


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
