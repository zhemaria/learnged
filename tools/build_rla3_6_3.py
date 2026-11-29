# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 3 · Lesson 6.3 · Figurative language and imagery.
Poems in the public domain: Carl Sandburg, "Fog" (Chicago Poems, 1916); Emily Dickinson, "'Hope' is the thing with feathers"
(first stanza; published 1891); Langston Hughes, "Dreams" (first stanza; published 1923). Other examples are written for this lesson.
Use: python3 tools/build_rla3_6_3.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
import rla34 as K

LN.level(3)
N = "6-3"

FIG = [("Simile", "compares two different things using <em>like</em> or <em>as</em>", "<em>Her voice was as soft as a blanket.</em>"),
       ("Metaphor", "compares two different things by saying one <strong>is</strong> the other", "<em>The classroom was a zoo.</em>"),
       ("Personification", "gives human actions or feelings to a thing or an animal", "<em>The wind whispered through the trees.</em>"),
       ("Hyperbole", "exaggerates a lot, for effect", "<em>I've told you a million times.</em>"),
       ("Idiom", "a common phrase whose meaning is not the meaning of its words", "<em>It's raining cats and dogs.</em> (raining very hard)")]
FOG = ["The fog comes", "on little cat feet.", "", "It sits looking", "over harbor and city", "on silent haunches", "and then moves on."]
HOPE = ["“Hope” is the thing with feathers –", "That perches in the soul –", "And sings the tune without the words –", "And never stops – at all –"]
DREAMS = ["Hold fast to dreams", "For if dreams die", "Life is a broken-winged bird", "That cannot fly."]


def poem(lines):
    return "<br>".join(l if l else "<br>" for l in lines)


