# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 3 · Lesson 6.2 · Point of view and the narrator.
All passages are written for this lesson.
Use: python3 tools/build_rla3_6_2.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
import rla34 as K

LN.level(3)
N = "6-2"

FIRST = "I told myself I wasn't nervous. I had driven a truck for ten years; a written test couldn't scare me. But when the woman at the counter called my number, my hands were so wet I almost dropped my pencil."
THIRD_L = "Marcus told himself he wasn't nervous. He had driven a truck for ten years; a written test couldn't scare him. But when the woman at the counter called his number, his hands were so wet he almost dropped his pencil."
THIRD_O = "Marcus sat in the third row, tapping his pencil. The woman at the counter, who had worked there for twenty years, could always spot the nervous ones. She called his number and smiled, remembering her own first test. Across the room, a teenager rolled his eyes, sure the test would be easy."


def lesson():
    P = C.Practicas()
    s1 = f"""<p>The <strong>narrator</strong> is the voice that tells the story. The narrator is not always the author. The <strong>point of view</strong> tells you who the narrator is and how much the narrator knows.</p>
{C.tabla("Three points of view", ["Point of view", "Who tells", "Pronouns", "What the reader knows"], [["<strong>First person</strong>", "a character in the story", "<em>I, me, my, we</em>", "only what this character sees, thinks, and feels"],
        ["<strong>Third person limited</strong>", "an outside voice that follows one character", "<em>he, she, they</em>", "the thoughts of one character"],
        ["<strong>Third person omniscient</strong> (all-knowing)", "an outside voice that knows everything", "<em>he, she, they</em>", "the thoughts of many characters"]])}
<p>(<strong>Second person</strong>, with <em>you</em>, is rare in stories. It is common in instructions: <em>First, you turn off the water.</em>)</p>
{P("Check", "<em>I opened the letter slowly. My heart was pounding.</em> The point of view is…", ["first person", "third person limited", "third person omniscient"], 0, {1: "Look at the pronouns.", 2: "Look at the pronouns."}, "<strong>First person</strong>: <em>I, my</em>.")}"""

    s2 = f"""<p>Here is the same moment told three ways. Read each one.</p>
<div class="texto-lectura"><p><strong>A.</strong> {FIRST}</p></div>
<div class="texto-lectura"><p><strong>B.</strong> {THIRD_L}</p></div>
<div class="texto-lectura"><p><strong>C.</strong> {THIRD_O}</p></div>
<p class="nota-fina">Passages written for this lesson.</p>
{C.tabla("What changes", ["", "A", "B", "C"], [["Point of view", "first person", "third limited", "third omniscient"], ["Whose thoughts do we know?", "Marcus's (he is “I”)", "Marcus's", "Marcus's, the woman's, and the teenager's"],
        ["Effect", "We feel very close to Marcus.", "Close to Marcus, but from outside.", "We see the whole room."]])}
{P("Check", "In passage C, how do we know what the woman remembers?", ["The narrator knows everyone's thoughts.", "She says it out loud.", "Marcus tells us."], 0, {1: "She doesn't speak.", 2: "Marcus isn't the narrator."}, "The narrator is <strong>omniscient</strong>.")}"""

    s3 = f"""<p>Point of view matters because it controls <strong>what the reader knows</strong>. A first-person narrator can be wrong, can hide things, or can see only part of the truth. On the GED, a question may ask how the story would change if it were told by another character, or why the author chose this narrator.</p>
{C.caja("tip", "Is the narrator reliable?", "<p>A first-person narrator gives you his or her side. Ask: Would the other characters tell it the same way? Is the narrator trying to look good? A narrator who can't be fully trusted is called an <strong>unreliable narrator</strong>.</p>")}
{K.text("I don't know why my boss was so upset. Sure, I came in late a few times this month, maybe six or seven, but I always had a good reason. Traffic, my alarm, that one time the coffee machine broke. Anyone would understand.", "Passage written for this lesson.")}
{P("Check", "Why might this narrator be <strong>unreliable</strong>?", ["He makes excuses and doesn't see his own problem.", "He uses the word I.", "He works in an office."], 0,
   {1: "Every first-person narrator does.", 2: "Not a reason."}, "Six or seven late days with weak excuses: we see what he doesn't.")}
{LN.puente('''<p>En español a veces se omite el pronombre («Abrí la carta»), y el verbo dice quién habla. En inglés el pronombre siempre aparece (<em>I opened the letter</em>), así que es aún más fácil reconocer la primera persona: busque <em>I, me, my</em>.</p>''')}"""

    sections = [("s1", "Who is telling the story?", s1), ("s2", "One moment, three narrators", s2), ("s3", "Why point of view matters", s3)]
    homework = [("Switch.", "Take passage A and rewrite it from the point of view of the woman at the counter, in first person."), ("Your story.", "Write a paragraph about something that happened to you, in first person. Then rewrite it in third person."),
                ("Unreliable.", "Write four sentences from a narrator who makes excuses, like the late worker."), ("Books.", "Look at the first page of three books or stories. What point of view does each use?")]
    quiz = [
        ("The narrator is…", ["the voice that tells the story", "always the author", "the main problem"], 0, {1: "Not always.", 2: "No."}, "The <strong>voice</strong> that tells the story."),
        ("Which pronouns show first person?", ["I, me, my", "he, she, they", "you, your"], 0, {1: "Third.", 2: "Second."}, "<strong>I, me, my</strong>."),
        ("An all-knowing narrator is called…", ["omniscient", "limited", "first person"], 0, {1: "Limited follows one character.", 2: "No."}, "<strong>omniscient</strong>."),
        ("In third person limited, the reader knows the thoughts of…", ["one character", "every character", "no one"], 0, {1: "That is omniscient.", 2: "No."}, "<strong>one character</strong>."),
        ("<em>She wondered if he still loved her. He was thinking about the game.</em> Point of view:", ["third person omniscient", "first person", "third person limited"], 0, {1: "No I.", 2: "We know two characters' thoughts."}, "Two characters' thoughts: <strong>omniscient</strong>."),
        ("Second person (<em>you</em>) is common in…", ["instructions", "novels", "poems only"], 0, {1: "Rare.", 2: "No."}, "<strong>Instructions.</strong>"),
        ("An unreliable narrator…", ["can't be fully trusted", "always tells the truth", "is the author"], 0, {1: "No.", 2: "No."}, "Can't be <strong>fully trusted</strong>."),
        ("A first-person narrator shows…", ["one character's side", "everyone's thoughts"], 0, {}, "<strong>One</strong> side."),
        ("Why does point of view matter?", ["It controls what the reader knows.", "It makes the story longer.", "It changes the title."], 0, {1: "No.", 2: "No."}, "It controls <strong>what the reader knows</strong>."),
        ("In passage A, who is “I”?", ["Marcus", "the woman at the counter", "the teenager"], 0, {1: "No.", 2: "No."}, "<strong>Marcus</strong>."),
    ]
    rows_r = [("Points of view", "I can name first, third limited, and third omniscient.", "I confuse limited and omniscient.", "Not yet (<a href=\"#s1\">review section 1</a>)."),
              ("Effect", "I can explain how the narrator changes what we know.", "Sometimes.", "Not yet (<a href=\"#s2\">review section 2</a>)."),
              ("Reliability", "I notice when a narrator can't be fully trusted.", "Sometimes.", "Not yet (<a href=\"#s3\">review section 3</a>).")]
    closing = "<p>You can tell who is talking and how much they know. Next lesson: the language of literature, <strong>figurative language and imagery</strong>.</p>"
    glossary = [("Narrator", "The voice that tells a story."), ("First person", "Told by a character, with I."), ("Third person limited", "Told from outside, following one character."),
                ("Omniscient", "All-knowing; the narrator knows everyone's thoughts."), ("Unreliable narrator", "A narrator who can't be fully trusted.")]
    connection = "<p>You know how to find a theme. Today: who tells the story, and how that changes it.</p><p><strong>What you need:</strong> your notebook.</p>"
    estd = LN.standards(["R.6.1", "R.3.2", "R.3.3"])
    return C.pagina_leccion(N, LN.title(N), "Who is telling, and how much do they know?", ["Reading", "Literature"],
                            ["<strong>Identify</strong> first-person and third-person narrators.", "<strong>Explain</strong> how point of view changes what the reader knows.", "<strong>Recognize</strong> an unreliable narrator."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("6-3", LN.title("6-3")), glossary, P)


def practice():
    pov = ["first person", "third person limited", "third person omniscient"]
    items = [("I walked into the kitchen and smelled my grandmother's tamales.", 0), ("Ana walked into the kitchen. She wondered why it was so quiet.", 1),
             ("Ana wondered why it was quiet. In the next room, her brothers were hiding, trying not to laugh about the surprise party.", 2), ("We had never seen so much snow.", 0),
             ("Tom checked his phone again. Why hadn't she called? He felt sick.", 1), ("The coach hoped for a win. The players only wanted to go home. The fans thought it was the best night of the year.", 2),
             ("My hands shook as I signed the lease.", 0), ("Luis signed the lease, smiling. He couldn't believe it was finally his.", 1)]
    b1 = K.labels([(f"<em>{s}</em>", k, f"<strong>{pov[k]}</strong>.") for s, k in items], pov, "Look at the pronouns. Whose thoughts do we know?")
    b2 = K.mc([("A story told by a dog about its family is told in…", "first person", ["third person omniscient", "second person"], "The dog is “I.”"),
               ("If “The Interview” (Lesson 4.1) were told by Daniel in first person, we would…", "hear his thoughts in his own words", ["know the young man's thoughts too", "learn nothing about Daniel"], "First person: the narrator's mind."),
               ("Why might an author choose an omniscient narrator?", "to show what many characters think and feel", ["to hide what every character is thinking", "to make the story shorter and simpler"], "All-knowing."),
               ("Why might an author choose first person?", "to make the reader feel close to one character", ["to show every character's thoughts", "to give only facts"], "Closeness."),
               ("A recipe that says <em>you mix the flour</em> uses…", "second person", ["first person", "third person"], "<em>you</em>.")], "Who is the narrator?")
    b3 = K.mc([("<em>Everyone at the party loved my jokes. A few people left early, but I'm sure they were just tired.</em> Why might the narrator be unreliable?", "He may not see that people didn't like his jokes.", ["He is at a party with many people.", "He uses the word I to tell the story."], "People leaving early is a clue."),
               ("<em>I'm the best driver in my family. The dents in my car? Those happened in parking lots, not my fault.</em> The narrator…", "may not be as good a driver as he thinks", ["is definitely the best driver", "never drives"], "The dents are a clue."),
               ("<em>My sister says I never help with Mom, but I called Mom twice last year.</em> The narrator…", "doesn't see why her sister is upset", ["helps her mother every single day", "doesn't really have a sister at all"], "Twice a year is not much."),
               ("<em>The meeting went perfectly. Nobody said anything, which means they agreed with everything.</em> The narrator…", "may be misreading the silence", ["is clearly right", "was not at the meeting"], "Silence doesn't always mean agreement.")], "What does the reader see that the narrator doesn't?")
    return K.practice(N, [("pov", "Which point of view?", "Pronouns and thoughts.", "om", b1), ("why", "Narrators and their effect", "Why this narrator?", "om", b2),
                          ("unreliable", "Can you trust the narrator?", "Unreliable narrators.", "om", b3)])


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
