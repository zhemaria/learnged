# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 2 · Lesson 8.1 · Reading at work: emails, memos, and graphs.
The email, the memo, the company, and the graph data are SAMPLE DATA invented for this lesson (labeled on the page).
Use: python3 tools/build_rla2_8_1.py
"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C

LN.level(2)
N = "8-1"

EMAIL = """<div class="correo" role="region" aria-label="Sample work email">
<p class="co-h"><span class="co-l">From:</span> Linda Shaw, HR Manager</p><p class="co-h"><span class="co-l">To:</span> All warehouse staff</p>
<p class="co-h"><span class="co-l">Subject:</span> New time clock starts Monday, March 8</p>
<div class="co-b"><p>Hello everyone,</p>
<p>Starting <strong>Monday, March 8</strong>, we will use a new time clock. You will clock in and out with your <strong>badge</strong> instead of your PIN number.</p>
<p>Please pick up your new badge at the HR office <strong>by Friday, March 5</strong>. The office is open from 8 a.m. to 4 p.m. Bring a photo ID.</p>
<p>If you don't have your badge on Monday, you will need to sign a paper sheet with your supervisor, and your pay may be delayed.</p>
<p>Thank you,<br>Linda Shaw</p></div></div>"""

MEMO = """<div class="memo" role="region" aria-label="Sample memo">
<p class="memo-t">MEMORANDUM</p>
<p><strong>TO:</strong> Kitchen staff<br><strong>FROM:</strong> Mario Ruiz, Kitchen Manager<br><strong>DATE:</strong> April 12<br><strong>SUBJECT:</strong> Health inspection next week</p>
<hr><p>The city health inspector will visit our kitchen next week. We don't know the exact day.</p>
<p>Every shift, please:</p><ul><li>wash your hands often and wear gloves when you handle food;</li><li>label and date all food in the cooler;</li><li>keep the floors clean and dry.</li></ul>
<p>A good inspection keeps our restaurant open. Thank you for your hard work.</p></div>"""


def graph():
    data = [("Mon", 120), ("Tue", 95), ("Wed", 110), ("Thu", 140), ("Fri", 210), ("Sat", 260), ("Sun", 180)]
    aria = "Bar graph: customers per day at Lakeside Grocery, sample data. " + ", ".join(f"{d}: {v}" for d, v in data) + "."
    return C.grafica({"tipo": "barras", "xEtq": "Day", "yEtq": "Customers", "barras": [{"etq": d, "valor": v} for d, v in data]}, aria, y0=0, y1=300)


