# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 1 · Lesson 6.2 · Where and when: the setting.
"Snow Day" and "The Night Shift" are original stories written for this lesson.
Use: python3 tools/build_rla1_6_2.py
"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C

LN.level(1)
N = "6-2"

SNOW = ["It was a cold morning in January. Outside the window of the small apartment on Sheridan Road, everything was white.",
        "Gloria turned on the radio. “All Chicago Public Schools are closed today because of the snow,” the man said.",
        "Her two kids cheered and ran to get their boots. Gloria called her job at the bakery. “The buses are very slow,” said her boss. “Come in at noon.”",
        "That morning, Gloria and the kids built a snowman in the park across the street. At eleven, she made hot chocolate. Then she walked carefully to the bus stop."]
NIGHT = ["At two o'clock in the morning, the hospital was quiet. The lights in the hallway were low, and the only sound was the hum of the machines.",
         "Joe pushed his cleaning cart past the nurses' station. He liked the night shift. Nobody was in a hurry, and he could listen to music while he mopped.",
         "Near the window of room 412, an old man was awake. “I can't sleep,” he said. Joe stopped and talked with him for a few minutes about baseball.",
         "When the sun came up at six, Joe's shift was almost over. The day workers started to arrive, and the hallway was full of noise again."]


def para(lines):
    return "".join(f"<p>{x}</p>" for x in lines)


