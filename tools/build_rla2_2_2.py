# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 2 · Lesson 2.2 · Cognates.
Use: python3 tools/build_rla2_2_2.py
"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C

LN.level(2)
N = "2-2"

# English ending, Spanish ending, pairs
PATTERNS = [("-tion", "-ción", [("nation", "nación"), ("information", "información"), ("education", "educación"), ("situation", "situación")]),
            ("-ty", "-dad", [("city", "ciudad"), ("university", "universidad"), ("opportunity", "oportunidad"), ("community", "comunidad")]),
            ("-ous", "-oso", [("famous", "famoso"), ("delicious", "delicioso"), ("generous", "generoso"), ("nervous", "nervioso")]),
            ("-ly", "-mente", [("rapidly", "rápidamente"), ("finally", "finalmente"), ("normally", "normalmente"), ("exactly", "exactamente")]),
            ("-ic", "-ico", [("public", "público"), ("electric", "eléctrico"), ("economic", "económico"), ("music", "música")]),
            ("-ive", "-ivo", [("active", "activo"), ("positive", "positivo"), ("creative", "creativo"), ("negative", "negativo")]),
            ("-ary", "-ario", [("necessary", "necesario"), ("salary", "salario"), ("dictionary", "diccionario"), ("ordinary", "ordinario")]),
            ("-ent / -ant", "-ente / -ante", [("president", "presidente"), ("important", "importante"), ("different", "diferente"), ("student", "estudiante")])]
ACADEMIC = [("analyze", "analizar"), ("evidence", "evidencia"), ("conclude", "concluir"), ("compare", "comparar"), ("contrast", "contrastar"), ("argument", "argumento"),
            ("author", "autor"), ("character", "carácter / personaje"), ("cause", "causa"), ("effect", "efecto"), ("identify", "identificar"), ("describe", "describir"),
            ("explain", "explicar"), ("opinion", "opinión"), ("fact", "hecho"), ("idea", "idea"), ("structure", "estructura"), ("support", "apoyar (support ≠ soportar)")]


