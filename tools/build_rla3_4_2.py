# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 3 · Lesson 4.2 · Citing text evidence.
"Why Some Cities Are Planting More Trees" is written for this lesson. Facts about urban heat and trees follow the U.S. EPA,
"Using Trees and Vegetation to Reduce Heat Islands" (shade can make surfaces 20–45 °F cooler); stated in general terms.
Use: python3 tools/build_rla3_4_2.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
import rla34 as K

LN.level(3)
N = "4-2"

ART = ["(1) On a hot summer afternoon, a city street can feel much hotter than a park a few blocks away. Scientists call this the “heat island” effect. Dark roofs, roads, and parking lots absorb the sun's heat during the day and release it slowly at night.",
       "(2) Trees are one of the simplest ways to cool a neighborhood. According to the U.S. Environmental Protection Agency (EPA), shaded surfaces can be 20 to 45 degrees Fahrenheit cooler than surfaces in full sun. Trees also release water from their leaves, which cools the air around them.",
       "(3) Cooler streets are not just more comfortable. During heat waves, hospitals see more patients with heat-related illness, and older adults are at the greatest risk. Neighborhoods with fewer trees are often the ones that suffer most.",
       "(4) Planting trees is not free. A young tree must be watered for several years, and city crews must trim branches near power lines. Still, many city planners argue that the shade, cleaner air, and lower energy bills are worth the cost."]


