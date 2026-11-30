/* LearnGED · Speed practice bank: factoring (Level 4). Port of GEDparaHispanos math/fast_factorizar. CC BY-NC-SA 4.0 */
(function () {
  'use strict';
  var S = SPD, T = S.T, rnd = S.rnd, pick = S.pick, M = S.MENOS, mcd = S.mcd;
  function lec(n) { return T('lesson-' + n + '.html', 'leccion-' + n + '.html'); }
  function pra(n) { return T('practice-' + n + '.html', 'practica-' + n + '.html'); }
  var x = '<i>x</i>', Q = T('Factor completely:', 'Factorice completamente:');
  function poli(a, b, c) {
    var t = [];
    if (a) t.push((a === 1 ? '' : a === -1 ? M : S.sg(a)) + x + '²');
    if (b) t.push((t.length ? (b < 0 ? ' ' + M + ' ' : ' + ') : (b < 0 ? M : '')) + (Math.abs(b) === 1 ? '' : Math.abs(b)) + x);
    if (c) t.push((t.length ? (c < 0 ? ' ' + M + ' ' : ' + ') : (c < 0 ? M : '')) + Math.abs(c));
    return t.join('') || '0';
  }
  function bin(k, a) { return '(' + (k === 1 ? '' : k) + x + (a < 0 ? ' ' + M + ' ' + Math.abs(a) : ' + ' + a) + ')'; }

  /* 1 · Common factor */
  function genComun() {
    if (Math.random() < 0.5) { var g = rnd(2, 9), m = rnd(1, 9), n = rnd(1, 9); if (mcd(m, n) !== 1) n = m + 1; var s = pick([1, -1]);
      return S.armar('comun', Q, poli(0, g * m, s * g * n), g + bin(m, s * n),
        [(g * m) + '(' + x + (s > 0 ? ' + ' : ' ' + M + ' ') + n + ')', g + x + '(' + m + (s > 0 ? ' + ' : ' ' + M + ' ') + n + ')', (g > 2 && g % 2 === 0 ? g / 2 + bin(2 * m, s * 2 * n) : (g + 1) + bin(m, s * n))],
        [T('The greatest common factor of ', 'El máximo común divisor de ') + (g * m) + T(' and ', ' y ') + (g * n) + T(' is ', ' es ') + g + '.', poli(0, g * m, s * g * n) + ' = ' + g + bin(m, s * n) + T('. Check by distributing.', '. Compruebe distribuyendo.')]); }
    var g2 = rnd(2, 6), p = rnd(1, 7), q = rnd(1, 9); if (mcd(p, q) !== 1) q = 1;
    return S.armar('comun', Q, poli(g2 * p, g2 * q, 0), g2 + x + bin(p, q), [g2 + bin(p, q), x + bin(g2 * p, g2 * q), g2 + x + '(' + p + x + '² + ' + q + ')'],
      [T('Both terms have ', 'Los dos términos tienen ') + g2 + T(' and ', ' y ') + x + T(': the common factor is ', ': el factor común es ') + g2 + x + '.', poli(g2 * p, g2 * q, 0) + ' = ' + g2 + x + bin(p, q) + '.']);
  }

  /* 2 · Difference of squares */
  function genDifCuad() {
    var k = Math.random() < 0.65 ? 1 : pick([2, 3, 4, 5]), a = rnd(1, 11);
    return S.armar('dif', Q, poli(k * k, 0, -a * a), bin(k, a) + bin(k, -a), [bin(k, -a) + '²', bin(k, a) + '²', bin(k, -a) + bin(k, -a), bin(k, a * a) + bin(k, -1)],
      ['a² − b² = (a + b)(a − b).', poli(k * k, 0, 0) + ' = (' + (k === 1 ? '' : k) + x + ')² ' + T('and', 'y') + ' ' + (a * a) + ' = ' + a + '² → ' + bin(k, a) + bin(k, -a) + '.', T('A sum of squares (x² + ' + (a * a) + ') does not factor this way.', 'Una suma de cuadrados (x² + ' + (a * a) + ') no se factoriza así.')]);
  }

  /* 3 · Perfect square trinomial */
  function genTCP() {
    var a = pick([1, -1]) * rnd(1, 10);
    return S.armar('tcp', Q, poli(1, 2 * a, a * a), bin(1, a) + '²', [bin(1, -a) + '²', bin(1, a) + bin(1, -a), bin(1, 2 * a) + bin(1, a / 2 === Math.round(a / 2) ? a / 2 : a + 1), bin(1, a * a) + '²'],
      [T('First and last terms are squares: ', 'El primero y el último son cuadrados: ') + x + '² ' + T('and', 'y') + ' ' + (a * a) + ' = ' + Math.abs(a) + '².', T('The middle term is 2 × x × ', 'El término medio es 2 × x × ') + Math.abs(a) + ' = ' + Math.abs(2 * a) + x + T(', so it is ', ', así que es ') + bin(1, a) + '².']);
  }

  /* 4 · Trinomial x² + bx + c */
  function genTrinomio() {
    var p, q; do { p = rnd(-9, 9); q = rnd(-9, 9); } while (!p || !q || p === q || p === -q);
    return S.armar('tri', Q, poli(1, p + q, p * q), bin(1, p) + bin(1, q), [bin(1, -p) + bin(1, -q), bin(1, p + q) + bin(1, 1), bin(1, p) + bin(1, -q), bin(1, -p) + bin(1, q)],
      [T('Find two numbers that multiply to ', 'Busque dos números que multiplicados den ') + S.sg(p * q) + T(' and add to ', ' y sumados den ') + S.sg(p + q) + ': ' + S.sg(p) + T(' and ', ' y ') + S.sg(q) + '.', poli(1, p + q, p * q) + ' = ' + bin(1, p) + bin(1, q) + '.']);
  }

  /* 5 · Choose the method */
  function genMetodo() {
    var CF = T('Common factor', 'Factor común'), DC = T('Difference of squares', 'Diferencia de cuadrados'), TC = T('Perfect square trinomial', 'Trinomio cuadrado perfecto'), TR = T('Trinomial x² + bx + c (two numbers)', 'Trinomio x² + bx + c (dos números)');
    var t = rnd(0, 3), e, ok, por;
    if (t === 0) { var g = rnd(2, 7); e = poli(g, g * rnd(2, 9), 0); ok = CF; por = T('Both terms share a factor; there is no constant term.', 'Los dos términos comparten un factor; no hay término independiente.'); }
    else if (t === 1) { var a = rnd(2, 12); e = poli(1, 0, -a * a); ok = DC; por = T('Two squares with a minus sign between them.', 'Dos cuadrados con un menos entre ellos.'); }
    else if (t === 2) { var b = rnd(2, 9) * pick([1, -1]); e = poli(1, 2 * b, b * b); ok = TC; por = T('The last term is a square and the middle term is twice the product.', 'El último término es un cuadrado y el del medio es el doble del producto.'); }
    else { var p, q; do { p = rnd(-8, 8); q = rnd(-8, 8); } while (!p || !q || p === q || p === -q || Math.abs(p * q) === Math.pow(Math.round(Math.sqrt(Math.abs(p * q))), 2)); e = poli(1, p + q, p * q); ok = TR; por = T('Three terms, and the last one is not a perfect square: look for two numbers.', 'Tres términos y el último no es un cuadrado perfecto: se buscan dos números.'); }
    return S.armar('metodo', T('Which method should you use first to factor this?', '¿Qué método conviene usar primero para factorizar?'), e, ok, [CF, DC, TC, TR].filter(function (m) { return m !== ok; }),
      [por, T('Always check first for a common factor; then count the terms.', 'Busque siempre primero un factor común; después cuente los términos.')], { fijo: [CF, DC, TC, TR] });
  }

  S.iniciar({
    todo: T('All five categories', 'Las cinco categorías'),
    orden: ['comun', 'dif', 'tcp', 'tri', 'metodo'],
    cats: {
      comun: { id: T('common-factor', 'factor-comun'), nombre: T('Common factor', 'Factor común'), desc: T('Take out the GCF', 'Sacar el máximo común divisor'), color: '#1565c0', gen: genComun, tiempo: 40,
        consejo: T('Take out the largest number and the highest power of x that divide every term. Check by distributing.', 'Saque el mayor número y la mayor potencia de x que dividen a todos los términos. Compruebe distribuyendo.'), lec: lec('3-2'), inter: pra('3-2') },
      dif: { id: T('difference-of-squares', 'diferencia-cuadrados'), nombre: T('Difference of squares', 'Diferencia de cuadrados'), desc: 'a² − b² = (a + b)(a − b)', color: '#6a1b9a', gen: genDifCuad, tiempo: 40,
        consejo: T('Two perfect squares with a minus sign: (a + b)(a − b).', 'Dos cuadrados perfectos con un menos: (a + b)(a − b).'), lec: lec('3-2'), inter: pra('3-2') },
      tcp: { id: T('perfect-square', 'cuadrado-perfecto'), nombre: T('Perfect square trinomial', 'Trinomio cuadrado perfecto'), desc: 'a² ± 2ab + b² = (a ± b)²', color: '#00695c', gen: genTCP, tiempo: 40,
        consejo: T('If the first and last terms are squares and the middle is twice their product, it is (a ± b)², with the sign of the middle term.', 'Si el primero y el último son cuadrados y el medio es el doble de su producto, es (a ± b)², con el signo del término medio.'), lec: lec('3-3'), inter: pra('3-3') },
      tri: { id: T('trinomials', 'trinomios'), nombre: T('Trinomial x² + bx + c', 'Trinomio x² + bx + c'), desc: T('Two numbers: product c, sum b', 'Dos números: producto c, suma b'), color: '#ad1457', gen: genTrinomio, tiempo: 45,
        consejo: T('Look for two numbers whose product is c and whose sum is b. If c is negative, the signs are different.', 'Busque dos números cuyo producto sea c y cuya suma sea b. Si c es negativo, los signos son distintos.'), lec: lec('3-3'), inter: pra('3-3') },
      metodo: { id: T('method', 'metodo'), nombre: T('Choose the method', 'Elegir el método'), desc: T('Which strategy fits', 'Qué estrategia conviene'), color: '#5C3900', gen: genMetodo, tiempo: 35,
        consejo: T('Order: common factor; two terms → difference of squares; three terms → perfect square or two numbers.', 'Orden: factor común; dos términos → diferencia de cuadrados; tres términos → cuadrado perfecto o dos números.'), lec: lec('3-3'), inter: pra('3-3') }
    }
  });
})();
