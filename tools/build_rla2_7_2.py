# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 2 · Lesson 7.2 · Supporting sentences and the closing sentence.
Use: python3 tools/build_rla2_7_2.py
"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
from build_rla1_7_1 import taller

LN.level(2)
N = "7-2"

MODEL = [("ts", "Our public library offers many free services for the whole family."), ("sup", "First, anyone with a library card can use the computers and the Wi-Fi at no cost."),
         ("sup", "In addition, the library has free classes in English, citizenship, and job skills."), ("sup", "Children can join reading clubs, and in summer there are free programs for kids."),
         ("cs", "For families who want to learn without spending money, the library is one of the best places in the city.")]


def lesson():
    P = C.Practicas()
    lab = {"ts": "Topic sentence", "sup": "Supporting sentence", "cs": "Closing sentence"}
    model = " ".join(f'<span class="sb sb-{"s" if k == "ts" else ("a" if k == "sup" else "d")}" data-t="{lab[k]}">{t}</span>' for k, t in MODEL)
    s1 = f"""<p>A complete paragraph has three parts: a <strong>topic sentence</strong>, <strong>supporting sentences</strong>, and a <strong>closing sentence</strong>. Read this model and press the button to see the parts.</p>
<p><button type="button" class="btn-sec" id="btn-partes-72" aria-pressed="false">Show the parts</button></p>
<div class="articulo lectura-sub" id="mod-72"><p>{model}</p></div>
<p class="leyenda-partes" id="ley-72"><span class="ley-s">Topic sentence</span> <span class="ley-a">Supporting sentence</span> <span class="ley-d">Closing sentence</span></p>
<script>(function(){{var b=document.getElementById("btn-partes-72"),t=document.getElementById("mod-72");b.addEventListener("click",function(){{var on=t.classList.toggle("sub-on");b.setAttribute("aria-pressed",on?"true":"false");b.textContent=on?"Hide the parts":"Show the parts";}});}})();</script>
<p class="nota-fina">Model paragraph written for this lesson.</p>
{C.tabla("The three parts", ["Part", "Job"], [["Topic sentence", "states the main idea (topic + controlling idea)"], ["Supporting sentences (usually 3 or more)", "give reasons, facts, examples, or details that prove the main idea"],
        ["Closing sentence", "ends the paragraph: says the main idea again in new words, or gives a final thought"]])}
{P("Check", "How many supporting sentences does the model have?", ["3", "1", "5"], 0, {1: "Count the sentences between the first and the last.", 2: "The first and last are not supporting sentences."}, "<strong>3</strong>.")}"""

    s2 = f"""<p>Supporting sentences must <strong>support the controlling idea</strong>. A sentence that talks about something else breaks the <strong>unity</strong> of the paragraph, even if it's true or interesting.</p>
<div class="texto-lectura"><p>(1) Walking every day is good for your health. (2) It makes your heart and lungs stronger. (3) It can help you sleep better at night. (4) My neighbor has a new car. (5) Walking also lowers stress after a long day.</p></div>
{P("Check", "Which sentence breaks the unity of the paragraph?", ["sentence 4", "sentence 2", "sentence 5"], 0, {1: "It supports health.", 2: "It supports health."}, "<strong>Sentence 4</strong>: a neighbor's car has nothing to do with walking and health.")}
{C.caja("tip", "Give details", "<p>Weak support: <em>The library is good.</em> Strong support: <em>Anyone with a library card can use the computers and the Wi-Fi at no cost.</em> Specific details (what, who, how much) make your paragraph convincing.</p>")}"""

    s3 = f"""<p>The <strong>closing sentence</strong> ends the paragraph. It can:</p>
<ul><li><strong>Restate</strong> the main idea in new words: <em>For families who want to learn without spending money, the library is one of the best places in the city.</em></li>
<li>Give a <strong>final thought</strong> or a recommendation: <em>If you haven't been to your library lately, visit it this week.</em></li></ul>
{C.caja("ojo", "Don't copy, don't add", "<p>Don't repeat the topic sentence word for word, and don't start a new topic in the last sentence. Close the idea you opened.</p>")}
{LN.puente('''<p>Frases útiles para cerrar un párrafo: <em>In short,</em> (en resumen), <em>Overall,</em> (en general), <em>For these reasons,</em> (por estas razones), <em>That is why…</em> (por eso…). Evite traducir «en conclusión final» o «para finalizar el tema»: en inglés se prefiere un cierre breve.</p>''')}
{P("Check", "Which is the best closing sentence for the walking paragraph?", ["For these reasons, a daily walk is one of the easiest ways to stay healthy.", "My neighbor has a new car.", "Walking every day is good for your health."], 0,
   {1: "New topic.", 2: "That copies the topic sentence word for word."}, "It restates the idea <strong>in new words</strong>.")}"""

    work = taller("en2-72", "My paragraph", "Write a paragraph of five or six sentences about a place in your neighborhood that you recommend (a park, a store, a church, a library, a clinic…). Start with a topic sentence, add three supporting sentences with specific details, and end with a closing sentence.",
                  5, 60, ["first", "also", "in addition", "for example", "because"],
                  ["My first sentence is a topic sentence with a controlling idea.", "I have at least three supporting sentences with specific details.", "Every sentence supports the main idea (unity).",
                   "My closing sentence restates the idea in new words or gives a final thought.", "I checked capitals, end marks, and run-ons."])
    s4 = f"""<p>Now write a full paragraph. Use the model as a guide.</p>
{work}"""

    sections = [("s1", "The three parts of a paragraph", s1), ("s2", "Supporting sentences and unity", s2), ("s3", "The closing sentence", s3), ("s4", "Write your paragraph", s4)]
    homework = [("Finish your paragraph.", "Complete the paragraph in section 4. Read it out loud and check the list."),
                ("Color it.", "Copy your paragraph and underline the topic sentence in one color, the supporting sentences in another, and the closing sentence in a third."),
                ("Unity.", "Write a paragraph with one sentence that breaks the unity. Ask someone to find it."),
                ("Two closings.", "Write two closing sentences for your paragraph: one that restates, one that gives a final thought.")]
    quiz = [
        ("The three parts of a paragraph are…", ["topic sentence, supporting sentences, closing sentence", "title, picture, caption"], 0, {}, "<strong>Topic, supporting, and closing sentences.</strong>"),
        ("Supporting sentences give…", ["reasons, facts, examples, or details", "a new topic"], 0, {}, "<strong>Reasons, facts, examples, details.</strong>"),
        ("How many supporting sentences does a paragraph usually need?", ["three or more", "zero", "one"], 0, {1: "Then nothing supports the main idea.", 2: "Usually more."}, "<strong>Three or more.</strong>"),
        ("<strong>Unity</strong> means…", ["every sentence is about the main idea", "the paragraph is long"], 0, {}, "Every sentence supports the <strong>main idea</strong>."),
        ("Which is stronger support?", ["The library has free English classes on Tuesday nights.", "The library is nice."], 0, {}, "Specific details are <strong>stronger</strong>."),
        ("A closing sentence should NOT…", ["start a new topic", "restate the main idea"], 0, {}, "It should not <strong>start a new topic</strong>."),
        ("Which phrase can start a closing sentence?", ["For these reasons,", "First,"], 0, {}, "<strong>For these reasons,</strong>"),
        ("Copying the topic sentence word for word at the end is…", ["weak: use new words", "the best closing"], 0, {}, "<strong>Weak</strong>: say it in new words."),
        ("In the model, which sentence is the topic sentence?", ["Our public library offers many free services for the whole family.", "Children can join reading clubs."], 0, {}, "The <strong>first</strong> sentence."),
        ("A final thought can be…", ["a recommendation to the reader", "a random fact"], 0, {}, "A <strong>recommendation</strong>, for example."),
    ]
    rows_r = [
        ("Parts", "My paragraph has a topic sentence, 3+ supporting sentences, and a closing sentence.", "One part is weak or missing.", "I am not sure (<a href=\"#s1\">review section 1</a>)."),
        ("Unity and details", "Every sentence supports the main idea with specific details.", "Some details are general.", "Some sentences are off topic (<a href=\"#s2\">review section 2</a>)."),
        ("Closing", "My closing restates the idea in new words or gives a final thought.", "My closing repeats the topic sentence.", "I have no closing (<a href=\"#s3\">review section 3</a>)."),
    ]
    closing = "<p>You can write a complete paragraph. Next you will make it <strong>flow</strong>, with transition words that connect your sentences.</p>"
    glossary = [("Supporting sentence", "A sentence that proves or explains the main idea."), ("Unity", "When every sentence in a paragraph is about the main idea."),
                ("Closing sentence", "The last sentence: it restates the main idea or gives a final thought.")]
    connection = ("<p>You can write a topic sentence. Today you will build the rest of the paragraph around it.</p><p><strong>What you need:</strong> your notebook and colored pencils.</p>")
    estd = LN.standards(["W.3"], base=["W.2"])
    return C.pagina_leccion(N, LN.title(N), "Say it, prove it, close it.", ["Writing", "The paragraph"],
                            ["<strong>Name</strong> the three parts of a paragraph.", "<strong>Write</strong> supporting sentences with specific details.",
                             "<strong>Keep</strong> unity: every sentence on topic.", "<strong>Write</strong> a closing sentence."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("7-3", LN.title("7-3")), glossary, P)


# ---------------------------------------------------------------- practice
UNITY = [("Our city needs more bike lanes.", ["Many people ride bikes to work.", "Cars often drive too close to bikes.", "Bike lanes make streets safer for everyone."], "My cousin likes pizza."),
         ("My grandmother taught me many things.", ["She taught me to cook rice and beans.", "She showed me how to sew a button.", "She taught me to always say thank you."], "The bus was late today."),
         ("Working at night has some advantages.", ["The pay is often higher.", "There is less traffic on the way home.", "The workplace is usually quieter."], "Many stores sell winter coats."),
         ("Learning English helps me every day.", ["I can talk with my children's teachers.", "I can read my bills and letters.", "I can help customers at work."], "Mexico has beautiful beaches.")]


def bank_unity():
    b = []
    for ts, good, bad in UNITY:
        ops = [bad] + good[:2]
        b.append({"enun": f"Topic sentence: <strong>{ts}</strong><br>Which sentence breaks the unity?", "ops": ops, "ok": 0, "pista": "Which one is not about the main idea?", "exp": f"<strong>{bad}</strong> is off topic."})
    return b


def bank_role():
    labels = ["topic sentence", "supporting sentence", "closing sentence"]
    items = [("Walking every day is good for your health.", 0), ("It makes your heart and lungs stronger.", 1), ("For these reasons, a daily walk is an easy way to stay healthy.", 2),
             ("Our neighborhood market is the best place to shop.", 0), ("The vegetables are fresh and cheap.", 1), ("If you haven't been there, visit it this Saturday.", 2),
             ("The workers are friendly and speak Spanish and English.", 1), ("In short, the market is good for your wallet and your health.", 2)]
    return [{"enun": f"What kind of sentence is this? <em>{s}</em>", "ops": labels, "ok": k, "enOrden": True, "pista": "Main idea? Detail? Ending?", "exp": f"It is a <strong>{labels[k]}</strong>."} for s, k in items]


def bank_closing():
    items = [("Cooking at home saves money.", "For these reasons, cooking at home is a smart choice for any budget.", ["Cooking at home saves money.", "Restaurants have nice music."]),
             ("My job taught me to be patient.", "Thanks to my job, I am a more patient person today.", ["I work at a hotel.", "My job taught me to be patient."]),
             ("Our park needs repairs.", "If the city fixes the park, families will enjoy it again.", ["Parks have trees.", "My cousin lives in Ohio."]),
             ("Libraries offer many free services.", "In short, the library gives families many ways to learn for free.", ["The library is on Main Street.", "Libraries offer many free services."])]
    return [{"enun": f"Topic sentence: <strong>{ts}</strong><br>Which is the best closing sentence?", "ops": [ok] + w, "ok": 0, "pista": "Restate in new words, or give a final thought. Don't copy, don't add a new topic.",
             "exp": f"<strong>{ok}</strong>"} for ts, ok, w in items]


def practice():
    mods = [
        ("unity", "Which sentence doesn't belong?", C.om("m1", "Keep unity.")),
        ("role", "Topic, supporting, or closing?", C.om("m2", "Name the job of each sentence.")),
        ("closing", "Choose the closing sentence", C.om("m3", "New words, same idea.")),
    ]
    js = (C.js_datos("UN", bank_unity()) + C.js_datos("RO", bank_role()) + C.js_datos("CL", bank_closing()) +
          'creaBanco("m1", UN);\ncreaBanco("m2", RO);\ncreaBanco("m3", CL);\n')
    return C.pagina_practica(N, LN.title(N), "Three activities · the exercises change every time · two tries on each one", mods, js)


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
