# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 1 · Lesson 5.3 · Notices and forms.
All notices, people, addresses, and phone numbers are invented for this lesson (555 numbers).
Use: python3 tools/build_rla1_5_3.py
"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C

LN.level(1)
N = "5-3"

NOTICE_1 = """<div class="aviso-papel"><p class="av-t">NOTICE TO ALL RESIDENTS</p>
<p><strong>Water Shut-Off</strong></p>
<p>The water will be turned off in the whole building on <strong>Thursday, December 10</strong>, from <strong>9:00 a.m. to 1:00 p.m.</strong> A plumber will fix a broken pipe in the basement.</p>
<p>Please fill some bottles or pots with water the night before. Do not use the washing machines in the laundry room during these hours.</p>
<p>We are sorry for the trouble. Questions? Call the building office at (555) 010-0147.</p>
<p>— Oak Park Apartments Management</p></div>"""

NOTICE_2 = """<div class="aviso-papel"><p class="av-t">Washington Elementary School</p>
<p><strong>Picture Day is coming!</strong></p>
<p>Dear Families,</p>
<p>School pictures will be taken on <strong>Tuesday, January 12</strong>. If you want to buy pictures, fill out the order form and send it back with your child by <strong>Friday, January 8</strong>. Payment can be cash or check. Students who are absent can take their picture on the make-up day, <strong>February 2</strong>.</p>
<p>Thank you,<br>Ms. Green, Principal</p></div>"""

FORM_WORDS = [("First name", "your given name: Maria"), ("Last name", "your family name (surname): Lopez"), ("M.I.", "middle initial: the first letter of your middle name"),
              ("DOB", "date of birth: MM/DD/YYYY"), ("Address", "number and street where you live"), ("Apt. / Unit", "apartment number"),
              ("City · State · ZIP code", "Chicago · IL · 60640 (ZIP code = the postal code)"), ("Phone", "your phone number"),
              ("Marital status", "single, married, divorced, or widowed"), ("Emergency contact", "a person to call if something happens to you"),
              ("Relationship", "how that person is related to you: wife, brother, friend"), ("Signature", "your name written in your own handwriting"),
              ("N/A", "not applicable: the question doesn't apply to you"), ("For office use only", "don't write here")]

FORM = """<div class="formulario" role="region" aria-label="Sample completed form">
<p class="fm-t">NEW PATIENT FORM · Riverside Health Clinic</p>
<p class="fm-i">Please print in capital letters.</p>
<div class="fm-g">
<p><span class="fm-l">Last name</span><span class="fm-v">LUIS</span></p><p><span class="fm-l">First name</span><span class="fm-v">CARLOS</span></p><p><span class="fm-l">M.I.</span><span class="fm-v">A</span></p>
<p><span class="fm-l">DOB (MM/DD/YYYY)</span><span class="fm-v">25/03/1985</span></p><p><span class="fm-l">Phone</span><span class="fm-v">(555) 010-0163</span></p>
<p><span class="fm-l">Address</span><span class="fm-v">4417 N. KENMORE AVE.</span></p><p><span class="fm-l">Apt.</span><span class="fm-v">3B</span></p>
<p><span class="fm-l">City</span><span class="fm-v">CHICAGO</span></p><p><span class="fm-l">State</span><span class="fm-v">IL</span></p><p><span class="fm-l">ZIP code</span><span class="fm-v">CHICAGO</span></p>
<p class="fm-ancho"><span class="fm-l">Marital status</span><span class="fm-v">☐&nbsp;Single &nbsp; ☑&nbsp;Married &nbsp; ☐&nbsp;Divorced &nbsp; ☐&nbsp;Widowed</span></p>
<p><span class="fm-l">Emergency contact</span><span class="fm-v">ELENA LUIS</span></p><p><span class="fm-l">Relationship</span><span class="fm-v">WIFE</span></p>
<p><span class="fm-l">Signature</span><span class="fm-v fm-vacio">(blank)</span></p><p><span class="fm-l">Date</span><span class="fm-v">11/28/2026</span></p>
</div></div>"""


