# -*- coding: utf-8 -*-
"""LearnGED · Reasoning through language arts (English path) · Level 1 · Lesson 7.2 · Filling out a form.
Section 3 is a practice job application that checks the answers in the browser; nothing is sent or saved.
The company, the people, and the job are invented for this lesson.
Use: python3 tools/build_rla1_7_2.py
"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
from leng_en import C

LN.level(1)
N = "7-2"

FORM_HTML = """<form class="form-practica" id="fp" novalidate autocomplete="off">
<p class="fm-t">PRACTICE JOB APPLICATION · Lakeside Grocery</p>
<p class="fm-i">Please print in CAPITAL LETTERS. Use made-up information if you prefer: this practice form is not sent anywhere.</p>
<fieldset><legend>Personal information</legend><div class="fp-g">
<p><label for="fp-last">Last name</label><input id="fp-last" data-k="caps"></p>
<p><label for="fp-first">First name</label><input id="fp-first" data-k="caps"></p>
<p><label for="fp-dob">Date of birth (MM/DD/YYYY)</label><input id="fp-dob" data-k="date" inputmode="numeric"></p>
<p><label for="fp-phone">Phone</label><input id="fp-phone" data-k="phone" inputmode="tel"></p>
<p class="fp-ancho"><label for="fp-addr">Street address</label><input id="fp-addr" data-k="caps"></p>
<p><label for="fp-city">City</label><input id="fp-city" data-k="caps"></p>
<p><label for="fp-state">State (2 letters)</label><input id="fp-state" data-k="state" maxlength="2"></p>
<p><label for="fp-zip">ZIP code</label><input id="fp-zip" data-k="zip" inputmode="numeric" maxlength="5"></p>
<p><label for="fp-email">Email</label><input id="fp-email" data-k="email" inputmode="email"></p>
</div></fieldset>
<fieldset><legend>The job</legend><div class="fp-g">
<p><label for="fp-pos">Position you are applying for</label><input id="fp-pos" data-k="caps"></p>
<p><label for="fp-start">Date you can start (MM/DD/YYYY)</label><input id="fp-start" data-k="date" inputmode="numeric"></p>
</div>
<p class="fp-radio" role="radiogroup" aria-labelledby="fp-av-l"><span id="fp-av-l">Availability (check one):</span>
<label><input type="radio" name="fp-av" value="full"> Full-time</label> <label><input type="radio" name="fp-av" value="part"> Part-time</label> <label><input type="radio" name="fp-av" value="any"> Either</label></p>
</fieldset>
<fieldset><legend>Signature</legend>
<p><label><input type="checkbox" id="fp-sign"> I certify that the information on this application is true and complete.</label></p>
<div class="fp-g"><p><label for="fp-date">Today's date (MM/DD/YYYY)</label><input id="fp-date" data-k="date" inputmode="numeric"></p></div>
</fieldset>
<p class="fila-btn"><button type="button" class="btn" id="fp-check">Check my form</button> <button type="reset" class="btn-sec">Start over</button></p>
<div class="fb" id="fp-fb" role="status" aria-live="polite"></div>
</form>"""

FORM_JS = """<script>
(function(){
  var f=document.getElementById("fp"), fb=document.getElementById("fp-fb");
  var name={"fp-last":"Last name","fp-first":"First name","fp-dob":"Date of birth","fp-phone":"Phone","fp-addr":"Street address","fp-city":"City","fp-state":"State",
            "fp-zip":"ZIP code","fp-email":"Email","fp-pos":"Position","fp-start":"Start date","fp-date":"Today's date"};
  function okDate(v){var m=v.match(/^(\\d{2})\\/(\\d{2})\\/(\\d{4})$/); if(!m)return false; var mo=+m[1], d=+m[2]; return mo>=1&&mo<=12&&d>=1&&d<=31;}
  function check(inp){
    var v=inp.value.trim(), k=inp.getAttribute("data-k");
    if(!v) return "is empty. Fill it in, or write N/A if it does not apply.";
    if(k==="caps" && v!==v.toUpperCase()) return "is not in capital letters. The form says to print in CAPITAL LETTERS.";
    if(k==="date" && !okDate(v)) return "should be month/day/year with two digits, two digits, and four digits, like 03/25/1985.";
    if(k==="phone" && v.replace(/\\D/g,"").length!==10) return "should have 10 digits, like (555) 010-0123.";
    if(k==="state" && !/^[A-Z]{2}$/.test(v)) return "should be 2 capital letters, like IL or TX.";
    if(k==="zip" && !/^\\d{5}$/.test(v)) return "should be 5 numbers, like 60640.";
    if(k==="email" && !/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(v)) return "doesn't look like an email. It needs an @ and a dot, like name@mail.com.";
    return "";
  }
  document.getElementById("fp-check").addEventListener("click",function(){
    var errs=[];
    f.querySelectorAll("input[data-k]").forEach(function(inp){var e=check(inp); inp.classList.toggle("fp-mal",!!e); inp.setAttribute("aria-invalid",e?"true":"false"); if(e)errs.push("<li><strong>"+name[inp.id]+"</strong> "+e+"</li>");});
    if(!f.querySelector('input[name="fp-av"]:checked')) errs.push("<li><strong>Availability</strong>: check one box.</li>");
    if(!document.getElementById("fp-sign").checked) errs.push("<li><strong>Signature</strong>: check the box to sign. A form without a signature is often not accepted.</li>");
    if(errs.length){fb.className="fb pista"; fb.innerHTML="<strong>Almost there.</strong> Fix these "+errs.length+" thing"+(errs.length>1?"s":"")+":<ul>"+errs.join("")+"</ul>";}
    else{fb.className="fb bien"; fb.innerHTML="✓ <strong>Your form is complete and correct.</strong> Every line is filled in, the dates are month/day/year, and you signed it. Well done!";}
  });
  f.addEventListener("reset",function(){fb.className="fb";fb.innerHTML="";f.querySelectorAll(".fp-mal").forEach(function(i){i.classList.remove("fp-mal");});});
})();
</script>"""

HISTORY = """<div class="formulario" role="region" aria-label="Sample work history section, filled in">
<p class="fm-t">EMPLOYMENT HISTORY (start with your most recent job)</p>
<div class="fm-g">
<p><span class="fm-l">Employer</span><span class="fm-v">SUNRISE HOTEL</span></p><p><span class="fm-l">Job title</span><span class="fm-v">HOUSEKEEPER</span></p>
<p><span class="fm-l">Dates (from – to)</span><span class="fm-v">06/2022 – PRESENT</span></p><p><span class="fm-l">Supervisor</span><span class="fm-v">MS. J. PARK</span></p>
<p class="fm-ancho"><span class="fm-l">Duties</span><span class="fm-v">CLEAN 15 ROOMS A DAY, RESTOCK SUPPLIES, REPORT REPAIRS</span></p>
<p class="fm-ancho"><span class="fm-l">Reason for leaving</span><span class="fm-v">LOOKING FOR FULL-TIME HOURS</span></p>
</div></div>"""


def lesson():
    P = C.Practicas()
    s1 = f"""<p>Forms are everywhere: job applications, school registration, the clinic, the bank, the apartment office. In Lesson 5.3 you learned to <strong>read</strong> form words. Now you will <strong>fill out</strong> forms. Follow these steps:</p>
