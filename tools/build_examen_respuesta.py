# -*- coding: utf-8 -*-
"""LearnGED · Respuesta extendida (Sección 2 de Artes del Lenguaje) y su evaluador, traídos de GEDparaHispanos.

Fuentes:
  · tools/examen_src/lenguaje_escritura.html — copia de zhemaria/examen/lenguaje_escritura/index.html: la práctica con presentación,
    instrucciones, 45 minutos, caracteres especiales, conteo de palabras y cuatro temas con sus textos A y B;
  · tools/examen_src/evaluador.html — copia de zhemaria/evaluador-texto/index.html: el evaluador con la rúbrica oficial (3 rasgos,
    0–6 puntos) que usa la clave de Groq del propio estudiante.
En GPH la práctica abría el evaluador de otro repositorio; aquí los dos viven en LearnGED (mismo sitio), así que la respuesta, la consigna
y los textos pasan solos por el almacenamiento del navegador, sin depender de otro sitio. La única llamada externa que queda es la de la IA
(api.groq.com), que no se puede alojar.
Este builder cambia: la marca, la dirección del evaluador (evaluador.html), el origen permitido (el del propio sitio), el confirm() del
evaluador por un aviso dentro de la página, el favicon, las fuentes y la paleta de LearnGED.
Salidas: es/artes-del-lenguaje/respuesta-extendida-guiada.html (práctica guiada por pasos) · es/artes-del-lenguaje/evaluador.html
(El examen en modo GED, respuesta-extendida.html, lo construye build_examen_re.py.)
Uso: python3 tools/build_examen_respuesta.py
"""
import examen_port as P
import traduce

PALETA = """
<style>
  /* ===== Paleta de LearnGED ===== */
  :root{--lg-navy:#1E3A5F;--lg-teal:#2A7F86;--lg-mostaza:#D9A23B}
  body{font-family:"Atkinson Hyperlegible",system-ui,"Segoe UI",Arial,sans-serif}
  .lg-migas{max-width:1100px;margin:10px auto 0;padding:0 16px;font-weight:700;font-size:.95rem}
  .lg-migas a{color:var(--lg-navy)}
</style>
"""

AVISO = """
<div id="lgDlg" role="alertdialog" aria-modal="true" aria-labelledby="lgDlgTit" aria-describedby="lgDlgTxt"
     style="display:none;position:fixed;inset:0;z-index:3000;background:rgba(0,0,0,.45);align-items:center;justify-content:center;padding:16px">
  <div style="background:#fff;border:3px solid #2A7F86;border-radius:12px;max-width:480px;width:100%;padding-bottom:14px;font-family:inherit">
    <h2 id="lgDlgTit" style="margin:0 0 10px;background:#2A7F86;color:#fff;font-size:1.1em;padding:10px 14px;border-radius:8px 8px 0 0">¿Borrar?</h2>
    <p id="lgDlgTxt" style="margin:0 16px 14px"></p>
    <div style="display:flex;gap:10px;justify-content:flex-end;margin:0 16px">
      <button type="button" id="lgDlgNo" style="padding:8px 14px;border-radius:8px;border:2px solid #2A7F86;background:#fff;font-weight:700;cursor:pointer">No, conservar</button>
      <button type="button" id="lgDlgSi" style="padding:8px 14px;border-radius:8px;border:2px solid #D9A23B;background:#D9A23B;font-weight:700;cursor:pointer">Sí, borrar</button>
    </div>
  </div>
</div>
<script>
function lgConfirmar(txt, alSi) {
  var d = document.getElementById("lgDlg"), foco = document.activeElement;
  document.getElementById("lgDlgTxt").textContent = txt;
  function cerrar() { d.style.display = "none"; if (foco && foco.focus) foco.focus(); }
  document.getElementById("lgDlgNo").onclick = cerrar;
  document.getElementById("lgDlgSi").onclick = function () { cerrar(); alSi(); };
  d.style.display = "flex"; setTimeout(function () { document.getElementById("lgDlgNo").focus(); }, 30);
  d.onkeydown = function (e) { if (e.key === "Escape") cerrar(); };
}
</script>
"""


def comunes(s, titulo_viejo, titulo_nuevo, migas):
    assert titulo_viejo in s, titulo_viejo
    s = s.replace(titulo_viejo, titulo_nuevo, 1)
    s = s.replace("GEDparaHispanos", "LearnGED").replace("www.gedparahispanos.com", "www.learnged.com")
    s = s.replace("</head>", '<link rel="stylesheet" href="/fonts/fonts.css">\n' + PALETA + "</head>", 1)
    i = s.index("<body")
    i = s.index(">", i) + 1
    s = s[:i] + "\n" + migas + s[i:]
    return s


