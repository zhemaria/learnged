"""LearnGED · marco común de las páginas sueltas (pruebas de ubicación, Rumbo al college…).
Barra superior con Inicio, A+ y alto contraste, selector EN | ES (a la página equivalente), migas,
pie con licencia y aviso de marca, y el guion que recuerda las preferencias del visitante.
Uso: from paginas import pagina, T  →  pagina(lang, titulo, cuerpo, otra=ruta_equivalente, ...)
"""
import os, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def escribe(ruta, texto):
    p = os.path.join(ROOT, ruta)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(texto)
    print("ok", ruta)


def pagina(lang, titulo, cuerpo, otra, desc="", migas=(), css=(), estilo="", scripts="", constructor="", cabecera="", main_cls="wrap"):
    """otra: ruta absoluta de la misma página en el otro idioma. migas: [(texto, href)…]; la última sin href."""
    en = lang == "en"
    T = lambda a, b: a if en else b
    home = "/" if en else "/es/"
    yo = "#"
    lnk = (f'<a href="{yo}" lang="en" hreflang="en" data-lang="en" aria-current="true">EN</a><a href="{otra}" lang="es" hreflang="es" data-lang="es">ES</a>' if en else
           f'<a href="{otra}" lang="en" hreflang="en" data-lang="en">EN</a><a href="{yo}" lang="es" hreflang="es" data-lang="es" aria-current="true">ES</a>')
    mg = ""
    if migas:
        partes = [f'<a href="{home}">{T("Home", "Inicio")}</a>'] + [(f'<a href="{h}">{t}</a>' if h else f'<span aria-current="page">{t}</span>') for t, h in migas]
        mg = f'<nav class="migas" aria-label="{T("Breadcrumb", "Ruta")}">' + ' <span aria-hidden="true">›</span> '.join(partes) + "</nav>"
    hojas = "".join(f'<link rel="stylesheet" href="{c}">\n' for c in css)
    return f'''<!DOCTYPE html>
<!-- LearnGED · {html.escape(titulo)}{(" — built by " + constructor) if constructor else ""}
     José M. Fernández, ABE/ASE Math Master Teacher, Harry S. Truman College — City Colleges of Chicago · CC BY-NC-SA 4.0 -->
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(titulo)} · LearnGED</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="author" content="José M. Fernández">
<meta name="license" content="CC BY-NC-SA 4.0"><link rel="license" href="https://creativecommons.org/licenses/by-nc-sa/4.0/">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="alternate" hreflang="{T("es", "en")}" href="{otra}">
<link href="/fonts/fonts.css" rel="stylesheet">
<link rel="stylesheet" href="/learnged.css?v=6">
{hojas}{("<style>" + estilo + "</style>") if estilo else ""}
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
      <nav class="lang" aria-label="Language / Idioma">{lnk}</nav>
    </div>
  </div>
</header>
{cabecera}
<main id="main" class="{main_cls}">
{mg}
{cuerpo}
</main>
<footer><div class="wrap">
<p>José M. Fernández, ABE/ASE Math Master Teacher, Harry S. Truman College — City Colleges of Chicago</p>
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
    btn.addEventListener('click',function(){{ var on=b.classList.toggle(x[1]); pon(on); set('learnged-'+x[1],on?'1':'0'); }});
  }});
  document.querySelectorAll('.lang a').forEach(function(a){{ a.addEventListener('click',function(){{set('learnged-lang',a.getAttribute('data-lang'));}}); }});
  document.querySelectorAll('.lang a[href="#"]').forEach(function(a){{ a.addEventListener('click',function(e){{e.preventDefault();}}); }});
}})();
</script>
{scripts}
</body>
</html>
'''
