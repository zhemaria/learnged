# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 1 · Lesson 6.3 · In what order: sequence words.
"The Lost Wallet" and the practice stories are original texts written for this lesson.
Use: python3 tools/build_rla1_6_3.py
"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C

LN.level(1)
N = "6-3"

WALLET = ["On Friday, Diana got paid and went shopping. <strong>First</strong>, she bought groceries at the market. <strong>Next</strong>, she stopped at the pharmacy for her mother's medicine.",
          "<strong>When</strong> she got to the bus stop, she reached into her bag. Her wallet was not there! <strong>Before</strong> she could panic, she thought about where she had been.",
          "<strong>Then</strong> she walked back to the pharmacy. The clerk smiled. “Is this yours?” he asked, and held up a red wallet. Someone had found it on the floor <strong>an hour ago</strong>.",
          "<strong>After that</strong>, Diana checked inside: her ID, her bus card, and all her money were there. <strong>Finally</strong>, she took the next bus home, holding her bag tight."]
SEQ_WORDS = [("Start", "first, at first, to begin, one day, in the morning"), ("Middle", "next, then, after that, later, soon, when, before, after"),
             ("At the same time", "while, meanwhile, at the same time"), ("End", "finally, at last, in the end, last")]
ORDER = [("Diana's Friday", ["Diana got paid.", "She bought groceries.", "She stopped at the pharmacy.", "She saw her wallet was missing.", "She walked back to the pharmacy.", "She took the bus home."]),
         ("Making coffee", ["Fill the pot with water.", "Put the coffee in the filter.", "Turn on the coffee maker.", "Wait five minutes.", "Pour the coffee into a cup."]),
         ("A job application", ["Find a job you like online.", "Fill out the application.", "Go to the interview.", "Get the phone call: you got the job!", "Start work on Monday."]),
         ("Morning routine", ["The alarm rings at six.", "Get out of bed.", "Take a shower and get dressed.", "Eat breakfast.", "Leave for work."]),
         ("Mailing a letter", ["Write the letter.", "Put it in an envelope.", "Write the address on the envelope.", "Put a stamp on it.", "Drop it in the mailbox."]),
         ("A trip to the doctor", ["Call the clinic for an appointment.", "Arrive fifteen minutes early.", "Sign in at the front desk.", "See the doctor.", "Pick up the medicine at the pharmacy."])]


