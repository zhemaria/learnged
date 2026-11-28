# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 2 · Lesson 2.3 · False friends and words with many meanings.
Use: python3 tools/build_rla2_2_3.py
"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C

LN.level(2)
N = "2-3"

# English word, real meaning (Spanish), looks like (Spanish), how to say that in English
FF = [("actually", "en realidad", "actualmente", "currently, now"), ("embarrassed", "avergonzado", "embarazada", "pregnant"), ("exit", "salida", "éxito", "success"),
      ("library", "biblioteca", "librería", "bookstore"), ("parents", "padres", "parientes", "relatives"), ("carpet", "alfombra", "carpeta", "folder"),
      ("realize", "darse cuenta", "realizar", "carry out, do"), ("rope", "cuerda, soga", "ropa", "clothes"), ("college", "universidad, instituto", "colegio", "school"),
      ("lecture", "conferencia, clase", "lectura", "reading"), ("fabric", "tela", "fábrica", "factory"), ("assist", "ayudar", "asistir (a clase)", "attend"),
      ("sensible", "sensato", "sensible", "sensitive"), ("success", "éxito", "suceso", "event"), ("molest", "abusar sexualmente (¡cuidado!)", "molestar", "bother"),
      ("constipated", "estreñido", "constipado (resfriado)", "have a cold"), ("record", "grabar, registro", "recordar", "remember"), ("eventually", "con el tiempo, al final", "eventualmente", "possibly, occasionally"),
      ("support", "apoyar", "soportar", "put up with, stand"), ("argument", "discusión, pelea (o argumento)", "argumento (de una película)", "plot")]
# word, two meanings with sentences
MULTI = [("bank", [("Put your money in the <strong>bank</strong>.", "a place for money"), ("We sat on the river <strong>bank</strong>.", "the land next to a river")]),
         ("check", [("Please <strong>check</strong> your answers.", "look again to make sure"), ("I paid with a <strong>check</strong>.", "a paper you use to pay")]),
         ("bill", [("The electric <strong>bill</strong> is $90.", "a paper that says how much you owe"), ("Congress passed the <strong>bill</strong>.", "a plan for a new law")]),
         ("change", [("Keep the <strong>change</strong>.", "the money you get back"), ("I need to <strong>change</strong> my appointment.", "make different")]),
         ("light", [("Turn on the <strong>light</strong>.", "a lamp, something that lets you see"), ("This box is <strong>light</strong>.", "not heavy")]),
         ("run", [("I <strong>run</strong> every morning.", "move fast on your feet"), ("She <strong>runs</strong> a small business.", "manage, be in charge of")]),
         ("fine", [("I'm <strong>fine</strong>, thanks.", "OK, well"), ("I got a $50 parking <strong>fine</strong>.", "money you pay as a punishment")]),
         ("rest", [("You need to <strong>rest</strong> after work.", "relax, sleep"), ("I ate half and saved the <strong>rest</strong>.", "the part that is left")]),
         ("pay", [("What is the <strong>pay</strong> for this job?", "the money you earn"), ("I will <strong>pay</strong> the rent tomorrow.", "give money for something")]),
         ("state", [("I live in the <strong>state</strong> of Illinois.", "a part of a country"), ("Please <strong>state</strong> your name.", "say clearly")])]


