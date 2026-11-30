"""LearnGED · Quiénes somos / About us (about.html y es/quienes-somos.html).
Quién hace LearnGED, cómo se elaboran los materiales y qué datos se usan (privacidad).
Uso: python3 tools/build_quienes.py
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def pagina(lang):
    en = lang == "en"
    T = lambda a, b: a if en else b
    home = T("/", "/es/")
    secciones = [
        (T("who", "quienes"), T("Who we are", "Quiénes somos"), T(
            """<p>LearnGED is made by <strong>José M. Fernández</strong>, ABE/ASE Math Master Teacher at Harry S. Truman College, City Colleges of Chicago. He has taught GED classes to adults for many years.</p>
<p>LearnGED grew out of <em>GEDparaHispanos</em>, a free GED site in Spanish that he built over several years for adults who study in Spanish. LearnGED brings all that work together in one place, in English and in Spanish, with the same lessons in both languages.</p>
<p>Our goal is simple: that any adult who wants a GED can study for free, at home or in class, at their own pace and in their own language.</p>""",
            """<p>LearnGED lo hace <strong>José M. Fernández</strong>, profesor titular (Master Teacher) de Matemáticas de ABE/ASE en Harry S. Truman College, City Colleges of Chicago, que enseña GED a adultos desde hace muchos años.</p>
<p>LearnGED nació de <em>GEDparaHispanos</em>, un sitio gratuito de preparación para el GED en español que él construyó durante varios años para los adultos que estudian en español. LearnGED reúne todo ese trabajo en un solo lugar, en español y en inglés, con las mismas lecciones en los dos idiomas.</p>
<p>Nuestro objetivo es sencillo: que cualquier adulto que quiera obtener su GED pueda estudiar gratis, en casa o en clase, a su propio ritmo y en su idioma.</p>""")),
        (T("how", "como"), T("How we make the materials", "Cómo elaboramos los materiales"), T(
            """<ul>
<li><strong>Aligned with the official standards.</strong> Lessons follow the GED Assessment Guides for Educators for each subject and the College and Career Readiness (CCR) Standards for Adult Education. Teachers can see which standards each lesson covers in the standards maps.</li>
<li><strong>Written for adults who study on their own.</strong> Explanations use everyday examples (pay, prices, distances) and plain language. When you make a mistake in a practice, you get a hint and another try; if you miss again, you see how to solve it.</li>
<li><strong>The same content in both languages.</strong> The English and Spanish lessons teach the same methods, so you can switch languages without getting confused.</li>
<li><strong>Real sources.</strong> In social studies we use real public-domain documents, with a link to the official transcript kept by the archive or library that holds each one.</li>
<li><strong>With the help of artificial intelligence.</strong> We use Claude, the AI from Anthropic, as a work tool to draft, program, and check the materials. Professor Fernández plans every lesson, decides what it teaches and how, and reviews the result.</li>
<li><strong>Reviewed in class.</strong> Some GED teachers at the City Colleges of Chicago take part in reviewing the materials and use them with their students, and we correct what they and the students point out.</li>
</ul>""",
            """<ul>
<li><strong>Alineados con los estándares oficiales.</strong> Las lecciones siguen las guías de evaluación del GED para educadores (GED Assessment Guides for Educators) de cada materia y los estándares CCR de preparación para la universidad y el trabajo en la educación de adultos. Los profesores pueden ver qué estándares cubre cada lección en los mapas de estándares.</li>
<li><strong>Escritos para adultos que estudian por su cuenta.</strong> Las explicaciones usan ejemplos de la vida diaria (el sueldo, los precios, las distancias) y un lenguaje sencillo. Si se equivoca en una práctica, recibe una pista y otra oportunidad; si vuelve a fallar, ve cómo se resuelve.</li>
<li><strong>El mismo contenido en los dos idiomas.</strong> Las lecciones en español y en inglés enseñan los mismos métodos, para que pueda cambiar de idioma sin confundirse.</li>
<li><strong>Fuentes reales.</strong> En Estudios sociales usamos documentos reales de dominio público, con enlace a la transcripción oficial del archivo o la biblioteca que custodia cada uno.</li>
<li><strong>Con ayuda de inteligencia artificial.</strong> Usamos Claude, la inteligencia artificial de Anthropic, como herramienta de trabajo para redactar, programar y revisar los materiales. El profesor Fernández planifica cada lección, decide qué enseña y cómo, y revisa el resultado.</li>
<li><strong>Revisados en clase.</strong> Algunos profesores de GED de los City Colleges of Chicago participan en la revisión de los materiales y los usan con sus alumnos, y corregimos lo que ellos y los estudiantes nos señalan.</li>
</ul>""")),
        (T("privacy", "privacidad"), T("Privacy: what data we use", "Privacidad: qué datos usamos"), T(
            """<ul>
