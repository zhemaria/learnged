# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 1 · Lesson 1.3 · Signs around us.
Safety-sign colors and meanings: OSHA, 29 CFR 1910.145 (Specifications for accident prevention signs and tags),
https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.145, consulted November 28, 2026.
Signs are drawn with HTML and CSS (.letrero in rla/rla.css), with their text readable by screen readers.
Use: python3 tools/build_rla1_1_3.py
"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C

LN.level(1)
N = "1-3"


def sign(text, color="blanco", extra="", small=""):
    sm = f"<small>{small}</small>" if small else ""
    return f'<span class="letrero {color}{" " + extra if extra else ""}" role="img" aria-label="Sign: {text}{" " + small if small else ""}">{text}{sm}</span>'


# sign, color, meaning, what you do
EVERYDAY = [("OPEN", "verde", "The place is open now.", "You can go in."), ("CLOSED", "rojo", "The place is not open now.", "Come back later."),
            ("PUSH", "blanco", "Push the door away from you.", "Push the door."), ("PULL", "blanco", "Pull the door toward you.", "Pull the door."),
            ("ENTRANCE", "azul", "This is the way in.", "Go in here."), ("EXIT", "verde", "This is the way out.", "Go out here."),
            ("IN", "blanco", "Way in (for doors or cars).", "Go in here."), ("OUT", "blanco", "Way out (for doors or cars).", "Go out here."),
            ("RESTROOM", "azul", "Bathroom.", "Go here to use the bathroom."), ("ELEVATOR", "blanco", "A small room that goes up and down between floors.", "Wait here to go up or down."),
            ("STAIRS", "blanco", "Steps to the next floor.", "Walk up or down here."), ("NO PARKING", "rojo", "You can't leave a car here.", "Park somewhere else."),
            ("BUS STOP", "azul", "The bus stops here.", "Wait here for the bus."), ("ONE WAY", "blanco", "Cars can go only one way on this street.", "Drive only in the direction of the arrow.")]
# safety: sign, color, meaning
SAFETY = [("STOP", "rojo", "Stop all the way before you go on."), ("DANGER", "rojo", "Serious danger right here, right now. Stay away."),
          ("CAUTION", "amarillo", "Something here could hurt you. Be careful."), ("WET FLOOR", "amarillo", "The floor is wet. Walk slowly: you could slip and fall."),
          ("DO NOT ENTER", "rojo", "You must not go in here."), ("KEEP OUT", "rojo", "You must not go in here."), ("NO SMOKING", "rojo", "You can't smoke here."),
          ("FIRE EXIT", "verde", "Use this way out in a fire."), ("EMERGENCY EXIT", "verde", "The way out to use only in an emergency."),
          ("POISON", "rojo", "It can make you very sick or kill you."), ("FLAMMABLE", "rojo", "It can catch fire easily. Keep it away from heat."),
          ("HIGH VOLTAGE", "amarillo", "Strong electricity. Don't touch.")]