<ol>
<li><strong>Read the whole form first.</strong> Look at every part before you write.</li>
<li><strong>Read the instructions.</strong> “Print in capital letters,” “Use black ink,” “Check one.”</li>
<li><strong>Have your information ready:</strong> your ID, your address with ZIP code, your phone, your dates (birthday, jobs).</li>
<li><strong>Write clearly.</strong> If the form says print, use capital letters, not script (cursive).</li>
<li><strong>Don't leave lines empty.</strong> If a line doesn't apply to you, write <strong>N/A</strong>.</li>
<li><strong>Check, sign, and date it.</strong></li>
</ol>
{C.caja("ojo", "Protect your private information", "<p>Some forms ask for your Social Security number, bank account, or ID number. Give them only on official forms from places you trust (an employer that hired you, a bank, a government office). Never send them by text message or to someone who calls or emails asking for them.</p>")}
{P("Check", "A line on the form doesn't apply to you. What do you write?", ["N/A", "nothing", "a question mark"], 0, {1: "A blank line may look like you forgot.", 2: "A question mark looks like you didn't understand."}, "<strong>N/A</strong>: not applicable.")}"""

    s2 = f"""<p>A job application has a part about your past jobs: the <strong>employment history</strong>. Start with your <strong>most recent</strong> job, then the one before it. Here is a sample:</p>
{HISTORY}
<p class="nota-fina">Sample data for this lesson: the hotel and the supervisor are invented.</p>
{C.tabla("Lines in the employment history", ["Line", "What to write"], [["Employer", "the name of the company"], ["Job title", "the name of your job: cook, cashier, housekeeper"],
        ["Dates (from – to)", "month/year you started and ended; PRESENT if you still work there"], ["Supervisor", "your boss's name"],
        ["Duties", "what you did: short phrases starting with a verb (clean, cook, help customers)"], ["Reason for leaving", "short and positive: looking for more hours, moved, better pay"]])}
{LN.puente('''<ul>
<li><strong>Job title</strong> = <em>puesto, cargo</em>. <strong>Duties</strong> = <em>tareas, funciones</em>.</li>
<li><strong>Present</strong> en las fechas = <em>hasta ahora, actualmente</em>.</li>
<li><strong>Application</strong> = <em>solicitud</em> (de trabajo). <strong>Apply</strong> = <em>solicitar</em>, no «aplicar» en el sentido de poner algo.</li>
<li>Si trabajó sin papeles de empleo formales (por ejemplo, limpiando casas), puede escribirlo: <em>Self-employed, house cleaning</em> (trabajo por cuenta propia).</li>
<li><strong>Reason for leaving</strong>: escriba algo breve y positivo. No hable mal del trabajo anterior.</li>
</ul>''')}
{P("Check", "Which job do you write <strong>first</strong> in the employment history?", ["your most recent job", "your first job ever", "your best job"], 0,
   {1: "Start from the newest one.", 2: "Order is by date, not by what you liked best."}, "Your <strong>most recent</strong> job.")}"""

    s3 = f"""<p>Now fill out this practice application. Press <strong>Check my form</strong>: the page will tell you which lines need fixing. You can use made-up information. Nothing is sent or saved.</p>
{FORM_HTML}
{FORM_JS}"""

    s4 = f"""<p>Some forms have a short question with a few lines to write. Answer with <strong>one to three complete sentences</strong>. Be clear and positive, and stay on the question.</p>
{C.tabla("Short questions on forms", ["Question", "Example answer"], [
        ["Why do you want to work here?", "I live near the store and I shop here every week. I like helping customers, and I want a full-time job."],
        ["Describe your skills.", "I am on time and I work well with others. I can lift heavy boxes, use a cash register, and speak English and Spanish."],
        ["Reason for your visit (clinic).", "I have had a cough and a fever for three days."]])}
{C.caja("tip", "Skills you already have", "<p>Many adults forget skills they use every day: speaking two languages, taking care of children or older family members, handling money, cooking for many people, fixing things. These are real skills. Write them!</p>")}
{P("Check", "Which is the best answer to “Why do you want this job?”", ["I like working with people, and the hours fit my family's schedule.", "Because.", "I need money and my last boss was terrible."], 0,
   {1: "That is not a complete sentence and says nothing.", 2: "Don't speak badly about a past job."}, "A clear, complete, positive answer.")}"""

    sections = [("s1", "Before you start", s1), ("s2", "Your work history", s2), ("s3", "Fill out a practice application", s3), ("s4", "Short answers on forms", s4)]
    homework = [("Your information sheet.", "Make a page with everything forms ask for: name, address, ZIP, phone, email, DOB, emergency contact. Keep it in a safe place to copy from."),
                ("Your work history.", "Write your last two jobs (or volunteer work) with employer, job title, dates, duties, and reason for leaving."),
                ("Your skills.", "Write three sentences about your skills. Include something you do at home or in your community."),
                ("A real form.", "Pick up a form at a store, a library, or a clinic, or print one. Fill it out in pencil first.")]
    quiz = [
        ("What should you do <strong>first</strong> with a form?", ["Read the whole form.", "Sign it.", "Fill in the first line quickly."], 0, {1: "Sign at the end.", 2: "Read it all first: there may be instructions."}, "<strong>Read the whole form.</strong>"),
        ("The form says “Please print.” You write…", ["in clear capital letters", "in script (cursive)", "your signature"], 0, {1: "Print is not cursive.", 2: "The signature is only on the signature line."}, "<strong>In clear capital letters.</strong>"),
        ("Your date of birth is August 9, 1988. You write…", ["08/09/1988", "09/08/1988", "1988/08/09"], 0, {1: "Day first is not the U.S. way.", 2: "Year first is not the U.S. way."}, "<strong>08/09/1988</strong>."),
        ("How many digits does a U.S. phone number have (with area code)?", ["10", "7", "5"], 0, {1: "Don't forget the area code.", 2: "5 is a ZIP code."}, "<strong>10</strong>."),
        ("In the employment history, “PRESENT” means…", ["you still work there", "you got a gift", "you were there on time"], 0, {1: "It is about time, not gifts.", 2: "It is about dates."}, "You <strong>still work there</strong>."),
        ("Which is a good “Reason for leaving”?", ["Looking for full-time hours", "My boss was a bad person"], 0, {}, "Short and <strong>positive</strong>."),
        ("Duties are…", ["what you did at your job", "your pay", "your boss's name"], 0, {1: "Pay is a different line.", 2: "That is Supervisor."}, "What you <strong>did</strong> at the job."),
        ("Who should you give your Social Security number to?", ["only official places you trust", "anyone who calls and asks", "a text message"], 0, {1: "This is a common scam.", 2: "Never send it by text."}, "Only <strong>official places you trust</strong>."),
        ("“Check one” means…", ["mark only one box", "check all the boxes", "write a check"], 0, {1: "Only one.", 2: "It is not about money."}, "Mark <strong>only one</strong> box."),
        ("A form asks “Why do you want this job?” How much do you write?", ["one to three complete sentences", "one word", "a full page"], 0, {1: "One word says too little.", 2: "There are only a few lines."}, "<strong>One to three complete sentences.</strong>"),
    ]
    rows_r = [
        ("Following instructions", "I read the whole form and follow its instructions (print, check one, black ink).", "I miss some instructions.", "I start writing without reading (<a href=\"#s1\">review section 1</a>)."),
        ("Formats", "I write dates, phone, state, and ZIP code the right way.", "I make a mistake in one or two lines.", "Many lines come back wrong (<a href=\"#s3\">practice section 3</a>)."),
        ("Short answers", "I answer with clear, complete, positive sentences.", "My answers are very short.", "I don't know what to write (<a href=\"#s4\">review section 4</a>)."),
    ]
    closing = "<p>You can fill out a form correctly. Next you will write <strong>short messages</strong>: a note to a teacher, a text, and an email to a boss.</p>"
    glossary = [("Application", "A form you fill out to ask for a job, a service, or a program."), ("Employment history", "The list of your past jobs."), ("Duties", "The tasks you did at a job."),
                ("Print", "Write in separate capital letters, not in script."), ("Certify", "Say officially that something is true.")]
    connection = ("<p>You can read form words. Today you will fill out a real-looking job application, and the page will check your work.</p>"
                  "<p><strong>What you need:</strong> your ID or your information sheet, so you can copy your information correctly.</p>")
    estd = LN.standards(["L.2.1"], base=["W.3"])
    return C.pagina_leccion(N, LN.title(N), "Read it all, write it clearly, sign it.", ["Writing", "Everyday writing"],
                            ["<strong>Follow</strong> the steps to fill out a form.", "<strong>Write</strong> your work history.",
                             "<strong>Fill out</strong> an application with dates, phone, state, and ZIP code in the right format.", "<strong>Answer</strong> short questions with complete sentences."],
                            estd, connection, sections, homework, quiz, rows_r, closing, ("7-3", LN.title("7-3")), glossary, P)


# ---------------------------------------------------------------- practice
def bank_format():
    items = [("Phone", "(555) 010-0123", ["555-0123", "(555) 010-01"]), ("ZIP code", "60640", ["606", "Chicago"]), ("State", "IL", ["Illinois State", "Ill."]),
             ("Date of birth (MM/DD/YYYY)", "04/15/1990", ["15/04/1990", "April 1990"]), ("Email", "rosa.perez@mail.com", ["rosa.perez.mail.com", "rosa perez@mail"]),
             ("Start date (MM/DD/YYYY)", "01/04/2027", ["4/1/27", "2027/01/04"]), ("Last name (print)", "PEREZ", ["perez", "Rosa"]),
             ("Today's date (MM/DD/YYYY)", "11/28/2026", ["28/11/2026", "Nov 28"])]
    return [{"enun": f"Which answer is written the right way for <strong>{l}</strong>?", "ops": [ok] + w, "ok": 0, "pista": "Check the format the line asks for.", "exp": f"<strong>{ok}</strong>."} for l, ok, w in items]


def bank_history():
    items = [("What goes on the <strong>Job title</strong> line?", "Cashier", ["Lakeside Grocery", "Ms. Park"]), ("What goes on the <strong>Employer</strong> line?", "Lakeside Grocery", ["Cashier", "06/2022"]),
             ("What goes on the <strong>Duties</strong> line?", "Help customers, count cash, stock shelves", ["Full-time", "Looking for more hours"]),
             ("What goes on the <strong>Supervisor</strong> line?", "Mr. D. Rivera", ["Cook", "PRESENT"]), ("You still work at this job. What do you write in “to”?", "PRESENT", ["NOW JOB", "N/A"]),
             ("Which is the best <strong>Reason for leaving</strong>?", "Moved to a new city", ["I hated it", "Because"]),
             ("You worked at a hotel (2019–2021) and a restaurant (2022–now). Which do you list first?", "the restaurant", ["the hotel", "it doesn't matter"])]
    return [{"enun": q, "ops": [ok] + w, "ok": 0, "pista": "Think about what each line asks for.", "exp": f"<strong>{ok}</strong>."} for q, ok, w in items]


def bank_answer():
    items = [("Why do you want this job?", "I enjoy helping people, and I live close to the store.", ["I need any job, it does not matter where.", "My cousin told me to apply here, I guess."]),
             ("Describe your skills.", "I speak English and Spanish, and I am good with numbers.", ["I have many skills, too many to list here.", "I don't really have skills."]),
             ("Reason for your visit (clinic).", "I have had a sore throat for four days.", ["Not feeling good, you will see when you check.", "I don't know, just check me."]),
             ("What hours can you work?", "I can work weekdays from 8 a.m. to 4 p.m.", ["Some days, it depends on how I feel that week.", "Whenever, I guess."]),
             ("Why are you taking this class?", "I want to earn my GED and get a better job.", ["I do not know yet, I will see if I like it.", "My friend is in it."])]
    return [{"enun": f"Which is the best answer on a form? <em>{q}</em>", "ops": [ok] + w, "ok": 0, "pista": "A good answer is a complete sentence, clear, and positive.", "exp": f"<strong>{ok}</strong>"} for q, ok, w in items]


def practice():
    mods = [
        ("formats", "Right format", C.om("m1", "Dates, phone, state, ZIP code, and email each have their own format.")),
        ("history", "Employment history", C.om("m2", "What goes on each line?")),
        ("answers", "Short answers", C.om("m3", "Complete, clear, and positive.")),
    ]
    js = (C.js_datos("FO", bank_format()) + C.js_datos("HI", bank_history()) + C.js_datos("AN", bank_answer()) +
          'creaBanco("m1", FO);\ncreaBanco("m2", HI);\ncreaBanco("m3", AN);\n')
    return C.pagina_practica(N, LN.title(N), "Three activities · the exercises change every time · two tries on each one", mods, js)


if __name__ == "__main__":
    LN.construye(N, lesson, practice)
