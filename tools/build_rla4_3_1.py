# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 4 · Lesson 3.1 · Science texts: claims and data.
"Can a Green Roof Cool a Building?" is written for this lesson; the study it describes and its numbers are invented and labeled as such.
Use: python3 tools/build_rla4_3_1.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
import rla34 as K

LN.level(4)
N = "3-1"

ART = ["(1) A green roof is a roof covered with soil and plants. Supporters say green roofs keep buildings cooler in summer, absorb rainwater, and give birds and insects a place to live. But how much cooler, and is it worth the cost?",
       "(2) To find out, a team of students at a community college compared two identical one-story buildings on their campus during July. One building had a regular black roof. The other had a green roof planted with low-growing succulents. The students measured the temperature on the roof surface and inside the top-floor room every afternoon at 3 p.m.",
       "(3) The results were striking. On average, the surface of the black roof reached 152°F, while the green roof's surface stayed at 91°F. Inside, the room under the black roof averaged 84°F, and the room under the green roof averaged 78°F, even though both rooms had the same air conditioner set to the same temperature.",
       "(4) The students were careful not to overstate their findings. Their study lasted only one month, used only two buildings, and took place in one city. They also noted that a green roof costs more to build and needs regular care. “Our data suggest that green roofs can lower indoor temperatures,” the team wrote, “but a larger study over several years is needed before a city decides to require them.”"]