def lesson():
    P = C.Practicas()
    s1 = f"""<p>Signs are everywhere: on doors, streets, buses, stores, and at work. They use <strong>few words</strong>, often in <strong>capital letters</strong>, so you can read them fast. You don't need to read a long text: one or two words tell you what to do.</p>
<div class="letreros">{sign("STOP", "rojo", "stop")} {sign("EXIT", "verde")} {sign("CAUTION", "amarillo")} {sign("OPEN", "verde")} {sign("PULL", "blanco")}</div>
<h3>Three clues on every sign</h3>
<ol>
<li><strong>The words.</strong> Read them sound by sound, like you did in Lesson 1.2: <em>s-t-o-p, stop</em>.</li>
<li><strong>The color.</strong> Red often means stop, danger, or “no.” Yellow means be careful. Green means go, exit, or safety.</li>
<li><strong>The shape.</strong> The STOP sign has <strong>8 sides</strong>. It is the only sign with that shape, so you know it even from far away.</li>
</ol>
<p>Many signs also have a small picture (a person walking, a cigarette with a line across it). The picture helps, but the <strong>words</strong> tell you exactly what to do.</p>
{P("Check", "What color is the STOP sign?", ["green", "red", "yellow"], 1,
   {0: "Green usually means go or exit.", 2: "Yellow means be careful."}, "The STOP sign is <strong>red</strong>, with 8 sides.")}"""

    ev_rows = [[sign(t, c), m, d] for t, c, m, d in EVERYDAY]
    s2 = f"""<p>These signs help you every day. Many come in <strong>pairs of opposites</strong>: OPEN and CLOSED, PUSH and PULL, IN and OUT, ENTRANCE and EXIT.</p>
<p>{" ".join(LN.listen(w.lower(), w, 0.8) for w in ["OPEN", "CLOSED", "PUSH", "PULL", "ENTRANCE", "EXIT"])}</p>
{C.tabla("Everyday signs: what they mean and what you do", ["Sign", "It means…", "What you do"], ev_rows)}
{C.caja("tip", "PUSH or PULL?", "<p><strong>Push</strong>: move the door away from you. <strong>Pull</strong>: move the door toward you. Look for the word on the door, near the handle, before you try. Both words start with <strong>p</strong> and end with a different sound: pu<strong>sh</strong>, pu<strong>ll</strong>.</p>")}
{LN.puente('''<p>Cuidado con estos <strong>falsos amigos</strong> en los letreros:</p>
<ul>
<li><strong>EXIT</strong> = <em>salida</em>. No tiene nada que ver con «éxito» (que en inglés es <em>success</em>).</li>
<li><strong>PULL</strong> = <em>jale, tire</em>. <strong>PUSH</strong> = <em>empuje</em>. Como «push» suena parecido a «puje», mucha gente los confunde: fíjese en la última parte de la palabra, <em>-sh</em> o <em>-ll</em>.</li>
<li><strong>CAUTION</strong> = <em>precaución</em>, no «caución» (que es una fianza).</li>
<li><strong>RESTROOM</strong> = <em>baño</em> en un lugar público, no un cuarto para descansar.</li>
</ul>
<p>Y uno útil: <strong>ENTRANCE</strong> se parece a «entrada» porque viene del mismo origen. Muchas palabras de los letreros tienen hermanas en español: <em>emergency</em> (emergencia), <em>elevator</em> (elevador), <em>pharmacy</em> (farmacia).</p>''')}
{P("Check", "A door says <strong>PULL</strong>. What do you do?", ["Move the door toward you.", "Move the door away from you."], 0, {},
   "<strong>Pull</strong>: move it toward you. PUSH means away from you.")}"""

    sf_rows = [[sign(t, c, "stop" if t == "STOP" else ""), m] for t, c, m in SAFETY]
    s3 = f"""<p>Some signs protect your life. At work, the colors are not chosen at random: in the United States, the Occupational Safety and Health Administration (<strong>OSHA</strong>) sets the rules for safety signs.</p>
<ul>
<li><strong>DANGER</strong> signs are <strong>red</strong>, black, and white. Workers must learn that they mean <strong>immediate danger</strong>, and that special care is needed.</li>
<li><strong>CAUTION</strong> signs are <strong>yellow</strong> with black. They warn about a danger that <strong>could</strong> happen, or about an unsafe way of working.</li>
<li><strong>Safety instruction</strong> signs are <strong>white with green</strong>. They give general safety directions (for example, where the first aid kit is).</li>
</ul>
<p class="nota-fina">Source: OSHA, 29 CFR 1910.145, <em>Specifications for accident prevention signs and tags</em>, consulted November 28, 2026.</p>
<div class="letreros">{sign("DANGER", "rojo", small="HIGH VOLTAGE")} {sign("CAUTION", "amarillo", small="WET FLOOR")} {sign("SAFETY FIRST", "verde", small="FIRST AID KIT")}</div>
{C.tabla("Safety signs and what they mean", ["Sign", "It means…"], sf_rows)}
{C.caja("ojo", "DANGER is stronger than CAUTION", "<p>Both signs warn you, but <strong>DANGER</strong> means the harm is right there, now, and can be very serious. <strong>CAUTION</strong> means you could get hurt if you are not careful. When you see DANGER, stop and think before you take another step.</p>")}
{P("Check", "Which sign tells you about the <strong>most serious</strong> danger?", ["CAUTION", "DANGER", "WET FLOOR"], 1,
   {0: "CAUTION means be careful: you <em>could</em> get hurt.", 2: "WET FLOOR is a caution: walk slowly."}, "<strong>DANGER</strong>: immediate danger.")}"""

    cases = [
        ("You are at a store at 8 p.m. The door has this sign:", sign("CLOSED", "rojo", small="OPEN 9 AM – 6 PM"), "What do you do?",
         ["Come back tomorrow after 9 a.m.", "Go in and shop.", "Wait at the door until 7 p.m."], 0,
         "<strong>CLOSED</strong>, and it opens at 9 a.m. Come back tomorrow."),
        ("You are cleaning at work. You see this sign on a bottle:", sign("POISON", "rojo"), "What do you do?",
         ["Keep it away from food and drink.", "Use it to wash the dishes and cups.", "Pour some in a cup and smell it."], 0,
         "<strong>POISON</strong> can make you very sick or kill you. Keep it away from food, drink, and your face."),
        ("You are in a hospital hallway. A door says:", sign("DO NOT ENTER", "rojo") + " " + sign("STAFF ONLY", "blanco"), "Can you go in?",
         ["No. Only the people who work there can.", "Yes, you can go in if the door is open.", "Yes, you can go in if you are in a hurry."], 0,
         "<strong>DO NOT ENTER</strong> and <strong>STAFF ONLY</strong>: only workers can go in."),
    ]
    cs = []
    for intro, s, q, ops, ok, exp in cases:
        cs.append(f'<p>{intro}</p><div class="letreros">{s}</div>' + P("Check", q, ops, ok, {}, exp))
    s4 = f"""<p>Now put it all together: read the sign, think about where you are, and decide what to do.</p>
{"".join(cs)}"""

    sections = [("s1", "Why signs are easy to read", s1), ("s2", "Everyday signs", s2), ("s3", "Safety signs", s3), ("s4", "Read the sign, decide what to do", s4)]
    homework = [("Sign walk.", "On your way to the store or to work, find five signs. Write the words of each one in your notebook, in capital letters."),
                ("Opposites.", "Write the pairs: OPEN / CLOSED, PUSH / PULL, IN / OUT, ENTRANCE / EXIT. Read each pair out loud."),
                ("Safety check.", "Look under your kitchen sink or in your garage. Do any bottles say POISON, DANGER, CAUTION, or FLAMMABLE? Write the words you find."),
                ("Your building.", "Find the EXIT or FIRE EXIT signs in your building or at work. Do you know the way out in an emergency?")]
    quiz = [
        ("How many sides does a STOP sign have?", ["6", "8", "4"], 1, {0: "Count again: it has more.", 2: "That is a square."}, "<strong>8 sides</strong>."),
        ("A door says <strong>PUSH</strong>. What do you do?", ["Move the door away from you.", "Move the door toward you."], 0, {}, "<strong>Push</strong>: away from you."),
        ("What is the opposite of <strong>OPEN</strong>?", ["IN", "CLOSED", "EXIT"], 1, {0: "The opposite of IN is OUT.", 2: "The opposite of EXIT is ENTRANCE."}, "<strong>CLOSED</strong>."),
        ("What does <strong>EXIT</strong> mean?", ["the way in", "the way out", "be careful"], 1, {0: "That is ENTRANCE.", 2: "That is CAUTION."}, "<strong>EXIT</strong> = the way out."),
        ("Which color means <strong>be careful</strong> on a safety sign?", ["yellow", "green", "blue"], 0, {1: "Green is for exits and safety directions.", 2: "Blue is often for information."}, "<strong>Yellow</strong>: CAUTION."),
        ("Which sign means the danger is <strong>serious and right there</strong>?", ["CAUTION", "DANGER", "EXIT"], 1, {0: "CAUTION means you could get hurt.", 2: "EXIT is the way out."}, "<strong>DANGER</strong>."),
        ("A bottle says <strong>FLAMMABLE</strong>. What does it mean?", ["It can catch fire easily.", "It is safe to drink.", "It is for cleaning floors."], 0,
         {1: "No! It means it burns easily.", 2: "The word tells you about fire, not about floors."}, "<strong>FLAMMABLE</strong>: it can catch fire easily."),
        ("You see <strong>NO PARKING</strong>. What can't you do?", ["walk here", "leave your car here", "wait for the bus here"], 1, {0: "You can walk.", 2: "This sign is about cars."}, "You can't <strong>leave your car</strong> there."),
        ("You see <strong>WET FLOOR</strong>. What do you do?", ["Run.", "Walk slowly and carefully.", "Go back home."], 1, {0: "You could slip and fall.", 2: "You can go on, carefully."}, "Walk <strong>slowly</strong>: you could slip."),
        ("Which word does <strong>not</strong> belong with the others?", ["ENTRANCE", "IN", "OUT"], 2, {0: "ENTRANCE is a way in.", 1: "IN is a way in."}, "<strong>OUT</strong> is the way out; the other two are ways in."),
    ]
    rows_r = [
        ("Reading sign words", "I read the words on common signs by myself.", "I read most of them; long words take time.", "I need help with most signs (<a href=\"#s2\">review section 2</a>)."),
        ("Safety signs", "I know what DANGER, CAUTION, POISON, and FLAMMABLE mean.", "I know some of them.", "I don't know them yet (<a href=\"#s3\">review section 3</a>)."),
        ("Deciding what to do", "I read a sign and know what to do in that place.", "I need to think about it for a while.", "I am not sure what to do (<a href=\"#s4\">review section 4</a>)."),
    ]
    closing = "<p>You finished Topic 1: the alphabet, the short vowels, and the signs around you. In Topic 2 you will meet the <strong>long vowels</strong> and the “magic” silent e (<em>cap → cape</em>), and you will learn the words you see most often in everything you read.</p>"
    glossary = [("Sign", "A board or label with a few words (and often a picture) that tells you something or what to do."), ("Opposite", "A word that means the other way: open / closed."),
                ("Danger", "Something that can hurt you badly or kill you right now."), ("Caution", "Be careful: something could hurt you."),
                ("Flammable", "It can catch fire easily."), ("Poison", "Something that can make you very sick or kill you if it gets into your body.")]
    connection = ("<p>You can read short words sound by sound. Now you will read the words that are all around you: on doors, on the street, and at work.</p>"
                  "<p><strong>What you need:</strong> your notebook and, for the homework, a short walk around your neighborhood or your workplace.</p>")
    estd = LN.standards(["R.2.1"], fund=["RF.3", "RF.4"])
    return C.pagina_leccion(N, LN.title(N), "Few words, big meaning: the signs that guide you and keep you safe.", ["Reading foundations", "Everyday reading"],
                            ["<strong>Read</strong> common signs: OPEN, CLOSED, PUSH, PULL, ENTRANCE, EXIT.", "<strong>Use</strong> the words, color, and shape of a sign to understand it.",
                             "<strong>Know</strong> the safety words DANGER, CAUTION, POISON, and FLAMMABLE.", "<strong>Decide</strong> what to do when you read a sign."],
                            estd, connection, sections, homework, quiz, rows_r, closing,
                            (None, 'Next: Topic 2 · Long vowels, silent e, and the most common words (coming soon). <a href="./">All Level 1 lessons</a>'), glossary, P)