def lesson():
    P = C.Practicas()
    s1 = f"""<p>A <strong>notice</strong> is a short message for many people: from the landlord, the school, your job, or the city. To read a notice, look for <strong>four things</strong>:</p>
<ol><li><strong>Who</strong> is it from, and who is it for?</li><li><strong>What</strong> is happening?</li><li><strong>When</strong>? (day, date, time)</li><li><strong>What do I have to do?</strong> (and by when)</li></ol>
{NOTICE_1}
<p class="nota-fina">Sample notice for this lesson: the building, the date, and the phone number are invented.</p>
{P("Check", "What is happening?", ["The water will be turned off.", "The laundry room is closing.", "The rent is going up."], 0,
   {1: "The laundry room is mentioned, but it is not the main news.", 2: "The notice says nothing about rent."}, "<strong>The water will be turned off</strong> for a pipe repair.")}
{P("Check", "What should residents do the night before?", ["Fill bottles or pots with water.", "Call the plumber.", "Wash their clothes."], 0,
   {1: "The building already called a plumber.", 2: "The notice says not to use the washing machines."}, "<strong>Fill some bottles or pots with water.</strong>")}"""

    s2 = f"""<p>Here is another notice, this time from a school. This one has <strong>two dates</strong>: when the event is and when you must do something. Don't mix them up.</p>
{NOTICE_2}
<p class="nota-fina">Sample notice for this lesson: the school, the principal, and the dates are invented.</p>
{C.caja("tip", "Look for “by”", "<p>The word <strong>by</strong> before a date means “no later than”: <em>send it back <strong>by</strong> Friday, January 8</em> = on that day or before. This is your <strong>deadline</strong>.</p>")}
{P("Check", "When is the deadline to send back the order form?", ["Friday, January 8", "Tuesday, January 12", "February 2"], 0,
   {1: "That is Picture Day.", 2: "That is the make-up day."}, "<strong>By Friday, January 8.</strong>")}
{P("Check", "A child is sick on January 12. What can he do?", ["Take his picture on February 2.", "Miss pictures this year.", "Go to school on January 8."], 0,
   {1: "The notice gives a second chance.", 2: "January 8 is the deadline for the form."}, "Take it on the <strong>make-up day, February 2</strong>.")}"""

    s3 = f"""<p>Forms ask for the same information again and again. Learn these words and you can fill out forms at the clinic, the school, a job, or a government office:</p>
{C.tabla("Words on forms", ["The form says…", "Write…"], [[f"<strong>{a}</strong>", b] for a, b in FORM_WORDS])}
{LN.puente('''<ul>
<li><strong>Last name</strong> = <em>apellido</em>; <strong>First name</strong> = <em>nombre</em>. Si usted tiene dos apellidos, escríbalos como aparecen en su identificación (a veces con guion: <em>Lopez-Garcia</em>). Use siempre la misma forma en todos sus papeles, para que no lo confundan con otra persona.</li>
<li><strong>DOB</strong> se escribe con el <strong>mes primero</strong>: el 25 de marzo de 1985 es <em>03/25/1985</em>.</li>
<li><strong>ZIP code</strong> = <em>código postal</em>, cinco números.</li>
<li><strong>N/A</strong> = <em>no aplica</em>. Escríbalo cuando una pregunta no tiene que ver con usted, en vez de dejarla en blanco.</li>
<li><strong>Signature</strong> = <em>firma</em>. <strong>Print</strong> = escribir en letra de molde, no a mano corrida.</li>
</ul>''')}
{P("Check", "The form asks for your <strong>DOB</strong>. What do you write?", ["your date of birth", "your doctor's name", "your phone number"], 0,
   {1: "DOB is not about a doctor.", 2: "Phone has its own line."}, "<strong>Date of birth</strong>, as MM/DD/YYYY.")}"""

    s4 = f"""<p>Carlos filled out this form at a clinic. He made <strong>four mistakes</strong>. Read it carefully and find them. Then open the answer.</p>
{FORM}
<p class="nota-fina">Sample form for this lesson: Carlos, Elena, the clinic, and the address are invented.</p>
<details class="transc"><summary>Show the four mistakes</summary><ol>
<li><strong>Last name and first name are switched.</strong> His first name is Carlos and his last name is Luis (like his wife, Elena Luis).</li>
<li><strong>DOB is day first.</strong> 25/03/1985 is not a U.S. date (there is no month 25). It should be <strong>03/25/1985</strong>.</li>
<li><strong>ZIP code</strong> has the city instead of the number. It should be a five-digit code, like 60640.</li>
<li><strong>The signature line is blank.</strong> A form without a signature is often not accepted.</li></ol></details>
{C.caja("tip", "Before you hand in a form", "<p>Check: every line is filled in (or N/A); names are in the right boxes; dates are month/day/year; you signed and dated it; and you wrote in capital letters if the form asks you to print.</p>")}"""

    sections = [("s1", "Reading a notice", s1), ("s2", "Dates and deadlines", s2), ("s3", "Words on forms", s3), ("s4", "Find the mistakes on a form", s4)]
    homework = [("Real notice.", "Find a notice at your building, school, or job. Write: who it is from, what is happening, when, and what you have to do."),
                ("Your information card.", "Write your information the way forms ask for it: last name, first name, DOB (MM/DD/YYYY), address, apt., city, state, ZIP code, phone."),
                ("Emergency contact.", "Choose an emergency contact. Write his or her name, relationship, and phone number."),
                ("Practice signing.", "Write your name in capital letters, then sign it. Notice the difference between printing and signing.")]
    quiz = [
        ("When you read a notice, what is the most important question?", ["What do I have to do, and by when?", "How long is the notice?", "What color is the paper?"], 0,
         {1: "Length doesn't matter.", 2: "Color doesn't matter."}, "<strong>What do I have to do, and by when?</strong>"),
        ("“Send it back <strong>by</strong> Friday” means…", ["on Friday or before", "after Friday", "only on Friday"], 0, {1: "By is a deadline.", 2: "You can send it earlier too."}, "<strong>On Friday or before</strong>."),
        ("In the water notice, when is the water off?", ["9:00 a.m. to 1:00 p.m.", "all day", "at night"], 0, {1: "Read the time in the notice.", 2: "Read the time in the notice."}, "<strong>9:00 a.m. to 1:00 p.m.</strong>"),
        ("On a form, <strong>Last name</strong> means…", ["your family name", "your first name", "the name you used last year"], 0, {1: "That is First name.", 2: "It is not about time."}, "Your <strong>family name</strong> (surname)."),
        ("What is <strong>M.I.</strong>?", ["middle initial", "medical information", "marital information"], 0, {1: "It is about your name.", 2: "Marital status is a different line."}, "<strong>Middle initial</strong>."),
        ("How do you write March 25, 1985 as a <strong>DOB</strong> on a U.S. form?", ["03/25/1985", "25/03/1985"], 0, {}, "<strong>03/25/1985</strong>: month first."),
        ("What is a <strong>ZIP code</strong>?", ["the postal code: five numbers", "your street", "your city"], 0, {1: "The street goes in Address.", 2: "The city has its own line."}, "The <strong>postal code</strong>."),
        ("A form asks for your spouse's name, but you are single. What do you write?", ["N/A", "single", "nothing"], 0,
         {1: "That answers a different question (marital status).", 2: "A blank line may look like you forgot."}, "<strong>N/A</strong>: not applicable."),
        ("An <strong>emergency contact</strong> is…", ["a person to call if something happens to you", "the number 911", "your doctor"], 0,
         {1: "911 is for emergencies, but the form wants a person who knows you.", 2: "It is usually family or a friend."}, "<strong>A person to call</strong> if something happens to you."),
        ("“For office use only” means…", ["don't write there", "write your office phone", "only office workers fill out the form"], 0, {1: "It is not about your office.", 2: "You fill out the rest."}, "<strong>Don't write there.</strong>"),
    ]
    rows_r = [
        ("Reading notices", "I find who, what, when, and what to do.", "I find what and when, but miss what to do.", "Notices confuse me (<a href=\"#s1\">review section 1</a>)."),
        ("Deadlines", "I tell the event date from the deadline.", "I mix them up sometimes.", "I am not sure (<a href=\"#s2\">review section 2</a>)."),
        ("Form words", "I know what every common form word asks for.", "I know most of them.", "Many words are new to me (<a href=\"#s3\">review section 3</a>)."),
    ]
    closing = "<p>You finished Topic 5: labels, schedules, notices, and forms. In Topic 6 you will read <strong>short stories</strong>: who is in them, where and when they happen, and in what order things happen.</p>"
    glossary = [("Notice", "A short message for many people."), ("Deadline", "The last day to do something."), ("By (a date)", "On that date or before."),
                ("DOB", "Date of birth."), ("ZIP code", "The five-number postal code."), ("N/A", "Not applicable: it doesn't apply to you."), ("Signature", "Your name written by hand in your own way.")]
    connection = ("<p>You can read labels and schedules. Today you will read notices from your building, school, and job, and the words on the forms you fill out everywhere.</p>"
                  "<p><strong>What you need:</strong> your notebook and, if you have one, your ID to copy your information correctly.</p>")
    estd = LN.standards(["R.2.1", "R.3.1"], fund=["RF.4"])
    return C.pagina_leccion(N, LN.title(N), "Who, what, when, and what do I do?", ["Reading", "Everyday texts"],
                            ["<strong>Read</strong> a notice and find who, what, when, and what to do.", "<strong>Tell</strong> the event date from the deadline.",
                             "<strong>Know</strong> the words on common forms.", "<strong>Check</strong> a form for mistakes before handing it in."],
                            estd, connection, sections, homework, quiz, rows_r, closing,
                            (None, 'Next: Topic 6 · Short stories: who, what, where, and in what order (coming soon). <a href="./">All Level 1 lessons</a>'), glossary, P)