def lesson():
    P = C.Practicas()
    s1 = f"""<p>The <strong>setting</strong> of a story is <strong>where</strong> and <strong>when</strong> it happens. Where can be a city, a building, a room, or a street. When can be a time of day, a day of the week, a season, or a year.</p>
<div class="texto-lectura"><p class="tit-texto"><strong>Snow Day</strong></p>{para(SNOW)}</div>
<p>{LN.listen(" ".join(SNOW), "Listen to the story", 0.85)}</p>
<p class="nota-fina">Original story written for this lesson. Gloria and her family are invented.</p>
{C.tabla("The setting of “Snow Day”", ["Question", "Clue in the story"], [["Where?", "a small apartment on Sheridan Road, in Chicago; a park; a bus stop"],
        ["When?", "a cold morning in January; a school day"]])}
{P("Check", "When does the story happen?", ["on a cold morning in January", "on a hot summer night", "on a Sunday afternoon"], 0,
   {1: "There is snow in the story.", 2: "Read the first sentence."}, "<strong>A cold morning in January.</strong>")}"""

    s2 = f"""<p>Sometimes a story doesn't say “It was 2 a.m. in a hospital.” You have to use <strong>clues</strong>: words about light, sounds, people, and things.</p>
<div class="texto-lectura"><p class="tit-texto"><strong>The Night Shift</strong></p>{para(NIGHT)}</div>
<p>{LN.listen(" ".join(NIGHT), "Listen to the story", 0.85)}</p>
<p class="nota-fina">Original story written for this lesson. Joe and the hospital are invented.</p>
{C.tabla("Clues about the setting", ["Clue", "What it tells you"], [["“the nurses' station,” “room 412,” “machines”", "where: a hospital"],
        ["“two o'clock in the morning,” “lights were low,” “quiet”", "when: in the middle of the night"], ["“When the sun came up… the hallway was full of noise”", "time passes: it is morning"]])}
{P("Check", "Where does “The Night Shift” happen?", ["in a hospital", "in a school", "in a store"], 0, {1: "Look for clues: nurses, room 412, machines.", 2: "Look for clues: nurses, room 412, machines."},
   "<strong>In a hospital</strong>.")}"""

    s3 = f"""<p>The setting is not just a background. It can <strong>cause</strong> the events of the story.</p>
<ul>
<li>In “Snow Day,” the <strong>snow</strong> closes the schools and slows the buses. Without the snow, Gloria would go to work and the kids to school. No snowman, no hot chocolate.</li>
<li>In “The Night Shift,” the <strong>quiet night</strong> lets Joe stop and talk with a man who can't sleep. In the busy day, he might not have time.</li>
</ul>
{C.caja("tip", "Ask “What if?”", "<p>To see why the setting matters, change it: <em>What if “Snow Day” happened in July?</em> The whole story would be different. If the story changes a lot, the setting is important.</p>")}
{P("Check", "Why does Gloria go to work at noon?", ["The snow makes the buses slow.", "She is sick.", "The bakery is closed."], 0,
   {1: "Nothing in the story says she is sick.", 2: "Her boss tells her to come in at noon."}, "Because of the <strong>snow</strong>: the buses are very slow.")}"""

    s4 = f"""<p>Small words tell you where and when: <strong>in, on, at</strong>. They follow a pattern:</p>
{C.tabla("in, on, at", ["", "Place", "Time"], [["<strong>in</strong>: a big area or inside", "in Chicago, in the kitchen, in the park", "in January, in the morning, in 2026, in winter"],
        ["<strong>on</strong>: a surface or a street", "on Sheridan Road, on the bus, on the table", "on Monday, on December 25, on my birthday"],
        ["<strong>at</strong>: an exact point", "at the bus stop, at work, at home", "at noon, at 2 a.m., at night"]])}
{LN.puente('''<p>En español usamos <em>en</em> para casi todo: «en Chicago», «en la calle Sheridan», «en la parada», «en enero», «el lunes», «a las dos». En inglés hay que elegir entre tres:</p>
<ul>
<li><strong>in</strong> para lugares grandes y meses o años: <em>in Chicago, in January</em>.</li>
<li><strong>on</strong> para calles, días y fechas: <em>on Sheridan Road, on Monday</em>.</li>
<li><strong>at</strong> para un punto exacto y la hora: <em>at the bus stop, at 2 a.m.</em></li>
</ul>
<p>Un error típico es «in Monday» o «in the bus stop». Fíjese en la tabla y practique con su propia rutina.</p>''')}
{P("Check", "Choose the right word: My appointment is ___ Friday.", ["on", "in", "at"], 0, {1: "in is for months and years.", 2: "at is for exact times."}, "<strong>on</strong> Friday: days take on.")}
{P("Check", "Choose the right word: The class starts ___ 6 p.m.", ["at", "on", "in"], 0, {1: "on is for days.", 2: "in is for months and years."}, "<strong>at</strong> 6 p.m.: exact times take at.")}"""

    sections = [("s1", "Where and when", s1), ("s2", "Clues about the setting", s2), ("s3", "Why the setting matters", s3), ("s4", "Words for where and when: in, on, at", s4)]
    homework = [("Your setting.", "Write three sentences about where and when you are right now. Use in, on, and at."),
                ("What if?", "Imagine “The Night Shift” happens at noon. Write two things that would be different."),
                ("Clues.", "Write a short paragraph about a place you know (a kitchen, a bus, a park) without saying its name. Can someone guess it from your clues?"),
                ("Read and find.", "In a story, a song, or a TV show this week, notice where and when it happens.")]
    quiz = [
        ("The <strong>setting</strong> of a story is…", ["where and when it happens", "who is in it", "how it ends"], 0, {1: "Those are the characters.", 2: "That is the ending."}, "<strong>Where and when</strong>."),
        ("Where does Gloria live?", ["in an apartment on Sheridan Road", "in a house in the park", "at the bakery"], 0, {1: "The park is across the street.", 2: "The bakery is her job."}, "<strong>In an apartment on Sheridan Road.</strong>"),
        ("Why are the schools closed?", ["because of the snow", "because it is Sunday", "because of a holiday"], 0, {1: "The radio gives the reason.", 2: "The radio gives the reason."}, "<strong>Because of the snow.</strong>"),
        ("What time is it at the start of “The Night Shift”?", ["2 a.m.", "2 p.m.", "6 p.m."], 0, {1: "Read the first sentence: in the morning.", 2: "Read the first sentence."}, "<strong>Two o'clock in the morning.</strong>"),
        ("Which clue tells you the story happens in a hospital?", ["the nurses' station", "the music", "the baseball talk"], 0, {1: "You can listen to music anywhere.", 2: "People talk about baseball anywhere."}, "<strong>The nurses' station</strong> (and room 412)."),
        ("At the end of “The Night Shift,” what time is it?", ["morning", "midnight", "noon"], 0, {1: "The sun came up.", 2: "The sun came up at six."}, "<strong>Morning</strong>: the sun came up."),
        ("Choose: I live ___ Chicago.", ["in", "on", "at"], 0, {1: "on is for streets.", 2: "at is for an exact point."}, "<strong>in</strong> Chicago."),
        ("Choose: Wait for me ___ the bus stop.", ["at", "in", "on"], 0, {1: "in is for big areas.", 2: "on is for streets and surfaces."}, "<strong>at</strong> the bus stop."),
        ("Choose: My birthday is ___ March.", ["in", "on", "at"], 0, {1: "on is for days and dates.", 2: "at is for times."}, "<strong>in</strong> March."),
        ("How can a setting change a story?", ["It can cause events, like snow closing schools.", "It never changes anything."], 0, {}, "The setting can <strong>cause events</strong>."),
    ]
    rows_r = [
        ("Where and when", "I find where and when a story happens.", "I find one of them.", "I am not sure (<a href=\"#s1\">review section 1</a>)."),
        ("Clues", "I use clues to figure out the setting when it isn't said.", "I need the setting to be written.", "I can't find the clues (<a href=\"#s2\">review section 2</a>)."),
        ("in, on, at", "I use in, on, and at for places and times.", "I mix them up sometimes.", "I use the same one for everything (<a href=\"#s4\">review section 4</a>)."),
    ]
    closing = "<p>You can find who, what, where, and when. Next you will put the events of a story <strong>in order</strong>, with words like first, then, and finally.</p>"
    glossary = [("Setting", "Where and when a story happens."), ("Clue", "A detail that helps you figure something out."), ("Shift", "The hours a person works.")]
    connection = ("<p>You know who is in a story and what happens. Today you will find where and when it happens, even when the story doesn't say it directly.</p>"
                  "<p><strong>What you need:</strong> your notebook.</p>")
    estd = LN.standards(["R.3.2", "R.3.4"], fund=["RF.4"])
    return C.pagina_leccion(N, LN.title(N), "Where and when: the world of the story.", ["Reading", "Stories"],
                            ["<strong>Find</strong> where and when a story happens.", "<strong>Use</strong> clues to figure out the setting.",
                             "<strong>Explain</strong> how the setting can cause events.", "<strong>Use</strong> in, on, and at for places and times."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("6-3", LN.title("6-3")), glossary, P)


# ---------------------------------------------------------------- practice
SCENES = [("The smell of bread filled the air. Trays of cookies came out of the hot ovens.", "a bakery", ["a library", "a bus"]),
          ("Kids ran to their desks when the bell rang. The teacher wrote the date on the board.", "a school", ["a hospital", "a bank"]),
          ("People waited in line with their carts. A voice said, “Cleanup in aisle five.”", "a grocery store", ["a park", "a church"]),
          ("The doors closed, and the train moved. “Next stop, Belmont,” said the voice.", "a train", ["a kitchen", "a bakery"]),
          ("The doctor looked at the X-ray. A nurse brought a wheelchair.", "a hospital", ["a gas station", "a school"]),
          ("Ducks swam in the pond. Children played on the swings, and dogs ran on the grass.", "a park", ["an office", "a train"]),
          ("Phones rang. People typed on computers in small cubicles.", "an office", ["a farm", "a beach"]),
          ("The cows needed water, and the chickens needed food. The sun was coming up over the fields.", "a farm", ["a city office", "a mall"])]
WHEN = [("The sun went down, and the streetlights came on.", "in the evening", ["in the morning", "at noon"]), ("Leaves fell from the trees, red and yellow.", "in the fall", ["in the spring", "in the summer"]),
        ("The alarm rang at 6 a.m. She made coffee and woke up the kids for school.", "in the morning", ["at night", "in the afternoon"]),
        ("It was so hot that the kids played in the water from the fire hydrant.", "in the summer", ["in the winter", "in the fall"]),
        ("Everyone ate turkey, and the parade was on TV.", "on Thanksgiving", ["on New Year's Day", "on Labor Day"]),
        ("The moon was bright, and everyone in the house was asleep.", "at night", ["at noon", "in the morning"]),
        ("We wore heavy coats, and ice covered the sidewalk.", "in the winter", ["in the summer", "in the spring"]),
        ("At lunch time, the sun was right above us.", "at noon", ["at midnight", "at 6 a.m."])]
PREP = [("I work ___ a restaurant.", "at"), ("She was born ___ Mexico.", "in"), ("The meeting is ___ Tuesday.", "on"), ("Let's meet ___ 3 p.m.", "at"),
        ("We moved here ___ 2019.", "in"), ("My apartment is ___ Lawrence Avenue.", "on"), ("The kids are ___ school.", "at"), ("It snows a lot ___ January.", "in"),
        ("I'm ___ the bus right now.", "on"), ("The party is ___ December 31.", "on"), ("I sleep ___ night.", "at"), ("The milk is ___ the refrigerator.", "in")]


def bank_where():
    return [{"enun": f'<div class="texto-breve"><p>{t}</p></div>Where does this happen?', "ops": [ok] + w, "ok": 0, "pista": "Look for clues: things, people, sounds, smells.", "exp": f"<strong>{ok}</strong>" + ("" if ok[-1] in ".?!" else ".")} for t, ok, w in SCENES]


def bank_when():
    return [{"enun": f'<div class="texto-breve"><p>{t}</p></div>When does this happen?', "ops": [ok] + w, "ok": 0, "pista": "Look for clues: light, weather, food, what people do.", "exp": f"<strong>{ok}</strong>" + ("" if ok[-1] in ".?!" else ".")} for t, ok, w in WHEN]


def bank_prep():
    labels = ["in", "on", "at"]
    return [{"enun": f"Choose the right word: <strong>{s}</strong>", "ops": labels, "ok": labels.index(ok), "enOrden": True,
             "pista": "in: big areas, inside, months, years. on: streets, days, dates, buses. at: exact places and times.", "exp": s.replace("___", f"<strong>{ok}</strong>")} for s, ok in PREP]


def practice():
    mods = [
        ("where", "Where does it happen?", C.om("m1", "Use the clues.")),
        ("when", "When does it happen?", C.om("m2", "Light, weather, and what people do are clues.")),
        ("in-on-at", "in, on, or at?", C.om("m3", "Choose the word for the place or the time.")),
    ]
    js = (C.js_datos("WH", bank_where()) + C.js_datos("WN", bank_when()) + C.js_datos("PR", bank_prep()) +
          'creaBanco("m1", WH);\ncreaBanco("m2", WN);\ncreaBanco("m3", PR);\n')
    return C.pagina_practica(N, LN.title(N), "Three activities · the exercises change every time · two tries on each one", mods, js)


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
