# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 4 · Lesson 4.2 · The Constitution and the Bill of Rights.
Texts: Constitution of the United States (1787): Preamble and Article I, Section 1; First Amendment (1791); Fourteenth Amendment (1868), Section 1, last sentence;
Nineteenth Amendment (1920). National Archives transcriptions. Public domain.
Use: python3 tools/build_rla4_4_2.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
import rla34 as K

LN.level(4)
N = "4-2"

PRE = ("We the People of the United States, in Order to form a more perfect Union, establish Justice, insure domestic Tranquility, provide for the common defence, "
       "promote the general Welfare, and secure the Blessings of Liberty to ourselves and our Posterity, do ordain and establish this Constitution for the United States of America.")
ART1 = "All legislative Powers herein granted shall be vested in a Congress of the United States, which shall consist of a Senate and House of Representatives."
AM1 = ("Congress shall make no law respecting an establishment of religion, or prohibiting the free exercise thereof; or abridging the freedom of speech, or of the press; "
       "or the right of the people peaceably to assemble, and to petition the Government for a redress of grievances.")
AM14 = ("No State shall make or enforce any law which shall abridge the privileges or immunities of citizens of the United States; nor shall any State deprive any person of life, liberty, "
        "or property, without due process of law; nor deny to any person within its jurisdiction the equal protection of the laws.")
AM19 = "The right of citizens of the United States to vote shall not be denied or abridged by the United States or by any State on account of sex."
SRC = 'Transcriptions: National Archives, <a href="https://www.archives.gov/founding-docs" target="_blank" rel="noopener noreferrer">archives.gov/founding-docs</a>. Public domain.'