# ---------------------------------------------------------------- practice
def bank_words():
    b = []
    for w, m in FORM_WORDS:
        others = random.Random(w).sample([x[1] for x in FORM_WORDS if x[0] != w], 2)
        b.append({"enun": f"On a form, what does <strong>{w}</strong> ask for?", "ops": [m] + others, "ok": 0, "pista": "Think of the forms you have filled out before.", "exp": f"<strong>{w}</strong>: {m}."})
    return b


def bank_notice1():
    qs = [("Who wrote the notice?", "the building management", ["the plumber", "the residents"]),
          ("What day is the water off?", "Thursday, December 10", ["Wednesday, December 9", "every Thursday"]),
          ("Why will the water be off?", "to fix a broken pipe", ["to clean the laundry room", "because the bill was not paid"]),
          ("What should you NOT do from 9 to 1?", "use the washing machines", ["call the office", "fill bottles"]),
          ("Who can you call with questions?", "the building office", ["the plumber", "the city"])]
    return [{"enun": f"{NOTICE_1}{q}", "ops": [ok] + w, "ok": 0, "pista": "Read the notice again and find the sentence that answers the question.", "exp": f"<strong>{ok}</strong>."} for q, ok, w in qs]


def bank_notice2():
    qs = [("What is the notice about?", "school pictures", ["a school party", "a parent meeting"]), ("When is Picture Day?", "Tuesday, January 12", ["Friday, January 8", "February 2"]),
          ("What is the deadline for the order form?", "Friday, January 8", ["Tuesday, January 12", "February 2"]),
          ("How can families pay?", "cash or check", ["only by credit card", "online only"]), ("Who signed the notice?", "the principal", ["a teacher", "a parent"])]
    return [{"enun": f"{NOTICE_2}{q}", "ops": [ok] + w, "ok": 0, "pista": "Find the sentence that answers the question. Watch the two dates.", "exp": f"<strong>{ok}</strong>."} for q, ok, w in qs]


