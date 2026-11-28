# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 2 · Lesson 8.2 · Final project: a paragraph about my community.
Uses the writing workshop and the recorder of rla/leng.js. The model paragraph is written for this lesson about an invented neighborhood place.
Use: python3 tools/build_rla2_8_2.py
"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
from build_rla1_7_1 import taller

LN.level(2)
N = "8-2"

MODEL = [("ts", "The Albany Park Community Garden is one of the best things about my neighborhood."),
         ("sup", "First, it gives families a place to grow fresh vegetables, even if they live in small apartments."),
         ("sup", "For example, my neighbor Mrs. Lin grows tomatoes and peppers there, and she shares them with everyone on our street."),
         ("sup", "In addition, the garden brings people together. On Saturday mornings, neighbors from many countries work side by side and teach each other new recipes."),
         ("sup", "However, the garden needs more volunteers, because some beds are empty and the fence needs paint."),
         ("cs", "For these reasons, I hope more people will join this green place that makes our community stronger.")]


def lesson():
    P = C.Practicas()
    lab = {"ts": "Topic sentence", "sup": "Supporting sentence", "cs": "Closing sentence"}
    model = " ".join(f'<span class="sb sb-{"s" if k == "ts" else ("a" if k == "sup" else "d")}" data-t="{lab[k]}">{t}</span>' for k, t in MODEL)
    s1 = f"""<p>Your final project puts together everything from Level 2: a clear topic sentence, supporting details, transitions, correct verbs and pronouns, and a closing. You will write a paragraph about <strong>a place, a group, or a person that makes your community better</strong>, and then present it.</p>
<p><button type="button" class="btn-sec" id="btn-partes-82" aria-pressed="false">Show the parts</button></p>
<div class="articulo lectura-sub" id="mod-82"><p>{model}</p></div>
<script>(function(){{var b=document.getElementById("btn-partes-82"),t=document.getElementById("mod-82");b.addEventListener("click",function(){{var on=t.classList.toggle("sub-on");b.setAttribute("aria-pressed",on?"true":"false");b.textContent=on?"Hide the parts":"Show the parts";}});}})();</script>
<p class="nota-fina">Model paragraph written for this lesson. The garden and Mrs. Lin are invented.</p>
{C.caja("tip", "What makes it good", "<p>The topic sentence has a clear controlling idea (“one of the best things about my neighborhood”). Each supporting sentence gives a <strong>specific</strong> detail. Transitions (<em>First, For example, In addition, However, For these reasons</em>) guide the reader. The writer even admits a problem (needs volunteers) and turns it into a call to action.</p>")}
{P("Check", "Which transition introduces a problem in the model?", ["However", "For example", "First"], 0, {1: "That introduces an example.", 2: "That starts the first reason."}, "<strong>However</strong>: contrast.")}"""

    s2 = f"""<p>Plan before you write. Choose your subject, then gather details: <strong>observe</strong>, <strong>ask</strong> neighbors, and write down facts (names, days, places). Fill in this plan in your notebook:</p>
{C.tabla("My paragraph plan", ["Part", "My notes"], [["Subject (place, group, or person)", ""], ["Topic sentence (topic + controlling idea)", ""], ["Supporting detail 1 (with an example)", ""],
        ["Supporting detail 2", ""], ["Supporting detail 3 (or a problem + solution)", ""], ["Closing sentence", ""]])}
{LN.puente('''<p>Ideas de temas: una iglesia o una parroquia, una tienda del barrio, un parque, una biblioteca, un centro comunitario, una escuela, un equipo de fútbol, una vecina que ayuda a todos. Escriba sobre algo que conozca bien: así tendrá detalles específicos. Y recuerde lo aprendido: el sujeto siempre presente (<em>It is…</em>), la -s de <em>he/she/it</em>, y los falsos amigos.</p>''')}"""

    work = taller("en2-82", "My Community", "Write one paragraph of 6 to 8 sentences about a place, a group, or a person that makes your community better. Use a topic sentence, at least three supporting sentences with specific details, at least four transitions, and a closing sentence.",
                  6, 100, ["first", "also", "in addition", "for example", "however", "because", "as a result", "for these reasons", "in short", "finally"],
                  ["My topic sentence has a clear controlling idea.", "I have at least three supporting sentences with specific details (names, places, examples).", "I used at least four transitions, with commas.",
                   "Every sentence is about my main idea (unity).", "My verbs agree with their subjects, and I kept the same time.", "I checked their/there/they're, your/you're, its/it's.",
                   "My closing sentence restates the idea or gives a final thought.", "I read it out loud and fixed run-ons and fragments."])
    s3 = f"""<p>Now write your paragraph. Use your plan and the checklist. Read it out loud with <strong>🔊 Listen to my text</strong> and revise.</p>
{work}"""

    s4 = f"""<p>Present your paragraph to your family, your class, or someone in your community. Record yourself first to practice.</p>
<div class="grabadora" data-nombre="my-community"></div>
<p class="fuente">The recording stays on your device. Nothing is sent to any server.</p>
<fieldset class="tl-lista"><legend>Final project checklist</legend>
<label><input type="checkbox"> I made a plan with details I observed or asked about.</label><label><input type="checkbox"> I wrote my paragraph and checked the list.</label>
<label><input type="checkbox"> I practiced reading it out loud.</label><label><input type="checkbox"> I recorded it or presented it to someone.</label>
<label><input type="checkbox"> I shared my paragraph (with my teacher, a neighbor, or the place I wrote about).</label></fieldset>
{C.caja("tip", "Share it", "<p>Your paragraph could help your community: give a copy to the place you wrote about, or post it in a community group. Real writing has real readers!</p>")}"""

    sections = [("s1", "Read a model", s1), ("s2", "Plan your paragraph", s2), ("s3", "Write it", s3), ("s4", "Present and share it", s4)]
    homework = [("Gather details.", "Visit or call the place you chose. Write three facts about it."), ("Finish and revise.", "Complete your paragraph and check every item on the list."),
                ("Present it.", "Record your paragraph, listen, and record it again."), ("Share it.", "Give a copy to someone who would like to read it.")]
    quiz = [
        ("What is the topic of the final project?", ["a place, group, or person that makes your community better", "your favorite movie"], 0, {}, "Something that makes your <strong>community</strong> better."),
        ("Where do specific details come from?", ["observing and asking", "guessing"], 0, {}, "<strong>Observing and asking.</strong>"),
        ("How many supporting sentences should you have?", ["at least three", "one"], 0, {}, "<strong>At least three.</strong>"),
        ("In the model, which sentence is the topic sentence?", ["The Albany Park Community Garden is one of the best things about my neighborhood.", "Mrs. Lin grows tomatoes."], 0, {}, "The <strong>first</strong> sentence."),
        ("Which detail is more specific?", ["Mrs. Lin grows tomatoes and peppers and shares them.", "The garden is nice."], 0, {}, "Names and examples are <strong>specific</strong>."),
        ("Why does the model mention a problem?", ["To ask for volunteers: a call to action", "To change the topic"], 0, {}, "It becomes a <strong>call to action</strong>."),
        ("Before you present, you should…", ["practice reading it out loud", "make it longer"], 0, {}, "<strong>Practice out loud.</strong>"),
        ("Unity means…", ["every sentence supports the main idea", "the paragraph is long"], 0, {}, "Every sentence supports the <strong>main idea</strong>."),
        ("Which is a closing transition?", ["For these reasons,", "First,"], 0, {}, "<strong>For these reasons,</strong>"),
        ("Where does your recording go?", ["It stays on your device.", "It is posted online."], 0, {}, "It <strong>stays on your device</strong>."),
    ]
    rows_r = [
        ("Planning", "I planned with real details I observed or asked about.", "My plan has general details.", "I didn't plan (<a href=\"#s2\">review section 2</a>)."),
        ("Paragraph", "My paragraph has all the parts, transitions, and unity.", "One part is weak.", "I need help (<a href=\"#s1\">review the model</a>)."),
        ("Editing", "I checked agreement, tenses, confused words, and run-ons.", "I checked some.", "I didn't check yet (<a href=\"#s3\">use the checklist</a>)."),
    ]
    closing = "<p>Your final project is done. The last step of Level 2 is the <strong>final check</strong>: 32 questions from all eight topics.</p>"
    glossary = [("Call to action", "A sentence that asks the reader to do something."), ("Revise", "Improve your writing: add, cut, or change sentences."),
                ("Edit", "Fix mistakes in spelling, grammar, and punctuation.")]
    connection = ("<p>This project closes Level 2. You will write a complete paragraph about your community, using everything you learned.</p><p><strong>What you need:</strong> your notebook, time to visit or ask about the place you choose, and a quiet place to record.</p>")
    estd = LN.standards(["W.3", "L.1.9"], base=["W.2"], fund=["SL.4"])
    return C.pagina_leccion(N, LN.title(N), "Write about your community, and share it with your community.", ["Writing", "Final project"],
                            ["<strong>Plan</strong> a paragraph with real details.", "<strong>Write</strong> a complete paragraph with transitions.",
                             "<strong>Revise and edit</strong> with a checklist.", "<strong>Present</strong> and share your work."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("8-3", LN.title("8-3")), glossary, P)


# ---------------------------------------------------------------- practice
def bank_role():
    labels = ["topic sentence", "supporting sentence", "closing sentence"]
    items = [(MODEL[0][1], 0), (MODEL[1][1], 1), (MODEL[2][1], 1), (MODEL[4][1], 1), (MODEL[5][1], 2),
             ("Saint Mary's Food Pantry helps hundreds of families in our area.", 0), ("Every Wednesday, volunteers give out bags of rice, beans, and fresh fruit.", 1),
             ("In short, the pantry shows what neighbors can do when they work together.", 2)]
    return [{"enun": f"What kind of sentence is this? <em>{s}</em>", "ops": labels, "ok": k, "enOrden": True, "pista": "Main idea, support, or ending?", "exp": f"It is a <strong>{labels[k]}</strong>."} for s, k in items]


def bank_edit():
    items = [("The garden have many volunteers.", "The garden has many volunteers."), ("Their is a park near my house.", "There is a park near my house."),
             ("Mrs. Lin share her tomatoes.", "Mrs. Lin shares her tomatoes."), ("Last year, the center open a new room.", "Last year, the center opened a new room."),
             ("Me and my kids go to the library.", "My kids and I go to the library."), ("The pantry helps families it is open on Wednesdays.", "The pantry helps families. It is open on Wednesdays."),
             ("However the fence needs paint.", "However, the fence needs paint."), ("Is very important for the community.", "It is very important for the community.")]
    return [{"enun": "Which sentence is correct?", "ops": [ok, bad], "ok": 0, "exp": f"<strong>{ok}</strong>"} for bad, ok in items]


def bank_detail():
    items = [("The library is good.", "The library offers free English classes on Tuesday nights."), ("The store is nice.", "The owner of the store knows every customer by name."),
             ("The park is fun.", "The park has a soccer field where kids play every Saturday."), ("My neighbor helps.", "My neighbor drives older people to their doctor appointments."),
             ("The church does things.", "The church gives free winter coats every December.")]
    return [{"enun": "Which supporting detail is more <strong>specific</strong>?", "ops": [ok, bad], "ok": 0, "exp": f"<strong>{ok}</strong> It gives who, what, when, or where."} for bad, ok in items]


def practice():
    mods = [
        ("role", "Topic, supporting, or closing?", C.om("m1", "Name the job of each sentence.")),
        ("edit", "Edit the sentence", C.om("m2", "Use everything you learned in Level 2.")),
        ("specific", "Choose the specific detail", C.om("m3", "Who, what, when, where?")),
    ]
    js = (C.js_datos("RO", bank_role()) + C.js_datos("ED", bank_edit()) + C.js_datos("SP", bank_detail()) +
          'creaBanco("m1", RO);\ncreaBanco("m2", ED);\ncreaBanco("m3", SP);\n')
    return C.pagina_practica(N, LN.title(N), "Three activities · the exercises change every time · two tries on each one", mods, js)


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
