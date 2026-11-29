# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 4 · Lesson 4.1 · The Declaration of Independence.
Text: Declaration of Independence (1776), excerpts, from the National Archives transcription (spelling and capitals as in the original). Public domain.
Use: python3 tools/build_rla4_4_1.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
import rla34 as K

LN.level(4)
N = "4-1"

PREAMBLE = ("We hold these truths to be self-evident, that all men are created equal, that they are endowed by their Creator with certain unalienable Rights, "
            "that among these are Life, Liberty and the pursuit of Happiness.--That to secure these rights, Governments are instituted among Men, deriving their just powers from the consent of the governed, "
            "--That whenever any Form of Government becomes destructive of these ends, it is the Right of the People to alter or to abolish it, and to institute new Government, laying its foundation on such principles "
            "and organizing its powers in such form, as to them shall seem most likely to effect their Safety and Happiness.")
GRIEV = ["He has refused his Assent to Laws, the most wholesome and necessary for the public good.", "For cutting off our Trade with all parts of the world:", "For imposing Taxes on us without our Consent:"]
END = "That these United Colonies are, and of Right ought to be Free and Independent States"
SRC = 'Declaration of Independence, July 4, 1776. Transcription: National Archives, <a href="https://www.archives.gov/founding-docs/declaration-transcript" target="_blank" rel="noopener noreferrer">archives.gov</a>. Public domain.'


