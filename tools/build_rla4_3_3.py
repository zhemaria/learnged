# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 4 · Lesson 3.3 · Workplace documents: policies, letters, and procedures.
The policy, the letter, and the procedure are written for this lesson (the company is invented).
Use: python3 tools/build_rla4_3_3.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C
import rla34 as K

LN.level(4)
N = "3-3"

POLICY = ["<strong>Lakeview Health Services · Attendance Policy (Section 4.2)</strong>", "<strong>4.2.1 Notice of absence.</strong> Employees who will be absent must notify their supervisor at least two hours before the start of their shift. Notice must be given by phone or through the scheduling app; text messages to coworkers do not count as notice.",
          "<strong>4.2.2 Unexcused absences.</strong> An absence without proper notice is unexcused. Three unexcused absences in any 90-day period will result in a written warning. A fourth may result in termination.",
          "<strong>4.2.3 Exceptions.</strong> Absences covered by the Family and Medical Leave Act (FMLA), jury duty, or a documented emergency are not counted under 4.2.2. Employees must provide documentation within five business days of returning."]
LETTER = ["Dear Mr. Okafor,", "Thank you for your application for the position of Patient Services Representative. We were impressed by your experience and your bilingual skills, and we would like to invite you to a second interview on Thursday, December 10, at 10:00 a.m., at our Main Street office.",
          "Please bring two forms of identification and a list of three professional references. The interview will last about one hour and will include a short computer skills test. If this time does not work for you, please call Human Resources at (312) 555-0147 by Monday, December 7.",
          "We look forward to meeting you again.", "Sincerely,<br>Janet Ruiz<br>Human Resources Manager"]


