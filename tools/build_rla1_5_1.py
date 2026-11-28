# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 1 · Lesson 5.1 · Labels: food and medicine.
Real facts, consulted November 28, 2026:
  · FDA, "The Lows and Highs of Percent Daily Value on the Nutrition Facts Label": 5% DV or less is low; 20% DV or more is high.
    https://www.fda.gov/food/nutrition-facts-label/lows-and-highs-percent-daily-value-nutrition-facts-label
  · FDA, "The Over-the-Counter Drug Facts Label" and 21 CFR 201.66: order of the Drug Facts sections.
    https://www.fda.gov/drugs/information-consumers-and-patients-drugs/otc-drug-facts-label
  · USDA FSIS, "Food Product Dating": "Best if Used By" is about quality, not safety.
The labels themselves are SAMPLES made for this lesson (the % Daily Values are computed with the FDA Daily Values:
sodium 2,300 mg, total fat 78 g, saturated fat 20 g, cholesterol 300 mg, carbohydrate 275 g, fiber 28 g, added sugars 50 g,
calcium 1,300 mg, iron 18 mg, potassium 4,700 mg).
Use: python3 tools/build_rla1_5_1.py
"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C

LN.level(1)
N = "5-1"

NF = """<div class="nf" role="img" aria-label="Sample Nutrition Facts label for chicken noodle soup: about 2 servings per container; serving size 1 cup; 90 calories per serving; sodium 790 milligrams, 34 percent of the Daily Value; dietary fiber 2 grams, 7 percent; added sugars 1 gram, 2 percent.">
<p class="nf-t">Nutrition Facts</p>
<p>About 2 servings per container</p>
<p class="nf-sz"><strong>Serving size</strong> <strong>1 cup (245g)</strong></p>
<p class="nf-cal"><span><strong>Amount per serving</strong><br><strong class="nf-big">Calories</strong></span><strong class="nf-big">90</strong></p>
<p class="nf-dv"><strong>% Daily Value*</strong></p>
<p><span><strong>Total Fat</strong> 2g</span><strong>3%</strong></p>
<p class="nf-in"><span>Saturated Fat 0.5g</span><strong>3%</strong></p>
<p class="nf-in"><span><em>Trans</em> Fat 0g</span><span></span></p>
<p><span><strong>Cholesterol</strong> 5mg</span><strong>2%</strong></p>
<p class="nf-hi"><span><strong>Sodium</strong> 790mg</span><strong>34%</strong></p>
<p><span><strong>Total Carbohydrate</strong> 14g</span><strong>5%</strong></p>
<p class="nf-in"><span>Dietary Fiber 2g</span><strong>7%</strong></p>
<p class="nf-in"><span>Total Sugars 3g</span><span></span></p>
<p class="nf-in2"><span>Includes 1g Added Sugars</span><strong>2%</strong></p>
<p class="nf-bar"><span><strong>Protein</strong> 4g</span><span></span></p>
<p><span>Vitamin D 0mcg</span><span>0%</span></p>
<p><span>Calcium 20mg</span><span>2%</span></p>
<p><span>Iron 1mg</span><span>6%</span></p>
<p><span>Potassium 300mg</span><span>6%</span></p>
<p class="nf-foot">* The % Daily Value (DV) tells you how much a nutrient in a serving of food contributes to a daily diet. 2,000 calories a day is used for general nutrition advice.</p>
</div>"""

DF = """<div class="df" role="region" aria-label="Sample Drug Facts label">
<p class="df-t">Drug Facts</p>
<div class="df-s"><p class="df-row"><span><strong>Active ingredient</strong> (in each tablet)</span><strong>Purpose</strong></p><p class="df-row"><span>Loratadine 10 mg</span><span>Antihistamine</span></p></div>
<div class="df-s"><p><strong>Uses</strong> temporarily relieves these symptoms due to hay fever or other upper respiratory allergies:</p><ul><li>runny nose</li><li>sneezing</li><li>itchy, watery eyes</li></ul></div>
<div class="df-s"><p><strong>Warnings</strong></p><p><strong>Do not use</strong> if you have ever had an allergic reaction to this product or any of its ingredients.</p>
<p><strong>Ask a doctor before use if you have</strong> liver or kidney disease.</p>
<p><strong>Stop use and ask a doctor if</strong> an allergic reaction to this product occurs.</p>
<p><strong>Keep out of reach of children.</strong> In case of overdose, get medical help or contact a Poison Control Center right away.</p></div>
<div class="df-s"><p><strong>Directions</strong></p><table class="df-tab"><tbody>
<tr><th scope="row">adults and children 6 years and over</th><td>1 tablet daily; not more than 1 tablet in 24 hours</td></tr>
<tr><th scope="row">children under 6 years of age</th><td>ask a doctor</td></tr></tbody></table></div>
<div class="df-s"><p><strong>Other information</strong> store between 68° and 77°F</p></div>
<div class="df-s"><p><strong>Inactive ingredients</strong> corn starch, lactose, magnesium stearate</p></div>
</div>"""