def lesson():
    P = C.Practicas()
    s1 = f"""<p>About three-quarters of the GED RLA reading passages are informational texts, many of them about science, social studies, and the workplace. Science texts have a recognizable shape: a <strong>question</strong>, a <strong>method</strong>, <strong>results</strong> (data), and a <strong>conclusion</strong>, often with <strong>limits</strong>.</p>
{K.text(ART, "Article written for this lesson; the study and its numbers are invented.", "Can a Green Roof Cool a Building?")}
<p>{LN.listen(" ".join(ART), "Listen to the article")}</p>
{C.tabla("The results in a table", ["Measurement (July average, 3 p.m.)", "Black roof", "Green roof", "Difference"], [["Roof surface", "152°F", "91°F", "61°F"], ["Top-floor room", "84°F", "78°F", "6°F"]])}
{P("Check", "Which paragraph describes the <strong>method</strong>?", ["paragraph 2", "paragraph 1", "paragraph 3"], 0, {1: "That gives the question.", 2: "That gives the results."}, "Paragraph 2: two buildings, July, 3 p.m.")}"""

    s2 = f"""<p>Science writers choose their words carefully. Notice the difference between what the data <strong>show</strong> and what the writers <strong>claim</strong>:</p>
{C.tabla("Strong words and careful words", ["Too strong", "Careful (hedged)"], [["<em>Green roofs <strong>prove</strong> that cities will be cooler.</em>", "<em>Our data <strong>suggest</strong> that green roofs <strong>can</strong> lower indoor temperatures.</em>"],
        ["<em>Every building <strong>must</strong> have one.</em>", "<em>A larger study <strong>is needed</strong> before a city decides.</em>"]])}
{C.caja("tip", "Hedging words", "<p><em>suggest, may, might, can, appear to, likely, tend to, in this study</em>. They show the author is not claiming more than the evidence supports. On the GED, the best answer about a science text is often the <strong>careful</strong> one.</p>")}
{P("Check", "Which conclusion does the article <strong>support</strong>?", ["In this study, the room under the green roof was cooler.", "Green roofs will cool every city in the world.", "Black roofs are illegal."], 0,
   {1: "Too strong: one study, two buildings.", 2: "Not in the text."}, "It stays within the evidence.")}"""

    s3 = f"""<p>Why did the students say a larger study is needed? Because of the <strong>limits</strong> of their study. Good readers ask:</p>
<ul><li><strong>How many?</strong> Two buildings is a small sample.</li><li><strong>How long?</strong> One month can't show winter or several years.</li><li><strong>Where?</strong> One city's climate may not match another.</li><li><strong>What else could explain it?</strong> Were the buildings really identical? Shade from trees? Different windows?</li></ul>
{C.caja("ojo", "Correlation is not causation", "<p>If two things happen together, one did not necessarily cause the other. The students compared two buildings that were alike in every way except the roof (a controlled comparison), which makes the roof a likely cause. Without that control, the claim would be much weaker.</p>")}
{LN.puente('''<p>Vocabulario científico con cognados: <em>hypothesis</em> (hipótesis), <em>data</em> (datos; en inglés formal es plural: <em>the data suggest</em>), <em>variable</em>, <em>sample</em> (muestra, no «sample» como ejemplo de producto), <em>significant</em> (importante o, en estadística, significativo), <em>evidence</em> (pruebas).</p>''')}
{P("Check", "Which is a <strong>limit</strong> of the study?", ["It used only two buildings.", "It measured temperatures every day.", "It used the same air conditioner setting."], 0, {1: "That is a strength.", 2: "That is a control."}, "A small <strong>sample</strong>.")}"""

    sections = [("s1", "Read: a science article", s1), ("s2", "Claims and hedging words", s2), ("s3", "The limits of a study", s3)]
    homework = [("Shape.", "Find a short science news article. Mark the question, method, results, and conclusion."), ("Hedge.", "Rewrite three too-strong claims with hedging words."),
                ("Limits.", "Write three limits of a study you read about (or of the plant experiment in Level 3, Lesson 5.3)."), ("Design.", "How would you design a bigger green-roof study? Write four sentences.")]
    quiz = [
        ("The parts of a science text are often…", ["question, method, results, conclusion", "beginning, middle, end", "claim, counterclaim, rebuttal"], 0, {1: "That is a story.", 2: "That is an argument."}, "Question, method, results, conclusion."),
        ("A method describes…", ["how the study was done", "what the author feels", "the title"], 0, {1: "No.", 2: "No."}, "<strong>How</strong> it was done."),
        ("Which word is a hedging word?", ["suggest", "prove", "always"], 0, {1: "Too strong.", 2: "Too strong."}, "<strong>suggest</strong>."),
        ("Which is a careful conclusion?", ["The data indicate the drug may reduce pain.", "The drug cures all pain."], 0, {}, "<em>may</em>."),
        ("A small sample means…", ["few cases were studied", "the study was cheap", "the results are wrong"], 0, {1: "No.", 2: "Not necessarily."}, "Few <strong>cases</strong>."),
        ("Correlation means…", ["two things happen together", "one thing caused another"], 0, {}, "Together, not necessarily cause."),
        ("Why do scientists control variables?", ["to make one factor the likely cause", "to save money", "to finish faster"], 0, {1: "No.", 2: "No."}, "To isolate the <strong>cause</strong>."),
        ("In formal English, <em>data</em> is often…", ["plural: the data suggest", "never used"], 0, {}, "<em>the data suggest</em>."),
        ("The best GED answer about a science text is often…", ["the careful one", "the most extreme one"], 0, {}, "The <strong>careful</strong> one."),
        ("Why might a one-month study not be enough?", ["It can't show other seasons or years.", "A month is too long.", "Scientists don't like summer."], 0, {1: "No.", 2: "No."}, "Time <strong>limits</strong>."),
    ]
    rows_r = [("Structure", "I find the question, method, results, and conclusion.", "Some parts.", "Not yet (<a href=\"#s1\">review section 1</a>)."),
              ("Careful claims", "I can tell careful claims from claims that go too far.", "Sometimes.", "Not yet (<a href=\"#s2\">review section 2</a>)."),
              ("Limits", "I can name the limits of a study.", "Sometimes.", "Not yet (<a href=\"#s3\">review section 3</a>).")]
    closing = "<p>Next: <strong>social studies</strong> texts, where history and civics bring their own vocabulary and structures.</p>"
    glossary = [("Method", "How a study was done."), ("Hedging", "Careful language that does not claim more than the evidence shows."), ("Sample", "The group or cases studied."),
                ("Correlation", "Two things that happen together."), ("Causation", "One thing making another happen.")]
    connection = "<p>Topic 3 is about the complex nonfiction of the GED. Today: science texts.</p><p><strong>What you need:</strong> your notebook.</p>"
    estd = LN.standards(["R.2.8", "R.7.2", "R.8.3", "R.4.1"])
    return C.pagina_leccion(N, LN.title(N), "What did they find, and how sure are they?", ["Reading", "Science texts"],
                            ["<strong>Identify</strong> the parts of a science text.", "<strong>Tell</strong> careful claims from claims that go too far.", "<strong>Evaluate</strong> the limits of a study."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("3-2", LN.title("3-2")), glossary, P)


def practice():
    b1 = K.mc([("What was the roof surface difference?", "61°F", ["6°F", "152°F"], "152 − 91 = 61."), ("What was the indoor difference?", "6°F", ["61°F", "78°F"], "84 − 78 = 6."),
               ("Why did both rooms have the same air conditioner setting?", "to keep that variable controlled", ["to save energy on campus", "because it was required by law"], "A controlled variable."),
               ("What does the team say is needed before a city decides?", "a larger study over several years", ["a new air conditioner for each room", "a vote by all the students"], "Paragraph 4."),
               ("Which is a benefit of green roofs named in paragraph 1?", "They absorb rainwater.", ["They cost less to build.", "They need no care at all."], "Paragraph 1.")], "Use the article and the table in the lesson.")
    kinds = ["careful (hedged)", "too strong"]
    items = [("The results suggest that the new diet may lower blood pressure.", 0), ("This diet proves that everyone will be healthy.", 1), ("In this study, students who slept more scored higher.", 0),
             ("Sleep always makes you smarter.", 1), ("The data appear to show a link between noise and stress.", 0), ("Noise is the cause of all stress.", 1), ("Bees are likely affected by some pesticides.", 0),
             ("Pesticides have destroyed every bee in America.", 1)]
    b2 = K.labels([(f"<em>{s}</em>", k, ("Careful: it stays within the evidence." if k == 0 else "Too strong: always, all, proves, every.")) for s, k in items], kinds)
    b3 = K.mc([("A study of 12 people found that coffee improved memory. The biggest limit:", "The sample is very small.", ["Coffee is popular.", "Memory is hard to spell."], "12 people."),
               ("Towns with more ice cream sales have more drownings. Best explanation:", "Both rise in hot weather; ice cream doesn't cause drowning.", ["Eating ice cream makes people more likely to drown.", "Drownings make people sad, so they buy more ice cream."], "Correlation, not causation."),
               ("A company that sells a vitamin paid for a study that found the vitamin works. What should a reader ask?", "Could the company's interest affect the results?", ["How much does one bottle of the vitamin cost?", "How many pages long is the final report?"], "Source and bias."),
               ("A study in Alaska found that a jacket keeps people warm. Can you say it works the same in Florida?", "Not without testing it there.", ["Yes, always.", "No, jackets never work."], "Place is a limit.")], "Ask: how many, how long, where, what else?")
    return K.practice(N, [("article", "Read the results", "The green roof article.", "om", b1), ("hedge", "Careful or too strong?", "Hedging words.", "om", b2),
                          ("limits", "Limits and causes", "Think like a scientist.", "om", b3)])


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
