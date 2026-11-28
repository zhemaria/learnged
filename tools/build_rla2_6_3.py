# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 2 · Lesson 6.3 · Theme: the message of a story.
"The Gift" is a retelling in simple English of O. Henry's "The Gift of the Magi" (1905, public domain).
Use: python3 tools/build_rla2_6_3.py
"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C

LN.level(2)
N = "6-3"

GIFT = ["It was the day before Christmas in New York, more than a hundred years ago. Della counted her money three times: one dollar and eighty-seven cents. That was all she had saved to buy a present for her husband, Jim.",
        "Jim and Della were poor, but they had two treasures. Jim had a gold watch that had belonged to his father and grandfather. Della had long, beautiful brown hair that fell below her knees.",
        "Della looked in the mirror for a long time. Then she put on her old coat and went out. She sold her hair to a woman who made wigs, for twenty dollars. With the money, she bought a simple, elegant chain for Jim's watch.",
        "At seven o'clock, Jim came home. When he saw Della's short hair, he stood still, with a strange look on his face. “Don't look at me that way,” Della said. “I sold my hair because I couldn't live through Christmas without giving you a present. It will grow back!”",
        "Jim took a small package from his coat and put it on the table. Inside were two beautiful combs, the combs Della had wanted for so long, to wear in her long hair.",
        "Della smiled through her tears. Then she gave Jim the chain. “Isn't it wonderful? Give me your watch. I want to see how it looks.”",
        "Jim sat down and smiled. “Della,” he said, “let's put our presents away for a while. They're too nice to use right now. I sold the watch to buy your combs.”"]
STORIES = [("The Ant and the Grasshopper (Lesson 6.1, Level 1)", "Work and plan ahead, so you are ready for hard times.", ["Insects are interesting.", "Winter is cold."]),
           ("The Promotion (Lesson 6.1)", "Believe in yourself and don't let fear stop you.", ["Grocery stores need managers.", "English is hard to learn."]),
           ("The Blackout (Lesson 6.2)", "Caring for your neighbors can save lives and build friendships.", ["Summers are hot.", "Power companies are slow."]),
           ("The Gift", "Love means giving what is most precious to you.", ["Christmas presents are expensive.", "Watches need chains."])]