# ---------------------------------------------------------------- practice
def bank_meaning():
    pool = [(t, c, m) for t, c, m, _ in EVERYDAY] + SAFETY
    seen, b = set(), []
    for t, c, m in pool:
        if m in seen:
            continue
        seen.add(m)
        others = random.Random(t).sample([x[2] for x in pool if x[2] != m], 2)
        b.append({"enun": f'<div class="letreros">{sign(t, c, "stop" if t == "STOP" else "")}</div>What does this sign mean?', "ops": [m] + others, "ok": 0,
                  "pista": "Read the words sound by sound. Think about where you might see this sign.", "exp": f"<strong>{t}</strong>: {m}"})
    return b


def bank_do():
    b = []
    for t, c, m, d in EVERYDAY:
        others = random.Random(t + "d").sample(sorted({x[3] for x in EVERYDAY if x[3] != d}), 2)
        b.append({"enun": f'<div class="letreros">{sign(t, c)}</div>You see this sign. What do you do?', "ops": [d] + others, "ok": 0,
                  "pista": "Read the sign out loud. What does it tell you to do?", "exp": f"<strong>{t}</strong>: {d}"})
    return b


def bank_opposite():
    pairs = [("OPEN", "CLOSED"), ("PUSH", "PULL"), ("IN", "OUT"), ("ENTRANCE", "EXIT"), ("UP", "DOWN"), ("ON", "OFF"), ("STOP", "GO"), ("MEN", "WOMEN"), ("HOT", "COLD")]
    words = [w for p in pairs for w in p]
    b = []
    for a, z in pairs:
        for x, y in ((a, z), (z, a)):
            others = random.Random(x).sample([w for w in words if w not in (x, y)], 2)
            b.append({"enun": f"What is the <strong>opposite</strong> of <strong class=\"grande\">{x}</strong>?", "ops": [y] + others, "ok": 0,
                      "pista": "The opposite tells you the other way.", "exp": f"<strong>{x}</strong> ↔ <strong>{y}</strong>."})
    return b


