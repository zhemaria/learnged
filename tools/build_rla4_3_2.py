# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 4 · Lesson 3.2 · Social studies texts: history and civics.
"The Great Migration" is written for this lesson, using widely documented facts: about six million Black Americans moved from the
rural South to cities in the North, Midwest, and West between about 1910 and 1970 (Library of Congress; National Archives;
Encyclopedia of Chicago). The Chicago Defender was a Black newspaper founded in Chicago in 1905. Consulted November 2026.
Use: python3 tools/build_rla4_3_2.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
import rla34 as K

LN.level(4)
N = "3-2"

ART = ["(1) Between about 1910 and 1970, some six million Black Americans left the rural South and moved to cities in the North, the Midwest, and the West. Historians call this movement the Great Migration. It changed the cities that received the migrants, the South they left behind, and the nation's politics and culture.",
       "(2) People left for many reasons. In the South, laws known as Jim Crow laws enforced segregation and kept most Black citizens from voting. Violence was a constant threat. At the same time, World War I created a need for workers in Northern factories, and fewer immigrants were arriving from Europe to fill those jobs.",
       "(3) News traveled fast. Black newspapers such as the <em>Chicago Defender</em> printed job advertisements and letters from people who had already moved, encouraging readers to come north. Railroads made the trip possible, and families often moved one member at a time.",
       "(4) Life in the North was not free of discrimination. Migrants often faced crowded housing, lower pay, and neighborhoods where they were not welcome. Still, many found better wages, the right to vote, and schools for their children. Their votes and their voices helped shape the civil rights movement of the 1950s and 1960s."]


