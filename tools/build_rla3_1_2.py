# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 3 · Lesson 1.2 · Fragments and how to fix them.
All examples are written for this lesson.
Use: python3 tools/build_rla3_1_2.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
import rla34 as K

LN.level(3)
N = "1-2"


def lesson():
    P = C.Practicas()
    s1 = f"""<p>A <strong>fragment</strong> is a piece of a sentence that is written as if it were a complete sentence: it starts with a capital letter and ends with a period, but something is missing. A complete sentence needs three things:</p>
<ol><li>a <strong>subject</strong> (who or what),</li><li>a <strong>complete verb</strong> (what the subject does or is),</li><li>a <strong>complete thought</strong> (it does not leave you waiting).</li></ol>
{C.tabla("Three kinds of fragments", ["What is missing", "Fragment", "Fixed"], [["the subject", "<em>Works at the hospital on weekends.</em>", "<em><strong>My aunt</strong> works at the hospital on weekends.</em>"],
        ["a complete verb", "<em>The children waiting for the bus.</em>", "<em>The children <strong>are</strong> waiting for the bus.</em>"],
        ["a complete thought", "<em>Because the store was closed.</em>", "<em>We went home because the store was closed.</em>"]])}
{P("Check", "What is missing in <em>Running late again this morning.</em>?", ["a subject and a complete verb", "only a period", "nothing"], 0, {1: "It already has a period.", 2: "Who is running late?"}, "We don't know <strong>who</strong>, and <em>running</em> alone is not a complete verb: <em>I was running late again this morning.</em>")}"""

    s2 = f"""<p>On the GED test, the most common fragment is a <strong>dependent clause</strong> standing alone (Lesson 1.1). It often comes right after the sentence it belongs to:</p>
{K.ok_bad("I didn't finish the application because the website kept crashing.", "I didn't finish the application. Because the website kept crashing.", "Fix: join the fragment to the sentence before it.")}
{K.ok_bad("Although the rent is high, the apartment is close to my job.", "Although the rent is high. The apartment is close to my job.", "Fix: join it to the sentence after it, with a comma.")}
<p>Other fragments start with words like <em>for example, such as, especially, like,</em> or an <em>-ing</em> word:</p>
{K.ok_bad("The clinic offers free services, such as flu shots and blood pressure checks.", "The clinic offers free services. Such as flu shots and blood pressure checks.")}
{K.ok_bad("She studied every night, hoping to pass the test in June.", "She studied every night. Hoping to pass the test in June.")}
{P("Check", "How do you fix: <em>We waited two hours. While the mechanic fixed the brakes.</em>", ["We waited two hours while the mechanic fixed the brakes.", "We waited two hours. While, the mechanic fixed the brakes.", "We waited. Two hours while the mechanic fixed the brakes."], 0,
   {1: "A comma doesn't fix it: it is still alone.", 2: "Now there are two fragments."}, "Join the dependent clause to the sentence before it.")}"""

    s3 = f"""<p>There are two ways to fix a fragment:</p>
{C.tabla("Two fixes", ["Fix", "Example"], [["<strong>Join</strong> it to the sentence next to it.", "<em>We took the train. Because of the snow.</em> → <em>We took the train because of the snow.</em>"],
        ["<strong>Add</strong> what is missing (subject, verb, or the rest of the thought).", "<em>Because of the snow.</em> → <em>The buses were late because of the snow.</em>"]])}
{C.caja("tip", "The “I believe that…” test", "<p>Put <em>I believe that</em> in front of the group of words. If the result makes sense, it is a sentence. <em>I believe that the buses were late.</em> ✓ <em>I believe that because of the snow.</em> ✗ → fragment.</p>")}
{LN.puente('''<p>En español se puede omitir el sujeto: «Trabaja en el hospital» es una oración completa porque el verbo dice quién. En inglés <strong>no</strong>: <em>Works at the hospital</em> es un fragmento. Siempre hace falta <em>He works…</em>, <em>She works…</em>, <em>It is…</em></p>''')}
{P("Check", "Which is a complete sentence?", ["It is cold today.", "Is cold today.", "Cold today because of the wind."], 0, {1: "English needs the subject <em>it</em>.", 2: "No subject, no verb."}, "<strong>It is cold today.</strong>")}"""

    s4 = f"""<p>This note has <strong>three fragments</strong>. Find them, then compare with the answer.</p>
{K.text("Dear Ms. Patel, I will not be at work on Friday. Because I have a doctor's appointment in the morning. I can come in at 2 p.m. If that is all right with you. I will finish the inventory report before I leave on Thursday. Especially the section about the new supplies. Thank you, Jorge", "Note written for this lesson.")}
<details class="transc"><summary>Show the answer</summary>
{K.text("Dear Ms. Patel, I will not be at work on Friday <strong>because I have a doctor's appointment in the morning</strong>. I can come in at 2 p.m. <strong>if that is all right with you</strong>. I will finish the inventory report before I leave on Thursday, <strong>especially the section about the new supplies</strong>. Thank you, Jorge")}</details>"""

    sections = [("s1", "What is a fragment?", s1), ("s2", "The fragments the GED likes", s2), ("s3", "Two ways to fix a fragment", s3), ("s4", "Fix the note", s4)]
    homework = [("Find them.", "Look at text messages or social media posts. Find five fragments. (In a text message they are fine; in a letter or on the GED they are not.)"),
                ("Fix them.", "Write each of your five fragments as a complete sentence."), ("Write a note.", "Write a short note to a boss or a teacher (five sentences). Check each one with the “I believe that…” test."),
                ("Read aloud.", "Read your note out loud. Does every sentence sound finished?")]
    quiz = [
        ("A fragment is…", ["an incomplete sentence written as if it were complete", "a sentence that is too long", "a sentence with a comma"], 0, {1: "That can be a run-on.", 2: "Commas are fine."}, "An <strong>incomplete</strong> sentence."),
        ("Which is a fragment?", ["Because the line was so long.", "The line was so long.", "We left because the line was so long."], 0, {1: "Complete.", 2: "Complete."}, "<strong>Because the line was so long.</strong> It leaves you waiting."),
        ("Which is a fragment?", ["Waiting for the doctor in the hall.", "I was waiting for the doctor.", "The doctor is late."], 0, {1: "Complete.", 2: "Complete."}, "No subject and no complete verb."),
        ("What is missing in <em>Is open until nine.</em>?", ["the subject", "the verb", "the period"], 0, {1: "<em>Is</em> is the verb.", 2: "It has a period."}, "The subject: <strong>The store</strong> is open until nine."),
        ("What is missing in <em>The workers in the parking lot.</em>?", ["the verb", "the subject", "a comma"], 0, {1: "<em>The workers</em> is the subject.", 2: "No."}, "The verb: The workers <strong>are</strong> in the parking lot."),
        ("Fix: <em>I like many sports. Especially soccer.</em>", ["I like many sports, especially soccer.", "I like many sports. Especially, soccer.", "I like. Many sports especially soccer."], 0, {1: "Still a fragment.", 2: "Now there are two fragments."}, "Join it with a comma."),
        ("Fix: <em>When you get home. Call me.</em>", ["When you get home, call me.", "When you get home call. Me.", "When. You get home call me."], 0, {1: "No.", 2: "No."}, "<strong>When you get home, call me.</strong>"),
        ("Which test helps you find fragments?", ["Put “I believe that…” in front", "Count the words", "Look for long words"], 0, {1: "Length doesn't matter.", 2: "No."}, "The <strong>I believe that</strong> test."),
        ("Which is a complete sentence?", ["Go home.", "Going home.", "To go home."], 0, {1: "No subject, no complete verb.", 2: "No subject, no complete verb."}, "<strong>Go home.</strong> A command: the subject <em>you</em> is understood."),
        ("Which word often starts a fragment?", ["such as", "the", "she"], 0, {1: "No.", 2: "<em>She</em> is a subject."}, "<strong>such as</strong> (also <em>for example, especially</em>)."),
    ]
    rows_r = [("Find fragments", "I can find fragments in a text.", "I find some of them.", "I don't see them yet (<a href=\"#s1\">review section 1</a>)."),
              ("Dependent clauses", "I never leave a because/when/although clause alone.", "I do it sometimes.", "I am not sure (<a href=\"#s2\">review section 2</a>)."),
              ("Fix fragments", "I fix fragments by joining or by adding what is missing.", "I can fix some of them.", "I don't know how yet (<a href=\"#s3\">review section 3</a>).")]
    closing = "<p>You can find and fix fragments. Next you will learn the opposite problem: sentences that are joined incorrectly, called <strong>run-ons</strong> and <strong>comma splices</strong>.</p>"
    glossary = [("Fragment", "A piece of a sentence written as if it were complete."), ("Complete thought", "A group of words that does not leave you waiting for more."),
                ("Command", "A sentence that tells someone to do something; the subject <em>you</em> is understood.")]
    connection = "<p>You know independent and dependent clauses. Today you will use that to find <strong>fragments</strong> and fix them.</p><p><strong>What you need:</strong> your notebook.</p>"
    estd = LN.standards(["L.2.2", "W.3"])
    return C.pagina_leccion(N, LN.title(N), "A sentence needs a subject, a verb, and a complete thought.", ["Language", "Sentence structure"],
                            ["<strong>Recognize</strong> three kinds of fragments.", "<strong>Fix</strong> fragments by joining or adding what is missing.", "<strong>Edit</strong> a short note for fragments."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("1-3", LN.title("1-3")), glossary, P)


def practice():
    kinds = ["complete sentence", "fragment"]
    items = [("Because the rent went up again.", 1), ("The rent went up again.", 0), ("Looking for a new job in the city.", 1), ("She is looking for a new job.", 0),
             ("For example, the library and the park.", 1), ("Please close the door.", 0), ("If the baby is sick tomorrow.", 1), ("We will stay home if the baby is sick.", 0),
             ("The man who lives upstairs.", 1), ("The man who lives upstairs plays the guitar.", 0), ("Is very expensive.", 1), ("It is very expensive.", 0)]
    b1 = K.labels([(f"<em>{s}</em>", k, f"<strong>{kinds[k]}</strong>.") for s, k in items], kinds, "Try the “I believe that…” test.")
    b2 = K.mc([("Fix: <em>We missed the bus. Because the alarm didn't ring.</em>", "We missed the bus because the alarm didn't ring.", ["We missed the bus. Because, the alarm didn't ring.", "We missed. The bus because the alarm didn't ring."], "Join the dependent clause."),
               ("Fix: <em>After the meeting ended. Everyone went to lunch.</em>", "After the meeting ended, everyone went to lunch.", ["After the meeting ended everyone. Went to lunch.", "After the meeting. Ended everyone went to lunch."], "Join with a comma."),
               ("Fix: <em>The class covers many topics. Such as writing and reading.</em>", "The class covers many topics, such as writing and reading.", ["The class covers many topics. Such, as writing and reading.", "The class covers. Many topics such as writing and reading."], "Join with a comma."),
               ("Fix: <em>He saved money all year. Hoping to buy a car.</em>", "He saved money all year, hoping to buy a car.", ["He saved money. All year hoping to buy a car.", "He saved money all year. Hoping, to buy a car."], "Join the -ing phrase with a comma."),
               ("Fix: <em>Works two jobs to help her family.</em>", "She works two jobs to help her family.", ["Works two jobs. To help her family.", "Working two jobs to help her family."], "Add the subject."),
               ("Fix: <em>The kids playing in the yard.</em>", "The kids are playing in the yard.", ["The kids playing. In the yard.", "Playing in the yard the kids."], "Add a complete verb: <em>are playing</em>.")], "Join the piece to the sentence next to it, or add what is missing.")
    b3 = [K.gaps(["We stayed home", (" because", [". Because", ", Because"]), " it was snowing."], "Join the clause: <em>We stayed home because it was snowing.</em>"),
          K.gaps(["Although the job is hard", (",", [".", " ."]), " I like my coworkers."], "Dependent clause first: <strong>comma</strong>."),
          K.gaps(["I have many hobbies", (", such as", [". Such as", " such, as"]), " cooking and fishing."], "<strong>, such as</strong>: join with a comma."),
          K.gaps([("It", ["Is", "Being"]), " is going to rain this afternoon."], "English needs the subject <strong>It</strong>."),
          K.gaps(["The papers", (" are", [" being", " to be"]), " on the table."], "A complete verb: <strong>are</strong>.")]
    return K.practice(N, [("which", "Sentence or fragment?", "Read each one out loud.", "om", b1),
                          ("fix", "Fix the fragment", "Choose the best fix.", "om", b2),
                          ("gaps", "Complete the sentence", "Choose from each menu.", "gaps", b3)])


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