RX = """<div class="rx" role="region" aria-label="Sample prescription label">
<p class="rx-farm"><strong>NEIGHBORHOOD PHARMACY</strong> · 1200 W. Main St. · (555) 010-0199</p>
<p>Rx# 0045812 &nbsp;&nbsp; Date filled: 11/20/2026</p>
<p class="rx-pac"><strong>MARIA LOPEZ</strong></p>
<p class="rx-dir"><strong>Take 1 tablet by mouth twice a day with food.</strong></p>
<p>AMOXICILLIN 500 MG &nbsp; Qty: 20 tablets</p>
<p>Refills: 0 &nbsp;&nbsp; Discard after: 11/20/2027</p>
<p>Dr. A. Patel</p>
<p class="rx-aux">⚠ FINISH ALL THIS MEDICATION UNLESS OTHERWISE DIRECTED BY PRESCRIBER</p>
</div>"""


def lesson():
    P = C.Practicas()
    s1 = f"""<p>Every package of food in the United States has a <strong>Nutrition Facts</strong> label. It looks the same on every product, so once you can read one, you can read them all. This is a <strong>sample label</strong> made for this lesson:</p>
{NF}
<p class="nota-fina">Sample label for this lesson (not a real product). The % Daily Values were calculated with the FDA's Daily Values.</p>
<h3>Read it from the top</h3>
<ol>
<li><strong>Servings.</strong> The numbers are for <strong>one serving</strong> (here, 1 cup). This can has <strong>about 2</strong> servings. If you eat the whole can, double everything: 180 calories, 1,580 mg of sodium.</li>
<li><strong>Calories.</strong> How much energy one serving gives you.</li>
<li><strong>% Daily Value (%DV).</strong> How much of a full day's amount one serving gives you.</li>
</ol>
{C.caja("tip", "The 5–20 rule", "<p>The U.S. Food and Drug Administration (FDA) gives a simple guide: <strong>5% DV or less</strong> of a nutrient per serving is <strong>low</strong>; <strong>20% DV or more</strong> is <strong>high</strong>. This soup has 34% DV of sodium (salt): it is <strong>high</strong> in sodium.</p><p class=\"nota-fina\">Source: FDA, <em>The Lows and Highs of Percent Daily Value on the Nutrition Facts Label</em>, consulted November 28, 2026.</p>")}
{P("Check", "How many servings are in this can of soup?", ["1", "about 2", "245"], 1, {0: "Look at the first line under Nutrition Facts.", 2: "245g is the weight of one serving."},
   "<strong>About 2</strong> servings per container.")}
{P("Check", "Is this soup high or low in sodium?", ["high: 34% is more than 20%", "low: 34% is less than 5%"], 0, {}, "<strong>High</strong>: 20% DV or more is high.")}"""

    s2 = f"""<p>Other words on food packages tell you what is inside and how long it stays good.</p>
{C.tabla("Words on food packages", ["Words", "What they mean"], [
        ["<strong>Ingredients</strong>", "Everything in the food, from the <strong>most</strong> to the <strong>least</strong>. If sugar is first, the food has more sugar than anything else."],
        ["<strong>Contains: milk, wheat, eggs…</strong>", "Foods that cause common allergies. Read this line if someone in your family has a food allergy."],
        ["<strong>Best if used by</strong>", "The date when the food tastes best. It is about <strong>quality</strong>, not safety (USDA)."],
        ["<strong>Use by</strong>", "The last date the maker recommends for the best quality."],
        ["<strong>Keep refrigerated</strong>", "Keep it in the fridge."],
        ["<strong>Net wt.</strong>", "Net weight: how much food is in the package, without the package (in ounces or pounds)."]])}
<p class="nota-fina">Source: U.S. Department of Agriculture, Food Safety and Inspection Service, <em>Food Product Dating</em>, consulted November 28, 2026.</p>
{LN.puente('''<p>Palabras de las etiquetas que se parecen al español pero no significan lo mismo:</p>
<ul>
<li><strong>Serving</strong> = <em>porción</em> (no «servicio»).</li>
<li><strong>Sodium</strong> = <em>sodio</em>, es decir, la sal.</li>
<li><strong>Fat</strong> = <em>grasa</em>. <strong>Low fat</strong> = <em>bajo en grasa</em>.</li>
<li><strong>Net wt. 15 oz</strong> = <em>peso neto 15 onzas</em> (unos 425 gramos). En EE. UU. se usan onzas y libras.</li>
<li><strong>Dairy</strong> = <em>lácteos</em>, no «diario» (que es <em>daily</em>).</li>
</ul>''')}
{P("Check", "The ingredients are: <em>sugar, flour, butter, eggs</em>. Which is there the most of?", ["sugar", "eggs", "flour"], 0,
   {1: "Eggs are last: there is less of them.", 2: "Flour is second."}, "<strong>Sugar</strong>: ingredients go from the most to the least.")}"""

    s3 = f"""<p>Medicines you buy without a prescription (called <strong>over-the-counter</strong> or <strong>OTC</strong>) have a <strong>Drug Facts</strong> label. The FDA requires the same sections, in the same order, on every one. This is a <strong>sample label</strong>:</p>
{DF}
<p class="nota-fina">Sample label for this lesson. It is not advice for you: always read the label of your own medicine and ask a pharmacist if you have questions.</p>
{C.tabla("The sections of the Drug Facts label", ["Section", "It tells you…"], [
        ["Active ingredient", "the medicine inside and how much is in each tablet"], ["Purpose", "what kind of medicine it is"], ["Uses", "what it helps with"],
        ["Warnings", "when <strong>not</strong> to use it, when to ask a doctor, and when to stop"], ["Directions", "<strong>how much</strong> to take and <strong>how often</strong>, by age"],
        ["Other information", "how to store it"], ["Inactive ingredients", "the other things in the tablet, like colors or fillers"]])}
<p class="nota-fina">Source: FDA, <em>The Over-the-Counter Drug Facts Label</em> (21 CFR 201.66), consulted November 28, 2026.</p>
{C.caja("ojo", "Read the label every time", "<p>Different brands can have the same active ingredient, and products with similar names can have different ones. Taking two medicines with the same active ingredient can mean taking too much. Read <strong>Active ingredient</strong> and <strong>Directions</strong> every time.</p>")}
{P("Check", "On this label, how many tablets can an adult take in 24 hours?", ["1", "2", "6"], 0, {1: "Read the Directions: not more than…", 2: "6 is an age, not a number of tablets."}, "<strong>Not more than 1 tablet in 24 hours.</strong>")}"""

    s4 = f"""<p>Medicine from a doctor (a <strong>prescription</strong>) comes from the pharmacy with its own label. This is a <strong>sample label</strong> with a made-up patient and pharmacy:</p>
{RX}
<p class="nota-fina">Sample label for this lesson: the patient, doctor, pharmacy, and numbers are invented.</p>
{C.tabla("Words on a prescription label", ["Words", "What they mean"], [
        ["by mouth", "swallow it"], ["twice a day", "2 times a day (morning and night)"], ["with food", "take it when you eat"], ["Qty", "quantity: how many tablets are in the bottle"],
        ["Refills: 0", "you can't get more without asking the doctor again"], ["Discard after", "throw it away after this date"]])}
{P("Check", "How many tablets does Maria take each day?", ["1", "2", "20"], 1, {0: "Read again: 1 tablet… how many times a day?", 2: "20 is the number of tablets in the bottle."},
   "1 tablet <strong>twice a day</strong> = <strong>2 tablets</strong> a day.")}
{P("Check", "How many days will the bottle last?", ["10 days", "20 days", "2 days"], 0, {1: "She takes 2 tablets each day.", 2: "There are 20 tablets."}, "20 tablets ÷ 2 a day = <strong>10 days</strong>.")}"""

    sections = [("s1", "The Nutrition Facts label", s1), ("s2", "Ingredients and dates", s2), ("s3", "The Drug Facts label", s3), ("s4", "A prescription label", s4)]
    homework = [("Compare two foods.", "Take two cans or boxes from your kitchen. Write the serving size, the calories, and the % DV of sodium. Which one is lower in sodium?"),
                ("Ingredients.", "Read the ingredients of a cereal or a snack. Which ingredient is first? What does that tell you?"),
                ("Your medicine cabinet.", "Find one medicine with a Drug Facts label. Write its active ingredient and its directions for adults."),
                ("Dates.", "Find three foods with a date. Write the words next to the date (Best if used by, Use by, Sell by…).")]
    quiz = [
        ("On the Nutrition Facts label, the numbers are for…", ["one serving", "the whole package", "one day"], 0, {1: "Look at Servings per container.", 2: "The %DV compares to one day, but the numbers are per serving."}, "<strong>One serving</strong>."),
        ("A food has 3% DV of sodium. It is…", ["low in sodium", "high in sodium"], 0, {}, "<strong>Low</strong>: 5% DV or less is low."),
        ("A food has 25% DV of fiber. It is…", ["high in fiber", "low in fiber"], 0, {}, "<strong>High</strong>: 20% DV or more is high."),
        ("The soup has 90 calories per serving and 2 servings. You eat the whole can. How many calories?", ["180", "90", "45"], 0, {1: "That is for one serving.", 2: "You ate more, not less."}, "90 × 2 = <strong>180</strong>."),
        ("Ingredients are listed…", ["from the most to the least", "from A to Z", "from the least to the most"], 0, {1: "They are not in ABC order.", 2: "It is the other way."}, "From the <strong>most</strong> to the <strong>least</strong>."),
        ("“Best if used by” is about…", ["quality: when the food tastes best", "the price of the food"], 0, {}, "<strong>Quality</strong>, not safety."),
        ("On a Drug Facts label, where do you find how much to take?", ["Directions", "Uses", "Inactive ingredients"], 0, {1: "Uses tells what it helps with.", 2: "These are the other things in the tablet."}, "<strong>Directions</strong>."),
        ("Where do you find when NOT to use a medicine?", ["Warnings", "Purpose", "Other information"], 0, {1: "Purpose tells what kind of medicine it is.", 2: "Other information tells how to store it."}, "<strong>Warnings</strong>."),
        ("“Take 1 tablet by mouth twice a day.” How many tablets a day?", ["2", "1", "3"], 0, {1: "Twice means 2 times.", 2: "Twice means 2 times."}, "<strong>2</strong>."),
        ("“Refills: 0” means…", ["you can't get more without asking the doctor again", "the bottle is empty"], 0, {}, "No refills: you need a <strong>new prescription</strong>."),
    ]
    rows_r = [
        ("Nutrition Facts", "I read servings, calories, and %DV, and use the 5–20 rule.", "I read calories but not %DV.", "The label confuses me (<a href=\"#s1\">review section 1</a>)."),
        ("Drug Facts", "I find the active ingredient, the directions, and the warnings.", "I find the directions only.", "I don't know where to look (<a href=\"#s3\">review section 3</a>)."),
        ("Prescription labels", "I understand how much, how often, and how to take it.", "I need help with some words.", "I can't read it yet (<a href=\"#s4\">review section 4</a>)."),
    ]
    closing = "<p>You can read the labels that matter most for your health and your money. Next you will read <strong>schedules and calendars</strong>: bus times, work shifts, appointments, and dates.</p>"
    glossary = [("Serving", "The amount of food that the label numbers are for."), ("% Daily Value (%DV)", "How much of a full day's amount one serving gives you. 5% or less is low; 20% or more is high."),
                ("Sodium", "Salt."), ("Ingredients", "Everything in a food or medicine."), ("Active ingredient", "The part of a medicine that does the work."),
                ("Dosage", "How much medicine to take and how often."), ("Prescription", "Medicine that a doctor orders for you.")]
    connection = ("<p>You can read words, sentences, signs, and commands. Today you will use those skills on labels you see every day at home: food packages and medicine.</p>"
                  "<p><strong>What you need:</strong> your notebook, and for the homework, some cans or boxes from your kitchen and one medicine box.</p>")
    estd = LN.standards(["R.2.1", "R.2.7"], fund=["RF.4"])
    return C.pagina_leccion(N, LN.title(N), "Small print, big decisions: read the label.", ["Reading", "Everyday texts"],
                            ["<strong>Read</strong> the Nutrition Facts label and use the 5–20 rule.", "<strong>Understand</strong> ingredients and dates on food packages.",
                             "<strong>Find</strong> the active ingredient, the directions, and the warnings on a Drug Facts label.", "<strong>Read</strong> a prescription label."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("5-2", LN.title("5-2")), glossary, P)


# ---------------------------------------------------------------- practice
def bank_dv():
    rnd = random.Random(7)
    nutrients = ["sodium", "fiber", "calcium", "saturated fat", "added sugars", "iron", "potassium", "vitamin D"]
    b = []
    for v in (2, 3, 4, 5, 20, 22, 25, 30, 34, 40, 1, 45):
        n = rnd.choice(nutrients)
        k = 0 if v <= 5 else 1
        b.append({"enun": f"A serving has <strong>{v}% DV</strong> of {n}. Is it low or high in {n}?", "ops": ["low", "high"], "ok": k, "enOrden": True,
                  "exp": f"<strong>{'Low' if k == 0 else 'High'}</strong>: 5% DV or less is low; 20% DV or more is high."})
    return b


def bank_servings():
    b = []
    for cal, srv in ((90, 2), (120, 3), (150, 2), (200, 4), (80, 5), (250, 2), (110, 3), (60, 4)):
        tot = cal * srv
        b.append({"enun": f"One serving has <strong>{cal} calories</strong>. The package has <strong>{srv} servings</strong>. You eat the whole package. How many calories?",
                  "ops": [str(tot), str(cal), str(cal + srv)], "ok": 0, "pista": "The label numbers are for one serving. Multiply.",
                  "exp": f"{cal} × {srv} = <strong>{tot} calories</strong>."})
    return b


def bank_df():
    items = [("how much medicine to take", "Directions"), ("when not to use the medicine", "Warnings"), ("what the medicine helps with", "Uses"),
             ("the medicine inside each tablet", "Active ingredient"), ("how to store the medicine", "Other information"), ("the colors and fillers in the tablet", "Inactive ingredients"),
             ("what kind of medicine it is", "Purpose"), ("how often to take it", "Directions"), ("when to stop and call a doctor", "Warnings"), ("the dose for children", "Directions")]
    secs = ["Active ingredient", "Purpose", "Uses", "Warnings", "Directions", "Other information", "Inactive ingredients"]
    b = []
    for what, sec in items:
        others = random.Random(what).sample([s for s in secs if s != sec], 2)
        b.append({"enun": f"On a Drug Facts label, where do you find <strong>{what}</strong>?", "ops": [sec] + others, "ok": 0,
                  "pista": "Think of the order: Active ingredient, Purpose, Uses, Warnings, Directions, Other information, Inactive ingredients.", "exp": f"<strong>{sec}</strong>."})
    return b


def bank_rx():
    items = [("Take 1 tablet by mouth twice a day.", "How many tablets a day?", "2", ["1", "3"]), ("Take 2 tablets every morning.", "How many tablets a day?", "2", ["1", "4"]),
             ("Take 1 capsule three times a day.", "How many capsules a day?", "3", ["1", "6"]), ("Take 1 tablet at bedtime.", "When do you take it?", "at night, before sleeping", ["in the morning", "with lunch"]),
             ("Take with food.", "What does it mean?", "take it when you eat", ["take it with water only", "don't eat that day"]),
             ("Qty: 30 tablets. Take 1 tablet daily.", "How many days will it last?", "30 days", ["15 days", "1 day"]),
             ("Qty: 20 tablets. Take 1 tablet twice a day.", "How many days will it last?", "10 days", ["20 days", "40 days"]),
             ("Refills: 2", "What does it mean?", "you can get it 2 more times without a new prescription", ["take 2 tablets", "the bottle has 2 tablets"]),
             ("Do not take with alcohol.", "What does it mean?", "don't drink alcohol with this medicine", ["take it with a drink", "it has alcohol in it"]),
             ("Shake well before using.", "What do you do first?", "shake the bottle", ["open the bottle", "add water"])]
    return [{"enun": f'The label says: <strong>{lab}</strong><br>{q}', "ops": [ok] + w, "ok": 0, "pista": "Read each word. twice = 2 times; daily = every day; Qty = how many.",
             "exp": f"<strong>{ok}</strong>."} for lab, q, ok, w in items]


def practice():
    mods = [
        ("dv", "High or low? The 5–20 rule", C.om("m1", "5% DV or less is low; 20% DV or more is high.")),
        ("servings", "Servings and calories", C.om("m2", "The numbers are for one serving.")),
        ("drug-facts", "Find it on the Drug Facts label", C.om("m3", "Each section has its own job.")),
        ("prescription", "Read the prescription label", C.om("m4", "How much, how often, and how?")),
    ]
    js = (C.js_datos("DV", bank_dv()) + C.js_datos("SV", bank_servings()) + C.js_datos("DF", bank_df()) + C.js_datos("RX", bank_rx()) +
          'creaBanco("m1", DV);\ncreaBanco("m2", SV);\ncreaBanco("m3", DF);\ncreaBanco("m4", RX);\n')
    return C.pagina_practica(N, LN.title(N), "Four activities · the exercises change every time · two tries on each one", mods, js)


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
