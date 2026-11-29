# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 4 · Lesson 6.1 · Paired passages: same topic, different views.
Both passages are written for this lesson.
Use: python3 tools/build_rla4_6_1.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
import rla34 as K

LN.level(4)
N = "6-1"

A = ["<strong>Passage 1 · “The Office Is Overrated,” a blog post by a software developer</strong>",
     "I have worked from my kitchen table for three years, and I will never go back. I used to spend ninety minutes a day in traffic; now I spend that time with my daughter. I finish more work because nobody interrupts me to talk about the weekend. My company saved money on office space, and I saved money on gas and lunches. Remote work isn't a perk; it's simply a better way to work."]
B = ["<strong>Passage 2 · “What We Lose When We Leave the Office,” from a business magazine</strong>",
     "When companies sent workers home in 2020, many discovered that daily tasks could be done from anywhere. But managers have noticed something harder to measure. New employees learn more slowly when they can't watch experienced coworkers. Ideas that once came from a quick conversation in the hallway now require a scheduled video call. For some workers, home is quiet and productive; for others, it is crowded, noisy, or lonely. The question is not whether remote work works, but for whom, and for which tasks."]


def lesson():
    P = C.Practicas()
    s1 = f"""<p>The GED often gives <strong>two passages</strong> on the same topic and asks how they are alike and different. Read both carefully.</p>
{K.text(A)}
{K.text(B)}
<p class="nota-fina">Both passages are written for this lesson.</p>
{C.tabla("Comparing the two passages", ["", "Passage 1", "Passage 2"], [["Topic", "remote work", "remote work"], ["Point of view", "strongly for remote work", "balanced: it depends"],
        ["Evidence", "personal experience (commute, daughter, savings)", "observations by managers; different situations of workers"], ["Tone", "confident, personal", "measured, analytical"], ["Purpose", "persuade", "inform and make readers think"]])}
{P("Check", "On what do both passages <strong>agree</strong>?", ["Some work can be done well from home.", "Everyone should work from home.", "Offices should close."], 0,
   {1: "Passage 2 disagrees.", 2: "Neither says that."}, "Passage 1 says it; Passage 2 says tasks <em>could be done from anywhere</em>.")}"""

    s2 = f"""<p>Questions about paired passages often ask how the second passage <strong>responds</strong> to the first, even if the authors never read each other.</p>
{C.tabla("Ways Passage 2 can relate to Passage 1", ["Relationship", "Example"], [["It <strong>supports</strong> it", "gives more evidence for the same idea"], ["It <strong>challenges</strong> it", "gives evidence against it"],
        ["It <strong>qualifies</strong> it", "agrees in part but adds limits or conditions"], ["It <strong>broadens</strong> it", "looks at the same topic from a wider point of view"]])}
<p>Here, Passage 2 <strong>qualifies</strong> Passage 1: remote work can work (yes), but not for everyone or for every task (limits).</p>
{C.caja("tip", "One person vs. many", "<p>Passage 1's evidence is about <strong>one person</strong>. Passage 2 looks at <strong>many workers</strong>. A strong GED answer notices the kind and scope of evidence, not only the opinion.</p>")}
{P("Check", "Which detail from Passage 2 most directly challenges Passage 1?", ["For others, home is crowded, noisy, or lonely.", "Companies sent workers home in 2020.", "Daily tasks could be done from anywhere."], 0,
   {1: "That is background.", 2: "That agrees."}, "Not everyone has a quiet kitchen table.")}"""

    s3 = f"""<p>Use a simple process for any pair of passages:</p>
<ol><li>Read Passage 1 and write its <strong>main idea</strong> in one sentence.</li><li>Do the same for Passage 2.</li><li>Ask: Where do they <strong>agree</strong>? Where do they <strong>differ</strong>?</li><li>Compare <strong>evidence, tone, and purpose</strong>.</li><li>Then read the questions.</li></ol>
{LN.puente('''<p>Palabras de las preguntas del GED con textos en pareja: <em>both authors</em> (los dos autores), <em>unlike Passage 1</em> (a diferencia del texto 1), <em>Passage 2 would most likely respond…</em> (el texto 2 probablemente respondería…), <em>whereas</em> (mientras que).</p>''')}
{P("Check", "How would the author of Passage 2 most likely respond to <em>Remote work… is simply a better way to work</em>?", ["It is better for some people and tasks, not for all.", "Yes, completely.", "Remote work never works."], 0,
   {1: "Passage 2 is more careful.", 2: "Passage 2 says it can work."}, "<em>for whom, and for which tasks</em>.")}"""

    sections = [("s1", "Two passages, one topic", s1), ("s2", "How the passages relate", s2), ("s3", "A process for paired passages", s3)]
    homework = [("Your view.", "Write a paragraph about remote work using one detail from each passage."), ("Find a pair.", "Find two opinion articles about the same topic. Fill in the comparison table."),
                ("Qualify.", "Write a sentence that qualifies Passage 1: <em>Remote work is better, but…</em>"), ("Main ideas.", "Write the main idea of each passage in one sentence.")]
    quiz = [
        ("Paired passages are…", ["two texts on the same topic", "one long text", "a poem and a song"], 0, {1: "No.", 2: "Not always."}, "Two texts, one topic."),
        ("Passage 1's point of view is…", ["strongly for remote work", "against remote work", "neutral"], 0, {1: "No.", 2: "No."}, "Strongly <strong>for</strong>."),
        ("Passage 2's point of view is…", ["balanced: it depends", "strongly for remote work", "strongly against all remote work"], 0, {1: "No.", 2: "No."}, "<em>for whom, and for which tasks</em>."),
        ("Passage 1 mainly uses…", ["personal experience", "a large survey", "expert testimony"], 0, {1: "No.", 2: "No."}, "One person's experience."),
        ("To <em>qualify</em> an idea is to…", ["agree in part but add limits", "reject it completely", "repeat it"], 0, {1: "No.", 2: "No."}, "Agree in part + limits."),
        ("Passage 2 relates to Passage 1 by…", ["qualifying it", "copying it", "ignoring the topic"], 0, {1: "No.", 2: "No."}, "<strong>Qualifying</strong>."),
        ("Which is a tone word for Passage 2?", ["measured", "furious", "silly"], 0, {1: "No.", 2: "No."}, "<strong>measured</strong>."),
        ("The first step with paired passages is to…", ["write the main idea of Passage 1", "answer the last question", "count the words"], 0, {1: "No.", 2: "No."}, "Main idea of Passage 1."),
        ("<em>whereas</em> means…", ["while, by contrast", "because", "therefore"], 0, {1: "No.", 2: "No."}, "By contrast."),
        ("Evidence about one person is…", ["narrower than evidence about many", "always stronger"], 0, {}, "Narrower scope."),
    ]
    rows_r = [("Compare", "I compare point of view, evidence, tone, and purpose.", "Some of them.", "Not yet (<a href=\"#s1\">review section 1</a>)."),
              ("Relationship", "I can say if a passage supports, challenges, or qualifies another.", "Sometimes.", "Not yet (<a href=\"#s2\">review section 2</a>)."),
              ("Process", "I use the five-step process.", "Sometimes.", "Not yet (<a href=\"#s3\">review section 3</a>).")]
    closing = "<p>Next: a text paired with <strong>data</strong>. Do the numbers support what the text says?</p>"
    glossary = [("Paired passages", "Two texts on the same topic, read together."), ("Qualify", "To agree in part while adding limits."), ("Scope", "How wide the evidence is: one case or many.")]
    connection = "<p>Topic 6 is about reading two texts together, the skill you will also need for the extended response. Today: same topic, different views.</p><p><strong>What you need:</strong> your notebook.</p>"
    estd = LN.standards(["R.9.2", "R.9.1/R.7.1", "R.6.1"])
    return C.pagina_leccion(N, LN.title(N), "Two voices on the same question.", ["Reading", "Paired texts"],
                            ["<strong>Compare</strong> point of view, evidence, tone, and purpose.", "<strong>Explain</strong> how one passage relates to another.", "<strong>Use</strong> a process for paired passages."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("6-2", LN.title("6-2")), glossary, P)


def practice():
    kinds = ["supports", "challenges", "qualifies"]
    items = [("Passage 1: <em>Cell phones help students learn.</em> Passage 2: <em>A study found students who used phones in class scored lower.</em>", 1),
             ("Passage 1: <em>Bike lanes make streets safer.</em> Passage 2: <em>After adding lanes, crashes fell by a third.</em>", 0),
             ("Passage 1: <em>Electric cars are good for the environment.</em> Passage 2: <em>They produce no exhaust, but their batteries require mining and energy to build.</em>", 2),
             ("Passage 1: <em>Breakfast helps children focus.</em> Passage 2: <em>Teachers reported better attention after a school breakfast program began.</em>", 0),
             ("Passage 1: <em>Social media connects families.</em> Passage 2: <em>It can, but heavy use is linked to loneliness for some teens.</em>", 2),
             ("Passage 1: <em>The new mall will create jobs.</em> Passage 2: <em>Similar malls closed within five years and left empty buildings.</em>", 1)]
    b1 = K.labels([(f"{s} Passage 2…", k, f"It <strong>{kinds[k]}</strong> Passage 1.") for s, k in items], kinds, "Same evidence, opposite evidence, or agree with limits?")
    b2 = K.mc([("What evidence does Passage 1 give?", "time saved, fewer interruptions, and money saved", ["a survey of managers at large companies", "a scientific study of remote workers"], "Personal experience."),
               ("What evidence does Passage 2 give?", "what managers noticed and how home differs for workers", ["the author's own commute and family time", "a list of software tools for working at home"], "Observations."),
               ("Which word describes Passage 1's tone?", "confident", ["doubtful", "neutral"], "<em>I will never go back</em>."),
               ("Unlike Passage 1, Passage 2…", "considers workers whose homes are not good places to work", ["argues that every office in the country should close", "talks only about the author's family and daughter"], "Scope.")], "Use the two passages in the lesson.")
    b3 = K.mc([("Passage 1 says homework helps students learn. Passage 2 says too much homework causes stress. What do they agree on?", "Homework affects students.", ["Homework should be banned.", "Students love homework."], "Common ground."),
               ("Passage 1 praises a new highway for saving time. Passage 2 says it divided a neighborhood. Passage 2…", "challenges Passage 1 by showing a cost", ["supports Passage 1", "is about a different topic"], "Cost."),
               ("Passage 1 (a doctor) explains how a vaccine works. Passage 2 (a parent) tells her child's experience. The main difference is…", "the kind of evidence: expert explanation vs. personal story", ["the topic: one is about vaccines, the other is not", "the language: one is in English, the other in Spanish"], "Evidence type.")], "Compare like the GED.")
    return K.practice(N, [("relate", "Supports, challenges, or qualifies?", "Relationships.", "om", b1), ("passages", "The two passages", "Use the lesson.", "om", b2),
                          ("compare", "Compare like the GED", "Common ground and differences.", "om", b3)])


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