def lesson():
    P = C.Practicas()
    s1 = f"""<p>Social studies texts explain <strong>what happened, why, and what changed</strong>. They often combine chronological order and cause and effect (Level 3, Lesson 5.1), and they use special vocabulary.</p>
{K.text(ART, "Text written for this lesson from widely documented facts (Library of Congress, National Archives, Encyclopedia of Chicago).", "The Great Migration")}
<p>{LN.listen(" ".join(ART).replace("<em>", "").replace("</em>", ""), "Listen to the text")}</p>
{P("Check", "What is the main idea of the text?", ["The Great Migration was a huge movement that changed the country.", "Railroads were important in 1910.", "The Chicago Defender printed letters."], 0,
   {1: "A detail.", 2: "A detail."}, "Paragraph 1 states it, and the rest develops it.")}"""

    s2 = f"""<p>History writers often explain causes as <strong>push</strong> factors (reasons to leave) and <strong>pull</strong> factors (reasons to go somewhere).</p>
{C.tabla("Push and pull factors in the text", ["Push (leave the South)", "Pull (go North)"], [["Jim Crow laws and segregation", "factory jobs during World War I"], ["no right to vote for most Black citizens", "fewer European immigrants to fill jobs"],
        ["violence", "letters and ads in Black newspapers; better wages; the right to vote; schools"]])}
{C.caja("tip", "Civics vocabulary", "<p><strong>segregation</strong>: separating people by race by law or custom · <strong>discrimination</strong>: unfair treatment of a group · <strong>civil rights</strong>: the rights every citizen should have, such as voting and equal treatment · <strong>migrant</strong>: a person who moves from one place to another to live.</p>")}
{P("Check", "Which is a <strong>pull</strong> factor?", ["factory jobs in Northern cities", "Jim Crow laws", "violence in the South"], 0, {1: "That pushed people to leave.", 2: "That pushed people to leave."}, "Jobs <strong>pulled</strong> people north.")}"""

    s3 = f"""<p>A <strong>primary source</strong> was created by someone who lived the event (a letter from a migrant, a 1917 newspaper ad, a photo). A <strong>secondary source</strong> explains the event later, using primary sources (like the text in this lesson, or a textbook).</p>
{C.tabla("Primary or secondary?", ["Source", "Type"], [["A 1917 letter from a migrant in Chicago to his family in Mississippi", "Primary"], ["A 2010 history book about the Great Migration", "Secondary"],
        ["A job ad in the <em>Chicago Defender</em> in 1916", "Primary"], ["This lesson's text", "Secondary"]])}
<p>On the GED, social studies texts may be followed by questions about <strong>how one paragraph relates to another</strong> (paragraph 4 qualifies the good news of paragraph 3: the North was better, but not free of discrimination) or about the author's <strong>purpose</strong>.</p>
{LN.puente('''<p>En el camino de Estudios Sociales de LearnGED hay un Archivo de fuentes con cartas reales de migrantes de 1917 y su traducción. Si le interesa el tema, búsquelo en <a href="/es/estudios-sociales/fuentes/">el Archivo de fuentes</a>.</p>''')}
{P("Check", "How does paragraph 4 relate to paragraph 3?", ["It shows that life in the North had problems too.", "It repeats the same idea.", "It changes the topic to railroads."], 0,
   {1: "It adds a new side.", 2: "No."}, "It <strong>qualifies</strong> (limits) the hopeful picture.")}"""

    sections = [("s1", "Read: a history text", s1), ("s2", "Push and pull: causes in history", s2), ("s3", "Sources and the relationship between paragraphs", s3)]
    homework = [("Your migration.", "Write push and pull factors for your own move, or a family member's."), ("Timeline.", "Make a timeline with three events from the text."),
                ("Sources.", "Name one primary and one secondary source about your city's history."), ("Words.", "Use segregation, discrimination, and civil rights in three sentences.")]
    quiz = [
        ("A push factor is…", ["a reason to leave a place", "a reason to stay", "a kind of train"], 0, {1: "No.", 2: "No."}, "A reason to <strong>leave</strong>."),
        ("A pull factor is…", ["a reason to go to a place", "a reason to leave"], 0, {}, "A reason to <strong>go</strong>."),
        ("<em>Segregation</em> means…", ["separating people by race by law or custom", "moving to a new city", "voting"], 0, {1: "That is migration.", 2: "No."}, "Separating people."),
        ("A primary source was created…", ["by someone who lived the event", "many years later by a historian"], 0, {}, "By someone who <strong>lived</strong> it."),
        ("A history textbook is a…", ["secondary source", "primary source"], 0, {}, "<strong>secondary</strong>."),
        ("<em>Discrimination</em> means…", ["unfair treatment of a group", "a long trip", "a newspaper"], 0, {1: "No.", 2: "No."}, "Unfair treatment."),
        ("Social studies texts often combine…", ["chronological order and cause and effect", "rhyme and rhythm", "dialogue and stage directions"], 0, {1: "Poetry.", 2: "Drama."}, "Time + cause and effect."),
        ("A paragraph that limits the idea before it…", ["qualifies it", "repeats it", "ignores it"], 0, {1: "No.", 2: "No."}, "It <strong>qualifies</strong> it."),
        ("<em>Civil rights</em> are…", ["rights every citizen should have", "rights only for soldiers"], 0, {}, "Rights of every citizen."),
        ("A 1916 newspaper ad is a…", ["primary source", "secondary source"], 0, {}, "<strong>primary</strong>."),
    ]
    rows_r = [("Main idea", "I can find the main idea of a history text.", "Sometimes.", "Not yet (<a href=\"#s1\">review section 1</a>)."),
              ("Causes", "I can explain push and pull factors.", "Sometimes.", "Not yet (<a href=\"#s2\">review section 2</a>)."),
              ("Sources", "I can tell primary from secondary sources.", "Sometimes.", "Not yet (<a href=\"#s3\">review section 3</a>).")]
    closing = "<p>Next: <strong>workplace documents</strong>, the texts you will read at your job and on the GED.</p>"
    glossary = [("Push factor", "A reason to leave a place."), ("Pull factor", "A reason to go to a place."), ("Segregation", "Separating people by race."),
                ("Primary source", "A source from the time of the event."), ("Secondary source", "A later explanation that uses primary sources."), ("Qualify", "To limit or add a condition to an idea.")]
    connection = "<p>You read a science text. Today: a history text about a movement that changed Chicago and the whole country.</p><p><strong>What you need:</strong> your notebook.</p>"
    estd = LN.standards(["R.2.4", "R.3.4", "R.5.2", "R.4.1"])
    return C.pagina_leccion(N, LN.title(N), "What happened, why, and what changed?", ["Reading", "Social studies texts"],
                            ["<strong>Find</strong> the main idea of a history text.", "<strong>Explain</strong> causes as push and pull factors.", "<strong>Tell</strong> primary from secondary sources and relate paragraphs."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("3-3", LN.title("3-3")), glossary, P)


def practice():
    kinds = ["push factor", "pull factor"]
    items = [("no jobs in the hometown", 0), ("a brother with a job offer in the city", 1), ("unfair laws", 0), ("better schools", 1), ("a drought that ruins the crops", 0), ("higher wages", 1),
             ("violence and danger", 0), ("freedom to vote", 1), ("a war at home", 0), ("relatives who already live there", 1)]
    b1 = K.labels([(f"<em>{s}</em>", k, f"<strong>{kinds[k]}</strong>.") for s, k in items], kinds, "A reason to leave, or a reason to go?")
    kinds2 = ["primary source", "secondary source"]
    items2 = [("a soldier's diary from 1918", 0), ("an encyclopedia article about World War I", 1), ("a photo of a factory in 1920", 0), ("a documentary made in 2015 about the 1920s", 1),
              ("a speech recorded in 1963", 0), ("a textbook chapter about civil rights", 1), ("a 1940 census form", 0), ("a magazine article analyzing old census data", 1)]
    b2 = K.labels([(f"<em>{s}</em>", k, f"<strong>{kinds2[k]}</strong>.") for s, k in items2], kinds2, "Was it made at the time of the event?")
    b3 = K.mc([("According to the text, about how many people took part in the Great Migration?", "six million", ["six thousand", "sixty million"], "Paragraph 1."),
               ("What role did the <em>Chicago Defender</em> play?", "It encouraged readers to move north.", ["It built the railroads to Chicago.", "It passed the Jim Crow laws."], "Paragraph 3."),
               ("Why did World War I matter?", "Factories needed workers, and fewer immigrants were arriving.", ["The war ended segregation and Jim Crow laws in the South.", "Returning soldiers built thousands of new houses in Chicago."], "Paragraph 2."),
               ("Which is the best summary of paragraph 4?", "The North offered more rights and wages but still had discrimination.", ["The North had no problems at all, and every migrant got rich.", "Most migrants went back to the South after a few years there."], "Balanced."),
               ("The author's purpose is mainly to…", "inform readers about the Great Migration", ["persuade readers to move north", "entertain readers with a story"], "Informational.")], "Use the text in the lesson.")
    return K.practice(N, [("push", "Push or pull?", "Causes of migration.", "om", b1), ("sources", "Primary or secondary?", "Was it made at the time?", "om", b2),
                          ("text", "The Great Migration", "Questions about the text.", "om", b3)])


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