def lesson():
    P = C.Practicas()
    s1 = f"""<p>The Declaration (1776) said why the colonies broke away. The <strong>Constitution</strong> (written in 1787) built the new government. It begins with a <strong>Preamble</strong>, one sentence that states its purposes.</p>
<div class="texto-lectura"><p>{PRE}</p></div>
<p class="nota-fina">Preamble, Constitution of the United States, 1787. {SRC}</p>
<p>{LN.listen(PRE, "Listen")}</p>
{C.tabla("The six purposes of the Preamble", ["Original", "Plain English"], [["<em>form a more perfect Union</em>", "make the states work together better"], ["<em>establish Justice</em>", "create fair laws and courts"],
        ["<em>insure domestic Tranquility</em>", "keep peace at home"], ["<em>provide for the common defence</em>", "protect the country"], ["<em>promote the general Welfare</em>", "help everyone live well"], ["<em>secure the Blessings of Liberty to ourselves and our Posterity</em>", "protect freedom for us and for future generations"]])}
{C.caja("tip", "Parallel structure again", "<p>Look at the verbs: <em>form… establish… insure… provide… promote… secure</em>. Six purposes in the same form (Lesson 1.2). And notice who acts: <em>We the People</em>, not a king.</p>")}
{P("Check", "<em>Posterity</em> means…", ["future generations", "the army", "the president"], 0, {1: "That is defence.", 2: "No."}, "Our children and grandchildren.")}"""

    s2 = f"""<p>Legal texts are written with care: each word sets a limit. Read Article I, Section 1:</p>
<div class="texto-lectura"><p>{ART1}</p></div>
<p>It says <strong>who</strong> makes the laws (Congress) and <strong>how</strong> Congress is built (two houses). The Constitution divides power among three branches: <strong>legislative</strong> (Congress makes laws), <strong>executive</strong> (the President carries them out), and <strong>judicial</strong> (the courts interpret them). This is called the <strong>separation of powers</strong>.</p>
<p>Many people refused to approve the Constitution unless it protected individual rights. So in 1791 the first ten amendments were added: the <strong>Bill of Rights</strong>. Here is the First Amendment:</p>
<div class="texto-lectura"><p>{AM1}</p></div>
<p class="nota-fina">First Amendment, 1791. {SRC}</p>
{C.tabla("The five freedoms of the First Amendment", ["Freedom", "Words in the text"], [["religion", "<em>establishment of religion… free exercise thereof</em>"], ["speech", "<em>freedom of speech</em>"], ["press", "<em>or of the press</em>"],
        ["assembly", "<em>the right of the people peaceably to assemble</em>"], ["petition", "<em>to petition the Government for a redress of grievances</em>"]])}
{P("Check", "<em>abridging</em> in the First Amendment means…", ["reducing, limiting", "building a bridge", "protecting"], 0, {1: "A false friend of the word bridge.", 2: "The opposite."}, "Congress may not <strong>limit</strong> these freedoms.")}"""

    s3 = f"""<p>The Constitution can be changed by <strong>amendments</strong>. Two later amendments expanded who is protected:</p>
<div class="texto-lectura"><p><strong>Fourteenth Amendment, Section 1 (1868, after the Civil War):</strong> {AM14}</p><p><strong>Nineteenth Amendment (1920):</strong> {AM19}</p></div>
<p class="nota-fina">{SRC}</p>
{C.tabla("Key phrases", ["Phrase", "Meaning"], [["<em>due process of law</em>", "fair legal procedures before the government can take life, liberty, or property"], ["<em>equal protection of the laws</em>", "the law must treat people equally"],
        ["<em>on account of sex</em>", "because someone is a man or a woman"]])}
{LN.puente('''<p>Ojo con <em>abridge</em> (limitar, recortar), que no tiene nada que ver con <em>bridge</em> (puente). <em>Redress of grievances</em> = reparación de agravios, es decir, pedir que el gobierno corrija una injusticia. Y <em>amendment</em> es «enmienda», no «multa».</p>''')}
{P("Check", "Which amendment says a state cannot deny people <em>equal protection of the laws</em>?", ["the Fourteenth", "the First", "the Nineteenth"], 0, {1: "Five freedoms.", 2: "Voting and sex."}, "The <strong>Fourteenth</strong> (1868).")}"""

    sections = [("s1", "The Preamble", s1), ("s2", "Separation of powers and the First Amendment", s2), ("s3", "Amendments that expanded rights", s3)]
    homework = [("Your purposes.", "Which purpose of the Preamble matters most to you today? Write a paragraph."), ("Five freedoms.", "Write an example from real life for each of the five freedoms."),
                ("Branches.", "Write one sentence about what each branch did in the news this month."), ("Read.", "Read the Bill of Rights on archives.gov. Choose one more amendment and explain it in plain English.")]
    quiz = [
        ("The Constitution was written in…", ["1787", "1776", "1920"], 0, {1: "The Declaration.", 2: "The 19th Amendment."}, "<strong>1787</strong>."),
        ("The Preamble begins…", ["We the People", "When in the Course", "Four score"], 0, {1: "The Declaration.", 2: "Lincoln."}, "<strong>We the People</strong>."),
        ("<em>insure domestic Tranquility</em> means…", ["keep peace at home", "buy insurance", "defend the borders"], 0, {1: "No.", 2: "That is common defence."}, "Peace at home."),
        ("Who makes the laws, according to Article I?", ["Congress", "the President", "the courts"], 0, {1: "Executive.", 2: "Judicial."}, "<strong>Congress</strong>."),
        ("The Bill of Rights is…", ["the first ten amendments", "a tax law", "the Declaration"], 0, {1: "No.", 2: "No."}, "The first <strong>ten amendments</strong>."),
        ("Which freedom is NOT in the First Amendment?", ["freedom to own a business", "freedom of the press", "freedom of assembly"], 0, {1: "It is.", 2: "It is."}, "Not in the First Amendment."),
        ("<em>abridging</em> means…", ["limiting", "building", "explaining"], 0, {1: "No.", 2: "No."}, "<strong>limiting</strong>."),
        ("<em>due process of law</em> means…", ["fair legal procedures", "fast trials only", "paying a fee"], 0, {1: "No.", 2: "No."}, "Fair procedures."),
        ("The Nineteenth Amendment protects the right to vote regardless of…", ["sex", "age", "income"], 0, {1: "That is the 26th.", 2: "No."}, "<strong>sex</strong>."),
        ("The three branches are…", ["legislative, executive, judicial", "federal, state, local", "Senate, House, President"], 0, {1: "Levels.", 2: "Not exactly."}, "Legislative, executive, judicial."),
    ]
    rows_r = [("Preamble", "I can explain the six purposes.", "Some.", "Not yet (<a href=\"#s1\">review section 1</a>)."),
              ("Bill of Rights", "I can name the five freedoms of the First Amendment.", "Some.", "Not yet (<a href=\"#s2\">review section 2</a>)."),
              ("Amendments", "I can explain due process, equal protection, and the 19th Amendment.", "Some.", "Not yet (<a href=\"#s3\">review section 3</a>).")]
    closing = "<p>Next: the <strong>conversation</strong> that followed: how later Americans used these documents to demand equal rights.</p>"
    glossary = [("Preamble", "An introduction that states the purposes of a document."), ("Amendment", "A change or addition to the Constitution."), ("Bill of Rights", "The first ten amendments (1791)."),
                ("Separation of powers", "Dividing power among the legislative, executive, and judicial branches."), ("Due process", "Fair legal procedures."), ("Abridge", "To limit or reduce.")]
    connection = "<p>You read the Declaration. Today: the Constitution, the Bill of Rights, and two amendments that expanded rights.</p><p><strong>What you need:</strong> your notebook.</p>"
    estd = LN.standards(["R.4.1", "R.5.1", "R.2.2", "R.6.4"])
    return C.pagina_leccion(N, LN.title(N), "We the People: the plan for a government.", ["Reading", "Founding documents"],
                            ["<strong>Explain</strong> the purposes of the Preamble.", "<strong>Read</strong> legal language carefully.", "<strong>Explain</strong> the First, Fourteenth, and Nineteenth Amendments."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("4-3", LN.title("4-3")), glossary, P)


def practice():
    kinds = ["religion", "speech", "press", "assembly", "petition"]
    items = [("A newspaper publishes an article criticizing the mayor.", 2), ("A family practices its faith at home and in church.", 0), ("Neighbors march peacefully to City Hall.", 3),
             ("A woman posts her opinion about a new law online.", 1), ("Residents sign a letter asking Congress to change a law.", 4), ("A TV station reports on a scandal.", 2),
             ("A group meets in a park to discuss school funding.", 3), ("A worker writes to the governor asking for a fix to unfair rules.", 4)]
    b1 = K.labels([(f"Which First Amendment freedom? <em>{s}</em>", k, f"<strong>{kinds[k]}</strong>.") for s, k in items], kinds)
    b2 = K.mc([("<em>provide for the common defence</em>", "protect the country", ["keep peace at home", "create fair courts"], "Defense."), ("<em>promote the general Welfare</em>", "help everyone live well", ["protect the country", "make the states work together"], "Welfare."),
               ("<em>establish Justice</em>", "create fair laws and courts", ["help everyone live well", "keep peace at home"], "Justice."), ("<em>form a more perfect Union</em>", "make the states work together better", ["protect future generations", "keep peace at home"], "Union."),
               ("<em>secure the Blessings of Liberty to ourselves and our Posterity</em>", "protect freedom for us and future generations", ["make the states work together better", "create fair laws and courts"], "Liberty.")],
              "Match the purpose with its plain-English meaning.")
    kinds3 = ["legislative", "executive", "judicial"]
    items3 = [("passes a law about highways", 0), ("signs or vetoes a bill", 1), ("decides if a law follows the Constitution", 2), ("commands the armed forces", 1), ("approves the national budget", 0), ("hears a case about free speech", 2)]
    b3 = K.labels([(f"Which branch <em>{s}</em>?", k, f"<strong>{kinds3[k]}</strong>.") for s, k in items3], kinds3)
    return K.practice(N, [("freedoms", "The five freedoms", "First Amendment.", "om", b1), ("preamble", "The Preamble in plain English", "Six purposes.", "om", b2),
                          ("branches", "Which branch?", "Separation of powers.", "om", b3)])


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
