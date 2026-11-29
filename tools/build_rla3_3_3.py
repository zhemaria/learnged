# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 3 · Lesson 3.3 · Tone and formal language.
All examples are written for this lesson.
Use: python3 tools/build_rla3_3_3.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
import rla34 as K

LN.level(3)
N = "3-3"

TONES = [("serious", "grave, important, no jokes"), ("humorous", "funny, playful"), ("hopeful", "looking forward to something good"), ("angry", "upset, strong words"),
         ("sympathetic", "caring, understanding someone's pain"), ("critical", "pointing out what is wrong"), ("neutral / objective", "just the facts, no feelings"), ("urgent", "act now, it can't wait")]


def lesson():
    P = C.Practicas()
    s1 = f"""<p><strong>Tone</strong> is the author's attitude toward the topic or the reader. In speech you hear tone in the voice. In writing, you find it in the <strong>word choice</strong> (Lesson 3.2), the details, and the punctuation.</p>
{C.tabla("Common tone words", ["Tone", "What it feels like"], [[f"<strong>{a}</strong>", b] for a, b in TONES])}
{K.text(["<strong>A:</strong> <em>The factory will close in March. About 300 workers will lose their jobs.</em>", "<strong>B:</strong> <em>In March, the factory that fed this town for sixty years will go dark, and 300 families will wonder how to pay the rent.</em>"], "Two texts written for this lesson.")}
<p>Text A is <strong>neutral</strong>: only facts. Text B is <strong>sympathetic</strong> and serious: <em>fed this town, go dark, families will wonder</em> make you feel for the workers.</p>
{P("Check", "What is the tone of <em>Don't wait! Flu season is here, and the free shots run out Friday.</em>?", ["urgent", "humorous", "neutral"], 0, {1: "No jokes.", 2: "It pushes you to act."}, "<strong>urgent</strong>: <em>Don't wait!</em>, <em>run out Friday</em>.")}"""

    s2 = f"""<p>The <strong>register</strong> is how formal or informal the language is. You speak one way to your friends and another way at a job interview. Writing works the same way. The GED essay and most texts on the test use <strong>formal</strong> English.</p>
{C.tabla("Informal and formal", ["Informal", "Formal"], [["<em>kids</em>", "<em>children</em>"], ["<em>a lot of</em>", "<em>many, much, a large number of</em>"], ["<em>gonna, wanna</em>", "<em>going to, want to</em>"],
        ["<em>stuff, things</em>", "a precise word: <em>supplies, equipment, documents</em>"], ["<em>get</em> (get better, get a job)", "<em>improve, obtain, receive</em>"], ["<em>I think that…</em>", "the claim directly: <em>The plan will…</em>"],
        ["<em>can't, don't, it's</em>", "<em>cannot, do not, it is</em> (contractions are fine in many texts, but avoid them in the GED essay)"], ["<em>!!!, LOL, u</em>", "one period"]])}
{C.caja("tip", "Formal is not fancy", "<p>Formal writing is clear and respectful, not full of long words. <em>The new schedule will save time</em> is formal. <em>The novel temporal arrangement shall economize chronological resources</em> is just hard to read.</p>")}
{P("Check", "Which sentence is <strong>formal</strong>?", ["The city should hire more bus drivers.", "The city's gotta get way more bus drivers.", "Honestly, the city needs like a ton more drivers!!!"], 0,
   {1: "<em>gotta, way more</em> are informal.", 2: "<em>like, a ton, !!!</em> are informal."}, "Clear, direct, respectful.")}"""

    s3 = f"""<p>Change this informal email into a formal one for a manager. Then compare.</p>
{K.text("hey!! so i cant come in tmrw cuz my kid is sick and theres nobody to watch him. sorry about that, i'll make up the hours next week for sure. thx", "Email written for this lesson.")}
<details class="transc"><summary>Show a formal version</summary>
{K.text(["Dear Ms. Johnson,", "I will not be able to come to work tomorrow, Tuesday, because my son is sick and I do not have anyone to care for him. I apologize for the short notice. I would like to make up the hours next week, on Thursday or Friday afternoon, if that works for the team.", "Thank you for understanding.", "Sincerely,<br>Marisol Vega"])}</details>
{LN.puente('''<p>En español usamos «usted» para mostrar respeto. El inglés no tiene esa forma: <em>you</em> sirve para todos. El respeto se muestra con un saludo (<em>Dear Ms. Johnson</em>), con frases como <em>I would like to…</em>, <em>Could you please…?</em>, <em>Thank you for…</em>, y evitando las abreviaturas de los mensajes de texto.</p>''')}
{P("Check", "Which is the best greeting for an email to a manager you don't know well?", ["Dear Mr. Patel,", "Hey Patel!", "Yo,"], 0, {1: "Too informal.", 2: "Too informal."}, "<strong>Dear Mr. Patel,</strong>")}"""

    sections = [("s1", "What is tone?", s1), ("s2", "Formal and informal language", s2), ("s3", "From informal to formal", s3)]
    homework = [("Same news, two tones.", "Write the same news (a store closing, a new park) twice: once neutral, once with a strong tone. Name the tone."),
                ("Formal email.", "Write a formal email to a teacher or a boss asking for something (a day off, a letter, a meeting)."),
                ("Tone hunt.", "Read two news headlines about the same event from different sources. Which words show the tone?"), ("Translate up.", "Rewrite five informal text messages in formal English.")]
    quiz = [
        ("Tone is…", ["the author's attitude", "the length of a text", "the topic of a text"], 0, {1: "No.", 2: "The topic is what it's about; tone is how the author feels about it."}, "The author's <strong>attitude</strong>."),
        ("A text with only facts and no feelings has a(n) ___ tone.", ["neutral", "angry", "humorous"], 0, {1: "No.", 2: "No."}, "<strong>neutral</strong> (objective)."),
        ("<em>Once again, the city has ignored the families of the West Side.</em> The tone is…", ["critical", "humorous", "neutral"], 0, {1: "No jokes.", 2: "<em>ignored</em>, <em>once again</em> show criticism."}, "<strong>critical</strong>."),
        ("<em>With hard work and a little help, every student in this room can pass.</em> The tone is…", ["hopeful", "angry", "urgent"], 0, {1: "No.", 2: "No."}, "<strong>hopeful</strong>."),
        ("Which is formal?", ["children", "kids"], 0, {}, "<strong>children</strong>."),
        ("Which is formal?", ["We are going to apply.", "We're gonna apply."], 0, {}, "<em>gonna</em> is informal."),
        ("Which is formal?", ["The program improved my reading.", "The program got my reading way better."], 0, {}, "<strong>improved</strong>."),
        ("The GED essay should be written in…", ["formal English", "text-message English", "slang"], 0, {1: "No.", 2: "No."}, "<strong>formal</strong> English."),
        ("Formal writing means…", ["clear and respectful", "full of long, difficult words"], 0, {}, "Clear and respectful, not fancy."),
        ("Where do you find the tone of a text?", ["in the word choice and details", "in the page number", "in the font"], 0, {1: "No.", 2: "No."}, "In the <strong>word choice</strong> and the details."),
    ]
    rows_r = [("Tone", "I can name the tone of a text and point to the words that show it.", "I can name it but not explain it.", "Not yet (<a href=\"#s1\">review section 1</a>)."),
              ("Formal language", "I can tell formal from informal language.", "Sometimes.", "Not yet (<a href=\"#s2\">review section 2</a>)."),
              ("My writing", "I write formal emails and texts.", "I try.", "Not yet (<a href=\"#s3\">review section 3</a>).")]
    closing = "<p>Topic 3 is complete. You can read words more deeply: their roots, their feelings, and the tone they create. Topic 4 is about reading <strong>between the lines</strong>: inference and evidence.</p>"
    glossary = [("Tone", "The author's attitude toward the topic or the reader."), ("Register", "How formal or informal the language is."), ("Formal", "Clear, respectful language for school, work, and the GED."),
                ("Objective", "Based on facts, not feelings.")]
    connection = "<p>Last lesson you saw that each word has a feeling. Today you will see how many words together create a tone, and how to write in a formal register.</p><p><strong>What you need:</strong> your notebook.</p>"
    estd = LN.standards(["R.4.3", "R.6.1", "L.1.4"])
    return C.pagina_leccion(N, LN.title(N), "How the author sounds, and how you should sound.", ["Reading", "Writing"],
                            ["<strong>Identify</strong> the tone of a text and the words that create it.", "<strong>Tell</strong> formal from informal language.", "<strong>Rewrite</strong> an informal message in formal English."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("4-1", LN.title("4-1")), glossary, P)


def practice():
    tones = [t for t, _ in TONES]
    items = [("We are thrilled to announce that the new library will open next month, with free classes for everyone!", "hopeful", ["angry", "critical"]),
             ("Evacuate the building immediately. Use the stairs, not the elevator.", "urgent", ["humorous", "sympathetic"]),
             ("My cat believes the kitchen counter is his personal throne, and no rule will change his mind.", "humorous", ["urgent", "critical"]),
             ("The bridge is 1,200 feet long and was completed in 1957.", "neutral / objective", ["angry", "hopeful"]),
             ("We understand how hard this winter has been for you and your family, and we are here to help.", "sympathetic", ["critical", "humorous"]),
             ("The report is full of errors, and its conclusions ignore the most important data.", "critical", ["hopeful", "sympathetic"]),
             ("How many more children must get sick before the city fixes these pipes?", "angry", ["humorous", "neutral / objective"])]
    b1 = K.mc([(f"What is the tone? <em>{s}</em>", ok, bad, f"<strong>{ok}</strong>.") for s, ok, bad in items], "Which words show the author's attitude?")
    pairs = [("I wanna apply for the job.", "I want to apply for the job."), ("A lot of people showed up.", "Many people attended."), ("The kids got sick.", "The children became ill."),
             ("We gotta fix this problem.", "We must solve this problem."), ("The meeting was kinda boring.", "The meeting was not very productive."), ("Thx for ur help!!", "Thank you for your help."),
             ("Grab your stuff before you leave.", "Take your belongings before you leave."), ("The boss is gonna call you.", "The manager will call you.")]
    b2 = K.mc([(f"Which is the formal version of <em>{a}</em>", b, [a], f"<strong>{b}</strong>") for a, b in pairs], "Formal = clear, complete, respectful.")
    b3 = K.mc([("Which sentence fits a GED essay?", "The first author gives stronger evidence than the second.", ["I really think the first guy is way more right.", "The first writer totally wins, LOL."], "Formal and direct."),
               ("Which sentence fits a letter to a landlord?", "I am writing to report that the heater in Unit 3B is not working.", ["Hey, the heater's busted AGAIN, come fix it ASAP!!", "Ur heater is broken again, so u need to fix it now."], "Formal and clear."),
               ("Which closing fits a formal email?", "Sincerely,", ["Later!", "xoxo"], "<strong>Sincerely,</strong>"),
               ("Which sentence fits a job application?", "I have three years of experience in customer service.", ["I've done customer stuff for like 3 yrs.", "Customer service? Been there, done that!"], "Formal and precise."),
               ("Which request is most formal?", "Could you please send me the form by Friday?", ["Send me the form, I need it by Friday.", "Gimme the form by Friday, OK? Thanks."], "<em>Could you please…</em>")], "Who is the reader?")
    return K.practice(N, [("tone", "What is the tone?", "Look at the word choice.", "om", b1), ("formal", "Make it formal", "Choose the formal version.", "om", b2),
                          ("fit", "Which one fits?", "Think about the reader.", "om", b3)])


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
