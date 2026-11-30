/* LearnGED · Road to College · Math diagnostic in the style of ALEKS PPL (English and Spanish)
   José M. Fernández · CC BY-NC-SA 4.0
   30 questions, 3 for each of the ten areas of a college math placement test. As on ALEKS: you type the
   answer (a few questions have choices), there is an "I don't know" button, no calculator, no clock, and no
   going back. At the end: a report by area, an orientation (never an ALEKS score), and a personal study plan
   that links to the LearnGED lessons, which the student can print, copy, or email to a teacher.
   The page defines window.DIAG = {areas: [{k, nombre, lecciones:[{t, h}]}], plan4, plan8, examen}. */
(function () {
  "use strict";
  var D = window.DIAG;
  var ES = (document.documentElement.lang || "").indexOf("es") === 0;
  function T(en, es) { return ES ? es : en; }
  function $(id) { return document.getElementById(id); }
  function r(a, b) { return Math.floor(Math.random() * (b - a + 1)) + a; }
  function e(l) { return l[r(0, l.length - 1)]; }
  function mcd(a, b) { a = Math.abs(a); b = Math.abs(b); return b ? mcd(b, a % b) : a; }
  function neg(n) { return n < 0 ? "−" + Math.abs(n) : String(n); }
  function sg(n) { return n < 0 ? " − " + Math.abs(n) : " + " + n; }          // " + 3" / " − 3"
  function fr(n, d) { if (d < 0) { n = -n; d = -d; } var g = mcd(n, d) || 1; n /= g; d /= g; return d === 1 ? neg(n) : neg(n) + "/" + d; }
  function sup(v) { var m = { 0: "⁰", 1: "¹", 2: "²", 3: "³", 4: "⁴", 5: "⁵", 6: "⁶", 7: "⁷", 8: "⁸", 9: "⁹", "-": "⁻", "/": "ᐟ" }; return String(v).split("").map(function (k) { return m[k] || k; }).join(""); }
  function raiz(x) { return '√<span class="radicando">' + x + "</span>"; }
  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  var mon = function (v) { return "$" + v.toLocaleString("en-US", { minimumFractionDigits: v % 1 ? 2 : 0, maximumFractionDigits: 2 }); };

  /* ---------- the question types ---------- */
  function num(p, val, txt) { return { p: p, tipo: "num", r: val, txt: txt || neg(val) }; }
  function lista(p, vals) { return { p: p, tipo: "lista", r: vals, txt: vals.map(neg).join(", ") }; }
  function par(p, x, y) { return { p: p, tipo: "par", r: [x, y], txt: "(" + neg(x) + ", " + neg(y) + ")" }; }
  function om(p, ops) { var u = []; ops.forEach(function (x) { if (u.indexOf(x) < 0 && u.length < 4) u.push(x); }); return { p: p, tipo: "om", o: u, txt: u[0] }; }

  /* ---------- 3 generators for each area (A–J) ---------- */
  var G = {
    A: [
      function () { var b = e([3, 4, 5, 6]), d = e([2, 3, 4, 8]); while (d === b) d = e([2, 3, 4, 8]); var a = r(1, b - 1), c = r(1, d - 1); while (mcd(a, b) !== 1) a = r(1, b - 1); while (mcd(c, d) !== 1) c = r(1, d - 1);
        return num(T("Add and simplify: ", "Sume y simplifique: ") + a + "/" + b + " + " + c + "/" + d, (a * d + c * b) / (b * d), fr(a * d + c * b, b * d)); },
      function () { var P = e([40, 60, 80, 120, 150, 240]), p = e([15, 20, 25, 30, 35]), v = P * (100 - p) / 100;
        return num(T("A jacket costs " + mon(P) + ". It is on sale for " + p + "% off. What is the sale price, in dollars?", "Una chaqueta cuesta " + mon(P) + ". Tiene un descuento del " + p + "%. ¿Cuál es el precio rebajado, en dólares?"), v, mon(v)); },
      function () { var c = r(1, 4), d = c + r(2, 4), b = e([2, 3, 4]), k = (c - d) * (c - d) * b; var dv = e([1, 2]); while (k % dv) dv = 1; var a = r(5, 30);
        return num(T("Evaluate: ", "Calcule: ") + a + " − " + b + "(" + c + " − " + d + ")²" + (dv > 1 ? " ÷ " + dv : ""), a - k / dv); }
    ],
    B: [
      function () { var x = r(-6, 9), a = r(2, 5), b = r(-5, 6), c = r(1, 7); while (c === a) c = r(1, 7); var d = a * (x + b) - c * x;
        return num(T("Solve for x: ", "Resuelva: ") + a + "(x" + sg(b) + ") = " + c + "x" + sg(d), x); },
      function () { var a = r(2, 6), k = e([-4, -3, -2, -1, 1, 2, 3, 4, 5, 6, 7, 8]), b = r(1, 9), c = a * k - b, inv = Math.random() < .5;
        var en = inv ? "−" + a + "x + " + b + " < " + neg(-c) : a + "x − " + b + " > " + neg(c), op = inv ? "x > " + neg(k) : "x > " + neg(k);
        return om(T("Solve the inequality: ", "Resuelva la desigualdad: ") + en, [op, "x < " + neg(k), "x > " + neg(-k), "x ≥ " + neg(k + 1)]); },
      function () { var f = e([20, 25, 30, 35]), g = e([5, 6, 8, 10]), n = r(3, 9), t = f + g * n;
        return num(T("A phone plan costs $" + f + " a month plus $" + g + " for each gigabyte of data. Last month the bill was $" + t + ". How many gigabytes were used?", "Un plan de teléfono cuesta $" + f + " al mes más $" + g + " por cada gigabyte de datos. El mes pasado la factura fue de $" + t + ". ¿Cuántos gigabytes se usaron?"), n); }
    ],
    C: [
      function () { var x1 = r(-4, 3), y1 = r(-4, 5), dx = e([2, 3, 4, 6]), dy = r(-9, 9); while (dy === 0 || mcd(dy, dx) === dx) dy = r(-9, 9);
        return num(T("What is the slope of the line through ", "¿Cuál es la pendiente de la recta que pasa por ") + "(" + neg(x1) + ", " + neg(y1) + ")" + T(" and ", " y ") + "(" + neg(x1 + dx) + ", " + neg(y1 + dy) + ")? " + T("Write it as a fraction.", "Escríbala como fracción."), dy / dx, fr(dy, dx)); },
      function () { var m = e([-3, -2, 2, 3, 4]), x0 = e([-3, -2, -1, 1, 2, 3]), y0 = r(-5, 5), b = y0 - m * x0; while (!b) { y0++; b = y0 - m * x0; }
        var f = function (mm, bb) { return "y = " + (mm === 1 ? "" : mm === -1 ? "−" : neg(mm)) + "x" + (bb ? sg(bb) : ""); };
        return om(T("Which is the equation of the line with slope " + neg(m) + " that passes through (" + neg(x0) + ", " + neg(y0) + ")?", "¿Cuál es la ecuación de la recta de pendiente " + neg(m) + " que pasa por (" + neg(x0) + ", " + neg(y0) + ")?"),
          [f(m, b), f(m, y0 + m * x0), f(-m, b), f(m, -b), f(m, y0), f(m, x0 - y0), f(-m, -b)]); },
      function () { var x = r(-3, 6), y = r(-4, 5), a = r(1, 3), b = r(1, 4);
        return par(T("Solve the system. Write the answer as (x, y): ", "Resuelva el sistema. Escriba la respuesta como (x, y): ") + "<br>" + a + "x + " + b + "y = " + neg(a * x + b * y) + "<br>x − y = " + neg(x - y), x, y); }
    ],
    D: [
      function () { var a = r(1, 3), b = r(1, 6), c = r(-5, 5), k = r(1, 4);
        return num("f(x) = " + (a === 1 ? "" : a) + "x² − " + b + "x" + (c ? sg(c) : "") + ". " + T("Find f(−" + k + ").", "Halle f(−" + k + ")."), a * k * k + b * k + c); },
      function () { var a = r(2, 4), b = r(-5, 5), k = r(-3, 3); while (k === 0) k = r(-3, 3);
        return num("f(x) = " + a + "x" + sg(b) + T(" and ", " y ") + "g(x) = x². " + T("Find (f ∘ g)(" + neg(k) + "), that is, f(g(" + neg(k) + ")).", "Halle (f ∘ g)(" + neg(k) + "), es decir, f(g(" + neg(k) + "))."), a * k * k + b); },
      function () { var a = e([2, 3, 4, 5]), b = r(-9, 9), x = r(-4, 8);
        return num("f(x) = " + a + "x" + sg(b) + ". " + T("Find f⁻¹(" + neg(a * x + b) + "), the value of the inverse function.", "Halle f⁻¹(" + neg(a * x + b) + "), el valor de la función inversa."), x); }
    ],
    E: [
      function () { var a = r(2, 4), b = r(2, 3), c = r(1, 5), d = r(1, 6);
        return num(T("Simplify and write only the exponent n: ", "Simplifique y escriba solo el exponente n: ") + "(x" + sup(a) + ")" + sup(b) + " · x" + sup(c) + " ÷ x" + sup(d) + " = xⁿ", a * b + c - d); },
      function () { var a = r(1, 7), b = r(1, 7); while (a === b) b = r(1, 7);
        var f = function (p, q) { return "x²" + (p ? (p > 0 ? " + " : " − ") + (Math.abs(p) === 1 ? "" : Math.abs(p)) + "x" : "") + sg(q); };
        return om(T("Multiply: ", "Multiplique: ") + "(x + " + a + ")(x − " + b + ")", [f(a - b, -a * b), f(a + b, -a * b), f(a - b, a * b), "x² − " + (a * b)]); },
      function () { var p = r(1, 8), q = r(1, 8); while (p === q) q = r(1, 8); var s = p + q, m = p * q;
        return om(T("Factor: ", "Factorice: ") + "x² − " + s + "x + " + m, ["(x − " + p + ")(x − " + q + ")", "(x + " + p + ")(x + " + q + ")", "(x − " + s + ")(x − 1)", "(x − " + m + ")(x + 1)"]); }
    ],
    F: [
      function () { var p = r(-6, 6), q = r(-6, 6); while (q === p) q = r(-6, 6); var s = -(p + q), m = p * q;
        return lista(T("Solve: ", "Resuelva: ") + "x²" + (s ? (s > 0 ? " + " : " − ") + (Math.abs(s) === 1 ? "" : Math.abs(s)) + "x" : "") + (m ? sg(m) : "") + " = 0. " + T("Write both solutions, separated by a comma.", "Escriba las dos soluciones separadas por una coma."), [p, q].sort(function (a, b) { return a - b; })); },
      function () { var h = r(-5, 5), k = r(-9, 9); while (h === 0) h = r(-5, 5); var b = -2 * h, c = h * h + k;
        return num(T("What is the smallest value of ", "¿Cuál es el valor mínimo de ") + "y = x²" + (b > 0 ? " + " : " − ") + Math.abs(b) + "x" + (c ? sg(c) : "") + "?", k); },
      function () { var t = r(0, 2), a = r(1, 3), b, c;
        if (t === 2) { b = r(7, 9); c = r(1, 3); } else if (t === 1) { var k = r(1, 4); b = 2 * a * k; c = a * k * k; } else { b = r(1, 4); c = b * b + r(1, 6); }
        return num(T("How many real solutions does ", "¿Cuántas soluciones reales tiene ") + (a === 1 ? "" : a) + "x² + " + b + "x + " + c + " = 0" + T(" have?", "?"), t); }
    ],
    G: [
      function () { var a = r(2, 9);
        return om(T("Simplify (x ≠ " + a + "): ", "Simplifique (x ≠ " + a + "): ") + "(x² − " + a * a + ") ÷ (x − " + a + ")", ["x + " + a, "x − " + a, "x + " + a * a, "1 ÷ (x + " + a + ")"]); },
      function () { var x = e([2, 3, 4, 5, 6]), b = r(1, 6), a = x * r(1, 5);
        return num(T("Solve: ", "Resuelva: ") + a + "/x + " + b + " = " + (a / x + b), x); },
      function () { var a = r(1, 6), b = r(1, 9), n = 2 * a + b, g = mcd(n, 2), ok = (n / g) + "/" + (2 / g === 1 ? "x" : "(2x)");
        return om(T("Add: ", "Sume: ") + a + "/x + " + b + "/(2x)", [ok, (a + b) + "/(3x)", (a + b) + "/(2x)", (a * b) + "/(2x²)"]); }
    ],
    H: [
      function () { var k = r(2, 6), m = e([2, 3, 5, 6, 7].filter(function (z) { return z !== k; }));
        return om(T("Simplify: ", "Simplifique: ") + raiz(k * k * m), [k + raiz(m), m + raiz(k), k * m + "", (k * k) + raiz(m)]); },
      function () { var n = r(2, 5), f = Math.random() < .5;
        return f ? num(T("Evaluate: ", "Calcule: ") + (n * n * n) + "<sup>2/3</sup>", n * n) : num(T("Evaluate: ", "Calcule: ") + (n * n) + "<sup>3/2</sup>", n * n * n); },
      function () { var b = r(2, 7), a = r(-5, 9);
        return num(T("Solve: ", "Resuelva: ") + raiz("x" + sg(a)) + " = " + b, b * b - a); }
    ],
    I: [
      function () { var b = e([2, 3, 5, 10]), n = b === 10 ? r(2, 5) : b === 2 ? r(3, 6) : r(2, 4);
        return num(T("Evaluate: ", "Calcule: ") + "log<sub>" + b + "</sub> " + Math.pow(b, n).toLocaleString("en-US"), n); },
      function () { var b = e([2, 3]), n = b === 2 ? r(3, 6) : r(2, 4), k = r(-2, 2);
        return num(T("Solve: ", "Resuelva: ") + b + "<sup>x" + (k ? (k > 0 ? " + " : " − ") + Math.abs(k) : "") + "</sup> = " + Math.pow(b, n), n - k); },
      function () { var P = e([500, 1000, 2000, 1500]), d = e([5, 6, 8, 10]), n = r(2, 4);
        return num(T("An investment of " + mon(P) + " doubles every " + d + " years. How much is it worth after " + d * n + " years, in dollars?", "Una inversión de " + mon(P) + " se duplica cada " + d + " años. ¿Cuánto vale al cabo de " + d * n + " años, en dólares?"), P * Math.pow(2, n), mon(P * Math.pow(2, n))); }
    ],
    J: [
      function () { var t = e([[5, 12, 13], [8, 15, 17], [7, 24, 25], [9, 12, 15], [12, 16, 20]]);
        return num(T("The legs of a right triangle measure " + t[0] + " ft and " + t[1] + " ft. How long is the hypotenuse, in feet?", "Los catetos de un triángulo rectángulo miden " + t[0] + " pies y " + t[1] + " pies. ¿Cuánto mide la hipotenusa, en pies?"), t[2]); },
      function () { var a = r(3, 8), k = e([2, 3, 4]), b = a + r(1, 5);
        return num(T("Two triangles are similar. The sides of the small one are " + a + " in and " + b + " in. In the large one, the side that matches " + a + " in measures " + a * k + " in. How long is the side that matches " + b + " in?", "Dos triángulos son semejantes. Los lados del pequeño miden " + a + " pulg y " + b + " pulg. En el grande, el lado que corresponde a " + a + " pulg mide " + a * k + " pulg. ¿Cuánto mide el lado que corresponde a " + b + " pulg?"), b * k); },
      function () { var t = e([[3, 4, 5], [5, 12, 13], [8, 15, 17], [7, 24, 25]]), q = r(0, 2), nm = ["sin A", "cos A", "tan A"], v = [[t[0], t[2]], [t[1], t[2]], [t[0], t[1]]][q];
        return num(T("In the right triangle ABC, angle C measures 90°, BC = " + t[0] + ", AC = " + t[1] + ", and AB = " + t[2] + ". What is " + nm[q] + "? Write it as a fraction.", "En el triángulo rectángulo ABC, el ángulo C mide 90°, BC = " + t[0] + ", AC = " + t[1] + " y AB = " + t[2] + ". ¿Cuánto vale " + nm[q].replace("sin", "sen") + "? Escríbalo como fracción."), v[0] / v[1], fr(v[0], v[1])); }
    ]
  };
  var ORDEN = "ABCDEFGHIJ".split("");

  /* ---------- reading the answers ---------- */
  function leeNum(t) {
    var s = String(t).trim().replace(/[−–—]/g, "-").replace(/\s+/g, "").replace(/^\$/, "");
    if (/^-?\d{1,3}(,\d{3})+(\.\d+)?$/.test(s)) s = s.replace(/,/g, "");
    var m = s.match(/^(-?\d+(?:\.\d+)?)\/(-?\d+(?:\.\d+)?)$/);
    if (m) return +m[2] === 0 ? null : (+m[1]) / (+m[2]);
    return /^-?(\d+\.?\d*|\.\d+)$/.test(s) ? +s : null;
  }
  function leeLista(t) {
    var s = String(t).replace(/[()]/g, " ").replace(/\b[xy]\s*=/gi, " ").replace(/\b(and|or|y|o)\b/gi, ",").replace(/;/g, ",");
    var p = s.split(",").map(function (z) { return z.trim(); }).filter(Boolean);
    var v = p.map(leeNum); return v.some(function (z) { return z === null; }) ? null : v;
  }
  function igual(a, b) { return Math.abs(a - b) < 1e-6 * Math.max(1, Math.abs(b)) || Math.abs(a - b) < 0.005 && Math.abs(b) >= 1; }
  /* returns: true / false / null (cannot be read) */
  function califica(q, t) {
    if (q.tipo === "om") return t === 0;
    if (q.tipo === "num") { var v = leeNum(t); return v === null ? null : igual(v, q.r); }
    var l = leeLista(t); if (!l) return null;
    if (q.tipo === "par") return l.length === 2 && igual(l[0], q.r[0]) && igual(l[1], q.r[1]);
    if (l.length !== q.r.length) return false;
    var a = l.slice().sort(function (x, y) { return x - y; });
    return a.every(function (z, i) { return igual(z, q.r[i]); });
  }

  /* ---------- the test ---------- */
  var preg = [], resp = [], i = 0, nombre = "";
  function baraja(l) { var c = l.slice(); for (var k = c.length - 1; k > 0; k--) { var j = r(0, k), x = c[k]; c[k] = c[j]; c[j] = x; } return c; }
  function arma() {
    preg = [];
    /* one question of each area per round, three rounds: easier types first */
    [0, 1, 2].forEach(function (ronda) { ORDEN.forEach(function (a) { var q, n = 0; do { q = G[a][ronda](); n++; } while (n < 40 && q.tipo === "om" && new Set(q.o).size !== q.o.length); q.area = a; if (q.tipo === "om") { q.orden = baraja([0, 1, 2, 3]); } preg.push(q); }); });
    resp = preg.map(function () { return null; });
  }
  function ayuda(q) {
    return q.tipo === "om" ? T("Choose one answer.", "Elija una respuesta.") :
      q.tipo === "num" ? T("Type a number. Use / for fractions (3/4) and - for negative numbers.", "Escriba un número. Use / para las fracciones (3/4) y - para los negativos.") :
      q.tipo === "par" ? T("Type x and y separated by a comma, for example: 3, -2", "Escriba x e y separados por una coma; por ejemplo: 3, -2") :
      T("Type the numbers separated by a comma, for example: -2, 5", "Escriba los números separados por una coma; por ejemplo: -2, 5");
  }
  function pinta() {
    var q = preg[i];
    $("d-num").textContent = T("Question ", "Pregunta ") + (i + 1) + T(" of ", " de ") + preg.length;
    $("d-barra").style.width = (100 * i / preg.length) + "%";
    $("d-enun").innerHTML = q.p;
    $("d-ayuda").textContent = ayuda(q);
    $("d-aviso").textContent = "";
    var z = $("d-zona");
    if (q.tipo === "om") {
      z.innerHTML = '<div role="radiogroup" aria-labelledby="d-enun">' + q.orden.map(function (k, n) { return '<label class="opcion"><input type="radio" name="d-op" value="' + k + '"><span>' + q.o[k] + "</span></label>"; }).join("") + "</div>";
    } else {
      z.innerHTML = '<label class="sr" for="d-r">' + T("Your answer", "Su respuesta") + '</label><input id="d-r" class="d-r" type="text" inputmode="text" autocomplete="off" spellcheck="false">';
      $("d-r").addEventListener("keydown", function (ev) { if (ev.key === "Enter") $("d-sig").click(); });
    }
    $("d-sig").textContent = i === preg.length - 1 ? T("Submit and see my results", "Enviar y ver mis resultados") : T("Submit answer", "Enviar respuesta");
    $("d-num").focus();
  }
  function siguiente(nose) {
    var q = preg[i], v = null;
    if (!nose) {
      if (q.tipo === "om") { var c = document.querySelector('input[name="d-op"]:checked'); if (!c) { $("d-aviso").textContent = T("Choose an answer, or press “I don’t know.”", "Elija una respuesta o pulse «No lo sé»."); return; } v = +c.value; }
      else {
        v = $("d-r").value.trim();
        if (!v) { $("d-aviso").textContent = T("Type your answer, or press “I don’t know.”", "Escriba su respuesta o pulse «No lo sé»."); $("d-r").focus(); return; }
        if (califica(q, v) === null) { $("d-aviso").textContent = T("I could not read that answer. ", "No pude leer esa respuesta. ") + ayuda(q); $("d-r").focus(); return; }
      }
    }
    resp[i] = nose ? { nose: true } : { v: v, ok: califica(q, v) };
    i++;
    if (i < preg.length) pinta(); else informe();
  }

  /* ---------- the report ---------- */
  function informe() {
    var por = {}, total = 0;
    ORDEN.forEach(function (a) { por[a] = 0; });
    preg.forEach(function (q, k) { if (resp[k].ok) { por[q.area]++; total++; } });
    var pct = Math.round(100 * total / preg.length);
    var band = pct >= 80 ? T("You look ready for courses like college algebra or general education math (at the City Colleges, Math 118, 125, or 140). Review any area marked below. If you aim higher, study the Road to College lessons on precalculus and trigonometry.", "Parece listo para cursos como álgebra universitaria o matemáticas de educación general (en los City Colleges, Math 118, 125 o 140). Repase las áreas que estén marcadas abajo. Si aspira a más, estudie las lecciones de precálculo y trigonometría de Rumbo al college.")
      : pct >= 55 ? T("You are close. With a few weeks of focused review of the areas marked below, you can aim for college algebra.", "Está cerca. Con unas semanas de repaso de las áreas marcadas abajo, puede aspirar al álgebra universitaria.")
      : pct >= 30 ? T("You have a base, but several areas need study. Follow the plan below, and take the 8-week plan.", "Tiene una base, pero varias áreas necesitan estudio. Siga el plan de abajo y elija el plan de 8 semanas.")
      : T("Before the placement test, study LearnGED Math Levels 3 and 4: they teach almost everything this diagnostic asks. Then take the diagnostic again.", "Antes del examen de ubicación, estudie los Niveles 3 y 4 de Matemáticas de LearnGED: enseñan casi todo lo que pregunta este diagnóstico. Después repita el diagnóstico.");
    var rojas = ORDEN.filter(function (a) { return por[a] <= 1; }), amar = ORDEN.filter(function (a) { return por[a] === 2; });
    var semanas = rojas.length >= 4 || pct < 55 ? 8 : 4;
    function area(a) { return D.areas.filter(function (z) { return z.k === a; })[0]; }
    var h = "", txt = [];
    ORDEN.forEach(function (a) {
      var z = area(a), n = por[a], est = n <= 1 ? "rojo" : n === 2 ? "amarillo" : "verde";
      var et = n <= 1 ? T("Study", "Estudiar") : n === 2 ? T("Review", "Repasar") : T("Ready", "Listo");
      var lec = n === 3 ? "" : '<ul class="d-lec">' + z.lecciones.map(function (l) { return '<li><a href="' + l.h + '">' + l.t + "</a></li>"; }).join("") + "</ul>";
      h += '<li class="d-area ' + est + '"><span class="d-sem" aria-hidden="true"></span><div><strong>' + z.nombre + '</strong> <span class="d-et">' + et + " · " + n + T(" of 3", " de 3") + "</span>" + lec + "</div></li>";
      txt.push((n <= 1 ? "[" + T("STUDY", "ESTUDIAR") + "] " : n === 2 ? "[" + T("REVIEW", "REPASAR") + "] " : "[" + T("READY", "LISTO") + "] ") + z.nombre + " (" + n + "/3)" + (n === 3 ? "" : "\n" + z.lecciones.map(function (l) { return "   - " + l.t + ": https://www.learnged.com" + l.h; }).join("\n")));
    });
    var fecha = new Date().toLocaleDateString(ES ? "es-US" : "en-US", { year: "numeric", month: "long", day: "numeric" });
    $("d-meta").textContent = (nombre ? nombre + " · " : "") + fecha;
    $("d-total").textContent = total + T(" of ", " de ") + preg.length + " (" + pct + "%)";
    $("d-band").textContent = band;
    $("d-areas").innerHTML = h;
    var planH = semanas === 8 ? D.plan8 : D.plan4;
    $("d-semanas").innerHTML = T("Suggested pace: the <a href=\"" + planH + "\">" + semanas + "-week plan</a>. Start with the areas marked “Study,” in the order shown.", "Ritmo sugerido: el <a href=\"" + planH + "\">plan de " + semanas + " semanas</a>. Empiece por las áreas marcadas «Estudiar», en el orden en que aparecen.");
    /* question by question */
    $("d-detalle").innerHTML = preg.map(function (q, k) {
      var rr = resp[k], su = rr.nose ? T("I don’t know", "No lo sé") : q.tipo === "om" ? q.o[rr.v] : esc(rr.v);
      return '<tr><td>' + (k + 1) + "</td><td>" + q.p + "</td><td>" + su + "</td><td>" + q.txt + "</td><td>" + (rr.ok ? "✓" : "✗") + "</td></tr>";
    }).join("");
    /* text for the email and the copy */
    var asunto = T("LearnGED math diagnostic", "Diagnóstico de matemáticas de LearnGED") + (nombre ? " · " + nombre : "");
    var cuerpo = asunto + "\n" + fecha + "\n\n" + T("Result: ", "Resultado: ") + total + "/" + preg.length + " (" + pct + "%)\n" + band + "\n\n" +
      T("My study plan, area by area:", "Mi plan de estudio, área por área:") + "\n" + txt.join("\n") + "\n\n" + T("Suggested pace: ", "Ritmo sugerido: ") + T(semanas + "-week plan", "plan de " + semanas + " semanas") + " (https://www.learnged.com" + planH + ")\n\n" +
      T("This is not an ALEKS score; it is a practice diagnostic from LearnGED.", "Esto no es un puntaje de ALEKS; es un diagnóstico de práctica de LearnGED.");
    window._diagTexto = cuerpo;
    function correo() { var a = $("d-correo").value.trim(); $("d-mail").href = "mailto:" + encodeURIComponent(a).replace(/%40/g, "@") + "?subject=" + encodeURIComponent(asunto) + "&body=" + encodeURIComponent(cuerpo); }
    $("d-correo").addEventListener("input", correo); correo();
    try { localStorage.setItem("learnged-diagnostico", JSON.stringify({ fecha: fecha, pct: pct })); } catch (e) { }
    $("d-prueba").hidden = true; $("d-res").hidden = false; $("d-res-t").focus(); window.scrollTo(0, 0);
  }

  /* ---------- buttons ---------- */
  try { var prev = JSON.parse(localStorage.getItem("learnged-diagnostico") || "null"); if (prev) { $("d-previo").hidden = false; $("d-previo").textContent = T("Your last diagnostic on this computer: " + prev.pct + "% (" + prev.fecha + ").", "Su último diagnóstico en esta computadora: " + prev.pct + "% (" + prev.fecha + ")."); } } catch (e) { }
  $("d-empezar").addEventListener("click", function () { nombre = $("d-nombre").value.trim(); arma(); i = 0; $("d-inicio").hidden = true; $("d-prueba").hidden = false; pinta(); });
  $("d-sig").addEventListener("click", function () { siguiente(false); });
  $("d-nose").addEventListener("click", function () { siguiente(true); });
  $("d-imprimir").addEventListener("click", function () { window.print(); });
  $("d-copiar").addEventListener("click", function () {
    var t = window._diagTexto, est = $("d-copia");
    function manual() { var a = $("d-copia-manual"); a.hidden = false; a.value = t; a.focus(); a.select(); est.textContent = T("Select the text in the box and copy it.", "Seleccione el texto del recuadro y cópielo."); }
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(t).then(function () { est.textContent = T("Plan copied. You can paste it into an email or a document.", "Plan copiado. Puede pegarlo en un correo o un documento."); }, manual); else manual();
  });
  $("d-otra").addEventListener("click", function () { $("d-res").hidden = true; $("d-inicio").hidden = false; window.scrollTo(0, 0); });
  window._diag = { G: G, califica: califica, leeNum: leeNum, preg: function () { return preg; }, siguiente: siguiente };   // for automatic tests
})();
