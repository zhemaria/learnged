# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 2 · Lesson 5.3 · Text features.
The article "Ready for Winter" is a sample article written for this lesson, with general safety advice and no statistics.
Use: python3 tools/build_rla2_5_3.py
"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C

LN.level(2)
N = "5-3"

ARTICLE = """<article class="articulo-en" aria-label="Sample article: Ready for Winter">
<p class="ae-feat">TITLE</p><h3 class="ae-titulo">Ready for Winter</h3>
<p class="ae-feat">SUBTITLE</p><p class="ae-sub">Simple steps to keep your family warm and safe when the cold comes</p>
<p>Winter can be beautiful, but cold weather also brings <strong>risks</strong>: icy sidewalks, power outages, and heating problems. A little planning makes a big difference.</p>
<p class="ae-feat">HEADING</p><h4 class="ae-h">At home</h4>
<p>Check your <strong>smoke alarms</strong> and <strong>carbon monoxide (CO) alarms</strong> before winter starts. Never use a stove or an oven to heat your home.</p>
<p class="ae-feat">BULLETED LIST</p><ul class="ae-lista"><li>Keep flashlights and extra batteries in one place.</li><li>Have blankets ready for each person.</li><li>Keep a few days of food that doesn't need cooking.</li></ul>
<p class="ae-feat">HEADING</p><h4 class="ae-h">On the road</h4>
<p class="ae-feat">NUMBERED STEPS</p><ol class="ae-lista"><li>Fill the gas tank before a storm.</li><li>Clean all the snow off your car, including the roof and the lights.</li><li>Drive slowly and leave extra space between cars.</li></ol>
<p class="ae-feat">PICTURE AND CAPTION</p><figure class="ae-fig"><div class="ae-img" role="img" aria-label="A house with snow and a broom">🏠❄️🧹</div><figcaption>Clear snow and ice from your steps and sidewalk so no one falls.</figcaption></figure>
<p class="ae-feat">SIDEBAR (TEXT BOX)</p><aside class="ae-caja"><p><strong>Did you know?</strong> Carbon monoxide has no color and no smell. That is why you need a CO alarm: it can warn you when you can't see or smell the danger.</p></aside>
<p class="ae-feat">TABLE</p><table class="tabla-ej ae-tab"><caption>Winter words</caption><thead><tr><th scope="col">Word</th><th scope="col">Meaning</th></tr></thead>
<tbody><tr><td><strong>Frostbite</strong></td><td>skin damage from extreme cold</td></tr><tr><td><strong>Power outage</strong></td><td>when the electricity goes off</td></tr><tr><td><strong>Wind chill</strong></td><td>how cold it feels with the wind</td></tr></tbody></table>
</article>"""