def lesson():
    P = C.Practicas()
    s1 = f"""<p>The GED RLA test always includes at least one text from <strong>America's founding documents</strong> or from the <strong>“Great American Conversation”</strong> that followed: speeches, letters, and essays about freedom, equality, and government. These texts are old, long, and formal, but they follow the same logic you have practiced: claim, reasons, evidence.</p>
<p>In 1776, the thirteen American colonies declared their independence from Great Britain. The <strong>Declaration of Independence</strong>, written mostly by Thomas Jefferson, is an <strong>argument</strong>: it explains <em>why</em> the colonies had the right to break away.</p>
{C.tabla("The structure of the Declaration", ["Part", "What it does"], [["1. Introduction", "Says the colonists owe the world an explanation."], ["2. Statement of principles (the famous part)", "States the beliefs about rights and government: the <strong>premises</strong> of the argument."],
        ["3. List of grievances", "Gives the <strong>evidence</strong>: 27 complaints against King George III."], ["4. Conclusion", "Declares the colonies free and independent states."]])}
{P("Check", "In argument terms, the list of grievances is the…", ["evidence", "claim", "counterclaim"], 0, {1: "The claim is independence.", 2: "No."}, "The complaints <strong>prove</strong> the king's abuses.")}"""

    s2 = f"""<p>Read the statement of principles. It is one long sentence; take it slowly, one part at a time.</p>
<div class="texto-lectura"><p>{PREAMBLE}</p></div>
<p class="nota-fina">{SRC}</p>
<p>{LN.listen(PREAMBLE.replace("--", " "), "Listen")}</p>
{C.tabla("In plain English", ["Original", "Meaning"], [["<em>self-evident</em>", "obvious; it needs no proof"], ["<em>endowed by their Creator with certain unalienable Rights</em>", "born with rights that can't be taken away"],
        ["<em>to secure these rights, Governments are instituted</em>", "governments are created to protect these rights"], ["<em>deriving their just powers from the consent of the governed</em>", "a government's power is fair only if the people agree to it"],
        ["<em>it is the Right of the People to alter or to abolish it</em>", "the people may change or end a government that destroys these rights"]])}
{LN.puente('''<p>Traducción del curso: «Sostenemos como evidentes estas verdades: que todos los hombres son creados iguales; que son dotados por su Creador de ciertos derechos inalienables; que entre estos están la vida, la libertad y la búsqueda de la felicidad; que para garantizar estos derechos se instituyen entre los hombres los gobiernos, que derivan sus poderes legítimos del consentimiento de los gobernados…». Fíjese en las mayúsculas del original (<em>Rights, Happiness</em>): en el inglés del siglo XVIII se ponían en muchos sustantivos importantes.</p>''')}
{P("Check", "According to the Declaration, where does a government get its fair power?", ["from the consent of the governed", "from the king", "from the army"], 0, {1: "The opposite.", 2: "No."}, "<em>deriving their just powers from the consent of the governed</em>.")}"""

    gr = "".join(f"<p>{g}</p>" for g in GRIEV)
    s3 = f"""<p>The argument works like a chain of logic: <strong>premise</strong> (a government that destroys rights may be replaced) + <strong>evidence</strong> (the king destroyed rights) = <strong>conclusion</strong> (we may replace his government). Here are three of the 27 grievances:</p>
<div class="texto-lectura">{gr}</div>
<p class="nota-fina">{SRC}</p>
<p>And the conclusion: <em>“{END}”</em></p>
{C.caja("tip", "Rhetorical techniques", "<p>Notice the <strong>repetition</strong>: almost every grievance begins with <em>He has…</em>. It builds a long list that feels heavier and heavier. The repetition makes the king seem guilty again and again. (Repetition and parallelism are techniques the GED asks about, standard R.6.4.)</p>")}
{C.caja("ojo", "Read in context", "<p>In 1776, “all men are created equal” did not include enslaved people, women, or Native Americans in practice. The next lessons show how later Americans used the Declaration's own words to demand that those rights apply to everyone.</p>")}
{P("Check", "<em>For imposing Taxes on us without our Consent</em> connects to which principle?", ["the consent of the governed", "the pursuit of happiness only", "trade with the world"], 0,
   {1: "Not the closest.", 2: "That is another grievance."}, "No taxes without the people's <strong>consent</strong>.")}"""

    sections = [("s1", "Why the founding documents matter", s1), ("s2", "The statement of principles", s2), ("s3", "Grievances and conclusion", s3)]
    homework = [("Plain English.", "Rewrite the statement of principles in your own words, in three or four sentences."), ("Grievance.", "Write a grievance about something unfair in your community in the style <em>He has…</em> or <em>They have…</em>."),
                ("Read more.", "Read the full Declaration on archives.gov. Choose two more grievances and explain them."), ("Connect.", "Which idea of the Declaration do you hear in the news today? Write a paragraph.")]
    quiz = [
        ("The Declaration of Independence is mainly…", ["an argument", "a story", "a law code"], 0, {1: "No.", 2: "That is the Constitution."}, "An <strong>argument</strong>."),
        ("Who wrote most of the Declaration?", ["Thomas Jefferson", "Abraham Lincoln", "George Washington"], 0, {1: "Later.", 2: "No."}, "<strong>Thomas Jefferson</strong>."),
        ("<em>self-evident</em> means…", ["obvious, needing no proof", "secret", "written by oneself"], 0, {1: "No.", 2: "No."}, "Obvious."),
        ("<em>unalienable rights</em> are rights that…", ["can't be taken away", "only citizens have", "the king gives"], 0, {1: "No.", 2: "No."}, "Can't be taken away."),
        ("According to the Declaration, governments are created to…", ["secure the people's rights", "collect taxes", "serve the king"], 0, {1: "No.", 2: "No."}, "To <strong>secure</strong> rights."),
        ("The list of grievances serves as…", ["evidence", "the conclusion", "the introduction"], 0, {1: "No.", 2: "No."}, "<strong>evidence</strong>."),
        ("What technique do the grievances use?", ["repetition", "rhyme", "dialogue"], 0, {1: "No.", 2: "No."}, "<strong>repetition</strong>: <em>He has…</em>"),
        ("<em>the consent of the governed</em> means…", ["the people agree to the government", "the king decides", "soldiers vote"], 0, {1: "No.", 2: "No."}, "The <strong>people agree</strong>."),
        ("What is the conclusion of the Declaration?", ["The colonies are free and independent states.", "The king is a good ruler.", "Taxes must go up."], 0, {1: "No.", 2: "No."}, "Independence."),
        ("In what year was the Declaration signed?", ["1776", "1787", "1863"], 0, {1: "The Constitution.", 2: "Gettysburg."}, "<strong>1776</strong>."),
    ]
    rows_r = [("Structure", "I know the four parts of the Declaration.", "Some.", "Not yet (<a href=\"#s1\">review section 1</a>)."),
              ("Principles", "I can explain the statement of principles in plain English.", "Part of it.", "Not yet (<a href=\"#s2\">review section 2</a>)."),
              ("Logic", "I can explain how the grievances support the conclusion.", "Sometimes.", "Not yet (<a href=\"#s3\">review section 3</a>).")]
    closing = "<p>Next: the <strong>Constitution</strong> and the <strong>Bill of Rights</strong>, the documents that built the government the Declaration called for.</p>"
    glossary = [("Grievance", "A complaint about something unfair."), ("Self-evident", "Obvious; needing no proof."), ("Unalienable", "Cannot be taken away."),
                ("Consent of the governed", "The people's agreement to be governed."), ("Premise", "A statement an argument is built on.")]
    connection = "<p>Topic 4 reads the documents that every GED test draws on. Today: the Declaration of Independence.</p><p><strong>What you need:</strong> your notebook, and time to read slowly.</p>"
    estd = LN.standards(["R.8.1", "R.8.6", "R.6.4", "R.4.1"])
    return C.pagina_leccion(N, LN.title(N), "The argument that started a nation.", ["Reading", "Founding documents", "Arguments"],
                            ["<strong>Describe</strong> the structure of the Declaration.", "<strong>Explain</strong> its statement of principles in plain English.", "<strong>Trace</strong> its argument from premise to evidence to conclusion."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("4-2", LN.title("4-2")), glossary, P)


def practice():
    b1 = K.mc([("<em>all men are created equal</em> means…", "all people have the same basic rights", ["all people have the same money", "all people look alike"], "Equal rights."),
               ("<em>to alter or to abolish it</em> means…", "to change it or end it", ["to obey it or praise it", "to tax it or sell it"], "<em>alter</em> = change; <em>abolish</em> = end."),
               ("<em>instituted</em> means…", "set up, created", ["destroyed", "ignored"], "Created."),
               ("<em>the pursuit of Happiness</em> means…", "the right to seek a good life", ["a law that forces people to smile", "a chase after the king"], "<em>pursuit</em> = trying to reach."),
               ("<em>destructive of these ends</em> means…", "working against these goals", ["at the end of the war", "building new roads"], "<em>ends</em> = goals."),
               ("<em>He has refused his Assent to Laws</em> means…", "The king would not approve laws.", ["The king wrote too many laws.", "The king obeyed every law."], "<em>assent</em> = approval.")], "Translate into plain English.")
    b2 = [K.order("The logic of the Declaration", "Put the steps of the argument in order.", ["People have rights that can't be taken away.", "Governments exist to protect those rights.", "If a government destroys those rights, the people may replace it.",
                                                                                              "The king has destroyed the colonists' rights (the grievances).", "So the colonies are free and independent states."]),
          K.order("The parts of the document", "Put the parts in order.", ["Introduction", "Statement of principles", "List of grievances", "Conclusion"])]
    kinds = ["premise (principle)", "evidence (grievance)", "conclusion"]
    items = [("all men are created equal", 0), ("For imposing Taxes on us without our Consent", 1), ("these United Colonies are… Free and Independent States", 2), ("Governments are instituted among Men", 0),
             ("For cutting off our Trade with all parts of the world", 1), ("He has refused his Assent to Laws", 1), ("it is the Right of the People to alter or to abolish it", 0)]
    b3 = K.labels([(f"<em>{s}</em>", k, f"<strong>{kinds[k]}</strong>.") for s, k in items], kinds, "Principle, proof, or decision?")
    return K.practice(N, [("plain", "In plain English", "Old words, clear meaning.", "om", b1), ("logic", "Follow the logic", "Put it in order.", "order", b2),
                          ("parts", "Premise, evidence, or conclusion?", "The chain of the argument.", "om", b3)])


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
