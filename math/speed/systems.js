/* LearnGED · Speed practice bank: systems of equations (Level 4). Port of GEDparaHispanos math/fast_sistemas. CC BY-NC-SA 4.0 */
(function () {
  'use strict';
  var S = SPD, T = S.T, rnd = S.rnd, pick = S.pick, sg = S.sg, par = S.par, M = S.MENOS;
  function lec(n) { return T('lesson-' + n + '.html', 'leccion-' + n + '.html'); }
  function pra(n) { return T('practice-' + n + '.html', 'practica-' + n + '.html'); }
  var x = '<i>x</i>', y = '<i>y</i>', Q = T('Solve the system.', 'Resuelva el sistema.');
  function nz(a, b) { var v; do { v = rnd(a, b); } while (!v); return v; }
  function term(c, v, primero) { if (!c) return ''; var s = c < 0 ? (primero ? M : ' ' + M + ' ') : (primero ? '' : ' + '); return s + (Math.abs(c) === 1 ? '' : Math.abs(c)) + v; }
  function ec(a, b, c) { return (term(a, x, true) + term(b, y, !a)) + ' = ' + sg(c); }
  function sis(e1, e2) { return '<span style="display:inline-block;text-align:left;line-height:1.5">' + e1 + '<br>' + e2 + '</span>'; }
  function pt(p, q) { return '(' + sg(p) + ', ' + sg(q) + ')'; }
  function malos(p, q) { return [pt(q, p), pt(-p, q), pt(p, -q), pt(p + 1, q), pt(p, q - 1)]; }

  /* 1 · Substitution */
  function genSust() {
    var px = rnd(-6, 6), py = rnd(-6, 8), m = nz(-4, 4), b = py - m * px, a = nz(-5, 5), c = nz(-5, 5), d = a * px + c * py;
    var e1 = y + ' = ' + term(m, x, true) + (b ? (b < 0 ? ' ' + M + ' ' + Math.abs(b) : ' + ' + b) : '');
    return S.armar('sust', Q, sis(e1, ec(a, c, d)), pt(px, py), malos(px, py),
      [T('Substitute y in the second equation: ', 'Se sustituye y en la segunda ecuación: ') + term(a, x, true) + ' + ' + par(c) + '(' + term(m, x, true) + (b < 0 ? ' ' + M + ' ' + Math.abs(b) : ' + ' + b) + ') = ' + sg(d) + '.',
       T('Solve: ', 'Se resuelve: ') + x + ' = ' + sg(px) + T('; then ', '; después ') + y + ' = ' + sg(m) + '(' + sg(px) + ') ' + (b < 0 ? M + ' ' + Math.abs(b) : '+ ' + b) + ' = ' + sg(py) + '.']);
  }

  /* 2 · Elimination by adding or subtracting */
  function genElim() {
    var px = rnd(-6, 6), py = rnd(-6, 6), a1 = nz(-5, 5), a2 = nz(-5, 5), b = nz(1, 5), opuesto = Math.random() < 0.5, b2 = opuesto ? -b : b;
    if (a1 === (opuesto ? -a2 : a2)) a2 += a2 > 0 ? 1 : -1;
    var c1 = a1 * px + b * py, c2 = a2 * px + b2 * py;
    return S.armar('elim', Q, sis(ec(a1, b, c1), ec(a2, b2, c2)), pt(px, py), malos(px, py),
      [(opuesto ? T('The y terms are opposites: add the equations. ', 'Los términos en y son opuestos: se suman las ecuaciones. ') + term(a1 + a2, x, true) + ' = ' + sg(c1 + c2) : T('The y terms are equal: subtract the equations. ', 'Los términos en y son iguales: se restan las ecuaciones. ') + term(a1 - a2, x, true) + ' = ' + sg(c1 - c2)) + ' → ' + x + ' = ' + sg(px) + '.',
       T('Substitute in the first equation: ', 'Se sustituye en la primera: ') + y + ' = ' + sg(py) + '.']);
  }

  /* 3 · Elimination by multiplying */
  function genMult() {
    var px = rnd(-5, 5), py = rnd(-5, 5), a1 = nz(1, 4), b1 = nz(-4, 4), k = pick([2, 3, -2]), a2 = a1 * k + (Math.random() < 0.5 ? 0 : 0), b2 = nz(-5, 5);
    if (b2 === b1 * k) b2 += 1; if (!b2) b2 = 2;
    var c1 = a1 * px + b1 * py, c2 = a2 * px + b2 * py;
    return S.armar('mult', Q, sis(ec(a1, b1, c1), ec(a2, b2, c2)), pt(px, py), malos(px, py),
      [T('Multiply the first equation by ', 'Se multiplica la primera ecuación por ') + sg(k) + ': ' + ec(a1 * k, b1 * k, c1 * k) + '.', T('Subtract it from the second: ', 'Se resta de la segunda: ') + term(b2 - b1 * k, y, true) + ' = ' + sg(c2 - c1 * k) + ' → ' + y + ' = ' + sg(py) + T('; then ', '; después ') + x + ' = ' + sg(px) + '.']);
  }

  /* 4 · How many solutions? */
  function genTipo() {
    var t = rnd(0, 2), a = nz(-5, 5), b = nz(-5, 5), c = rnd(-10, 10), k = pick([2, 3, -2]), e1 = ec(a, b, c), e2, ok;
    var UNA = T('Exactly one solution', 'Una sola solución'), NIN = T('No solution (parallel lines)', 'Ninguna solución (rectas paralelas)'), INF = T('Infinitely many solutions (the same line)', 'Infinitas soluciones (la misma recta)');
    if (t === 0) { e2 = ec(a * k, b * k, c * k + pick([3, -4, 5])); ok = NIN; }
    else if (t === 1) { e2 = ec(a * k, b * k, c * k); ok = INF; }
    else { var a2 = nz(-5, 5), b2 = nz(-5, 5); if (a2 * b === a * b2) a2 += 1; if (!a2) a2 = 3; e2 = ec(a2, b2, rnd(-10, 10)); ok = UNA; }
    return S.armar('tipo', T('How many solutions does the system have?', '¿Cuántas soluciones tiene el sistema?'), sis(e1, e2), ok, [UNA, NIN, INF, T('Two solutions', 'Dos soluciones')].filter(function (z) { return z !== ok; }),
      [ok === UNA ? T('The x and y coefficients are not proportional: the lines cross at one point.', 'Los coeficientes de x y de y no son proporcionales: las rectas se cortan en un punto.') : T('The second equation has the coefficients of the first multiplied by ', 'La segunda ecuación tiene los coeficientes de la primera multiplicados por ') + sg(k) + (ok === INF ? T(', and the constant too: it is the same line.', ', y la constante también: es la misma recta.') : T(', but not the constant: parallel lines that never meet.', ', pero no la constante: rectas paralelas que nunca se cortan.')),
       T('Two lines can never meet at exactly two points.', 'Dos rectas nunca pueden cortarse en exactamente dos puntos.')], { fijo: [UNA, NIN, INF, T('Two solutions', 'Dos soluciones')] });
  }

  /* 5 · Is it a solution? */
  function genEsSol() {
    var px = rnd(-6, 6), py = rnd(-6, 6), a1 = nz(-4, 4), b1 = nz(-4, 4), a2 = nz(-4, 4), b2 = nz(-4, 4);
    if (a1 * b2 === a2 * b1) b2 += 1; if (!b2) b2 = 2;
    var c1 = a1 * px + b1 * py, c2 = a2 * px + b2 * py;
    if (Math.random() < 0.5) {
      var cands = malos(px, py).filter(function (s) { return true; });
      return S.armar('essol', T('Which ordered pair is the solution of the system?', '¿Qué par ordenado es la solución del sistema?'), sis(ec(a1, b1, c1), ec(a2, b2, c2)), pt(px, py), cands,
        [T('Substitute each pair in <strong>both</strong> equations. ', 'Se sustituye cada par en las <strong>dos</strong> ecuaciones. ') + pt(px, py) + ': ' + sg(a1) + '(' + sg(px) + ') + ' + par(b1) + '(' + sg(py) + ') = ' + sg(c1) + ' ✓; ' + sg(a2) + '(' + sg(px) + ') + ' + par(b2) + '(' + sg(py) + ') = ' + sg(c2) + ' ✓.']);
    }
    var qx = px, qy = py + pick([1, -1, 2]), cumple1 = a1 * qx + b1 * qy === c1, cumple2 = a2 * qx + b2 * qy === c2;
    var SI = T('Yes, it satisfies both equations', 'Sí, cumple las dos ecuaciones'), NO1 = T('No, it fails at least one equation', 'No, no cumple al menos una ecuación');
    var es = cumple1 && cumple2;
    return S.armar('essol', T('Is ' + pt(qx, qy) + ' a solution of the system?', '¿Es ' + pt(qx, qy) + ' solución del sistema?'), sis(ec(a1, b1, c1), ec(a2, b2, c2)), es ? SI : NO1,
      [es ? NO1 : SI, T('Yes, because it satisfies the first equation', 'Sí, porque cumple la primera ecuación'), T('It cannot be known without graphing', 'No se puede saber sin graficar')],
      [T('First equation: ', 'Primera ecuación: ') + sg(a1) + '(' + sg(qx) + ') + ' + par(b1) + '(' + sg(qy) + ') = ' + sg(a1 * qx + b1 * qy) + (cumple1 ? ' ✓' : ' ≠ ' + sg(c1)) + '.', T('Second: ', 'Segunda: ') + sg(a2) + '(' + sg(qx) + ') + ' + par(b2) + '(' + sg(qy) + ') = ' + sg(a2 * qx + b2 * qy) + (cumple2 ? ' ✓' : ' ≠ ' + sg(c2)) + '.', T('A solution must satisfy both.', 'Una solución debe cumplir las dos.')],
      { fijo: [SI, NO1, T('Yes, because it satisfies the first equation', 'Sí, porque cumple la primera ecuación'), T('It cannot be known without graphing', 'No se puede saber sin graficar')] });
  }

  S.iniciar({
    todo: T('All five categories', 'Las cinco categorías'),
    orden: ['sust', 'elim', 'mult', 'tipo', 'essol'],
    cats: {
      sust: { id: T('substitution', 'sustitucion'), nombre: T('Substitution', 'Sustitución'), desc: T('One equation already solved for y', 'Una ecuación ya despejada'), color: '#1565c0', gen: genSust, tiempo: 75,
        consejo: T('Replace y in the other equation with its expression, in parentheses, and solve for x.', 'Reemplace y en la otra ecuación por su expresión, entre paréntesis, y resuelva x.'), lec: lec('6-1'), inter: pra('6-1') },
      elim: { id: T('elimination', 'eliminacion'), nombre: T('Elimination', 'Eliminación'), desc: T('Add or subtract the equations', 'Sumar o restar las ecuaciones'), color: '#6a1b9a', gen: genElim, tiempo: 60,
        consejo: T('Opposite coefficients: add. Equal coefficients: subtract. Then substitute to find the other variable.', 'Coeficientes opuestos: sume. Coeficientes iguales: reste. Después sustituya para hallar la otra variable.'), lec: lec('6-2'), inter: pra('6-2') },
      mult: { id: T('multiply-first', 'multiplicar'), nombre: T('Multiply first', 'Multiplicar primero'), desc: T('Make the coefficients match', 'Igualar los coeficientes'), color: '#00695c', gen: genMult, tiempo: 90,
        consejo: T('Multiply a whole equation (both sides) so one variable has the same coefficient in both.', 'Multiplique una ecuación completa (los dos lados) para que una variable tenga el mismo coeficiente en las dos.'), lec: lec('6-2'), inter: pra('6-2') },
      tipo: { id: T('how-many', 'cuantas'), nombre: T('How many solutions', 'Cuántas soluciones'), desc: T('One, none, or infinitely many', 'Una, ninguna o infinitas'), color: '#ad1457', gen: genTipo, tiempo: 60,
        consejo: T('Proportional x and y coefficients: parallel (none) or the same line (infinitely many). Otherwise, one solution.', 'Coeficientes de x y de y proporcionales: paralelas (ninguna) o la misma recta (infinitas). Si no, una solución.'), lec: lec('6-2'), inter: pra('6-2') },
      essol: { id: T('check', 'comprobar'), nombre: T('Check a solution', 'Comprobar una solución'), desc: T('Does the pair satisfy both?', '¿El par cumple las dos?'), color: '#5C3900', gen: genEsSol, tiempo: 60,
        consejo: T('Substitute the pair in both equations. If one fails, it is not a solution. This is also a fast way to answer on the GED.', 'Sustituya el par en las dos ecuaciones. Si una falla, no es solución. También es una forma rápida de responder en el GED.'), lec: lec('6-3'), inter: pra('6-3') }
    }
  });
})();
