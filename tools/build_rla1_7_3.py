# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 1 · Lesson 7.3 · Writing a short message: note, text, and email.
All people, schools, and email addresses are invented for this lesson.
Use: python3 tools/build_rla1_7_3.py
"""
import html as H, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
from build_rla1_7_1 import taller

LN.level(1)
N = "7-3"

EMAIL = """<div class="correo" role="region" aria-label="Sample email">
<p class="co-h"><span class="co-l">To:</span> d.rivera@lakesidegrocery.com</p>
<p class="co-h"><span class="co-l">Subject:</span> Sick today – Rosa Perez</p>
<div class="co-b">
<p><span class="co-tag">1 Greeting</span> Dear Mr. Rivera,</p>
<p><span class="co-tag">2 Main point</span> I am sick today, and I can't come to work. I have a fever and a bad cough.</p>
<p><span class="co-tag">3 Details</span> I will go to the clinic this morning. I will call you this afternoon to tell you if I can work tomorrow.</p>
<p><span class="co-tag">4 Closing</span> Thank you for understanding.</p>
<p><span class="co-tag">5 Name</span> Rosa Perez<br>(555) 010-0123</p>
</div></div>"""

ORDER = [("Email to a teacher", ["Dear Ms. Green,", "My son Luis will be absent tomorrow, December 3.", "He has a doctor's appointment at 10 a.m.", "Please send me his homework.", "Thank you,", "Maria Lopez"]),
         ("Email to a boss", ["Dear Mr. Rivera,", "I would like to ask for Friday, January 15, off.", "My daughter is graduating that day.", "I can work Saturday instead.", "Thank you for considering my request,", "Rosa Perez"]),
         ("Note to a neighbor", ["Hi Mrs. Brown,", "A package for you came to my door today.", "I have it in my apartment, 3B.", "Knock any time after 5 p.m.", "Thanks,", "Carlos"])]


def lesson():
    P = C.Practicas()
    s1 = f"""<p>Before you write any message, ask two questions: <strong>Who</strong> will read it? and <strong>Why</strong> am I writing? The answers tell you how to write it.</p>
{C.tabla("Formal and informal messages", ["", "Informal", "Formal"], [
        ["Who reads it?", "family, friends", "boss, teacher, doctor, office, landlord"], ["Greeting", "Hi Ana! / Hey!", "Dear Mr. Rivera, / Hello Ms. Green,"],
        ["Words", "short words, emojis OK: <em>thx, u, 👍</em>", "full words and complete sentences"], ["Closing", "See you! / Love,", "Thank you, / Sincerely, / Best regards,"]])}
<div class="chat-en" role="region" aria-label="Sample text messages between two friends"><p class="msg yo">Hey! Running late 😅 be there at 7</p><p class="msg otro">np! save u a seat 👍</p></div>
<p class="nota-fina">Fine between friends. To a boss or a teacher, write full words and complete sentences.</p>
{P("Check", "You are writing to your child's teacher. Which greeting is best?", ["Dear Ms. Green,", "Hey teacher!!", "Yo"], 0, {1: "Too informal for a teacher.", 2: "Too informal."}, "<strong>Dear Ms. Green,</strong> is polite and formal.")}"""

    s2 = f"""<p>An <strong>email</strong> to a boss, a school, or an office has a <strong>subject line</strong> and five parts. Read Rosa's email to her boss:</p>
{EMAIL}
<p class="nota-fina">Sample email for this lesson: Rosa, Mr. Rivera, and the store are invented.</p>
{C.tabla("The parts of an email", ["Part", "Tips"], [["Subject", "a few words that say what the email is about: <em>Sick today – Rosa Perez</em>"],
        ["Greeting", "Dear + title + last name + comma: <em>Dear Mr. Rivera,</em>"], ["Main point", "say why you are writing in the <strong>first</strong> sentence"],
        ["Details", "what the reader needs to know: when, what you will do, how to reach you"], ["Closing and name", "<em>Thank you,</em> then your full name (and phone, if useful)"]])}
{C.caja("ojo", "Don't write in ALL CAPITALS", "<p>In emails and texts, ALL CAPITAL LETTERS LOOK LIKE SHOUTING. Use capitals only at the start of sentences and names. (Forms are different: there you print in capitals when the form asks.)</p>")}
{LN.puente('''<ul>
<li>En inglés el saludo formal termina con <strong>coma</strong>: <em>Dear Mr. Rivera,</em> (en español solemos usar dos puntos: «Estimado señor Rivera:»).</li>
<li>Use <strong>Mr.</strong> (señor), <strong>Ms.</strong> (señora o señorita, sin importar si es casada) y <strong>Dr.</strong> con el <strong>apellido</strong>, no con el nombre: <em>Ms. Green</em>, no <em>Ms. Linda</em>.</li>
<li>Los correos en inglés son más <strong>directos</strong> que en español: el motivo va en la primera oración, sin un párrafo largo de cortesía.</li>
<li><strong>Sincerely</strong> = <em>atentamente</em>. <strong>Regards</strong> = <em>saludos</em>.</li>
</ul>''')}
{P("Check", "What is the main point of Rosa's email?", ["She is sick and can't come to work.", "She will go to the clinic.", "Her phone number."], 0,
   {1: "That is a detail.", 2: "That is part of her name and contact."}, "The first sentence after the greeting: <strong>she is sick and can't come to work</strong>.")}"""

    s3 = f"""<p>Sometimes a <strong>short note</strong> on paper is best: for a teacher, a neighbor, or a coworker. A note has the same parts as an email, without the subject line:</p>
