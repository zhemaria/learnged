# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 3 · Lesson 7.2 · Strong and weak evidence: facts and opinions.
All examples are written for this lesson; numbers in the examples are invented.
Use: python3 tools/build_rla3_7_2.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
import rla34 as K

LN.level(3)
N = "7-2"


def lesson():
    P = C.Practicas()
    s1 = f"""<p>A <strong>fact</strong> can be proved true or false. An <strong>opinion</strong> tells what someone thinks, feels, or believes. Arguments use both, but evidence must be built on facts.</p>
{C.tabla("Fact or opinion?", ["Fact", "Opinion"], [["<em>The new stadium cost $600 million.</em>", "<em>The new stadium is a waste of money.</em>"], ["<em>The clinic is open until 8 p.m.</em>", "<em>The clinic has the friendliest nurses.</em>"],
        ["<em>Unemployment fell to 4% last year.</em>", "<em>The economy is doing great.</em>"]])}
{C.caja("tip", "Opinion words", "<p>Words like <em>best, worst, beautiful, terrible, should, I think, I feel, clearly, obviously, everyone knows</em> often signal an opinion. But be careful: a sentence can mix a fact and an opinion. <em>The $600 million stadium is a disaster</em> = fact ($600 million) + opinion (disaster).</p>")}
{P("Check", "Which is a fact?", ["The bridge is 2 miles long.", "The bridge is ugly.", "The bridge should be painted blue."], 0, {1: "That is a feeling.", 2: "That is a claim."}, "It can be <strong>measured</strong>.")}"""

    s2 = f"""<p>Evidence comes in several kinds. Some are stronger than others.</p>
{C.tabla("Kinds of evidence", ["Kind", "Example", "How strong?"], [["Statistics and data", "<em>Crashes at the corner went from 9 to 14 in one year.</em>", "Strong, if the source is reliable and the numbers are recent."],
        ["Expert opinion", "<em>The city's traffic engineer says a light would reduce crashes.</em>", "Strong, if the expert knows this field."],
        ["Research study", "<em>A study of 200 schools found…</em>", "Strong, if it is large and fair."], ["Example or story", "<em>Last month, a child was nearly hit.</em>", "Moving, but only one case."],
        ["Personal opinion or rumor", "<em>Everybody knows that corner is bad.</em>", "Weak: it can't be checked."]])}
{C.caja("ojo", "Questions to test evidence", "<ul><li><strong>Relevant?</strong> Does it really support this reason?</li><li><strong>Enough?</strong> Is it one case, or many?</li><li><strong>Reliable source?</strong> Who says it? Do they know? Do they gain something?</li><li><strong>Current?</strong> Is it recent enough?</li></ul>")}
{P("Check", "Which evidence is <strong>strongest</strong> that a diet works?", ["A study of 1,000 adults over two years", "A celebrity who says she lost weight", "A friend's cousin who tried it"], 0,
   {1: "One person, and she may be paid.", 2: "One person, and a rumor."}, "A large study over time.")}"""

    s3 = f"""<p>Some claims are <strong>supported</strong>: evidence holds them up. Others are <strong>unsupported</strong>: the author just says them. The GED asks you to tell them apart.</p>
{K.text(["<strong>(1)</strong> The city should replace the old buses. <strong>(2)</strong> The current buses are, on average, 17 years old, and the transit agency's own report shows that breakdowns have doubled since 2022. <strong>(3)</strong> New electric buses would also be much more comfortable. <strong>(4)</strong> Everyone agrees that our city deserves better."], "Paragraph written for this lesson; the numbers are invented.")}
{C.tabla("Supported or not?", ["Sentence", "Supported?"], [["(2) age and breakdowns", "✓ Supported: numbers from a named report."], ["(3) more comfortable", "✗ Unsupported: no evidence is given."],
        ["(4) Everyone agrees", "✗ Unsupported, and probably false: not everyone agrees with anything."]])}
{LN.puente('''<p>Expresiones para hablar de la evidencia en el ensayo: <em>The author provides strong evidence, such as…</em> (aporta pruebas sólidas, como…); <em>This claim is not supported by…</em> (esta afirmación no está respaldada por…); <em>The evidence is relevant but not sufficient</em> (pertinente, pero no suficiente).</p>''')}
{P("Check", "Why is sentence (4) weak?", ["It claims something about everyone with no evidence.", "It has a number.", "It is too short."], 0, {1: "It has no number.", 2: "Length is not the problem."}, "No evidence, and <em>everyone</em> is too broad.")}"""

    sections = [("s1", "Facts and opinions", s1), ("s2", "Kinds of evidence", s2), ("s3", "Supported and unsupported claims", s3)]
    homework = [("Ten sentences.", "Write five facts and five opinions about your city."), ("Rank.", "For the claim “Our school needs a new playground,” write one piece of evidence of each kind. Rank them from strongest to weakest."),
                ("Source check.", "Find an ad with a claim. Who is the source? What do they gain?"), ("Fix it.", "Rewrite sentence (3) of the bus paragraph so it is supported.")]
    quiz = [
        ("A fact…", ["can be proved true or false", "tells what someone feels"], 0, {}, "It can be <strong>proved</strong>."),
        ("Which is an opinion?", ["Summer is the best season.", "Summer starts in June."], 0, {}, "<strong>best</strong> = opinion."),
        ("Which word often signals an opinion?", ["obviously", "measured", "in 2020"], 0, {1: "Fact.", 2: "Fact."}, "<strong>obviously</strong>."),
        ("Which is the strongest evidence?", ["data from a large, recent study", "one person's story", "a rumor"], 0, {1: "Only one case.", 2: "Can't be checked."}, "A large, recent <strong>study</strong>."),
        ("An expert opinion is strong when…", ["the expert knows the field", "the expert is famous on TV", "the expert agrees with you"], 0, {1: "Not enough.", 2: "No."}, "The expert knows <strong>the field</strong>."),
        ("A single story as evidence is…", ["moving but only one case", "always the strongest", "always false"], 0, {1: "No.", 2: "No."}, "Only <strong>one case</strong>."),
        ("Relevant evidence…", ["really supports the reason", "is long", "is old"], 0, {1: "No.", 2: "No."}, "It <strong>connects</strong> to the reason."),
        ("<em>Everyone knows this is true.</em> is…", ["unsupported", "strong evidence"], 0, {}, "<strong>Unsupported</strong>."),
        ("In the bus paragraph, which sentence is supported?", ["sentence 2", "sentence 3", "sentence 4"], 0, {1: "No evidence.", 2: "No evidence."}, "Sentence 2: numbers from a report."),
        ("Why ask who the source is?", ["to see if they know and if they gain something", "to learn their age", "to find their address"], 0, {1: "No.", 2: "No."}, "Reliability."),
    ]
    rows_r = [("Fact and opinion", "I can tell facts from opinions.", "Sometimes.", "Not yet (<a href=\"#s1\">review section 1</a>)."),
              ("Kinds of evidence", "I can rank evidence from strong to weak.", "Sometimes.", "Not yet (<a href=\"#s2\">review section 2</a>)."),
              ("Supported claims", "I can tell supported from unsupported claims.", "Sometimes.", "Not yet (<a href=\"#s3\">review section 3</a>).")]
    closing = "<p>You can test evidence. Next lesson: arguments that <strong>sound</strong> good but use faulty reasoning, called fallacies.</p>"
    glossary = [("Fact", "A statement that can be proved true or false."), ("Opinion", "What someone thinks, feels, or believes."), ("Relevant", "Connected to the point."),
                ("Sufficient", "Enough to prove the point."), ("Reliable source", "A source that knows the topic and can be trusted.")]
    connection = "<p>You can find the parts of an argument. Today: is the evidence strong enough?</p><p><strong>What you need:</strong> your notebook.</p>"
    estd = LN.standards(["R.8.3", "R.8.4", "R.8.2"])
    return C.pagina_leccion(N, LN.title(N), "Not all evidence is equal.", ["Reading", "Arguments", "Evidence"],
                            ["<strong>Tell</strong> facts from opinions.", "<strong>Judge</strong> whether evidence is relevant, sufficient, and reliable.", "<strong>Tell</strong> supported from unsupported claims."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("7-3", LN.title("7-3")), glossary, P)


def practice():
    kinds = ["fact", "opinion"]
    items = [("The library opened in 1998.", 0), ("The library is the nicest building in town.", 1), ("Water boils at 212 degrees Fahrenheit at sea level.", 0), ("Tea tastes better than coffee.", 1),
             ("The bill passed with 52 votes.", 0), ("The bill is the worst law in years.", 1), ("Our rent went up by $75.", 0), ("Our landlord is greedy.", 1),
             ("The movie lasted two hours.", 0), ("The movie was too long.", 1)]
    b1 = K.labels([(f"<em>{s}</em>", k, f"<strong>{kinds[k]}</strong>.") for s, k in items], kinds, "Can it be checked?")
    b2 = K.mc([("Claim: <em>The new medicine is safe.</em> Strongest evidence:", "Tests on 5,000 patients found no serious side effects.", ["The company's ad says it is safe for the whole family.", "My neighbor took it for a month and felt fine."], "Large test."),
               ("Claim: <em>The bridge needs repairs.</em> Strongest evidence:", "State engineers rated it “poor” in last year's inspection.", ["It looks old, and the paint is peeling off.", "A driver said it feels shaky when trucks pass."], "Experts + recent inspection."),
               ("Claim: <em>This neighborhood is getting safer.</em> Strongest evidence:", "Police reports show crime fell 20% over three years.", ["People seem happier and more relaxed these days.", "A store owner on Main Street thinks it is safer now."], "Data over time."),
               ("Claim: <em>Reading to babies helps them learn words.</em> Strongest evidence:", "A study following 1,200 children found more words in those read to daily.", ["Babies like colorful books with big, simple pictures.", "A famous singer reads to her baby every night on TV."], "Large study."),
               ("Claim: <em>The factory pollutes the river.</em> Strongest evidence:", "Water tests downstream found the factory's chemicals; upstream tests did not.", ["The factory is very big and has a tall smokestack by the water.", "People say the river smells bad sometimes, especially in summer."], "Tests that compare.")], "Relevant, sufficient, reliable?")
    kinds3 = ["supported", "unsupported"]
    items3 = [("The school needs a nurse: last year, 340 students were sent home for health problems a nurse could have handled.", 0), ("The school needs a nurse because nurses are amazing.", 1),
              ("Prices are rising: a gallon of milk cost $3.20 in January and $3.90 in June at our store.", 0), ("Prices are rising, and everyone is angry about it.", 1),
              ("Bike lanes are safe: after they were added on Elm Street, crashes fell by a third.", 0), ("Bike lanes are obviously the future of transportation.", 1)]
    b3 = K.labels([(f"<em>{s}</em>", k, ("It gives specific evidence." if k == 0 else "It gives no real evidence.")) for s, k in items3], kinds3)
    return K.practice(N, [("fact", "Fact or opinion?", "Can it be checked?", "om", b1), ("strong", "The strongest evidence", "Use the four questions.", "om", b2),
                          ("supported", "Supported or unsupported?", "Is there evidence?", "om", b3)])


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
