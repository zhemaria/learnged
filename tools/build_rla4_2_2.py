# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 4 · Lesson 2.2 · Informal and nonstandard usage.
All examples are written for this lesson.
Use: python3 tools/build_rla4_2_2.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
import rla34 as K

LN.level(4)
N = "2-2"

NONSTD = [("could of, would of, should of", "could have, would have, should have", "<em>I <strong>should have</strong> called.</em>"),
          ("me and him went", "he and I went", "<em><strong>He and I</strong> went to the store.</em>"), ("between you and I", "between you and me", "<em>This stays <strong>between you and me</strong>.</em>"),
          ("ain't", "isn't, aren't, am not", "<em>It <strong>isn't</strong> ready.</em>"), ("don't have no", "don't have any / have no", "<em>We <strong>don't have any</strong> milk.</em>"),
          ("he don't", "he doesn't", "<em>He <strong>doesn't</strong> work on Sundays.</em>"), ("we was", "we were", "<em>We <strong>were</strong> late.</em>"),
          ("irregardless", "regardless", "<em><strong>Regardless</strong> of the weather, we'll go.</em>"), ("less people", "fewer people (countable)", "<em><strong>Fewer</strong> people came this year.</em>"),
          ("good (as an adverb)", "well", "<em>She sings <strong>well</strong>.</em>"), ("real good", "really good / very good", "<em>The soup is <strong>really</strong> good.</em>"),
          ("them books", "those books", "<em>Hand me <strong>those</strong> books.</em>")]


