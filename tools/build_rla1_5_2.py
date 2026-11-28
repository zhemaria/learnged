# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 1 · Lesson 5.2 · Schedules and calendars.
The bus schedule, work schedule, and calendar are SAMPLE DATA made for this lesson (labeled on the page).
Use: python3 tools/build_rla1_5_2.py
"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C

LN.level(1)
N = "5-2"

STOPS = ["Main St. & 1st Ave.", "City Hall", "Lincoln Hospital", "Truman Mall"]
TRIPS = [["6:15", "6:25", "6:40", "6:55"], ["7:00", "7:10", "7:25", "7:40"], ["7:45", "7:55", "8:10", "8:25"], ["8:30", "8:40", "8:55", "9:10"],
         ["12:00", "12:10", "12:25", "12:40"], ["5:15", "5:25", "5:40", "5:55"]]
AMPM = ["a.m.", "a.m.", "a.m.", "a.m.", "p.m.", "p.m."]
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
SHIFT = {"Ana": ["7 a.m.–3 p.m.", "7 a.m.–3 p.m.", "OFF", "7 a.m.–3 p.m.", "7 a.m.–3 p.m.", "9 a.m.–1 p.m.", "OFF"],
         "Luis": ["OFF", "3 p.m.–11 p.m.", "3 p.m.–11 p.m.", "3 p.m.–11 p.m.", "OFF", "3 p.m.–11 p.m.", "3 p.m.–11 p.m."],
         "Rosa": ["11 p.m.–7 a.m.", "11 p.m.–7 a.m.", "11 p.m.–7 a.m.", "OFF", "OFF", "11 p.m.–7 a.m.", "11 p.m.–7 a.m."]}
# December 2026 starts on a Tuesday
EVENTS = {3: "Dentist 10:30 a.m.", 8: "Rent due", 11: "Parent–teacher meeting 4 p.m.", 15: "Payday", 18: "Class party", 24: "Store closes early", 25: "Christmas Day · store closed", 31: "Payday"}


def bus_table():
    head = "".join(f'<th scope="col">{s}</th>' for s in STOPS)
    body = "".join(f'<tr>{"".join(f"<td>{t} {ap}</td>" for t in trip)}</tr>' for trip, ap in zip(TRIPS, AMPM))
    return (f'<div class="tabla-scroll" role="region" tabindex="0" aria-label="Bus schedule (table you can scroll sideways)"><table class="tabla-trad horario">'
            f'<caption>Route 12 · Main Street · Weekdays (Monday to Friday) · northbound</caption><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>')


def shift_table():
    head = "".join(f'<th scope="col">{d[:3]}</th>' for d in DAYS)
    body = "".join(f'<tr><th scope="row">{n}</th>{"".join(f"<td>{s}</td>" for s in sh)}</tr>' for n, sh in SHIFT.items())
    return (f'<div class="tabla-scroll" role="region" tabindex="0" aria-label="Work schedule (table you can scroll sideways)"><table class="tabla-trad horario">'
            f'<caption>Lincoln Hospital · Housekeeping · Week of December 7, 2026</caption><thead><tr><th scope="col">Name</th>{head}</tr></thead><tbody>{body}</tbody></table></div>')


