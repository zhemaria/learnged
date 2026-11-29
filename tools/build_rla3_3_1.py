# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 3 · Lesson 3.1 · Latin and Greek roots.
Root meanings from standard dictionaries (Merriam-Webster). The reading passage is written for this lesson.
Use: python3 tools/build_rla3_3_1.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
import rla34 as K

LN.level(3)
N = "3-1"

ROOTS = [("bio", "life", "biology, biography, antibiotic", "biología"), ("geo", "earth", "geography, geology", "geografía"), ("graph / gram", "write, draw", "autograph, paragraph, telegram", "gráfica"),
         ("tele", "far", "telephone, television, telescope", "teléfono"), ("photo", "light", "photograph, photosynthesis", "foto"), ("phon", "sound", "telephone, microphone, phonics", "micrófono"),
         ("port", "carry", "transport, portable, import, export", "transportar"), ("dict", "say", "dictionary, predict, contradict", "decir, dictar"), ("spect", "look", "inspect, spectator, respect", "espectador"),
         ("struct", "build", "construct, structure, instruction", "construir"), ("rupt", "break", "interrupt, erupt, bankrupt", "interrumpir"), ("vis / vid", "see", "vision, visible, video, evidence", "visión"),
         ("aud", "hear", "audio, audience, audible", "audiencia"), ("ject", "throw", "reject, project, inject", "rechazar, proyecto"), ("chron", "time", "chronic, chronological, synchronize", "crónico"),
         ("cred", "believe", "credit, credible, incredible", "creer, crédito")]