def lesson():
    P = C.Practicas()
    s1 = f"""<p><strong>Nonstandard</strong> English is the English many people speak every day, at home or with friends. It is not "wrong" in conversation, but it is not accepted in formal writing, on job applications, or on the GED. The test asks you to replace it with <strong>standard</strong> English.</p>
{C.tabla("Nonstandard → standard", ["Nonstandard", "Standard", "Example"], [[f"<em>{a}</em>", b, c] for a, b, c in NONSTD])}
{C.caja("tip", "Why “could of” happens", "<p>When people say <em>could've</em> fast, it sounds like <em>could of</em>. But the word is <em>have</em>. If you can't decide, expand the contraction: <em>could've = could have</em>.</p>")}
{P("Check", "Which is standard?", ["If I had known, I would have come.", "If I had known, I would of come.", "If I would of known, I would of come."], 0, {1: "<em>would of</em> is nonstandard.", 2: "Two errors."}, "<strong>would have</strong>.")}"""

    s2 = f"""<p>Pronoun case (<em>I</em> or <em>me</em>, <em>he</em> or <em>him</em>) is one of the most common usage errors. Use the <strong>cover-up test</strong>: cover the other person and read the sentence with only the pronoun.</p>
{C.ejemplo("The cover-up test", [("1", "<em>Me and Luis fixed the car.</em> → Cover <em>and Luis</em>: <em>Me fixed the car.</em> ✗"), ("2", "<em>I fixed the car.</em> ✓ → <em><strong>Luis and I</strong> fixed the car.</em> (Polite order: the other person first.)"),
        ("3", "<em>The boss called Luis and I.</em> → Cover: <em>The boss called I.</em> ✗ → <em>The boss called Luis and <strong>me</strong>.</em> ✓")])}
<p>Also: <strong>fewer</strong> with things you can count (<em>fewer cars, fewer mistakes</em>), <strong>less</strong> with things you can't count (<em>less traffic, less money</em>). And <strong>good</strong> describes a thing (<em>a good job</em>); <strong>well</strong> describes an action (<em>you did well</em>).</p>
{P("Check", "Which is standard?", ["My wife and I bought a house.", "Me and my wife bought a house.", "My wife and me bought a house."], 0, {1: "Cover: <em>Me bought</em>.", 2: "Cover: <em>me bought</em>."}, "Cover: <em>I bought</em>.")}"""

    s3 = f"""<p><strong>Slang</strong> and <strong>texting</strong> language are informal too: <em>gonna, wanna, kinda, gotta, y'all, a lot of stuff, super, awesome, LOL, idk</em>. In the GED essay and in formal writing, use standard words.</p>
{LN.puente('''<p>Cuidado con algunos calcos del español: <em>make a party</em> → <strong>have/throw a party</strong>; <em>I have 30 years</em> → <strong>I am 30 years old</strong>; <em>more better</em> → <strong>better</strong>; <em>the people is</em> → <strong>the people are</strong> (<em>people</em> es plural en inglés); <em>explain me</em> → <strong>explain to me</strong>; <em>discuss about</em> → <strong>discuss</strong>.</p>''')}
{P("Check", "Which sentence is standard?", ["She explained the problem to me.", "She explained me the problem.", "She explained to me about the problem better."], 0, {1: "<em>explain</em> needs <em>to</em>.", 2: "Awkward and incorrect."}, "<strong>explained… to me</strong>.")}"""

    sections = [("s1", "Nonstandard and standard English", s1), ("s2", "I or me? fewer or less? good or well?", s2), ("s3", "Slang and calques from Spanish", s3)]
    homework = [("Listen.", "Listen to people around you for a day. Write five nonstandard expressions you hear and their standard form."), ("Cover-up.", "Write five sentences with two people as subject or object. Use the cover-up test."),
                ("Fewer/less.", "Write three sentences with <em>fewer</em> and three with <em>less</em>."), ("Calques.", "Make a list of English mistakes that come from Spanish that you or your friends make.")]
    quiz = [
        ("Standard for <em>could of</em>:", ["could have", "could has", "could of been"], 0, {1: "No.", 2: "No."}, "<strong>could have</strong>."),
        ("Which is standard?", ["He doesn't know.", "He don't know."], 0, {}, "<em>he doesn't</em>."),
        ("Which is standard?", ["We were tired.", "We was tired."], 0, {}, "<em>we were</em>."),
        ("Which is standard?", ["Between you and me, I'm nervous.", "Between you and I, I'm nervous."], 0, {}, "After a preposition: <em>me</em>."),
        ("Which is standard?", ["Fewer students came.", "Less students came."], 0, {}, "Countable: <em>fewer</em>."),
        ("Which is standard?", ["You did well.", "You did good."], 0, {}, "Action: <em>well</em>."),
        ("Which is standard?", ["We don't have any money.", "We don't have no money."], 0, {}, "No double negative."),
        ("Which is standard?", ["She and I work together.", "Her and me work together."], 0, {}, "Cover: <em>She works</em>, <em>I work</em>."),
        ("Which is standard?", ["I am 30 years old.", "I have 30 years."], 0, {}, "Age: <em>to be</em>."),
        ("Which is standard?", ["The people are waiting.", "The people is waiting."], 0, {}, "<em>people</em> is plural."),
    ]
    rows_r = [("Nonstandard forms", "I replace could of, ain't, he don't, double negatives.", "Some.", "Not yet (<a href=\"#s1\">review section 1</a>)."),
              ("Pronoun case", "I use the cover-up test for I/me.", "Sometimes.", "Not yet (<a href=\"#s2\">review section 2</a>)."),
              ("Calques", "I avoid Spanish-based errors in English.", "Some.", "Not yet (<a href=\"#s3\">review section 3</a>).")]
    closing = "<p>Next lesson: the formal <strong>transitions</strong> (however, therefore, moreover) and how to punctuate them.</p>"
    glossary = [("Standard English", "The English used in formal writing, school, and work."), ("Nonstandard", "Common in speech but not accepted in formal writing."),
                ("Double negative", "Two negatives in one clause: don't have no."), ("Calque", "A word-for-word translation from another language.")]
    connection = "<p>You can cut extra words. Today: replacing everyday speech with standard written English.</p><p><strong>What you need:</strong> your notebook.</p>"
    estd = LN.standards(["L.1.4", "L.1.3", "L.1.2"])
    return C.pagina_leccion(N, LN.title(N), "How we talk vs. how we write.", ["Language", "Editing"],
                            ["<strong>Replace</strong> nonstandard forms with standard English.", "<strong>Use</strong> I/me, fewer/less, good/well correctly.", "<strong>Avoid</strong> slang and calques from Spanish in formal writing."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("2-3", LN.title("2-3")), glossary, P)


def practice():
    b1 = K.mc([("<em>She could of passed if she studied.</em> Standard:", "could have", ["could had", "could of been"], "<strong>could have</strong>."),
               ("<em>It ain't ready yet.</em> Standard:", "isn't", ["ain't not", "aren't"], "<em>It <strong>isn't</strong> ready.</em>"),
               ("<em>We don't have no time.</em> Standard:", "don't have any", ["don't have none", "do have no"], "No double negative."),
               ("<em>He don't drive.</em> Standard:", "doesn't", ["do not", "don't not"], "<em>He <strong>doesn't</strong></em>."),
               ("<em>We was at the clinic.</em> Standard:", "were", ["is", "been"], "<em>We <strong>were</strong></em>."),
               ("<em>Hand me them keys.</em> Standard:", "those", ["these here", "them there"], "<em>those keys</em>."),
               ("<em>The food was real good.</em> Standard:", "really good", ["real well", "realer good"], "<em>really</em> modifies <em>good</em>."),
               ("<em>Irregardless, we'll go.</em> Standard:", "Regardless", ["Unregardless", "Disregardless"], "<strong>Regardless</strong>."),
               ("<em>Less people came this year.</em> Standard:", "Fewer", ["Lesser", "Littler"], "Countable: <strong>fewer</strong>.")], "How would it be written in a formal letter?")
    b2 = [K.gaps([("Luis and I", ["Me and Luis", "Luis and me"]), " are going to the meeting."], "Cover: <em>I am going</em>."),
          K.gaps(["The manager thanked Rosa and ", ("me", ["I", "myself"]), "."], "Cover: <em>thanked me</em>."),
          K.gaps(["There are ", ("fewer", ["less", "lesser"]), " jobs in town this year."], "<em>jobs</em> can be counted."),
          K.gaps(["I have ", ("less", ["fewer", "lesser"]), " time than I used to."], "<em>time</em> can't be counted."),
          K.gaps(["You handled the problem very ", ("well", ["good", "goodly"]), "."], "Action: <em>well</em>."),
          K.gaps(["I ", ("should have", ["should of", "should've of"]), " brought an umbrella."], "<em>should have</em>.")]
    b3 = K.mc([("Which fits a formal letter?", "We are going to discuss the new schedule.", ["We're gonna discuss about the new schedule.", "We gonna talk about the new schedule stuff."], "No <em>gonna</em>; <em>discuss</em> without <em>about</em>."),
               ("Which fits a formal letter?", "The results were very good.", ["The results were super awesome.", "The results were real good."], "Standard."),
               ("Which fits a formal letter?", "Please explain the policy to me.", ["Please explain me the policy.", "Pls explain me the policy."], "<em>explain… to me</em>."),
               ("Which fits a formal letter?", "We are planning a party for the retirees.", ["We are making a party for the retirees.", "We wanna make a party for the retirees."], "<em>plan/have/throw</em> a party."),
               ("Which fits a formal letter?", "Regardless of the cost, the repair is necessary.", ["Irregardless of the cost, the repair is necessary.", "Irregardless the cost, the repair is needed."], "<em>Regardless</em>.")], "Formal and standard.")
    return K.practice(N, [("standard", "Nonstandard → standard", "Choose the standard form.", "om", b1), ("gaps", "Choose the standard word", "Cover-up test, fewer/less, good/well.", "gaps", b2),
                          ("formal", "Which fits a formal letter?", "Slang and calques.", "om", b3)])


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
