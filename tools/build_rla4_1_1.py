# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 4 · Lesson 1.1 · Misplaced and dangling modifiers.
All examples are written for this lesson.
Use: python3 tools/build_rla4_1_1.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
import rla34 as K

LN.level(4)
N = "1-1"


def lesson():
    P = C.Practicas()
    s1 = f"""<p>A <strong>modifier</strong> is a word or phrase that describes something: <em>the <strong>red</strong> car</em>, <em>the man <strong>in the blue jacket</strong></em>, <em><strong>Running for the bus,</strong> I dropped my keys.</em> A modifier must be <strong>next to</strong> the word it describes. When it is in the wrong place, the sentence says something silly or confusing.</p>
{K.ok_bad("Sara found a ring <strong>with a diamond</strong> in the parking lot.", "Sara found a ring in the parking lot <strong>with a diamond</strong>.", "Wrong version: the parking lot has a diamond? The modifier is <strong>misplaced</strong>.")}
{K.ok_bad("The manager gave the report <strong>that had many errors</strong> back to Luis.", "The manager gave the report back to Luis <strong>that had many errors</strong>.", "Wrong version: Luis had many errors?")}
{C.caja("tip", "Short modifiers: only, almost, just, nearly", "<p>These little words change the meaning depending on where they go. <em>I <strong>only</strong> ate two tacos</em> (I didn't do anything else with them?) vs. <em>I ate <strong>only</strong> two tacos</em> (no more than two). On the GED, put <em>only</em> right before what it limits.</p>")}
{P("Check", "Which sentence is clear?", ["We saw a deer with huge antlers on our drive home.", "We saw a deer on our drive home with huge antlers.", "With huge antlers, we saw a deer on our drive home."], 0,
   {1: "Our drive home had antlers?", 2: "We had antlers?"}, "The modifier <em>with huge antlers</em> is next to <em>deer</em>.")}"""

    s2 = f"""<p>A <strong>dangling modifier</strong> is a phrase at the start of a sentence that describes someone who is <strong>not in the sentence</strong>, or not right after the comma.</p>
{K.ok_bad("<strong>Walking to work,</strong> I saw the bus pass by.", "<strong>Walking to work,</strong> the bus passed by.", "Wrong version: the bus was walking to work?")}
{K.ok_bad("<strong>After finishing the test,</strong> the students went to lunch.", "<strong>After finishing the test,</strong> lunch was served.", "Wrong version: lunch finished the test?")}
{C.caja("ojo", "The rule", "<p>The person or thing <strong>right after the comma</strong> must be the one doing the action in the opening phrase. Ask: <em>Who was walking? Who finished the test?</em> That person must come right after the comma.</p>")}
<p>Two ways to fix a dangling modifier:</p>
<ol><li>Put the right subject after the comma: <em>Walking to work, <strong>I</strong> saw the bus.</em></li><li>Turn the phrase into a clause with its own subject: <em><strong>While I was walking to work,</strong> the bus passed by.</em></li></ol>
{P("Check", "Which sentence is correct?", ["Tired after the long shift, Ana fell asleep on the couch.", "Tired after the long shift, the couch was where Ana fell asleep.", "Tired after the long shift, sleep came quickly on the couch."], 0,
   {1: "The couch was tired?", 2: "Sleep was tired?"}, "<strong>Ana</strong> was tired, and <em>Ana</em> comes right after the comma.")}"""

    s3 = f"""<p>On the GED, modifier errors appear in <strong>drop-down</strong> items: a sentence has a blank, and you choose the version that is clear and correct. Read each option and ask: <em>Is every describing phrase next to the word it describes?</em></p>
{LN.puente('''<p>En español el orden de las palabras es más flexible («Encontró en el estacionamiento un anillo con un diamante» se entiende bien). En inglés el orden es más fijo y el error de modificador se nota mucho más. Además, el inglés no tiene la ayuda del género: en «una caja de herramientas nueva», el adjetivo femenino dice que lo nuevo es la caja; en <em>a new toolbox</em> todo depende de la posición.</p>''')}
{P("Check", "Choose the best version: <em>___, the letter was mailed on Friday.</em>", ["Written in a hurry", "Writing it in a hurry", "Having written it in a hurry"], 0,
   {1: "The letter was writing?", 2: "The letter had written it?"}, "<em>Written in a hurry</em> describes the letter: correct.")}"""

    sections = [("s1", "Misplaced modifiers", s1), ("s2", "Dangling modifiers", s2), ("s3", "Modifiers on the GED", s3)]
    homework = [("Funny errors.", "Write three sentences with misplaced modifiers that create a funny picture. Then fix them."), ("Openers.", "Write five sentences that start with an -ing phrase. Check who comes after the comma."),
                ("only.", "Write <em>I only work on Mondays</em> three ways, moving <em>only</em>. How does the meaning change?"), ("Hunt.", "Look for a modifier error in signs, menus, or ads.")]
    quiz = [
        ("A modifier is…", ["a word or phrase that describes something", "a punctuation mark", "the main verb"], 0, {1: "No.", 2: "No."}, "A describing word or phrase."),
        ("A modifier should be…", ["next to the word it describes", "at the end of the sentence", "in parentheses"], 0, {1: "Not always.", 2: "No."}, "<strong>Next to</strong> the word it describes."),
        ("<em>Walking home, the rain started.</em> The error is a…", ["dangling modifier", "comma splice", "fragment"], 0, {1: "No.", 2: "No."}, "The rain wasn't walking."),
        ("Fix: <em>Walking home, the rain started.</em>", ["Walking home, I got caught in the rain.", "Walking home the rain, started.", "The rain, walking home, started."], 0, {1: "No.", 2: "No."}, "Put the walker after the comma."),
        ("Which is clear?", ["I bought a bike with a broken chain from my neighbor.", "I bought a bike from my neighbor with a broken chain."], 0, {}, "The chain belongs to the bike."),
        ("<em>I ate only one cookie.</em> means…", ["I ate no more than one cookie.", "Only I ate a cookie."], 0, {}, "<em>only</em> limits <em>one cookie</em>."),
        ("In an opening phrase, who must come right after the comma?", ["the one doing the action", "any noun", "the object"], 0, {1: "No.", 2: "No."}, "The <strong>doer</strong>."),
        ("Which is correct?", ["After cleaning the kitchen, we watched a movie.", "After cleaning the kitchen, the movie started."], 0, {}, "<em>we</em> cleaned."),
        ("Which is correct?", ["Barking all night, the dog kept us awake.", "Barking all night, we couldn't sleep."], 0, {}, "The dog was barking."),
        ("Where do modifier errors appear on the GED?", ["in drop-down editing items", "only in the essay", "in the math test"], 0, {1: "Not only.", 2: "No."}, "In <strong>drop-down</strong> items."),
    ]
    rows_r = [("Misplaced", "I put modifiers next to the words they describe.", "Sometimes.", "Not yet (<a href=\"#s1\">review section 1</a>)."),
              ("Dangling", "I check who comes after the comma in opening phrases.", "Sometimes.", "Not yet (<a href=\"#s2\">review section 2</a>)."),
              ("GED items", "I choose the clear version in drop-down items.", "Sometimes.", "Not yet (<a href=\"#s3\">review section 3</a>).")]
    closing = "<p>You can place modifiers like an editor. Next lesson: <strong>parallel structure</strong>, another favorite of the GED.</p>"
    glossary = [("Modifier", "A word or phrase that describes something."), ("Misplaced modifier", "A modifier in the wrong place, so it seems to describe the wrong word."),
                ("Dangling modifier", "An opening phrase that describes someone who is not right after the comma.")]
    connection = ("<p>Welcome to Level 4, the last level before the GED test. Topic 1 practices the editing skills the test checks most often. Today: modifiers.</p>"
                  "<p><strong>What you need:</strong> your notebook.</p>")
    estd = LN.standards(["L.1.5"])
    return C.pagina_leccion(N, LN.title(N), "Put the describing words in the right place.", ["Language", "Editing"],
                            ["<strong>Find</strong> and fix misplaced modifiers.", "<strong>Find</strong> and fix dangling modifiers.", "<strong>Choose</strong> the clear version in GED-style items."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("1-2", LN.title("1-2")), glossary, P)


def practice():
    kinds = ["correct", "misplaced modifier", "dangling modifier"]
    items = [("Running to catch the train, Luis dropped his phone.", 0), ("Running to catch the train, the phone fell out of my pocket.", 2), ("She served soup to the guests in plastic bowls.", 0),
             ("She served soup in plastic bowls to the guests who were hungry.", 0), ("We bought a puppy for my son that was eight weeks old.", 1), ("Covered in mud, the kids came in from the yard.", 0),
             ("Covered in mud, I washed the kids' clothes.", 2), ("The teacher returned the tests to the students that were graded.", 1), ("After reading the contract, the apartment seemed perfect.", 2),
             ("After reading the contract, we signed the lease.", 0)]
    b1 = K.labels([(f"<em>{s}</em>", k, f"<strong>{kinds[k]}</strong>.") for s, k in items], kinds, "Who or what does each describing phrase describe?")
    b2 = [K.gaps([("Driving to Texas,", ["Driving to Texas", "While driving to Texas the"]), " we stopped at a diner in Oklahoma."], "<em>we</em> were driving."),
          K.gaps(["The landlord fixed the window", (" that was broken", [", broken, that was", " broken that was"]), " last week."], "Next to <em>window</em>."),
          K.gaps([("Exhausted after the game, the players", ["Exhausted after the game, the bus", "Exhausted after the game, the coach's speech"]), " slept on the bus ride home."], "The players were exhausted."),
          K.gaps(["After a slow night, I ", ("earned only", ["only, earned", "earned, only"]), " $20 in tips."], "<em>I earned only $20</em>: <em>only</em> before what it limits."),
          K.gaps([("While I was cooking dinner,", ["Cooking dinner,", "While cooking dinner"]), " the smoke alarm went off."], "A clause with its own subject fixes the dangle.")]
    b3 = K.mc([("Which revision is clear?", "Painted bright yellow, the house stood out on the block.", ["Painted bright yellow, we noticed the house on the block.", "Painted bright yellow, the block had a house that stood out."], "The house was painted."),
               ("Which revision is clear?", "To get a refund, you must keep your receipt.", ["To get a refund, the receipt must be kept by you.", "To get a refund, keeping the receipt is needed by customers."], "<em>you</em> get the refund."),
               ("Which revision is clear?", "The woman with the red umbrella waved at us.", ["The woman waved at us with the red umbrella.", "With the red umbrella, the woman waved at us and smiled."], "The modifier stays next to <em>woman</em>."),
               ("Which revision is clear?", "Having lived in Chicago for years, Mr. Lee knew every bus route.", ["Having lived in Chicago for years, every bus route was known.", "Having lived in Chicago for years, the bus routes were easy."], "Mr. Lee lived there."),
               ("Which revision is clear?", "We almost spent $500 on the repair, but we found a cheaper shop.", ["We spent almost $500 on the repair, but we found a cheaper shop.", "Almost we spent $500 on the repair, but found a cheaper shop."], "We <em>almost spent</em> it (but didn't).")], "Read every option. Is every modifier next to its word?")
    return K.practice(N, [("kind", "Correct, misplaced, or dangling?", "Three kinds.", "om", b1), ("gaps", "Choose the clear version", "Like a GED drop-down item.", "gaps", b2),
                          ("revise", "Which revision is clear?", "Editing like the GED.", "om", b3)])


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
