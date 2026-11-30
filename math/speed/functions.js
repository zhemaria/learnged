/* LearnGED · Speed practice bank: functions and graphs (Level 4). Port of GEDparaHispanos math/fast_graficas. CC BY-NC-SA 4.0 */
(function () {
  'use strict';
  var S = SPD, T = S.T, rnd = S.rnd, pick = S.pick, sg = S.sg, par = S.par, M = S.MENOS, fr = S.fr, $$ = S.dinero;
  function lec(n) { return T('lesson-' + n + '.html', 'leccion-' + n + '.html'); }
  function pra(n) { return T('practice-' + n + '.html', 'practica-' + n + '.html'); }
  var x = '<i>x</i>';
  function nz(a, b) { var v; do { v = rnd(a, b); } while (!v); return v; }
  function lin(m, b, v) { v = v || x; var s = m === 1 ? v : m === -1 ? M + v : sg(m) + v; return s + (b ? (b < 0 ? ' ' + M + ' ' + Math.abs(b) : ' + ' + b) : ''); }
  function poli(a, b, c) {
    var t = [];
    if (a) t.push((a === 1 ? '' : a === -1 ? M : sg(a)) + x + '²');
    if (b) t.push((t.length ? (b < 0 ? ' ' + M + ' ' : ' + ') : (b < 0 ? M : '')) + (Math.abs(b) === 1 ? '' : Math.abs(b)) + x);
    if (c) t.push((t.length ? (c < 0 ? ' ' + M + ' ' : ' + ') : (c < 0 ? M : '')) + Math.abs(c));
    return t.join('') || '0';
  }
  /* coordinate plane −6..6 with a line through two lattice points */
  function plano(cuerpo) {
    var s = '<svg viewBox="0 0 260 260" width="260" height="260" role="img" aria-label="' + T('Graph on the coordinate plane', 'Gráfica en el plano cartesiano') + '"><g font-family="Segoe UI,Arial" font-size="11" fill="#1f2933">';
    for (var i = -6; i <= 6; i++) { var p = 130 + i * 20; s += '<line x1="' + p + '" y1="10" x2="' + p + '" y2="250" stroke="' + (i ? '#e3e8ec' : '#1f2933') + '"/><line x1="10" y1="' + p + '" x2="250" y2="' + p + '" stroke="' + (i ? '#e3e8ec' : '#1f2933') + '"/>'; if (i && i % 2 === 0) s += '<text x="' + p + '" y="144" text-anchor="middle">' + sg(i) + '</text><text x="124" y="' + (130 - i * 20 + 4) + '" text-anchor="end">' + sg(i) + '</text>'; }
    return s + cuerpo + '</g></svg>';
  }
  function X(v) { return 130 + v * 20; } function Y(v) { return 130 - v * 20; }
  function tabla(xs, ys) { return '<table><tr><th scope="row">' + x + '</th>' + xs.map(function (v) { return '<td>' + v + '</td>'; }).join('') + '</tr><tr><th scope="row"><i>y</i></th>' + ys.map(function (v) { return '<td>' + v + '</td>'; }).join('') + '</tr></table>'; }

  /* 1 · Evaluate */
  function genEval() {
    var t = rnd(0, 2), v = rnd(-5, 5);
    if (t === 0) { var m = nz(-6, 6), b = rnd(-10, 10), r = m * v + b;
      return S.armar('eval', T('If f(x) = ' + lin(m, b) + ', what is f(' + sg(v) + ')?', 'Si f(x) = ' + lin(m, b) + ', ¿cuánto vale f(' + sg(v) + ')?'), '', sg(r),
        [sg(m * -v + b), sg(m + v + b), sg(r + m), sg(-r)], ['f(' + sg(v) + ') = ' + sg(m) + ' × ' + par(v) + (b < 0 ? ' ' + M + ' ' + Math.abs(b) : b ? ' + ' + b : '') + ' = ' + sg(r) + '.']); }
    if (t === 1) { var a = pick([1, 2, -1, 3]), b2 = rnd(-5, 5), c = rnd(-9, 9), r2 = a * v * v + b2 * v + c;
      return S.armar('eval', T('If f(x) = ' + poli(a, b2, c) + ', what is f(' + sg(v) + ')?', 'Si f(x) = ' + poli(a, b2, c) + ', ¿cuánto vale f(' + sg(v) + ')?'), '', sg(r2),
        [sg(-a * v * v + b2 * v + c), sg(a * 2 * v + b2 * v + c), sg(r2 + 2), sg(a * v * v - b2 * v + c)], [T('Put ', 'Se sustituye ') + par(v) + T(' in place of x; square it first: ', ' en lugar de x; primero el cuadrado: ') + par(v) + '² = ' + (v * v) + '.', 'f(' + sg(v) + ') = ' + sg(r2) + '.']); }
    var fijo = pick([20, 25, 30]), hora = pick([8, 10, 12]), h = rnd(2, 8);
    return S.armar('eval', T('Renting a bike costs f(h) = ' + fijo + ' + ' + hora + 'h dollars, where h is the number of hours. How much do <strong>' + h + ' hours</strong> cost?', 'Rentar una bicicleta cuesta f(h) = ' + fijo + ' + ' + hora + 'h dólares, donde h es el número de horas. ¿Cuánto cuestan <strong>' + h + ' horas</strong>?'), '', $$(fijo + hora * h),
      [$$((fijo + hora) * h), $$(hora * h), $$(fijo + hora + h)], ['f(' + h + ') = ' + fijo + ' + ' + hora + ' × ' + h + ' = ' + $$(fijo + hora * h) + '.']);
  }

  /* 2 · Linear functions */
  function genLineal() {
    var t = rnd(0, 2);
    if (t === 0) { var x1 = rnd(-5, 2), y1 = rnd(-5, 5), dx = rnd(1, 4), dy = nz(-6, 6), x2 = x1 + dx, y2 = y1 + dy;
      return S.armar('lineal', T('What is the <strong>slope</strong> of the line through (' + sg(x1) + ', ' + sg(y1) + ') and (' + sg(x2) + ', ' + sg(y2) + ')?', '¿Cuál es la <strong>pendiente</strong> de la recta que pasa por (' + sg(x1) + ', ' + sg(y1) + ') y (' + sg(x2) + ', ' + sg(y2) + ')?'), '', fr(dy, dx),
        [fr(dx, dy), fr(-dy, dx), fr(y2 + y1, x2 + x1 || 1), fr(dy + 1, dx)], ['m = (y₂ − y₁) ÷ (x₂ − x₁) = (' + sg(y2) + ' − ' + par(y1) + ') ÷ (' + sg(x2) + ' − ' + par(x1) + ') = ' + sg(dy) + ' ÷ ' + dx + ' = ' + fr(dy, dx) + '.']); }
    if (t === 1) { var m = nz(-5, 5), b = rnd(-8, 8);
      var qq = Math.random() < 0.5;
      return S.armar('lineal', qq ? T('In y = ' + lin(m, b) + ', what is the <strong>slope</strong>?', 'En y = ' + lin(m, b) + ', ¿cuál es la <strong>pendiente</strong>?') : T('In y = ' + lin(m, b) + ', what is the <strong>y-intercept</strong>?', 'En y = ' + lin(m, b) + ', ¿cuál es el <strong>corte con el eje y</strong>?'), '',
        qq ? sg(m) : sg(b), qq ? [sg(b), sg(-m), sg(m + 1)] : [sg(m), sg(-b), sg(b + 1)], [T('In y = mx + b, m is the slope and b is the y-intercept: ', 'En y = mx + b, m es la pendiente y b el corte con el eje y: ') + 'm = ' + sg(m) + ', b = ' + sg(b) + '.']); }
    var mm = pick([[1, 1], [2, 1], [-1, 1], [1, 2], [-2, 1], [3, 1], [-1, 2], [1, 3]]), bb = rnd(-3, 3), num = mm[0], den = mm[1];
    var xa = -4, ya = bb + num * xa / den; if (ya !== Math.round(ya)) xa = -2 * den, ya = bb + num * xa / den;
    var xb = 4, yb = bb + num * xb / den; if (yb !== Math.round(yb)) xb = 2 * den, yb = bb + num * xb / den;
    var l = '<line x1="' + X(xa - 2) + '" y1="' + Y(ya - 2 * num / den) + '" x2="' + X(xb + 2) + '" y2="' + Y(yb + 2 * num / den) + '" stroke="#1565c0" stroke-width="3"/><circle cx="' + X(0) + '" cy="' + Y(bb) + '" r="4" fill="#1565c0"/><circle cx="' + X(den) + '" cy="' + Y(bb + num) + '" r="4" fill="#1565c0"/>';
    return S.armar('lineal', T('What is the <strong>equation</strong> of the line in the graph?', '¿Cuál es la <strong>ecuación</strong> de la recta de la gráfica?'), '', 'y = ' + (den === 1 ? lin(num, bb) : fr(num, den) + x + (bb ? (bb < 0 ? ' ' + M + ' ' + Math.abs(bb) : ' + ' + bb) : '')),
      ['y = ' + (den === 1 ? lin(-num, bb) : fr(-num, den) + x + (bb ? (bb < 0 ? ' ' + M + ' ' + Math.abs(bb) : ' + ' + bb) : '')), 'y = ' + lin(den === 1 ? num : den * Math.sign(num), -bb || 1), 'y = ' + (den === 1 ? lin(bb || 2, num) : lin(den, bb)), 'y = ' + lin(num + 1, bb)],
      [T('It crosses the y-axis at ', 'Corta el eje y en ') + sg(bb) + ': b = ' + sg(bb) + '.', T('From one marked point to the other, it goes ', 'De un punto marcado al otro, ') + (num > 0 ? T('up ', 'sube ') : T('down ', 'baja ')) + Math.abs(num) + T(' and right ', ' y avanza ') + den + ' → m = ' + fr(num, den) + '.'], { fig: plano(l) });
  }

  /* 3 · Tables */
  function genTabla() {
    var t = rnd(0, 2), m = nz(-4, 5), b = rnd(-6, 6), xs = [0, 1, 2, 3, 4], ys = xs.map(function (v) { return m * v + b; });
    if (t === 0) { var k = rnd(1, 4), vis = ys.map(function (v, i) { return i === k ? '?' : sg(v); });
      return S.armar('tabla', T('The table shows a linear function. What is the missing value?', 'La tabla muestra una función lineal. ¿Cuál es el valor que falta?'), '', sg(ys[k]),
        [sg(ys[k] + m), sg(ys[k] - 1), sg(ys[k - 1] + 1), sg(-ys[k])], [T('Each time x goes up 1, y changes by ', 'Cada vez que x sube 1, y cambia ') + sg(m) + '.', sg(ys[k - 1]) + (m < 0 ? ' ' + M + ' ' + Math.abs(m) : ' + ' + m) + ' = ' + sg(ys[k]) + '.'], { fig: tabla(xs, vis) }); }
    var tipo = rnd(0, 2), ys2;
    if (tipo === 0) ys2 = ys; else if (tipo === 1) { var a = pick([1, 2, -1]); ys2 = xs.map(function (v) { return a * v * v + b; }); } else { var base = pick([2, 3]); ys2 = xs.map(function (v) { return Math.pow(base, v); }); }
    var L = T('Linear', 'Lineal'), Q2 = T('Quadratic', 'Cuadrática'), E = T('Exponential', 'Exponencial'), N = T('It is not a function', 'No es una función'), ok = [L, Q2, E][tipo];
    var por = tipo === 0 ? T('The y-values change by the same amount each time (' + sg(m) + '): linear.', 'Los valores de y cambian siempre en la misma cantidad (' + sg(m) + '): lineal.') : tipo === 1 ? T('The differences change, but the differences of the differences are constant: quadratic.', 'Las diferencias cambian, pero las diferencias de las diferencias son constantes: cuadrática.') : T('Each y-value is multiplied by the same number: exponential.', 'Cada valor de y se multiplica por el mismo número: exponencial.');
    return S.armar('tabla', T('What kind of function does the table show?', '¿Qué tipo de función muestra la tabla?'), '', ok, [L, Q2, E, N].filter(function (z) { return z !== ok; }), [por], { fig: tabla(xs, ys2.map(sg)), fijo: [L, Q2, E, N] });
  }

  /* 4 · Quadratic functions */
  function genCuad() {
    var h = rnd(-3, 3), k = rnd(-4, 3), a = pick([1, -1]), pts = [];
    for (var v = -6; v <= 6; v += 0.25) { var yv = a * (v - h) * (v - h) + k; if (yv >= -6.5 && yv <= 6.5) pts.push(X(v) + ',' + Y(yv)); }
    var g = '<polyline points="' + pts.join(' ') + '" fill="none" stroke="#ad1457" stroke-width="3"/><circle cx="' + X(h) + '" cy="' + Y(k) + '" r="4" fill="#ad1457"/>';
    if (Math.random() < 0.5) return S.armar('cuad', T('What are the coordinates of the <strong>vertex</strong> of the parabola?', '¿Cuáles son las coordenadas del <strong>vértice</strong> de la parábola?'), '', '(' + sg(h) + ', ' + sg(k) + ')',
      ['(' + sg(k) + ', ' + sg(h) + ')', '(' + sg(-h) + ', ' + sg(k) + ')', '(' + sg(h) + ', ' + sg(-k) + ')', '(0, ' + sg(a * h * h + k) + ')'], [T('The vertex is the turning point of the parabola: (', 'El vértice es el punto donde la parábola cambia de dirección: (') + sg(h) + ', ' + sg(k) + ').', a > 0 ? T('It opens up, so it is a minimum.', 'Abre hacia arriba, así que es un mínimo.') : T('It opens down, so it is a maximum.', 'Abre hacia abajo, así que es un máximo.')], { fig: plano(g) });
    var ok = a > 0 ? T('Minimum value: ', 'Valor mínimo: ') + sg(k) : T('Maximum value: ', 'Valor máximo: ') + sg(k);
    return S.armar('cuad', T('What is the maximum or minimum value of the function in the graph?', '¿Cuál es el valor máximo o mínimo de la función de la gráfica?'), '', ok,
      [(a > 0 ? T('Maximum value: ', 'Valor máximo: ') : T('Minimum value: ', 'Valor mínimo: ')) + sg(k), (a > 0 ? T('Minimum value: ', 'Valor mínimo: ') : T('Maximum value: ', 'Valor máximo: ')) + sg(h), (a > 0 ? T('Minimum value: ', 'Valor mínimo: ') : T('Maximum value: ', 'Valor máximo: ')) + sg(-k)],
      [T('The maximum or minimum value is the y-coordinate of the vertex: ', 'El valor máximo o mínimo es la coordenada y del vértice: ') + sg(k) + '.'], { fig: plano(g) });
  }

  /* 5 · Domain, range, and what a function is */
  function genDominio() {
    var t = rnd(0, 2);
    if (t === 0) { var xs = [], ys = []; while (xs.length < 4) { var a = rnd(-5, 6); if (xs.indexOf(a) < 0) xs.push(a); } for (var i = 0; i < 4; i++) ys.push(rnd(-5, 9));
      var D = '{' + xs.slice().sort(function (p, q) { return p - q; }).map(sg).join(', ') + '}', R = '{' + ys.filter(function (v, i) { return ys.indexOf(v) === i; }).sort(function (p, q) { return p - q; }).map(sg).join(', ') + '}';
      var rel = '{' + xs.map(function (v, i) { return '(' + sg(v) + ', ' + sg(ys[i]) + ')'; }).join(', ') + '}';
      return S.armar('dom', T('What is the <strong>domain</strong> of the relation?', '¿Cuál es el <strong>dominio</strong> de la relación?'), rel, D, [R, '{' + xs.concat(ys).filter(function (v, i, s) { return s.indexOf(v) === i; }).sort(function (p, q) { return p - q; }).map(sg).join(', ') + '}', '{' + sg(Math.min.apply(null, xs)) + ', ' + sg(Math.max.apply(null, xs)) + '}'],
        [T('The domain is the set of x-values (the first number of each pair); the range is the set of y-values.', 'El dominio es el conjunto de valores de x (el primer número de cada par); el rango, el de los valores de y.')]); }
    if (t === 1) { var v1 = rnd(-4, 4), es = Math.random() < 0.5, prs = [[v1, rnd(-5, 5)], [v1 + 1, rnd(-5, 5)], [v1 + 2, rnd(-5, 5)], [es ? v1 + 3 : v1, rnd(-5, 5)]];
      if (!es && prs[3][1] === prs[0][1]) prs[3][1]++;
      var rel2 = '{' + prs.map(function (p) { return '(' + sg(p[0]) + ', ' + sg(p[1]) + ')'; }).join(', ') + '}', SI = T('Yes: each x has only one y', 'Sí: cada x tiene una sola y'), NO = T('No: an x-value has two different y-values', 'No: un valor de x tiene dos valores de y');
      return S.armar('dom', T('Is the relation a <strong>function</strong>?', '¿La relación es una <strong>función</strong>?'), rel2, es ? SI : NO, [es ? NO : SI, T('No: a y-value repeats', 'No: se repite un valor de y'), T('Yes: it has four pairs', 'Sí: tiene cuatro pares')],
        [es ? T('No x-value repeats with a different y: it is a function.', 'Ningún valor de x se repite con otra y: es función.') : T('x = ' + sg(v1) + ' goes with two different y-values: it is not a function.', 'x = ' + sg(v1) + ' va con dos valores distintos de y: no es función.'), T('A repeated y-value is allowed.', 'Que se repita un valor de y está permitido.')], { fijo: [SI, NO, T('No: a y-value repeats', 'No: se repite un valor de y'), T('Yes: it has four pairs', 'Sí: tiene cuatro pares')] }); }
    var c = rnd(-5, 5), a2 = pick([1, -1]);
    var RR = a2 > 0 ? 'y ≥ ' + sg(c) : 'y ≤ ' + sg(c);
    return S.armar('dom', T('What is the <strong>range</strong> of f(x) = ' + poli(a2, 0, c) + '?', '¿Cuál es el <strong>rango</strong> de f(x) = ' + poli(a2, 0, c) + '?'), '', RR,
      [a2 > 0 ? 'y ≤ ' + sg(c) : 'y ≥ ' + sg(c), T('All real numbers', 'Todos los números reales'), (a2 > 0 ? 'y ≥ ' : 'y ≤ ') + sg(-c)], [T('The vertex is (0, ', 'El vértice es (0, ') + sg(c) + T(') and the parabola opens ', ') y la parábola abre hacia ') + (a2 > 0 ? T('up', 'arriba') : T('down', 'abajo')) + '.', T('So the y-values are ', 'Así que los valores de y son ') + RR + T('. The domain is all real numbers.', '. El dominio son todos los números reales.')]);
  }

  S.iniciar({
    todo: T('All five categories', 'Las cinco categorías'),
    orden: ['eval', 'lineal', 'tabla', 'cuad', 'dom'],
    cats: {
      eval: { id: T('evaluate', 'evaluar'), nombre: T('Evaluate', 'Evaluar'), desc: T('f(a) in formulas and situations', 'f(a) en fórmulas y situaciones'), color: '#1565c0', gen: genEval, tiempo: 45,
        consejo: T('Replace x with the number in parentheses, and follow the order of operations.', 'Reemplace x por el número entre paréntesis y siga el orden de las operaciones.'), lec: lec('7-2'), inter: pra('7-2') },
      lineal: { id: T('linear', 'lineal'), nombre: T('Linear functions', 'Funciones lineales'), desc: T('Slope, intercept, equation from a graph', 'Pendiente, corte, ecuación desde la gráfica'), color: '#6a1b9a', gen: genLineal, tiempo: 70,
        consejo: T('Slope = rise ÷ run. In y = mx + b, b is where the line crosses the y-axis.', 'Pendiente = lo que sube ÷ lo que avanza. En y = mx + b, b es donde la recta corta el eje y.'), lec: lec('1-3'), inter: pra('1-3') },
      tabla: { id: T('tables', 'tablas'), nombre: T('Tables', 'Tablas'), desc: T('Missing values and kinds of functions', 'Valores que faltan y tipos de funciones'), color: '#00695c', gen: genTabla, tiempo: 60,
        consejo: T('Same difference: linear. Same ratio: exponential. Constant second differences: quadratic.', 'Misma diferencia: lineal. Misma razón: exponencial. Segundas diferencias constantes: cuadrática.'), lec: lec('7-3'), inter: pra('7-3') },
      cuad: { id: T('quadratic', 'cuadratica'), nombre: T('Quadratic graphs', 'Gráficas cuadráticas'), desc: T('Vertex, maximum, minimum', 'Vértice, máximo, mínimo'), color: '#ad1457', gen: genCuad, tiempo: 45,
        consejo: T('The vertex is the turning point. Its y-coordinate is the maximum (opens down) or minimum (opens up).', 'El vértice es el punto de giro. Su coordenada y es el máximo (abre hacia abajo) o el mínimo (abre hacia arriba).'), lec: lec('8-1'), inter: pra('8-1') },
      dom: { id: T('domain-range', 'dominio-rango'), nombre: T('Domain and range', 'Dominio y rango'), desc: T('And when a relation is a function', 'Y cuándo una relación es función'), color: '#5C3900', gen: genDominio, tiempo: 60,
        consejo: T('Domain: the x-values. Range: the y-values. In a function, each x has exactly one y.', 'Dominio: los valores de x. Rango: los valores de y. En una función, cada x tiene exactamente una y.'), lec: lec('7-2'), inter: pra('7-2') }
    }
  });
})();