<div class="nota-papel"><p>December 2, 2026</p><p>Dear Ms. Green,</p><p>Please excuse Luis from school on Thursday, December 3. He has a doctor's appointment at 10 a.m. Please give him his homework, and he will do it at home.</p><p>Thank you,<br>Maria Lopez<br>(555) 010-0188</p></div>
<p class="nota-fina">Sample note for this lesson: the people are invented.</p>
<h3>Good subject lines</h3>
<p>A good subject line is short and tells the reader what the message is about. Compare:</p>
{C.tabla("Subject lines", ["Not clear", "Clear"], [["hi", "Question about my paycheck"], ["URGENT!!!", "Water leak in apartment 3B"], ["(no subject)", "Luis Lopez – absent December 3"],
        ["me", "Job application – cashier position"]])}
{P("Check", "Which is the best subject line for an email asking for a day off?", ["Request: day off on January 15", "hello", "PLEASE READ!!!"], 0,
   {1: "It doesn't say what the email is about.", 2: "Capitals look like shouting, and it says nothing."}, "<strong>Request: day off on January 15</strong>: short and clear.")}"""

    work = taller("en1-73", "My email", "Write an email to your boss or your teacher. Choose one: you are sick today; you need a day off; or you will be late. Write a greeting, the main point, one or two details, a closing, and your name.",
                  4, 35, ["because", "and", "so", "but"],
                  ["I wrote a greeting with a comma (Dear Mr. / Ms. + last name,).", "My first sentence says why I am writing.", "I gave the details the reader needs (when, what I will do).",
                   "I used complete sentences, with capital letters and end marks.", "I did not write in ALL CAPITALS.", "I wrote a closing (Thank you,) and my full name."])
    s4 = f"""<p>Now write your own email. When you finish, press <strong>🔊 Listen to my text</strong> and check the list. Then copy it: you can paste it into a real email.</p>