def calendar():
    cells = [""] * 2 + [str(d) for d in range(1, 32)]
    while len(cells) % 7:
        cells.append("")
    rows = []
    for i in range(0, len(cells), 7):
        tds = []
        for c in cells[i:i + 7]:
            if not c:
                tds.append("<td></td>")
            else:
                ev = EVENTS.get(int(c))
                tds.append(f'<td><span class="cal-d">{c}</span>{f"<span class=cal-e>{ev}</span>" if ev else ""}</td>')
        rows.append("<tr>" + "".join(tds) + "</tr>")
    head = "".join(f'<th scope="col">{d[:3]}</th>' for d in ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"])
    return (f'<div class="tabla-scroll" role="region" tabindex="0" aria-label="Calendar (table you can scroll sideways)"><table class="calendario">'
            f'<caption>December 2026 · Ana\'s calendar</caption><thead><tr>{head}</tr></thead><tbody>{"".join(rows)}</tbody></table></div>')


def lesson():
    P = C.Practicas()
    s1 = f"""<p>Schedules and calendars use <strong>short words, numbers, and abbreviations</strong>. Learn these and you can read almost any of them:</p>
{C.tabla("Time words and abbreviations", ["You see…", "It means…"], [
        ["<strong>a.m.</strong>", "from midnight to noon: the morning (7:00 a.m. = 7 in the morning)"], ["<strong>p.m.</strong>", "from noon to midnight: afternoon and night (7:00 p.m. = 7 at night)"],
        ["<strong>noon</strong> · <strong>midnight</strong>", "12:00 p.m. (the middle of the day) · 12:00 a.m. (the middle of the night)"],
        ["<strong>Mon, Tue, Wed, Thu, Fri, Sat, Sun</strong>", "the days of the week, shortened"], ["<strong>Jan, Feb, Mar, Apr…, Dec</strong>", "the months, shortened"],
        ["<strong>weekdays</strong> · <strong>weekends</strong>", "Monday to Friday · Saturday and Sunday"], ["<strong>daily</strong>", "every day"],
        ["<strong>every other week</strong>", "one week yes, one week no"], ["<strong>12/15/2026</strong>", "December 15, 2026 (month / day / year)"]])}
{LN.puente('''<p>Dos diferencias importantes con lo que se usa en América Latina y España:</p>
<ul>
<li><strong>Las fechas van con el mes primero</strong>: <em>12/05/2026</em> en EE. UU. es el <strong>5 de diciembre</strong>, no el 12 de mayo. En formularios del gobierno, de la escuela o del médico, escriba siempre <em>mes/día/año</em> (MM/DD/YYYY).</li>
<li><strong>La hora se dice con a.m. y p.m.</strong>, no con las 24 horas: las 15:00 son las <em>3:00 p.m.</em>, y las 23:00, las <em>11:00 p.m.</em></li>
</ul>
<p>Además, en EE. UU. la semana del calendario suele empezar en <strong>domingo</strong>, no en lunes.</p>''')}
{P("Check", "In the United States, what date is <strong>03/04/2027</strong>?", ["March 4, 2027", "April 3, 2027"], 0, {}, "Month first: <strong>March 4, 2027</strong>.")}
{P("Check", "Your class is at <strong>6:30 p.m.</strong> When is it?", ["in the evening", "in the morning"], 0, {}, "p.m. is from noon to midnight: <strong>in the evening</strong>.")}"""

    s2 = f"""<p>A bus or train schedule is a <strong>table</strong>. Each <strong>column</strong> is a stop. Each <strong>row</strong> is one bus, one trip. To find when a bus gets to a stop, follow its row across.</p>
{bus_table()}
<p class="nota-fina">Sample data for this lesson: Route 12 and its times are invented.</p>
{C.ejemplo("You need to be at Lincoln Hospital by 8:00 a.m. Which bus do you take from Main St. & 1st Ave.?", [
        ("1", "Look in the <strong>Lincoln Hospital</strong> column for a time <strong>before</strong> 8:00 a.m.: 6:40 and 7:25 a.m."),
        ("2", "7:25 is the latest one that still gets there before 8:00."), ("3", "Follow that row back to the first column: the bus leaves Main St. & 1st Ave. at <strong>7:00 a.m.</strong>")])}
{C.caja("ojo", "Read the top line", "<p>The caption says <strong>Weekdays</strong>. On Saturday and Sunday, this schedule does not work: look for the weekend schedule. Always check the days, the route number, and the direction (northbound = going north).</p>")}
{P("Check", "The 12:00 p.m. bus leaves Main St. & 1st Ave. When does it get to Truman Mall?", ["12:40 p.m.", "12:25 p.m.", "12:10 p.m."], 0,
   {1: "12:25 is Lincoln Hospital. Keep going across the row.", 2: "12:10 is City Hall."}, "Follow the row to the last column: <strong>12:40 p.m.</strong>")}
{P("Check", "How long does the trip from Main St. & 1st Ave. to Truman Mall take?", ["40 minutes", "15 minutes", "1 hour"], 0,
   {1: "15 minutes is between two stops.", 2: "Subtract: 6:55 − 6:15."}, "6:15 to 6:55 = <strong>40 minutes</strong>.")}"""

    s3 = f"""<p>At many jobs, the <strong>work schedule</strong> is posted every week. Find your <strong>name</strong> (row), then your <strong>day</strong> (column). <strong>OFF</strong> means you don't work that day.</p>
{shift_table()}
<p class="nota-fina">Sample data for this lesson: the workers and the shifts are invented.</p>
{C.caja("tip", "Night shifts cross midnight", "<p>Rosa works <strong>11 p.m.–7 a.m.</strong> Her Monday shift starts Monday night and ends <strong>Tuesday morning</strong>. When a shift crosses midnight, the end time is the next day.</p>")}
{P("Check", "What days is Ana <strong>off</strong>?", ["Wednesday and Sunday", "Monday and Friday", "Saturday and Sunday"], 0,
   {1: "Look for OFF in Ana's row.", 2: "On Saturday Ana works 9 a.m.–1 p.m."}, "<strong>Wednesday and Sunday</strong>.")}
{P("Check", "How many hours is Luis's shift?", ["8 hours", "3 hours", "11 hours"], 0, {1: "3 is when he starts.", 2: "11 is when he ends."}, "3 p.m. to 11 p.m. = <strong>8 hours</strong>.")}"""

    s4 = f"""<p>A <strong>calendar</strong> shows the days of a month in rows of weeks. Many people write their appointments and due dates in it. This is Ana's calendar for December:</p>
{calendar()}
<p class="nota-fina">Sample data for this lesson. The days of the week match the real December 2026.</p>
{P("Check", "On what day of the week is the rent due?", ["Tuesday", "Monday", "Wednesday"], 0, {1: "Find the 8th, then go up to the top of its column.", 2: "Find the 8th, then go up to the top of its column."}, "December 8 is a <strong>Tuesday</strong>.")}
{P("Check", "How many paydays does Ana have in December?", ["2", "1", "4"], 0, {1: "Look for every “Payday” in the calendar.", 2: "Count again."}, "<strong>2</strong>: December 15 and December 31.")}
{P("Check", "Is the store open on December 25?", ["No, it is closed.", "Yes, all day.", "Yes, but it closes early."], 0,
   {1: "Read the note on the 25th.", 2: "Closing early is on the 24th."}, "<strong>No</strong>: Christmas Day · store closed.")}"""

    sections = [("s1", "Time words and dates", s1), ("s2", "A bus schedule", s2), ("s3", "A work schedule", s3), ("s4", "A calendar", s4)]
    homework = [("Your schedule.", "Write your week: what you do each day and at what time, with a.m. and p.m."),
                ("Real schedule.", "Find the schedule of a bus or train you use (on paper or online). When does it pass your stop on weekdays? And on Sunday?"),
                ("Dates.", "Write these dates the U.S. way (MM/DD/YYYY): your birthday, today, and New Year's Day 2027."),
                ("Next month.", "Make a calendar for next month and write three appointments or due dates.")]
    quiz = [
        ("8:00 p.m. is…", ["at night", "in the morning"], 0, {}, "p.m. = afternoon and night: <strong>8 at night</strong>."),
        ("What time is <strong>noon</strong>?", ["12:00 p.m.", "12:00 a.m.", "1:00 p.m."], 0, {1: "That is midnight.", 2: "Noon is the middle of the day."}, "<strong>12:00 p.m.</strong>"),
        ("In the U.S., what date is <strong>10/02/2026</strong>?", ["October 2, 2026", "February 10, 2026"], 0, {}, "Month first: <strong>October 2</strong>."),
        ("How do you write <strong>May 9, 2027</strong> on a U.S. form?", ["05/09/2027", "09/05/2027"], 0, {}, "<strong>05/09/2027</strong>: month / day / year."),
        ("Which days are <strong>weekdays</strong>?", ["Monday to Friday", "Saturday and Sunday", "every day"], 0, {1: "Those are the weekend.", 2: "That is daily."}, "<strong>Monday to Friday</strong>."),
        ("On the bus schedule, each <strong>row</strong> is…", ["one bus trip", "one stop", "one day"], 0, {1: "Each column is a stop.", 2: "The whole table is for weekdays."}, "One <strong>bus trip</strong>."),
        ("The 7:45 a.m. bus leaves Main St. & 1st Ave. When does it reach City Hall?", ["7:55 a.m.", "8:10 a.m.", "8:25 a.m."], 0, {1: "That is Lincoln Hospital.", 2: "That is Truman Mall."}, "<strong>7:55 a.m.</strong>"),
        ("On the work schedule, <strong>OFF</strong> means…", ["no work that day", "work all day", "the office is closed"], 0, {1: "It is the opposite.", 2: "It is about the worker, not the office."}, "<strong>No work</strong> that day."),
        ("Rosa's Monday shift is 11 p.m.–7 a.m. When does it end?", ["Tuesday morning", "Monday morning", "Monday night"], 0, {1: "It starts Monday night.", 2: "It starts at night and ends in the morning."}, "It ends <strong>Tuesday morning</strong>."),
        ("“Every other week” means…", ["one week yes, one week no", "every week", "twice a week"], 0, {1: "That would be weekly.", 2: "That is two times in one week."}, "<strong>One week yes, one week no</strong>."),
    ]
    rows_r = [
        ("Time words and dates", "I read a.m., p.m., abbreviations, and U.S. dates.", "I mix up the order of month and day sometimes.", "I am not sure (<a href=\"#s1\">review section 1</a>)."),
        ("Schedules", "I find times by following rows and columns.", "I find them, but slowly.", "Tables confuse me (<a href=\"#s2\">review section 2</a>)."),
        ("Calendars", "I find dates and days of the week on a calendar.", "I need time to find the day.", "I can't read a calendar yet (<a href=\"#s4\">review section 4</a>)."),
    ]
    closing = "<p>You can read the schedules and calendars that organize your week. Next you will read <strong>notices and forms</strong>: messages from school, work, or your landlord, and the forms you fill out everywhere.</p>"
    glossary = [("Schedule", "A table that shows times: when a bus comes, when you work."), ("a.m. / p.m.", "Before noon / after noon."), ("Shift", "The hours a person works in one day."),
                ("Weekdays", "Monday to Friday."), ("Due", "The day something must be paid or turned in.")]
    connection = ("<p>You can read labels. Today you will read tables with times and dates: bus schedules, work schedules, and calendars.</p>"
                  "<p><strong>What you need:</strong> your notebook and a pencil to follow rows and columns.</p>")
    estd = LN.standards(["R.2.1", "R.2.7"], fund=["RF.4"])
    return C.pagina_leccion(N, LN.title(N), "When, where, and how long: read the schedule.", ["Reading", "Everyday texts"],
                            ["<strong>Read</strong> time words, abbreviations, and U.S. dates.", "<strong>Find</strong> times on a bus schedule.",
                             "<strong>Read</strong> a work schedule.", "<strong>Find</strong> dates and events on a calendar."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("5-3", LN.title("5-3")), glossary, P)


# ---------------------------------------------------------------- practice
def bank_bus():
    b = []
    rnd = random.Random(2)
    for i, (trip, ap) in enumerate(zip(TRIPS, AMPM)):
        for j in range(1, 4):
            ok = f"{trip[j]} {ap}"
            others = rnd.sample([f"{t} {ap}" for t in trip if t != trip[j]], 2)
            b.append({"enun": f'{bus_table()}The bus leaves {STOPS[0]} at <strong>{trip[0]} {ap}</strong> When does it get to <strong>{STOPS[j]}</strong>?',
                      "ops": [ok] + others, "ok": 0, "pista": "Find the row that starts with that time. Follow it across to the right column.", "exp": f"<strong>{ok}</strong>."})
    return b


def bank_shift():
    b = []
    for n, sh in SHIFT.items():
        for k, d in enumerate(DAYS):
            ok = sh[k]
            others = [x for x in ["OFF", "7 a.m.–3 p.m.", "3 p.m.–11 p.m.", "11 p.m.–7 a.m.", "9 a.m.–1 p.m."] if x != ok]
            others = random.Random(n + d).sample(others, 2)
            b.append({"enun": f'{shift_table()}What is <strong>{n}</strong>\'s schedule on <strong>{d}</strong>?', "ops": [ok] + others, "ok": 0,
                      "pista": "Find the name (row), then the day (column).", "exp": f"{n} on {d}: <strong>{ok}</strong>."})
    return b[::2]


def bank_date():
    months = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
    b = []
    rnd = random.Random(4)
    for _ in range(14):
        m, d = rnd.randint(1, 12), rnd.randint(1, 12)
        if m == d:
            d = (d % 12) + 1
        y = rnd.choice([2026, 2027])
        txt = f"{m:02d}/{d:02d}/{y}"
        b.append({"enun": f"In the United States, what date is <strong>{txt}</strong>?", "ops": [f"{months[m - 1]} {d}, {y}", f"{months[d - 1]} {m}, {y}"], "ok": 0,
                  "exp": f"Month first: <strong>{months[m - 1]} {d}, {y}</strong>."})
    return b


def bank_time():
    items = [("7:30 a.m.", "in the morning"), ("2:00 p.m.", "in the afternoon"), ("9:00 p.m.", "at night"), ("6:00 a.m.", "in the morning"), ("4:45 p.m.", "in the afternoon"),
             ("11:00 p.m.", "at night"), ("10:15 a.m.", "in the morning"), ("8:30 p.m.", "at night"), ("1:00 p.m.", "in the afternoon"), ("5:30 a.m.", "in the morning")]
    labels = ["in the morning", "in the afternoon", "at night"]
    return [{"enun": f"When is <strong>{t}</strong>?", "ops": labels, "ok": labels.index(w), "enOrden": True, "pista": "a.m. is before noon; p.m. is after noon. Late p.m. hours are night.",
             "exp": f"<strong>{t}</strong> is {w}."} for t, w in items]


def practice():
    mods = [
        ("bus", "Read the bus schedule", C.om("m1", "Find the row, then follow it across.")),
        ("shifts", "Read the work schedule", C.om("m2", "Find the name, then the day.")),
        ("dates", "U.S. dates", C.om("m3", "Month / day / year.")),
        ("times", "a.m. and p.m.", C.om("m4", "Morning, afternoon, or night?")),
    ]
    js = (C.js_datos("BU", bank_bus()) + C.js_datos("SH", bank_shift()) + C.js_datos("DA", bank_date()) + C.js_datos("TI", bank_time()) +
          'creaBanco("m1", BU);\ncreaBanco("m2", SH);\ncreaBanco("m3", DA);\ncreaBanco("m4", TI);\n')
    return C.pagina_practica(N, LN.title(N), "Four activities · the exercises change every time · two tries on each one", mods, js)


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