def lesson():
    P = C.Practicas()
    rows = [[f"<strong>{r}</strong>", m, f"<em>{e}</em>"] for r, m, e, _ in ROOTS]
    s1 = f"""<p>Many long English words are built from short pieces that come from <strong>Latin</strong> and <strong>Greek</strong>. The <strong>root</strong> is the piece that carries the main meaning. In Level 2 you learned prefixes and suffixes; now you will learn the roots in the middle.</p>
{K.text(["<em>in</em> (not) + <strong>cred</strong> (believe) + <em>ible</em> (can be) = <strong>incredible</strong>: something that can't be believed."])}
{C.tabla("Sixteen useful roots", ["Root", "Meaning", "Examples"], rows)}
{P("Check", "The root <em>port</em> means “carry.” What is a <em>portable</em> heater?", ["one you can carry", "one that is very hot", "one that is broken"], 0,
   {1: "Look at the root.", 2: "That would be <em>rupt</em>."}, "<strong>portable</strong> = can be carried.")}"""

    br = "".join(f"<li><strong>{r}</strong> ({m}) → {es}</li>" for r, m, _, es in ROOTS[:10])
    s2 = f"""<p>When you see a long word you don't know, don't skip it. Take it apart:</p>
<ol><li>Find the <strong>root</strong> you know.</li><li>Look at the <strong>prefix</strong> and the <strong>suffix</strong>.</li><li>Put the meanings together, then <strong>check with the context</strong> (Level 2, Lesson 2.1).</li></ol>
{C.ejemplo("Take apart <em>interruption</em>", [("1", "<em>inter</em> = between"), ("2", "<em>rupt</em> = break"), ("3", "<em>-ion</em> = the act of (a noun)"), ("=", "Together: the act of breaking in between → something that stops you in the middle.")])}
{LN.puente(f'''<p>¡Usted ya sabe muchas raíces! El español viene del latín, y muchas palabras griegas llegaron a los dos idiomas. Compare:</p><ul>{br}</ul>
<p>Cuando una palabra larga en inglés le resulte difícil, pregúntese: ¿se parece a una palabra en español? Muchas veces la raíz es la misma.</p>''')}
{P("Check", "The root <em>chron</em> means “time.” A <em>chronic</em> illness is…", ["one that lasts a long time", "one that is very painful", "one that is easy to cure"], 0,
   {1: "Look at the root.", 2: "Look at the root."}, "<strong>chronic</strong> = lasting a long time.")}"""

    passage = ("Last spring, our building's water heater stopped working. The landlord sent an inspector, who spent an hour looking at the old pipes. "
               "Her report was clear: the system was not structurally safe, and the problem was chronic, not new. She predicted that the pipes would rupture during the winter if nothing was done. "
               "The landlord at first rejected her report as incredible. But when the tenants presented photographs and a chronological list of every repair, he agreed to replace the whole system.")
    s3 = f"""<p>Read this short text. The words with roots from this lesson are in bold.</p>
{K.text(passage.replace("inspector", "<strong>inspector</strong>").replace("structurally", "<strong>structurally</strong>").replace("chronic", "<strong>chronic</strong>").replace("predicted", "<strong>predicted</strong>").replace("rupture", "<strong>rupture</strong>").replace("rejected", "<strong>rejected</strong>").replace("incredible", "<strong>incredible</strong>").replace("photographs", "<strong>photographs</strong>").replace("chronological", "<strong>chronological</strong>"), "Text written for this lesson.")}
<p>{LN.listen(passage, "Listen to the text")}</p>
{P("Check", "In the text, <em>rupture</em> means…", ["break open", "get cold", "make noise"], 0, {1: "The root <em>rupt</em> means break.", 2: "The root <em>rupt</em> means break."}, "<strong>rupture</strong> = break open.")}
{P("Check", "A <em>chronological</em> list of repairs is in order of…", ["time", "cost", "size"], 0, {1: "The root <em>chron</em> means time.", 2: "The root <em>chron</em> means time."}, "In order of <strong>time</strong>: first to last.")}"""

    sections = [("s1", "What is a root?", s1), ("s2", "Take a long word apart", s2), ("s3", "Roots in a real text", s3)]
    homework = [("Word families.", "For five roots, write three more words each. Use a dictionary to check."), ("Your own cognates.", "Find five roots that are also in Spanish words you know."),
                ("Take apart.", "Find three long words in a newspaper. Take each one apart: prefix, root, suffix."), ("Flash cards.", "Make cards: root on the front, meaning and two words on the back.")]
    quiz = [
        ("A root is…", ["the part of a word that carries the main meaning", "the last letter of a word", "a punctuation mark"], 0, {1: "No.", 2: "No."}, "The part with the <strong>main meaning</strong>."),
        ("<em>bio</em> means…", ["life", "earth", "far"], 0, {1: "That is <em>geo</em>.", 2: "That is <em>tele</em>."}, "<strong>life</strong>."),
        ("<em>tele</em> means…", ["far", "sound", "write"], 0, {1: "<em>phon</em>.", 2: "<em>graph</em>."}, "<strong>far</strong>."),
        ("<em>aud</em> means…", ["hear", "see", "say"], 0, {1: "<em>vis</em>.", 2: "<em>dict</em>."}, "<strong>hear</strong>."),
        ("A <em>spectator</em> is someone who…", ["watches", "builds", "writes"], 0, {1: "<em>struct</em>.", 2: "<em>graph</em>."}, "<em>spect</em> = look: a person who <strong>watches</strong>."),
        ("To <em>predict</em> is to…", ["say before it happens", "carry something far", "break something"], 0, {1: "No.", 2: "No."}, "<em>pre</em> (before) + <em>dict</em> (say)."),
        ("<em>Evidence</em> has the root <em>vid</em>. Evidence is something that…", ["lets you see the truth", "you hear on the radio", "you throw away"], 0, {1: "No.", 2: "No."}, "<em>vid</em> = see."),
        ("Something <em>credible</em> is…", ["believable", "expensive", "broken"], 0, {1: "No.", 2: "No."}, "<em>cred</em> = believe."),
        ("To <em>reject</em> an offer is to…", ["throw it back, refuse it", "accept it", "write it down"], 0, {1: "The opposite.", 2: "No."}, "<em>re</em> (back) + <em>ject</em> (throw)."),
        ("After you take a word apart, you should…", ["check the meaning with the context", "stop reading", "skip the word"], 0, {1: "No.", 2: "No."}, "Always <strong>check with the context</strong>."),
    ]
    rows_r = [("Roots", "I know most of the sixteen roots.", "I know some of them.", "I don't know them yet (<a href=\"#s1\">review section 1</a>)."),
              ("Taking words apart", "I take long words apart and check with the context.", "I try, but I am not sure.", "I skip long words (<a href=\"#s2\">review section 2</a>)."),
              ("Spanish connection", "I use Spanish to guess English roots.", "Sometimes.", "Not yet.")]
    closing = "<p>Roots help you understand words. Next you will learn that words also have <strong>feelings</strong>: connotation and word choice.</p>"
    glossary = [("Root", "The part of a word that carries the main meaning."), ("Latin", "The language of ancient Rome; Spanish comes from it, and English took many words from it."),
                ("Chronological", "In order of time."), ("Credible", "Believable.")]
    connection = "<p>Topic 3 is about academic words, the words you will see in GED texts about science, history, and work. Today: the roots inside long words.</p><p><strong>What you need:</strong> your notebook and, if you have one, a dictionary.</p>"
    estd = LN.standards(["R.4.1"], fund=["L.4"])
    return C.pagina_leccion(N, LN.title(N), "Small pieces that unlock long words.", ["Reading", "Vocabulary"],
                            ["<strong>Learn</strong> sixteen common Latin and Greek roots.", "<strong>Take apart</strong> long words to find their meaning.", "<strong>Use</strong> Spanish to recognize roots."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("3-2", LN.title("3-2")), glossary, P)


def practice():
    b1 = K.mc([(f"The root <strong>{r}</strong> means…", m, [x[1] for x in ROOTS if x[1] != m][i % 7:i % 7 + 2], f"<strong>{r}</strong> = {m}: <em>{e}</em>.") for i, (r, m, e, _) in enumerate(ROOTS)],
              "Think of a word you know with that root.")
    words = [("<em>audible</em>", "can be heard", ["can be seen", "can be carried"], "<em>aud</em> = hear."), ("<em>visible</em>", "can be seen", ["can be heard", "can be believed"], "<em>vis</em> = see."),
             ("<em>geology</em>", "the study of the earth", ["the study of life", "the study of time"], "<em>geo</em> = earth."), ("<em>biography</em>", "the written story of a person's life", ["a picture or map of the whole earth", "a sound that travels very far away"], "<em>bio</em> + <em>graph</em>."),
             ("<em>export</em>", "to carry goods out of a country", ["to break a rule or a law on purpose", "to look carefully at something"], "<em>ex</em> (out) + <em>port</em> (carry)."), ("<em>contradict</em>", "to say the opposite", ["to build together", "to see far"], "<em>contra</em> (against) + <em>dict</em> (say)."),
             ("<em>erupt</em>", "to break out suddenly", ["to carry inside", "to write down"], "<em>e</em> (out) + <em>rupt</em> (break)."), ("<em>inspect</em>", "to look at carefully", ["to throw out", "to hear well"], "<em>in</em> + <em>spect</em> (look)."),
             ("<em>synchronize</em>", "to make happen at the same time", ["to build something again from the start", "to say something before it happens"], "<em>syn</em> (together) + <em>chron</em> (time)."), ("<em>incredible</em>", "hard to believe", ["easy to carry", "far away"], "<em>in</em> + <em>cred</em> + <em>ible</em>.")]
    b2 = K.mc([(f"What does {w} mean?", ok, bad, exp) for w, ok, bad, exp in words], "Find the root, then the prefix and suffix.")
    b3 = K.mc([("The doctor said the cough was <em>chronic</em>: it had lasted for months.", "lasting a long time", ["very loud", "easy to cure"], "<em>chron</em> = time; the context says <em>for months</em>."),
               ("Please don't <em>interrupt</em> me while I am on the phone.", "break in and stop", ["call back", "listen to"], "<em>inter</em> + <em>rupt</em>."),
               ("The company will <em>construct</em> a new warehouse near the highway.", "build", ["close", "sell"], "<em>struct</em> = build."),
               ("The judge said the witness was not <em>credible</em> because her story kept changing.", "believable", ["on time", "polite"], "<em>cred</em> = believe."),
               ("The teacher used a <em>projector</em> to show the map on the wall.", "a machine that throws an image forward", ["a long written list of events in order", "a loud speaker that makes sound bigger"], "<em>pro</em> (forward) + <em>ject</em> (throw).")], "Use the root and the context.")
    return K.practice(N, [("roots", "What does the root mean?", "Sixteen roots.", "om", b1), ("words", "What does the word mean?", "Take it apart.", "om", b2),
                          ("context", "Roots in context", "Root + context.", "om", b3)])


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