def lesson():
    P = C.Practicas()
    story = "".join(f"<p>{x}</p>" for x in WALLET)
    plain = " ".join(WALLET).replace("<strong>", "").replace("</strong>", "")
    s1 = f"""<p>Events in a story happen in an <strong>order</strong>: one thing, then another. <strong>Sequence words</strong> are signals that help you follow the order. In this story they are in <strong>bold</strong>.</p>
<div class="texto-lectura"><p class="tit-texto"><strong>The Lost Wallet</strong></p>{story}</div>
<p>{LN.listen(plain, "Listen to the story", 0.85)}</p>
<p class="nota-fina">Original story written for this lesson. Diana is an invented character.</p>
{C.tabla("Sequence words", ["Part of the story", "Words"], [[a, f"<em>{b}</em>"] for a, b in SEQ_WORDS])}
{P("Check", "What did Diana do <strong>first</strong>?", ["She bought groceries.", "She went to the pharmacy.", "She took the bus."], 0,
   {1: "The word next comes before the pharmacy.", 2: "The word finally comes before the bus."}, "<strong>First</strong>, she bought groceries.")}"""

    s2 = f"""<p>Not every story has sequence words. Sometimes you must use <strong>logic</strong>: what <em>has to</em> happen before what? You can't find a wallet before you lose it. You can't take a bus home before you go out.</p>
<p>Also, a story doesn't always tell things in the order they happened. In “The Lost Wallet,” someone found the wallet <strong>an hour ago</strong>: that happened <strong>before</strong> Diana walked back, even though we read it after.</p>
{C.caja("tip", "Make a timeline", "<p>Draw a line in your notebook. Write the events on it from left to right, in the order they <strong>happened</strong>, not in the order you read them. Words like <em>before</em>, <em>ago</em>, and <em>earlier</em> tell you to go back in time.</p>")}
{P("Check", "Which happened first?", ["Someone found the wallet on the floor.", "Diana walked back to the pharmacy."], 0, {},
   "The wallet was found <strong>an hour ago</strong>, before Diana came back.")}"""

    scr = [("A", "She walked back to the pharmacy."), ("B", "She bought groceries."), ("C", "She took the bus home."), ("D", "She saw her wallet was missing."), ("E", "Diana got paid."), ("F", "She stopped at the pharmacy.")]
    lst = "".join(f"<li><strong>{k}.</strong> {t}</li>" for k, t in scr)
    s3 = f"""<p>These events from “The Lost Wallet” are mixed up. Write the letters in your notebook in the order the events happened. Then open the answer.</p>
<ul class="lista-limpia">{lst}</ul>
<details class="transc"><summary>Show the answer</summary><p><strong>E, B, F, D, A, C</strong>: Diana got paid → bought groceries → stopped at the pharmacy → saw her wallet was missing → walked back to the pharmacy → took the bus home.</p></details>
{P("Check", "Which event comes right <strong>after</strong> Diana saw her wallet was missing?", ["She walked back to the pharmacy.", "She bought groceries.", "She took the bus home."], 0,
   {1: "That was before.", 2: "That is the last event."}, "<strong>She walked back to the pharmacy.</strong>")}
<p>In the practice page, you will put more stories and instructions in order by moving the steps up and down.</p>
{LN.puente('''<p>Palabras de secuencia que engañan:</p>
<ul>
<li><strong>Eventually</strong> = <em>finalmente, con el tiempo</em>. No significa «eventualmente» (que es <em>possibly, occasionally</em>).</li>
<li><strong>Actually</strong> = <em>en realidad</em>, no «actualmente» (que es <em>currently, now</em>).</li>
<li><strong>At last</strong> = <em>por fin</em>. <strong>Lastly</strong> = <em>por último</em> (en una lista).</li>
<li><strong>Then</strong> (<em>luego, entonces</em>) no es <strong>than</strong> (<em>que</em>, en comparaciones: <em>taller than me</em>).</li>
</ul>''')}"""

    s4 = f"""<p>Now use sequence words in your own writing. Think of something you did last weekend, with at least four steps. Write it in your notebook using:</p>
<p class="oracion-ej"><strong>First,</strong> … <strong>Next,</strong> … <strong>Then</strong> … <strong>Finally,</strong> …</p>
<details class="transc"><summary>See an example</summary><p class="oracion-ej">Last Saturday, I made tamales with my sister. <strong>First,</strong> we soaked the corn husks. <strong>Next,</strong> we made the dough. <strong>Then</strong> we filled each husk and folded it. <strong>Finally,</strong> we steamed them for two hours. They were delicious!</p></details>
{C.caja("tip", "Commas after sequence words", "<p>When a sequence word starts a sentence, you can put a comma after it: <em>First, …</em> <em>Finally, …</em> With short words like <em>then</em>, the comma is optional.</p>")}"""

    sections = [("s1", "Sequence words", s1), ("s2", "Order without signal words", s2), ("s3", "Put the story in order", s3), ("s4", "Write in order", s4)]
    homework = [("Your weekend.", "Write five sentences about your weekend with first, next, then, after that, and finally."),
                ("Steps.", "Write the steps of something you know how to do well (a recipe, a job task). Number them or use sequence words."),
                ("Find the words.", "In a recipe or instructions at home, circle the sequence words."),
                ("Tell it.", "Tell “The Lost Wallet” to someone using the sequence words, without looking.")]
    quiz = [
        ("Sequence words help you…", ["follow the order of events", "find the characters", "find the setting"], 0, {1: "Characters are who.", 2: "Setting is where and when."}, "Follow the <strong>order</strong>."),
        ("Which word tells you something comes at the <strong>end</strong>?", ["finally", "first", "next"], 0, {1: "first is the start.", 2: "next is the middle."}, "<strong>finally</strong>."),
        ("Which word tells you something comes at the <strong>start</strong>?", ["first", "after that", "at last"], 0, {1: "after that is the middle.", 2: "at last is the end."}, "<strong>first</strong>."),
        ("Which word shows two things happen <strong>at the same time</strong>?", ["while", "then", "finally"], 0, {1: "then is one after the other.", 2: "finally is the end."}, "<strong>while</strong>."),
        ("In the story, what did Diana do <strong>next</strong>, after the market?", ["She stopped at the pharmacy.", "She took the bus home.", "She got paid."], 0, {1: "That is the end.", 2: "That was before the market."}, "<strong>She stopped at the pharmacy.</strong>"),
        ("Where was the wallet?", ["at the pharmacy", "at the market", "on the bus"], 0, {1: "She went back to another place.", 2: "She hadn't taken the bus yet."}, "<strong>At the pharmacy</strong>."),
        ("“An hour ago” tells you that something happened…", ["before", "after", "at the same time"], 0, {1: "ago goes back in time.", 2: "ago goes back in time."}, "<strong>Before</strong>."),
        ("Put in order: (A) eat breakfast (B) wake up (C) go to work", ["B, A, C", "A, B, C", "C, B, A"], 0, {1: "You can't eat before you wake up.", 2: "That is backward."}, "<strong>B, A, C</strong>."),
        ("<strong>Eventually</strong> means…", ["finally, after some time", "possibly", "now"], 0, {1: "That is the Spanish “eventualmente,” a false friend.", 2: "Now is currently."}, "<strong>Finally, after some time.</strong>"),
        ("Which sentence uses <strong>then</strong> correctly?", ["I ate, and then I slept.", "He is taller then me."], 0, {}, "<strong>then</strong> is for order. In comparisons, use <em>than</em>."),
    ]
    rows_r = [
        ("Sequence words", "I use sequence words to follow the order of events.", "I know first and finally, but not the middle words.", "I am not sure (<a href=\"#s1\">review section 1</a>)."),
        ("Order by logic", "I put events in order even without signal words.", "I need the signal words.", "I get the order wrong (<a href=\"#s2\">review section 2</a>)."),
        ("Writing in order", "I write events in order with sequence words.", "I write in order but forget the words.", "My events are mixed up (<a href=\"#s4\">review section 4</a>)."),
    ]
    closing = "<p>You finished Topic 6: characters, setting, and order. In Topic 7 you will <strong>write</strong>: complete sentences, forms, and short messages like notes, texts, and emails.</p>"
    glossary = [("Sequence", "The order in which things happen."), ("Sequence words", "Signals of order: first, next, then, after that, finally."),
                ("Timeline", "A line with events written in the order they happened.")]
    connection = ("<p>You know who is in a story, what happens, and where and when. Today you will follow the order of events.</p>"
                  "<p><strong>What you need:</strong> your notebook to draw a timeline.</p>")
    estd = LN.standards(["R.3.1", "R.5.3"], fund=["RF.4"])
    return C.pagina_leccion(N, LN.title(N), "First, next, then, finally: follow the order.", ["Reading", "Stories"],
                            ["<strong>Use</strong> sequence words to follow the order of events.", "<strong>Put</strong> events in order with logic when there are no signal words.",
                             "<strong>Tell</strong> the order events happened from the order you read them.", "<strong>Write</strong> events in order with sequence words."],
                            estd, connection, sections, homework, quiz, rows_r, closing,
                            (None, 'Next: Topic 7 · Writing sentences and filling out forms (coming soon). <a href="./">All Level 1 lessons</a>'), glossary, P)