<li><strong>No accounts, no ads, no tracking.</strong> You do not need to sign up, and we do not use analytics or advertising tools.</li>
<li><strong>Your settings stay on your device.</strong> Your language, larger text, and high contrast are saved only in your browser.</li>
<li><strong>Practice tests.</strong> They ask for your name and your class code (if you study on your own, you type 9999). If you have a class code, your report is sent by email to your teacher at the end. If you study on your own, it is not sent to anyone unless you press the button to send it to a LearnGED teacher. If you type your email address, you also get a copy. The email is sent through the EmailJS service.</li>
<li><strong>Extended response evaluator.</strong> If you use it, it works with your own Groq key, and your text is sent to Groq to be evaluated.</li>
<li>The official GED test is given by GED Testing Service, not by LearnGED. To register for it, you create an account on their site, under their own privacy rules.</li>
</ul>""",
            """<ul>
<li><strong>Sin cuentas, sin publicidad y sin rastreadores.</strong> No necesita registrarse, y no usamos herramientas de analítica ni de publicidad.</li>
<li><strong>Sus preferencias se quedan en su equipo.</strong> El idioma, el texto más grande y el alto contraste se guardan solo en su navegador.</li>
<li><strong>Exámenes de práctica.</strong> Piden su nombre y el código de su clase (si estudia por su cuenta, escribe 9999). Si tiene código de clase, al terminar su informe se envía por correo a su profesor. Si estudia por su cuenta, no se envía a nadie, salvo que usted pulse el botón para enviarlo a un profesor de LearnGED. Si escribe su dirección de correo, también le llega una copia. El correo se envía mediante el servicio EmailJS.</li>
<li><strong>Evaluador de la respuesta extendida.</strong> Si lo usa, funciona con su propia clave de Groq, y su texto se envía a Groq para evaluarlo.</li>
<li>El examen GED oficial lo administra GED Testing Service, no LearnGED. Para inscribirse, usted crea una cuenta en su sitio, con sus propias normas de privacidad.</li>
</ul>""")),
        (T("license", "licencia"), T("Free to use and share", "Libre para usar y compartir"), T(
            """<p>All LearnGED materials are free. Teachers and programs may use and share them with their students under the <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/" rel="license">Creative Commons BY-NC-SA 4.0</a> license: give credit, do not sell them, and share any changes under the same license.</p>""",
            """<p>Todos los materiales de LearnGED son gratuitos. Profesores y programas pueden usarlos y compartirlos con sus alumnos bajo la licencia <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/" rel="license">Creative Commons BY-NC-SA 4.0</a>: citen la autoría, no los vendan y compartan los cambios con la misma licencia.</p>""")),
    ]
    indice = "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t, _ in secciones)
    cuerpo = "\n".join(f'<section class="bloque" id="{i}"><h2>{t}</h2>\n{c}\n</section>' for i, t, c in secciones)
    otro = T("/es/quienes-somos.html", "/about.html")
    return f'''<!DOCTYPE html>
<!-- LearnGED · {T("About us", "Quiénes somos")} — {T("built by", "construida con")} tools/build_quienes.py -->
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{T("About us · LearnGED", "Quiénes somos · LearnGED")}</title>
<meta name="description" content="{T("Who makes LearnGED, how the materials are made, and what data we use.", "Quién hace LearnGED, cómo se elaboran los materiales y qué datos usamos.")}">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="alternate" hreflang="{T("es", "en")}" href="{otro}">
<link href="/fonts/fonts.css" rel="stylesheet">
<link rel="stylesheet" href="/learnged.css?v=6">
<style>
  main.acercade,.top .wrap,footer .wrap{{max-width:880px}}
  .acercade h1{{color:var(--navy);margin:16px 0 6px;font-size:1.75em;display:flex;align-items:center;gap:14px}}
  .acercade h1 img{{width:64px;height:auto}}
  .acercade .indice{{display:flex;flex-wrap:wrap;gap:6px;list-style:none;margin:8px 0 18px;padding:0}}
  .acercade .indice a{{display:inline-block;border:1px solid var(--line);border-radius:999px;padding:4px 12px;background:#fff;color:var(--navy);text-decoration:none;font-weight:700;font-size:.92em}}
  .bloque{{background:#fff;border:1px solid var(--line);border-left:6px solid var(--teal);border-radius:12px;padding:16px 22px;margin:0 0 18px;scroll-margin-top:12px}}
  .bloque:nth-of-type(2){{border-left-color:var(--rust)}}
  .bloque:nth-of-type(3){{border-left-color:var(--mustard)}}
  .bloque h2{{margin:0 0 8px;font-size:1.3rem;color:var(--navy)}}
  .bloque ul{{padding-left:1.2em;margin:0}}
  .bloque li{{margin:0 0 8px}}
  body.hc .bloque{{border-color:#000}}
</style>
</head>
<body>
<a class="skip" href="#main">{T("Skip to content", "Saltar al contenido")}</a>
<header class="top">
  <div class="wrap">
    <a class="logo" href="{home}"><img src="/img/learnged-logo-horizontal.svg" alt="{T("LearnGED home", "Inicio de LearnGED")}"></a>
    <div class="tools">
      <a class="inicio" href="{home}"><span aria-hidden="true">🏠 </span>{T("Home", "Inicio")}</a>
      <button type="button" id="b-big" data-off="{T("A+ Larger text", "A+ Texto más grande")}" data-on="{T("A− Smaller text", "A− Texto más pequeño")}">{T("A+ Larger text", "A+ Texto más grande")}</button>
      <button type="button" id="b-hc" data-off="{T("High contrast", "Alto contraste")}" data-on="{T("Less contrast", "Menor contraste")}">{T("High contrast", "Alto contraste")}</button>
      <nav class="lang" aria-label="Language / Idioma">
        <a href="/about.html" lang="en" hreflang="en" data-lang="en"{' aria-current="true"' if en else ""}>EN</a>
        <a href="/es/quienes-somos.html" lang="es" hreflang="es" data-lang="es"{"" if en else ' aria-current="true"'}>ES</a>
      </nav>
    </div>
  </div>
</header>
<main id="main" class="wrap acercade">
<nav class="migas" aria-label="{T("Breadcrumb", "Ruta de navegación")}"><a href="{home}">{T("Home", "Inicio")}</a> <span aria-hidden="true">›</span> <span aria-current="page">{T("About us", "Quiénes somos")}</span></nav>
<h1><img src="/img/leo-animado.svg" alt="">{T("About LearnGED", "Acerca de LearnGED")}</h1>
<ul class="indice">{indice}</ul>
{cuerpo}
</main>
<footer><div class="wrap">
<p class="tm">© 2026. <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/" rel="license">CC BY-NC-SA 4.0</a>. {T("GED® is a registered trademark of the American Council on Education (ACE) and administered exclusively by GED Testing Service LLC under license. LearnGED is not affiliated with, endorsed by, or approved by ACE or GED Testing Service.", "GED® es una marca registrada del American Council on Education (ACE), administrada exclusivamente por GED Testing Service LLC bajo licencia. LearnGED no está afiliado a ACE ni a GED Testing Service, ni cuenta con su respaldo o aprobación.")}</p>
</div></footer>
<script>
(function(){{
  function get(k){{try{{return localStorage.getItem(k);}}catch(e){{return null;}}}}
  function set(k,v){{try{{localStorage.setItem(k,v);}}catch(e){{}}}}
  var b=document.body;
  [['b-big','big'],['b-hc','hc']].forEach(function(x){{
    var btn=document.getElementById(x[0]);
    function pon(on){{btn.textContent=on?btn.getAttribute('data-on'):btn.getAttribute('data-off');}}
    if(get('learnged-'+x[1])==='1'){{b.classList.add(x[1]);pon(true);}}
    btn.addEventListener('click',function(){{
      var on=b.classList.toggle(x[1]); pon(on); set('learnged-'+x[1],on?'1':'0');
    }});
  }});
  document.querySelectorAll('.lang a').forEach(function(a){{
    a.addEventListener('click',function(){{set('learnged-lang',a.getAttribute('data-lang'));}});
  }});
}})();
</script>
</body>
</html>
'''


if __name__ == "__main__":
    for lang, ruta in (("en", "about.html"), ("es", "es/quienes-somos.html")):
        open(os.path.join(ROOT, ruta), "w", encoding="utf-8").write(pagina(lang))
        print("ok", ruta)