def bank_fill():
    items = [("Your birthday is July 4, 1990. What do you write for DOB?", "07/04/1990", ["04/07/1990", "1990/04/07"]),
             ("You live at 2250 W. Lawrence Ave., Apartment 1C. What goes on the Apt. line?", "1C", ["2250", "W. Lawrence"]),
             ("Your name is Rosa Maria Perez. What is your middle initial?", "M", ["R", "P"]),
             ("Your name is Rosa Maria Perez. What goes on the Last name line?", "PEREZ", ["ROSA", "MARIA"]),
             ("The form asks: Name of your child's school. You have no children. What do you write?", "N/A", ["NO", "SCHOOL"]),
             ("The form says: Please print. How do you write your name?", "in capital letters, not in script", ["in script (cursive)", "with your signature"]),
             ("Your sister is your emergency contact. What goes on the Relationship line?", "SISTER", ["EMERGENCY", "FAMILY CONTACT"]),
             ("Your ZIP code is 60640. Where do you write 60640?", "on the ZIP code line", ["on the Phone line", "on the Address line"])]
    return [{"enun": e, "ops": [ok] + w, "ok": 0, "pista": "Read the form word carefully. What does it ask for?", "exp": f"<strong>{ok}</strong>."} for e, ok, w in items]


def practice():
    mods = [
        ("form-words", "Words on forms", C.om("m1", "What does each line of the form ask for?")),
        ("water", "Read a building notice", C.om("m2", "Who, what, when, and what to do?")),
        ("school", "Read a school notice", C.om("m3", "Watch the two dates: the event and the deadline.")),
        ("fill", "Fill out the form correctly", C.om("m4", "Put the right information on the right line.")),
    ]
    js = (C.js_datos("FW", bank_words()) + C.js_datos("N1", bank_notice1()) + C.js_datos("N2", bank_notice2()) + C.js_datos("FI", bank_fill()) +
          'creaBanco("m1", FW);\ncreaBanco("m2", N1);\ncreaBanco("m3", N2);\ncreaBanco("m4", FI);\n')
    return C.pagina_practica(N, LN.title(N), "Four activities · the exercises change every time · two tries on each one", mods, js)


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
