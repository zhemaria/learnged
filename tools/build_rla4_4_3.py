# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 4 · Lesson 4.3 · The conversation continues: Seneca Falls, Douglass, and Lincoln.
Texts in the public domain: Declaration of Sentiments, Seneca Falls Convention (1848), opening of the statement of principles;
Frederick Douglass, "What to the Slave Is the Fourth of July?" (Rochester, July 5, 1852), short excerpt; Abraham Lincoln, Gettysburg Address
(November 19, 1863), Bliss copy (Library of Congress).
Use: python3 tools/build_rla4_4_3.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
import rla34 as K

LN.level(4)
N = "4-3"

SENECA = "We hold these truths to be self-evident: that all men and women are created equal; that they are endowed by their Creator with certain inalienable rights; that among these are life, liberty, and the pursuit of happiness;"
DOUG = ("What, to the American slave, is your 4th of July? I answer: a day that reveals to him, more than all other days in the year, the gross injustice and cruelty to which he is the constant victim.")
GETT = ["Four score and seven years ago our fathers brought forth on this continent, a new nation, conceived in Liberty, and dedicated to the proposition that all men are created equal.",
        "Now we are engaged in a great civil war, testing whether that nation, or any nation so conceived and so dedicated, can long endure. We are met on a great battle-field of that war. We have come to dedicate a portion of that field, as a final resting place for those who here gave their lives that that nation might live. It is altogether fitting and proper that we should do this.",
        "But, in a larger sense, we can not dedicate—we can not consecrate—we can not hallow—this ground. The brave men, living and dead, who struggled here, have consecrated it, far above our poor power to add or detract. The world will little note, nor long remember what we say here, but it can never forget what they did here. It is for us the living, rather, to be dedicated here to the unfinished work which they who fought here have thus far so nobly advanced. It is rather for us to be here dedicated to the great task remaining before us—that from these honored dead we take increased devotion to that cause for which they gave the last full measure of devotion—that we here highly resolve that these dead shall not have died in vain—that this nation, under God, shall have a new birth of freedom—and that government of the people, by the people, for the people, shall not perish from the earth."]