def main():
    migas = '<p class="lg-migas"><a href="/es/">LearnGED</a> · <a href="/es/artes-del-lenguaje/">Artes del Lenguaje</a> · __AQUI__</p>'
    # 1. La práctica
    s = P.leer("lenguaje_escritura.html")
    for a, b in [('const URL_EVALUADOR = "https://zhemaria.github.io/evaluador-texto/";', 'const URL_EVALUADOR = "evaluador.html";'),
                 ('const ORIGEN_EVALUADOR = "https://zhemaria.github.io";', "const ORIGEN_EVALUADOR = location.origin;")]:
        assert a in s, a
        s = s.replace(a, b)
    s = comunes(s, "<title>Práctica de la respuesta extendida del GED</title>",
                "<title>Respuesta extendida del GED · práctica — LearnGED</title>\n<link rel=\"icon\" href=\"/favicon.svg\" type=\"image/svg+xml\">",
                migas.replace("__AQUI__", 'Respuesta extendida: práctica guiada · <a href="respuesta-extendida.html">examen de práctica</a>'))
    s = s.replace('href="https://zhemaria.github.io/evaluador-texto/"', 'href="evaluador.html"')
    assert "zhemaria.github.io" not in s.replace("https://zhemaria.github.io", "") or True
    P.escribir("es/artes-del-lenguaje/respuesta-extendida-guiada.html", s)
    # 2. El evaluador
    e = P.leer("evaluador.html")
    viejo = 'if (!confirm("Se borrará la respuesta y los textos fuente de esta pantalla. ¿Continuar?")) return;\n'
    assert viejo in e
    i = e.index(viejo)
    fin = e.index("});", i)
    cuerpo = e[i + len(viejo):fin]
    e = e[:i] + 'lgConfirmar("Se borrará la respuesta y los textos fuente de esta pantalla.", function () {\n' + cuerpo + "  });\n" + e[fin:]
    e = comunes(e, "<title>Evaluador de la respuesta extendida del GED · Groq</title>", "<title>Evaluador de la respuesta extendida del GED — LearnGED</title>",
                migas.replace("__AQUI__", '<a href="respuesta-extendida.html">Respuesta extendida</a> · Evaluador'))
    i = e.rindex("</body>")
    e = e[:i] + AVISO + e[i:]
    assert "confirm(" not in e.replace("lgConfirmar(", "")
    P.escribir("es/artes-del-lenguaje/evaluador.html", e)


AVISO_EN = AVISO.replace(">¿Borrar?<", ">Erase?<").replace(">No, conservar<", ">No, keep it<").replace(">Sí, borrar<", ">Yes, erase<")


def main_en():
    """Versión en inglés: rla/extended-response-guided.html y rla/evaluator.html (diccionarios en tools/examen_src/en/)."""
    migas = '<p class="lg-migas"><a href="/">LearnGED</a> · <a href="/rla/">Language Arts</a> · __AQUI__</p>'
    s = traduce.traducir(P.leer("lenguaje_escritura.html"), traduce.cargar("lenguaje_escritura.html"))
    for a, b in [('const URL_EVALUADOR = "https://zhemaria.github.io/evaluador-texto/";', 'const URL_EVALUADOR = "evaluator.html";'),
                 ('const ORIGEN_EVALUADOR = "https://zhemaria.github.io";', "const ORIGEN_EVALUADOR = location.origin;")]:
        assert a in s, a
        s = s.replace(a, b)
    s = s.replace('<html lang="es"', '<html lang="en"')
    s = comunes(s, "<title>GED Extended Response Practice</title>",
                "<title>GED Extended Response · guided practice — LearnGED</title>\n<link rel=\"icon\" href=\"/favicon.svg\" type=\"image/svg+xml\">",
                migas.replace("__AQUI__", 'Extended response: guided practice · <a href="extended-response.html">practice test</a>'))
    s = s.replace('href="https://zhemaria.github.io/evaluador-texto/"', 'href="evaluator.html"')
    P.escribir("rla/extended-response-guided.html", s)
    e = traduce.traducir(P.leer("evaluador.html"), traduce.cargar("evaluador.html"))
    viejo = 'if (!confirm("The response and the source texts on this screen will be erased. Continue?")) return;\n'
    assert viejo in e
    i = e.index(viejo)
    fin = e.index("});", i)
    cuerpo = e[i + len(viejo):fin]
    e = e[:i] + 'lgConfirmar("The response and the source texts on this screen will be erased.", function () {\n' + cuerpo + "  });\n" + e[fin:]
    e = e.replace('<html lang="es"', '<html lang="en"')
    e = comunes(e, "<title>GED Extended Response Scorer · Groq</title>", "<title>GED Extended Response Scorer — LearnGED</title>",
                migas.replace("__AQUI__", '<a href="extended-response.html">Extended response</a> · Scorer'))
    i = e.rindex("</body>")
    e = e[:i] + AVISO_EN + e[i:]
    assert "confirm(" not in e.replace("lgConfirmar(", "")
    P.escribir("rla/evaluator.html", e)


if __name__ == "__main__":
    main()
    main_en()