def bank_level():
    items = [("DANGER", "rojo", 0), ("CAUTION", "amarillo", 1), ("WET FLOOR", "amarillo", 1), ("HIGH VOLTAGE", "amarillo", 1), ("POISON", "rojo", 0),
             ("FIRST AID KIT", "verde", 2), ("FIRE EXIT", "verde", 2), ("EMERGENCY EXIT", "verde", 2), ("FLAMMABLE", "rojo", 0)]
    labels = ["serious danger right now", "be careful", "safety information"]
    expl = ["Red DANGER-type words warn about serious harm.", "Yellow CAUTION-type signs say: be careful.", "Green signs give safety information, like where to go or where the first aid kit is."]
    return [{"enun": f'<div class="letreros">{sign(t, c)}</div>What kind of sign is it?', "ops": labels, "ok": k, "enOrden": True,
             "pista": "Look at the color and read the words.", "exp": f"<strong>{t}</strong>: {labels[k]}. {expl[k]}"} for t, c, k in items]


def practice():
    mods = [
        ("meaning", "What does the sign mean?", C.om("m1", "Read the words. Use the color and the shape as clues.")),
        ("do", "What do you do?", C.om("m2", "Read the sign and decide.")),
        ("opposites", "Opposites", C.om("m3", "Many signs come in pairs: OPEN and CLOSED, PUSH and PULL.")),
        ("safety", "What kind of safety sign?", C.om("m4", "Red: serious danger. Yellow: be careful. Green: safety information.")),
    ]
    js = (C.js_datos("MEA", bank_meaning()) + C.js_datos("DO", bank_do()) + C.js_datos("OPP", bank_opposite()) + C.js_datos("LEV", bank_level()) +
          'creaBanco("m1", MEA);\ncreaBanco("m2", DO);\ncreaBanco("m3", OPP);\ncreaBanco("m4", LEV);\n')
    return C.pagina_practica(N, LN.title(N), "Four activities · the exercises change every time · two tries on each one", mods, js)


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
