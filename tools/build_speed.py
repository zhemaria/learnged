"""LearnGED · Speed practice ("against the clock"), ported from the GEDparaHispanos math/fast_* quizzes.
Each quiz has a bilingual bank in math/speed/<bank>.js that runs on the shared engine math/speed.js.
Pages: math/level-N/speed-<en>.html and es/matematicas/nivel-N/rapidez-<es>.html (styles: tools/speed.css).
The irrational numbers quiz keeps its own builder (tools/build_n3_speed.py).
Usage: python3 tools/build_speed.py"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSS = open(os.path.join(ROOT, "tools", "speed.css"), encoding="utf-8").read()
CSS += """  body{font-family:'Segoe UI',system-ui,sans-serif;}
  .lg-bar{display:flex;align-items:center;justify-content:flex-start;gap:18px;flex-wrap:wrap;background:#fff;border-bottom:1px solid #e3e7ec;padding:8px max(18px,calc((100% - 828px)/2));}
  .lg-bar img{display:block;height:42px;width:auto}
  .lg-link{color:#1E3A5F;font-weight:700;text-decoration:none;font-size:15px}
  .lg-link:hover,.lg-link:focus{text-decoration:underline}
  .fr{white-space:nowrap}
  .fr sup{font-size:.72em;vertical-align:.45em}
  .fr sub{font-size:.72em;vertical-align:-.15em}
  .expresion.larga{font-size:24px}
  .figura{text-align:center;margin:4px 0 14px}
  .figura svg{max-width:100%;height:auto}
  .figura table{margin:0 auto;border-collapse:collapse;font-size:17px}
  .figura th,.figura td{border:1px solid var(--linea);padding:6px 12px;text-align:center}
  .figura th{background:var(--tema-bg)}
  .frg{display:inline-flex;flex-direction:column;vertical-align:middle;text-align:center;margin:0 .15em}
  .frg>span:last-child{border-top:2px solid currentColor;padding-top:2px}
  .ex-mini{font-weight:700;color:var(--tema-d)}
  .fig-mini svg{max-width:320px;height:auto}
  .fig-mini table{border-collapse:collapse;font-size:15px}.fig-mini th,.fig-mini td{border:1px solid var(--linea);padding:3px 8px}
  .calc-fila{margin:12px 0 0}
  .btn-calc{background:#fff;color:var(--tema-d);border:2px solid var(--tema);border-radius:10px;padding:8px 16px;font:inherit;font-size:15px;font-weight:700;cursor:pointer;min-height:44px}
  @media print{.lg-bar{display:none}}
"""

# bank, en, es, level, lesson (en file stem), lesson es stem, calculator, title en, title es, subtitle en, subtitle es
QUIZ = [
    ("integers", "integers", "enteros", 2, "1-3", "1-3", False, "Integers against the clock", "Números enteros contra reloj",
     "Add, subtract, multiply, and divide signed numbers; powers, roots, and absolute value", "Sumar, restar, multiplicar y dividir con signos; potencias, raíces y valor absoluto"),
    ("order", "order-of-operations", "orden-operaciones", 2, "3-3", "3-3", False, "Order of operations against the clock", "Orden de las operaciones contra reloj",
     "Priority, signs, exponents, nested groups, and finding errors", "Jerarquía, signos, exponentes, agrupaciones anidadas y búsqueda de errores"),
    ("percent", "percent", "porcentajes", 2, "5-3", "5-3", True, "Percent against the clock", "Porcentajes contra reloj",
     "Find the part, the percent, or the whole; increase, discount, and applications", "Hallar la parte, el porcentaje o el total; aumento, descuento y aplicaciones"),
    ("proportions", "percent-proportions", "porcentajes-proporciones", 2, "4-3", "4-3", True, "Percent and proportions: everyday problems", "Porcentajes y proporciones: problemas de la vida diaria",
     "Unit rates, the rule of three, percent, interest, and inverse proportion", "Tasas unitarias, regla de tres, porcentaje, interés y proporción inversa"),
    ("statistics", "statistics", "estadistica", 2, "8-1", "8-1", True, "Statistics against the clock", "Estadística contra reloj",
     "Mean, median, mode, and range, in numbers and in context", "Media, mediana, moda y rango, con números y en contexto"),
    ("fractions", "fractions", "fracciones", 1, "4-4", "4-4", False, "Fractions against the clock", "Fracciones contra reloj",
     "Add, subtract, multiply, and divide fractions and mixed numbers; simplify and compare", "Sumar, restar, multiplicar y dividir fracciones y mixtos; simplificar y comparar"),
    ("gcflcm", "gcf-lcm", "mcd-mcm", 1, "4-1-gcf-lcm", "4-1-mcd-mcm", False, "Prime factors, GCF, and LCM against the clock", "Factores primos, MCD y MCM contra reloj",
     "Prime factorization, greatest common factor, least common multiple, and when to use each", "Descomposición en primos, máximo común divisor, mínimo común múltiplo y cuándo usar cada uno"),
    ("algebraic", "algebraic-language", "lenguaje-algebraico", 3, "4-1", "4-1", False, "Algebraic language against the clock", "Lenguaje algebraico contra reloj",
     "Translate words to expressions and equations, and back", "Traducir palabras a expresiones y ecuaciones, y al revés"),
    ("linear", "linear-equations", "ecuaciones-lineales", 3, "4-3", "4-3", False, "Linear equations against the clock", "Ecuaciones de primer grado contra reloj",
     "One and two steps, variables on both sides, parentheses and fractions, word problems", "Uno y dos pasos, variables en ambos lados, paréntesis y fracciones, problemas"),
    ("inequalities", "inequalities", "desigualdades", 3, "5-2", "5-2", False, "Inequalities against the clock", "Desigualdades contra reloj",
     "Solve, flip the sign when you must, and read the number line", "Resolver, invertir el signo cuando toca y leer la recta numérica"),
    ("pythagoras", "pythagorean-theorem", "pitagoras", 3, "6-2", "6-2", True, "The Pythagorean theorem against the clock", "El teorema de Pitágoras contra reloj",
     "Hypotenuse, leg, right triangle or not, diagonals, and applications", "Hipotenusa, cateto, ¿es rectángulo?, diagonales y aplicaciones"),
    ("geometry", "plane-geometry", "geometria-plana", 3, "6-3", "6-3", True, "Plane geometry against the clock", "Geometría plana contra reloj",
     "Perimeter, area, similar figures, and right triangles", "Perímetro, área, figuras semejantes y triángulos rectángulos"),
    ("graphs", "statistical-graphs", "graficas-estadisticas", 3, "7-3", "7-3", True, "Statistical graphs against the clock", "Gráficas estadísticas contra reloj",
     "Bar, line, and circle graphs, histograms, and conclusions from data", "Barras, líneas, circulares, histogramas y conclusiones a partir de los datos"),
    ("probability", "probability", "probabilidad", 3, "8-2", "8-2", True, "Probability and counting against the clock", "Probabilidad y conteo contra reloj",
     "Simple and compound probability, complements, counting, permutations, and combinations", "Probabilidad simple y compuesta, complemento, conteo, permutaciones y combinaciones"),
    ("solids", "solids", "cuerpos-geometricos", 4, "2-2", "2-2", True, "Solids against the clock", "Cuerpos geométricos contra reloj",
     "Volume and surface area of prisms, cylinders, cones, pyramids, and spheres", "Volumen y área total de prismas, cilindros, conos, pirámides y esferas"),
    ("special", "special-products", "productos-notables", 4, "3-1", "3-1", False, "Special products against the clock", "Productos notables contra reloj",
     "Square of a sum or difference, sum times difference, FOIL, and the missing term", "Cuadrado de una suma o diferencia, suma por diferencia, binomios y el término que falta"),
    ("factoring", "factoring", "factorizacion", 4, "3-3", "3-3", False, "Factoring against the clock", "Factorización contra reloj",
     "Common factor, difference of squares, perfect square trinomials, x² + bx + c, and choosing the method", "Factor común, diferencia de cuadrados, trinomio cuadrado perfecto, x² + bx + c y elegir el método"),
    ("quadratic", "quadratic-equations", "ecuaciones-cuadraticas", 4, "4-3", "4-3", False, "Quadratic equations against the clock", "Ecuaciones de segundo grado contra reloj",
     "Solve, the discriminant, the vertex, and problems with parabolas", "Resolver, el discriminante, el vértice y problemas con parábolas"),
    ("systems", "systems", "sistemas", 4, "6-2", "6-2", False, "Systems of equations against the clock", "Sistemas de ecuaciones contra reloj",
     "Substitution, elimination, how many solutions, and checking a solution", "Sustitución, eliminación, cuántas soluciones y comprobar una solución"),
    ("functions", "functions-graphs", "funciones-graficas", 4, "7-3", "7-3", False, "Functions and graphs against the clock", "Funciones y gráficas contra reloj",
     "Evaluate, linear functions, tables, quadratics, and domain and range", "Evaluar, funciones lineales, tablas, cuadráticas y dominio y rango"),
]


def urls(q, en):
    bank, sen, ses, niv, lec_en, lec_es = q[:6]
    if en:
        return f"math/level-{niv}/speed-{sen}.html", f"lesson-{lec_en}.html"
    return f"es/matematicas/nivel-{niv}/rapidez-{ses}.html", f"leccion-{lec_es}.html"


def pagina(q, en):
    bank, sen, ses, niv, lec_en, lec_es, calc, ten, tes, sen_sub, ses_sub = q
    t = (lambda a, b: a) if en else (lambda a, b: b)
    _, lec = urls(q, en)
    num_lec = lec_en.split("-gcf")[0].replace("-", ".")
    titulo = t(ten, tes)
    calc_li = (t("Have the <strong>calculator</strong> at hand if you need it, as in the part of the GED test where it is allowed: the Calculator button at the top opens the TI-30XS.",
                 "Tenga a mano la <strong>calculadora</strong> si la necesita, como en la parte del GED donde se permite: el botón Calculadora de arriba abre la TI-30XS.") if calc else
               t("Work <strong>without a calculator</strong>: the goal is to answer quickly and surely, as in the part of the GED test where it is not allowed.",
                 "Trabaje <strong>sin calculadora</strong>: la meta es responder rápido y seguro, como en la parte del GED donde no se permite."))
    calc_btn = f'<div class="calc-fila"><button type="button" class="btn-calc" data-gph-calculadora>🖩 {t("TI-30XS calculator", "Calculadora TI-30XS")}</button></div>' if calc else ""
    calc_css = "<style>@media (max-width:760px){.lg-bar{padding-top:54px}} .lg-bar{padding-right:max(18px,300px)}@media (max-width:760px){.lg-bar{padding-right:18px}}</style>\n" if calc else ""
    calc_js = f'<script src="/js/{t("calculator", "calculadora")}.js" data-color="#004d40" defer></script>\n' if calc else ""
    return f'''<!DOCTYPE html>
<!-- LearnGED · {t("Speed practice", "Ejercicios de rapidez")}: {titulo}
     José M. Fernández, ABE/ASE Math Master Teacher, Harry S. Truman College — City Colleges of Chicago · CC BY-NC-SA 4.0
     {t("Generated by tools/build_speed.py; the questions are in", "Generado por tools/build_speed.py; las preguntas están en")} /math/speed/{bank}.js -->
<html lang="{t("en", "es")}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{titulo} · LearnGED</title>
<meta name="description" content="{t(sen_sub, ses_sub)}.">
<meta name="license" content="CC BY-NC-SA 4.0"><link rel="license" href="https://creativecommons.org/licenses/by-nc-sa/4.0/">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<style>
{CSS}</style>
{calc_css}</head>
<body>
<nav class="lg-bar" aria-label="LearnGED"><a class="lg-logo" href="{t("/", "/es/")}"><img src="/img/learnged-logo-horizontal.svg" alt="{t("LearnGED home", "Inicio de LearnGED")}" height="34"></a><a class="lg-link lg-inicio" href="{t("/", "/es/")}" style="border:1.5px solid #1E3A5F;border-radius:999px;padding:3px 12px"><span aria-hidden="true">🏠 </span>{t("Home", "Inicio")}</a><a class="lg-link" href="{lec}">{t("← Back to Lesson", "← Volver a la Lección")} {num_lec}</a></nav>
<div class="contenedor">
<header class="principal">
  <div class="ruta">{t(f"LearnGED · Math · Level {niv} · Speed practice", f"LearnGED · Matemáticas · Nivel {niv} · Ejercicios de rapidez")}</div>
  <h1>{titulo}</h1>
  <p>{t(sen_sub, ses_sub)} · {t(f"Level {niv}, Lesson {num_lec}", f"Nivel {niv}, Lección {num_lec}")}</p>
</header>
<main id="main">
<section id="pantalla-inicio" aria-labelledby="t-inicio">
  <div class="tarjeta">
    <h2 id="t-inicio">{t("How it works", "Cómo funciona")}</h2>
    <ul class="instr">
      <li>{t("Each question has a time limit, as on the GED test, where you have about a minute and a half per question. If time runs out, the question counts as unanswered and the explanation is shown.", "Cada pregunta tiene un tiempo límite, como en el GED, donde hay cerca de minuto y medio por pregunta. Si se acaba, la pregunta cuenta como no contestada y se muestra la explicación.")}</li>
      <li>{t("After each answer you see the explanation of the steps. Read it calmly before you go on to the next one.", "Después de cada respuesta aparece la explicación del procedimiento. Lea con calma antes de pasar a la siguiente.")}</li>
      <li>{calc_li}</li>
      <li>{t("You can answer with the mouse or with the keys <strong>1</strong>, <strong>2</strong>, <strong>3</strong>, and <strong>4</strong>; the <strong>Enter</strong> key goes to the next question.", "Puede responder con el ratón o con las teclas <strong>1</strong>, <strong>2</strong>, <strong>3</strong> y <strong>4</strong>; la tecla <strong>Intro</strong> pasa a la siguiente pregunta.")}</li>
      <li>{t("If you prefer to go at your own pace, choose “No clock.” Each round brings new numbers.", "Si prefiere ir a su ritmo, elija «Sin reloj». Cada ronda trae números nuevos.")}</li>
    </ul>
  </div>
  <div class="tarjeta">
    <h2 id="t-modos">{t("Choose what to practice", "Elija qué practicar")}</h2>
    <p style="margin:0;">{t("Each option has its own link: you can save it or share it to go straight to that category.", "Cada opción tiene su propio enlace: puede guardarlo o compartirlo para ir directamente a esa categoría.")}</p>
    <nav aria-labelledby="t-modos"><ul class="modos" id="lista-modos"></ul></nav>
    <p class="elegido" id="elegido" aria-live="polite"></p>
    <div class="fila-ajustes" role="group" aria-labelledby="rot-tiempo">
      <span class="rot" id="rot-tiempo">{t("Time:", "Tiempo:")}</span>
      <button type="button" class="conmutador" id="con-tiempo" aria-pressed="true">{t("With clock", "Con reloj")}</button>
      <button type="button" class="conmutador" id="sin-tiempo" aria-pressed="false">{t("No clock (at my own pace)", "Sin reloj (a mi ritmo)")}</button>
    </div>
    <div class="botones"><button type="button" class="btn" id="btn-comenzar">{t("Start", "Comenzar")}</button></div>
  </div>
</section>
<section id="pantalla-juego" class="oculto" aria-labelledby="t-juego">
  <h2 id="t-juego" class="sr-only">{t("Current question", "Pregunta en curso")}</h2>
  <div class="tarjeta">
    <div class="barra-sup">
      <span class="contador" id="contador"></span>
      <span class="insignia" id="insignia"></span>
      <span class="puntos" id="puntos"></span>
    </div>
    <div class="progreso" aria-hidden="true"><div id="barra-progreso"></div></div>
    <div class="reloj" id="reloj">
      <span class="num" id="reloj-num" aria-hidden="true">30 s</span>
      <div class="pista" aria-hidden="true"><div id="reloj-barra"></div></div>
    </div>
    <p class="sr-only" id="aviso-reloj" aria-live="assertive"></p>
    <p class="pregunta-txt" id="pregunta-txt"></p>
    <div class="figura" id="figura"></div>
    <div class="expresion" id="expresion"></div>
    <div class="opciones" id="opciones" role="group" aria-labelledby="pregunta-txt"></div>
    <div id="retro" class="retro oculto" aria-live="polite"></div>
    <div class="botones">
      <button type="button" class="btn oculto" id="btn-siguiente">{t("Next", "Siguiente")}</button>
      <button type="button" class="btn sec" id="btn-salir">{t("Finish now", "Terminar ahora")}</button>
    </div>
  </div>
</section>
<section id="pantalla-resultados" class="oculto" aria-labelledby="t-res">
  <div class="tarjeta">
    <h2 id="t-res" tabindex="-1">{t("Results", "Resultados")}</h2>
    <p class="marcador" id="marcador"></p>
    <p class="mensaje" id="mensaje"></p>
    <table class="desglose">
      <caption class="sr-only">{t("Correct answers in each category of the practice.", "Aciertos obtenidos en cada categoría del ejercicio.")}</caption>
      <thead><tr><th scope="col">{t("Category", "Categoría")}</th><th scope="col">{t("Correct", "Correctas")}</th><th scope="col">{t("Percent", "Porcentaje")}</th></tr></thead>
      <tbody id="tabla-desglose"></tbody>
    </table>
    <div id="consejo"></div>
    <div id="zona-fallos"></div>
    <div class="botones">
      <button type="button" class="btn" id="btn-repetir">{t("Try again with new numbers", "Repetir con otros números")}</button>
      <button type="button" class="btn sec" id="btn-inicio">{t("Back to the start", "Volver al inicio")}</button>
    </div>
  </div>
</section>
</main>
<footer>
  <p>LearnGED · {t("Math · Speed practice", "Matemáticas · Ejercicios de rapidez")} · {titulo}</p>
  <p>José M. Fernández, ABE/ASE Math Master Teacher, Harry S. Truman College — City Colleges of Chicago</p>
  <p>© 2026. {t('This work is licensed under <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/" rel="license">Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)</a>.', 'Esta obra está licenciada bajo <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es" rel="license">Creative Commons Reconocimiento-NoComercial-CompartirIgual 4.0 Internacional (CC BY-NC-SA 4.0)</a>.')}</p>
</footer>
</div>
<script src="/math/speed.js?v=1"></script>
<script src="/math/speed/{bank}.js?v=1"></script>
{calc_js}</body>
</html>
'''


if __name__ == "__main__":
    import sys
    solo = set(sys.argv[1:])
    for q in QUIZ:
        if solo and q[0] not in solo:
            continue
        if not os.path.exists(os.path.join(ROOT, "math", "speed", q[0] + ".js")):
            print("  (sin banco todavía)", q[0]); continue
        for en in (True, False):
            ruta, _ = urls(q, en)
            open(os.path.join(ROOT, ruta), "w", encoding="utf-8").write(pagina(q, en))
            print("ok", ruta)
