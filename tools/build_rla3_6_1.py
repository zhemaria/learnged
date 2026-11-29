# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 3 · Lesson 6.1 · Theme in stories and poems.
"The Second Shift" is written for this lesson. Poem: Paul Laurence Dunbar, "We Wear the Mask" (1895), first stanza, public domain.
Use: python3 tools/build_rla3_6_1.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
import rla34 as K

LN.level(3)
N = "6-1"

STORY = ["Every night at eleven, when the office tower was empty, Rosa pushed her cleaning cart down the hallway of the 14th floor. She knew every desk: the one with the photos of twin babies, the one with the dying plant, the one that always had a half-eaten sandwich.",
         "One night she found a note taped to the plant: <em>To whoever keeps this plant alive — thank you. I forget to water it. —K.</em> Rosa smiled. She had been watering it for months.",
         "The next week, there was another note, and a small box of chocolates. Rosa wrote back on a sticky note: <em>It likes the window. —R.</em>",
         "They never met. K. worked days; Rosa worked nights. But for a whole year, the notes went back and forth: about the plant, about the twins in the photos, about Rosa's son starting college.",
         "When the company moved to a new building, Rosa found one last note on the empty desk, next to the plant, which was now tall and green: <em>Please take it home. You were the one who made it grow.</em>"]
DUNBAR = ["We wear the mask that grins and lies,", "It hides our cheeks and shades our eyes,—", "This debt we pay to human guile;", "With torn and bleeding hearts we smile,", "And mouth with myriad subtleties."]


