# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 4 · Lesson 5.2 · Longer fiction: character, setting, and foreshadowing.
Texts in the public domain: Jack London, "To Build a Fire" (1908), opening sentence and one short quotation, with a summary;
Jack London, The Call of the Wild (1903), opening sentence.
Use: python3 tools/build_rla4_5_2.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
import rla34 as K

LN.level(4)
N = "5-2"

OPEN = ("Day had broken cold and grey, exceedingly cold and grey, when the man turned aside from the main Yukon trail and climbed the high earth-bank, "
        "where a dim and little-travelled trail led eastward through the fat spruce timberland.")
TROUBLE = "The trouble with him was that he was without imagination."
CALL = ("Buck did not read the newspapers, or he would have known that trouble was brewing, not alone for himself, but for every tide-water dog, strong of muscle and with warm, long hair, "
        "from Puget Sound to San Diego.")


def lesson():
    P = C.Practicas()
    s1 = f"""<p>On the GED, a literary passage can be part of a longer work. You must understand the <strong>setting</strong>, the <strong>characters</strong>, and the <strong>direction</strong> of the story from a few paragraphs. Jack London, who had lived in the Yukon during the Klondike Gold Rush, was a master of setting. Read the opening of “To Build a Fire” (1908):</p>
<div class="texto-lectura"><p>{OPEN}</p></div>
<p class="nota-fina">Jack London, “To Build a Fire,” 1908. Public domain.</p>
<p>{LN.listen(OPEN, "Listen")}</p>
{C.tabla("What the first sentence tells us", ["Detail", "What it suggests"], [["<em>cold and grey, exceedingly cold and grey</em>", "repetition: the cold is extreme and will matter"], ["<em>turned aside from the main… trail</em>", "the man chooses a less safe path"],
        ["<em>dim and little-travelled trail</em>", "he will be alone; help will be far away"]])}
{P("Check", "Why does London repeat <em>cold and grey</em>?", ["to stress how extreme the cold is", "because he made a mistake", "to describe the man's clothes"], 0, {1: "It is on purpose.", 2: "No."}, "Repetition for <strong>emphasis</strong>.")}"""

    s2 = f"""<p><strong>What happens.</strong> The man travels alone with a dog, at about 75 degrees below zero, to meet friends at a camp. An old-timer had warned him never to travel alone in such cold. The narrator tells us his main weakness:</p>
<div class="texto-lectura"><p>{TROUBLE}</p></div>
<p>He knows the numbers of the cold but doesn't imagine what they mean for a human body. He gets his feet wet in a hidden spring, builds a fire under a snow-covered tree, and the snow falls and puts out the fire. His fingers freeze; he cannot build another one. The dog, which trusts its instinct, survives and goes on to the camp. The man does not.</p>
{C.tabla("Character and setting work together", ["The man", "The setting", "The dog"], [["confident, practical, without imagination", "extreme, silent, deadly cold; nobody near", "follows instinct; senses the danger"]])}
{C.caja("tip", "Setting as a character", "<p>In this story the setting is not just a background: the cold is the <strong>antagonist</strong>, the force the main character struggles against (person vs. nature, Level 2). On the GED, ask: <em>How does the setting shape what the character does and what happens?</em></p>")}
{P("Check", "What does <em>he was without imagination</em> mean in the story?", ["He couldn't picture the danger the cold meant for him.", "He couldn't tell stories.", "He had no friends."], 0,
   {1: "Not that.", 2: "He was going to meet friends."}, "He knew the facts but not their <strong>meaning</strong>.")}"""

    s3 = f"""<p>Openings often set up a whole novel. Read the first sentence of London's novel <em>The Call of the Wild</em> (1903):</p>
<div class="texto-lectura"><p>{CALL}</p></div>
<p class="nota-fina">Jack London, <em>The Call of the Wild</em>, 1903. Public domain.</p>
<p>The joke in <em>Buck did not read the newspapers</em> tells us Buck is a <strong>dog</strong> seen almost like a person. The phrase <em>trouble was brewing</em> is foreshadowing: in the gold rush, strong dogs with warm coats were stolen and sold to pull sleds in the north. The point of view is third person, close to the dog.</p>
{LN.puente('''<p><em>trouble was brewing</em> = se avecinaban problemas (literalmente, «se estaba cocinando», como el café o la cerveza). <em>Timberland</em> = bosque maderable; <em>spruce</em> = abeto. Las novelas de Jack London se leen mucho en traducción al español: si le gustan, compare un párrafo en los dos idiomas.</p>''')}
{P("Check", "<em>trouble was brewing</em> is an example of…", ["foreshadowing", "a fragment", "a fact from a study"], 0, {1: "It is a complete clause.", 2: "No."}, "It prepares later events.")}"""

    sections = [("s1", "Setting in an opening", s1), ("s2", "Character against setting", s2), ("s3", "The first sentence of a novel", s3)]
    homework = [("Opening.", "Write the first sentence of a story set in your city in winter. Make the setting important."), ("Character trait.", "Write one sentence like London's: <em>The trouble with her was that…</em>"),
                ("Compare.", "How is the man in “To Build a Fire” different from the dog? Write a paragraph with two details."), ("Read on.", "Read the first chapter of <em>The Call of the Wild</em> (public domain).")]
    quiz = [
        ("The setting of “To Build a Fire” is…", ["the frozen Yukon", "a hot desert", "a big city"], 0, {1: "No.", 2: "No."}, "The <strong>Yukon</strong>."),
        ("In the story, the antagonist is mainly…", ["the cold", "the dog", "the old-timer"], 0, {1: "No.", 2: "He gave advice."}, "The <strong>cold</strong>."),
        ("The man's main weakness is…", ["a lack of imagination", "a lack of money", "fear of dogs"], 0, {1: "No.", 2: "No."}, "<em>without imagination</em>."),
        ("What puts out the man's fire?", ["snow falling from the tree", "rain", "the dog"], 0, {1: "No.", 2: "No."}, "Snow from the tree."),
        ("Who survives?", ["the dog", "the man", "nobody"], 0, {1: "No.", 2: "No."}, "The <strong>dog</strong>."),
        ("Repetition like <em>cold and grey, exceedingly cold and grey</em> creates…", ["emphasis", "a run-on", "humor"], 0, {1: "No.", 2: "No."}, "<strong>emphasis</strong>."),
        ("Who is Buck?", ["a dog", "a newspaper writer", "a gold miner"], 0, {1: "No.", 2: "No."}, "A <strong>dog</strong>."),
        ("<em>trouble was brewing</em> means…", ["problems were coming", "coffee was ready", "the weather was hot"], 0, {1: "No.", 2: "No."}, "Problems were coming."),
        ("Setting can act as…", ["an antagonist", "a narrator", "a title"], 0, {1: "No.", 2: "No."}, "An <strong>antagonist</strong>."),
        ("A good GED question about setting asks…", ["how it shapes what happens", "how many words it has"], 0, {}, "How it shapes events."),
    ]
    rows_r = [("Setting", "I explain how setting shapes a story.", "Partly.", "Not yet (<a href=\"#s1\">review section 1</a>)."),
              ("Character", "I explain a character's main trait and its effect.", "Partly.", "Not yet (<a href=\"#s2\">review section 2</a>)."),
              ("Openings", "I see what an opening sentence sets up.", "Partly.", "Not yet (<a href=\"#s3\">review section 3</a>).")]
    closing = "<p>Next: <strong>drama</strong>. A play is read differently: dialogue, stage directions, and what characters don't say.</p>"
    glossary = [("Setting", "Where and when a story happens."), ("Antagonist", "The person or force the main character struggles against."), ("Trait", "A quality of a character.")]
    connection = "<p>You read a short story. Today: longer fiction by Jack London, where the setting is as strong as any character.</p><p><strong>What you need:</strong> your notebook.</p>"
    estd = LN.standards(["R.3.3", "R.3.2", "R.4.3", "R.5.1"])
    return C.pagina_leccion(N, LN.title(N), "When the setting is the enemy.", ["Reading", "Literature"],
                            ["<strong>Explain</strong> how setting shapes a story.", "<strong>Analyze</strong> a character's main trait.", "<strong>Recognize</strong> what an opening sets up."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("5-3", LN.title("5-3")), glossary, P)


def practice():
    b1 = K.mc([("<em>The desert sun pressed down like a hand. There was no shade for twenty miles, and the water bottle was half empty.</em> The setting suggests…", "danger from heat and thirst", ["a relaxing vacation", "a cold night ahead"], "Setting as threat."),
               ("<em>The apartment was small, but the kitchen smelled of cinnamon, and the radio was always on.</em> The setting suggests…", "a warm, loving home", ["a dangerous place", "an empty building"], "Mood."),
               ("<em>Fog covered the harbor. The foghorn moaned, and no boats moved.</em> The mood is…", "mysterious and uneasy", ["joyful and loud", "busy and cheerful"], "Mood from setting."),
               ("<em>The factory floor roared. Sparks flew, and the workers shouted over the machines.</em> The setting is…", "noisy and dangerous", ["quiet and peaceful", "dark and empty"], "Details.")], "What do the details of the setting suggest?")
    b2 = K.mc([("<em>The trouble with her was that she trusted everyone.</em> This trait will probably…", "get her into trouble", ["make her rich", "have no effect on the story"], "A trait that sets up conflict."),
               ("<em>Marcus never asked for directions; he was sure he knew the way.</em> This trait suggests he will…", "get lost", ["arrive early", "become a tour guide"], "Pride."),
               ("<em>Every evening, Elena checked the doors twice and wrote the day's spending in a notebook.</em> Elena is…", "careful", ["careless", "lazy"], "Actions show traits."),
               ("<em>When the boss yelled, Ray just smiled and went back to work.</em> Ray is probably…", "calm under pressure", ["angry and violent", "afraid of everything"], "Reaction shows trait.")], "What does the trait suggest?")
    b3 = K.mc([("In “To Build a Fire,” why is the dog important?", "It follows instinct and senses the danger the man ignores.", ["It builds the fire for the man when his hands freeze.", "It is the narrator who tells the whole story to us."], "Contrast."),
               ("Why does the man turn off the main trail at the start?", "We don't know yet, but it foreshadows that he will be alone.", ["Because he wants to find gold on the main trail.", "Because the dog leads him away from the main trail."], "Foreshadowing."),
               ("What does the old-timer's warning do in the story?", "It shows the man had been warned and ignored the advice.", ["It proves that the man was right to travel alone.", "It changes the setting of the story to the summer."], "Character."),
               ("Why does Buck's story begin with the newspapers?", "To show, with humor, that a dog can't know the danger coming.", ["Because Buck works delivering newspapers in town.", "To tell the reader the exact date of the gold rush."], "Irony and foreshadowing.")], "Use the lesson.")
    return K.practice(N, [("setting", "Read the setting", "Mood and danger.", "om", b1), ("trait", "Character traits", "What will happen?", "om", b2),
                          ("london", "Jack London", "Use the lesson.", "om", b3)])


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
