# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 4 · Lesson 6.2 · Text and data: when numbers support or contradict.
The press release, the data, and the other examples are written for this lesson; the numbers are invented and labeled as such.
Use: python3 tools/build_rla4_6_2.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
import rla34 as K

LN.level(4)
N = "6-2"

PR = ["<strong>Press release · Riverside Transit Authority</strong>", "“Our new Express Line has been a tremendous success,” said Director Paula Kim. “Ridership has grown every single month since the line opened in January, and riders tell us they love the faster trips. The Express Line is proof that investing in transit pays off.”"]
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
RIDERS = [8.2, 9.5, 10.1, 9.8, 11.4, 12.0]


def lesson():
    P = C.Practicas()
    spec = {"tipo": "barras", "xEtq": "Month (this year)", "yEtq": "Weekday riders (thousands)", "barras": [{"etq": m, "valor": v} for m, v in zip(MONTHS, RIDERS)]}
    aria = "Bar graph of average weekday riders on the Express Line, in thousands: " + ", ".join(f"{m} {v}" for m, v in zip(MONTHS, RIDERS)) + "."
    s1 = f"""<p>GED passages are sometimes paired with a <strong>graph, table, or chart</strong>. The question is often: <em>Does the data support the text, or contradict it?</em> Read the press release, then the graph.</p>
{K.text(PR)}
{C.grafica(spec, aria, ancho=560, alto=320)}
<p class="nota-fina">Press release and data invented for this lesson.</p>
{P("Check", "Did ridership grow <strong>every single month</strong>?", ["No: it went down from March to April.", "Yes: it grew every month.", "The graph doesn't show months."], 0,
   {1: "Look at March (10.1) and April (9.8).", 2: "It does."}, "March 10.1 → April 9.8: a small <strong>drop</strong>. The data contradict that claim.")}"""

    s2 = f"""<p>The graph <strong>supports</strong> part of the text and <strong>contradicts</strong> another part:</p>
{C.tabla("Checking each claim", ["Claim in the text", "What the data show", "Verdict"], [["Ridership has grown overall.", "8.2 thousand in January → 12.0 thousand in June.", "✓ Supported"],
        ["It grew <em>every single month</em>.", "It dropped from March to April.", "✗ Contradicted"], ["Riders <em>love the faster trips</em>.", "The graph shows only numbers of riders, not opinions or trip times.", "? Not addressed by the data"],
        ["The line <em>is proof</em> that investing pays off.", "Six months of ridership doesn't show costs or long-term results.", "? Goes beyond the data"]])}
{C.caja("ojo", "Three possible answers", "<p>Data can <strong>support</strong> a claim, <strong>contradict</strong> it, or <strong>not address</strong> it at all. Many GED wrong answers say the data “prove” something they don't even measure.</p>")}
{P("Check", "Does the graph tell us whether riders like the trips?", ["No: it shows only how many ride.", "Yes: more riders means they love it.", "Yes: the bars are tall."], 0,
   {1: "That is an assumption.", 2: "Height shows numbers only."}, "The data <strong>don't address</strong> opinions.")}"""

    s3 = f"""<p>When you read data, check:</p>
<ul><li>the <strong>title</strong> and the <strong>labels</strong> on each axis (what is measured, in what units),</li><li>the <strong>time period</strong>,</li><li>the <strong>source</strong> (who collected the data?),</li><li>the <strong>scale</strong>: does the axis start at zero? A cut axis can make small changes look big.</li></ul>
{C.caja("tip", "Who is speaking?", "<p>A press release is written by the organization about itself. It has a reason to present good news. That doesn't make it false, but it is a reason to check the numbers.</p>")}
{LN.puente('''<p>Vocabulario de gráficas: <em>ridership</em> = número de pasajeros; <em>axis</em> (plural <em>axes</em>) = eje; <em>trend</em> = tendencia; <em>increase / decrease</em> = aumento / disminución; <em>overall</em> = en general; <em>press release</em> = comunicado de prensa.</p>''')}
{P("Check", "What is the overall <strong>trend</strong> from January to June?", ["an increase", "a decrease", "no change"], 0, {1: "8.2 → 12.0.", 2: "It changed."}, "An overall <strong>increase</strong>, with one small dip.")}"""

    sections = [("s1", "A text and a graph", s1), ("s2", "Support, contradict, or not address", s2), ("s3", "How to read data critically", s3)]
    homework = [("News graph.", "Find a graph in a news article. Does the text say anything the graph doesn't show?"), ("Check a claim.", "Find an ad that uses a number. What would you need to know to trust it?"),
                ("Rewrite.", "Rewrite the press release so every claim is supported by the graph."), ("Draw.", "Make a bar graph of something you track (hours of study, spending).")]
    quiz = [
        ("Data can… a claim.", ["support, contradict, or not address", "only support", "only prove"], 0, {1: "Not only.", 2: "No."}, "Three possibilities."),
        ("In the graph, which month had the most riders?", ["June", "January", "April"], 0, {1: "Fewest.", 2: "No."}, "<strong>June</strong>: 12.0 thousand."),
        ("Between which months did ridership drop?", ["March and April", "May and June", "January and February"], 0, {1: "It rose.", 2: "It rose."}, "10.1 → 9.8."),
        ("The claim <em>grew every single month</em> is…", ["contradicted by the data", "supported by the data"], 0, {}, "One month dropped."),
        ("The claim <em>riders love the faster trips</em> is…", ["not addressed by the data", "proved by the data"], 0, {}, "The graph shows numbers only."),
        ("Why check who wrote a press release?", ["The organization has a reason to share good news.", "Press releases are always false."], 0, {}, "Possible bias."),
        ("What should you check on a graph's axes?", ["what is measured and the units", "the color of the bars"], 0, {}, "Labels and units."),
        ("A cut axis (not starting at zero) can…", ["make small changes look big", "make the graph more accurate"], 0, {}, "It can exaggerate."),
        ("<em>trend</em> means…", ["the general direction of change", "the highest value", "the title"], 0, {1: "No.", 2: "No."}, "General direction."),
        ("<em>ridership</em> means…", ["the number of riders", "a kind of ticket"], 0, {}, "Number of riders."),
    ]
    rows_r = [("Compare", "I check each claim against the data.", "Some claims.", "Not yet (<a href=\"#s1\">review section 1</a>)."),
              ("Verdicts", "I can say supported, contradicted, or not addressed.", "Sometimes.", "Not yet (<a href=\"#s2\">review section 2</a>)."),
              ("Critical reading", "I check labels, period, source, and scale.", "Some.", "Not yet (<a href=\"#s3\">review section 3</a>).")]
    closing = "<p>Next: two arguments on opposite sides, and how to decide which is <strong>better supported</strong>: the heart of the GED essay.</p>"
    glossary = [("Trend", "The general direction of change in data."), ("Axis", "A line on a graph that shows what is measured."), ("Press release", "A statement an organization writes about itself for the news."),
                ("Not addressed", "The data say nothing about the claim.")]
    connection = "<p>You compared two passages. Today: a text and a graph. Do they agree?</p><p><strong>What you need:</strong> your notebook.</p>"
    estd = LN.standards(["R.7.2", "R.8.3", "R.8.4", "R.9.1/R.7.1"])
    return C.pagina_leccion(N, LN.title(N), "Check the claim against the numbers.", ["Reading", "Data", "Paired texts"],
                            ["<strong>Compare</strong> a text with a graph.", "<strong>Decide</strong> whether data support, contradict, or don't address a claim.", "<strong>Read</strong> data critically."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("6-3", LN.title("6-3")), glossary, P)


def practice():
    kinds = ["supported", "contradicted", "not addressed"]
    base = "Table: <em>Clinic patients per month — Jan 410, Feb 455, Mar 520, Apr 610.</em> Claim: "
    items = [(base + "<em>More patients came each month.</em>", 0), (base + "<em>Patients were happier in April.</em>", 2), (base + "<em>Fewer patients came in March than in January.</em>", 1),
             (base + "<em>The clinic served over 600 patients in April.</em>", 0), (base + "<em>The wait times got shorter.</em>", 2), (base + "<em>February was the busiest month.</em>", 1)]
    b1 = K.labels([(s, k, f"<strong>{kinds[k]}</strong>.") for s, k in items], kinds, "Does the table measure this? Do the numbers agree?")
    b2 = K.mc([("A text says <em>prices doubled</em>. The table shows $4.00 → $6.00. The data…", "contradict the claim (that is a 50% increase)", ["support the claim, because the price went up", "don't address prices, only the number of sales"], "6 is not double 4."),
               ("A text says <em>most students passed</em>. The data: 18 of 30 passed. The data…", "support the claim (60%)", ["contradict it", "don't address it"], "18/30 = 60%: most."),
               ("A text says <em>the program made students happier</em>. The data show attendance only. The data…", "don't address happiness", ["prove it", "contradict it"], "Different measure."),
               ("A text says <em>crime fell sharply</em>. The graph's axis starts at 980 and shows 1,000 → 990. The best response:", "The drop is only 1%; the axis makes it look bigger.", ["Crime fell sharply, just as the text says.", "Crime went up, so the text is completely false."], "Check the scale.")], "Check the numbers yourself.")
    b3 = K.mc([("Which is a question to ask about a graph?", "Who collected the data?", ["What color is the graph?", "How long is the article?"], "Source."),
               ("Why might a press release be one-sided?", "The organization wants to look good.", ["It is written by a judge.", "It has a graph."], "Purpose and bias."),
               ("The graph covers January to June. Can it show the yearly trend?", "No, only six months.", ["Yes, completely.", "Only in winter."], "Time period."),
               ("What does a graph's title tell you?", "what the data are about", ["who will win", "the author's opinion"], "Read titles first.")], "Read data critically.")
    return K.practice(N, [("table", "Supported, contradicted, or not addressed?", "A table of patients.", "om", b1), ("numbers", "Check the numbers", "Do the math.", "om", b2),
                          ("critical", "Read data critically", "Source, period, scale.", "om", b3)])


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
