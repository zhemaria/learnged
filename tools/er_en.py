# -*- coding: utf-8 -*-
"""LearnGED · RLA English path · shared pieces for the extended response (Level 4, Topics 7 and 8).
The two texts are written for this lesson. Text 1 cites real facts: the Chicago Public Library ended overdue fines on October 1, 2019
(City of Chicago announcement, September 30, 2019), and NPR reported (November 30, 2019) that returns rose 240% in the first weeks, according to
Library Commissioner Andrea Telli. Consulted November 2026. All other names and numbers (the city of Brookfield, its budget) are invented.
"""
import rla as R

PROMPT = ("In your response, analyze both texts to determine which position is better supported. Use relevant and specific evidence from both texts to support your response. "
          "You should expect to spend up to 45 minutes planning, drafting, and editing your response.")

T1 = ["<strong>Text 1 · “Libraries Should Be Fine-Free,” by Denise Howard, director of a public library system</strong>",
      "(1) For decades, libraries charged small fines for late books. We believed fines taught responsibility. The evidence now shows that they mostly taught people to stay away.",
      "(2) Fines fall hardest on the families who need the library most. A child who owes a few dollars can be blocked from borrowing, and a parent working two jobs may decide it is easier never to come back. In many cities, the neighborhoods with the most blocked cards are the neighborhoods with the lowest incomes.",
      "(3) When the Chicago Public Library ended overdue fines on October 1, 2019, the results were striking. According to Library Commissioner Andrea Telli, returns increased by 240% in the first weeks, as people brought back books they had been afraid to return. The goal of a library is to get books into people's hands and back on the shelves, and removing fines did both.",
      "(4) Critics worry about lost money. But fines are a small part of most library budgets, and collecting them costs staff time. Libraries can still charge for items that are never returned. The question is simple: do we want to punish readers or to welcome them back?"]
T2 = ["<strong>Text 2 · “Keep Library Fines,” by Martin Cole, member of the Brookfield City Council</strong>",
      "(1) Some cities have decided to stop charging library fines. Brookfield should not follow them. Fines are fair, they pay for services, and they teach an important lesson.",
      "(2) Last year our library collected about $95,000 in fines. That money paid for summer reading programs and new children's books. If we end fines, either taxpayers will pay more or the children will lose those programs.",
      "(3) Fines also teach responsibility. When I was young, I paid my own library fines with my allowance, and I never forgot to return a book again. Young people today need to learn that rules have consequences.",
      "(4) Finally, without fines, people will keep books as long as they like. Popular books will sit in someone's house while others wait for months. Once we stop expecting people to follow this rule, they will stop following other rules too."]
SRC = "Both texts are written for this lesson. Text 1 cites real facts about the Chicago Public Library (City of Chicago, 2019; NPR, November 30, 2019); the city of Brookfield and its numbers are invented."


def texts_html():
    t = lambda ps: '<div class="texto-lectura">' + "".join(f"<p>{p}</p>" for p in ps) + "</div>"
    return (f'<div class="texto-lectura"><p><strong>The prompt</strong></p><p>{PROMPT}</p></div>' + t(T1) + t(T2) + f'<p class="nota-fina">{SRC}</p>')


def rubric_table(C):
    return C.tabla("The three traits of the GED extended response (0 to 2 points each)", ["Trait", "What graders look for"], [[f"<strong>{a[0]}</strong>", b[0]] for a, b in R.RASGOS])


TIMER = r"""<p><strong>45-minute timer:</strong> <span id="re-crono" role="timer" aria-live="off">45:00</span> <button type="button" class="btn-sec" id="re-crono-btn">Start</button> <button type="button" class="btn-sec" id="re-crono-reset">Reset</button></p>
<p class="nota-fina">Suggested pacing: 10 minutes to read and plan, 30 to write, 5 to revise.</p>
<script>(function(){var cr=document.getElementById('re-crono'),cb=document.getElementById('re-crono-btn'),rs=document.getElementById('re-crono-reset');if(!cr)return;var t=null,r=2700;
function p(){var m=Math.floor(r/60),s=r%60;cr.textContent=m+':'+(s<10?'0':'')+s;if(r===2100||r===300){cr.classList.add('aviso-t');}}
cb.addEventListener('click',function(){if(t){clearInterval(t);t=null;cb.textContent='Continue';return;}cb.textContent='Pause';t=setInterval(function(){r--;p();if(r<=0){clearInterval(t);t=null;cb.disabled=true;cr.textContent='Time is up. Finish your sentence and revise.';}},1000);});
rs.addEventListener('click',function(){clearInterval(t);t=null;r=2700;cb.disabled=false;cb.textContent='Start';p();});p();})();</script>"""


def self_score(levels):
    """levels: three lists of three descriptions (0, 1, 2 points) for traits 1–3."""
    fs = ""
    for i, ((name, _), lv) in enumerate(zip(R.RASGOS, levels)):
        opts = "".join(f'<label><input type="radio" name="tr{i}" value="{v}"> <strong>{v}</strong> · {d}</label><br>' for v, d in enumerate(lv))
        fs += f'<fieldset><legend>{name[0]}</legend>{opts}</fieldset>'
    js = r"""<script>(function(){var a=document.getElementById('autoev');if(!a)return;var f=function(){var t=0,n=0;a.querySelectorAll('fieldset').forEach(function(fs){var c=fs.querySelector('input:checked');if(c){t+=+c.value;n++;}});
a.querySelector('.autoev-res').textContent=n<3?'Choose a level for each trait to see your score.':'Your score: '+t+' of 6. '+(t>=5?'Excellent: you are close to the top score.':t>=3?'Good progress: work on the trait with the fewest points.':'Go back to Lessons 7.1 and 7.2 and rewrite your response.');};a.addEventListener('change',f);f();})();</script>"""
    return f'<div id="autoev" class="autoev">{fs}<p class="autoev-res" aria-live="polite"></p></div>{js}'


LEVELS = [["I gave my opinion, or I didn't say which argument is better supported.", "I chose one argument, with some evidence from one text.", "I chose the better-supported argument and explained it with specific evidence from both texts."],
          ["My ideas are not organized; no clear introduction or conclusion.", "I have an introduction, body, and conclusion, but some ideas are not explained.", "My ideas follow a logical order, are well explained, and are connected with transitions."],
          ["Many errors make my response hard to understand.", "Some errors, but the reader understands me.", "Few errors; varied, complete sentences and precise words."]]
