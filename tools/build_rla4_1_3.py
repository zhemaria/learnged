# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 4 · Lesson 1.3 · Subordination, coordination, and harder agreement.
All examples are written for this lesson.
Use: python3 tools/build_rla4_1_3.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
import rla34 as K

LN.level(4)
N = "1-3"


def lesson():
    P = C.Practicas()
    s1 = f"""<p>When you join two ideas, the connector must show the <strong>right relationship</strong>. <strong>Coordination</strong> joins equal ideas (<em>and, but, or, so, yet</em>). <strong>Subordination</strong> makes one idea depend on the other (<em>because, although, when, if, unless</em>). The GED often gives a sentence with the <strong>wrong connector</strong>.</p>
{C.tabla("Choose the logic", ["Relationship", "Connectors", "Example"], [["addition", "and, also, in addition", "<em>The clinic is free, <strong>and</strong> it is open late.</em>"],
        ["contrast", "but, yet, although, even though, however", "<em>The clinic is free, <strong>but</strong> the wait is long.</em>"], ["cause", "because, since", "<em>The wait is long <strong>because</strong> there is only one doctor.</em>"],
        ["result", "so, therefore, as a result", "<em>There is only one doctor, <strong>so</strong> the wait is long.</em>"], ["condition", "if, unless, as long as", "<em>You will be seen today <strong>if</strong> you arrive before noon.</em>"]])}
{K.ok_bad("Although the rent is high, the apartment is close to my job.", "Because the rent is high, the apartment is close to my job.", "The wrong version says high rent <em>causes</em> the apartment to be close: illogical.")}
{P("Check", "Choose the logical connector: <em>I studied every night, ___ I passed the test.</em>", ["so", "although", "unless"], 0, {1: "That shows contrast.", 2: "That shows a condition."}, "Result: <strong>so</strong>.")}"""

    s2 = f"""<p>You learned basic subject–verb agreement in Level 2. The GED tests the <strong>harder cases</strong>:</p>
{C.tabla("Hard agreement cases", ["Case", "Rule", "Example"], [["Words between subject and verb", "Find the real subject; ignore the phrase in the middle.", "<em>The <strong>box</strong> of old photos <strong>is</strong> in the closet.</em>"],
        ["Compound subject with <em>and</em>", "plural", "<em>My <strong>sister and her husband</strong> <strong>live</strong> in Texas.</em>"],
        ["<em>or / nor</em>", "The verb agrees with the <strong>closer</strong> subject.", "<em>Neither the manager nor the <strong>workers</strong> <strong>were</strong> told.</em>"],
        ["Collective nouns (team, family, committee, staff)", "Usually singular in American English.", "<em>The <strong>committee</strong> <strong>meets</strong> on Tuesdays.</em>"],
        ["Indefinite pronouns (each, everyone, nobody, either)", "singular", "<em><strong>Each</strong> of the students <strong>has</strong> a laptop.</em>"],
        ["<em>There is / There are</em>", "The subject comes after the verb.", "<em>There <strong>are</strong> three <strong>reasons</strong>.</em>"]])}
{P("Check", "Choose: <em>The list of names ___ on the wall.</em>", ["is", "are"], 0, {1: "The subject is <em>list</em>, not <em>names</em>."}, "<strong>is</strong>: <em>The list… is</em>.")}"""

    s3 = f"""<p>Pronouns must also agree with the word they replace, and they must be <strong>clear</strong>.</p>
{K.ok_bad("Every employee must bring <strong>their</strong> badge. / Every employee must bring <strong>his or her</strong> badge.", "Every employee must bring <strong>your</strong> badge.", "Today, <em>their</em> for one person of unknown gender is widely accepted; the GED does not mark it wrong. The error is switching to <em>you</em>.")}
{K.ok_bad("When Ana called Rosa, <strong>Rosa</strong> was at work.", "When Ana called Rosa, <strong>she</strong> was at work.", "Wrong version: who was at work, Ana or Rosa? Unclear pronoun.")}
{LN.puente('''<p>En español, con «la mayoría de los estudiantes» se puede decir «llegó» o «llegaron». En inglés las reglas son más fijas: <em>each, everyone, nobody</em> van siempre en singular (<em>Everyone <strong>is</strong> here</em>), aunque en español pensemos en plural («todos están aquí»).</p>''')}
{P("Check", "Choose: <em>Everyone in my family ___ tamales.</em>", ["likes", "like"], 0, {1: "<em>Everyone</em> is singular."}, "<strong>likes</strong>.")}"""

    sections = [("s1", "The right connector", s1), ("s2", "Harder subject–verb agreement", s2), ("s3", "Pronoun agreement and clear pronouns", s3)]
    homework = [("Five logics.", "Write one sentence for each relationship: addition, contrast, cause, result, condition."), ("Agreement.", "Write a sentence for each case in the table in section 2."),
                ("Fix the pronoun.", "Write two sentences with an unclear pronoun, then fix them."), ("Edit.", "Look at your Level 3 final project. Check every connector and every verb.")]
    quiz = [
        ("<em>but, yet, although</em> show…", ["contrast", "cause", "addition"], 0, {1: "No.", 2: "No."}, "<strong>contrast</strong>."),
        ("<em>because, since</em> show…", ["cause", "contrast", "condition"], 0, {1: "No.", 2: "No."}, "<strong>cause</strong>."),
        ("Choose: <em>The road was icy, ___ the schools closed.</em>", ["so", "although", "unless"], 0, {1: "No.", 2: "No."}, "Result: <strong>so</strong>."),
        ("Choose: <em>___ he was sick, he went to work.</em>", ["Although", "Because", "So"], 0, {1: "Illogical.", 2: "Not at the start here."}, "Contrast: <strong>Although</strong>."),
        ("Choose: <em>The bag of apples ___ on the table.</em>", ["is", "are"], 0, {}, "Subject: <em>bag</em>."),
        ("Choose: <em>My mother and my aunt ___ nurses.</em>", ["are", "is"], 0, {}, "Compound with <em>and</em>: plural."),
        ("Choose: <em>Either the kids or their father ___ dinner.</em>", ["makes", "make"], 0, {}, "Closer subject: <em>father</em>."),
        ("Choose: <em>The team ___ every Saturday.</em>", ["practices", "practice"], 0, {}, "Collective noun: singular."),
        ("Choose: <em>Each of the rooms ___ a window.</em>", ["has", "have"], 0, {}, "<em>Each</em>: singular."),
        ("Choose: <em>There ___ two problems with the plan.</em>", ["are", "is"], 0, {}, "<em>problems</em>: plural."),
    ]
    rows_r = [("Connectors", "I choose connectors that show the right logic.", "Sometimes.", "Not yet (<a href=\"#s1\">review section 1</a>)."),
              ("Agreement", "I handle the hard agreement cases.", "Some.", "Not yet (<a href=\"#s2\">review section 2</a>)."),
              ("Pronouns", "My pronouns agree and are clear.", "Sometimes.", "Not yet (<a href=\"#s3\">review section 3</a>).")]
    closing = "<p>Topic 1 is complete. Topic 2 makes your writing <strong>clear and formal</strong>: cutting extra words, avoiding informal usage, and using transitions correctly.</p>"
    glossary = [("Coordination", "Joining equal ideas with and, but, or, so, yet."), ("Subordination", "Making one idea depend on another with because, although, if…"),
                ("Collective noun", "A noun for a group: team, family, staff."), ("Indefinite pronoun", "A pronoun like each, everyone, nobody.")]
    connection = "<p>Today: choosing the connector with the right logic, and the agreement cases that trick most test takers.</p><p><strong>What you need:</strong> your notebook.</p>"
    estd = LN.standards(["L.1.6", "L.1.7", "L.1.3", "L.1.9"])
    return C.pagina_leccion(N, LN.title(N), "The right link, the right verb.", ["Language", "Editing"],
                            ["<strong>Choose</strong> connectors that show the right relationship.", "<strong>Fix</strong> hard subject–verb agreement errors.", "<strong>Make</strong> pronouns agree and stay clear."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("2-1", LN.title("2-1")), glossary, P)


def practice():
    b1 = K.mc([("<em>The store was crowded, ___ we found everything we needed.</em>", "but", ["so", "because"], "Contrast."),
               ("<em>___ you finish your homework, you can't watch TV.</em>", "Unless", ["Because", "Although"], "Condition: if not."),
               ("<em>The bus was late, ___ I missed the first class.</em>", "so", ["although", "unless"], "Result."),
               ("<em>She got the job ___ she had the most experience.</em>", "because", ["although", "unless"], "Cause."),
               ("<em>___ the movie was long, nobody left early.</em>", "Even though", ["Because", "So"], "Contrast."),
               ("<em>You can stay in the program ___ you attend 80% of the classes.</em>", "as long as", ["although", "so"], "Condition.")], "What is the relationship between the two ideas?")
    b2 = K.mc([("<em>The keys to the front door ___ missing.</em>", "are", ["is"], "Subject: <em>keys</em>."), ("<em>The price of these shoes ___ too high.</em>", "is", ["are"], "Subject: <em>price</em>."),
               ("<em>Neither my brothers nor my sister ___ coming.</em>", "is", ["are"], "Closer subject: <em>sister</em>."), ("<em>Neither my sister nor my brothers ___ coming.</em>", "are", ["is"], "Closer subject: <em>brothers</em>."),
               ("<em>The staff ___ a meeting every Monday.</em>", "has", ["have"], "Collective: singular."), ("<em>Everybody ___ to be heard.</em>", "wants", ["want"], "<em>Everybody</em>: singular."),
               ("<em>Salt and pepper ___ on the table.</em>", "are", ["is"], "Compound with <em>and</em>."), ("<em>There ___ a lot of work to do.</em>", "is", ["are"], "<em>a lot of work</em>: uncountable, singular.")], "Find the real subject.")
    b3 = K.mc([("Which is clear?", "When Luis talked to his father, his father was angry.", ["When Luis talked to his father, he was angry.", "When Luis talked to him, his father, he was angry."], "No unclear <em>he</em>."),
               ("Which is correct?", "Each student must turn in their form by Friday.", ["Each student must turn in your form by Friday.", "Each student must turn in our form by Friday."], "Don't switch to <em>you</em> or <em>our</em>."),
               ("Which is correct?", "The company announced its new hours.", ["The company announced their new hours to us.", "The company announced it's new hours."], "Collective noun: <em>its</em> (no apostrophe)."),
               ("Which is clear?", "The teacher told Maria that Maria's essay was late.", ["The teacher told Maria that her essay was late.", "The teacher told her that her essay was late."], "Whose essay? Clear only in the first. (In real life, the context usually makes <em>her</em> clear.)")],
              "Who does each pronoun refer to?")
    return K.practice(N, [("logic", "Choose the connector", "Addition, contrast, cause, result, condition.", "om", b1), ("agree", "Hard agreement", "Find the real subject.", "om", b2),
                          ("pronoun", "Clear pronouns", "Agreement and reference.", "om", b3)])


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