def lesson():
    P = C.Practicas()
    s1 = f"""<p><strong>Text features</strong> are the parts of a text that help you find information quickly: titles, headings, bold words, lists, pictures with captions, text boxes, and tables. Before you read every word, look at the text features: they show you how the text is organized.</p>
{ARTICLE}
<p class="nota-fina">Sample article written for this lesson. The small gray labels (TITLE, HEADING…) show the name of each feature; real articles don't have them.</p>"""

    s2 = f"""{C.tabla("Text features and what they do", ["Feature", "What it does"], [["<strong>Title</strong>", "tells the topic of the whole text"], ["<strong>Subtitle</strong>", "gives more information about the title"],
        ["<strong>Headings</strong>", "divide the text into sections and tell what each section is about"], ["<strong>Bold words</strong>", "show important words, often key vocabulary"],
        ["<strong>Bulleted list</strong>", "shows several items, in no special order"], ["<strong>Numbered steps</strong>", "show steps in order"],
        ["<strong>Picture and caption</strong>", "show something; the caption explains the picture"], ["<strong>Sidebar (text box)</strong>", "gives extra information related to the topic"],
        ["<strong>Table</strong>", "organizes information in rows and columns"]])}
{P("Check", "You want to know what to do with your car. Where do you look first?", ["the heading “On the road”", "the title", "the table"], 0,
   {1: "The title is about the whole text.", 2: "The table has winter words."}, "The heading <strong>On the road</strong> tells you that section is about cars and driving.")}
{P("Check", "Why are the steps under “On the road” numbered?", ["They are steps to do in order.", "They are not important.", "They are a table."], 0,
   {1: "They are important.", 2: "They are a list."}, "Numbered steps go <strong>in order</strong>.")}"""

    s3 = f"""<p>Use text features in three moments:</p>
<ol><li><strong>Before reading (preview):</strong> read the title, the headings, and the bold words. Ask: what will I learn?</li>
<li><strong>While reading:</strong> use the headings to know where you are, and the captions to understand the pictures.</li>
<li><strong>To find an answer:</strong> go straight to the heading or the table that has the information, instead of reading everything again.</li></ol>
{C.caja("tip", "Online, too", "<p>Websites have their own features: menus, links (underlined words you can click), search boxes, and buttons. On a government or clinic website, the menu works like the headings of an article.</p>")}
{LN.puente('''<p>Palabras de las partes de un texto: <em>heading</em> = encabezado, subtítulo de sección; <em>caption</em> = pie de foto; <em>bullet</em> = viñeta (el puntito de una lista); <em>sidebar</em> = recuadro lateral; <em>bold</em> = negrita. Y ojo: <em>title</em> es el título, pero un <em>headline</em> es el titular de una noticia.</p>''')}
{P("Check", "What does the caption of the picture tell you?", ["Clear snow and ice so no one falls.", "Buy a new house.", "Drive slowly."], 0,
   {1: "Read the words under the picture.", 2: "That is in the numbered steps."}, "The caption: <strong>clear snow and ice from your steps</strong>.")}"""

    s4 = f"""<p>Answer using the article. Use the features to find each answer fast.</p>
{P("Check", "What is <strong>wind chill</strong>?", ["how cold it feels with the wind", "skin damage from cold", "when the electricity goes off"], 0,
   {1: "That is frostbite.", 2: "That is a power outage."}, "In the table: <strong>how cold it feels with the wind</strong>.")}
{P("Check", "Why do you need a CO alarm?", ["Carbon monoxide has no color and no smell.", "It keeps the house warm.", "It turns on the lights."], 0,
   {1: "It is an alarm, not a heater.", 2: "Read the sidebar."}, "The sidebar says CO has <strong>no color and no smell</strong>.")}
{P("Check", "What is the main idea of the whole article?", ["A little planning keeps your family safe in winter.", "Snow is beautiful.", "Fill the gas tank."], 0,
   {1: "The article says it, but it is not the main point.", 2: "That is one step."}, "Look at the title, subtitle, and first paragraph: <strong>planning keeps you safe in winter</strong>.")}"""

    sections = [("s1", "A sample article", s1), ("s2", "What each feature does", s2), ("s3", "How to use text features", s3), ("s4", "Find the answers", s4)]
    homework = [("Preview.", "Take a magazine, a flyer, or a website. Before reading, write the title and the headings. What do you think you will learn?"),
                ("Find the features.", "In a news article, find and name four text features."),
                ("Your own.", "Make a short guide (for example, “Ready for Summer”) with a title, two headings, a list, and a picture with a caption."),
                ("Online.", "Open your clinic's or your city's website. Use the menu to find the phone number.")]
    quiz = [
        ("Text features help you…", ["find information quickly and see how the text is organized", "skip the whole text", "write faster"], 0, {1: "They help you read, not skip.", 2: "They are for reading."}, "Find information <strong>quickly</strong>."),
        ("Headings…", ["divide the text into sections", "are the last sentence", "are pictures"], 0, {1: "They are inside the text.", 2: "They are words."}, "They <strong>divide the text</strong> into sections."),
        ("A caption…", ["explains a picture", "is a list", "is the title"], 0, {1: "No.", 2: "No."}, "It <strong>explains a picture</strong>."),
        ("Numbered steps show…", ["steps in order", "items in no order", "the title"], 0, {1: "That is a bulleted list.", 2: "No."}, "Steps <strong>in order</strong>."),
        ("Bold words usually show…", ["important words", "mistakes", "the author's name"], 0, {1: "No.", 2: "No."}, "<strong>Important words</strong>."),
        ("A sidebar gives…", ["extra information related to the topic", "the main idea", "a list of steps"], 0, {1: "The main idea is in the text.", 2: "Not usually."}, "<strong>Extra information.</strong>"),
        ("What should you read first to preview a text?", ["the title and headings", "the last paragraph", "only the pictures"], 0, {1: "Start at the top.", 2: "Words matter too."}, "<strong>The title and headings.</strong>"),
        ("In the article, what is a power outage?", ["when the electricity goes off", "a kind of heater", "a snowstorm"], 0, {1: "Read the table.", 2: "Read the table."}, "<strong>When the electricity goes off.</strong>"),
        ("Where does the article's advice about blankets and batteries appear?", ["in a bulleted list under “At home”", "in the table", "in the caption"], 0, {1: "The table has words.", 2: "The caption is about snow."}, "In the <strong>bulleted list</strong> under “At home.”"),
        ("On a website, the menu works like…", ["the headings of an article", "a caption", "a bold word"], 0, {1: "No.", 2: "No."}, "Like the <strong>headings</strong>."),
    ]
    rows_r = [
        ("Naming features", "I name nine text features and what they do.", "I know some of them.", "I am not sure (<a href=\"#s2\">review section 2</a>)."),
        ("Previewing", "I preview a text with its title and headings before reading.", "I do it sometimes.", "I start reading at the first word (<a href=\"#s3\">review section 3</a>)."),
        ("Finding answers", "I go straight to the feature that has the answer.", "I read everything again to find it.", "I can't find answers (<a href=\"#s4\">review section 4</a>)."),
    ]
    closing = "<p>You finished Topic 5: main idea, details, and text features. In Topic 6 you will go back to <strong>stories</strong>, now longer ones: characters' traits and motives, plot, and theme.</p>"
    glossary = [("Text features", "Parts of a text that help you find information: headings, bold words, captions, lists…"), ("Heading", "A short title for a section."),
                ("Caption", "The words that explain a picture."), ("Sidebar", "A box with extra information."), ("Preview", "Look over a text before you read it.")]
    connection = ("<p>You can find main ideas and details. Today you will use the features of informational texts to find information fast.</p><p><strong>What you need:</strong> your notebook and, for the homework, a magazine, a flyer, or a website.</p>")
    estd = LN.standards(["R.5.1", "R.2.1"])
    return C.pagina_leccion(N, LN.title(N), "Titles, headings, captions: the map of the text.", ["Reading", "Informational texts"],
                            ["<strong>Name</strong> common text features and what they do.", "<strong>Preview</strong> a text with its features.",
                             "<strong>Use</strong> features to find information fast.", "<strong>Find</strong> the main idea of an article with its title and headings."],
                            estd, connection, sections, homework, quiz, rows_r, closing,
                            (None, 'Next: Topic 6 · Stories: character, setting, problem, and theme (coming soon). <a href="./">All Level 2 lessons</a>'), glossary, P)