# ---------------------------------------------------------------- practice
def bank_order():
    b = []
    for ti, steps in ORDER:
        ini = list(range(len(steps)))
        r = random.Random(ti)
        while ini == sorted(ini):
            r.shuffle(ini)
        b.append({"titulo": ti, "intro": "Put the steps in order with the ▲ and ▼ buttons. Think: what has to happen first?", "pasos": steps, "inicio": ini, "cons": {},
                  "general": "Each step needs the one before it."})
    return b


def bank_words():
    items = [("___, wash your hands. Then start cooking.", "First", ["Finally", "Meanwhile"]), ("We ate dinner. ___, we washed the dishes.", "After that", ["First", "Before"]),
             ("I cooked dinner ___ my husband set the table.", "while", ["first", "finally"]), ("We waited for two hours. ___, the doctor called my name.", "At last", ["First", "Before"]),
             ("___ you leave, turn off the lights.", "Before", ["Finally", "Then"]), ("Mix the flour and the eggs. ___, add the milk.", "Next", ["First", "Before"]),
             ("He studied every night. ___, he passed the test.", "Finally", ["First", "Meanwhile"]), ("The washing machine was running. ___, I folded the dry clothes.", "Meanwhile", ["First", "Finally"])]
    return [{"enun": f"Choose the sequence word: <em>{s}</em>", "ops": [ok] + w, "ok": 0, "pista": "Is it the start, the middle, the end, or at the same time?", "exp": s.replace("___", f"<strong>{ok}</strong>")} for s, ok, w in items]


def bank_first():
    items = [("I went to bed after I brushed my teeth.", "I brushed my teeth.", "I went to bed."), ("Before the meeting, she printed the papers.", "She printed the papers.", "The meeting started."),
             ("He called his boss after the bus broke down.", "The bus broke down.", "He called his boss."), ("After I got paid, I paid the rent.", "I got paid.", "I paid the rent."),
             ("She took the medicine before she ate.", "She took the medicine.", "She ate."), ("The baby woke up when the dog barked.", "The dog barked.", "The baby woke up."),
             ("We left the party after the cake.", "We ate the cake.", "We left the party."), ("Before he signed the lease, he read every page.", "He read every page.", "He signed the lease.")]
    def low(z):
        return z if z.startswith("I ") else z[0].lower() + z[1:]
    return [{"enun": f"Which happened <strong>first</strong>? <em>{s}</em>", "ops": [a, z], "ok": 0, "exp": f"<strong>{a}</strong> Then: {low(z)}"} for s, a, z in items]


def practice():
    mods = [
        ("order", "Put the steps in order", C.orden("m1", "Move each step up or down until the order makes sense.")),
        ("words", "Choose the sequence word", C.om("m2", "Start, middle, end, or at the same time?")),
        ("first", "What happened first?", C.om("m3", "Before, after, and when tell you the order, even when the sentence starts with the later event.")),
    ]
    js = (C.js_datos("OR", bank_order()) + C.js_datos("WO", bank_words()) + C.js_datos("FI", bank_first()) +
          'creaOrden("m1", OR);\ncreaBanco("m2", WO);\ncreaBanco("m3", FI);\n')
    return C.pagina_practica(N, LN.title(N), "Three activities · the exercises change every time · two tries on each one", mods, js)


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