def lesson():
    P = C.Practicas()
    rows = [[f"<strong>{e}</strong>", f'<span lang="es">{m}</span>', f'<span lang="es">{l}</span> → <em>{h}</em>'] for e, m, l, h in FF[:12]]
    s1 = f"""<p>In Lesson 2.2 you learned that many English words look like Spanish words and mean the same. But some words are <strong>false friends</strong>: they look alike, but they mean something different. They can cause funny or embarrassing mistakes, and wrong answers on a test.</p>
{C.tabla("Common false friends", ["English word", "It really means…", "It does NOT mean… (say this instead)"], rows)}
{C.caja("ojo", "When a cognate doesn't make sense", "<p>If you read a word that looks like Spanish, but the sentence doesn't make sense with that meaning, it is probably a false friend. Example: <em>My parents live in Mexico; my other relatives live in Texas.</em> If <em>parents</em> were “parientes,” the sentence would repeat itself. Parents = padres.</p>")}
{P("Check", "<em>I need to go to the <strong>library</strong> to return a book.</em> Where is the person going?", ["to the biblioteca", "to the librería", "to the school"], 0,
   {1: "You return books to a library; you buy them at a bookstore.", 2: "The word is library."}, "<strong>library</strong> = biblioteca. A librería is a <em>bookstore</em>.")}"""

    rows2 = [[f"<strong>{e}</strong>", f'<span lang="es">{m}</span>', f'<span lang="es">{l}</span> → <em>{h}</em>'] for e, m, l, h in FF[12:]]
    s2 = f"""<p>Here are more false friends. Some of them can cause <strong>serious</strong> misunderstandings at the doctor, at work, or with the police, so learn them well:</p>
{C.tabla("More false friends", ["English word", "It really means…", "It does NOT mean… (say this instead)"], rows2)}
{C.caja("ojo", "Two to be very careful with", "<p><strong>Molest</strong> is not “molestar”: in English it means to abuse someone sexually. To say “Don't bother me,” say <em>Don't bother me</em> or <em>Please leave me alone</em>.</p><p><strong>Constipated</strong> is not “constipado”: it means you can't go to the bathroom (estreñido). If you have a cold, say <em>I have a cold</em>.</p>")}
{LN.puente('''<p><strong>Otro chiste para no olvidarlo.</strong> Un turista español entra a una farmacia en Estados Unidos con un pañuelo en la mano, sonándose la nariz y estornudando sin parar. Se acerca al mostrador y, con su mejor inglés, le dice muy serio al farmacéutico: «<span lang="en">Excuse me, please help me. I am terribly constipated!</span>». El farmacéutico lo mira extrañado, le entrega un frasco de laxante y le responde: «Tome esto esta noche y le aseguro que mañana estará como nuevo». (Lo que el turista quería decir era <em lang="en">I have a terrible cold</em>.)</p>
<p>¿Recuerda también el chiste de doña Marta y el vecino <em>embarrassed</em>? Cada falso amigo puede tener su propia anécdota. Un buen truco para recordarlos es hacer una tarjeta con la palabra en inglés por un lado y, por el otro, lo que <strong>sí</strong> significa y lo que <strong>no</strong>: <em>exit = salida (¡no éxito!)</em>.</p>''')}
{P("Check", "You have a cold. What do you tell the doctor?", ["I have a cold.", "I am constipated."], 0, {}, "<strong>I have a cold.</strong> <em>Constipated</em> means estreñido.")}"""

    mrows = []
    for w, ms in MULTI[:6]:
        mrows.append([f"<strong>{w}</strong>", ms[0][0], ms[0][1]])
        mrows.append(["", ms[1][0], ms[1][1]])
    s3 = f"""<p>Many short English words have <strong>more than one meaning</strong>. The context tells you which one:</p>
{C.tabla("Words with many meanings", ["Word", "Sentence", "Meaning"], mrows)}
{C.caja("tip", "Use the sentence", "<p>When a word doesn't make sense with the meaning you know, try another meaning. A <em>fine</em> that costs $50 is not “OK”: it is money you pay as a punishment.</p>")}
{P("Check", "<em>Please <strong>state</strong> your name and address.</em> What does state mean here?", ["say clearly", "a part of the country", "a condition"], 0,
   {1: "That meaning is a noun: the state of Illinois.", 2: "Here it is something you do."}, "<strong>Say clearly.</strong>")}"""

    s4 = f"""<p>On the GED test, a question may ask what a word means <strong>as it is used in the text</strong>. The answers may include other real meanings of the word, to see if you check the context.</p>
{C.ejemplo("“The new law will <strong>check</strong> the growth of rents.” As used here, check means…", [
        ("1", "Possible meanings of check: look again; a paper to pay; stop or slow down."),
        ("2", "Test each one: “the law will <em>pay</em> the growth”? No. “will <em>look again</em> the growth”? No. “will <em>slow down</em> the growth of rents”? Yes!"),
        ("3", "Answer: <strong>slow down, control</strong>.")])}
{P("Check", "<em>She is the <strong>light</strong> of my life.</em> Light means…", ["someone who brings joy", "not heavy", "a lamp"], 0,
   {1: "She is not a weight.", 2: "It is not a real lamp here."}, "Here, <strong>light</strong> is figurative: someone who brings joy and hope.")}"""

    sections = [("s1", "False friends", s1), ("s2", "More false friends: be careful!", s2), ("s3", "Words with many meanings", s3), ("s4", "Meaning in the text", s4)]
    homework = [("Flash cards.", "Make cards for ten false friends: the English word on one side, what it means and what it does NOT mean on the other."),
                ("Your mistakes.", "Have you ever confused a false friend? Write the story in three or four sentences."),
                ("Many meanings.", "Write two sentences for each word, with different meanings: bank, change, run."),
                ("Ask someone.", "Ask a friend or family member which false friends confused them.")]
    quiz = [
        ("A false friend is a word that…", ["looks like a Spanish word but means something different", "means the same in both languages", "has no meaning"], 0,
         {1: "That is a cognate.", 2: "It has a meaning, just a different one."}, "<strong>Looks alike, means something different.</strong>"),
        ("<strong>Exit</strong> means…", ["salida", "éxito"], 0, {}, "<strong>salida</strong>. Éxito = success."),
        ("<strong>Actually</strong> means…", ["en realidad", "actualmente"], 0, {}, "<strong>en realidad</strong>. Actualmente = currently."),
        ("How do you say <em>ropa</em> in English?", ["clothes", "rope"], 0, {}, "<strong>clothes</strong>. A rope is una cuerda."),
        ("How do you say <em>parientes</em> in English?", ["relatives", "parents"], 0, {}, "<strong>relatives</strong>. Parents = padres."),
        ("<strong>I realized</strong> I forgot my keys. Realized means…", ["me di cuenta", "realicé"], 0, {}, "<strong>me di cuenta</strong>."),
        ("You want to say “No me moleste.” You say…", ["Please don't bother me.", "Please don't molest me."], 0, {}, "<strong>Don't bother me.</strong> Molest has a very serious meaning."),
        ("<em>Keep the <strong>change</strong>.</em> Change means…", ["the money you get back", "make different", "new clothes"], 0, {1: "Here it is a noun: money.", 2: "Not clothes."}, "<strong>The money you get back.</strong>"),
        ("<em>I got a parking <strong>fine</strong>.</em> Fine means…", ["money you pay as a punishment", "OK, well", "thin"], 0, {1: "A parking fine is not OK!", 2: "Not here."}, "<strong>Money you pay as a punishment.</strong>"),
        ("How do you find the right meaning of a word with many meanings?", ["Use the context: test each meaning in the sentence.", "Always use the first meaning in the dictionary."], 0, {}, "Use the <strong>context</strong>."),
    ]
    rows_r = [
        ("False friends", "I know the common false friends and what to say instead.", "I know some of them.", "I still confuse many (<a href=\"#s1\">review section 1</a>)."),
        ("Careful words", "I know which false friends can cause serious problems.", "I know one or two.", "I am not sure (<a href=\"#s2\">review section 2</a>)."),
        ("Many meanings", "I use the context to choose the right meaning.", "I use the first meaning I know.", "I get confused (<a href=\"#s3\">review section 3</a>)."),
    ]
    closing = "<p>You finished Topic 2: context clues, cognates, and false friends. In Topic 3 you will study <strong>verbs</strong>: subject–verb agreement and the past, present, and future.</p>"
    glossary = [("False friend", "A word that looks like a word in another language but means something different: exit ≠ éxito."),
                ("Multiple-meaning word", "A word with more than one meaning: bank, check, fine."), ("Figurative", "Not the usual, literal meaning: “the light of my life.”")]
    connection = ("<p>Cognates help you understand thousands of words. Today you will learn the ones that trick you, and the short words that have many meanings.</p><p><strong>What you need:</strong> your notebook and some small cards.</p>")
    estd = LN.standards(["R.4.1", "L.1.1"], fund=["RF.4"])
    return C.pagina_leccion(N, LN.title(N), "Exit is not éxito: friends that trick you.", ["Vocabulary", "Word meaning"],
                            ["<strong>Recognize</strong> common false friends.", "<strong>Avoid</strong> false friends that cause serious misunderstandings.",
                             "<strong>Use</strong> context to choose the meaning of words with many meanings.", "<strong>Answer</strong> “as used in the text” questions."],
                            estd, connection, sections, homework, quiz, rows_r, closing,
                            ("3-1", LN.title("3-1")), glossary, P)