def lesson():
    P = C.Practicas()
    s1 = f"""<p><strong>Evidence</strong> is the part of the text that proves an answer. On the GED you must often choose the sentence that <strong>best supports</strong> an idea, and in the essay you must quote or explain evidence from the texts.</p>
{K.text(ART, "Article written for this lesson. The temperature figure comes from the U.S. EPA, “Using Trees and Vegetation to Reduce Heat Islands.”", "Why Some Cities Are Planting More Trees")}
<p>{LN.listen(" ".join(ART), "Listen to the article")}</p>
{P("Check", "Which sentence best supports the idea that <strong>trees cool the air</strong>?", ["Trees also release water from their leaves, which cools the air around them.", "Planting trees is not free.", "Dark roofs, roads, and parking lots absorb the sun's heat."], 0,
   {1: "That is about cost.", 2: "That is about the cause of heat."}, "It says directly that trees <strong>cool the air</strong>.")}"""

    s2 = f"""<p>Strong evidence is <strong>specific</strong> and <strong>directly connected</strong> to the idea. Weak evidence is about the same topic but doesn't prove the point.</p>
{C.tabla("Strong or weak evidence for: “Heat is dangerous for some people.”", ["Evidence", "Strong or weak?"], [["<em>During heat waves, hospitals see more patients with heat-related illness, and older adults are at the greatest risk.</em>", "<strong>Strong</strong>: it shows danger and who is at risk."],
        ["<em>On a hot summer afternoon, a city street can feel much hotter than a park.</em>", "<strong>Weak</strong>: it is about heat, but not about danger."]])}
{C.caja("tip", "The “so what?” test", "<p>Read the evidence and ask: <em>So what? Does this prove the idea?</em> If you have to add a lot of your own explanation to connect it, it is probably weak.</p>")}
{P("Check", "Which is the strongest evidence that <strong>trees have costs</strong>?", ["A young tree must be watered for several years, and city crews must trim branches near power lines.", "Trees are one of the simplest ways to cool a neighborhood.", "Scientists call this the “heat island” effect."], 0,
   {1: "That is a benefit.", 2: "That is a definition."}, "Watering and trimming are <strong>costs</strong>.")}"""

    s3 = f"""<p>When you write about a text, introduce your evidence, give it, and explain it. Use these sentence starters:</p>
{C.tabla("How to cite evidence", ["Step", "Sentence starter"], [["Introduce", "<em>According to the article, …</em> · <em>The author states that …</em> · <em>In paragraph 2, …</em>"],
        ["Give (quote or paraphrase)", "<em>“shaded surfaces can be 20 to 45 degrees Fahrenheit cooler”</em> (quote: exact words in quotation marks) <br>or: <em>the EPA found that shade can lower surface temperatures by up to 45 degrees</em> (paraphrase: your words)"],
        ["Explain", "<em>This shows that …</em> · <em>This means that …</em> · <em>This proves …</em>"]])}
{C.ejemplo("A sentence with evidence", [("1", "<em>According to the article, trees are a simple way to cool a city.</em>"), ("2", "<em>The author cites the EPA, which found that “shaded surfaces can be 20 to 45 degrees Fahrenheit cooler than surfaces in full sun.”</em>"),
        ("3", "<em>This shows that planting trees could make hot neighborhoods safer in summer.</em>")])}
{LN.puente('''<p>«Citar» en inglés es <em>to quote</em> (copiar las palabras exactas, entre comillas) o <em>to cite</em> (mencionar la fuente). <em>Paraphrase</em> es decirlo con sus propias palabras. En el ensayo del GED se puede hacer cualquiera de las dos cosas, pero siempre hay que decir de qué texto sale la idea.</p>''')}
{P("Check", "Which phrase <strong>explains</strong> evidence?", ["This shows that…", "According to the article…", "In paragraph 3…"], 0, {1: "That introduces.", 2: "That introduces."}, "<strong>This shows that…</strong>")}"""

    sections = [("s1", "Read: an article about trees", s1), ("s2", "Strong and weak evidence", s2), ("s3", "Introduce, give, explain", s3)]
    homework = [("Three sentences.", "Write three sentences about the article, each with evidence: introduce, give, explain."), ("Quote and paraphrase.", "Choose one sentence from the article. Write it as a quote and as a paraphrase."),
                ("News.", "Read a short news article. Write its main idea and the best sentence that supports it."), ("Your block.", "Does your block have many trees? Write two sentences connecting the article to your neighborhood.")]
    quiz = [
        ("Evidence is…", ["the part of the text that proves an answer", "your opinion", "the title"], 0, {1: "It comes from the text.", 2: "No."}, "What <strong>proves</strong> the answer."),
        ("Strong evidence is…", ["specific and directly connected to the idea", "long", "about a different topic"], 0, {1: "Length doesn't matter.", 2: "No."}, "<strong>Specific</strong> and <strong>connected</strong>."),
        ("A quote uses…", ["the exact words in quotation marks", "your own words"], 0, {}, "The <strong>exact words</strong>."),
        ("A paraphrase uses…", ["your own words", "the exact words"], 0, {}, "Your <strong>own words</strong>."),
        ("Which phrase introduces evidence?", ["According to the text,", "This shows that", "In conclusion"], 0, {1: "That explains.", 2: "That ends."}, "<strong>According to the text,</strong>"),
        ("What is the “heat island” effect?", ["Cities are hotter than nearby green areas.", "Islands are hot.", "Trees make heat."], 0, {1: "No.", 2: "No."}, "Cities are <strong>hotter</strong>."),
        ("Which paragraph discusses the costs of trees?", ["paragraph 4", "paragraph 1", "paragraph 2"], 0, {1: "It introduces heat islands.", 2: "It is about cooling."}, "<strong>Paragraph 4</strong>."),
        ("Who is at the greatest risk in heat waves, according to the article?", ["older adults", "children", "city planners"], 0, {1: "Not stated.", 2: "No."}, "<strong>older adults</strong>."),
        ("Why should you explain your evidence?", ["to show how it proves your point", "to make the essay longer", "to change the topic"], 0, {1: "No.", 2: "No."}, "To show the <strong>connection</strong>."),
        ("The “so what?” test checks if evidence…", ["proves the idea", "is spelled right", "is long enough"], 0, {1: "No.", 2: "No."}, "If it <strong>proves</strong> the idea."),
    ]
    rows_r = [("Find evidence", "I find the sentence that best supports an idea.", "Sometimes.", "Not yet (<a href=\"#s1\">review section 1</a>)."),
              ("Strong or weak", "I can tell strong from weak evidence.", "Sometimes.", "Not yet (<a href=\"#s2\">review section 2</a>)."),
              ("Cite", "I introduce, give, and explain evidence in my writing.", "I do one or two steps.", "Not yet (<a href=\"#s3\">review section 3</a>).")]
    closing = "<p>You can prove what you say with evidence. Next: putting several pieces of evidence together to <strong>draw conclusions</strong>.</p>"
    glossary = [("Evidence", "Facts, details, or quotes from a text that prove a point."), ("Quote", "The exact words of a text, in quotation marks."),
                ("Paraphrase", "The idea of a text in your own words."), ("Cite", "To name the source of an idea.")]
    connection = "<p>You can make inferences. Today you will learn to prove them, and any answer, with evidence from the text.</p><p><strong>What you need:</strong> your notebook.</p>"
    estd = LN.standards(["R.8.2", "W.1", "R.2.5"])
    return C.pagina_leccion(N, LN.title(N), "Don't just say it. Prove it.", ["Reading", "Evidence", "Writing"],
                            ["<strong>Find</strong> the sentence that best supports an idea.", "<strong>Tell</strong> strong evidence from weak evidence.", "<strong>Introduce, give, and explain</strong> evidence in writing."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("4-3", LN.title("4-3")), glossary, P)


def practice():
    b1 = K.mc([("Which sentence best supports: <em>Cities can be hotter than parks.</em>", "On a hot summer afternoon, a city street can feel much hotter than a park a few blocks away.", ["Planting trees is not free, and young trees must be watered.", "Trees also release water from their leaves, which cools the air."], "Paragraph 1."),
               ("Which sentence best supports: <em>Some neighborhoods suffer more from heat.</em>", "Neighborhoods with fewer trees are often the ones that suffer most.", ["Scientists call this the “heat island” effect, and it is common.", "City crews must trim branches near power lines every year."], "Paragraph 3."),
               ("Which sentence best supports: <em>Shade makes a big difference.</em>", "Shaded surfaces can be 20 to 45 degrees Fahrenheit cooler than surfaces in full sun.", ["A young tree must be watered for several years before it grows.", "Dark roofs, roads, and parking lots absorb the sun's heat."], "The EPA figure."),
               ("Which sentence best supports: <em>Planners think trees are worth it.</em>", "Many city planners argue that the shade, cleaner air, and lower energy bills are worth the cost.", ["Planting trees is not free, and the city must pay for watering.", "During heat waves, older adults are at the greatest risk."], "Paragraph 4."),
               ("Which sentence best explains <em>why</em> cities get hot?", "Dark roofs, roads, and parking lots absorb the sun's heat during the day and release it slowly at night.", ["Trees are one of the simplest ways to cool a hot neighborhood in summer.", "Cooler streets are not just more comfortable; they are also safer."], "It gives the cause.")], "Go back to the article in the lesson.")
    claims = [("Claim: <em>The new bus line helps workers.</em>", "Since the line opened, the average commute to the industrial park dropped from 70 to 35 minutes.", ["The new buses are painted green and white, with the city's logo on the side.", "The mayor rode the bus on the first day and shook hands with the riders."]),
              ("Claim: <em>Reading to children helps them in school.</em>", "In the study, children who were read to every day knew more words when they started kindergarten.", ["Many children's books have bright pictures and big letters that kids enjoy.", "The library has a big children's room with soft chairs and a reading rug."]),
              ("Claim: <em>The clinic needs more staff.</em>", "Patients now wait an average of three hours to see a doctor.", ["The clinic was painted last year, inside and out.", "The clinic is on Fifth Street, near the bus stop."]),
              ("Claim: <em>Walking is good for health.</em>", "Doctors recommend at least 150 minutes of moderate activity, like brisk walking, each week.", ["Many people walk their dogs in the park every morning.", "Some shoes are made especially for long walks."]),
              ("Claim: <em>The factory polluted the river.</em>", "Tests found chemicals from the factory in water samples downstream, but not upstream.", ["The factory has 400 workers and runs three shifts a day, seven days a week.", "The river is 30 miles long and passes through four towns before the lake."])]
    b2 = K.mc([(f"{c} Which is the <strong>strongest</strong> evidence?", ok, bad, "Specific and directly connected.") for c, ok, bad in claims], "Use the “so what?” test.")
    kinds = ["introduces evidence", "gives evidence", "explains evidence"]
    items = [("According to the article,", 0), ("This shows that", 2), ("“shaded surfaces can be 20 to 45 degrees cooler”", 1), ("The author states that", 0), ("This means that", 2), ("In paragraph 3,", 0),
             ("older adults are at the greatest risk", 1), ("This proves that", 2)]
    b3 = K.labels([(f"What does this part do? <em>{s}</em>", k, f"<strong>{kinds[k]}</strong>.") for s, k in items], kinds, "Introduce → give → explain.")
    return K.practice(N, [("article", "Find the evidence", "In the article about trees.", "om", b1), ("strong", "Strongest evidence", "Specific and connected.", "om", b2),
                          ("steps", "Introduce, give, or explain?", "The three steps.", "om", b3)])


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
