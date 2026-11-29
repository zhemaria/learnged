# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 4 · Lesson 1.2 · Parallel structure.
All examples are written for this lesson.
Use: python3 tools/build_rla4_1_2.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
import rla34 as K

LN.level(4)
N = "1-2"


def lesson():
    P = C.Practicas()
    s1 = f"""<p><strong>Parallel structure</strong> means that items in a list or a comparison have the <strong>same grammatical form</strong>. If the first item is an <em>-ing</em> word, all are <em>-ing</em> words; if the first is a <em>to</em> + verb, all are <em>to</em> + verb.</p>
{C.tabla("Parallel or not?", ["Not parallel ✗", "Parallel ✓"], [["<em>I like cooking, to read, and walks in the park.</em>", "<em>I like cooking, reading, and walking in the park.</em>"],
        ["<em>The job requires patience, being organized, and that you speak Spanish.</em>", "<em>The job requires patience, organization, and Spanish.</em>"],
        ["<em>She wants to save money, buy a car, and is planning a trip.</em>", "<em>She wants to save money, buy a car, and plan a trip.</em>"]])}
{C.caja("tip", "The line-up test", "<p>Write each item of the list on its own line, under the words that come before the list. Each line should make sense and match the others: <em>I like</em> / cooking / reading / walking.</p>")}
{P("Check", "Which is parallel?", ["He fixed the sink, painted the door, and cleaned the yard.", "He fixed the sink, painted the door, and was cleaning the yard.", "He fixed the sink, the door painted, and cleaned the yard."], 0,
   {1: "<em>was cleaning</em> breaks the pattern.", 2: "<em>the door painted</em> breaks the pattern."}, "Three past-tense verbs.")}"""

    s2 = f"""<p>Parallel structure also matters with <strong>pairs</strong> joined by <em>and, or, but</em>, and with <strong>paired words</strong> (correlative conjunctions):</p>
{C.tabla("Paired words", ["Pair", "Parallel example"], [["<em>both … and</em>", "<em>The class is <strong>both</strong> free <strong>and</strong> online.</em>"], ["<em>either … or</em>", "<em>You can <strong>either</strong> pay now <strong>or</strong> pay later.</em>"],
        ["<em>neither … nor</em>", "<em><strong>Neither</strong> the bus <strong>nor</strong> the train was on time.</em>"], ["<em>not only … but also</em>", "<em>She <strong>not only</strong> works full time <strong>but also</strong> studies at night.</em>"]])}
{K.ok_bad("She not only works full time but also studies at night.", "She not only works full time but also she is studying at night.")}
{C.caja("ojo", "Comparisons", "<p>When you compare with <em>than</em> or <em>as</em>, the two sides must match: ✗ <em>Walking is healthier than to drive.</em> ✓ <em>Walking is healthier than driving.</em></p>")}
{P("Check", "Which is parallel?", ["You can either call us or send an email.", "You can either call us or an email.", "You can either call us or sending an email."], 0,
   {1: "<em>call us</em> vs. <em>an email</em>.", 2: "<em>call</em> vs. <em>sending</em>."}, "<em>call</em> / <em>send</em>.")}"""

    s3 = f"""<p>Good writers use parallel structure on purpose because it sounds strong and is easy to remember. You will see it in speeches and founding documents (Topic 4):</p>
{K.text(["“…that government <strong>of the people</strong>, <strong>by the people</strong>, <strong>for the people</strong>, shall not perish from the earth.” — Abraham Lincoln, Gettysburg Address, 1863"])}
{LN.puente('''<p>El paralelismo existe igual en español («Llegué, vi, vencí»). Un error común al pasar al inglés es mezclar el infinitivo con <em>-ing</em>: <em>I like to cook and reading</em>. En inglés las dos formas son correctas por separado, pero en una lista hay que elegir una: <em>I like to cook and (to) read</em> o <em>I like cooking and reading</em>.</p>''')}
{P("Check", "Why does Lincoln's line sound strong?", ["It repeats the same pattern three times.", "It uses very long words.", "It ends with a question."], 0, {1: "The words are short.", 2: "No question."}, "<em>of the people, by the people, for the people</em>: <strong>parallel</strong>.")}"""

    sections = [("s1", "Lists with the same form", s1), ("s2", "Pairs and comparisons", s2), ("s3", "Parallelism for power", s3)]
    homework = [("Your lists.", "Write five sentences with a list of three actions in the same form."), ("Pairs.", "Write one sentence with each pair: both…and, either…or, neither…nor, not only…but also."),
                ("Fix.", "Write three sentences that are not parallel, then fix them."), ("Speeches.", "Find a famous speech. Copy a sentence with parallel structure.")]
    quiz = [
        ("Parallel structure means…", ["items in a list have the same form", "every sentence is short", "using many commas"], 0, {1: "No.", 2: "No."}, "Same <strong>form</strong>."),
        ("Which is parallel?", ["I like swimming, biking, and running.", "I like swimming, to bike, and runs."], 0, {}, "Three -ing words."),
        ("Which is parallel?", ["The plan is cheap, fast, and safe.", "The plan is cheap, fast, and it has safety."], 0, {}, "Three adjectives."),
        ("Which is parallel?", ["Walking is better than driving.", "Walking is better than to drive."], 0, {}, "<em>walking / driving</em>."),
        ("Complete: <em>She is not only smart ___</em>", ["but also kind", "but she is also being kind", "and also kindness"], 0, {1: "Not parallel.", 2: "Wrong pair and form."}, "<em>not only smart but also kind</em>."),
        ("Which is parallel?", ["Neither the doctor nor the nurse called.", "Neither the doctor nor did the nurse call."], 0, {}, "<em>the doctor / the nurse</em>."),
        ("Which is parallel?", ["You can pay by cash, by check, or by card.", "You can pay by cash, a check, or using your card."], 0, {}, "<em>by… by… by…</em>"),
        ("The line-up test means…", ["putting each item under the words before the list", "counting the commas", "reading backwards"], 0, {1: "No.", 2: "No."}, "Line up the items."),
        ("<em>of the people, by the people, for the people</em> is from…", ["the Gettysburg Address", "the Constitution", "a song"], 0, {1: "No.", 2: "No."}, "Lincoln, <strong>1863</strong>."),
        ("Which is parallel?", ["To learn is to grow.", "To learn is growing."], 0, {}, "<em>To learn / to grow</em>."),
    ]
    rows_r = [("Lists", "My lists use the same form.", "Sometimes.", "Not yet (<a href=\"#s1\">review section 1</a>)."),
              ("Pairs", "I use both/and, either/or, not only/but also correctly.", "Some.", "Not yet (<a href=\"#s2\">review section 2</a>)."),
              ("Power", "I can explain why parallel sentences sound strong.", "Sometimes.", "Not yet (<a href=\"#s3\">review section 3</a>).")]
    closing = "<p>Next: joining ideas with the right connector (<strong>subordination and coordination</strong>) and the hardest agreement cases.</p>"
    glossary = [("Parallel structure", "Using the same grammatical form for items in a list or comparison."), ("Correlative conjunctions", "Paired words: both…and, either…or, neither…nor, not only…but also.")]
    connection = "<p>You fixed modifiers. Today: making lists and pairs balanced.</p><p><strong>What you need:</strong> your notebook.</p>"
    estd = LN.standards(["L.1.6"])
    return C.pagina_leccion(N, LN.title(N), "Same job, same form.", ["Language", "Editing"],
                            ["<strong>Write</strong> lists with parallel structure.", "<strong>Use</strong> paired conjunctions correctly.", "<strong>Recognize</strong> parallelism in powerful writing."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("1-3", LN.title("1-3")), glossary, P)


def practice():
    b1 = [K.gaps(["On weekends I clean the house, wash the car, and ", ("cook for the week", ["cooking for the week", "the cooking for the week"]), "."], "<em>clean, wash, cook</em>."),
          K.gaps(["The new job offers good pay, health insurance, and ", ("paid vacation", ["you get paid vacation", "to have paid vacation"]), "."], "Three nouns."),
          K.gaps(["My goals are to pass the GED, to get a better job, and ", ("to help my kids", ["helping my kids", "my kids helped"]), "."], "<em>to… to… to…</em>"),
          K.gaps(["She is both smart ", ("and hardworking", ["and works hard", "and a hard worker too"]), "."], "<em>smart / hardworking</em>: two adjectives."),
          K.gaps(["You can either take the bus ", ("or walk", ["or walking", "or the walk"]), " to school."], "<em>take / walk</em>."),
          K.gaps(["Reading at night is more relaxing than ", ("watching TV", ["to watch TV", "you watch TV"]), "."], "<em>reading / watching</em>.")]
    kinds = ["parallel", "not parallel"]
    items = [("He likes hiking, fishing, and to camp.", 1), ("He likes hiking, fishing, and camping.", 0), ("The apartment is small, dark, and has noise.", 1), ("The apartment is small, dark, and noisy.", 0),
             ("Not only did she finish, but she also won.", 0), ("The report was long, boring, and nobody understood it.", 1), ("Neither the heat nor the water was working.", 0),
             ("I want to rest, eat, and to sleep.", 1), ("We came, we saw, and we left.", 0), ("Swimming is better exercise than to walk.", 1)]
    b2 = K.labels([(f"<em>{s}</em>", k, ("Same form." if k == 0 else "One item breaks the pattern.")) for s, k in items], kinds, "Line up the items.")
    b3 = K.mc([("Which revision is parallel?", "The training covers safety, customer service, and teamwork.", ["The training covers safety, serving customers, and how to work in teams.", "The training covers safety, customer service, and working together as a team."], "Three nouns."),
               ("Which revision is parallel?", "Before the interview, research the company, plan your trip, and pick your clothes.", ["Before the interview, research the company, planning your trip, and pick your clothes.", "Before the interview, research the company, your trip planned, and pick your clothes."], "Three commands."),
               ("Which revision is parallel?", "The mayor promised not only new parks but also safer streets.", ["The mayor promised not only new parks but also that streets would be safer.", "The mayor promised not only new parks but also to make the streets safer."], "<em>new parks / safer streets</em>."),
               ("Which revision is parallel?", "Paying online is faster than paying by mail.", ["Paying online is faster than if you pay by mail.", "Paying online is faster than to pay by mail."], "<em>paying / paying</em>.")], "Every item in the same form.")
    return K.practice(N, [("gaps", "Complete the list", "Choose from each menu.", "gaps", b1), ("which", "Parallel or not?", "Line up the items.", "om", b2),
                          ("revise", "Choose the parallel revision", "Editing like the GED.", "om", b3)])


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