def lesson():
    P = C.Practicas()
    s1 = f"""<p>The <strong>topic</strong> of a story is what it is about, in one or two words: <em>friendship, work, loss</em>. The <strong>theme</strong> is the message about life that the story shows, in a complete sentence: <em>Small acts of kindness can create real friendships.</em> (You met theme in Level 2; now you will find it in harder texts and support it with evidence.)</p>
{C.tabla("Topic and theme", ["Topic (a word)", "Theme (a sentence about life)"], [["kindness", "Small acts of kindness can matter more than we know."], ["hard work", "Work that no one sees still has value."], ["pride", "Pride can keep people from asking for the help they need."]])}
{C.caja("ojo", "A theme is not a summary, and not a command", "<p>✗ Summary: <em>Rosa cleans offices and writes notes.</em> ✗ Too narrow: <em>Water your plants.</em> ✓ Theme: <em>People can make real connections even when they never meet.</em> A theme is about <strong>life</strong>, not only about the characters.</p>")}"""

    s2 = f"""<p>Read the story. Think about what it says about people and work.</p>
{K.text(STORY, "“The Second Shift,” a story written for this lesson.", "The Second Shift")}
<p>{LN.listen(" ".join(STORY).replace("<em>", "").replace("</em>", ""), "Listen to the story")}</p>
<p>Authors rarely state the theme. You find it in: <strong>what the main character learns or changes</strong>, <strong>the title</strong>, <strong>the conflict and how it ends</strong>, and <strong>details that repeat</strong> (here: the plant, the notes).</p>
{P("Check", "Which is the best statement of the theme?", ["Work that others don't see can still change lives.", "Rosa cleans offices at night.", "Always water your plants."], 0,
   {1: "That is a summary.", 2: "That is too narrow, and it is a command."}, "It is a message about life, supported by the ending: <em>You were the one who made it grow.</em>")}
{P("Check", "What does the plant <strong>represent</strong> in the story?", ["the friendship and care that grew between them", "the company's money", "Rosa's son"], 0,
   {1: "No.", 2: "No."}, "It grows as their friendship grows. An object that stands for an idea is a <strong>symbol</strong>.")}"""

    poem = "<br>".join(DUNBAR)
    s3 = f"""<p>Poems have themes too. Read the first stanza of a poem by Paul Laurence Dunbar, one of the first African American poets to become famous across the country. He published it in 1895.</p>
<div class="texto-lectura"><p><strong>We Wear the Mask</strong> (first stanza)</p><p>{poem}</p></div>
<p class="nota-fina">Paul Laurence Dunbar, “We Wear the Mask,” 1895. Public domain.</p>
{C.tabla("Hard words", ["Word", "Meaning"], [["<em>grins</em>", "smiles widely"], ["<em>guile</em>", "trickery, dishonesty"], ["<em>myriad subtleties</em>", "countless small, careful ways"]])}
<p>The <strong>mask</strong> is not a real mask. It is a smile that hides pain (<em>With torn and bleeding hearts we smile</em>). Dunbar wrote as a Black man in the United States after slavery, when showing anger or pain could be dangerous.</p>
{LN.puente('''<p>«We wear the mask» = «Llevamos la máscara». Fíjese en la rima: <em>lies / eyes / subtleties</em> y <em>guile / smile</em>. En inglés la rima se oye mejor leyendo en voz alta. Use el botón 🔊 o léalo usted.</p>''')}
{P("Check", "What is the theme of the stanza?", ["People sometimes hide their pain behind a smile to survive.", "Masks are fun to wear.", "Everyone is always happy."], 0,
   {1: "The mask is not a real mask.", 2: "The opposite: <em>bleeding hearts</em>."}, "The smile hides <strong>pain</strong>.")}"""

    sections = [("s1", "Topic and theme", s1), ("s2", "Read: “The Second Shift”", s2), ("s3", "Theme in a poem", s3)]
    homework = [("Your theme.", "Think of a movie or a story you know well. Write its topic in one word and its theme in one sentence."), ("Evidence.", "Write two details from “The Second Shift” that support its theme."),
                ("The mask.", "Write three sentences about a time you or someone you know “wore a mask.”"), ("Fable.", "Write the theme (the moral) of a fable or a saying you know from your culture.")]
    quiz = [
        ("A theme is…", ["a message about life", "the name of the main character", "a list of events"], 0, {1: "No.", 2: "That is a summary."}, "A <strong>message about life</strong>."),
        ("A topic is usually…", ["one or two words", "a long paragraph"], 0, {}, "One or two <strong>words</strong>."),
        ("Which is a theme, not a topic?", ["Courage means acting even when you are afraid.", "courage"], 0, {}, "A theme is a <strong>sentence</strong>."),
        ("Which is a summary, not a theme?", ["Rosa finds notes and writes back.", "Kindness creates connections."], 0, {}, "A summary tells <strong>what happens</strong>."),
        ("Where can you find clues to the theme?", ["what the character learns and how the conflict ends", "the page numbers", "the font"], 0, {1: "No.", 2: "No."}, "What the character <strong>learns</strong>, the <strong>ending</strong>."),
        ("A symbol is…", ["an object that stands for an idea", "a punctuation mark", "a character's name"], 0, {1: "No.", 2: "No."}, "An object that <strong>stands for an idea</strong>."),
        ("In “The Second Shift,” Rosa and K. …", ["never meet", "work together every day", "are sisters"], 0, {1: "Different shifts.", 2: "No."}, "They <strong>never meet</strong>."),
        ("In Dunbar's poem, the mask is…", ["a smile that hides pain", "a costume for a party", "a medical mask"], 0, {1: "No.", 2: "No."}, "A <strong>smile that hides pain</strong>."),
        ("<em>guile</em> means…", ["trickery", "happiness", "music"], 0, {1: "No.", 2: "No."}, "<strong>trickery</strong>, dishonesty."),
        ("A theme should be about…", ["life in general", "only one character"], 0, {}, "<strong>Life</strong>, not only the characters."),
    ]
    rows_r = [("Topic and theme", "I can tell a topic from a theme.", "Sometimes.", "Not yet (<a href=\"#s1\">review section 1</a>)."),
              ("Theme in a story", "I can state a story's theme and support it with details.", "I can state it but not support it.", "Not yet (<a href=\"#s2\">review section 2</a>)."),
              ("Theme in a poem", "I can find the theme of a short poem.", "With help.", "Not yet (<a href=\"#s3\">review section 3</a>).")]
    closing = "<p>You can find the message of a story or a poem. Next lesson: <strong>who is telling</strong> the story, and why it matters.</p>"
    glossary = [("Theme", "The message about life in a story or poem."), ("Topic", "What a text is about, in a word or two."), ("Symbol", "An object that stands for an idea."),
                ("Stanza", "A group of lines in a poem, like a paragraph.")]
    connection = "<p>Topic 6 is about literature. On the GED, about a quarter of the reading passages are literary. Today: theme.</p><p><strong>What you need:</strong> your notebook.</p>"
    estd = LN.standards(["R.2.6", "R.2.4", "R.4.1"])
    return C.pagina_leccion(N, LN.title(N), "What is the story really saying?", ["Reading", "Literature"],
                            ["<strong>Tell</strong> a topic from a theme.", "<strong>State</strong> the theme of a story and support it with details.", "<strong>Find</strong> the theme of a short poem."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("6-2", LN.title("6-2")), glossary, P)


def practice():
    b1 = K.mc([("<em>A tortoise challenges a fast hare to a race. The hare stops to nap, sure he will win. The tortoise keeps walking and crosses the finish line first.</em> Theme:", "Steady effort can beat talent that is wasted.", ["Hares are faster than tortoises.", "Races are long and tiring for animals."], "Aesop's fable, retold."),
               ("<em>A man brags that he never needs help. When his car breaks down in the snow, he refuses a ride and walks five miles home in the cold.</em> Theme:", "Pride can keep people from accepting help they need.", ["Cars often break down in cold, snowy weather.", "Walking is good exercise, even in the snow."], "His pride causes his suffering."),
               ("<em>Two sisters fight over their mother's house for years. When one gets sick, the other moves in to care for her, and they forget the house.</em> Theme:", "Family love can matter more than property.", ["Houses are expensive and hard to share.", "Sisters always fight about everything."], "What they learn."),
               ("<em>A girl practices the piano every day for a year, even when her friends laugh. At the end of the year, she plays at her school's concert.</em> Theme:", "Hard work and persistence lead to success.", ["Pianos are hard to play well.", "Friends are often mean to us."], "Persistence pays off."),
               ("<em>A rich man ignores a poor neighbor for years. When a flood destroys his house, the poor neighbor is the first to bring him food.</em> Theme:", "Kindness doesn't depend on money.", ["Floods are dangerous for everyone.", "Rich people have big houses."], "The surprise ending shows the message.")], "What does the character learn? How does it end?")
    kinds = ["theme", "topic", "summary"]
    items = [("loneliness", 1), ("Even in a crowded city, a person can feel alone.", 0), ("A man moves to New York and doesn't know anyone.", 2), ("immigration", 1),
             ("Leaving home can be painful, but it can also open new doors.", 0), ("Maria leaves Mexico, crosses the border, and finds work in Chicago.", 2), ("honesty", 1),
             ("Telling the truth is hard, but lies grow bigger over time.", 0), ("Jon lies to his boss and then has to tell more lies.", 2)]
    b2 = K.labels([(f"<em>{s}</em>", k, f"<strong>{kinds[k]}</strong>.") for s, k in items], kinds, "One word? What happens? Or a message about life?")
    b3 = K.mc([("In “The Second Shift,” why is the last note important?", "It shows K. knew Rosa's work made the difference.", ["It shows that the company moved to a new building.", "It tells Rosa that she should quit her night job."], "<em>You were the one who made it grow.</em>"),
               ("Which detail best supports the theme of “The Second Shift”?", "The notes went back and forth for a whole year.", ["Rosa worked on the 14th floor.", "One desk had a half-eaten sandwich."], "The friendship."),
               ("In “We Wear the Mask,” which line shows the pain under the smile?", "With torn and bleeding hearts we smile,", ["It hides our cheeks and shades our eyes,—", "And mouth with myriad subtleties."], "<em>torn and bleeding hearts</em>."),
               ("Who is “we” in Dunbar's poem?", "people who must hide their pain, like Black Americans in Dunbar's time", ["actors who wear masks in a play on a stage", "doctors and nurses who wear masks at work"], "The historical context helps."),
               ("Why is the title “The Second Shift” a good title?", "It points to Rosa's night work that others don't see.", ["It tells the reader how the story will end.", "It names the city where Rosa lives and works."], "The title is a clue to the theme.")], "Go back to the texts in the lesson.")
    return K.practice(N, [("theme", "Find the theme", "Short stories.", "om", b1), ("kind", "Theme, topic, or summary?", "Three kinds of statements.", "om", b2),
                          ("texts", "The story and the poem", "Use the lesson.", "om", b3)])


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