def lesson():
    P = C.Practicas()
    s1 = f"""<p><strong>Cognates</strong> are words in two languages that look alike, sound alike, and mean the same thing, because they come from the same old word (often Latin). English and Spanish share <strong>thousands</strong> of cognates.</p>
{C.tabla("Cognates", ["English", "Spanish", "How alike?"], [["hospital, doctor, animal, hotel, idea, radio", "hospital, doctor, animal, hotel, idea, radio", "spelled the same"],
        ["family, important, telephone, minute", "familia, importante, teléfono, minuto", "almost the same"], ["information, city, famous, finally", "información, ciudad, famoso, finalmente", "follow a pattern"]])}
{C.caja("tip", "If you don't speak Spanish", "<p>This lesson helps you too. Most of these words come from <strong>Latin</strong>, and so do most of the long words in GED texts. Seeing the patterns helps you read academic words in any language.</p>")}
{LN.puente('''<p>Si usted habla español, ya sabe <strong>miles de palabras en inglés</strong> sin haberlas estudiado. Cuando encuentre una palabra larga y difícil en un texto en inglés, pregúntese: «¿se parece a alguna palabra en español?». Muchas veces la respuesta es sí, sobre todo en los textos de ciencias, historia y del examen GED. Eso sí: la <strong>pronunciación</strong> casi siempre cambia. Use el botón 🔊 para escuchar cómo se dice.</p>''')}
{P("Check", "Which English word is a cognate of <em>familia</em>?", ["family", "father", "friend"], 0, {1: "Father is padre.", 2: "Friend is amigo."}, "<strong>family</strong>.")}"""

    rows = [[f"<strong>{e}</strong>", f"<strong>{s}</strong>", ", ".join(f"{a} / {b}" for a, b in ps)] for e, s, ps in PATTERNS]
    s2 = f"""<p>Many cognates follow <strong>patterns</strong>. Learn the endings, and you can recognize hundreds of words:</p>
{C.tabla("Cognate patterns", ["English", "Spanish", "Examples"], rows)}
<h3>Patterns at the start and in the middle</h3>
<ul>
<li>English <strong>s + consonant</strong> ↔ Spanish <strong>es-</strong>: <em>student / estudiante, school / escuela, Spanish / español, special / especial</em>.</li>
<li>English <strong>ph</strong> ↔ Spanish <strong>f</strong>: <em>telephone / teléfono, photo / foto, pharmacy / farmacia</em>.</li>
<li>English <strong>th</strong> ↔ Spanish <strong>t</strong>: <em>theater / teatro, method / método, athlete / atleta</em>.</li>
<li>English <strong>ch</strong> (sounds like k) ↔ Spanish <strong>c / qu</strong>: <em>character / carácter, chemistry / química</em>.</li>
<li>English double letters ↔ Spanish single: <em>possible / posible, community / comunidad, professor / profesor</em>.</li>
</ul>
{P("Check", "What is the English cognate of <em>comunidad</em>?", ["community", "communion", "commute"], 0, {1: "-dad becomes -ty.", 2: "-dad becomes -ty."}, "<strong>community</strong>: -dad → -ty, and the m doubles.")}"""

    arows = [[LN.listen(e, e, 0.8), s] for e, s in ACADEMIC]
    s3 = f"""<p>The words that GED questions use are full of cognates. When a question asks you to <em>analyze</em> the <em>evidence</em> or <em>identify</em> the <em>author's argument</em>, you already know what to do!</p>
{C.tabla("Cognates in GED questions", ["English", "Spanish"], arows)}
{C.caja("ojo", "Same root, different use", "<p><em>Support</em> looks like <em>soportar</em>, but in questions it means <em>apoyar</em> (give reasons for). <em>Fact</em> is <em>hecho</em>, not “facto.” Most cognates are safe, but always check with the context.</p>")}
{P("Check", "A GED question says: “Which <strong>evidence</strong> supports the author's claim?” What is it asking for?", ["the facts or details that back up the claim", "the name of the author", "the title of the text"], 0,
   {1: "Evidence is not a name.", 2: "Evidence is inside the text."}, "<strong>Evidence</strong> = evidencia: the facts that back up a claim.")}"""

    text = ("<p>The <strong>community</strong> center offers <strong>free</strong> classes in <strong>computer</strong> skills, <strong>English</strong>, and <strong>nutrition</strong>. "
            "The classes are <strong>especially</strong> useful for <strong>parents</strong> who need <strong>flexible</strong> hours. <strong>Students</strong> can choose a morning or an evening "
            "<strong>session</strong>. For more <strong>information</strong>, visit the <strong>office</strong> or call the center.</p>")
    s4 = f"""<p>Read this notice. Many of the words in bold are cognates, but <strong>two of them are not</strong>: they look like Spanish words but mean something else. Which ones?</p>
<div class="texto-lectura">{text}</div>
<details class="transc"><summary>Show the answer</summary><p>Cognates: community (comunidad), computer (computadora), nutrition (nutrición), especially (especialmente), flexible (flexible), students (estudiantes), session (sesión), information (información), office (oficina).</p>
<p><strong>Not cognates:</strong> <em>free</em> (gratis, no «frío») and <em>parents</em> (padres, no «parientes»). These are <strong>false friends</strong>: you will study them in the next lesson. (<em>English</em> is <em>inglés</em>: related, but it doesn't follow a pattern.)</p></details>"""

    sections = [("s1", "What are cognates?", s1), ("s2", "Cognate patterns", s2), ("s3", "Cognates in GED questions", s3), ("s4", "Find the cognates", s4)]
    homework = [("Cognate hunt.", "Find ten cognates in an English news article. Write the Spanish word next to each."),
                ("Patterns.", "Write two new words for each pattern: -tion/-ción, -ty/-dad, -ous/-oso, -ly/-mente."),
                ("Listen.", "Listen to five cognates with the 🔊 button. Which syllable is stronger in English than in Spanish?"),
                ("GED words.", "Learn the 18 words of section 3. Say each one in English out loud.")]
    quiz = [
        ("Cognates are words that…", ["look alike and mean the same in two languages", "sound alike but mean different things", "are only in English"], 0,
         {1: "Those are false friends.", 2: "They are in two languages."}, "Words that <strong>look alike and mean the same</strong>."),
        ("<strong>-tion</strong> in English often matches which Spanish ending?", ["-ción", "-dad", "-oso"], 0, {1: "That matches -ty.", 2: "That matches -ous."}, "<strong>-ción</strong>."),
        ("What is the English cognate of <em>universidad</em>?", ["university", "universe", "uniform"], 0, {1: "-dad becomes -ty.", 2: "-dad becomes -ty."}, "<strong>university</strong>."),
        ("What is the English cognate of <em>famoso</em>?", ["famous", "family", "fame"], 0, {1: "That is familia.", 2: "That is fama."}, "<strong>famous</strong>: -oso → -ous."),
        ("What is the English cognate of <em>rápidamente</em>?", ["rapidly", "rapid", "rapidity"], 0, {1: "-mente becomes -ly.", 2: "-mente becomes -ly."}, "<strong>rapidly</strong>."),
        ("What is the English cognate of <em>escuela</em>?", ["school", "scale", "secure"], 0, {1: "es- + consonant often loses the e.", 2: "Think of es- + consonant."}, "<strong>school</strong>."),
        ("What is the English cognate of <em>farmacia</em>?", ["pharmacy", "farm", "family"], 0, {1: "A farm is una granja.", 2: "Family is familia."}, "<strong>pharmacy</strong>: f → ph."),
        ("<strong>Analyze</strong> means…", ["analizar", "anular", "anunciar"], 0, {1: "That is cancel.", 2: "That is announce."}, "<strong>Analizar</strong>."),
        ("In a GED question, <strong>support</strong> means…", ["apoyar, give reasons for", "soportar, put up with"], 0, {}, "<strong>Apoyar</strong>: give reasons or evidence for."),
        ("Which pair is <strong>not</strong> a cognate?", ["parents / parientes", "president / presidente", "telephone / teléfono"], 0,
         {1: "These mean the same.", 2: "These mean the same."}, "<strong>parents / parientes</strong>: parents = padres. It is a false friend."),
    ]
    rows_r = [
        ("Recognizing cognates", "I recognize cognates in English texts.", "I recognize the ones spelled the same.", "I don't notice them yet (<a href=\"#s1\">review section 1</a>)."),
        ("Patterns", "I use the patterns (-tion, -ty, -ous, -ly, es-, ph) to understand new words.", "I know some patterns.", "I am not sure (<a href=\"#s2\">review section 2</a>)."),
        ("GED words", "I understand the cognates in GED questions.", "I understand most of them.", "I need to study them (<a href=\"#s3\">review section 3</a>)."),
    ]
    closing = "<p>Cognates are a big shortcut, but some words trick you. Next you will learn the <strong>false friends</strong> (like <em>parents</em> and <em>free</em>) and words with many meanings.</p>"
    glossary = [("Cognate", "A word that looks alike and means the same in two languages: hospital / hospital."), ("Pattern", "A regular change you can predict: -tion ↔ -ción."),
                ("Latin", "The old language that gave many words to both English and Spanish.")]
    connection = ("<p>You can use context clues. Today you will use another powerful tool: words that English shares with Spanish.</p><p><strong>What you need:</strong> your notebook and the sound on, to hear how cognates sound in English.</p>")
    estd = LN.standards(["R.4.1"], fund=["RF.3"])
    return C.pagina_leccion(N, LN.title(N), "You already know thousands of English words.", ["Vocabulary", "Cognates"],
                            ["<strong>Recognize</strong> cognates in English texts.", "<strong>Use</strong> patterns to connect English and Spanish words.",
                             "<strong>Understand</strong> the cognates in GED questions.", "<strong>Check</strong> cognates with the context."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("2-3", LN.title("2-3")), glossary, P)


# ---------------------------------------------------------------- practice
def bank_pair():
    allp = [(a, b) for _, _, ps in PATTERNS for a, b in ps]
    b = []
    for a, s in allp:
        others = random.Random(a).sample([x[0] for x in allp if x[0] != a and x[0][0] != a[0]], 2)
        b.append({"enun": f"What is the English cognate of <strong class=\"grande\" lang=\"es\">{s}</strong>?", "ops": [a] + others, "ok": 0,
                  "pista": "Look at the ending: -ción → -tion, -dad → -ty, -oso → -ous, -mente → -ly…", "exp": f"<strong>{a}</strong> / {s}."})
    return b


def bank_pattern():
    b = []
    for e, s, ps in PATTERNS:
        for a, sp in ps[:2]:
            others = random.Random(a).sample([x[1] for x in PATTERNS if x[1] != s], 2)
            b.append({"enun": f"<strong class=\"grande\">{a}</strong>: which Spanish ending does it match?", "ops": [s] + others, "ok": 0, "pista": "Say the Spanish word that looks like it.",
                      "exp": f"<strong>{a}</strong> = <span lang=\"es\">{sp}</span>: {e} ↔ {s}."})
    return b


def bank_academic():
    b = []
    for e, s in ACADEMIC:
        others = random.Random(e).sample([x[1] for x in ACADEMIC if x[1] != s], 2)
        b.append({"enun": f"What does <strong class=\"grande\">{e}</strong> mean in Spanish?", "ops": [s] + others, "ok": 0, "pista": "Most GED words are cognates.", "exp": f"<strong>{e}</strong> = <span lang=\"es\">{s}</span>."})
    return b


def bank_sentence():
    items = [("The doctor gave me a <strong>prescription</strong>.", "receta médica", ["descripción", "prisión"]), ("The <strong>population</strong> of the city grew.", "población", ["popularidad", "polución"]),
             ("We need to <strong>organize</strong> the files.", "organizar", ["originar", "orar"]), ("The test was <strong>difficult</strong>.", "difícil", ["diferente", "diferido"]),
             ("She is very <strong>responsible</strong>.", "responsable", ["respuesta", "respetuosa"]), ("The <strong>temperature</strong> dropped at night.", "temperatura", ["temporada", "tempestad"]),
             ("He has an <strong>appointment</strong> at the clinic.", "cita", ["apuntamiento", "aplauso"]), ("The <strong>government</strong> passed a new law.", "gobierno", ["gobernante", "garantía"])]
    return [{"enun": f"{s}<br>What does the word in bold mean?", "ops": [ok] + w, "ok": 0, "pista": "Does it look like a Spanish word? Check with the sentence.",
             "exp": f"<strong>{ok}</strong>." + (" This one is not a cognate: <em>appointment</em> = cita." if "appointment" in s else (" Prescription is not “prescripción” here: it is the doctor's order for medicine." if "prescription" in s else ""))} for s, ok, w in items]


def practice():
    mods = [
        ("pairs", "Find the English cognate", C.om("m1", "Use the patterns.")),
        ("patterns", "Which pattern?", C.om("m2", "Match the English ending with the Spanish ending.")),
        ("ged-words", "GED words", C.om("m3", "The words GED questions use.")),
        ("sentences", "Cognates in sentences", C.om("m4", "Check with the sentence: not every word that looks alike is a cognate.")),
    ]
    js = (C.js_datos("PA", bank_pair()) + C.js_datos("PT", bank_pattern()) + C.js_datos("AC", bank_academic()) + C.js_datos("SE", bank_sentence()) +
          'creaBanco("m1", PA);\ncreaBanco("m2", PT);\ncreaBanco("m3", AC);\ncreaBanco("m4", SE);\n')
    return C.pagina_practica(N, LN.title(N), "Four activities · the exercises change every time · two tries on each one", mods, js)


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