def lesson():
    P = C.Practicas()
    s1 = f"""<p>The GED includes <strong>workplace texts</strong>: policies, letters, memos, emails, and instructions. They are dense, formal, and full of conditions. Read them slowly, like a contract.</p>
{K.text(POLICY, "Policy written for this lesson; the company is invented.")}
{C.caja("tip", "How to read a policy", "<ol><li>Read the headings: what is each section about?</li><li>Find the <strong>rule</strong> (must, will, may not).</li><li>Find the <strong>condition</strong> (if, at least, within, in any).</li><li>Find the <strong>exceptions</strong> (except, not counted, unless).</li></ol>")}
{P("Check", "Luis texted a coworker at 6 a.m. that he was sick. His shift started at 7. Was that proper notice?", ["No: it was less than two hours, and a text to a coworker doesn't count.", "Yes: he sent a message before his shift.", "Yes: being sick is always excused."], 0,
   {1: "Read 4.2.1 again: two conditions.", 2: "Only FMLA, jury duty, or a documented emergency."}, "Two problems: not two hours before, and not to the supervisor.")}"""

    s2 = f"""<p>Business letters have a fixed structure: date, greeting, purpose, details, action, closing, signature. The most important questions: <strong>What is the purpose? What must the reader do, and by when?</strong></p>
{K.text(LETTER, "Letter written for this lesson; names and phone number are invented.")}
{C.tabla("What the reader must do", ["Action", "Deadline"], [["Go to the second interview", "Thursday, December 10, 10:00 a.m."], ["Bring two IDs and three references", "at the interview"], ["Call HR if the time doesn't work", "by Monday, December 7"]])}
{P("Check", "What is the main <strong>purpose</strong> of the letter?", ["to invite Mr. Okafor to a second interview", "to offer him the job", "to reject his application"], 0, {1: "Not yet.", 2: "The opposite."}, "An <strong>invitation</strong> to a second interview.")}"""

    s3 = f"""<p>Workplace texts use <strong>precise words</strong> with exact meanings. A small word can change your obligations:</p>
{C.tabla("Words that matter", ["Word", "Meaning"], [["<em>must, shall</em>", "required"], ["<em>may</em>", "allowed, or possible (<em>may result in termination</em> = it can happen, not always)"], ["<em>will</em>", "certain"],
        ["<em>at least</em>", "no less than"], ["<em>within five business days</em>", "no later than five working days (Monday–Friday)"], ["<em>in any 90-day period</em>", "in any 90 days in a row, not just a calendar quarter"]])}
{LN.puente('''<p><em>Business days</em> = días hábiles (de lunes a viernes, sin feriados). <em>Termination</em> = despido (no «terminación» de un contrato en general). <em>Written warning</em> = amonestación por escrito. <em>Benefits</em> = prestaciones (seguro médico, vacaciones), no «beneficios» económicos.</p>''')}
{P("Check", "Under 4.2.2, what happens after a <strong>fourth</strong> unexcused absence?", ["The employee <em>may</em> be fired: it is possible, not certain.", "The employee <em>will</em> be fired.", "Nothing happens."], 0,
   {1: "The policy says <em>may</em>.", 2: "Something can happen."}, "<em>may result in termination</em>.")}"""

    sections = [("s1", "Reading a policy", s1), ("s2", "Reading a business letter", s2), ("s3", "Words that matter", s3)]
    homework = [("Your policy.", "Find a policy from your job, school, or lease. Find one rule, one condition, and one exception."), ("Reply.", "Write a short formal reply from Mr. Okafor confirming the interview."),
                ("Deadlines.", "Find three deadlines in letters you received. Write them in a calendar."), ("May or will.", "Write two sentences that show the difference between <em>may</em> and <em>will</em>.")]
    quiz = [
        ("When reading a policy, first read…", ["the headings", "the last line only", "nothing"], 0, {1: "No.", 2: "No."}, "The <strong>headings</strong>."),
        ("<em>must</em> means…", ["required", "possible", "optional"], 0, {1: "That is may.", 2: "No."}, "<strong>required</strong>."),
        ("<em>may result in termination</em> means…", ["it can happen", "it always happens", "it never happens"], 0, {1: "That is will.", 2: "No."}, "It <strong>can</strong> happen."),
        ("<em>within five business days</em> means…", ["no later than five working days", "after five weekends", "on the fifth day only"], 0, {1: "No.", 2: "No."}, "No later than five working days."),
        ("<em>at least two hours</em> means…", ["two hours or more", "less than two hours", "exactly one hour"], 0, {1: "No.", 2: "No."}, "Two or <strong>more</strong>."),
        ("An exception in a policy is…", ["a case where the rule doesn't apply", "a new rule", "a signature"], 0, {1: "No.", 2: "No."}, "Where the rule <strong>doesn't apply</strong>."),
        ("In a business letter, the most important questions are…", ["the purpose and what you must do by when", "the font and the color"], 0, {}, "Purpose, action, deadline."),
        ("<em>Termination</em> at work means…", ["being fired", "finishing a project", "a train station"], 0, {1: "No.", 2: "No."}, "Being <strong>fired</strong>."),
        ("<em>Business days</em> are…", ["Monday to Friday, not holidays", "every day of the week"], 0, {}, "Working days."),
        ("Workplace texts should be read…", ["slowly, like a contract", "quickly, skipping conditions"], 0, {}, "Slowly."),
    ]
    rows_r = [("Policies", "I find the rule, condition, and exception.", "Some.", "Not yet (<a href=\"#s1\">review section 1</a>)."),
              ("Letters", "I find the purpose, the action, and the deadline.", "Some.", "Not yet (<a href=\"#s2\">review section 2</a>)."),
              ("Precise words", "I know must, may, will, at least, within.", "Some.", "Not yet (<a href=\"#s3\">review section 3</a>).")]
    closing = "<p>Topic 3 is complete. Topic 4 brings you to the documents every GED test includes: <strong>America's founding documents</strong> and the conversation that followed.</p>"
    glossary = [("Policy", "A written rule of an organization."), ("Condition", "What must be true for a rule to apply."), ("Exception", "A case where a rule doesn't apply."),
                ("Business days", "Working days, Monday to Friday."), ("Termination", "The end of a job; being fired.")]
    connection = "<p>Today: the documents of the workplace, the texts adults read most often and a regular part of the GED.</p><p><strong>What you need:</strong> your notebook.</p>"
    estd = LN.standards(["R.2.1", "R.3.4", "R.4.2", "R.2.7"])
    return C.pagina_leccion(N, LN.title(N), "Read it like a contract.", ["Reading", "Workplace texts"],
                            ["<strong>Find</strong> the rules, conditions, and exceptions in a policy.", "<strong>Identify</strong> the purpose, actions, and deadlines in a letter.", "<strong>Interpret</strong> precise workplace words."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("4-1", LN.title("4-1")), glossary, P)


def practice():
    b1 = K.mc([("Ana's shift starts at 3 p.m. By what time must she call?", "1 p.m.", ["2 p.m.", "3 p.m."], "At least two hours before."),
               ("Carlos had three unexcused absences in 60 days. What happens?", "He receives a written warning.", ["He is fired immediately.", "Nothing, because 60 is less than 90."], "Three in any 90-day period."),
               ("Maria missed two days for jury duty. Do they count as unexcused?", "No, if she brings documentation.", ["Yes, always.", "Only if her boss agrees."], "Exception in 4.2.3."),
               ("Maria returned on Monday. By when must she bring the documentation?", "within five business days (the next Monday)", ["by Friday of the same week, no matter what", "she doesn't need to bring anything"], "Five business days."),
               ("Which is proper notice?", "a call to the supervisor three hours before the shift", ["a text to a coworker the night before the shift", "an email to a friend who works at the company"], "4.2.1.")], "Use the policy in the lesson.")
    b2 = K.mc([("When is the second interview?", "Thursday, December 10, at 10:00 a.m.", ["Monday, December 7, at 10:00 a.m.", "Thursday, December 7, at noon"], "Paragraph 2."),
               ("What must Mr. Okafor bring?", "two IDs and three references", ["his diploma and a photo", "a computer and a pen"], "Paragraph 3."),
               ("What should he do if the time doesn't work?", "call Human Resources by December 7", ["come on another day without calling", "email Janet Ruiz after the interview"], "Paragraph 3."),
               ("What will the interview include?", "a short computer skills test", ["a medical exam with the company doctor", "a written essay about the company"], "Paragraph 3."),
               ("Why does the letter mention his bilingual skills?", "They are one reason the company is interested.", ["They are a problem for the job.", "The letter is written in Spanish."], "<em>We were impressed by…</em>")], "Use the letter in the lesson.")
    kinds = ["required", "allowed or possible", "certain"]
    items = [("Employees <strong>must</strong> wear a badge.", 0), ("Visitors <strong>may</strong> park in Lot B.", 1), ("The office <strong>will</strong> close at 5 p.m. on Friday.", 2),
             ("Applicants <strong>shall</strong> submit two references.", 0), ("Late payments <strong>may</strong> result in a fee.", 1), ("Your first check <strong>will</strong> arrive on the 15th.", 2)]
    b3 = K.labels([(s, k, f"<strong>{kinds[k]}</strong>.") for s, k in items], kinds)
    return K.practice(N, [("policy", "Apply the policy", "Rules, conditions, exceptions.", "om", b1), ("letter", "Read the letter", "Purpose, actions, deadlines.", "om", b2),
                          ("words", "must, may, will", "Words that matter.", "om", b3)])


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