# ---------------------------------------------------------------- practice
def bank_ff():
    b = []
    for e, m, l, h in FF:
        b.append({"enun": f"What does <strong class=\"grande\">{e}</strong> really mean?", "ops": [f'<span lang="es">{m}</span>', f'<span lang="es">{l}</span>'], "ok": 0,
                  "exp": f"<strong>{e}</strong> = <span lang=\"es\">{m}</span>. “<span lang=\"es\">{l}</span>” is <em>{h}</em>."})
    return b


def bank_say():
    b = []
    for e, m, l, h in FF:
        if e in ("argument", "support", "record"):
            continue
        b.append({"enun": f"How do you say <strong class=\"grande\" lang=\"es\">{l.split(' (')[0]}</strong> in English?", "ops": [h, e], "ok": 0,
                  "exp": f"<strong>{h}</strong>. <em>{e}</em> is a false friend: it means <span lang=\"es\">{m}</span>."})
    return b


def bank_multi():
    b = []
    for w, ms in MULTI:
        for i, (s, m) in enumerate(ms):
            other = ms[1 - i][1]
            third = random.Random(s).choice([x[1][0][1] for x in MULTI if x[0] != w])
            b.append({"enun": f"{s}<br>What does <strong>{w}</strong> mean here?", "ops": [m, other, third], "ok": 0, "pista": "Test each meaning in the sentence.", "exp": f"<strong>{w}</strong> = {m}."})
    return b


def practice():
    mods = [
        ("meaning", "What does it really mean?", C.om("m1", "Don't trust the look of the word.")),
        ("say-it", "Say it in English", C.om("m2", "Avoid the false friend.")),
        ("multi", "Words with many meanings", C.om("m3", "Use the sentence to choose the meaning.")),
    ]
    js = (C.js_datos("FF", bank_ff()) + C.js_datos("SA", bank_say()) + C.js_datos("MU", bank_multi()) +
          'creaBanco("m1", FF);\ncreaBanco("m2", SA);\ncreaBanco("m3", MU);\n')
    return C.pagina_practica(N, LN.title(N), "Three activities · the exercises change every time · two tries on each one", mods, js)


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