def lesson():
    P = C.Practicas()
    s1 = f"""<p><strong>Literal</strong> language means exactly what it says. <strong>Figurative</strong> language says one thing to mean something else, to create a picture or a feeling. <em>He has a heart of gold</em> doesn't mean his heart is metal; it means he is very kind.</p>
{C.tabla("Five kinds of figurative language", ["Kind", "What it does", "Example"], [[f"<strong>{a}</strong>", b, c] for a, b, c in FIG])}
{P("Check", "<em>My boss is a volcano.</em> This is a…", ["metaphor", "simile", "hyperbole"], 0, {1: "No <em>like</em> or <em>as</em>.", 2: "It compares; it doesn't just exaggerate."}, "A <strong>metaphor</strong>: he explodes in anger.")}"""

    s2 = f"""<p>Poets use figurative language to say a lot in few words. Read three short poems published before 1929. Read each one out loud twice.</p>
<div class="texto-lectura"><p><strong>Fog</strong> — Carl Sandburg (Chicago, 1916)</p><p>{poem(FOG)}</p></div>
<p>{LN.listen(" ".join(l for l in FOG if l), "Listen")}</p>
<p>Sandburg compares the fog to a <strong>cat</strong>: it moves silently, sits and watches (<em>haunches</em> are the back legs a cat sits on), and leaves when it wants. It is a <strong>metaphor</strong>, and it also gives the fog the actions of an animal.</p>
<div class="texto-lectura"><p><strong>“Hope” is the thing with feathers</strong> — Emily Dickinson (first stanza)</p><p>{poem(HOPE)}</p></div>
<p>Hope is a <strong>bird</strong> that lives inside us (<em>perches in the soul</em>) and sings without stopping, even when we have no words. </p>
<div class="texto-lectura"><p><strong>Dreams</strong> — Langston Hughes (first stanza)</p><p>{poem(DREAMS)}</p></div>
<p class="nota-fina">Sandburg, <em>Chicago Poems</em> (1916); Dickinson, first published 1891; Hughes, first published 1923. All in the public domain.</p>
{P("Check", "In “Dreams,” a life without dreams is compared to…", ["a bird that can't fly", "a cat in the fog", "a song without words"], 0, {1: "That is Sandburg's fog.", 2: "That is Dickinson's hope."}, "<em>a broken-winged bird / That cannot fly</em>.")}
{P("Check", "Both Dickinson and Hughes compare something to…", ["a bird", "a cat", "the sea"], 0, {1: "That is Sandburg.", 2: "No."}, "A <strong>bird</strong>: for Dickinson, hope; for Hughes, life with dreams.")}"""

    s3 = f"""<p><strong>Imagery</strong> is language that appeals to the five senses: sight, sound, smell, taste, and touch. It helps the reader <strong>experience</strong> a scene.</p>
{K.text("The kitchen smelled of cinnamon and burnt sugar. Grease popped in the pan like tiny fireworks, and the radio hummed an old bolero. Abuela's hands, rough and warm, pressed the dough flat.", "Passage written for this lesson.")}
{C.tabla("Senses in the passage", ["Sense", "Words"], [["smell", "<em>cinnamon, burnt sugar</em>"], ["sound", "<em>popped, hummed an old bolero</em>"], ["touch", "<em>rough and warm</em>"], ["sight", "<em>like tiny fireworks, pressed the dough flat</em>"]])}
{C.caja("ojo", "On the GED", "<p>Questions ask what a figurative phrase <strong>means</strong> in context, or what <strong>effect</strong> it has: “The author compares the fog to a cat in order to…” Think: what do the two things have in common? What feeling does it create?</p>")}
{LN.puente('''<p>Los modismos casi nunca se traducen palabra por palabra. <em>Break a leg</em> = ¡mucha suerte! (en el teatro). <em>Piece of cake</em> = pan comido. <em>Under the weather</em> = un poco enfermo. <em>Cost an arm and a leg</em> = costar un ojo de la cara. Fíjese: a veces el español usa otra parte del cuerpo.</p>''')}
{P("Check", "Which sense does <em>the radio hummed an old bolero</em> appeal to?", ["sound", "taste", "smell"], 0, {1: "No.", 2: "No."}, "<strong>sound</strong>.")}"""

    sections = [("s1", "Literal and figurative language", s1), ("s2", "Three short poems", s2), ("s3", "Imagery: the five senses", s3)]
    homework = [("Your similes.", "Write five similes about your city, your job, or your family: <em>The bus was as crowded as…</em>"), ("Metaphor.", "Write a short poem (4 lines) that compares something to an animal, like “Fog.”"),
                ("Senses.", "Describe your kitchen or your street in four sentences, one sense in each."), ("Idioms.", "Collect five English idioms you hear. What do they mean? Is there a Spanish one like it?")]
    quiz = [
        ("<em>as busy as a bee</em> is a…", ["simile", "metaphor", "idiom"], 0, {1: "It uses <em>as</em>.", 2: "It is a comparison with <em>as</em>."}, "<strong>simile</strong>."),
        ("<em>Time is money.</em> is a…", ["metaphor", "simile", "hyperbole"], 0, {1: "No <em>like</em> or <em>as</em>.", 2: "No."}, "<strong>metaphor</strong>."),
        ("<em>The old car coughed and groaned.</em> is…", ["personification", "simile", "hyperbole"], 0, {1: "No.", 2: "No."}, "Cars don't cough: <strong>personification</strong>."),
        ("<em>This bag weighs a ton!</em> is…", ["hyperbole", "metaphor", "personification"], 0, {1: "No.", 2: "No."}, "An exaggeration: <strong>hyperbole</strong>."),
        ("<em>It's a piece of cake</em> means…", ["it's easy", "it's dessert", "it's broken"], 0, {1: "Not literal.", 2: "No."}, "<strong>It's easy.</strong>"),
        ("In “Fog,” the fog is compared to…", ["a cat", "a bird", "a ship"], 0, {1: "That is Dickinson.", 2: "No."}, "A <strong>cat</strong>."),
        ("In Dickinson's poem, hope is…", ["a bird that never stops singing", "a cat in the harbor", "a broken wing"], 0, {1: "No.", 2: "No."}, "A <strong>bird</strong>."),
        ("Imagery appeals to…", ["the five senses", "the five steps", "the reader's wallet"], 0, {1: "No.", 2: "No."}, "The <strong>senses</strong>."),
        ("Figurative language…", ["says one thing to mean another", "always means exactly what it says"], 0, {}, "It is not literal."),
        ("<em>Under the weather</em> means…", ["a little sick", "outside in the rain", "very happy"], 0, {1: "Not literal.", 2: "No."}, "<strong>a little sick</strong>."),
    ]
    rows_r = [("Kinds", "I can name similes, metaphors, personification, hyperbole, and idioms.", "Some of them.", "Not yet (<a href=\"#s1\">review section 1</a>)."),
              ("Poems", "I can explain the comparison in a short poem.", "With help.", "Not yet (<a href=\"#s2\">review section 2</a>)."),
              ("Imagery", "I can find words for each sense.", "Some.", "Not yet (<a href=\"#s3\">review section 3</a>).")]
    closing = "<p>Topic 6 is complete. Topic 7 moves from stories to <strong>arguments</strong>: claims, reasons, and evidence.</p>"
    glossary = [("Literal", "Meaning exactly what the words say."), ("Figurative", "Saying one thing to mean another."), ("Simile", "A comparison with like or as."),
                ("Metaphor", "A comparison that says one thing is another."), ("Personification", "Giving human qualities to things."), ("Hyperbole", "Strong exaggeration."), ("Imagery", "Language for the five senses.")]
    connection = "<p>You know theme and point of view. Today: the special language of literature.</p><p><strong>What you need:</strong> your notebook. Read the poems out loud.</p>"
    estd = LN.standards(["R.4.1", "R.4.3"])
    return C.pagina_leccion(N, LN.title(N), "Words that paint pictures.", ["Reading", "Literature", "Vocabulary"],
                            ["<strong>Identify</strong> similes, metaphors, personification, hyperbole, and idioms.", "<strong>Explain</strong> what a comparison means in a poem.", "<strong>Find</strong> imagery for each of the five senses."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("7-1", LN.title("7-1")), glossary, P)


def practice():
    kinds = ["simile", "metaphor", "personification", "hyperbole", "idiom"]
    items = [("The baby slept like a rock.", 0), ("My grandmother's house is a museum.", 1), ("The alarm clock screamed at 5 a.m.", 2), ("I'm so hungry I could eat a horse.", 3),
             ("Don't worry, it's a piece of cake.", 4), ("He was as quiet as a mouse.", 0), ("Life is a highway.", 1), ("The flowers danced in the wind.", 2), ("I waited forever for the bus.", 3),
             ("She let the cat out of the bag about the party.", 4), ("The snow was like a white blanket.", 0), ("The stars winked at us.", 2)]
    b1 = K.labels([(f"<em>{s}</em>", k, f"<strong>{kinds[k]}</strong>.") for s, k in items], kinds, "Like/as? Is? Human action? Exaggeration? A fixed phrase?")
    b2 = K.mc([("<em>The test was a mountain I had to climb.</em> means…", "The test was very hard.", ["The test was outside.", "The test was short."], "Mountains are hard to climb."),
               ("<em>Her words cut like a knife.</em> means…", "Her words hurt.", ["She used a knife.", "She talked fast."], "Painful words."),
               ("<em>My phone is dying.</em> means…", "The battery is almost empty.", ["The phone is sick.", "The phone is very old."], "Personification."),
               ("<em>He has a heart of stone.</em> means…", "He feels no pity.", ["He is very strong.", "He is sick."], "Stone is cold and hard."),
               ("<em>The city never sleeps.</em> means…", "The city is busy day and night.", ["Nobody in the city sleeps.", "The city is tired."], "Personification."),
               ("<em>Break a leg tonight!</em> means…", "Good luck!", ["Be careful!", "Go to the hospital."], "An idiom from the theater."),
               ("<em>That costs an arm and a leg.</em> means…", "It is very expensive.", ["It is dangerous.", "It is cheap."], "Idiom.")], "What does it really mean?")
    senses = ["sight", "sound", "smell", "taste", "touch"]
    items3 = [("the sour bite of a green apple", 3), ("the scratchy wool sweater", 4), ("bright red and gold leaves", 0), ("the smell of fresh bread", 2), ("the crash of thunder", 1),
              ("the salty soup", 3), ("smoke from the grill", 2), ("the smooth, cold marble", 4), ("the siren wailing down the street", 1), ("a sky full of orange clouds", 0)]
    b3 = K.labels([(f"Which sense? <em>{s}</em>", k, f"<strong>{senses[k]}</strong>.") for s, k in items3], senses)
    return K.practice(N, [("kind", "What kind of figurative language?", "Five kinds.", "om", b1), ("meaning", "What does it really mean?", "Figurative meaning.", "om", b2),
                          ("senses", "Imagery: which sense?", "Five senses.", "om", b3)])


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