def lesson():
    P = C.Practicas()
    story = "".join(f"<p>{x}</p>" for x in GIFT)
    s1 = f"""<p>This story is a famous American classic. Read it, and think about what the writer wants to say about life.</p>
<div class="texto-lectura"><p class="tit-texto"><strong>The Gift</strong></p>{story}</div>
<p>{LN.listen(" ".join(GIFT), "Listen to the story", 0.9)}</p>
<p class="nota-fina">Retold in simple English for this lesson from “The Gift of the Magi” by O. Henry (1905), a story in the public domain.</p>
{P("Check", "What did each character sell?", ["Della sold her hair; Jim sold his watch.", "Della sold her coat; Jim sold his combs.", "They sold nothing."], 0,
   {1: "Read again what each one sold.", 2: "Each one sold a treasure."}, "Della sold her <strong>hair</strong>; Jim sold his <strong>watch</strong>.")}"""

    s2 = f"""<p>The <strong>theme</strong> is the message or lesson about life that a story teaches. It is different from the topic:</p>
{C.tabla("Topic and theme", ["", "Example"], [["<strong>Topic</strong> (a word or two)", "love; Christmas; sacrifice"], ["<strong>Theme</strong> (a full sentence, a message about life)", "Love means giving what is most precious to you."]])}
<p>Writers rarely say the theme directly. To find it, ask:</p>
<ol><li>What is the <strong>problem</strong>, and how is it <strong>solved</strong>?</li><li>How does the <strong>main character change</strong>, or what does he or she <strong>learn</strong>?</li>
<li>What could a reader <strong>learn for his or her own life</strong>?</li></ol>
{C.caja("ojo", "A theme is general", "<p>A theme doesn't use the characters' names. Not: <em>Della loves Jim.</em> But: <em>True love is about giving, not about things.</em> It is a lesson anyone can use.</p>")}
{P("Check", "Which is a <strong>theme</strong> of “The Gift”?", ["True love is about giving, not about things.", "Della has long hair.", "Christmas is in December."], 0,
   {1: "That is a detail.", 2: "That is a fact, not a message."}, "<strong>True love is about giving, not about things.</strong>")}"""

    s3 = f"""<p>“The Gift” has <strong>irony</strong>: the opposite of what you expect happens. Each one sells a treasure to buy a gift for the other's treasure, and now neither gift can be used. Yet the story says their love is the real gift.</p>
{LN.puente('''<p>El título original es <em>The Gift of the Magi</em>: «El regalo de los Reyes Magos». Al final del cuento original, O. Henry dice que Della y Jim fueron los más sabios de todos los que dan regalos, como los Reyes Magos. Es uno de los cuentos más leídos en las escuelas de EE. UU., sobre todo en Navidad.</p>''')}
{P("Check", "What is ironic in the story?", ["Each gift is for a treasure the other one sold.", "Della is happy.", "Jim comes home at seven."], 0,
   {1: "That is not unexpected.", 2: "That is just a detail."}, "Each one sold the very thing the other's gift was for: that is <strong>irony</strong>.")}"""

    rows = [[t, th] for t, th, _ in STORIES]
    s4 = f"""<p>Every story you read in this course has a theme. Compare them:</p>
{C.tabla("Stories and their themes", ["Story", "A possible theme"], rows)}
<p>A story can have more than one theme. What matters is that you can <strong>support</strong> your theme with evidence from the story.</p>
{P("Check", "What evidence supports the theme “Love means giving what is most precious to you” in “The Gift”?", ["Della sells her beautiful hair for Jim's gift.", "Jim comes home at seven.", "They live in New York."], 0,
   {1: "That is a detail, not evidence for the theme.", 2: "That is the setting."}, "Selling her hair, her treasure, shows the theme.")}"""

    sections = [("s1", "Read the story", s1), ("s2", "What is a theme?", s2), ("s3", "Irony", s3), ("s4", "Themes of our stories", s4)]
    homework = [("Your favorite story.", "Think of a movie, a fable, or a story from your family. What is its theme? Write it as a general sentence."),
                ("Evidence.", "Write two pieces of evidence from “The Gift” that support its theme."),
                ("Retell.", "Tell “The Gift” to someone at home. Ask them what the message is."),
                ("A gift.", "Write about a time someone gave up something for you, or you did for someone.")]
    quiz = [
        ("The <strong>theme</strong> is…", ["the message about life a story teaches", "the setting", "the title"], 0, {1: "That is where and when.", 2: "The title is a name."}, "The <strong>message about life</strong>."),
        ("How is a theme different from a topic?", ["A theme is a full sentence; a topic is a word or two.", "They are the same."], 0, {}, "A theme is a <strong>full sentence</strong>."),
        ("How much money did Della have at first?", ["$1.87", "$20", "$187"], 0, {1: "That is what she got for her hair.", 2: "Read the first paragraph."}, "<strong>One dollar and eighty-seven cents.</strong>"),
        ("What did Della buy for Jim?", ["a chain for his watch", "a new watch", "two combs"], 0, {1: "No.", 2: "Those were Jim's gift."}, "<strong>A chain for his watch.</strong>"),
        ("What did Jim buy for Della?", ["combs for her hair", "a coat", "a mirror"], 0, {1: "No.", 2: "No."}, "<strong>Combs</strong> for her hair."),
        ("Irony is when…", ["the opposite of what you expect happens", "the story is funny"], 0, {}, "The <strong>opposite of what you expect</strong>."),
        ("Which is a good theme statement?", ["Love is worth more than money.", "Jim sells his watch."], 0, {}, "<strong>Love is worth more than money</strong>: general, a lesson for anyone."),
        ("A theme should…", ["be supported with evidence from the story", "use the characters' names"], 0, {}, "Be <strong>supported with evidence</strong>."),
        ("Who wrote the original story?", ["O. Henry", "Aesop", "Mark Twain"], 0, {1: "Aesop wrote fables.", 2: "No."}, "<strong>O. Henry</strong>, in 1905."),
        ("To find a theme, ask…", ["What could a reader learn for his or her own life?", "What color is the coat?"], 0, {}, "What could a reader <strong>learn</strong>?"),
    ]
    rows_r = [
        ("Theme vs. topic", "I tell a theme (sentence) from a topic (word).", "I sometimes write a topic.", "I am not sure (<a href=\"#s2\">review section 2</a>)."),
        ("Finding the theme", "I find a story's theme with the three questions.", "I need help to put it in general words.", "I can't find it (<a href=\"#s2\">review section 2</a>)."),
        ("Evidence", "I support a theme with evidence.", "I give one piece of evidence.", "I don't give evidence yet (<a href=\"#s4\">review section 4</a>)."),
    ]
    closing = "<p>You finished Topic 6: characters, plot, and theme. In Topic 7 you will <strong>write paragraphs</strong>: topic sentences, supporting sentences, closing sentences, and transitions.</p>"
    glossary = [("Theme", "The message or lesson about life in a story."), ("Irony", "When the opposite of what you expect happens."),
                ("Retelling", "A story told again in other words."), ("Public domain", "Works old enough that anyone can use them freely.")]
    connection = ("<p>You know characters and plot. Today you will find the deepest part of a story: its message.</p><p><strong>What you need:</strong> your notebook.</p>")
    estd = LN.standards(["R.2.6", "R.3.2"])
    return C.pagina_leccion(N, LN.title(N), "What does the story teach about life?", ["Reading", "Literature"],
                            ["<strong>Tell</strong> a theme from a topic.", "<strong>Find</strong> the theme of a story.",
                             "<strong>Recognize</strong> irony.", "<strong>Support</strong> a theme with evidence."],
                            estd, connection, sections, homework, quiz, rows_r, closing,
                            (None, 'Next: Topic 7 · The paragraph: topic sentence, details, and transitions (coming soon). <a href="./">All Level 2 lessons</a>'), glossary, P)


