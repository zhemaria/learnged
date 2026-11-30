/* LearnGED · Speed practice bank: quadratic equations (Level 4). Port of GEDparaHispanos math/fast_cuadraticas. CC BY-NC-SA 4.0 */
(function () {
  'use strict';
  var S = SPD, T = S.T, rnd = S.rnd, pick = S.pick, sg = S.sg, par = S.par, M = S.MENOS;
  function lec(n) { return T('lesson-' + n + '.html', 'leccion-' + n + '.html'); }
  function pra(n) { return T('practice-' + n + '.html', 'practica-' + n + '.html'); }
  var x = '<i>x</i>', Q = T('Solve:', 'Resuelva:');
  function poli(a, b, c) {
    var t = [];
    if (a) t.push((a === 1 ? '' : a === -1 ? M : sg(a)) + x + '²');
    if (b) t.push((t.length ? (b < 0 ? ' ' + M + ' ' : ' + ') : (b < 0 ? M : '')) + (Math.abs(b) === 1 ? '' : Math.abs(b)) + x);
    if (c) t.push((t.length ? (c < 0 ? ' ' + M + ' ' : ' + ') : (c < 0 ? M : '')) + Math.abs(c));
    return t.join('') || '0';
  }
  function sols(p, q) { if (p === q) return x + ' = ' + sg(p); var a = Math.min(p, q), b = Math.max(p, q); return x + ' = ' + sg(a) + T(' or ', ' o ') + x + ' = ' + sg(b); }
  function pm(v) { return x + ' = ±' + v; }

  /* 1 · Solve */
  function genResolver() {
    var t = rnd(0, 3);
    if (t === 0) { var k = rnd(2, 13);
      return S.armar('res', Q, x + '² = ' + (k * k), pm(k), [x + ' = ' + k, x + ' = ' + (k * k / 2 === Math.round(k * k / 2) ? k * k / 2 : k + 1), pm(k * k)], [T('Take the square root of both sides; do not forget the negative root: ', 'Se saca raíz cuadrada en los dos lados; no olvide la raíz negativa: ') + pm(k) + '.']); }
    if (t === 1) { var a = rnd(2, 5), k2 = rnd(1, 7), c = rnd(-20, 20), d = a * k2 * k2 + c;
      return S.armar('res', Q, poli(a, 0, c) + ' = ' + sg(d), pm(k2), [pm(k2 * k2), pm(k2 + 1), x + ' = ' + k2], [poli(a, 0, 0) + ' = ' + sg(d - c) + ' → ' + x + '² = ' + (k2 * k2) + '.', pm(k2) + '.']); }
    if (t === 2) { var b = rnd(2, 12) * pick([1, -1]), aa = pick([1, 1, 2, 3]); if (b % aa) b = aa * rnd(2, 6);
      return S.armar('res', Q, poli(aa, b, 0) + ' = 0', sols(0, -b / aa), [sols(0, b / aa), x + ' = ' + sg(-b / aa), sols(1, -b / aa)], [T('Factor: ', 'Se factoriza: ') + x + '(' + (aa === 1 ? '' : aa) + x + (b < 0 ? ' ' + M + ' ' : ' + ') + Math.abs(b) + ') = 0 → ' + sols(0, -b / aa) + T('. Do not divide by x: you would lose the solution x = 0.', '. No divida entre x: perdería la solución x = 0.')]); }
    var p, q; do { p = rnd(-9, 9); q = rnd(-9, 9); } while (p === q || p === -q || !p || !q);
    return S.armar('res', Q, poli(1, -(p + q), p * q) + ' = 0', sols(p, q), [sols(-p, -q), sols(p, -q), sols(p * q, 1)],
      [T('Factor: ', 'Se factoriza: ') + '(' + x + (p > 0 ? ' ' + M + ' ' : ' + ') + Math.abs(p) + ')(' + x + (q > 0 ? ' ' + M + ' ' : ' + ') + Math.abs(q) + ') = 0.', T('Each factor equals zero: ', 'Cada factor igual a cero: ') + sols(p, q) + '.']);
  }

  /* 2 · Discriminant */
  function genDiscr() {
    var a = rnd(1, 4) * pick([1, -1]), b = rnd(-9, 9), c = rnd(-9, 9), D = b * b - 4 * a * c;
    if (Math.random() < 0.5) return S.armar('disc', T('What is the value of the <strong>discriminant</strong> b² − 4ac?', '¿Cuál es el valor del <strong>discriminante</strong> b² − 4ac?'), poli(a, b, c) + ' = 0', sg(D),
      [sg(b * b + 4 * a * c), sg(-b * b - 4 * a * c), sg(b - 4 * a * c), sg(D + 4)], ['a = ' + sg(a) + ', b = ' + sg(b) + ', c = ' + sg(c) + '.', par(b) + '² − 4 × ' + par(a) + ' × ' + par(c) + ' = ' + (b * b) + ' ' + (4 * a * c < 0 ? '+ ' + Math.abs(4 * a * c) : M + ' ' + (4 * a * c)) + ' = ' + sg(D) + '.']);
    if (Math.random() < 0.3) { b = 2 * a * rnd(-4, 4); c = b * b / (4 * a); if (c !== Math.round(c)) return genDiscr(); D = 0; }
    var DOS = T('Two real solutions', 'Dos soluciones reales'), UNA = T('One real solution', 'Una solución real'), NIN = T('No real solutions', 'Ninguna solución real'), ok = D > 0 ? DOS : D === 0 ? UNA : NIN;
    return S.armar('disc', T('How many <strong>real solutions</strong> does the equation have?', '¿Cuántas <strong>soluciones reales</strong> tiene la ecuación?'), poli(a, b, c) + ' = 0', ok, [DOS, UNA, NIN, T('Infinitely many', 'Infinitas')].filter(function (z) { return z !== ok; }),
      ['b² − 4ac = ' + par(b) + '² − 4 × ' + par(a) + ' × ' + par(c) + ' = ' + sg(D) + '.', D > 0 ? T('Positive: two solutions.', 'Positivo: dos soluciones.') : D === 0 ? T('Zero: one solution.', 'Cero: una solución.') : T('Negative: no real solutions.', 'Negativo: ninguna solución real.')], { fijo: [DOS, UNA, NIN, T('Infinitely many', 'Infinitas')] });
  }

  /* 3 · Vertex */
  function genVertice() {
    var t = rnd(0, 2);
    if (t === 0) { var a = pick([1, 2, -1, -2, 3]), h = rnd(-6, 6), k = rnd(-9, 9), b = -2 * a * h, c = a * h * h + k;
      return S.armar('vert', T('What is the <strong>vertex</strong> of the parabola?', '¿Cuál es el <strong>vértice</strong> de la parábola?'), 'y = ' + poli(a, b, c), '(' + sg(h) + ', ' + sg(k) + ')',
        ['(' + sg(-h) + ', ' + sg(k) + ')', '(' + sg(h) + ', ' + sg(c) + ')', '(' + sg(b) + ', ' + sg(c) + ')', '(' + sg(k) + ', ' + sg(h) + ')'],
        ['x = −b/(2a) = ' + sg(-b) + ' ÷ ' + sg(2 * a) + ' = ' + sg(h) + '.', 'y = ' + poli(a, b, c).replace(/<i>x<\/i>/g, '(' + sg(h) + ')') + ' = ' + sg(k) + '.']); }
    if (t === 1) { var a2 = pick([1, 2, -1, -3]), h2 = rnd(-7, 7), k2 = rnd(-9, 9);
      var f = 'y = ' + (a2 === 1 ? '' : a2 === -1 ? M : sg(a2)) + '(' + x + (h2 < 0 ? ' + ' + Math.abs(h2) : ' ' + M + ' ' + h2) + ')²' + (k2 < 0 ? ' ' + M + ' ' + Math.abs(k2) : ' + ' + k2);
      if (!h2) return genVertice();
      return S.armar('vert', T('What is the <strong>vertex</strong> of the parabola?', '¿Cuál es el <strong>vértice</strong> de la parábola?'), f, '(' + sg(h2) + ', ' + sg(k2) + ')', ['(' + sg(-h2) + ', ' + sg(k2) + ')', '(' + sg(h2) + ', ' + sg(-k2) + ')', '(' + sg(k2) + ', ' + sg(h2) + ')'],
        [T('In y = a(x − h)² + k, the vertex is (h, k).', 'En y = a(x − h)² + k, el vértice es (h, k).'), T('Careful with the sign: (x ', 'Cuidado con el signo: (x ') + (h2 < 0 ? '+ ' + Math.abs(h2) : M + ' ' + h2) + ') → h = ' + sg(h2) + '.']); }
    var h3 = rnd(-6, 6), k3 = rnd(-12, 5), b3 = -2 * h3, c3 = h3 * h3 + k3;
    return S.armar('vert', T('What is the <strong>minimum value</strong> of the function?', '¿Cuál es el <strong>valor mínimo</strong> de la función?'), 'f(' + x + ') = ' + poli(1, b3, c3), sg(k3), [sg(h3), sg(c3), sg(-k3)],
      [T('The minimum is the y-value of the vertex. ', 'El mínimo es el valor de y del vértice. ') + 'x = −b/(2a) = ' + sg(h3) + '.', 'f(' + sg(h3) + ') = ' + sg(k3) + '.']);
  }

  /* 4 · The parabola */
  function genParabola() {
    var t = rnd(0, 2);
    if (t === 0) { var a = rnd(1, 4) * pick([1, -1]), b = rnd(-6, 6), c = rnd(-9, 9);
      var A = T('Opens up; the vertex is a minimum', 'Abre hacia arriba; el vértice es un mínimo'), B = T('Opens down; the vertex is a maximum', 'Abre hacia abajo; el vértice es un máximo');
      return S.armar('parab', T('How does the parabola open, and what kind of point is its vertex?', '¿Hacia dónde abre la parábola y qué tipo de punto es su vértice?'), 'y = ' + poli(a, b, c), a > 0 ? A : B,
        [a > 0 ? B : A, T('Opens up; the vertex is a maximum', 'Abre hacia arriba; el vértice es un máximo'), T('Opens down; the vertex is a minimum', 'Abre hacia abajo; el vértice es un mínimo')],
        [T('Look at the sign of a: ', 'Se mira el signo de a: ') + sg(a) + '. ' + (a > 0 ? T('Positive: it opens up (a valley).', 'Positivo: abre hacia arriba (un valle).') : T('Negative: it opens down (a hill).', 'Negativo: abre hacia abajo (una colina).'))]); }
    if (t === 1) { var a2 = rnd(1, 3) * pick([1, -1]), b2 = rnd(-8, 8), c2 = rnd(-12, 12);
      return S.armar('parab', T('Where does the parabola cross the <strong>y-axis</strong>?', '¿Dónde corta la parábola al <strong>eje y</strong>?'), 'y = ' + poli(a2, b2, c2), '(0, ' + sg(c2) + ')', ['(' + sg(c2) + ', 0)', '(0, ' + sg(b2) + ')', '(0, ' + sg(a2) + ')', '(0, ' + sg(-c2) + ')'],
        [T('On the y-axis, x = 0, so y = c = ', 'En el eje y, x = 0, así que y = c = ') + sg(c2) + '.']); }
    var p, q; do { p = rnd(-8, 8); q = rnd(-8, 8); } while (p === q || (p + q) % 2);
    return S.armar('parab', T('A parabola crosses the x-axis at x = ' + sg(Math.min(p, q)) + ' and x = ' + sg(Math.max(p, q)) + '. What is its <strong>axis of symmetry</strong>?', 'Una parábola corta el eje x en x = ' + sg(Math.min(p, q)) + ' y x = ' + sg(Math.max(p, q)) + '. ¿Cuál es su <strong>eje de simetría</strong>?'), '', x + ' = ' + sg((p + q) / 2),
      [x + ' = ' + sg(p + q), x + ' = ' + sg(Math.abs(p - q) / 2), 'y = ' + sg((p + q) / 2)], [T('The axis is halfway between the zeros: ', 'El eje está a mitad de camino entre los ceros: ') + '(' + sg(p) + ' + ' + par(q) + ') ÷ 2 = ' + sg((p + q) / 2) + '.']);
  }

  /* 5 · Problems */
  function genProblemas() {
    if (Math.random() < 0.5) { var w = rnd(3, 12), d = rnd(2, 8), l = w + d, A = w * l;
      return S.armar('prob', T('A rectangle is <strong>' + d + ' ft</strong> longer than it is wide, and its area is <strong>' + A + ' sq ft</strong>. How wide is it?', 'Un rectángulo mide <strong>' + d + ' pies</strong> más de largo que de ancho, y su área es de <strong>' + A + ' pies²</strong>. ¿Cuánto mide de ancho?'), '', w + ' ' + T('ft', 'pies'),
        [l + ' ' + T('ft', 'pies'), Math.round(Math.sqrt(A)) + ' ' + T('ft', 'pies'), (w + 1) + ' ' + T('ft', 'pies')], ['w(w + ' + d + ') = ' + A + ' → w² + ' + d + 'w − ' + A + ' = 0.', '(w − ' + w + ')(w + ' + l + ') = 0 → w = ' + w + T(' (a width cannot be negative).', ' (un ancho no puede ser negativo).')]); }
    var v = 16 * rnd(2, 6), tt = v / 16;
    return S.armar('prob', T('A ball is thrown up from the ground. Its height after t seconds is h = ' + v + 't − 16t². After how many seconds does it hit the ground?', 'Se lanza una pelota hacia arriba desde el suelo. Su altura a los t segundos es h = ' + v + 't − 16t². ¿A los cuántos segundos vuelve al suelo?'), '', tt + ' ' + T('seconds', 'segundos'),
      [(tt / 2) + ' ' + T('seconds', 'segundos'), v + ' ' + T('seconds', 'segundos'), (tt * 2) + ' ' + T('seconds', 'segundos')], ['h = 0: t(' + v + ' − 16t) = 0 → t = 0 ' + T('or', 'o') + ' t = ' + tt + '.', T('t = 0 is the moment it is thrown; it lands at t = ', 't = 0 es el momento del lanzamiento; cae en t = ') + tt + '.']);
  }

  S.iniciar({
    todo: T('All five categories', 'Las cinco categorías'),
    orden: ['res', 'disc', 'vert', 'parab', 'prob'],
    cats: {
      res: { id: T('solve', 'resolver'), nombre: T('Solve', 'Resolver'), desc: T('Square roots and factoring', 'Raíz cuadrada y factorización'), color: '#1565c0', gen: genResolver, tiempo: 75,
        consejo: T('Write the equation = 0, factor, and set each factor equal to 0. With x² = k, remember ±.', 'Escriba la ecuación = 0, factorice e iguale cada factor a 0. Con x² = k, recuerde el ±.'), lec: lec('4-1'), inter: pra('4-1') },
      disc: { id: T('discriminant', 'discriminante'), nombre: T('Discriminant', 'Discriminante'), desc: T('b² − 4ac and how many solutions', 'b² − 4ac y cuántas soluciones'), color: '#6a1b9a', gen: genDiscr, tiempo: 60,
        consejo: T('b² − 4ac: positive → two solutions; zero → one; negative → none. Use parentheses with negative numbers.', 'b² − 4ac: positivo → dos soluciones; cero → una; negativo → ninguna. Use paréntesis con los negativos.'), lec: lec('4-3'), inter: pra('4-3') },
      vert: { id: T('vertex', 'vertice'), nombre: T('Vertex', 'Vértice'), desc: T('x = −b/(2a); vertex form; minimum', 'x = −b/(2a); forma vértice; mínimo'), color: '#00695c', gen: genVertice, tiempo: 75,
        consejo: T('x of the vertex = −b ÷ 2a; then put that x in the function to get y.', 'x del vértice = −b ÷ 2a; después sustituya esa x en la función para hallar y.'), lec: lec('8-1'), inter: pra('8-1') },
      parab: { id: T('parabola', 'parabola'), nombre: T('The parabola', 'La parábola'), desc: T('Opening, y-intercept, axis of symmetry', 'Apertura, corte con el eje y, eje de simetría'), color: '#ad1457', gen: genParabola, tiempo: 45,
        consejo: T('a > 0 opens up; a < 0 opens down. The y-intercept is c. The axis is halfway between the zeros.', 'a > 0 abre hacia arriba; a < 0, hacia abajo. El corte con el eje y es c. El eje está a mitad de camino entre los ceros.'), lec: lec('8-1'), inter: pra('8-1') },
      prob: { id: T('problems', 'problemas'), nombre: T('Problems', 'Problemas'), desc: T('Areas and thrown objects', 'Áreas y objetos lanzados'), color: '#5C3900', gen: genProblemas, tiempo: 100,
        consejo: T('Write the equation, make it equal 0, and factor. Discard answers that do not make sense (negative lengths).', 'Plantee la ecuación, iguálela a 0 y factorice. Descarte las respuestas sin sentido (longitudes negativas).'), lec: lec('4-3'), inter: pra('4-3') }
    }
  });
})();
