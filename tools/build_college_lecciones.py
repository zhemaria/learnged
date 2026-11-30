"""LearnGED · Rumbo al college · Lecciones 1–4 (precálculo) y 5–7 (trigonometría), EN/ES.
  college/math-N.html   y   es/rumbo-al-college/matematicas-N.html
Usa tools/leccion_college.py (marco) y los motores /math/lesson.js y /math/practice.js.
Uso: python3 tools/build_college_lecciones.py
"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leccion_college as M
from leccion_college import t, caja, ejemplo, tabla, formula, practica, plano, AZUL, ROJO, VERDE, MORADO
from paginas import escribe
import college_datos as D

def F(n, d): return f'<span class="frac"><span>{n}</span><span>{d}</span></span>'
def R(x): return f'√<span class="radicando">{x}</span>'


# =================================================================== 1 · Funciones
def l1():
    s1 = (f'<p>{t("A <strong>function</strong> gives exactly one output for each input. We write f(x), read “f of x.” The <strong>domain</strong> is the set of inputs you are allowed to use; the <strong>range</strong> is the set of outputs you get.", "Una <strong>función</strong> da exactamente una salida para cada entrada. Se escribe f(x), que se lee «f de x». El <strong>dominio</strong> es el conjunto de entradas que se pueden usar; el <strong>rango</strong> (o recorrido) es el conjunto de salidas que se obtienen.")}</p>'
          f'<p>{t("In college algebra, two rules limit the domain of a real function:", "En el álgebra universitaria, dos reglas limitan el dominio de una función real:")}</p>'
          + tabla(t("Domain restrictions", "Restricciones del dominio"), [t("If the function has…", "Si la función tiene…"), t("Rule", "Regla"), t("Example", "Ejemplo")],
                  [[t("a fraction", "una fracción"), t("the denominator cannot be 0", "el denominador no puede ser 0"), "g(x) = 5/(x + 2): x ≠ −2"],
                   [t("an even root (√)", "una raíz par (√)"), t("the inside cannot be negative", "lo de adentro no puede ser negativo"), f"f(x) = {R('x − 3')}: x ≥ 3"]])
          + ejemplo(t("Example 1 · Find the domain and the range of f(x) = √(x − 3)", "Ejemplo 1 · Halle el dominio y el rango de f(x) = √(x − 3)"),
                    [("1", t("Inside of the root:", "Lo de adentro de la raíz:"), t("x − 3 ≥ 0, so x ≥ 3. Domain: x ≥ 3, or [3, ∞).", "x − 3 ≥ 0, así que x ≥ 3. Dominio: x ≥ 3, o [3, ∞).")),
                     ("2", t("Outputs:", "Salidas:"), t("a square root is never negative, and f(3) = 0. Range: y ≥ 0, or [0, ∞).", "una raíz cuadrada nunca es negativa, y f(3) = 0. Rango: y ≥ 0, o [0, ∞).")),
                     ("✓", t("Check with the graph:", "Compruebe con la gráfica:"), t("it starts at (3, 0) and goes up to the right.", "empieza en (3, 0) y sube hacia la derecha."))])
          + plano([(lambda x: math.sqrt(x - 3), AZUL, "")], -1, 11, -2, 5, t("Graph of f of x equals the square root of x minus 3: it starts at the point 3, 0 and rises slowly to the right.", "Gráfica de f de x igual a la raíz cuadrada de x menos 3: empieza en el punto 3, 0 y sube despacio hacia la derecha."), puntos=[(3, 0, ROJO)], rotulos=[(6.2, 2.6, "f(x) = √(x − 3)", AZUL)])
          + caja("ojo", t("Watch out", "Atención"), f'<p>{t("Interval notation uses [ ] when the endpoint is included and ( ) when it is not. Infinity always takes ( ).", "La notación de intervalos usa [ ] cuando el extremo se incluye y ( ) cuando no. El infinito siempre lleva ( ).")}</p>'))
    s2 = (f'<p>{t("To <strong>compose</strong> two functions is to use the output of one as the input of the other. (f ∘ g)(x) = f(g(x)): first g, then f.", "<strong>Componer</strong> dos funciones es usar la salida de una como entrada de la otra. (f ∘ g)(x) = f(g(x)): primero g, después f.")}</p>'
          + formula("(f ∘ g)(x) = f(g(x))")
          + ejemplo(t("Example 2 · f(x) = 2x + 1 and g(x) = x²", "Ejemplo 2 · f(x) = 2x + 1 y g(x) = x²"),
                    [("1", "f(g(x)):", t("put g(x) = x² into f: 2(x²) + 1 = 2x² + 1.", "ponga g(x) = x² dentro de f: 2(x²) + 1 = 2x² + 1.")),
                     ("2", "g(f(x)):", t("put f(x) = 2x + 1 into g: (2x + 1)² = 4x² + 4x + 1.", "ponga f(x) = 2x + 1 dentro de g: (2x + 1)² = 4x² + 4x + 1.")),
                     ("✓", t("The order matters:", "El orden importa:"), t("f(g(x)) and g(f(x)) are different. For x = 3: f(g(3)) = f(9) = 19, but g(f(3)) = g(7) = 49.", "f(g(x)) y g(f(x)) son distintas. Para x = 3: f(g(3)) = f(9) = 19, pero g(f(3)) = g(7) = 49."))])
          + practica("p1", t("Practice: composition", "Práctica: composición")))
    s3 = (f'<p>{t("The <strong>inverse</strong> f⁻¹ undoes what f does: if f(2) = 5, then f⁻¹(5) = 2. Only <strong>one-to-one</strong> functions (each output comes from one input) have an inverse. On the graph, no horizontal line crosses them twice.", "La <strong>inversa</strong> f⁻¹ deshace lo que hace f: si f(2) = 5, entonces f⁻¹(5) = 2. Solo las funciones <strong>inyectivas</strong> (cada salida viene de una sola entrada) tienen inversa. En la gráfica, ninguna recta horizontal las corta dos veces.")}</p>'
          + ejemplo(t("Example 3 · Find the inverse of f(x) = 3x − 4", "Ejemplo 3 · Halle la inversa de f(x) = 3x − 4"),
                    [("1", t("Write y:", "Escriba y:"), "y = 3x − 4"), ("2", t("Swap x and y:", "Intercambie x e y:"), "x = 3y − 4"),
                     ("3", t("Solve for y:", "Despeje y:"), "x + 4 = 3y → y = (x + 4)/3"),
                     ("✓", t("Check:", "Compruebe:"), t("f(f⁻¹(x)) = 3 · (x + 4)/3 − 4 = x. It works.", "f(f⁻¹(x)) = 3 · (x + 4)/3 − 4 = x. Funciona."))])
          + plano([(lambda x: 3 * x - 4, AZUL, ""), (lambda x: (x + 4) / 3, VERDE, ""), (lambda x: x, "#9e9e9e", "")], -6, 6, -6, 6,
                  t("The graphs of f of x equals 3x minus 4, its inverse x plus 4 over 3, and the line y equals x. The two graphs are mirror images across the line y equals x.", "Las gráficas de f de x igual a 3x menos 4, de su inversa x más 4 entre 3 y de la recta y igual a x. Las dos gráficas son simétricas respecto de la recta y igual a x."),
                  rotulos=[(1.4, 4.6, "f", AZUL), (4.2, 3.1, "f⁻¹", VERDE), (3.6, 5.2, "y = x", "#616161")])
          + caja("tip", t("Tip", "Consejo"), f'<p>{t("The graph of f⁻¹ is the mirror image of the graph of f across the line y = x. The domain of f is the range of f⁻¹, and the other way around.", "La gráfica de f⁻¹ es el reflejo de la gráfica de f respecto de la recta y = x. El dominio de f es el rango de f⁻¹, y al revés.")}</p>')
          + practica("p2", t("Practice: domain and inverse", "Práctica: dominio e inversa")))
    js = r'''
creaPracticaOM("p1", function(){ var a = aleatorio(2, 4), b = aleatorio(-5, 5), k = aleatorio(-3, 3), c = aleatorio(1, 3), g = k * k + c, ok = a * g + b, mal = (a * k + b) * (a * k + b) + c;
  return {enun: "f(x) = " + a + "x" + sgC(b) + T(" and ", " y ") + "g(x) = x² + " + c + ". " + T("Find f(g(" + neg(k) + ")).", "Halle f(g(" + neg(k) + "))."), correcta: "ok",
    opciones: opcC([neg(ok), neg(mal), neg(a * k + b + k * k + c), neg(a * k * k + b)]),
    pista: T("First g: g(" + neg(k) + ") = " + neg(k) + "² + " + c + " = " + g + ". Then put that number into f.", "Primero g: g(" + neg(k) + ") = " + neg(k) + "² + " + c + " = " + g + ". Después ponga ese número en f."),
    bien: "g(" + neg(k) + ") = " + g + T("; f(", "; f(") + g + ") = " + a + " · " + g + sgC(b) + " = " + neg(ok) + "."}; });
creaPracticaOM("p2", function(){
  if (Math.random() < .5){ var h = elige([-6, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6]), raiz = Math.random() < .5;
    return raiz ? {enun: T("What is the domain of ", "¿Cuál es el dominio de ") + "f(x) = √(x" + sgC(-h) + ")?", correcta: "ok", opciones: opcC(["x ≥ " + neg(h), "x > " + neg(h), "x ≤ " + neg(h), "x ≥ " + neg(-h), "x ≥ 0"]),
        pista: T("The inside of a square root cannot be negative: x" + sgC(-h) + " ≥ 0.", "Lo de adentro de una raíz cuadrada no puede ser negativo: x" + sgC(-h) + " ≥ 0."), bien: "x" + sgC(-h) + " ≥ 0 → x ≥ " + neg(h) + "."}
      : {enun: T("Which number is NOT in the domain of ", "¿Qué número NO está en el dominio de ") + "g(x) = 4/(x" + sgC(-h) + ")?", correcta: "ok", opciones: opcC([neg(h), neg(-h), "0", "4", neg(h + 1), "−4"]),
        pista: T("The denominator cannot be 0. When is x" + sgC(-h) + " equal to 0?", "El denominador no puede ser 0. ¿Cuándo vale 0 la expresión x" + sgC(-h) + "?"), bien: "x" + sgC(-h) + " = 0 → x = " + neg(h) + T(": dividing by 0 is not defined.", ": dividir entre 0 no está definido.")}; }
  var a = aleatorio(2, 5), b = aleatorio(-9, 9); while (!b) b = aleatorio(-9, 9);
  return {enun: T("What is the inverse of ", "¿Cuál es la inversa de ") + "f(x) = " + a + "x" + sgC(b) + "?", correcta: "ok",
    opciones: opcC(["f⁻¹(x) = (x" + sgC(-b) + ")/" + a, "f⁻¹(x) = (x" + sgC(b) + ")/" + a, "f⁻¹(x) = " + a + "x" + sgC(-b), "f⁻¹(x) = x/" + a + sgC(-b)]),
    pista: T("Write y = " + a + "x" + sgC(b) + ", swap x and y, and solve for y: first undo the " + neg(b) + ", then the × " + a + ".", "Escriba y = " + a + "x" + sgC(b) + ", intercambie x e y, y despeje y: primero deshaga el " + neg(b) + ", después el × " + a + "."),
    bien: "x = " + a + "y" + sgC(b) + " → " + "x" + sgC(-b) + " = " + a + "y → y = (x" + sgC(-b) + ")/" + a + "."}; });
'''
    quiz = [
        (t("What is the domain of f(x) = 1/(x − 5)?", "¿Cuál es el dominio de f(x) = 1/(x − 5)?"), [("a", t("all real numbers except 5", "todos los reales excepto 5")), ("b", "x ≥ 5"), ("c", t("all real numbers except −5", "todos los reales excepto −5")), ("d", "x > 0")], "a",
         {"b": t("A fraction only fails when its denominator is 0.", "Una fracción solo falla cuando su denominador es 0."), "c": t("Set x − 5 = 0. Which x makes it true?", "Iguale x − 5 = 0. ¿Qué x lo cumple?"), "d": t("Negative inputs are allowed here; only one value is not.", "Aquí se permiten entradas negativas; solo un valor no.")}, t("x − 5 ≠ 0, so x ≠ 5.", "x − 5 ≠ 0, así que x ≠ 5.")),
        (t("What is the range of f(x) = x² + 1?", "¿Cuál es el rango de f(x) = x² + 1?"), [("a", t("all real numbers", "todos los reales")), ("b", "y ≥ 1"), ("c", "y ≥ 0"), ("d", "y > 1")], "b",
         {"a": t("Can x² + 1 be negative?", "¿Puede x² + 1 ser negativo?"), "c": t("x² is at least 0; what is x² + 1 at least?", "x² vale al menos 0; ¿cuánto vale al menos x² + 1?"), "d": t("Is 1 an output? Try x = 0.", "¿Es 1 una salida? Pruebe con x = 0.")}, t("x² ≥ 0, so x² + 1 ≥ 1, and f(0) = 1.", "x² ≥ 0, así que x² + 1 ≥ 1, y f(0) = 1.")),
        (t("f(x) = x + 3 and g(x) = 2x. What is f(g(4))?", "f(x) = x + 3 y g(x) = 2x. ¿Cuánto vale f(g(4))?"), [("a", "14"), ("b", "11"), ("c", "8"), ("d", "7")], "b",
         {"a": t("That is g(f(4)). Start with g.", "Eso es g(f(4)). Empiece por g."), "c": t("g(4) = 8 is only the first step.", "g(4) = 8 es solo el primer paso."), "d": t("You need g first: g(4) = 2 · 4.", "Primero hace falta g: g(4) = 2 · 4.")}, "g(4) = 8; f(8) = 11."),
        (t("If f(2) = 7, then f⁻¹(7) is:", "Si f(2) = 7, entonces f⁻¹(7) es:"), [("a", "7"), ("b", "1/7"), ("c", "2"), ("d", "−2")], "c",
         {"a": t("The inverse undoes f: it takes the output back to the input.", "La inversa deshace f: lleva la salida de vuelta a la entrada."), "b": t("f⁻¹ is not 1/f.", "f⁻¹ no es 1/f."), "d": t("No sign changes: just reverse the pair.", "No hay cambio de signo: solo invierta el par.")}, t("f takes 2 to 7, so f⁻¹ takes 7 back to 2.", "f lleva 2 a 7, así que f⁻¹ lleva 7 de vuelta a 2.")),
        (t("The inverse of f(x) = x/2 + 1 is:", "La inversa de f(x) = x/2 + 1 es:"), [("a", "2x + 1"), ("b", "2(x − 1)"), ("c", "x/2 − 1"), ("d", "2/x − 1")], "b",
         {"a": t("Undo in reverse order: first subtract 1, then multiply by 2.", "Deshaga en orden inverso: primero reste 1, después multiplique por 2."), "c": t("Dividing by 2 is undone by multiplying by 2.", "Dividir entre 2 se deshace multiplicando por 2."), "d": t("Swap x and y and solve for y.", "Intercambie x e y y despeje y.")}, "x = y/2 + 1 → x − 1 = y/2 → y = 2(x − 1)."),
        (t("Which function has no inverse (is not one-to-one)?", "¿Qué función no tiene inversa (no es inyectiva)?"), [("a", "f(x) = 2x"), ("b", "f(x) = x³"), ("c", "f(x) = x²"), ("d", "f(x) = x − 7")], "c",
         {"a": t("Each output of 2x comes from one input.", "Cada salida de 2x viene de una sola entrada."), "b": t("x³ is always increasing: it passes the horizontal line test.", "x³ siempre crece: pasa la prueba de la recta horizontal."), "d": t("A line with slope 1 is one-to-one.", "Una recta de pendiente 1 es inyectiva.")}, t("x² gives the same output for 3 and −3: f(3) = f(−3) = 9.", "x² da la misma salida para 3 y −3: f(3) = f(−3) = 9."))]
    lista = [(t("Domain and range", "Dominio y rango"), t("I find them with algebra and check with the graph.", "Los hallo con álgebra y los compruebo con la gráfica."), t("I find the domain but not always the range.", "Hallo el dominio, pero no siempre el rango."), t("I do not know what limits the domain.", "No sé qué limita el dominio.")),
             (t("Composition", "Composición"), t("I compute f(g(x)) in the right order.", "Calculo f(g(x)) en el orden correcto."), t("I mix up the order sometimes.", "A veces confundo el orden."), t("I multiply f and g instead.", "Multiplico f y g en su lugar.")),
             (t("Inverse", "Inversa"), t("I swap, solve, and check.", "Intercambio, despejo y compruebo."), t("I find it but do not check.", "La hallo, pero no compruebo.")  , t("I write 1/f(x).", "Escribo 1/f(x)."))]
    glos = [(t("domain", "dominio"), t("The inputs a function accepts.", "Las entradas que acepta una función.")), (t("range", "rango"), t("The outputs a function gives.", "Las salidas que da una función.")),
            (t("composition", "composición"), "f(g(x)): " + t("the output of g goes into f.", "la salida de g entra en f.")), (t("inverse", "inversa"), t("f⁻¹ undoes f: f(f⁻¹(x)) = x.", "f⁻¹ deshace f: f(f⁻¹(x)) = x."))]
    return dict(titulo=t(*D.LECCIONES[0][:2]), lema=t("Read the domain and range of a function, compose two functions, and find an inverse.", "Leer el dominio y el rango de una función, componer dos funciones y hallar una inversa."),
                objetivos=[t("<strong>Find</strong> the domain and range of a function.", "<strong>Hallar</strong> el dominio y el rango de una función."), t("<strong>Compose</strong> functions and evaluate f(g(x)).", "<strong>Componer</strong> funciones y evaluar f(g(x))."), t("<strong>Find and check</strong> the inverse of a function.", "<strong>Hallar y comprobar</strong> la inversa de una función.")],
                secciones=[("s-dominio", t("Domain and range", "Dominio y rango"), s1), ("s-composicion", t("Composition of functions", "Composición de funciones"), s2), ("s-inversa", t("Inverse functions", "Funciones inversas"), s3)],
                js=js, quiz=quiz, lista=lista, glos=glos)


# =================================================================== 2 · Transformaciones
def l2():
    padres = tabla(t("Parent functions", "Funciones madre"), [t("Name", "Nombre"), t("Equation", "Ecuación"), t("Shape", "Forma")],
                   [[t("quadratic", "cuadrática"), "y = x²", t("U-shaped parabola, vertex at (0, 0)", "parábola en U, vértice en (0, 0)")],
                    [t("absolute value", "valor absoluto"), "y = |x|", t("V shape, vertex at (0, 0)", "forma de V, vértice en (0, 0)")],
                    [t("square root", "raíz cuadrada"), "y = √x", t("starts at (0, 0) and rises slowly", "empieza en (0, 0) y sube despacio")],
                    [t("cubic", "cúbica"), "y = x³", t("S shape through (0, 0)", "forma de S que pasa por (0, 0)")],
                    [t("reciprocal", "recíproca"), "y = 1/x", t("two branches, never touches the axes", "dos ramas, nunca toca los ejes")]])
    s1 = f'<p>{t("Most graphs in college algebra are a few <strong>parent functions</strong> moved, stretched, or flipped. If you know the parents, you can sketch hundreds of graphs.", "La mayoría de las gráficas del álgebra universitaria son unas pocas <strong>funciones madre</strong> desplazadas, estiradas o volteadas. Si conoce las madres, puede dibujar cientos de gráficas.")}</p>' + padres
    s2 = (f'<p>{t("A number <strong>outside</strong> the function moves the graph up or down. A number <strong>inside</strong>, with x, moves it left or right, and the direction is the opposite of the sign.", "Un número <strong>afuera</strong> de la función mueve la gráfica hacia arriba o hacia abajo. Un número <strong>adentro</strong>, con la x, la mueve a la izquierda o a la derecha, y la dirección es la contraria al signo.")}</p>'
          + tabla(t("Shifts", "Desplazamientos"), [t("Equation", "Ecuación"), t("Effect", "Efecto")],
                  [["y = f(x) + k", t("up k units (down if k is negative)", "k unidades hacia arriba (hacia abajo si k es negativo)")], ["y = f(x − h)", t("right h units", "h unidades a la derecha")], ["y = f(x + h)", t("left h units", "h unidades a la izquierda")]])
          + plano([(lambda x: x * x, "#9e9e9e", ""), (lambda x: (x - 2) ** 2, AZUL, ""), (lambda x: x * x + 3, VERDE, "")], -4, 5, -1, 8,
                  t("Three parabolas: y equals x squared with vertex at the origin, y equals x minus 2 squared, moved 2 units right with vertex at 2, 0, and y equals x squared plus 3, moved 3 units up with vertex at 0, 3.", "Tres parábolas: y igual a x al cuadrado con vértice en el origen; y igual a x menos 2 al cuadrado, movida 2 unidades a la derecha, con vértice en 2, 0; y y igual a x al cuadrado más 3, movida 3 unidades hacia arriba, con vértice en 0, 3."),
                  rotulos=[(-3.6, 7, "y = x²", "#616161"), (2.8, 6.2, "y = (x − 2)²", AZUL), (-3.0, 4.4, "y = x² + 3", VERDE)], puntos=[(2, 0, AZUL), (0, 3, VERDE)])
          + caja("ojo", t("Watch out", "Atención"), f'<p>{t("(x − 2)² moves the graph to the <strong>right</strong>, not the left: the vertex is where x − 2 = 0, that is, x = 2.", "(x − 2)² mueve la gráfica a la <strong>derecha</strong>, no a la izquierda: el vértice está donde x − 2 = 0, es decir, x = 2.")}</p>')
          + practica("p1", t("Practice: read the shift", "Práctica: lea el desplazamiento")))
    s3 = (tabla(t("Stretches and reflections", "Estiramientos y reflexiones"), [t("Equation", "Ecuación"), t("Effect", "Efecto")],
                [["y = a · f(x), a > 1", t("vertical stretch (narrower)", "estiramiento vertical (más estrecha)")], ["y = a · f(x), 0 < a < 1", t("vertical shrink (wider)", "compresión vertical (más ancha)")],
                 ["y = −f(x)", t("reflection across the x-axis (upside down)", "reflexión respecto del eje x (boca abajo)")], ["y = f(−x)", t("reflection across the y-axis", "reflexión respecto del eje y")]])
          + plano([(lambda x: abs(x), "#9e9e9e", ""), (lambda x: 2 * abs(x), AZUL, ""), (lambda x: -abs(x), ROJO, "")], -4, 4, -4, 4,
                  t("Three V graphs: y equals absolute value of x, y equals 2 times absolute value of x, which is narrower, and y equals negative absolute value of x, which opens down.", "Tres gráficas en V: y igual al valor absoluto de x; y igual a 2 por el valor absoluto de x, más estrecha; y y igual al valor absoluto de x con signo menos, que se abre hacia abajo."),
                  rotulos=[(2.1, 3.6, "y = 2|x|", AZUL), (2.6, 1.7, "y = |x|", "#616161"), (1.6, -3.2, "y = −|x|", ROJO)]))
    s4 = (f'<p>{t("The <strong>vertex form</strong> of a quadratic puts all the transformations in view:", "La <strong>forma de vértice</strong> de una cuadrática deja ver todas las transformaciones:")}</p>' + formula("y = a(x − h)² + k")
          + f'<p>{t("The vertex is (h, k). If a &gt; 0 the parabola opens up; if a &lt; 0, it opens down. If |a| &gt; 1 it is narrower than y = x².", "El vértice es (h, k). Si a &gt; 0 la parábola se abre hacia arriba; si a &lt; 0, hacia abajo. Si |a| &gt; 1 es más estrecha que y = x².")}</p>'
          + ejemplo(t("Example · Describe y = −2(x + 1)² + 4", "Ejemplo · Describa y = −2(x + 1)² + 4"),
                    [("1", "h, k:", t("x + 1 = x − (−1), so h = −1; k = 4. Vertex (−1, 4).", "x + 1 = x − (−1), así que h = −1; k = 4. Vértice (−1, 4).")),
                     ("2", "a = −2:", t("it opens down and is narrower than y = x².", "se abre hacia abajo y es más estrecha que y = x².")),
                     ("✓", t("So:", "Así:"), t("move y = x² 1 left and 4 up, stretch it by 2, and turn it upside down. Its highest point is 4.", "mueva y = x² 1 a la izquierda y 4 arriba, estírela por 2 y póngala boca abajo. Su punto más alto es 4."))])
          + practica("p2", t("Practice: the vertex", "Práctica: el vértice")))
    js = r'''
var PADRES = [["x²", "(x", ")²"], ["|x|", "|x", "|"], ["√x", "√(x", ")"]];
creaPracticaOM("p1", function(){ var P = elige(PADRES), h = aleatorio(-5, 5), k = aleatorio(-5, 5); while (!h) h = aleatorio(-5, 5); while (!k) k = aleatorio(-5, 5);
  var eq = "y = " + P[1] + sgC(-h) + P[2] + sgC(k);
  function d(hh, kk){ return (hh > 0 ? T(hh + " right", hh + " a la derecha") : T(-hh + " left", -hh + " a la izquierda")) + T(", ", ", ") + (kk > 0 ? T(kk + " up", kk + " arriba") : T(-kk + " down", -kk + " abajo")); }
  return {enun: T("How is the graph of ", "¿Cómo se mueve la gráfica de ") + eq + T(" moved from y = ", " respecto de y = ") + P[0] + "?", correcta: "ok", opciones: opcC([d(h, k), d(-h, k), d(h, -k), d(-h, -k)]),
    pista: T("Inside, with x, the direction is the opposite of the sign. Outside, it is the same.", "Adentro, con la x, la dirección es la contraria al signo. Afuera, es la misma."),
    bien: T("x" + sgC(-h) + " = 0 when x = " + neg(h) + ", and " + neg(k) + " is added outside: ", "x" + sgC(-h) + " = 0 cuando x = " + neg(h) + ", y afuera se suma " + neg(k) + ": ") + d(h, k) + "."}; });
creaPracticaOM("p2", function(){ var a = elige([-3, -2, -1, 2, 3, 0.5]), h = aleatorio(-6, 6), k = aleatorio(-6, 6);
  var A = a === 1 ? "" : a === -1 ? "−" : (a === 0.5 ? "0.5" : neg(a)), eq = "y = " + A + "(x" + (h ? sgC(-h) : "") + ")²" + (k ? sgC(k) : "");
  return {enun: T("What is the vertex of ", "¿Cuál es el vértice de ") + eq + "?", correcta: "ok",
    opciones: opcC(["(" + neg(h) + ", " + neg(k) + ")", "(" + neg(-h) + ", " + neg(k) + ")", "(" + neg(k) + ", " + neg(h) + ")", "(" + neg(h) + ", " + neg(-k) + ")", "(" + neg(-h) + ", " + neg(-k) + ")"]),
    pista: T("In y = a(x − h)² + k the vertex is (h, k). Careful with the sign of h.", "En y = a(x − h)² + k el vértice es (h, k). Cuidado con el signo de h."),
    bien: T("The vertex is (", "El vértice es (") + neg(h) + ", " + neg(k) + T("). The number a only changes the width and the direction.", "). El número a solo cambia el ancho y la dirección.")}; });
'''
    quiz = [
        (t("y = x² − 5 is the graph of y = x² moved:", "y = x² − 5 es la gráfica de y = x² movida:"), [("a", t("5 down", "5 abajo")), ("b", t("5 right", "5 a la derecha")), ("c", t("5 up", "5 arriba")), ("d", t("5 left", "5 a la izquierda"))], "a",
         {"b": t("The 5 is outside, so it moves up or down.", "El 5 está afuera: mueve arriba o abajo."), "c": t("Outside, the direction follows the sign.", "Afuera, la dirección sigue al signo."), "d": t("Left or right would need the 5 inside, with x.", "Izquierda o derecha necesitaría el 5 adentro, con la x.")}, t("Subtracting 5 outside moves every point 5 down.", "Restar 5 afuera baja cada punto 5 unidades.")),
        (t("y = |x + 4| is the graph of y = |x| moved:", "y = |x + 4| es la gráfica de y = |x| movida:"), [("a", t("4 right", "4 a la derecha")), ("b", t("4 left", "4 a la izquierda")), ("c", t("4 up", "4 arriba")), ("d", t("4 down", "4 abajo"))], "b",
         {"a": t("Inside, the direction is the opposite of the sign.", "Adentro, la dirección es la contraria al signo."), "c": t("The 4 is inside, with x.", "El 4 está adentro, con la x."), "d": t("The 4 is inside, with x.", "El 4 está adentro, con la x.")}, t("x + 4 = 0 at x = −4: the vertex moves to (−4, 0).", "x + 4 = 0 en x = −4: el vértice pasa a (−4, 0).")),
        (t("Which graph opens down?", "¿Qué gráfica se abre hacia abajo?"), [("a", "y = 3x²"), ("b", "y = (x − 3)²"), ("c", "y = −3x²"), ("d", "y = x² − 3")], "c",
         {"a": t("a = 3 is positive.", "a = 3 es positivo."), "b": t("That is only a shift.", "Eso es solo un desplazamiento."), "d": t("That is only a shift down.", "Eso es solo un desplazamiento hacia abajo.")}, t("A negative a flips the parabola.", "Una a negativa voltea la parábola.")),
        (t("The vertex of y = 2(x − 3)² + 1 is:", "El vértice de y = 2(x − 3)² + 1 es:"), [("a", "(−3, 1)"), ("b", "(3, 1)"), ("c", "(2, 1)"), ("d", "(3, −1)")], "b",
         {"a": t("x − 3 = 0 when x = 3.", "x − 3 = 0 cuando x = 3."), "c": t("2 is a, the stretch, not h.", "2 es a, el estiramiento, no h."), "d": t("k = +1.", "k = +1.")}, "(h, k) = (3, 1)."),
        (t("Compared with y = x², the graph of y = 0.5x² is:", "Comparada con y = x², la gráfica de y = 0.5x² es:"), [("a", t("wider", "más ancha")), ("b", t("narrower", "más estrecha")), ("c", t("upside down", "boca abajo")), ("d", t("moved up", "más arriba"))], "a",
         {"b": t("Multiplying by 0.5 makes every height half as big.", "Multiplicar por 0.5 reduce cada altura a la mitad."), "c": t("0.5 is positive.", "0.5 es positivo."), "d": t("Nothing is added.", "No se suma nada.")}, t("0 < a < 1 shrinks it vertically, so it looks wider.", "0 < a < 1 la comprime verticalmente, así que se ve más ancha.")),
        (t("Which equation is y = √x moved 2 right and 3 up?", "¿Qué ecuación es y = √x movida 2 a la derecha y 3 arriba?"), [("a", "y = √(x + 2) + 3"), ("b", "y = √(x − 3) + 2"), ("c", "y = √(x − 2) + 3"), ("d", "y = √x + 5")], "c",
         {"a": t("Right means x − 2 inside.", "A la derecha significa x − 2 adentro."), "b": t("The horizontal number goes inside, the vertical outside.", "El número horizontal va adentro y el vertical afuera."), "d": t("You need one change inside and one outside.", "Hace falta un cambio adentro y otro afuera.")}, "y = √(x − 2) + 3.")]
    lista = [(t("Shifts", "Desplazamientos"), t("I read h and k with their signs.", "Leo h y k con sus signos."), t("I confuse left and right.", "Confundo izquierda y derecha."), t("I do not see the shifts.", "No veo los desplazamientos.")),
             (t("Stretches and reflections", "Estiramientos y reflexiones"), t("I know what a and the minus sign do.", "Sé qué hacen a y el signo menos."), t("I know one of the two.", "Sé una de las dos."), t("I do not know them.", "No las conozco.")),
             (t("Vertex form", "Forma de vértice"), t("I sketch y = a(x − h)² + k quickly.", "Dibujo y = a(x − h)² + k con rapidez."), t("I find the vertex but not the shape.", "Hallo el vértice, pero no la forma."), t("I do not use it.", "No la uso."))]
    glos = [(t("parent function", "función madre"), t("The simplest function of a family, like y = x².", "La función más simple de una familia, como y = x².")), (t("shift", "desplazamiento"), t("Moving a graph without changing its shape.", "Mover una gráfica sin cambiar su forma.")),
            (t("reflection", "reflexión"), t("Flipping a graph across an axis.", "Voltear una gráfica respecto de un eje.")), (t("vertex form", "forma de vértice"), "y = a(x − h)² + k")]
    return dict(titulo=t(*D.LECCIONES[1][:2]), lema=t("Move, stretch, and flip the graphs of the parent functions, and read them from the equation.", "Desplazar, estirar y voltear las gráficas de las funciones madre, y leerlas en la ecuación."),
                objetivos=[t("<strong>Recognize</strong> the parent functions.", "<strong>Reconocer</strong> las funciones madre."), t("<strong>Describe</strong> shifts, stretches, and reflections from the equation.", "<strong>Describir</strong> desplazamientos, estiramientos y reflexiones a partir de la ecuación."), t("<strong>Use</strong> the vertex form of a quadratic.", "<strong>Usar</strong> la forma de vértice de una cuadrática.")],
                secciones=[("s-madres", t("The parent functions", "Las funciones madre"), s1), ("s-desplazar", t("Shifts: up, down, left, and right", "Desplazamientos: arriba, abajo, izquierda y derecha"), s2), ("s-estirar", t("Stretches and reflections", "Estiramientos y reflexiones"), s3), ("s-vertice", t("Vertex form", "La forma de vértice"), s4)],
                js=js, quiz=quiz, lista=lista, glos=glos)


# =================================================================== 3 · Polinómicas y racionales
def l3():
    s1 = (f'<p>{t("The <strong>degree</strong> of a polynomial is its highest exponent, and the <strong>leading coefficient</strong> is the number in front of that term. Together they tell you how the graph ends on the left and on the right (its <strong>end behavior</strong>).", "El <strong>grado</strong> de un polinomio es su mayor exponente, y el <strong>coeficiente principal</strong> es el número que acompaña a ese término. Juntos dicen cómo termina la gráfica a la izquierda y a la derecha (su <strong>comportamiento en los extremos</strong>).")}</p>'
          + tabla(t("End behavior", "Comportamiento en los extremos"), [t("Degree", "Grado"), t("Leading coefficient +", "Coeficiente principal +"), t("Leading coefficient −", "Coeficiente principal −")],
                  [[t("even (like x²)", "par (como x²)"), t("up on both sides ↖ ↗", "sube por los dos lados ↖ ↗"), t("down on both sides ↙ ↘", "baja por los dos lados ↙ ↘")],
                   [t("odd (like x³)", "impar (como x³)"), t("down on the left, up on the right ↙ ↗", "baja a la izquierda, sube a la derecha ↙ ↗"), t("up on the left, down on the right ↖ ↘", "sube a la izquierda, baja a la derecha ↖ ↘")]]))
    s2 = (f'<p>{t("If (x − a) is a factor, then x = a is a <strong>zero</strong>: the graph crosses or touches the x-axis there. If the factor appears twice, (x − a)², the zero has <strong>multiplicity 2</strong> and the graph only touches the axis and turns back.", "Si (x − a) es un factor, entonces x = a es un <strong>cero</strong>: la gráfica cruza o toca el eje x ahí. Si el factor aparece dos veces, (x − a)², el cero tiene <strong>multiplicidad 2</strong> y la gráfica solo toca el eje y se devuelve.")}</p>'
          + ejemplo(t("Example 1 · f(x) = (x + 2)(x − 1)(x − 3)", "Ejemplo 1 · f(x) = (x + 2)(x − 1)(x − 3)"),
                    [("1", t("Zeros:", "Ceros:"), "x = −2, x = 1, x = 3."), ("2", t("Degree and leading coefficient:", "Grado y coeficiente principal:"), t("multiplying the x’s gives x³: degree 3 (odd), leading coefficient 1 (+). Down on the left, up on the right.", "al multiplicar las x se obtiene x³: grado 3 (impar), coeficiente principal 1 (+). Baja a la izquierda y sube a la derecha.")),
                     ("3", t("y-intercept:", "Corte con el eje y:"), "f(0) = (2)(−1)(−3) = 6.")])
          + plano([(lambda x: (x + 2) * (x - 1) * (x - 3), AZUL, "")], -4, 5, -12, 12, t("Graph of f of x equals x plus 2 times x minus 1 times x minus 3. It comes from below on the left, crosses the x-axis at negative 2, rises to cross the y-axis at 6, comes down to cross at 1, dips, and crosses again at 3 going up.", "Gráfica de f de x igual a x más 2 por x menos 1 por x menos 3. Viene de abajo por la izquierda, cruza el eje x en menos 2, sube y corta el eje y en 6, baja y cruza en 1, y vuelve a cruzar en 3 subiendo."),
                  paso=2, ey=0.4, ancho=380, puntos=[(-2, 0, ROJO), (1, 0, ROJO), (3, 0, ROJO), (0, 6, VERDE)])
          + caja("tip", t("The remainder theorem", "El teorema del residuo"), f'<p>{t("When you divide a polynomial f(x) by (x − a), the remainder is f(a). So if f(a) = 0, then (x − a) is a factor. Example: f(x) = x³ − 7x + 6 and f(1) = 1 − 7 + 6 = 0, so (x − 1) is a factor.", "Al dividir un polinomio f(x) entre (x − a), el residuo es f(a). Así que si f(a) = 0, (x − a) es un factor. Ejemplo: f(x) = x³ − 7x + 6 y f(1) = 1 − 7 + 6 = 0, así que (x − 1) es un factor.")}</p>')
          + practica("p1", t("Practice: zeros and end behavior", "Práctica: ceros y comportamiento en los extremos")))
    s3 = (f'<p>{t("A <strong>rational function</strong> is a fraction of polynomials, like f(x) = (x + 1)/(x − 2). Three things describe its graph:", "Una <strong>función racional</strong> es una fracción de polinomios, como f(x) = (x + 1)/(x − 2). Tres cosas describen su gráfica:")}</p>'
          + f'<ul><li>{t("<strong>Vertical asymptote:</strong> where the denominator is 0 (after canceling common factors). The graph shoots up or down there.", "<strong>Asíntota vertical:</strong> donde el denominador vale 0 (después de cancelar los factores comunes). Ahí la gráfica se dispara hacia arriba o hacia abajo.")}</li>'
          f'<li>{t("<strong>Hole:</strong> a factor that cancels leaves a single missing point, not an asymptote.", "<strong>Hueco:</strong> un factor que se cancela deja un solo punto vacío, no una asíntota.")}</li>'
          f'<li>{t("<strong>Horizontal asymptote:</strong> compare degrees. Top smaller → y = 0. Same degree → y = (leading coefficient on top)/(leading coefficient on the bottom). Top bigger → no horizontal asymptote.", "<strong>Asíntota horizontal:</strong> compare los grados. Arriba menor → y = 0. Mismo grado → y = (coeficiente principal de arriba)/(coeficiente principal de abajo). Arriba mayor → no hay asíntota horizontal.")}</li></ul>'
          + ejemplo(t("Example 2 · f(x) = (x + 1)/(x − 2)", "Ejemplo 2 · f(x) = (x + 1)/(x − 2)"),
                    [("1", t("Vertical:", "Vertical:"), "x − 2 = 0 → x = 2."), ("2", t("Horizontal:", "Horizontal:"), t("same degree (1 and 1): y = 1/1 = 1.", "mismo grado (1 y 1): y = 1/1 = 1.")),
                     ("3", t("Zero:", "Cero:"), t("the top is 0 at x = −1.", "el numerador vale 0 en x = −1."))])
          + plano([(lambda x: (x + 1) / (x - 2), AZUL, "")], -6, 8, -6, 7, t("Graph of x plus 1 over x minus 2, with a dashed vertical asymptote at x equals 2 and a dashed horizontal asymptote at y equals 1. The graph has two branches that approach these lines.", "Gráfica de x más 1 entre x menos 2, con una asíntota vertical punteada en x igual a 2 y una horizontal punteada en y igual a 1. La gráfica tiene dos ramas que se acercan a esas rectas."),
                  paso=2, asintotas=[2], asint_h=[1], puntos=[(-1, 0, ROJO)], rotulos=[(4.3, 3.4, "f(x)", AZUL), (2.25, 6.3, "x = 2", "#616161"), (-5.8, 1.45, "y = 1", "#616161")])
          + practica("p2", t("Practice: asymptotes", "Práctica: asíntotas")))
    js = r'''
creaPracticaOM("p1", function(){
  if (Math.random() < .5){ var c = elige([-4, -3, -2, 2, 3, 4, 5]), n = elige([2, 3, 4, 5]), par = n % 2 === 0;
    var ops = [T("up on both sides", "sube por los dos lados"), T("down on both sides", "baja por los dos lados"), T("down on the left, up on the right", "baja a la izquierda, sube a la derecha"), T("up on the left, down on the right", "sube a la izquierda, baja a la derecha")];
    var k = par ? (c > 0 ? 0 : 1) : (c > 0 ? 2 : 3);
    return {enun: T("How does the graph of ", "¿Cómo termina la gráfica de ") + "f(x) = " + neg(c) + "x" + supC(n) + " + 2x − 1" + T(" end?", "?"), correcta: "ok", opciones: opcC([ops[k]].concat(ops.filter(function(o, i){ return i !== k; }))),
      pista: T("Look only at the leading term: is the degree even or odd, and is the coefficient positive or negative?", "Mire solo el término principal: ¿el grado es par o impar, y el coeficiente es positivo o negativo?"),
      bien: T("Degree " + n + " (" + (par ? "even" : "odd") + ") and coefficient " + neg(c) + ": ", "Grado " + n + " (" + (par ? "par" : "impar") + ") y coeficiente " + neg(c) + ": ") + ops[k] + "."}; }
  var a = aleatorio(-5, -1), b = aleatorio(1, 6);
  return {enun: T("What are the zeros of ", "¿Cuáles son los ceros de ") + "f(x) = (x" + sgC(-a) + ")(x" + sgC(-b) + ")" + "?", correcta: "ok",
    opciones: opcC(["x = " + neg(a) + T(" and ", " y ") + "x = " + b, "x = " + neg(-a) + T(" and ", " y ") + "x = " + neg(-b), "x = " + neg(a * b), "x = " + neg(-a) + T(" and ", " y ") + "x = " + b]),
    pista: T("A product is 0 when one of its factors is 0. Set each factor equal to 0.", "Un producto vale 0 cuando uno de sus factores vale 0. Iguale cada factor a 0."),
    bien: "x" + sgC(-a) + " = 0 → x = " + neg(a) + "; x" + sgC(-b) + " = 0 → x = " + b + "."}; });
creaPracticaOM("p2", function(){ var h = aleatorio(-5, 5), a = elige([1, 2, 3]), c = elige([1, 2, 4]), tipo = aleatorio(0, 1);
  while (!h) h = aleatorio(-5, 5);
  if (tipo === 0) return {enun: T("Where is the vertical asymptote of ", "¿Dónde está la asíntota vertical de ") + "f(x) = 5/(x" + sgC(-h) + ")?", correcta: "ok",
      opciones: opcC(["x = " + neg(h), "x = " + neg(-h), "y = " + neg(h), "x = 5"]), pista: T("Set the denominator equal to 0.", "Iguale el denominador a 0."), bien: "x" + sgC(-h) + " = 0 → x = " + neg(h) + "."};
  var ha = frC(a, c);
  return {enun: T("What is the horizontal asymptote of ", "¿Cuál es la asíntota horizontal de ") + "f(x) = " + (a === 1 ? "" : a) + "x/(" + (c === 1 ? "" : c) + "x" + sgC(-h) + ")?", correcta: "ok",
    opciones: opcC(["y = " + ha, "y = 0", "x = " + neg(h), "y = " + frC(c, a)]),
    pista: T("The top and the bottom have the same degree. Divide the leading coefficients.", "Arriba y abajo tienen el mismo grado. Divida los coeficientes principales."), bien: T("Same degree: y = " + a + "/" + c + " = " + ha + ".", "Mismo grado: y = " + a + "/" + c + " = " + ha + ".")}; });
'''
    quiz = [
        (t("The degree of 4x³ − x⁵ + 2 is:", "El grado de 4x³ − x⁵ + 2 es:"), [("a", "3"), ("b", "4"), ("c", "5"), ("d", "2")], "c", {"a": t("Look for the highest exponent, not the first.", "Busque el mayor exponente, no el primero."), "b": t("4 is a coefficient.", "4 es un coeficiente."), "d": t("2 is the constant.", "2 es la constante.")}, t("The highest exponent is 5.", "El mayor exponente es 5.")),
        (t("f(x) = −2x⁴ + x. As x goes far to the right, f(x):", "f(x) = −2x⁴ + x. Cuando x va muy a la derecha, f(x):"), [("a", t("goes up", "sube")), ("b", t("goes down", "baja")), ("c", t("approaches 0", "se acerca a 0")), ("d", t("approaches −2", "se acerca a −2"))], "b", {"a": t("The leading coefficient is negative.", "El coeficiente principal es negativo."), "c": t("Polynomials do not level off.", "Los polinomios no se estabilizan."), "d": t("Polynomials do not level off.", "Los polinomios no se estabilizan.")}, t("Even degree with a negative coefficient: down on both sides.", "Grado par con coeficiente negativo: baja por los dos lados.")),
        (t("A zero of f(x) = (x − 4)(x + 7) is:", "Un cero de f(x) = (x − 4)(x + 7) es:"), [("a", "−4"), ("b", "7"), ("c", "4"), ("d", "28")], "c", {"a": t("x − 4 = 0 gives x = 4.", "x − 4 = 0 da x = 4."), "b": t("x + 7 = 0 gives x = −7.", "x + 7 = 0 da x = −7."), "d": t("Do not multiply the numbers.", "No multiplique los números.")}, t("x − 4 = 0 → x = 4 (the other zero is −7).", "x − 4 = 0 → x = 4 (el otro cero es −7).")),
        (t("f(x) = x³ − 2x² − 5x + 6. Since f(1) = 0, which is a factor?", "f(x) = x³ − 2x² − 5x + 6. Como f(1) = 0, ¿cuál es un factor?"), [("a", "x + 1"), ("b", "x − 6"), ("c", "x − 1"), ("d", "x")], "c", {"a": t("f(a) = 0 means (x − a) is a factor.", "f(a) = 0 significa que (x − a) es un factor."), "b": t("Check f(6): it is not 0.", "Compruebe f(6): no vale 0."), "d": t("f(0) = 6, not 0.", "f(0) = 6, no 0.")}, t("By the remainder theorem, f(1) = 0 → (x − 1) is a factor.", "Por el teorema del residuo, f(1) = 0 → (x − 1) es un factor.")),
        (t("The vertical asymptote of f(x) = 3/(x + 6) is:", "La asíntota vertical de f(x) = 3/(x + 6) es:"), [("a", "x = 6"), ("b", "x = −6"), ("c", "y = 3"), ("d", "y = 0")], "b", {"a": t("x + 6 = 0 → x = −6.", "x + 6 = 0 → x = −6."), "c": t("Vertical asymptotes are lines x = …", "Las asíntotas verticales son rectas x = …"), "d": t("y = 0 is the horizontal one.", "y = 0 es la horizontal.")}, "x + 6 = 0 → x = −6."),
        (t("The horizontal asymptote of f(x) = (6x + 1)/(2x − 5) is:", "La asíntota horizontal de f(x) = (6x + 1)/(2x − 5) es:"), [("a", "y = 3"), ("b", "y = 0"), ("c", "y = −1/5"), ("d", "x = 5/2")], "a", {"b": t("y = 0 is only when the top has a lower degree.", "y = 0 es solo cuando arriba el grado es menor."), "c": t("Use the leading coefficients, not the constants.", "Use los coeficientes principales, no las constantes."), "d": t("That is the vertical asymptote.", "Esa es la asíntota vertical.")}, t("Same degree: y = 6/2 = 3.", "Mismo grado: y = 6/2 = 3."))]
    lista = [(t("End behavior", "Extremos"), t("I read it from the leading term.", "Lo leo en el término principal."), t("I get one side right.", "Acierto un lado."), t("I do not know how.", "No sé hacerlo.")),
             (t("Zeros and factors", "Ceros y factores"), t("I go from factors to zeros and back.", "Paso de factores a ceros y al revés."), t("I mix up the signs.", "Confundo los signos."), t("I do not connect them.", "No los relaciono.")),
             (t("Asymptotes", "Asíntotas"), t("I find vertical and horizontal ones.", "Hallo las verticales y las horizontales."), t("I find only the vertical one.", "Hallo solo la vertical."), t("I do not find them.", "No las hallo."))]
    glos = [(t("degree", "grado"), t("The highest exponent of a polynomial.", "El mayor exponente de un polinomio.")), (t("zero", "cero"), t("An x where f(x) = 0.", "Una x donde f(x) = 0.")),
            (t("multiplicity", "multiplicidad"), t("How many times a factor repeats.", "Cuántas veces se repite un factor.")), (t("asymptote", "asíntota"), t("A line the graph approaches but does not reach.", "Una recta a la que la gráfica se acerca sin alcanzarla."))]
    return dict(titulo=t(*D.LECCIONES[2][:2]), lema=t("Read the shape of polynomial and rational graphs from their equations.", "Leer la forma de las gráficas polinómicas y racionales a partir de sus ecuaciones."),
                objetivos=[t("<strong>Predict</strong> the end behavior of a polynomial.", "<strong>Predecir</strong> el comportamiento de un polinomio en los extremos."), t("<strong>Relate</strong> zeros and factors, and use the remainder theorem.", "<strong>Relacionar</strong> ceros y factores, y usar el teorema del residuo."), t("<strong>Find</strong> the asymptotes of a rational function.", "<strong>Hallar</strong> las asíntotas de una función racional.")],
                secciones=[("s-grado", t("Degree and end behavior", "Grado y comportamiento en los extremos"), s1), ("s-ceros", t("Zeros, factors, and multiplicity", "Ceros, factores y multiplicidad"), s2), ("s-racionales", t("Rational functions and asymptotes", "Funciones racionales y asíntotas"), s3)],
                js=js, quiz=quiz, lista=lista, glos=glos)


# =================================================================== 4 · Exponenciales y logaritmos
def l4():
    s1 = (f'<p>{t("A <strong>rational exponent</strong> joins a power and a root. The bottom number (the denominator) is the root; the top number is the power:", "Un <strong>exponente racional</strong> une una potencia y una raíz. El número de abajo (el denominador) es la raíz; el de arriba es la potencia:")}</p>'
          + formula("a<sup>m/n</sup> = (ⁿ√a)<sup>m</sup>")
          + ejemplo(t("Examples", "Ejemplos"), [("1", "8<sup>2/3</sup>:", t("the cube root of 8 is 2, and 2² = 4.", "la raíz cúbica de 8 es 2, y 2² = 4.")), ("2", "16<sup>1/2</sup>:", "√16 = 4."),
                                                ("3", "16<sup>−1/2</sup>:", t("a negative exponent means “one over”: 1/16<sup>1/2</sup> = 1/4.", "un exponente negativo significa «uno entre»: 1/16<sup>1/2</sup> = 1/4."))])
          + caja("tip", t("Tip", "Consejo"), f'<p>{t("Take the root first: the numbers stay small. 27<sup>2/3</sup> = (∛27)² = 3² = 9 is easier than ∛(27²) = ∛729.", "Saque primero la raíz: los números se quedan pequeños. 27<sup>2/3</sup> = (∛27)² = 3² = 9 es más fácil que ∛(27²) = ∛729.")}</p>')
          + practica("p1", t("Practice: rational exponents", "Práctica: exponentes racionales")))
    s2 = (f'<p>{t("In an <strong>exponential function</strong> f(x) = a · bˣ, the variable is in the exponent. If b &gt; 1 it grows; if 0 &lt; b &lt; 1 it decays (Level 4, Lesson 8.2). College courses also use the number <strong>e ≈ 2.718</strong>, which appears in continuous growth:", "En una <strong>función exponencial</strong> f(x) = a · bˣ, la variable está en el exponente. Si b &gt; 1 crece; si 0 &lt; b &lt; 1 decae (Nivel 4, Lección 8.2). En el college también se usa el número <strong>e ≈ 2.718</strong>, que aparece en el crecimiento continuo:")}</p>'
          + formula("A = P · e<sup>rt</sup>")
          + f'<p>{t("Example: $1,000 at 5% compounded continuously for 10 years: A = 1000 · e<sup>0.05 · 10</sup> = 1000 · e<sup>0.5</sup> ≈ $1,648.72.", "Ejemplo: $1,000 al 5% con interés continuo durante 10 años: A = 1000 · e<sup>0.05 · 10</sup> = 1000 · e<sup>0.5</sup> ≈ $1,648.72.")}</p>'
          + plano([(lambda x: 2 ** x, AZUL, ""), (lambda x: math.log2(x) if x > 0 else None, VERDE, ""), (lambda x: x, "#9e9e9e", "")], -4, 6, -4, 6,
                  t("Graphs of y equals 2 to the x, which passes through 0, 1, and y equals log base 2 of x, which passes through 1, 0. They are mirror images across the line y equals x.", "Gráficas de y igual a 2 a la x, que pasa por 0, 1, y de y igual a logaritmo en base 2 de x, que pasa por 1, 0. Son simétricas respecto de la recta y igual a x."),
                  puntos=[(0, 1, AZUL), (1, 0, VERDE)], rotulos=[(-3.6, 1.4, "y = 2ˣ", AZUL), (3.6, 1.2, "y = log₂ x", VERDE)]))
    s3 = (f'<p>{t("A <strong>logarithm</strong> answers the question “what exponent?”: log<sub>b</sub> x = y means b<sup>y</sup> = x. So log₂ 8 = 3 because 2³ = 8. The logarithm is the inverse of the exponential function.", "Un <strong>logaritmo</strong> responde a la pregunta «¿qué exponente?»: log<sub>b</sub> x = y significa b<sup>y</sup> = x. Así, log₂ 8 = 3 porque 2³ = 8. El logaritmo es la inversa de la función exponencial.")}</p>'
          + f'<p>{t("Two logarithms have their own keys on the calculator: <strong>log</strong> (base 10) and <strong>ln</strong> (base e).", "Dos logaritmos tienen su propia tecla en la calculadora: <strong>log</strong> (base 10) y <strong>ln</strong> (base e).")}</p>'
          + tabla(t("Properties of logarithms", "Propiedades de los logaritmos"), [t("Property", "Propiedad"), t("Rule", "Regla"), t("Example", "Ejemplo")],
                  [[t("product", "producto"), "log(MN) = log M + log N", "log₂ 32 = log₂ 4 + log₂ 8 = 2 + 3"], [t("quotient", "cociente"), "log(M/N) = log M − log N", "log 50 − log 5 = log 10 = 1"],
                   [t("power", "potencia"), "log(Mᵖ) = p · log M", "log₃ 9⁴ = 4 · log₃ 9 = 8"], [t("change of base", "cambio de base"), "log<sub>b</sub> x = ln x / ln b", "log₂ 10 = ln 10 / ln 2 ≈ 3.32"]]))
    s4 = (ejemplo(t("Example 1 · Same base: 3ˣ⁺¹ = 81", "Ejemplo 1 · Misma base: 3ˣ⁺¹ = 81"), [("1", t("Write 81 as a power of 3:", "Escriba 81 como potencia de 3:"), "81 = 3⁴."), ("2", t("Equal bases, equal exponents:", "Bases iguales, exponentes iguales:"), "x + 1 = 4 → x = 3.")])
          + ejemplo(t("Example 2 · Take logarithms: 5ˣ = 20", "Ejemplo 2 · Tome logaritmos: 5ˣ = 20"), [("1", t("Logarithm of both sides:", "Logaritmo de los dos lados:"), "ln 5ˣ = ln 20 → x · ln 5 = ln 20."), ("2", t("Solve:", "Despeje:"), "x = ln 20 / ln 5 ≈ 2.996 / 1.609 ≈ 1.86.")])
          + ejemplo(t("Example 3 · A logarithmic equation: log₂(x − 1) = 3", "Ejemplo 3 · Una ecuación logarítmica: log₂(x − 1) = 3"), [("1", t("Exponential form:", "Forma exponencial:"), "x − 1 = 2³ = 8 → x = 9."), ("✓", t("Check:", "Compruebe:"), t("x − 1 = 8 is positive, so log₂ 8 = 3 exists.", "x − 1 = 8 es positivo, así que log₂ 8 = 3 existe."))])
          + caja("ojo", t("Watch out", "Atención"), f'<p>{t("You can take the logarithm only of a positive number. Always check that your answers keep the inside of every log positive.", "Solo se puede sacar el logaritmo de un número positivo. Compruebe siempre que sus respuestas dejen positivo lo de adentro de cada logaritmo.")}</p>')
          + practica("p2", t("Practice: logarithms and equations", "Práctica: logaritmos y ecuaciones")))
    js = r'''
creaPracticaOM("p1", function(){ var c = elige([[8, 3], [27, 3], [64, 3], [16, 4], [81, 4], [25, 2], [36, 2], [32, 5]]), base = Math.round(Math.pow(c[0], 1 / c[1])), m = elige([1, 2, 3]), negt = Math.random() < .3;
  while (m === c[1]) m = elige([1, 2]);
  var val = Math.pow(base, m), ok = negt ? "1/" + val : String(val);
  return {enun: T("Evaluate: ", "Calcule: ") + c[0] + "<sup>" + (negt ? "−" : "") + m + "/" + c[1] + "</sup>", correcta: "ok",
    opciones: opcC([ok, negt ? "−" + val : "1/" + val, String(c[0] * m / c[1] % 1 ? Math.round(c[0] * m / c[1] * 10) / 10 : c[0] * m / c[1]), String(Math.pow(base, m + 1))]),
    pista: T("The denominator " + c[1] + " is the root: first find the " + (c[1] === 2 ? "square" : c[1] === 3 ? "cube" : c[1] + "th") + " root of " + c[0] + ". " + (negt ? "A negative exponent means one over." : ""), "El denominador " + c[1] + " es la raíz: primero halle la raíz " + (c[1] === 2 ? "cuadrada" : c[1] === 3 ? "cúbica" : "de índice " + c[1]) + " de " + c[0] + ". " + (negt ? "Un exponente negativo significa «uno entre»." : "")),
    bien: T("The root gives " + base + "; ", "La raíz da " + base + "; ") + base + supC(m) + " = " + val + (negt ? T("; with the minus sign, 1/" + val + ".", "; con el signo menos, 1/" + val + ".") : ".")}; });
creaPracticaOM("p2", function(){ var k = aleatorio(0, 2);
  if (k === 0){ var b = elige([2, 3, 4, 5, 10]), n = b === 10 ? aleatorio(1, 4) : aleatorio(2, 4), x = Math.pow(b, n);
    return {enun: T("Evaluate: ", "Calcule: ") + "log<sub>" + b + "</sub> " + x.toLocaleString("en-US"), correcta: "ok", opciones: opcC([String(n), String(x / b), String(n + 1), String(b * n), String(n - 1)]),
      pista: T("Ask: " + b + " to what power gives " + x.toLocaleString("en-US") + "?", "Pregúntese: ¿" + b + " elevado a qué da " + x.toLocaleString("en-US") + "?"), bien: b + supC(n) + " = " + x.toLocaleString("en-US") + T(", so the logarithm is ", ", así que el logaritmo es ") + n + "."}; }
  if (k === 1){ var b2 = elige([2, 3]), n2 = aleatorio(2, 5), s = aleatorio(-2, 2);
    return {enun: T("Solve: ", "Resuelva: ") + b2 + "<sup>x" + (s ? sgC(s) : "") + "</sup> = " + Math.pow(b2, n2), correcta: "ok", opciones: opcC(["x = " + neg(n2 - s), "x = " + neg(n2 + s), "x = " + neg(n2), "x = " + neg(Math.pow(b2, n2) - s), "x = " + neg(n2 - s + 1), "x = " + neg(n2 - s - 1)]),
      pista: T("Write " + Math.pow(b2, n2) + " as a power of " + b2 + ", then set the exponents equal.", "Escriba " + Math.pow(b2, n2) + " como potencia de " + b2 + " y después iguale los exponentes."), bien: Math.pow(b2, n2) + " = " + b2 + supC(n2) + " → x" + (s ? sgC(s) : "") + " = " + n2 + " → x = " + neg(n2 - s) + "."}; }
  var b3 = elige([2, 3, 5]), n3 = aleatorio(2, 3), a = elige([-4, -3, -2, -1, 1, 2, 3, 4, 5, 6]);
  return {enun: T("Solve: ", "Resuelva: ") + "log<sub>" + b3 + "</sub>(x" + sgC(a) + ") = " + n3, correcta: "ok", opciones: opcC(["x = " + neg(Math.pow(b3, n3) - a), "x = " + neg(b3 * n3 - a), "x = " + neg(Math.pow(n3, b3) - a), "x = " + neg(Math.pow(b3, n3) + a), "x = " + neg(Math.pow(b3, n3))]),
    pista: T("Change to exponential form: x" + sgC(a) + " = " + b3 + supC(n3) + ".", "Pase a la forma exponencial: x" + sgC(a) + " = " + b3 + supC(n3) + "."), bien: "x" + sgC(a) + " = " + Math.pow(b3, n3) + " → x = " + neg(Math.pow(b3, n3) - a) + "."}; });
'''
    quiz = [
        (t("9<sup>3/2</sup> equals:", "9<sup>3/2</sup> es igual a:"), [("a", "27"), ("b", "13.5"), ("c", "81"), ("d", "6")], "a", {"b": t("The exponent is not a multiplier.", "El exponente no es un multiplicador."), "c": t("√9 = 3, then cube it.", "√9 = 3; después elévelo al cubo."), "d": t("Take the root, then the power 3.", "Saque la raíz y después la potencia 3.")}, "√9 = 3; 3³ = 27."),
        (t("log₅ 125 equals:", "log₅ 125 es igual a:"), [("a", "25"), ("b", "3"), ("c", "5"), ("d", "1/3")], "b", {"a": t("125 ÷ 5 is not the logarithm.", "125 ÷ 5 no es el logaritmo."), "c": t("5 is the base.", "5 es la base."), "d": t("5 to what power is 125?", "¿5 elevado a qué da 125?")}, "5³ = 125."),
        (t("log 1,000 (base 10) equals:", "log 1,000 (base 10) es igual a:"), [("a", "3"), ("b", "100"), ("c", "10"), ("d", "4")], "a", {"b": t("10 to what power gives 1,000?", "¿10 elevado a qué da 1,000?"), "c": t("10 is the base.", "10 es la base."), "d": t("Count the zeros of 1,000.", "Cuente los ceros de 1,000.")}, "10³ = 1,000."),
        (t("Which is equal to log 2 + log 5?", "¿Qué es igual a log 2 + log 5?"), [("a", "log 7"), ("b", "log 10, which is 1"), ("c", "log 2.5"), ("d", "2 log 5")], "b", {"a": t("The product rule turns a sum of logs into the log of a product.", "La regla del producto convierte una suma de logaritmos en el logaritmo de un producto."), "c": t("That would be a difference.", "Eso sería una resta."), "d": t("That is the power rule.", "Esa es la regla de la potencia.")}, "log 2 + log 5 = log 10 = 1."),
        (t("Solve: 2ˣ = 32", "Resuelva: 2ˣ = 32"), [("a", "16"), ("b", "6"), ("c", "5"), ("d", "4")], "c", {"a": t("32 ÷ 2 is not the answer.", "32 ÷ 2 no es la respuesta."), "b": t("2⁶ = 64.", "2⁶ = 64."), "d": t("2⁴ = 16.", "2⁴ = 16.")}, "2⁵ = 32, x = 5."),
        (t("Solve: log₃(x + 2) = 2", "Resuelva: log₃(x + 2) = 2"), [("a", "x = 4"), ("b", "x = 7"), ("c", "x = 9"), ("d", "x = 6")], "b", {"a": t("3 · 2 is not 3².", "3 · 2 no es 3²."), "c": t("You still have to subtract 2.", "Todavía hay que restar 2."), "d": t("x + 2 = 3² = 9.", "x + 2 = 3² = 9.")}, "x + 2 = 3² = 9 → x = 7.")]
    lista = [(t("Rational exponents", "Exponentes racionales"), t("I take the root and the power.", "Saco la raíz y la potencia."), t("I mix up which is which.", "Confundo cuál es cuál."), t("I multiply by the exponent.", "Multiplico por el exponente.")),
             (t("Logarithms", "Logaritmos"), t("I evaluate them and use their properties.", "Los evalúo y uso sus propiedades."), t("I evaluate simple ones.", "Evalúo los sencillos."), t("I do not know what they mean.", "No sé qué significan.")),
             (t("Equations", "Ecuaciones"), t("I solve exponential and log equations and check them.", "Resuelvo ecuaciones exponenciales y logarítmicas y las compruebo."), t("I solve the same-base ones.", "Resuelvo las de misma base."), t("I do not know where to start.", "No sé por dónde empezar."))]
    glos = [(t("rational exponent", "exponente racional"), "a<sup>m/n</sup> = (ⁿ√a)<sup>m</sup>"), (t("logarithm", "logaritmo"), t("The exponent: log<sub>b</sub> x = y means b<sup>y</sup> = x.", "El exponente: log<sub>b</sub> x = y significa b<sup>y</sup> = x.")),
            ("e", t("A number near 2.718 used for continuous growth.", "Un número cercano a 2.718 que se usa en el crecimiento continuo.")), ("ln", t("The natural logarithm, base e.", "El logaritmo natural, en base e."))]
    return dict(titulo=t(*D.LECCIONES[3][:2]), lema=t("Use rational exponents, logarithms and their properties, and solve exponential and logarithmic equations.", "Usar los exponentes racionales, los logaritmos y sus propiedades, y resolver ecuaciones exponenciales y logarítmicas."),
                objetivos=[t("<strong>Evaluate</strong> rational exponents.", "<strong>Calcular</strong> exponentes racionales."), t("<strong>Use</strong> logarithms and their properties.", "<strong>Usar</strong> los logaritmos y sus propiedades."), t("<strong>Solve</strong> exponential and logarithmic equations.", "<strong>Resolver</strong> ecuaciones exponenciales y logarítmicas.")],
                secciones=[("s-racionales", t("Rational exponents and radicals", "Exponentes racionales y radicales"), s1), ("s-exponencial", t("Exponential functions and the number e", "Funciones exponenciales y el número e"), s2), ("s-logaritmos", t("Logarithms and their properties", "Los logaritmos y sus propiedades"), s3), ("s-ecuaciones", t("Solving exponential and logarithmic equations", "Ecuaciones exponenciales y logarítmicas"), s4)],
                js=js, quiz=quiz, lista=lista, glos=glos)


# =================================================================== figuras de trigonometría
def triangulo(aria, a="a", b="b", c="c", ang="θ"):
    return (f'<svg viewBox="0 0 390 220" role="img" aria-label="{aria}" style="width:100%;max-width:390px;height:auto;display:block;margin:12px auto;">'
            '<polygon points="30,190 290,190 290,40" fill="#e3f2fd" stroke="#0d47a1" stroke-width="3"/>'
            '<rect x="274" y="174" width="16" height="16" fill="none" stroke="#0d47a1" stroke-width="2"/>'
            '<path d="M 78 190 A 48 48 0 0 0 73 167" fill="none" stroke="#c62828" stroke-width="2.5"/>'
            f'<text x="86" y="182" font-size="17" font-weight="700" fill="#c62828">{ang}</text>'
            f'<text x="160" y="212" font-size="15" text-anchor="middle" fill="#1a2330">{b}</text>'
            f'<text x="300" y="120" font-size="15" fill="#1a2330">{a}</text>'
            f'<text x="140" y="105" font-size="15" text-anchor="middle" fill="#1a2330" transform="rotate(-30 140 105)">{c}</text></svg>')


def circulo(aria):
    s = ['<circle cx="190" cy="190" r="150" fill="none" stroke="#0d47a1" stroke-width="2.5"/>', '<line x1="25" y1="190" x2="355" y2="190" stroke="#10174f" stroke-width="1.5"/>', '<line x1="190" y1="25" x2="190" y2="355" stroke="#10174f" stroke-width="1.5"/>']
    pts = [(0, "(1, 0)"), (30, "(√3/2, 1/2)"), (45, "(√2/2, √2/2)"), (60, "(1/2, √3/2)"), (90, "(0, 1)"), (120, "(−1/2, √3/2)"), (135, "(−√2/2, √2/2)"), (150, "(−√3/2, 1/2)"), (180, "(−1, 0)"), (210, "(−√3/2, −1/2)"), (225, "(−√2/2, −√2/2)"), (240, "(−1/2, −√3/2)"), (270, "(0, −1)"), (300, "(1/2, −√3/2)"), (315, "(√2/2, −√2/2)"), (330, "(√3/2, −1/2)")]
    for d, lab in pts:
        r = math.radians(d); x, y = 190 + 150 * math.cos(r), 190 - 150 * math.sin(r)
        tx, ty = 190 + 178 * math.cos(r), 190 - 178 * math.sin(r)
        anc = "start" if math.cos(r) > 0.3 else "end" if math.cos(r) < -0.3 else "middle"
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="#c62828"/><text x="{tx:.1f}" y="{ty + 4:.1f}" font-size="11" text-anchor="{anc}" fill="#1a2330">{d}° {lab}</text>')
    for q, (x, y) in zip(["II", "I", "III", "IV"], [(120, 120), (250, 120), (120, 270), (250, 270)]):
        s.append(f'<text x="{x}" y="{y}" font-size="15" font-weight="700" fill="#90a4ae">{q}</text>')
    return f'<svg viewBox="-70 0 520 380" role="img" aria-label="{aria}" style="width:100%;max-width:560px;height:auto;display:block;margin:12px auto;">{"".join(s)}</svg>'


# =================================================================== 5 · Ángulos y triángulo rectángulo
def l5():
    s1 = (f'<p>{t("An angle in <strong>standard position</strong> starts on the positive x-axis and turns counterclockwise (positive) or clockwise (negative). Besides degrees, college math uses <strong>radians</strong>: one full turn is 360°, which is 2π radians.", "Un ángulo en <strong>posición normal</strong> empieza en la parte positiva del eje x y gira en sentido contrario a las agujas del reloj (positivo) o en el mismo sentido (negativo). Además de los grados, en el college se usan los <strong>radianes</strong>: una vuelta completa es 360°, que son 2π radianes.")}</p>'
          + formula("180° = π rad") +
          f'<p>{t("To change degrees to radians, multiply by π/180. To change radians to degrees, multiply by 180/π.", "Para pasar de grados a radianes, multiplique por π/180. Para pasar de radianes a grados, multiplique por 180/π.")}</p>'
          + ejemplo(t("Examples", "Ejemplos"), [("1", "60°:", "60 · π/180 = π/3 rad."), ("2", "3π/4:", "3π/4 · 180/π = 135°."), ("3", t("Coterminal angles:", "Ángulos coterminales:"), t("adding or subtracting 360° gives the same position: 30°, 390°, and −330° end in the same place.", "sumar o restar 360° da la misma posición: 30°, 390° y −330° terminan en el mismo lugar."))])
          + practica("p1", t("Practice: degrees and radians", "Práctica: grados y radianes")))
    s2 = (f'<p>{t("In a right triangle, each acute angle θ has an <strong>opposite</strong> side, an <strong>adjacent</strong> side, and the <strong>hypotenuse</strong> (the longest side, across from the right angle). The three trigonometric ratios compare them:", "En un triángulo rectángulo, cada ángulo agudo θ tiene un cateto <strong>opuesto</strong>, un cateto <strong>adyacente</strong> y la <strong>hipotenusa</strong> (el lado más largo, frente al ángulo recto). Las tres razones trigonométricas los comparan:")}</p>'
          + triangulo(t("A right triangle with the right angle at the lower right. Angle theta is at the lower left. The side opposite theta is the vertical side, the adjacent side is the bottom, and the hypotenuse is the slanted side.", "Un triángulo rectángulo con el ángulo recto abajo a la derecha. El ángulo theta está abajo a la izquierda. El cateto opuesto a theta es el lado vertical, el adyacente es la base y la hipotenusa es el lado inclinado."),
                      t("opposite", "opuesto"), t("adjacent", "adyacente"), t("hypotenuse", "hipotenusa"))
          + tabla(t("The trigonometric ratios", "Las razones trigonométricas"), [t("Ratio", "Razón"), t("Definition", "Definición"), t("Memory aid", "Para recordar")],
                  [[t("sine", "seno") + (" (sin θ)" if M.L == "en" else " (sen θ)"), t("opposite / hypotenuse", "opuesto / hipotenusa"), "SOH"], [t("cosine (cos θ)", "coseno (cos θ)"), t("adjacent / hypotenuse", "adyacente / hipotenusa"), "CAH"], [t("tangent (tan θ)", "tangente (tan θ)"), t("opposite / adjacent", "opuesto / adyacente"), "TOA"]])
          + caja("tip", t("Remember", "Recuerde"), f'<p>{t("SOH-CAH-TOA: Sine = Opposite/Hypotenuse, Cosine = Adjacent/Hypotenuse, Tangent = Opposite/Adjacent.", "SOH-CAH-TOA: Seno = Opuesto/Hipotenusa, Coseno = Adyacente/Hipotenusa, Tangente = Opuesto/Adyacente. (En las calculadoras y los exámenes en inglés, el seno se escribe <strong>sin</strong>).")}</p>')
          + practica("p2", t("Practice: the ratios", "Práctica: las razones")))
    s3 = (f'<p>{t("Two triangles appear so often that it pays to know their values by heart:", "Dos triángulos aparecen tanto que conviene saber sus valores de memoria:")}</p>'
          + tabla(t("Special angles", "Ángulos notables"), ["θ", "sin θ" if M.L == "en" else "sen θ", "cos θ", "tan θ"],
                  [["30° (π/6)", "1/2", "√3/2", "√3/3"], ["45° (π/4)", "√2/2", "√2/2", "1"], ["60° (π/3)", "√3/2", "1/2", "√3"]])
          + f'<p>{t("The 45-45-90 triangle has sides 1, 1, √2; the 30-60-90 triangle has sides 1, √3, 2 (the short side is across from 30°).", "El triángulo 45-45-90 tiene lados 1, 1, √2; el triángulo 30-60-90 tiene lados 1, √3, 2 (el lado corto está frente al ángulo de 30°).")}</p>')
    s4 = (ejemplo(t("Example 1 · A ladder", "Ejemplo 1 · Una escalera"), [("1", t("The situation:", "La situación:"), t("a 20-foot ladder leans against a wall and makes a 70° angle with the ground. How high does it reach?", "una escalera de 20 pies se apoya en una pared y forma un ángulo de 70° con el suelo. ¿Hasta qué altura llega?")),
                                                                          ("2", t("Which ratio?", "¿Qué razón?"), t("the height is opposite the 70° angle, and the ladder is the hypotenuse: sine.", "la altura es el lado opuesto al ángulo de 70°, y la escalera es la hipotenusa: seno.")),
                                                                          ("3", t("Solve:", "Resuelva:"), t("sin 70° = h/20 → h = 20 · sin 70° ≈ 20 · 0.940 ≈ 18.8 feet.", "sen 70° = h/20 → h = 20 · sen 70° ≈ 20 · 0.940 ≈ 18.8 pies."))])
          + ejemplo(t("Example 2 · Find an angle", "Ejemplo 2 · Halle un ángulo"), [("1", t("The situation:", "La situación:"), t("a ramp rises 2 feet over a horizontal run of 24 feet. What angle does it make with the ground?", "una rampa sube 2 pies en un recorrido horizontal de 24 pies. ¿Qué ángulo forma con el suelo?")),
                                                                             ("2", t("Ratio:", "Razón:"), t("opposite and adjacent: tan θ = 2/24 ≈ 0.0833.", "opuesto y adyacente: tan θ = 2/24 ≈ 0.0833.")),
                                                                             ("3", t("Inverse:", "Inversa:"), "θ = tan⁻¹(0.0833) ≈ 4.8°.")])
          + caja("ojo", t("Calculator", "Calculadora"), f'<p>{t("Check the mode: <strong>DEG</strong> for degrees, <strong>RAD</strong> for radians. On the TI-30XS, press <strong>mode</strong> and choose it. The inverse keys sin⁻¹, cos⁻¹, tan⁻¹ are on <strong>2nd</strong>.", "Revise el modo: <strong>DEG</strong> para grados, <strong>RAD</strong> para radianes. En la TI-30XS, pulse <strong>mode</strong> y elíjalo. Las teclas inversas sin⁻¹, cos⁻¹ y tan⁻¹ están con <strong>2nd</strong>.")}</p>'))
    js = r'''
creaPracticaOM("p1", function(){ var i = aleatorio(1, 15), d = PI_DEG[i], r = PI_TXT[i];
  if (Math.random() < .5) return {enun: T("Write " + d + "° in radians.", "Escriba " + d + "° en radianes."), correcta: "ok", opciones: opcC([r, PI_TXT[(i + 1) % 16 || 1], PI_TXT[(i + 4) % 16 || 2], d + "π"]),
      pista: T("Multiply by π/180 and simplify the fraction.", "Multiplique por π/180 y simplifique la fracción."), bien: d + " · π/180 = " + r + "."};
  return {enun: T("Write " + r + " radians in degrees.", "Escriba " + r + " radianes en grados."), correcta: "ok", opciones: opcC([d + "°", PI_DEG[(i + 1) % 16 || 1] + "°", (d * 2) + "°", Math.round(d / 2) + "°"]),
    pista: T("π radians are 180°: replace π with 180.", "π radianes son 180°: cambie π por 180."), bien: r + " · 180/π = " + d + "°."}; });
creaPracticaOM("p2", function(){ var tr = elige([[3, 4, 5], [5, 12, 13], [8, 15, 17], [7, 24, 25], [20, 21, 29]]), q = aleatorio(0, 2), N = [T("sin θ", "sen θ"), "cos θ", "tan θ"], V = [[tr[0], tr[2]], [tr[1], tr[2]], [tr[0], tr[1]]];
  return {enun: T("In a right triangle, the side opposite θ is " + tr[0] + ", the adjacent side is " + tr[1] + ", and the hypotenuse is " + tr[2] + ". What is " + N[q] + "?", "En un triángulo rectángulo, el cateto opuesto a θ mide " + tr[0] + ", el adyacente " + tr[1] + " y la hipotenusa " + tr[2] + ". ¿Cuánto vale " + N[q] + "?"), correcta: "ok",
    opciones: opcC([V[q][0] + "/" + V[q][1], V[q][1] + "/" + V[q][0], V[(q + 1) % 3][0] + "/" + V[(q + 1) % 3][1], V[(q + 2) % 3][0] + "/" + V[(q + 2) % 3][1]]),
    pista: T("SOH-CAH-TOA: sine is opposite/hypotenuse, cosine is adjacent/hypotenuse, tangent is opposite/adjacent.", "SOH-CAH-TOA: seno es opuesto/hipotenusa, coseno es adyacente/hipotenusa, tangente es opuesto/adyacente."),
    bien: N[q] + " = " + V[q][0] + "/" + V[q][1] + "."}; });
'''
    quiz = [
        (t("150° in radians is:", "150° en radianes es:"), [("a", "5π/6"), ("b", "3π/4"), ("c", "2π/3"), ("d", "150π")], "a", {"b": t("3π/4 is 135°.", "3π/4 son 135°."), "c": t("2π/3 is 120°.", "2π/3 son 120°."), "d": t("Multiply by π/180.", "Multiplique por π/180.")}, "150 · π/180 = 5π/6."),
        (t("π/2 radians in degrees is:", "π/2 radianes en grados es:"), [("a", "45°"), ("b", "180°"), ("c", "90°"), ("d", "360°")], "c", {"a": t("π/4 is 45°.", "π/4 son 45°."), "b": t("That is π.", "Eso es π."), "d": t("That is 2π.", "Eso es 2π.")}, "180/2 = 90°."),
        (t("An angle coterminal with 45° is:", "Un ángulo coterminal con 45° es:"), [("a", "135°"), ("b", "405°"), ("c", "−45°"), ("d", "90°")], "b", {"a": t("Coterminal angles differ by a multiple of 360°.", "Los ángulos coterminales se diferencian en un múltiplo de 360°."), "c": t("−45° ends below the x-axis.", "−45° termina debajo del eje x."), "d": t("Add or subtract 360°.", "Sume o reste 360°.")}, "45° + 360° = 405°."),
        (t("Opposite 6, adjacent 8, hypotenuse 10. tan θ is:", "Opuesto 6, adyacente 8, hipotenusa 10. tan θ es:"), [("a", "6/10"), ("b", "8/10"), ("c", "6/8, that is, 3/4"), ("d", "10/6")], "c", {"a": t("That is the sine.", "Ese es el seno."), "b": t("That is the cosine.", "Ese es el coseno."), "d": t("Tangent is opposite over adjacent.", "La tangente es opuesto entre adyacente.")}, "tan θ = 6/8 = 3/4."),
        (t("cos 60° equals:", "cos 60° es igual a:"), [("a", "√3/2"), ("b", "1/2"), ("c", "1"), ("d", "√2/2")], "b", {"a": t("That is sin 60°.", "Ese es sen 60°."), "c": t("That is tan 45°.", "Esa es tan 45°."), "d": t("That is cos 45°.", "Ese es cos 45°.")}, t("In the 30-60-90 triangle, cos 60° = 1/2.", "En el triángulo 30-60-90, cos 60° = 1/2.")),
        (t("A 10-foot ramp makes a 30° angle with the ground. How high does it rise?", "Una rampa de 10 pies forma un ángulo de 30° con el suelo. ¿Cuánto sube?"), [("a", t("5 feet", "5 pies")), ("b", t("8.7 feet", "8.7 pies")), ("c", t("10 feet", "10 pies")), ("d", t("3 feet", "3 pies"))], "a", {"b": t("That uses cosine (the horizontal run).", "Eso usa el coseno (el recorrido horizontal)."), "c": t("The ramp is the hypotenuse, not the height.", "La rampa es la hipotenusa, no la altura."), "d": t("Use sin 30° = 1/2.", "Use sen 30° = 1/2.")}, t("h = 10 · sin 30° = 10 · 1/2 = 5 feet.", "h = 10 · sen 30° = 10 · 1/2 = 5 pies."))]
    lista = [(t("Radians", "Radianes"), t("I convert both ways.", "Convierto en los dos sentidos."), t("I convert one way.", "Convierto en un sentido."), t("I do not know radians.", "No conozco los radianes.")),
             (t("SOH-CAH-TOA", "SOH-CAH-TOA"), t("I choose the right ratio.", "Elijo la razón correcta."), t("I mix up sine and cosine.", "Confundo seno y coseno."), t("I do not know the ratios.", "No conozco las razones.")),
             (t("Solving triangles", "Resolver triángulos"), t("I find sides and angles with the calculator.", "Hallo lados y ángulos con la calculadora."), t("I find sides only.", "Hallo solo lados."), t("I do not know how.", "No sé hacerlo."))]
    glos = [(t("radian", "radián"), t("An angle unit: π rad = 180°.", "Una unidad de ángulo: π rad = 180°.")), (t("hypotenuse", "hipotenusa"), t("The side across from the right angle.", "El lado frente al ángulo recto.")),
            (t("sine, cosine, tangent", "seno, coseno, tangente"), t("The ratios opposite/hyp., adjacent/hyp., opposite/adjacent.", "Las razones opuesto/hip., adyacente/hip., opuesto/adyacente.")), (t("coterminal", "coterminal"), t("Angles that end in the same place.", "Ángulos que terminan en el mismo lugar."))]
    return dict(titulo=t(*D.LECCIONES[4][:2]), lema=t("Measure angles in degrees and radians, and solve right triangles with sine, cosine, and tangent.", "Medir ángulos en grados y radianes, y resolver triángulos rectángulos con el seno, el coseno y la tangente."),
                objetivos=[t("<strong>Convert</strong> between degrees and radians.", "<strong>Convertir</strong> entre grados y radianes."), t("<strong>Use</strong> SOH-CAH-TOA in right triangles.", "<strong>Usar</strong> SOH-CAH-TOA en triángulos rectángulos."), t("<strong>Know</strong> the values of the special angles.", "<strong>Conocer</strong> los valores de los ángulos notables."), t("<strong>Solve</strong> right-triangle problems with the calculator.", "<strong>Resolver</strong> problemas de triángulos rectángulos con la calculadora.")],
                secciones=[("s-angulos", t("Angles, degrees, and radians", "Ángulos, grados y radianes"), s1), ("s-razones", t("The trigonometric ratios", "Las razones trigonométricas"), s2), ("s-notables", t("The special angles", "Los ángulos notables"), s3), ("s-problemas", t("Solving right triangles", "Resolver triángulos rectángulos"), s4)],
                js=js, quiz=quiz, lista=lista, glos=glos)


# =================================================================== 6 · Círculo unitario y gráficas
def l6():
    s1 = (f'<p>{t("The <strong>unit circle</strong> has radius 1 and its center at the origin. For any angle θ, the point where it ends on the circle is <strong>(cos θ, sin θ)</strong>. This defines sine and cosine for every angle, not only the acute ones.", "El <strong>círculo unitario</strong> tiene radio 1 y su centro en el origen. Para cualquier ángulo θ, el punto donde termina sobre el círculo es <strong>(cos θ, sen θ)</strong>. Así se definen el seno y el coseno de cualquier ángulo, no solo de los agudos.")}</p>'
          + circulo(t("The unit circle with the points for 0, 30, 45, 60, 90 degrees and so on around the circle, each labeled with its coordinates cosine and sine. The four quadrants are labeled one to four counterclockwise starting at the upper right.", "El círculo unitario con los puntos de 0, 30, 45, 60, 90 grados y así sucesivamente alrededor del círculo, cada uno con sus coordenadas coseno y seno. Los cuatro cuadrantes están rotulados del uno al cuatro en sentido contrario a las agujas del reloj, empezando arriba a la derecha."))
          + practica("p1", t("Practice: values on the unit circle", "Práctica: valores en el círculo unitario")))
    s2 = (f'<p>{t("The <strong>reference angle</strong> is the acute angle between the end of θ and the x-axis. The value has the size of the reference angle and the sign of the quadrant:", "El <strong>ángulo de referencia</strong> es el ángulo agudo entre el final de θ y el eje x. El valor tiene el tamaño del ángulo de referencia y el signo del cuadrante:")}</p>'
          + tabla(t("Signs by quadrant", "Signos por cuadrante"), [t("Quadrant", "Cuadrante"), t("Angles", "Ángulos"), t("Positive", "Positivos")],
                  [["I", "0°–90°", t("all", "todos")], ["II", "90°–180°", t("sine", "seno")], ["III", "180°–270°", t("tangent", "tangente")], ["IV", "270°–360°", t("cosine", "coseno")]])
          + ejemplo(t("Example · sin 210°", "Ejemplo · sen 210°"), [("1", t("Quadrant:", "Cuadrante:"), t("210° is in quadrant III, where sine is negative.", "210° está en el cuadrante III, donde el seno es negativo.")), ("2", t("Reference angle:", "Ángulo de referencia:"), "210° − 180° = 30°."), ("✓", t("Value:", "Valor:"), t("sin 210° = −sin 30° = −1/2.", "sen 210° = −sen 30° = −1/2."))]))
    s3 = (f'<p>{t("As θ goes around the circle, sin θ and cos θ go up and down between −1 and 1 and repeat every 2π: they are <strong>periodic</strong>. For y = A sin(Bx) + D or y = A cos(Bx) + D:", "Cuando θ da vueltas al círculo, sen θ y cos θ suben y bajan entre −1 y 1 y se repiten cada 2π: son <strong>periódicas</strong>. Para y = A sen(Bx) + D o y = A cos(Bx) + D:")}</p>'
          + f'<ul><li>{t("<strong>amplitude</strong> = |A| (half the height from the lowest to the highest point);", "<strong>amplitud</strong> = |A| (la mitad de la altura entre el punto más bajo y el más alto);")}</li><li>{t("<strong>period</strong> = 2π/B (the length of one full cycle);", "<strong>período</strong> = 2π/B (la longitud de un ciclo completo);")}</li><li>{t("<strong>midline</strong> y = D.", "<strong>línea media</strong> y = D.")}</li></ul>'
          + plano([(lambda x: math.sin(x), AZUL, ""), (lambda x: 2 * math.cos(x), ROJO, "")], -0.4, 2 * math.pi + 0.4, -2.6, 2.6,
                  t("Graphs of y equals sine x, between negative 1 and 1, and y equals 2 cosine x, between negative 2 and 2, from 0 to 2 pi. Sine starts at 0, cosine starts at its maximum.", "Gráficas de y igual a seno de x, entre menos 1 y 1, y de y igual a 2 coseno de x, entre menos 2 y 2, de 0 a 2 pi. El seno empieza en 0 y el coseno en su máximo."),
                  paso=math.pi / 2, paso_y=1, ancho=460, unidad_x=lambda k: {1: "π/2", 2: "π", 3: "3π/2", 4: "2π"}.get(round(k / (math.pi / 2)), ""),
                  rotulos=[(1.9, 1.35, "y = " + t("sin", "sen") + " x", AZUL), (4.75, 2.3, "y = 2 cos x", ROJO)])
          + f'<p>{t("The tangent, tan θ = sin θ / cos θ, has period π and vertical asymptotes where cos θ = 0 (at π/2, 3π/2, …).", "La tangente, tan θ = sen θ / cos θ, tiene período π y asíntotas verticales donde cos θ = 0 (en π/2, 3π/2, …).")}</p>'
          + practica("p2", t("Practice: amplitude and period", "Práctica: amplitud y período")))
    js = r'''
var VAL = {0:["0","1"],30:["1/2","√3/2"],45:["√2/2","√2/2"],60:["√3/2","1/2"],90:["1","0"]};
function refC(d){ var q = d < 90 ? 1 : d < 180 ? 2 : d < 270 ? 3 : 4, r = [d, 180 - d, d - 180, 360 - d][q - 1]; return [q, r]; }
function sgnC(v, s){ return v === "0" ? "0" : (s < 0 ? "−" : "") + v; }
creaPracticaOM("p1", function(){ var i = elige([1,2,3,5,6,7,9,10,11,13,14,15,4,8,12]), d = PI_DEG[i], f = Math.random() < .5 ? 0 : 1, nom = f ? "cos" : T("sin", "sen");
  var rq = refC(d), q = rq[0], r = rq[1], v = VAL[r][f], sg = f === 0 ? (q <= 2 ? 1 : -1) : (q === 1 || q === 4 ? 1 : -1);
  if (d === 90 || d === 270 || d === 180){ v = f === 0 ? (d === 180 ? "0" : "1") : (d === 180 ? "1" : "0"); sg = f === 0 ? (d === 270 ? -1 : 1) : (d === 180 ? -1 : 1); }
  var ok = sgnC(v, sg), otro = sgnC(VAL[r] ? VAL[r][1 - f] : v, sg);
  return {enun: T("What is ", "¿Cuánto vale ") + nom + " " + d + "°" + T(" (" + PI_TXT[i] + ")?", " (" + PI_TXT[i] + ")?"), correcta: "ok",
    opciones: opcC([ok, sgnC(v, -sg), otro, sgnC(VAL[r] ? VAL[r][1 - f] : "1", -sg), "1", "−1", "1/2"]),
    pista: T("Find the reference angle (" + r + "°) and the quadrant (" + ["I","II","III","IV"][q - 1] + "). In which quadrants is " + nom + " positive?", "Halle el ángulo de referencia (" + r + "°) y el cuadrante (" + ["I","II","III","IV"][q - 1] + "). ¿En qué cuadrantes es positivo el " + (f ? "coseno" : "seno") + "?"),
    bien: nom + " " + d + "° = " + ok + "."}; });
creaPracticaOM("p2", function(){ var A = elige([-3, -2, 2, 3, 4, 5]), B = elige([1, 2, 3, 4]), f = Math.random() < .5 ? T("sin", "sen") : "cos", amp = Math.random() < .5;
  var eq = "y = " + neg(A) + " " + f + "(" + (B === 1 ? "" : B) + "x)", per = B === 1 ? "2π" : B === 2 ? "π" : "2π/" + B;
  return amp ? {enun: T("What is the amplitude of ", "¿Cuál es la amplitud de ") + eq + "?", correcta: "ok", opciones: opcC([String(Math.abs(A)), neg(A), String(B), String(2 * Math.abs(A)), String(Math.abs(A) + 1), "2π"]),
      pista: T("The amplitude is |A|: it is never negative.", "La amplitud es |A|: nunca es negativa."), bien: T("|" + neg(A) + "| = " + Math.abs(A) + ". The minus sign only flips the graph.", "|" + neg(A) + "| = " + Math.abs(A) + ". El signo menos solo voltea la gráfica.")}
    : {enun: T("What is the period of ", "¿Cuál es el período de ") + eq + "?", correcta: "ok", opciones: opcC([per, String(B) + "π", "2π", "π/" + B, "4π"]),
      pista: T("The period is 2π/B.", "El período es 2π/B."), bien: "2π/" + B + " = " + per + "."}; });
'''
    quiz = [
        (t("The point of the unit circle at 90° is:", "El punto del círculo unitario en 90° es:"), [("a", "(1, 0)"), ("b", "(0, 1)"), ("c", "(−1, 0)"), ("d", "(1, 1)")], "b", {"a": t("That is 0°.", "Ese es 0°."), "c": t("That is 180°.", "Ese es 180°."), "d": t("(1, 1) is not on a circle of radius 1.", "(1, 1) no está en un círculo de radio 1.")}, "(cos 90°, sin 90°) = (0, 1)."),
        (t("cos 180° equals:", "cos 180° es igual a:"), [("a", "0"), ("b", "1"), ("c", "−1"), ("d", "1/2")], "c", {"a": t("That is sin 180°.", "Ese es sen 180°."), "b": t("At 180° the point is (−1, 0).", "En 180° el punto es (−1, 0)."), "d": t("Look at the point (−1, 0).", "Mire el punto (−1, 0).")}, t("The point is (−1, 0), so cos 180° = −1.", "El punto es (−1, 0), así que cos 180° = −1.")),
        (t("In which quadrant are sine and cosine both negative?", "¿En qué cuadrante son negativos el seno y el coseno?"), [("a", "I"), ("b", "II"), ("c", "III"), ("d", "IV")], "c", {"a": t("In I everything is positive.", "En el I todo es positivo."), "b": t("In II the sine (y) is positive.", "En el II el seno (y) es positivo."), "d": t("In IV the cosine (x) is positive.", "En el IV el coseno (x) es positivo.")}, t("In III, x and y are both negative.", "En el III, x e y son negativos.")),
        (t("sin 330° equals:", "sen 330° es igual a:"), [("a", "1/2"), ("b", "−1/2"), ("c", "−√3/2"), ("d", "√3/2")], "b", {"a": t("330° is in quadrant IV, where sine is negative.", "330° está en el cuadrante IV, donde el seno es negativo."), "c": t("The reference angle is 30°, not 60°.", "El ángulo de referencia es 30°, no 60°."), "d": t("Check the sign and the reference angle.", "Revise el signo y el ángulo de referencia.")}, t("Reference angle 30°, quadrant IV: −1/2.", "Ángulo de referencia 30°, cuadrante IV: −1/2.")),
        (t("The amplitude of y = 4 sin x is:", "La amplitud de y = 4 sen x es:"), [("a", "4"), ("b", "2π"), ("c", "8"), ("d", "1")], "a", {"b": t("That is the period.", "Ese es el período."), "c": t("8 is the total height, from −4 to 4.", "8 es la altura total, de −4 a 4."), "d": t("That is the amplitude of sin x.", "Esa es la amplitud de sen x.")}, "|A| = 4."),
        (t("The period of y = cos(2x) is:", "El período de y = cos(2x) es:"), [("a", "2π"), ("b", "4π"), ("c", "π"), ("d", "2")], "c", {"a": t("That is the period of cos x.", "Ese es el período de cos x."), "b": t("Divide 2π by B, do not multiply.", "Divida 2π entre B; no multiplique."), "d": t("The period is 2π/B.", "El período es 2π/B.")}, "2π/2 = π.")]
    lista = [(t("Unit circle", "Círculo unitario"), t("I give sin and cos of the special angles in any quadrant.", "Doy el seno y el coseno de los ángulos notables en cualquier cuadrante."), t("Only in quadrant I.", "Solo en el cuadrante I."), t("I do not use it.", "No lo uso.")),
             (t("Signs", "Signos"), t("I know the sign in each quadrant.", "Sé el signo en cada cuadrante."), t("I make sign mistakes.", "Me equivoco en los signos."), t("I do not know them.", "No los conozco.")),
             (t("Graphs", "Gráficas"), t("I read the amplitude, period, and midline.", "Leo la amplitud, el período y la línea media."), t("I read one or two.", "Leo una o dos."), t("I do not read them.", "No las leo."))]
    glos = [(t("unit circle", "círculo unitario"), t("Radius 1, center at the origin; its points are (cos θ, sin θ).", "Radio 1, centro en el origen; sus puntos son (cos θ, sen θ).")), (t("reference angle", "ángulo de referencia"), t("The acute angle with the x-axis.", "El ángulo agudo con el eje x.")),
            (t("amplitude", "amplitud"), "|A|"), (t("period", "período"), t("The length of one cycle: 2π/B.", "La longitud de un ciclo: 2π/B."))]
    return dict(titulo=t(*D.LECCIONES[5][:2]), lema=t("Extend sine and cosine to every angle with the unit circle, and read their graphs.", "Extender el seno y el coseno a todos los ángulos con el círculo unitario y leer sus gráficas."),
                objetivos=[t("<strong>Use</strong> the unit circle to find sine and cosine.", "<strong>Usar</strong> el círculo unitario para hallar el seno y el coseno."), t("<strong>Use</strong> reference angles and the signs by quadrant.", "<strong>Usar</strong> los ángulos de referencia y los signos por cuadrante."), t("<strong>Read</strong> the amplitude and period of sine and cosine graphs.", "<strong>Leer</strong> la amplitud y el período de las gráficas del seno y el coseno.")],
                secciones=[("s-circulo", t("The unit circle", "El círculo unitario"), s1), ("s-referencia", t("Reference angles and signs", "Ángulos de referencia y signos"), s2), ("s-graficas", t("The graphs of sine and cosine", "Las gráficas del seno y el coseno"), s3)],
                js=js, quiz=quiz, lista=lista, glos=glos)


# =================================================================== 7 · Identidades, ecuaciones y leyes
def l7():
    sen = t("sin", "sen")
    s1 = (f'<p>{t("An <strong>identity</strong> is an equation that is true for every angle. The most important one comes from the unit circle: the point (cos θ, sin θ) is at distance 1 from the origin, so by the Pythagorean theorem:", "Una <strong>identidad</strong> es una igualdad que se cumple para todos los ángulos. La más importante sale del círculo unitario: el punto (cos θ, sen θ) está a distancia 1 del origen, así que, por el teorema de Pitágoras:")}</p>'
          + formula(f"{sen}²θ + cos²θ = 1")
          + tabla(t("Other identities", "Otras identidades"), [t("Name", "Nombre"), t("Identity", "Identidad")],
                  [[t("quotient", "cociente"), f"tan θ = {sen} θ / cos θ"], [t("reciprocal", "recíprocas"), f"sec θ = 1/cos θ · csc θ = 1/{sen} θ · cot θ = 1/tan θ"]])
          + ejemplo(t(f"Example · {sen} θ = 3/5 and θ is in quadrant II. Find cos θ.", f"Ejemplo · {sen} θ = 3/5 y θ está en el cuadrante II. Halle cos θ."),
                    [("1", t("Identity:", "Identidad:"), f"cos²θ = 1 − (3/5)² = 1 − 9/25 = 16/25."), ("2", t("Root:", "Raíz:"), "cos θ = ±4/5."), ("✓", t("Sign:", "Signo:"), t("in quadrant II the cosine is negative: cos θ = −4/5.", "en el cuadrante II el coseno es negativo: cos θ = −4/5."))])
          + practica("p1", t("Practice: the Pythagorean identity", "Práctica: la identidad pitagórica")))
    s2 = (f'<p>{t("To solve a trigonometric equation, isolate the trigonometric function, then use the unit circle to find every angle in one turn, 0° ≤ θ &lt; 360° (or 0 ≤ θ &lt; 2π).", "Para resolver una ecuación trigonométrica, despeje la función trigonométrica y use el círculo unitario para hallar todos los ángulos en una vuelta, 0° ≤ θ &lt; 360° (o 0 ≤ θ &lt; 2π).")}</p>'
          + ejemplo(t(f"Example · 2 {sen} θ − 1 = 0", f"Ejemplo · 2 {sen} θ − 1 = 0"),
                    [("1", t("Isolate:", "Despeje:"), f"{sen} θ = 1/2."), ("2", t("Reference angle:", "Ángulo de referencia:"), "30°."),
                     ("3", t("Quadrants where sine is positive:", "Cuadrantes donde el seno es positivo:"), "I " + t("and", "y") + " II → θ = 30° " + t("and", "y") + " 150° (π/6 " + t("and", "y") + " 5π/6).")])
          + caja("ojo", t("Watch out", "Atención"), f'<p>{t("The calculator gives only one answer (sin⁻¹ 0.5 = 30°). The second one comes from the other quadrant with the same sign.", "La calculadora da una sola respuesta (sin⁻¹ 0.5 = 30°). La segunda sale del otro cuadrante con el mismo signo.")}</p>'))
    s3 = (f'<p>{t("The laws of sines and cosines solve <strong>any</strong> triangle, not only right ones. Name the angles A, B, C and the opposite sides a, b, c.", "Las leyes de senos y cosenos resuelven <strong>cualquier</strong> triángulo, no solo los rectángulos. Llame A, B, C a los ángulos y a, b, c a los lados opuestos.")}</p>'
          + formula(f"a/{sen} A = b/{sen} B = c/{sen} C")
          + f'<p>{t("Use the law of sines when you know two angles and a side, or two sides and an angle across from one of them.", "Use la ley de senos cuando conozca dos ángulos y un lado, o dos lados y el ángulo opuesto a uno de ellos.")}</p>'
          + ejemplo(t("Example 1 · A = 40°, B = 60°, a = 10 ft. Find b.", "Ejemplo 1 · A = 40°, B = 60°, a = 10 pies. Halle b."),
                    [("1", t("Law of sines:", "Ley de senos:"), f"b/{sen} 60° = 10/{sen} 40°."), ("2", t("Solve:", "Despeje:"), f"b = 10 · {sen} 60° / {sen} 40° ≈ 10 · 0.866 / 0.643 ≈ 13.5 " + t("ft", "pies") + ".")])
          + formula(f"c² = a² + b² − 2ab · cos C")
          + f'<p>{t("Use the law of cosines when you know two sides and the angle between them, or all three sides. If C = 90°, cos C = 0 and it becomes the Pythagorean theorem.", "Use la ley de cosenos cuando conozca dos lados y el ángulo entre ellos, o los tres lados. Si C = 90°, cos C = 0 y se convierte en el teorema de Pitágoras.")}</p>'
          + ejemplo(t("Example 2 · a = 7, b = 8, C = 60°. Find c.", "Ejemplo 2 · a = 7, b = 8, C = 60°. Halle c."),
                    [("1", t("Law of cosines:", "Ley de cosenos:"), "c² = 49 + 64 − 2 · 7 · 8 · cos 60° = 113 − 112 · 0.5 = 57."), ("2", t("Root:", "Raíz:"), "c = √57 ≈ 7.55.")])
          + caja("tip", t("Area of a triangle", "Área de un triángulo"), f'<p>{t(f"With two sides and the angle between them: Area = ½ · a · b · {sen} C.", f"Con dos lados y el ángulo entre ellos: Área = ½ · a · b · {sen} C.")}</p>')
          + practica("p2", t("Practice: which law?", "Práctica: ¿qué ley?")))
    js = r'''
creaPracticaOM("p1", function(){ var tr = elige([[3, 4, 5], [5, 12, 13], [8, 15, 17], [7, 24, 25]]), q = aleatorio(1, 4), dado = Math.random() < .5 ? 0 : 1; /* 0: dan el seno */
  var sn = T("sin", "sen"), v1 = tr[0] + "/" + tr[2], v2 = tr[1] + "/" + tr[2];
  var sgS = q <= 2 ? "" : "−", sgC = (q === 1 || q === 4) ? "" : "−";
  var dadoTxt = dado === 0 ? sn + " θ = " + sgS + v1 : "cos θ = " + sgC + v2, pide = dado === 0 ? "cos θ" : sn + " θ", ok = dado === 0 ? sgC + v2 : sgS + v1, sgOk = dado === 0 ? sgC : sgS;
  var otro = (sgOk ? "" : "−") + (dado === 0 ? v2 : v1);
  return {enun: dadoTxt + T(", and θ is in quadrant ", ", y θ está en el cuadrante ") + ["I","II","III","IV"][q - 1] + T(". Find ", ". Halle ") + pide + ".", correcta: "ok",
    opciones: opcC([ok, otro, (dado === 0 ? sgC + v1 : sgS + v2), (dado === 0 ? tr[2] + "/" + tr[1] : tr[2] + "/" + tr[0])]),
    pista: T("Use " + sn + "²θ + cos²θ = 1, then choose the sign of the quadrant.", "Use " + sn + "²θ + cos²θ = 1 y después elija el signo del cuadrante."),
    bien: T("The other leg of the " + tr.join("-") + " triangle gives " + (dado === 0 ? v2 : v1) + "; in quadrant " + ["I","II","III","IV"][q - 1] + " the sign is " + (sgOk ? "negative" : "positive") + ": " + ok + ".", "El otro cateto del triángulo " + tr.join("-") + " da " + (dado === 0 ? v2 : v1) + "; en el cuadrante " + ["I","II","III","IV"][q - 1] + " el signo es " + (sgOk ? "negativo" : "positivo") + ": " + ok + ".")}; });
creaPracticaOM("p2", function(){ var sn = T("sines", "senos"), cs = T("cosines", "cosenos"), c = aleatorio(0, 3);
  var casos = [[T("two angles and one side", "dos ángulos y un lado"), 0], [T("two sides and the angle between them", "dos lados y el ángulo entre ellos"), 1], [T("all three sides", "los tres lados"), 1], [T("two sides and the angle opposite one of them", "dos lados y el ángulo opuesto a uno de ellos"), 0]];
  var k = casos[c];
  return {enun: T("You know ", "Conoce ") + k[0] + T(" of a triangle. Which law do you use first?", " de un triángulo. ¿Qué ley usa primero?"), correcta: "ok",
    opciones: opcC([k[1] ? T("the law of cosines", "la ley de cosenos") : T("the law of sines", "la ley de senos"), k[1] ? T("the law of sines", "la ley de senos") : T("the law of cosines", "la ley de cosenos"), T("the Pythagorean theorem", "el teorema de Pitágoras"), "SOH-CAH-TOA"]),
    pista: T("The law of sines needs a complete pair: an angle and the side across from it.", "La ley de senos necesita una pareja completa: un ángulo y el lado opuesto."),
    bien: k[1] ? T("There is no complete angle-side pair, so start with the law of cosines.", "No hay ninguna pareja completa ángulo-lado, así que empiece por la ley de cosenos.") : T("You have a complete angle-side pair, so the law of sines works.", "Tiene una pareja completa ángulo-lado, así que la ley de senos funciona.")}; });
'''
    quiz = [
        (t(f"{sen}²θ + cos²θ equals:", f"{sen}²θ + cos²θ es igual a:"), [("a", "0"), ("b", "1"), ("c", "tan²θ"), ("d", "2")], "b", {"a": t("Think of the unit circle: x² + y² = 1.", "Piense en el círculo unitario: x² + y² = 1."), "c": t("That is not an identity.", "Esa no es una identidad."), "d": t("Each part is at most 1, but the sum is always the same.", "Cada parte vale como máximo 1, pero la suma es siempre la misma.")}, t("It is the Pythagorean identity.", "Es la identidad pitagórica.")),
        (t(f"cos θ = 5/13, θ in quadrant IV. {sen} θ is:", f"cos θ = 5/13, θ en el cuadrante IV. {sen} θ es:"), [("a", "12/13"), ("b", "−12/13"), ("c", "−5/13"), ("d", "13/12")], "b", {"a": t("In quadrant IV the sine is negative.", "En el cuadrante IV el seno es negativo."), "c": t("Use the identity: 1 − 25/169.", "Use la identidad: 1 − 25/169."), "d": t("Sine is never greater than 1.", "El seno nunca es mayor que 1.")}, t(f"{sen}²θ = 1 − 25/169 = 144/169 → −12/13 in quadrant IV.", f"{sen}²θ = 1 − 25/169 = 144/169 → −12/13 en el cuadrante IV.")),
        (t("tan θ equals:", "tan θ es igual a:"), [("a", f"cos θ / {sen} θ"), ("b", f"{sen} θ · cos θ"), ("c", f"{sen} θ / cos θ"), ("d", f"1/{sen} θ")], "c", {"a": t("That is the cotangent.", "Esa es la cotangente."), "b": t("It is a quotient, not a product.", "Es un cociente, no un producto."), "d": t("That is the cosecant.", "Esa es la cosecante.")}, f"tan θ = {sen} θ / cos θ."),
        (t("All the solutions of cos θ = 0 in 0° ≤ θ < 360° are:", "Todas las soluciones de cos θ = 0 en 0° ≤ θ < 360° son:"), [("a", "0° " + t("and", "y") + " 180°"), ("b", "90°"), ("c", "90° " + t("and", "y") + " 270°"), ("d", "45° " + t("and", "y") + " 225°")], "c", {"a": t("At 0° and 180° the sine is 0.", "En 0° y 180° el que vale 0 es el seno."), "b": t("There is a second angle in one turn.", "Hay un segundo ángulo en una vuelta."), "d": t("cos 45° = √2/2, not 0.", "cos 45° = √2/2, no 0.")}, t("The x-coordinate is 0 at (0, 1) and (0, −1): 90° and 270°.", "La coordenada x vale 0 en (0, 1) y (0, −1): 90° y 270°.")),
        (t("You know two sides and the angle between them. Use:", "Conoce dos lados y el ángulo entre ellos. Use:"), [("a", t("the law of sines", "la ley de senos")), ("b", t("the law of cosines", "la ley de cosenos")), ("c", "SOH-CAH-TOA"), ("d", t("the reciprocal identities", "las identidades recíprocas"))], "b", {"a": t("There is no complete angle-side pair yet.", "Todavía no hay una pareja completa ángulo-lado."), "c": t("The triangle may not be a right triangle.", "Puede que el triángulo no sea rectángulo."), "d": t("Those do not solve triangles.", "Esas no resuelven triángulos.")}, "c² = a² + b² − 2ab · cos C."),
        (t("a = 3, b = 4, C = 90°. By the law of cosines, c is:", "a = 3, b = 4, C = 90°. Por la ley de cosenos, c es:"), [("a", "7"), ("b", "5"), ("c", "25"), ("d", "1")], "b", {"a": t("Sides do not add like that.", "Los lados no se suman así."), "c": t("That is c², not c.", "Eso es c², no c."), "d": t("cos 90° = 0, so the last term disappears.", "cos 90° = 0, así que el último término desaparece.")}, t("c² = 9 + 16 − 0 = 25, c = 5 (the Pythagorean theorem).", "c² = 9 + 16 − 0 = 25, c = 5 (el teorema de Pitágoras)."))]
    lista = [(t("Identities", "Identidades"), t("I find one ratio from another with its sign.", "Hallo una razón a partir de otra, con su signo."), t("I forget the sign.", "Olvido el signo."), t("I do not use them.", "No las uso.")),
             (t("Equations", "Ecuaciones"), t("I find all the solutions in one turn.", "Hallo todas las soluciones en una vuelta."), t("I find only one.", "Hallo solo una."), t("I do not know how.", "No sé hacerlo.")),
             (t("Laws of sines and cosines", "Leyes de senos y cosenos"), t("I choose the right law and solve.", "Elijo la ley correcta y resuelvo."), t("I solve with help.", "Resuelvo con ayuda."), t("I do not know them.", "No las conozco."))]
    glos = [(t("identity", "identidad"), t("An equation true for every angle.", "Una igualdad que se cumple para todo ángulo.")), (t("law of sines", "ley de senos"), f"a/{sen} A = b/{sen} B = c/{sen} C"),
            (t("law of cosines", "ley de cosenos"), "c² = a² + b² − 2ab · cos C"), ("sec, csc, cot", t("The reciprocals of cos, sin, tan.", "Los recíprocos de cos, sen, tan."))]
    return dict(titulo=t(*D.LECCIONES[6][:2]), lema=t("Use the basic identities, solve trigonometric equations, and solve any triangle.", "Usar las identidades básicas, resolver ecuaciones trigonométricas y resolver cualquier triángulo."),
                objetivos=[t("<strong>Use</strong> the Pythagorean, quotient, and reciprocal identities.", "<strong>Usar</strong> las identidades pitagórica, de cociente y recíprocas."), t("<strong>Solve</strong> basic trigonometric equations in one turn.", "<strong>Resolver</strong> ecuaciones trigonométricas básicas en una vuelta."), t("<strong>Apply</strong> the laws of sines and cosines.", "<strong>Aplicar</strong> las leyes de senos y cosenos.")],
                secciones=[("s-identidades", t("The basic identities", "Las identidades básicas"), s1), ("s-ecuaciones", t("Trigonometric equations", "Ecuaciones trigonométricas"), s2), ("s-leyes", t("The laws of sines and cosines", "Las leyes de senos y cosenos"), s3)],
                js=js, quiz=quiz, lista=lista, glos=glos)


LECS = [l1, l2, l3, l4, l5, l6, l7]

if __name__ == "__main__":
    for lang in ("en", "es"):
        M.L = lang
        for n, f in enumerate(LECS, 1):
            d = f()
            ant = (D.leccion(n - 1, lang), t("Lesson", "Lección") + f" {n - 1}") if n > 1 else (D.url("hub", lang), t("Road to College", "Rumbo al college"))
            sig = (D.leccion(n + 1, lang), t("Lesson", "Lección") + f" {n + 1}") if n < len(LECS) else (D.url("hub", lang), t("Road to College", "Rumbo al college"))
            otra = D.leccion(n, "es" if lang == "en" else "en")
            ruta = D.leccion(n, lang).lstrip("/")
            escribe(ruta, M.pagina(n, d["titulo"], D.LECCIONES[n - 1][2], d["lema"], d["objetivos"], d["secciones"], d["js"], d["quiz"], d["lista"], d["glos"], ant, sig, otra))