# ---------------------------------------------------------------- practice
FABLES = [("A crow was thirsty. She found a pitcher with a little water at the bottom, but her beak couldn't reach it. She dropped small stones into the pitcher, one by one, until the water rose and she could drink.",
           "When you have a problem, think creatively and keep trying.", ["Crows like water.", "Stones are heavy."]),
          ("A dog with a bone in his mouth crossed a bridge. In the water he saw another dog with a bigger bone. He barked to take it, and his own bone fell into the river. The other dog was only his reflection.",
           "If you are greedy, you can lose what you already have.", ["Dogs like bones.", "Rivers are deep."]),
          ("A lion caught a mouse and was going to eat it. “Let me go, and one day I will help you,” said the mouse. The lion laughed but let him go. Later, the lion was caught in a hunter's net, and the mouse chewed the ropes and set him free.",
           "Even small people can be a big help; be kind to everyone.", ["Lions are strong.", "Hunters use nets."]),
          ("A hare laughed at a slow tortoise and challenged him to a race. The hare ran far ahead, then took a nap. The tortoise kept walking, slowly and steadily, and crossed the finish line first.",
           "Slow and steady effort can win.", ["Hares are fast.", "Races are fun."])]


def bank_theme():
    b = [{"enun": f'<div class="texto-breve"><p>{t}</p></div>What is the theme?', "ops": [ok] + w, "ok": 0, "pista": "What lesson could anyone use in life?", "exp": f"<strong>{ok}</strong>"} for t, ok, w in FABLES]
    b += [{"enun": f"Story: <strong>{s}</strong>. Which is a theme?", "ops": [ok] + w, "ok": 0, "pista": "A theme is a general lesson, not a detail.", "exp": f"<strong>{ok}</strong>"} for s, ok, w in STORIES]
    return b


def bank_tvt():
    items = [("friendship", "topic"), ("Real friends help each other in hard times.", "theme"), ("courage", "topic"), ("Being brave doesn't mean you have no fear.", "theme"),
             ("family", "topic"), ("Family is more important than money.", "theme"), ("honesty", "topic"), ("Telling the truth builds trust.", "theme")]
    labels = ["topic", "theme"]
    return [{"enun": f"Is this a topic or a theme? <strong>{s}</strong>", "ops": labels, "ok": labels.index(k), "enOrden": True, "exp": f"It is a <strong>{k}</strong>." + (" It's a full sentence with a message." if k == "theme" else " It's only a word.")} for s, k in items]


def bank_gift():
    plain = "".join(f"<p>{x}</p>" for x in GIFT)
    items = [("How much did Della get for her hair?", "twenty dollars", ["one dollar and eighty-seven cents", "nothing"]), ("Whose watch was it before Jim's?", "his father's and grandfather's", ["Della's", "a friend's"]),
             ("Why did Della sell her hair?", "to buy Jim a Christmas present", ["because it was too long", "to pay the rent"]), ("What did Jim do with the watch?", "he sold it to buy combs", ["he lost it", "he gave it to Della"]),
             ("What does Jim suggest at the end?", "to put the presents away for a while", ["to return the gifts", "to buy new gifts"])]
    return [{"enun": f'<div class="texto-breve">{plain}</div>{q}', "ops": [ok] + w, "ok": 0, "pista": "Find the answer in the story.", "exp": f"<strong>{ok}</strong>."} for q, ok, w in items]


def practice():
    mods = [
        ("theme", "Find the theme", C.om("m1", "A lesson anyone can use.")),
        ("topic-theme", "Topic or theme?", C.om("m2", "A word, or a message in a sentence?")),
        ("gift", "The Gift", C.om("m3", "Find the answer in the story.")),
    ]
    js = (C.js_datos("TH", bank_theme()) + C.js_datos("TT", bank_tvt()) + C.js_datos("GI", bank_gift()) +
          'creaBanco("m1", TH);\ncreaBanco("m2", TT);\ncreaBanco("m3", GI);\n')
    return C.pagina_practica(N, LN.title(N), "Three activities · the exercises change every time · two tries on each one", mods, js)


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