# ---------------------------------------------------------------- practice
FEATS = [("tells the topic of the whole text", "title"), ("divides the text into sections", "heading"), ("explains a picture", "caption"), ("shows important words", "bold words"),
         ("shows items in no special order", "bulleted list"), ("shows steps in order", "numbered steps"), ("gives extra information in a box", "sidebar"),
         ("organizes information in rows and columns", "table"), ("gives more information about the title", "subtitle")]


def bank_feat():
    names = [x[1] for x in FEATS]
    b = []
    for d, n in FEATS:
        others = random.Random(n).sample([x for x in names if x != n], 2)
        b.append({"enun": f"Which text feature <strong>{d}</strong>?", "ops": [n] + others, "ok": 0, "pista": "Think about the sample article.", "exp": f"The <strong>{n}</strong> {d}."})
    return b


def bank_where():
    items = [("You want to know how to make a recipe, step by step.", "numbered steps", ["a sidebar", "the caption"]),
             ("You want to know what a word in bold means.", "the glossary or a table of words", ["the title", "a picture"]),
             ("You want to know what a photo shows.", "the caption", ["the heading", "the numbered steps"]),
             ("You want to find the section about prices on a long flyer.", "the headings", ["the captions", "the bold words"]),
             ("You want to know what the whole article is about before reading.", "the title and subtitle", ["the last sentence", "the table"]),
             ("You want to compare the prices of three phone plans.", "a table", ["a caption", "a heading"])]
    return [{"enun": f"{s} Where do you look?", "ops": [ok] + w, "ok": 0, "pista": "Which feature has that kind of information?", "exp": f"<strong>{ok}</strong>."} for s, ok, w in items]


def bank_article():
    items = [("What should you never use to heat your home?", "a stove or an oven", ["blankets", "a CO alarm"]), ("What should you do before a storm?", "fill the gas tank", ["use the oven", "turn off the alarms"]),
             ("What is frostbite?", "skin damage from extreme cold", ["how cold it feels with wind", "a power outage"]),
             ("How many sections (headings) does the article have?", "two", ["one", "five"]), ("What should each person have ready at home?", "blankets", ["a new car", "a stove"])]
    return [{"enun": f"{ARTICLE}{q}", "ops": [ok] + w, "ok": 0, "pista": "Use the headings, lists, sidebar, and table.", "exp": f"<strong>{ok}</strong>."} for q, ok, w in items]


def practice():
    mods = [
        ("features", "Name the feature", C.om("m1", "What does each feature do?")),
        ("where", "Where do you look?", C.om("m2", "Choose the feature that has the information.")),
        ("article", "Use the article", C.om("m3", "Find the answers fast with the features.")),
    ]
    js = (C.js_datos("FE", bank_feat()) + C.js_datos("WH", bank_where()) + C.js_datos("AR", bank_article()) +
          'creaBanco("m1", FE);\ncreaBanco("m2", WH);\ncreaBanco("m3", AR);\n')
    return C.pagina_practica(N, LN.title(N), "Three activities · the exercises change every time · two tries on each one", mods, js)


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