def lesson():
    P = C.Practicas()
    s1 = f"""<p>At work, you read short texts every day: emails, memos, schedules, and graphs. Read them with three questions in mind:</p>
<ol><li><strong>What is it about?</strong> (Look at the subject line.)</li><li><strong>What do I have to do?</strong></li><li><strong>By when?</strong></li></ol>
{EMAIL}
<p class="nota-fina">Sample email for this lesson: the company and the people are invented.</p>
{P("Check", "What do workers have to do?", ["Pick up a new badge at the HR office by Friday, March 5.", "Sign a paper sheet every day.", "Change their PIN number."], 0,
   {1: "That only happens if they don't have a badge.", 2: "The PIN won't be used anymore."}, "Pick up the <strong>badge</strong> by <strong>Friday, March 5</strong>.")}
{P("Check", "What happens if a worker doesn't have the badge on Monday?", ["They sign a paper sheet, and their pay may be delayed.", "They can't work.", "Nothing."], 0,
   {1: "The email gives another option.", 2: "Read the fourth paragraph."}, "A paper sheet, and <strong>pay may be delayed</strong>.")}"""

    s2 = f"""<p>A <strong>memo</strong> (memorandum) is a short message for the people inside a company. It always starts with four lines: <strong>TO, FROM, DATE, SUBJECT</strong>.</p>
{MEMO}
<p class="nota-fina">Sample memo for this lesson: the restaurant and the manager are invented.</p>
{C.caja("tip", "Read the top first", "<p>The SUBJECT line tells you the main idea. Then look for lists and bold words: they usually tell you what to do.</p>")}
{P("Check", "What is the memo's main idea?", ["The kitchen must be ready for a health inspection.", "The manager is leaving.", "The restaurant is closing."], 0,
   {1: "No.", 2: "The memo says a good inspection keeps it open."}, "The SUBJECT line: a <strong>health inspection</strong> is coming.")}
{P("Check", "Why don't they know the exact day?", ["The inspector didn't say which day.", "The manager forgot.", "It is a holiday."], 0,
   {1: "The memo doesn't say that.", 2: "No."}, "The memo says “<strong>We don't know the exact day</strong>,” so they must be ready every shift.")}"""

    s3 = f"""<p>Graphs show numbers as pictures. On a <strong>bar graph</strong>, the taller the bar, the bigger the number. Always read the <strong>title</strong>, the <strong>labels</strong> on each side, and the <strong>scale</strong> (the numbers on the side).</p>
<p><strong>Customers per day at Lakeside Grocery (one week)</strong></p>
{graph()}
<p class="nota-fina">Sample data for this lesson.</p>
{P("Check", "Which day had the most customers?", ["Saturday", "Friday", "Monday"], 0, {1: "Friday is tall, but one bar is taller.", 2: "Monday is low."}, "<strong>Saturday</strong>: about 260.")}
{P("Check", "Which day had the fewest customers?", ["Tuesday", "Sunday", "Thursday"], 0, {1: "Sunday is high.", 2: "Thursday is in the middle."}, "<strong>Tuesday</strong>: about 95.")}
{P("Check", "The manager wants more cashiers on the busiest days. Which days?", ["Friday and Saturday", "Monday and Tuesday", "Wednesday and Thursday"], 0,
   {1: "Those are the slowest days.", 2: "Those are in the middle."}, "<strong>Friday and Saturday</strong>, the tallest bars.")}"""

    s4 = f"""<p>On the GED test and at work, you often have to put <strong>text and graphics</strong> together. Read both, and check that they agree.</p>
{C.caja("tip", "Text + graph", "<p>If an email says “We are busiest at the end of the week,” look at the graph: do the tallest bars fall on Friday and Saturday? Yes. The graph <strong>supports</strong> the email.</p>")}
{LN.puente('''<p>Palabras de trabajo: <em>memo</em> = memorándum, circular; <em>HR (Human Resources)</em> = Recursos Humanos; <em>badge</em> = credencial, gafete; <em>clock in / clock out</em> = marcar la entrada y la salida; <em>shift</em> = turno; <em>supervisor</em> = supervisor, jefe inmediato; <em>pay may be delayed</em> = el pago puede retrasarse.</p>''')}
{P("Check", "An email says: “Sunday is our slowest day.” Does the graph support it?", ["No: Monday and Tuesday have fewer customers than Sunday.", "Yes: Sunday has the fewest customers."], 0, {},
   "<strong>No.</strong> Sunday had about 180 customers, more than Monday (120) and Tuesday (95).")}"""

    sections = [("s1", "Reading a work email", s1), ("s2", "Reading a memo", s2), ("s3", "Reading a bar graph", s3), ("s4", "Text and graph together", s4)]
    homework = [("Your inbox.", "Read three emails or messages from work, school, or the bank. For each one, write what it is about, what you have to do, and by when."),
                ("Write a memo.", "Write a short memo to your family about a new house rule, with TO, FROM, DATE, and SUBJECT."),
                ("Find a graph.", "Find a bar graph in a newspaper or online. Write its title and what the tallest bar shows."),
                ("Work words.", "Learn the work words of the bridge box: HR, badge, clock in, shift.")]
    quiz = [
        ("When you read a work email, ask…", ["What is it about? What do I have to do? By when?", "Who has the nicest signature?"], 0, {}, "<strong>About what, what to do, by when.</strong>"),
        ("Where do you find the topic of an email quickly?", ["the subject line", "the signature"], 0, {}, "The <strong>subject line</strong>."),
        ("What is the deadline for the new badge?", ["Friday, March 5", "Monday, March 8"], 0, {}, "<strong>Friday, March 5.</strong> Monday is when the clock starts."),
        ("A memo starts with…", ["TO, FROM, DATE, SUBJECT", "Dear friend"], 0, {}, "<strong>TO, FROM, DATE, SUBJECT.</strong>"),
        ("Who wrote the memo about the inspection?", ["Mario Ruiz, Kitchen Manager", "the health inspector"], 0, {}, "<strong>Mario Ruiz.</strong>"),
        ("On a bar graph, a taller bar means…", ["a bigger number", "a smaller number"], 0, {}, "A <strong>bigger number</strong>."),
        ("What should you read first on a graph?", ["the title and the labels", "only the tallest bar"], 0, {}, "The <strong>title and labels</strong>."),
        ("About how many customers came on Friday?", ["210", "120", "260"], 0, {1: "That's Monday.", 2: "That's Saturday."}, "About <strong>210</strong>."),
        ("<em>Clock in</em> means…", ["mark the time you start work", "fix the clock"], 0, {}, "<strong>Mark the time you start work.</strong>"),
        ("A graph supports a text when…", ["they show the same information", "the graph is colorful"], 0, {}, "When they <strong>agree</strong>."),
    ]
    rows_r = [
        ("Emails and memos", "I find the topic, the action, and the deadline.", "I find the topic but miss the deadline.", "I am not sure (<a href=\"#s1\">review section 1</a>)."),
        ("Bar graphs", "I read the title, labels, and scale, and compare bars.", "I compare bars but don't read the labels.", "Graphs confuse me (<a href=\"#s3\">review section 3</a>)."),
        ("Text and graph", "I check whether a graph supports a text.", "I need help to compare them.", "I read them separately (<a href=\"#s4\">review section 4</a>)."),
    ]
    closing = "<p>You can read the texts and graphs of work. Next, your <strong>final project</strong>: a paragraph about your community.</p>"
    glossary = [("Memo", "A short message for the people inside a company, with TO, FROM, DATE, SUBJECT."), ("Subject line", "The line that tells what an email or memo is about."),
                ("Bar graph", "A graph that shows numbers with bars."), ("Scale", "The numbers along the side of a graph.")]
    connection = ("<p>You can read informational texts and write paragraphs. Today you will read the texts of the workplace.</p><p><strong>What you need:</strong> your notebook.</p>")
    estd = LN.standards(["R.2.1", "R.2.7"])
    return C.pagina_leccion(N, LN.title(N), "What is it about, what do I do, and by when?", ["Reading", "Workplace texts"],
                            ["<strong>Read</strong> a work email and find the action and the deadline.", "<strong>Read</strong> a memo.",
                             "<strong>Read</strong> a bar graph.", "<strong>Check</strong> whether a graph supports a text."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("8-2", LN.title("8-2")), glossary, P)


# ---------------------------------------------------------------- practice
def bank_email():
    qs = [("What is the email about?", "a new time clock", ["a new manager", "a holiday party"]), ("When does the new clock start?", "Monday, March 8", ["Friday, March 5", "today"]),
          ("Where do you pick up the badge?", "at the HR office", ["at the front door", "from your supervisor"]), ("What should you bring?", "a photo ID", ["your PIN number", "a pen"]),
          ("What time does the HR office close?", "4 p.m.", ["8 a.m.", "noon"])]
    return [{"enun": f"{EMAIL}{q}", "ops": [ok] + w, "ok": 0, "pista": "Find the sentence in the email.", "exp": f"<strong>{ok}</strong>."} for q, ok, w in qs]


def bank_memo():
    qs = [("Who is the memo for?", "the kitchen staff", ["the customers", "the inspector"]), ("What should workers wear when they handle food?", "gloves", ["a hat", "a badge"]),
          ("What must be labeled and dated?", "the food in the cooler", ["the plates", "the menus"]), ("Why is a good inspection important?", "it keeps the restaurant open", ["it gives everyone a raise", "it changes the menu"])]
    return [{"enun": f"{MEMO}{q}", "ops": [ok] + w, "ok": 0, "pista": "Find the answer in the memo.", "exp": f"<strong>{ok}</strong>."} for q, ok, w in qs]


def bank_graph():
    g = graph()
    qs = [("Which day had about 140 customers?", "Thursday", ["Wednesday", "Sunday"]), ("How many more customers came on Saturday than on Friday?", "about 50", ["about 100", "about 10"]),
          ("Which two days were the slowest?", "Tuesday and Monday", ["Saturday and Friday", "Sunday and Thursday"]), ("About how many customers came on Sunday?", "180", ["260", "95"]),
          ("What does the graph show?", "customers per day at a grocery store", ["prices of food", "hours worked"])]
    return [{"enun": f"{g}{q}", "ops": [ok] + w, "ok": 0, "pista": "Read the title, the labels, and the scale.", "exp": f"<strong>{ok}</strong>."} for q, ok, w in qs]


def practice():
    mods = [
        ("email", "Read the email", C.om("m1", "About what, what to do, by when?")),
        ("memo", "Read the memo", C.om("m2", "TO, FROM, DATE, SUBJECT.")),
        ("graph", "Read the graph", C.om("m3", "Title, labels, scale.")),
    ]
    js = (C.js_datos("EM", bank_email()) + C.js_datos("ME", bank_memo()) + C.js_datos("GR", bank_graph()) +
          'creaBanco("m1", EM);\ncreaBanco("m2", ME);\ncreaBanco("m3", GR);\n')
    return C.pagina_practica(N, LN.title(N), "Three activities · the exercises change every time · two tries on each one", mods, js)


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
