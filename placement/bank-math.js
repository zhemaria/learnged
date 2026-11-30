/* LearnGED · Math placement test · question bank (English and Spanish)
   Brought from GEDparaHispanos (examen/placement_math): the same 30 questions, 8 + 8 + 8 + 6, one per
   topic of Levels 1–4, based on the Illinois ABE/ASE Mathematics Content Standards (rev. 2021).
   Changes for LearnGED: both languages from one bank, U.S. units (inches, pounds), "usted" in Spanish.
   Every generator returns {p, o:[right, wrong, wrong, wrong]}; the engine shuffles the options.
   José M. Fernández · CC BY-NC-SA 4.0 */
var BLOQUES_MATE = (function () {
  var ES = (document.documentElement.lang || "").indexOf("es") === 0;
  function T(en, es) { return ES ? es : en; }
  function r(a, b) { return Math.floor(Math.random() * (b - a + 1)) + a; }
  function e(l) { return l[r(0, l.length - 1)]; }
  function c(n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ","); }
  function sup(v) { var m = { 0: "⁰", 1: "¹", 2: "²", 3: "³", 4: "⁴", 5: "⁵", 6: "⁶", 7: "⁷", 8: "⁸", 9: "⁹", "-": "⁻", x: "ˣ" }; return String(v).split("").map(function (k) { return m[k] || k; }).join(""); }
  function raiz(n) { return '<span role="img" aria-label="' + T("square root of ", "raíz cuadrada de ") + n + '">√<span class="radicando">' + n + "</span></span>"; }
  function neg(n) { return n < 0 ? "−" + Math.abs(n) : String(n); }
  /* right answer first, then up to three different wrong ones (padded with nearby numbers if needed) */
  function op(ok, malas, fmt) {
    fmt = fmt || function (x) { return typeof x === "number" ? c(x) : x; };
    var vis = {}, out = [fmt(ok)]; vis[out[0]] = 1;
    malas.forEach(function (m) { var f = fmt(m); if (out.length < 4 && !vis[f] && !(typeof m === "number" && (isNaN(m) || m < 0 && ok >= 0))) { vis[f] = 1; out.push(f); } });
    var k = 1; while (out.length < 4 && typeof ok === "number") { [ok + k, ok - k].forEach(function (m) { var f = fmt(m); if (out.length < 4 && !vis[f] && (m >= 0 || ok < 0)) { vis[f] = 1; out.push(f); } }); k++; }
    return out;
  }
  function q(p, o) { return { p: p, o: o }; }
  function mcd(a, b) { return b ? mcd(b, a % b) : a; }
  function dec(x, d) { return x.toFixed(d); }

  var N1 = [
    function () { var a = r(1000, 9999), b = r(100, 999), s = a + b; return q(T("What is " + c(a) + " + " + b + "?", "¿Cuánto es " + c(a) + " + " + b + "?"), op(s, [s - 100, s + 100, s - 10, s + 10, a - b])); },
    function () { var t = r(500, 1999), v = r(100, t - 200), k = r(0, 3), o = T(["loaves of bread", "books", "tickets", "T-shirts"], ["panes", "libros", "boletos", "camisetas"])[k], l = T(["A bakery", "A bookstore", "A theater", "A store"], ["Una panadería", "Una librería", "Un teatro", "Una tienda"])[k];
      return q(T(l + " had " + c(t) + " " + o + " and sold " + v + ". How many " + o + " are left?", l + " tenía " + c(t) + " " + o + " y vendió " + v + ". ¿Cuántos " + (k === 3 ? "camisetas le quedan" : o + " le quedan") + "?").replace("¿Cuántos camisetas", "¿Cuántas camisetas"), op(t - v, [t - v - 100, t - v + 100, t - v + 10, t + v])); },
    function () { var a = r(10, 99), b = r(10, 99), p = a * b; return q(T("What is " + a + " × " + b + "?", "¿Cuánto es " + a + " × " + b + "?"), op(p, [p + a, p - a, p + b, p - 100, a + b])); },
    function () { var cap = e([25, 30, 35, 40]), g = r(3, 7), t = g * cap + r(1, cap - 1);
      return q(T("A bus holds " + cap + " passengers. " + t + " people need a ride. What is the least number of buses needed?", "Un autobús lleva " + cap + " pasajeros. " + t + " personas necesitan transporte. ¿Cuántos autobuses se necesitan como mínimo?"), op(g + 1, [g, g + 2, g - 1])); },
    function () { var d = r(3, 9), pos = r(0, 2), n, ok;
      if (pos === 0) { n = r(1, 9) * 1000 + r(1, 9) * 100 + d * 10 + r(0, 9); ok = 1; } else if (pos === 1) { n = r(1, 9) * 1000 + d * 100 + r(0, 9) * 10 + r(0, 9); ok = 2; } else { n = d * 1000 + r(0, 9) * 100 + r(0, 9) * 10 + r(0, 9); ok = 3; }
      var nom = T(["Ones", "Tens", "Hundreds", "Thousands"], ["Unidades", "Decenas", "Centenas", "Unidades de millar"]);
      return q(T("What is the place value of the digit " + d + " in " + c(n) + "?", "¿Cuál es el valor posicional del dígito " + d + " en el número " + c(n) + "?"), [nom[ok]].concat(nom.filter(function (x, i) { return i !== ok; }))); },
    function () { var bn = r(1, 3), bd = bn + r(1, 3), f = e([2, 3, 4, 5]); while (mcd(bn, bd) !== 1) bd++; var n = bn * f, d = bd * f;
      return q(T("Simplify the fraction " + n + "/" + d + " to lowest terms.", "Simplifique la fracción " + n + "/" + d + " a su mínima expresión."), op(bn + "/" + bd, [bn + "/" + (bd + 1), (bn + 1) + "/" + bd, n + "/" + d, bd + "/" + bn, (f % 2 === 0 ? (n / 2) + "/" + (d / 2) : "")].filter(Boolean))); },
    function () { var a = r(10, 50) / 10, b = r(2, 9) / 10, p = a * b;
      return q(T("What is " + dec(a, 1) + " × " + dec(b, 1) + "?", "¿Cuánto es " + dec(a, 1) + " × " + dec(b, 1) + "?"), op(dec(p, 2), [dec(p * 10, 2), dec(p / 10, 2), dec(a + b, 2), dec(p + 0.1, 2)])); },
    function () { var b = r(4, 11) * 2, h = r(4, 11), A = b * h / 2, u = T(" sq in", " pulg²");
      return q(T("What is the area of a triangle with a base of " + b + " inches and a height of " + h + " inches?", "¿Cuál es el área de un triángulo con base de " + b + " pulgadas y altura de " + h + " pulgadas?"), op(A, [b * h, b + h, 2 * (b + h), A + 5], function (x) { return c(x) + u; })); }
  ];
  var N2 = [
    function () { var a = -r(5, 19), b = r(3, 14), s = a + b; return q(T("What is (" + neg(a) + ") + " + b + "?", "¿Cuánto es (" + neg(a) + ") + " + b + "?"), op(s, [a - b, -a + b, Math.abs(a) + b, s + 2], neg)); },
    function () { var a = -r(3, 10), b = r(3, 10), p = a * b; return q(T("What is (" + neg(a) + ") × " + b + "?", "¿Cuánto es (" + neg(a) + ") × " + b + "?"), op(p, [-p, a + b, a - b, p + b], neg)); },
    function () { var a = r(5, 19), b = r(2, 7), cc = r(2, 7), d = r(1, 8), ok = a + b * cc - d;
      return q(T("Use the order of operations: " + a + " + " + b + " × " + cc + " − " + d, "Calcule con el orden de las operaciones: " + a + " + " + b + " × " + cc + " − " + d), op(ok, [(a + b) * cc - d, a + b * (cc - d), ok + 5, ok - 5])); },
    function () { var x = r(2, 5), y = x + r(1, 4); while (mcd(x, y) !== 1) y++; var f = e([3, 4, 5, 6]), A = x * f, B = y * f;
      return q(T("A class has " + A + " women and " + B + " men. What is the ratio of women to men in simplest form?", "En una clase hay " + A + " mujeres y " + B + " hombres. ¿Cuál es la razón simplificada de mujeres a hombres?"), op(x + ":" + y, [y + ":" + x, A + ":" + B, (x + 1) + ":" + y, x + ":" + (y + 1)])); },
    function () { var n1 = r(3, 6), u = r(2, 4), c1 = n1 * u, n2 = n1 + r(3, 7), ok = n2 * u;
      return q(T("If " + n1 + " pounds of apples cost $" + c1 + ", how much do " + n2 + " pounds cost at the same price?", "Si " + n1 + " libras de manzanas cuestan $" + c1 + ", ¿cuánto cuestan " + n2 + " libras al mismo precio?"), op(ok, [ok + u, ok - u, c1 + n2, n2 * 2], function (v) { return "$" + c(v); })); },
    function () { var p = e([10, 15, 20, 25, 30, 40, 50]), n = e([80, 100, 120, 160, 200, 240]), ok = p * n / 100;
      return q(T("What is " + p + "% of " + n + "?", "¿Cuánto es el " + p + "% de " + n + "?"), op(ok, [p, n - ok, ok * 2, ok / 2, ok + 5])); },
    function () { var P = e([1000, 2000, 3000, 5000]), rr = e([3, 4, 5, 6, 8]), t = r(2, 5), I = P * rr * t / 100;
      return q(T("You deposit $" + c(P) + " in a savings account that pays " + rr + "% simple interest a year for " + t + " years. How much interest do you earn?", "Usted deposita $" + c(P) + " en una cuenta de ahorros con un interés simple del " + rr + "% anual durante " + t + " años. ¿Cuánto interés gana?"),
        op(I, [P * rr * t, P * rr / 100, P + I, I + 50], function (v) { return "$" + c(v); })); },
    function () { var pr = e([[3, 5], [2, 6], [4, 8], [5, 10], [3, 9], [4, 6], [6, 9], [2, 8]]), a = pr[0], b = pr[1], t = a + b, g = mcd(a, t), k = r(0, 1);
      var txt = k ? T("A box has " + a + " mint candies and " + b + " strawberry candies. If you take one at random, what is the probability that it is mint?", "En una caja hay " + a + " caramelos de menta y " + b + " de fresa. Si toma uno al azar, ¿cuál es la probabilidad de que sea de menta?")
                  : T("A bag has " + a + " red balls and " + b + " blue balls. If you draw one at random, what is the probability that it is red?", "Una bolsa contiene " + a + " bolas rojas y " + b + " bolas azules. Si saca una al azar, ¿cuál es la probabilidad de que sea roja?");
      return q(txt, op((a / g) + "/" + (t / g), [a + "/" + t, b + "/" + t, a + "/" + b, b + "/" + a, (a + 1) + "/" + t])); }
  ];
  var N3 = [
    function () { var a = r(2, 4), b = r(2, 5), cc = r(1, 5), x = r(2, 5), ok = a * x * x + b * x - cc;
      return q(T("Evaluate " + a + "x² + " + b + "x − " + cc + " when x = " + x + ".", "Evalúe " + a + "x² + " + b + "x − " + cc + " cuando x = " + x + "."), op(ok, [a * x + b * x - cc, a * x * x + b * x + cc, (a + b) * x - cc, a * x * x - b * x - cc])); },
    function () { var a = r(2, 5), b = r(2, 6);
      return q(T("Simplify using the properties of exponents: x" + sup(a) + " · x" + sup(b), "Simplifique con las propiedades de los exponentes: x" + sup(a) + " · x" + sup(b)), op("x" + sup(a + b), ["x" + sup(a * b), "x" + sup(Math.abs(a - b) || 1), (a + b) + "x", "2x" + sup(a + b)])); },
    function () { var cf = r(2, 9) + r(1, 9) / 10, p = r(3, 5), n = Math.round(cf * Math.pow(10, p)), C = dec(cf, 1);
      return q(T("Write " + c(n) + " in scientific notation.", "Escriba el número " + c(n) + " en notación científica."), op(C + " × 10" + sup(p), [C + " × 10" + sup(p - 1), C + " × 10" + sup(p + 1), dec(cf * 10, 1) + " × 10" + sup(p - 1), dec(cf / 10, 2) + " × 10" + sup(p + 1)])); },
    function () { var n = r(5, 15); return q(T("What is the value of " + raiz(n * n) + "?", "¿Cuál es el valor de " + raiz(n * n) + "?"), op(n, [n + 1, n - 1, n * 2, n * n / 2])); },
    function () { var a1 = r(2, 4), a2 = r(1, 2), b1 = r(4, 6), b2 = r(1, 3), c1 = r(1, 4), c2 = r(1, 4);
      function t(k, v, pri) { if (!k) return ""; var s = k > 0 ? (pri ? "" : " + ") : " − ", a = Math.abs(k); return s + (a === 1 && v ? "" : a) + v; }
      function P(a, b, cc) { return t(a, "x²", true) + t(b, "x") + t(cc, ""); }
      return q(T("Simplify: (" + P(a1, b1, c1) + ") + (" + P(a2, -b2, c2) + ")", "Simplifique: (" + P(a1, b1, c1) + ") + (" + P(a2, -b2, c2) + ")"),
        op(P(a1 + a2, b1 - b2, c1 + c2), [P(a1 * a2, b1 - b2, c1 + c2), P(a1 + a2, b1 + b2, c1 + c2), P(a1 + a2, b1 - b2, c1 * c2), P(a1 + a2 + 1, b1 - b2, c1 + c2), P(a1 + a2, b1 - b2 + 1, c1 + c2)])); },
    function () { var tr = e([[3, 4, 5], [6, 8, 10], [5, 12, 13], [9, 12, 15], [8, 15, 17]]);
      return q(T("The legs of a right triangle are " + tr[0] + " inches and " + tr[1] + " inches long. Using the Pythagorean theorem, how long is the hypotenuse?", "En un triángulo rectángulo, los catetos miden " + tr[0] + " pulgadas y " + tr[1] + " pulgadas. Con el teorema de Pitágoras, ¿cuánto mide la hipotenusa?"),
        op(tr[2], [tr[0] + tr[1], tr[2] + 1, tr[2] - 1, Math.round((tr[0] + tr[1]) / 2)], function (v) { return v + T(" in", " pulg"); })); },
    function () { var R = e([3, 4, 5, 6, 7, 8]), u = T(" sq in", " pulg²");
      return q(T("What is the area of a circle with a radius of " + R + " inches? (Give the answer in terms of π.)", "¿Cuál es el área de un círculo de radio " + R + " pulgadas? (Exprese la respuesta en términos de π.)"), op(R * R, [2 * R, R, 2 * R * R, R * R * R], function (v) { return v + "π" + u; })); },
    function () { var R = e([2, 3, 4, 5]), h = e([4, 5, 6, 8, 10]), u = T(" cu in", " pulg³");
      return q(T("What is the volume of a cylinder with a radius of " + R + " inches and a height of " + h + " inches? (Give the answer in terms of π.)", "¿Cuál es el volumen de un cilindro de radio " + R + " pulgadas y altura " + h + " pulgadas? (Exprese la respuesta en términos de π.)"),
        op(R * R * h, [R * h, 2 * R * h, R * R, R * R * R * h], function (v) { return v + "π" + u; })); }
  ];
  var N4 = [
    function () { var x = r(2, 7), L = r(5, 7), Rr = r(2, L - 1), k = r(1, 8), K = k + (L - Rr) * x;
      return q(T("Solve for x: " + L + "x + " + k + " = " + Rr + "x + " + K, "Resuelva la ecuación: " + L + "x + " + k + " = " + Rr + "x + " + K), op(x, [x + 1, x - 1, x * 2, Math.floor(K / L)])); },
    function () { var m = e([-3, -2, -1, 1, 2, 3]), x1 = r(-2, 3), y1 = r(-3, 4), dx = r(1, 3), x2 = x1 + dx, y2 = y1 + m * dx;
      return q(T("What is the slope of the line through (" + neg(x1) + ", " + neg(y1) + ") and (" + neg(x2) + ", " + neg(y2) + ")?", "¿Cuál es la pendiente de la recta que pasa por (" + neg(x1) + ", " + neg(y1) + ") y (" + neg(x2) + ", " + neg(y2) + ")?"), op(m, [-m, m + 1, m - 1, m * 2, dx], neg)); },
    function () { var x = r(2, 7), y = r(1, 5);
      return q(T("Solve the system and find x: x + y = " + (x + y) + ", x − y = " + (x - y), "Resuelva el sistema y halle x: x + y = " + (x + y) + ", x − y = " + (x - y)), op(x, [y, x + 1, x - 1, x + y])); },
    function () { var p = r(2, 7), qq; do { qq = r(2, 7); } while (qq === p); var a = Math.min(p, qq), b = Math.max(p, qq), O = T(" or ", " o ");
      return q(T("Solve by factoring: x² − " + (p + qq) + "x + " + (p * qq) + " = 0", "Resuelva por factorización: x² − " + (p + qq) + "x + " + (p * qq) + " = 0"),
        op("x = " + a + O + "x = " + b, ["x = −" + a + O + "x = −" + b, "x = " + (p + qq) + O + "x = " + (p * qq), "x = " + (a + 1) + O + "x = " + (b + 1)])); },
    function () { var n = r(7, 14), P = n * (n + 1);
      return q(T("The product of two consecutive positive whole numbers is " + P + ". What is the smaller number?", "El producto de dos números enteros positivos consecutivos es " + P + ". ¿Cuál es el menor de los dos?"), op(n, [n + 1, n - 1, n + 2, 2 * n + 1])); },
    function () { var b = e([2, 3, 5]), x = r(3, 5), ok = Math.pow(b, x);
      return q(T("If f(x) = " + b + sup("x") + ", what is f(" + x + ")?", "Si f(x) = " + b + sup("x") + ", ¿cuál es el valor de f(" + x + ")?"), op(ok, [b * x, b + x, Math.pow(b, x - 1), Math.pow(b, x + 1)])); }
  ];
  function todas(l) { return function () { return l.map(function (f) { return f(); }); }; }
  return { 1: todas(N1), 2: todas(N2), 3: todas(N3), 4: todas(N4) };
})();
