# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 4 · Lesson 5.1 · Short stories: complex inference.
Text: Kate Chopin, "The Story of an Hour" (1894), short quotations and a summary. Public domain.
Use: python3 tools/build_rla4_5_1.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
import rla34 as K

LN.level(4)
N = "5-1"

Q1 = "Knowing that Mrs. Mallard was afflicted with a heart trouble, great care was taken to break to her as gently as possible the news of her husband's death."
Q2 = "She did not hear the story as many women have heard the same, with a paralyzed inability to accept its significance."
Q3 = "There would be no one to live for during those coming years; she would live for herself."
Q4 = "“Free! Body and soul free!” she kept whispering."
Q5 = "When the doctors came they said she had died of heart disease—of the joy that kills."
SRC = "Kate Chopin, “The Story of an Hour,” 1894. Public domain."


def lesson():
    P = C.Practicas()
    s1 = f"""<p>Kate Chopin published “The Story of an Hour” in 1894. It is only about a thousand words long, but it is one of the most taught short stories in America, because almost every important idea is <strong>implied</strong>, not stated. Read the opening sentence:</p>
<div class="texto-lectura"><p>{Q1}</p></div>
<p class="nota-fina">{SRC}</p>
<p>Notice two things. First, we learn at once that Mrs. Mallard has a <strong>weak heart</strong>: a detail that will matter at the end. When an early detail prepares the reader for what happens later, it is called <strong>foreshadowing</strong>. Second, editor's eye: the sentence has a <strong>dangling modifier</strong> (Lesson 1.1)! Who was <em>knowing</em>? Not <em>great care</em>. Writers in 1894 were not tested on the GED.</p>
{P("Check", "What does the detail about her heart <strong>foreshadow</strong>?", ["that her heart will matter at the end of the story", "that she will become a doctor", "that she is in love"], 0, {1: "No clue.", 2: "Not about romance."}, "An early detail that prepares the ending.")}"""

    s2 = f"""<p><strong>What happens.</strong> Her sister Josephine and her husband's friend Richards tell Mrs. Mallard that her husband, Brently, was killed in a train accident. She weeps and goes to her room alone. She sits by an open window and sees signs of spring: trees, rain, people's voices. Slowly, a feeling comes to her that she tries to resist:</p>
<div class="texto-lectura"><p>{Q2}</p><p>…</p><p>{Q3}</p><p>…</p><p>{Q4}</p></div>
<p class="nota-fina">{SRC}</p>
{C.tabla("Inferences from the clues", ["Clue", "Inference"], [["<em>She did not hear the story as many women have…</em>", "Her reaction will be different from what society expects."],
        ["Spring outside the window", "New life is beginning for her, too."], ["<em>she would live for herself</em>", "In her marriage, she lived for someone else; she was not free."],
        ["<em>Free! Body and soul free!</em>", "She feels joy, not only grief. (The story also says her husband had been kind to her: the problem is marriage itself, not a cruel man.)"]])}
{P("Check", "What feeling surprises Mrs. Mallard?", ["a sense of freedom", "fear of the train", "anger at her sister"], 0, {1: "No.", 2: "No."}, "<em>Free! Body and soul free!</em>")}"""

    s3 = f"""<p><strong>The ending.</strong> Mrs. Mallard leaves her room <em>like a goddess of Victory</em>. At that moment the front door opens, and Brently Mallard walks in, alive: he had been far from the accident and had not even heard of it. Mrs. Mallard falls dead.</p>
<div class="texto-lectura"><p>{Q5}</p></div>
<p class="nota-fina">{SRC}</p>
<p>This ending uses <strong>irony</strong>: the doctors believe she died of <em>joy</em> at seeing her husband. The reader knows the opposite: she died from the shock of <strong>losing</strong> the freedom she had just found. When the reader knows something the characters don't, it is <strong>dramatic irony</strong>.</p>
{C.caja("tip", "Complex inference on the GED", "<p>Harder questions ask you to combine several clues across the whole story: <em>Which statement best describes Mrs. Mallard's feelings about her marriage?</em> No single sentence says it. You must connect the opening, the window, the whispered words, and the ending.</p>")}
{LN.puente('''<p>Vocabulario: <em>afflicted with</em> = que padece; <em>to break the news</em> = dar la noticia (mala); <em>irony</em> = ironía; <em>foreshadowing</em> = presagio, anticipación. En 1894 las mujeres en EE. UU. no podían votar y, al casarse, perdían muchos derechos legales: ese contexto ayuda a entender el cuento.</p>''')}
{P("Check", "Why is the last sentence ironic?", ["The doctors think she died of joy, but she died of losing her freedom.", "The doctors are wrong about the date.", "Nobody came to help her."], 0,
   {1: "No.", 2: "No."}, "The reader knows more than the doctors: <strong>dramatic irony</strong>.")}"""

    sections = [("s1", "The opening and foreshadowing", s1), ("s2", "The hour in her room", s2), ("s3", "The ending and irony", s3)]
    homework = [("Read it all.", "Read the full story in a public-domain collection (about 10 minutes). Underline three more clues."), ("Feelings.", "Write one sentence about Mrs. Mallard's feelings at the beginning, middle, and end."),
                ("Irony.", "Write an example of irony from your life or a movie."), ("Opinion.", "Do you feel sympathy for Mrs. Mallard? Write a paragraph with evidence.")]
    quiz = [
        ("Foreshadowing is…", ["an early detail that prepares a later event", "a shadow on the wall", "the last sentence"], 0, {1: "No.", 2: "No."}, "An early <strong>hint</strong>."),
        ("Dramatic irony happens when…", ["the reader knows something the characters don't", "a character tells a joke", "the story is sad"], 0, {1: "No.", 2: "No."}, "The reader knows more."),
        ("What does Mrs. Mallard have at the start of the story?", ["a heart problem", "a broken leg", "a new job"], 0, {1: "No.", 2: "No."}, "<em>a heart trouble</em>."),
        ("Where does she go after hearing the news?", ["to her room, alone", "to the train station", "to the doctor"], 0, {1: "No.", 2: "No."}, "To her <strong>room</strong>."),
        ("What season does she see from the window?", ["spring", "winter", "fall"], 0, {1: "No.", 2: "No."}, "<strong>spring</strong>: new life."),
        ("<em>she would live for herself</em> suggests that…", ["she had not felt free in her marriage", "she wanted to move away", "she hated her sister"], 0, {1: "Not stated.", 2: "No."}, "She had lived for someone else."),
        ("Who walks in at the end?", ["her husband, alive", "the doctor", "the police"], 0, {1: "They come later.", 2: "No."}, "<strong>Brently Mallard</strong>."),
        ("The doctors say she died of…", ["the joy that kills", "a train accident", "a cold"], 0, {1: "No.", 2: "No."}, "<em>the joy that kills</em>."),
        ("Why is the ending ironic?", ["Her death came from losing freedom, not from joy.", "She lived happily ever after."], 0, {}, "Irony."),
        ("To answer a complex inference question, you should…", ["connect clues from the whole story", "read only the last line", "choose the longest answer"], 0, {1: "No.", 2: "No."}, "Connect clues."),
    ]
    rows_r = [("Foreshadowing", "I notice early details that matter later.", "Sometimes.", "Not yet (<a href=\"#s1\">review section 1</a>)."),
              ("Inference", "I connect clues to understand a character's feelings.", "Sometimes.", "Not yet (<a href=\"#s2\">review section 2</a>)."),
              ("Irony", "I can explain dramatic irony.", "Partly.", "Not yet (<a href=\"#s3\">review section 3</a>).")]
    closing = "<p>Next: <strong>longer fiction</strong>, where setting and character work together over many pages.</p>"
    glossary = [("Foreshadowing", "An early detail that prepares a later event."), ("Irony", "A contrast between what is expected or said and what is true."),
                ("Dramatic irony", "When the reader knows something the characters don't."), ("Implied", "Suggested, not stated.")]
    connection = "<p>Topic 5 is about literature on the GED. Today: a famous short story with a surprising ending.</p><p><strong>What you need:</strong> your notebook; if possible, the full story to read later.</p>"
    estd = LN.standards(["R.3.2", "R.3.5", "R.2.4", "R.4.3"])
    return C.pagina_leccion(N, LN.title(N), "One hour that changes everything.", ["Reading", "Literature"],
                            ["<strong>Recognize</strong> foreshadowing.", "<strong>Infer</strong> a character's feelings from several clues.", "<strong>Explain</strong> dramatic irony."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("5-2", LN.title("5-2")), glossary, P)


def practice():
    b1 = K.mc([("<em>The old car made a strange noise as Ana left for the long drive.</em> This detail most likely foreshadows…", "car trouble later in the story", ["a happy ending at the beach", "a new job for Ana"], "Early hint."),
               ("<em>Before the storm, the captain checked the lifeboats twice.</em> This most likely foreshadows…", "a dangerous moment at sea", ["a calm, sunny trip", "a party on the ship"], "Early hint."),
               ("<em>Every night, Luis hid an envelope of cash under his mattress.</em> This most likely prepares…", "an event involving the money", ["a change in the weather", "a new neighbor"], "Early hint."),
               ("<em>The bridge had a sign: “Closed for repairs.” Tom drove around it.</em> This most likely foreshadows…", "trouble on the bridge", ["a quick, easy trip", "a sale at the store"], "Early hint.")], "What does the early detail prepare?")
    kinds = ["dramatic irony", "not irony"]
    items = [("In a movie, the audience sees the thief hide in the closet, but the owner doesn't know.", 0), ("A fire station burns down.", 1), ("A woman buys bread at the bakery.", 1),
             ("The reader knows the letter was a lie, but the hero believes it and celebrates.", 0), ("A man studies and passes his test.", 1), ("Mrs. Mallard's doctors think she died of joy; the reader knows better.", 0)]
    b2 = K.labels([(f"<em>{s}</em>", k, ("The audience knows more than the character." if k == 0 else ("That is situational irony (the opposite of what you expect), not dramatic irony." if "fire station" in s else "Nothing unexpected."))) for s, k in items], kinds)
    b3 = K.mc([("Which statement best describes Mrs. Mallard's feelings about her marriage?", "She felt it limited her freedom, even though her husband was kind.", ["She hated her husband because he was cruel.", "She was perfectly happy and wanted nothing else."], "Connect several clues."),
               ("Why does the author describe spring outside the window?", "to suggest new life and new hope for Mrs. Mallard", ["to tell the reader the exact date of the accident", "to show that it was raining too hard to go outside"], "Symbol."),
               ("What is the effect of the final sentence?", "It shows the gap between what others believed and what she felt.", ["It explains in detail how the train accident happened.", "It proves that the doctors were right about her heart."], "Irony."),
               ("Why does Josephine break the news gently?", "because of Mrs. Mallard's weak heart", ["because she didn't know the details", "because Brently asked her to"], "The opening sentence.")], "Use the story in the lesson.")
    return K.practice(N, [("fore", "Foreshadowing", "What does the detail prepare?", "om", b1), ("irony", "Dramatic irony or not?", "Who knows more?", "om", b2),
                          ("story", "“The Story of an Hour”", "Complex inference.", "om", b3)])


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
