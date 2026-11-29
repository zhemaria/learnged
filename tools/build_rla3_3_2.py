# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 3 · Lesson 3.2 · Connotation and word choice.
All examples are written for this lesson.
Use: python3 tools/build_rla3_3_2.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
import rla34 as K

LN.level(3)
N = "3-2"

TRIOS = [("thin", "slim", "skinny"), ("old", "experienced", "outdated"), ("save money", "be thrifty", "be cheap"), ("sure of himself", "confident", "arrogant"),
         ("curious", "interested", "nosy"), ("firm", "determined", "stubborn"), ("relaxed", "laid-back", "lazy"), ("talkative", "outgoing", "loudmouthed")]


def lesson():
    P = C.Practicas()
    s1 = f"""<p>Every word has a <strong>denotation</strong>: its dictionary meaning. Many words also have a <strong>connotation</strong>: the feeling or idea that comes with the word. Two words can mean almost the same thing but feel very different.</p>
{C.tabla("Same meaning, different feeling", ["Positive", "Neutral", "Negative"], [[f"<em>{b}</em>", f"<em>{a}</em>", f"<em>{c}</em>"] for a, b, c in TRIOS])}
{C.caja("tip", "Ask: would I want someone to call me this?", "<p>If someone calls you <em>determined</em>, you feel proud. If they call you <em>stubborn</em>, you feel criticized. The person is the same; the word choice shows what the writer thinks.</p>")}
{P("Check", "Which word is <strong>negative</strong>?", ["nosy", "curious", "interested"], 0, {1: "Neutral or positive.", 2: "Positive."}, "<strong>nosy</strong>: too interested in other people's business.")}"""

    s2 = f"""<p>Writers choose words to make readers feel something. Compare two news reports about the same event:</p>
{K.text(["<strong>Report A:</strong> <em>Hundreds of residents <strong>gathered</strong> outside City Hall to <strong>share their concerns</strong> about the new parking fees.</em>",
         "<strong>Report B:</strong> <em>An <strong>angry mob</strong> <strong>swarmed</strong> City Hall, <strong>demanding</strong> an end to the parking fees.</em>"], "Two reports written for this lesson.")}
<p>The facts are the same: many people went to City Hall about parking fees. But <em>gathered</em> and <em>share their concerns</em> sound calm and reasonable. <em>Angry mob</em>, <em>swarmed</em>, and <em>demanding</em> sound threatening. The word choice tells you how each writer wants you to see the people.</p>
{P("Check", "Which report makes the residents look <strong>more reasonable</strong>?", ["Report A", "Report B"], 0, {1: "<em>Mob</em> and <em>swarmed</em> are negative."}, "<strong>Report A</strong>: <em>gathered, share their concerns</em>.")}
{C.caja("ojo", "On the GED", "<p>A common question: “How would the meaning change if the author used <em>X</em> instead of <em>Y</em>?” The answer is usually about the <strong>feeling</strong>: the new word makes something sound more positive, more negative, stronger, or weaker.</p>")}"""

    s3 = f"""<p>When you write, choose words that are <strong>precise</strong> (exact) and fit your purpose. Vague words like <em>good, bad, nice, thing, stuff, a lot</em> say very little.</p>
{C.tabla("From vague to precise", ["Vague", "Precise"], [["<em>The food was good.</em>", "<em>The soup was hot, spicy, and full of fresh vegetables.</em>"], ["<em>He did a bad thing.</em>", "<em>He lied to his manager about the missing money.</em>"],
        ["<em>There is a lot of stuff in the garage.</em>", "<em>Old tires, paint cans, and broken chairs fill the garage.</em>"]])}
{LN.puente('''<p>Cuidado con algunas palabras que en español son neutras y en inglés tienen otra connotación. <em>Ambitious</em> suele ser positivo en inglés («ambicioso» a veces es negativo en español). <em>Aggressive</em> puede ser positivo en negocios (<em>an aggressive marketing plan</em> = enérgico). Y <em>fat</em> es muy ofensivo dicho de una persona; se prefiere <em>heavy</em> o <em>overweight</em>.</p>''')}
{P("Check", "Which sentence is most <strong>precise</strong>?", ["The nurse checked my blood pressure and took two blood samples.", "The nurse did some things.", "The nurse was nice and did stuff."], 0,
   {1: "What things?", 2: "Vague."}, "It tells exactly <strong>what</strong> happened.")}"""

    sections = [("s1", "Denotation and connotation", s1), ("s2", "How word choice shapes a text", s2), ("s3", "Choosing precise words", s3)]
    homework = [("Three feelings.", "Write a positive, a neutral, and a negative word for: <em>small, quiet, careful, proud</em>."),
                ("Rewrite.", "Write a short report of something that happened (two sentences). Rewrite it twice: once to make it sound positive, once negative."),
                ("Precise.", "Rewrite five vague sentences you wrote before with precise words."), ("Ads.", "Look at an ad. Which words were chosen to make you feel something?")]
    quiz = [
        ("Connotation is…", ["the feeling a word carries", "the dictionary meaning", "the spelling of a word"], 0, {1: "That is denotation.", 2: "No."}, "The <strong>feeling</strong>."),
        ("Denotation is…", ["the dictionary meaning", "the feeling a word carries"], 0, {}, "The <strong>dictionary meaning</strong>."),
        ("Which word is positive?", ["slim", "skinny", "bony"], 0, {1: "Negative.", 2: "Negative."}, "<strong>slim</strong>."),
        ("Which word is negative?", ["stubborn", "determined", "firm"], 0, {1: "Positive.", 2: "Neutral."}, "<strong>stubborn</strong>."),
        ("Which word makes a crowd sound threatening?", ["mob", "group", "audience"], 0, {1: "Neutral.", 2: "Neutral."}, "<strong>mob</strong>."),
        ("If an author changes <em>asked</em> to <em>demanded</em>, the sentence sounds…", ["more forceful", "more polite", "the same"], 0, {1: "The opposite.", 2: "The feeling changes."}, "More <strong>forceful</strong>."),
        ("Which word is most precise?", ["sprinted", "went", "moved"], 0, {1: "Vague.", 2: "Vague."}, "<strong>sprinted</strong> = ran very fast."),
        ("Which is a vague word?", ["stuff", "hammer", "Tuesday"], 0, {1: "Precise.", 2: "Precise."}, "<strong>stuff</strong>."),
        ("<em>The store offers <strong>affordable</strong> prices</em> vs. <em><strong>cheap</strong> prices</em>: which sounds more positive?", ["affordable", "cheap"], 0, {}, "<em>cheap</em> can suggest low quality."),
        ("Writers choose words with strong connotations to…", ["make readers feel a certain way", "make the text shorter", "avoid grammar errors"], 0, {1: "No.", 2: "No."}, "To shape the reader's <strong>feelings</strong>."),
    ]
    rows_r = [("Connotation", "I can tell positive, neutral, and negative words.", "Sometimes.", "Not yet (<a href=\"#s1\">review section 1</a>)."),
              ("Word choice in texts", "I see how word choice shows what a writer thinks.", "Sometimes.", "Not yet (<a href=\"#s2\">review section 2</a>)."),
              ("Precise writing", "I replace vague words with precise ones.", "I try.", "Not yet (<a href=\"#s3\">review section 3</a>).")]
    closing = "<p>Words carry feelings. Next lesson: when all the word choices in a text work together, they create a <strong>tone</strong>.</p>"
    glossary = [("Denotation", "The dictionary meaning of a word."), ("Connotation", "The feeling or idea that comes with a word."),
                ("Precise", "Exact; it says exactly what you mean."), ("Vague", "Not clear or exact: thing, stuff, good.")]
    connection = "<p>You know how to find the meaning of a word. Today you will see that words also have feelings, and that writers use them on purpose.</p><p><strong>What you need:</strong> your notebook.</p>"
    estd = LN.standards(["R.4.1", "R.4.2", "R.4.3"])
    return C.pagina_leccion(N, LN.title(N), "Same meaning, different feeling.", ["Reading", "Vocabulary", "Writing"],
                            ["<strong>Tell</strong> denotation from connotation.", "<strong>Explain</strong> how a word choice changes the meaning or feeling of a text.", "<strong>Choose</strong> precise words in your writing."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("3-3", LN.title("3-3")), glossary, P)


def practice():
    kinds = ["positive", "neutral", "negative"]
    items = []
    for a, b, c in TRIOS:
        items += [(b, 0), (a, 1), (c, 2)]
    items += [("elegant", 0), ("cheap", 2), ("house", 1), ("home", 0), ("shack", 2), ("scheme", 2), ("plan", 1)]
    b1 = K.labels([(f"How does the word <strong>{w}</strong> feel?", k, f"<strong>{kinds[k]}</strong>.") for w, k in items], kinds, "Would you like someone to use this word about you?")
    b2 = K.mc([("<em>The mayor <strong>admitted</strong> the city was over budget.</em> If the writer used <em>announced</em>, the mayor would seem…", "less guilty", ["more guilty", "exactly the same"], "<em>Admitted</em> suggests something bad that was hidden."),
               ("<em>The workers <strong>complained</strong> about the new schedule.</em> If the writer used <em>raised concerns</em>, the workers would seem…", "more reasonable", ["more annoying", "exactly the same"], "<em>Complained</em> sounds negative."),
               ("<em>The new park is <strong>tiny</strong>.</em> If the writer used <em>cozy</em>, the park would seem…", "more pleasant", ["less pleasant", "bigger"], "<em>Cozy</em> is positive."),
               ("<em>The company <strong>fired</strong> 50 people.</em> If the writer used <em>let go</em>, the action would sound…", "softer", ["harsher", "exactly the same"], "<em>Let go</em> is gentler."),
               ("<em>He <strong>strolled</strong> into the meeting.</em> If the writer used <em>rushed</em>, he would seem…", "in a hurry", ["relaxed", "bored"], "<em>Strolled</em> is slow and relaxed; <em>rushed</em> is fast."),
               ("<em>The senator <strong>claimed</strong> taxes would go down.</em> Compared with <em>explained</em>, <em>claimed</em> suggests the writer…", "doubts the statement", ["agrees completely", "has no opinion"], "<em>Claimed</em> hints that it may not be true.")], "Positive, negative, stronger, weaker?")
    b3 = K.mc([("Which is the most precise?", "The roof leaks over the kitchen sink when it rains.", ["The house has some problems that need fixing.", "Things are really bad with the house lately."], "It says what, where, and when."),
               ("Which is the most precise?", "My son scored two goals in Saturday's game.", ["My son did really good in sports this weekend.", "My son is very nice at soccer and other stuff."], "Exact facts."),
               ("Which is the most precise?", "The clinic is open from 8 a.m. to 6 p.m., Monday to Friday.", ["The clinic is open a lot of hours, most days of the week.", "The clinic has really good hours for working people."], "Exact hours."),
               ("Which is the most precise?", "The coat is wool, waterproof, and has a hood.", ["The coat is really nice and good for the cold.", "The coat is a good thing to have in winter."], "Precise details."),
               ("Which is the most precise?", "Rent rose from $950 to $1,100 a month.", ["Rent went up a whole lot this year.", "Rent is crazy now, way more than before."], "Exact numbers.")], "Which one gives exact details?")
    return K.practice(N, [("feel", "Positive, neutral, or negative?", "How does the word feel?", "om", b1),
                          ("change", "What if the author changed the word?", "Like a GED question.", "om", b2), ("precise", "Vague or precise?", "Choose the most precise sentence.", "om", b3)])


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