<p><strong>Subject:</strong> write it in your notebook first. It should say what the email is about in a few words.</p>
{work}"""

    sections = [("s1", "Formal or informal?", s1), ("s2", "The parts of an email", s2), ("s3", "Notes and subject lines", s3), ("s4", "Write your email", s4)]
    homework = [("A note for school.", "Write a note to a teacher saying your child will be absent on a day this month, and why."),
                ("Two ways.", "Write the same message two ways: a text to a friend and an email to a boss: “I will be 20 minutes late.”"),
                ("Subject lines.", "Write a clear subject line for: asking about your paycheck; a broken heater; signing up for a class."),
                ("Send it.", "If you have email, send the email you wrote in section 4 to yourself or to your teacher.")]
    quiz = [
        ("Before you write a message, ask…", ["Who will read it, and why am I writing?", "How long can it be?", "What color is the paper?"], 0, {1: "Length depends on who and why.", 2: "Color doesn't matter."}, "<strong>Who</strong> and <strong>why</strong>."),
        ("Which message is <strong>formal</strong>?", ["Dear Mr. Rivera, I will be late today.", "hey boss gonna b late"], 0, {}, "<strong>Dear Mr. Rivera, I will be late today.</strong>"),
        ("Where does the main point go in an email?", ["in the first sentence after the greeting", "at the very end", "in the subject only"], 0, {1: "The reader should know right away.", 2: "The subject helps, but the body also says it."}, "In the <strong>first sentence</strong>."),
        ("How do you write the greeting?", ["Dear Ms. Green,", "Dear Ms. Linda:", "DEAR MS. GREEN!!!"], 0, {1: "Use the last name and a comma.", 2: "No capitals and no !!!"}, "<strong>Dear Ms. Green,</strong>"),
        ("Writing in ALL CAPITALS in an email looks like…", ["shouting", "good manners", "a signature"], 0, {1: "It looks rude.", 2: "It is not a signature."}, "<strong>Shouting</strong>."),
        ("Which is the best subject line?", ["Water leak in apartment 3B", "URGENT", "hi"], 0, {1: "It doesn't say what is wrong.", 2: "It doesn't say anything."}, "<strong>Water leak in apartment 3B</strong>."),
        ("Which closing is formal?", ["Sincerely,", "Later!", "xoxo"], 0, {1: "Informal.", 2: "Very informal."}, "<strong>Sincerely,</strong>"),
        ("<strong>Ms.</strong> is used for…", ["any woman, married or not", "only married women", "only doctors"], 0, {1: "That is Mrs.", 2: "Doctors use Dr."}, "<strong>Any woman</strong>."),
        ("A note to a teacher has…", ["date, greeting, message, closing, and name", "only your name", "a subject line and emojis"], 0, {1: "The teacher needs to know why.", 2: "A paper note has no subject line."}, "<strong>Date, greeting, message, closing, name.</strong>"),
        ("Your message to a friend can have emojis and short words. Your email to a boss…", ["uses full words and complete sentences", "should have more emojis", "can be all capitals"], 0,
         {1: "Formal messages don't use emojis.", 2: "Capitals look like shouting."}, "<strong>Full words and complete sentences.</strong>"),
    ]
    rows_r = [
        ("Formal and informal", "I choose formal or informal words for the reader.", "I sometimes write too informally to a boss.", "I write the same way to everyone (<a href=\"#s1\">review section 1</a>)."),
        ("Email parts", "My emails have a subject, greeting, main point, details, closing, and name.", "I forget one part.", "I am not sure of the parts (<a href=\"#s2\">review section 2</a>)."),
        ("Clear purpose", "My first sentence says why I am writing.", "The reason is there, but at the end.", "The reader can't tell why I wrote (<a href=\"#s4\">practice section 4</a>)."),
    ]
    closing = "<p>You finished Topic 7: sentences, forms, and messages. In Topic 8, the last of Level 1, you will build <strong>reading fluency</strong>, make your <strong>final project</strong>, and take the <strong>Level 1 final check</strong>.</p>"
    glossary = [("Formal", "Polite and careful, for a boss, teacher, or office."), ("Informal", "Relaxed, for family and friends."), ("Subject line", "The short title of an email."),
                ("Greeting", "The opening: Dear Mr. Rivera,"), ("Closing", "The ending: Thank you, / Sincerely,")]
    connection = ("<p>You can write complete sentences and fill out forms. Today you will write the messages adults write every week: notes, texts, and emails.</p>"
                  "<p><strong>What you need:</strong> your notebook. In section 4 you will write an email on the screen.</p>")
    estd = LN.standards(["L.1.4", "L.2.1"], base=["W.3"])
    return C.pagina_leccion(N, LN.title(N), "Who reads it, and why? Then write it clearly.", ["Writing", "Everyday writing"],
                            ["<strong>Choose</strong> formal or informal words for the reader.", "<strong>Write</strong> an email with all its parts.",
                             "<strong>Write</strong> a short note and a clear subject line.", "<strong>Say</strong> the main point in the first sentence."],
                            estd, connection, sections, homework, quiz, rows_r, closing,
                            (None, 'Next: Topic 8 · Reading fluency and final project (coming soon). <a href="./">All Level 1 lessons</a>'), glossary, P)


# ---------------------------------------------------------------- practice
def bank_formal():
    items = [("To your boss", "I will be 15 minutes late because of the train.", "gonna b late, train 🙄"), ("To your child's teacher", "Could you please send Luis's homework?", "send hw pls"),
             ("To the clinic", "I need to change my appointment on Monday.", "cant come monday lol"), ("To a job you applied for", "Thank you for the interview today.", "thx for today!!!"),
             ("To your landlord", "The kitchen sink is leaking. Could someone fix it?", "SINK BROKEN AGAIN!!!!"), ("To a school office", "I would like information about evening classes.", "wat classes u got at nite")]
    return [{"enun": f"<strong>{who}</strong>: which message is better?", "ops": [ok, bad], "ok": 0, "exp": f"<strong>{ok}</strong> Formal readers need full words and complete sentences."} for who, ok, bad in items]


def bank_subject():
    items = [("You want to ask about your paycheck.", "Question about my paycheck", ["hello", "MONEY!!!"]), ("Your heater is broken.", "Broken heater in apartment 2A", ["help", "it's cold"]),
             ("Your daughter will miss school on Friday.", "Ana Lopez – absent Friday, May 7", ["Friday", "my daughter"]), ("You are applying for a cook job.", "Application – cook position", ["job", "hire me!!!"]),
             ("You want to change your appointment.", "Change of appointment – Rosa Perez", ["(no subject)", "appointment???"]), ("You found a lost phone at work.", "Lost phone found in the break room", ["phone", "LOOK"])]
    return [{"enun": f"{sit} Which is the best subject line?", "ops": [ok] + w, "ok": 0, "pista": "Short and clear: what is the email about?", "exp": f"<strong>{ok}</strong>."} for sit, ok, w in items]


def bank_order():
    b = []
    for ti, steps in ORDER:
        ini = list(range(len(steps)))
        r = random.Random(ti)
        while ini == sorted(ini):
            r.shuffle(ini)
        b.append({"titulo": ti, "intro": "Put the parts of the message in order with ▲ and ▼: greeting, main point, details, closing, name.", "pasos": steps, "inicio": ini, "cons": {},
                  "general": "Greeting first, then the main point, the details, the closing, and the name."})
    return b


def bank_parts():
    items = [("Dear Ms. Green,", "greeting"), ("Thank you for your help,", "closing"), ("I am writing to ask for a day off on Friday.", "main point"),
             ("My appointment is at 10 a.m., and I will be back by noon.", "details"), ("Hello Mr. Kim,", "greeting"), ("Sincerely,", "closing"),
             ("I can't come to work today because I am sick.", "main point"), ("You can call me at (555) 010-0123 if you need anything.", "details")]
    labels = ["greeting", "main point", "details", "closing"]
    return [{"enun": f"Which part of an email is this? <em>{s}</em>", "ops": labels, "ok": labels.index(k), "enOrden": True, "pista": "Greeting opens, main point says why, details tell more, closing ends.",
             "exp": f"It is the <strong>{k}</strong>."} for s, k in items]


def practice():
    mods = [
        ("formal", "Formal or informal?", C.om("m1", "Choose the better message for the reader.")),
        ("subject", "Choose the subject line", C.om("m2", "Short and clear.")),
        ("order", "Put the message in order", C.orden("m3", "Move each part up or down.")),
        ("parts", "Parts of an email", C.om("m4", "Greeting, main point, details, or closing?")),
    ]
    js = (C.js_datos("FO", bank_formal()) + C.js_datos("SU", bank_subject()) + C.js_datos("OR", bank_order()) + C.js_datos("PA", bank_parts()) +
          'creaBanco("m1", FO);\ncreaBanco("m2", SU);\ncreaOrden("m3", OR);\ncreaBanco("m4", PA);\n')
    return C.pagina_practica(N, LN.title(N), "Four activities · the exercises change every time · two tries on each one", mods, js)


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