def lesson():
    P = C.Practicas()
    s1 = f"""<p>The Declaration's promise, <em>all men are created equal</em>, became the starting point of a long American <strong>conversation</strong>. Later writers quoted it, challenged it, and asked the country to live up to it. The GED often pairs a founding document with one of these later texts.</p>
<p>In 1848, about 300 people met at Seneca Falls, New York, to demand rights for women. Their <strong>Declaration of Sentiments</strong> copied the form of the 1776 Declaration, with one change:</p>
<div class="texto-lectura"><p>{SENECA}</p></div>
<p class="nota-fina">Declaration of Sentiments, Seneca Falls Convention, 1848. Public domain.</p>
{P("Check", "What did the writers <strong>add</strong> to Jefferson's words?", ["and women", "and slaves", "and children"], 0, {1: "Not in this text.", 2: "Not in this text."}, "<em>all men <strong>and women</strong> are created equal</em>.")}
{P("Check", "Why copy the 1776 Declaration so closely?", ["to show that its own principles should include women", "because they had no ideas of their own", "to make fun of Jefferson"], 0,
   {1: "No: it is a deliberate choice.", 2: "It is serious."}, "Using the nation's own words makes the argument hard to reject.")}"""

    s2 = f"""<p><strong>Frederick Douglass</strong> escaped slavery and became one of the greatest speakers in American history. On July 5, 1852, in Rochester, New York, he was invited to give a Fourth of July speech. Here is its most famous question:</p>
<div class="texto-lectura"><p>{DOUG}</p></div>
<p class="nota-fina">Frederick Douglass, “What to the Slave Is the Fourth of July?”, 1852. Public domain.</p>
<p>{LN.listen(DOUG, "Listen")}</p>
{C.tabla("How Douglass argues", ["Technique", "In the text"], [["Rhetorical question", "<em>What, to the American slave, is your 4th of July?</em>"], ["Contrast", "<em>your</em> 4th of July vs. the slave's experience"],
        ["Strong word choice", "<em>gross injustice and cruelty… constant victim</em>"]])}
{C.caja("ojo", "your 4th of July", "<p>One word does a lot of work: <strong>your</strong>. Douglass separates himself and enslaved people from the celebration. The holiday of freedom is not theirs.</p>")}
{P("Check", "What is Douglass's point?", ["The celebration of freedom shows how unjust slavery is.", "The Fourth of July should be canceled.", "Enslaved people enjoy the holiday."], 0,
   {1: "He doesn't say that here.", 2: "The opposite."}, "The holiday <em>reveals</em> the injustice.")}"""

    gett = "".join(f"<p>{p}</p>" for p in GETT)
    s3 = f"""<p>In 1863, during the Civil War, President <strong>Abraham Lincoln</strong> spoke at the dedication of a cemetery at Gettysburg, Pennsylvania, where thousands of soldiers had died. His speech has only about 270 words. Here it is complete:</p>
<div class="texto-lectura">{gett}</div>
<p class="nota-fina">Abraham Lincoln, Gettysburg Address, November 19, 1863 (Bliss copy, Library of Congress). Public domain.</p>
<p>{LN.listen(" ".join(GETT).replace("—", ", "), "Listen to the speech")}</p>
{C.tabla("Reading the Gettysburg Address", ["Phrase", "Meaning"], [["<em>Four score and seven years ago</em>", "87 years ago (a score = 20): 1863 − 87 = 1776, the Declaration"], ["<em>dedicated to the proposition that all men are created equal</em>", "built on the Declaration's idea"],
        ["<em>we can not dedicate… consecrate… hallow</em>", "three verbs for “make sacred”: the soldiers already did it"], ["<em>a new birth of freedom</em>", "a new beginning for freedom (after slavery)"], ["<em>of the people, by the people, for the people</em>", "democracy, in parallel form"]])}
{LN.puente('''<p>Los tres textos hacen lo mismo: vuelven a la Declaración de 1776. Seneca Falls la copia y añade a las mujeres; Douglass la contrasta con la esclavitud; Lincoln la convierte en el sentido de la guerra. En el GED, una pregunta típica es: «¿Cómo usa el texto 2 las ideas del texto 1?».</p>''')}
{P("Check", "Why does Lincoln start with <em>Four score and seven years ago</em>?", ["to connect the war to the Declaration of 1776", "to give the date of the battle", "to count the soldiers"], 0,
   {1: "It counts back 87 years.", 2: "No."}, "1863 − 87 = <strong>1776</strong>.")}"""

    sections = [("s1", "Seneca Falls, 1848", s1), ("s2", "Frederick Douglass, 1852", s2), ("s3", "Lincoln at Gettysburg, 1863", s3)]
    homework = [("Compare.", "Write a paragraph: how do Seneca Falls, Douglass, and Lincoln each use the Declaration?"), ("Memorize.", "Learn the first sentence of the Gettysburg Address by heart."),
                ("Today.", "Find a speech from the last ten years that quotes the Declaration or Lincoln. What does it use the words for?"), ("Read more.", "Read more of Douglass's speech in a public-domain collection. Choose one more sentence and explain it.")]
    quiz = [
        ("The Declaration of Sentiments (1848) demanded rights for…", ["women", "the king", "soldiers"], 0, {1: "No.", 2: "No."}, "<strong>women</strong>."),
        ("Seneca Falls changed Jefferson's words to…", ["all men and women are created equal", "all citizens are free"], 0, {}, "<em>and women</em>."),
        ("Frederick Douglass was…", ["a formerly enslaved man and a great speaker", "a president", "a judge"], 0, {1: "No.", 2: "No."}, "He escaped slavery."),
        ("Douglass's question about the Fourth of July is a…", ["rhetorical question", "survey question", "math problem"], 0, {1: "No.", 2: "No."}, "A <strong>rhetorical</strong> question."),
        ("What does <em>your</em> 4th of July suggest?", ["The holiday does not belong to enslaved people.", "Douglass owns the holiday."], 0, {}, "Separation."),
        ("<em>Four score and seven</em> equals…", ["87", "47", "107"], 0, {1: "A score is 20.", 2: "No."}, "4 × 20 + 7 = <strong>87</strong>."),
        ("The Gettysburg Address was given during…", ["the Civil War", "the American Revolution", "World War I"], 0, {1: "No.", 2: "No."}, "<strong>1863</strong>, the Civil War."),
        ("<em>a new birth of freedom</em> means…", ["a new beginning for freedom", "a baby born free"], 0, {}, "A new beginning."),
        ("<em>of the people, by the people, for the people</em> is an example of…", ["parallel structure", "a fragment", "a fallacy"], 0, {1: "No.", 2: "No."}, "<strong>parallel structure</strong>."),
        ("All three texts in this lesson go back to…", ["the Declaration of Independence", "the Bill of Rights", "the Nineteenth Amendment"], 0, {1: "No.", 2: "Later."}, "The <strong>Declaration</strong>."),
    ]
    rows_r = [("Seneca Falls", "I can explain how it used the Declaration.", "Partly.", "Not yet (<a href=\"#s1\">review section 1</a>)."),
              ("Douglass", "I can explain Douglass's techniques.", "Partly.", "Not yet (<a href=\"#s2\">review section 2</a>)."),
              ("Lincoln", "I can explain the Gettysburg Address and its link to 1776.", "Partly.", "Not yet (<a href=\"#s3\">review section 3</a>).")]
    closing = "<p>Topic 4 is complete. Topic 5 returns to <strong>literature</strong>: short stories, longer fiction, and drama, with harder inferences.</p>"
    glossary = [("Great American Conversation", "The long debate, in speeches and writings, about what American ideals mean."), ("Rhetorical question", "A question asked to make a point."),
                ("Score", "Twenty."), ("Consecrate / hallow", "To make sacred.")]
    connection = "<p>You read the Declaration and the Constitution. Today: three voices that used those words to demand more freedom.</p><p><strong>What you need:</strong> your notebook.</p>"
    estd = LN.standards(["R.9.1/R.7.1", "R.6.4", "R.4.3", "R.6.1"])
    return C.pagina_leccion(N, LN.title(N), "All men are created equal. Who is included?", ["Reading", "Founding documents", "Paired texts"],
                            ["<strong>Explain</strong> how later texts use the Declaration's words.", "<strong>Analyze</strong> rhetorical techniques: rhetorical question, contrast, parallelism.", "<strong>Read</strong> the Gettysburg Address closely."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("5-1", LN.title("5-1")), glossary, P)


def practice():
    kinds = ["Seneca Falls (1848)", "Douglass (1852)", "Lincoln (1863)"]
    items = [("all men and women are created equal", 0), ("What, to the American slave, is your 4th of July?", 1), ("Four score and seven years ago", 2), ("a new birth of freedom", 2),
             ("the gross injustice and cruelty to which he is the constant victim", 1), ("government of the people, by the people, for the people", 2)]
    b1 = K.labels([(f"Who said or wrote it? <em>{s}</em>", k, f"<strong>{kinds[k]}</strong>.") for s, k in items], kinds)
    b2 = K.mc([("<em>conceived in Liberty</em> means…", "created with freedom as its idea", ["captured during a war", "planned by the king"], "A nation born from the idea of liberty."),
               ("<em>far above our poor power to add or detract</em> means…", "our words can't make it more or less sacred", ["we are too poor to pay for a monument here", "we must add more soldiers to the army now"], "Humility."),
               ("<em>the last full measure of devotion</em> means…", "their lives", ["their money", "their votes"], "They gave everything."),
               ("<em>these dead shall not have died in vain</em> means…", "their deaths must have a purpose", ["they died by accident", "they died long ago"], "<em>in vain</em> = for nothing."),
               ("<em>The world will little note, nor long remember what we say here</em> is…", "a modest statement (and history proved it wrong)", ["a complaint about the cold weather that day", "a promise to write a book about the battle"], "The speech is one of the most remembered.")], "Lincoln's words in plain English.")
    b3 = K.mc([("How does the Declaration of Sentiments use the 1776 Declaration?", "It copies its form and adds women.", ["It rejects every idea in it.", "It never mentions it."], "Copy + change."),
               ("How does Douglass's question work?", "It contrasts the holiday of freedom with slavery.", ["It asks listeners to tell him the date of the holiday.", "It praises the Fourth of July as a day for everyone."], "Contrast."),
               ("How does Lincoln use the Declaration?", "He says the war tests whether a nation built on equality can survive.", ["He says the Declaration was a mistake that caused the war.", "He replaces the Declaration with a new law for the states."], "<em>dedicated to the proposition…</em>"),
               ("What do all three texts share?", "They hold the nation to the Declaration's promise of equality.", ["They were all written by presidents of the United States.", "They all argue that voting should be limited to a few."], "The Great American Conversation.")], "Text 2 uses text 1 how?")
    return K.practice(N, [("who", "Who said it?", "Three voices.", "om", b1), ("lincoln", "The Gettysburg Address", "Plain English.", "om", b2),
                          ("conversation", "The conversation", "How later texts use the Declaration.", "om", b3)])


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
