/* LearnGED · Speed practice bank: special products (Level 4). Port of GEDparaHispanos math/fast_notable. CC BY-NC-SA 4.0 */
(function () {
  'use strict';
  var S = SPD, T = S.T, rnd = S.rnd, pick = S.pick, M = S.MENOS;
  function lec(n) { return T('lesson-' + n + '.html', 'leccion-' + n + '.html'); }
  function pra(n) { return T('practice-' + n + '.html', 'practica-' + n + '.html'); }
  var x = '<i>x</i>', Q = T('Multiply and simplify:', 'Desarrolle y simplifique:');
  /* polynomial a·x² + b·x + c */
  function poli(a, b, c) {
    var t = [];
    if (a) t.push((a === 1 ? '' : a === -1 ? M : S.sg(a)) + x + '²');
    if (b) t.push((t.length ? (b < 0 ? ' ' + M + ' ' : ' + ') : (b < 0 ? M : '')) + (Math.abs(b) === 1 ? '' : Math.abs(b)) + x);
    if (c) t.push((t.length ? (c < 0 ? ' ' + M + ' ' : ' + ') : (c < 0 ? M : '')) + Math.abs(c));
    return t.join('') || '0';
  }
  function bin(k, a) { return '(' + (k === 1 ? '' : k) + x + (a < 0 ? ' ' + M + ' ' + Math.abs(a) : ' + ' + a) + ')'; }

  /* 1 · Square of a sum, 2 · square of a difference */
  function cuadrado(cat, signo) {
    var k = Math.random() < 0.7 ? 1 : pick([2, 3]), a = signo * rnd(1, 9), b = 2 * k * a, c = a * a, aa = k * k;
    return S.armar(cat, Q, bin(k, a) + '²', poli(aa, b, c), [poli(aa, 0, c), poli(aa, k * a, c), poli(aa, -b, c), poli(aa, b, -c), poli(aa, 0, -c)],
      ['(a ' + (signo > 0 ? '+' : M) + ' b)² = a² ' + (signo > 0 ? '+' : M) + ' 2ab + b².', T('First term: ', 'Primer término: ') + '(' + (k === 1 ? '' : k) + x + ')² = ' + poli(aa, 0, 0) + T('; middle: ', '; término medio: ') + '2 × ' + (k === 1 ? '' : k) + x + ' × ' + Math.abs(a) + ' = ' + poli(0, Math.abs(b), 0) + T('; last: ', '; último: ') + Math.abs(a) + '² = ' + c + '.', T('Do not forget the middle term: ', 'No olvide el término medio: ') + bin(k, a) + '² ≠ ' + poli(aa, 0, c) + '.']);
  }
  function genSuma() { return cuadrado('suma', 1); }
  function genDif() { return cuadrado('dif', -1); }

  /* 3 · Sum times difference */
  function genSxD() {
    var k = Math.random() < 0.7 ? 1 : pick([2, 3, 5]), a = rnd(1, 10);
    return S.armar('sxd', Q, bin(k, a) + bin(k, -a), poli(k * k, 0, -a * a), [poli(k * k, 0, a * a), poli(k * k, -2 * k * a, -a * a), poli(k * k, 2 * k * a, -a * a), poli(k, 0, -a * a)],
      ['(a + b)(a − b) = a² − b².', T('The middle terms cancel: ', 'Los términos del medio se anulan: ') + '+' + poli(0, k * a, 0) + ' ' + M + ' ' + poli(0, k * a, 0) + ' = 0. ' + T('Result: ', 'Resultado: ') + poli(k * k, 0, -a * a) + '.']);
  }

  /* 4 · Product of two binomials (FOIL) */
  function genFOIL() {
    var p = rnd(-9, 9) || 2, q = rnd(-9, 9) || -3; if (p === -q) q++; if (q === 0) q = 4;
    return S.armar('foil', Q, bin(1, p) + bin(1, q), poli(1, p + q, p * q), [poli(1, p * q, p + q), poli(1, 0, p * q), poli(1, p + q, -(p * q)), poli(1, -(p + q), p * q)],
      [T('FOIL: first, outer, inner, last.', 'Multiplique término a término (PEIU: primeros, externos, internos, últimos).'), x + '·' + x + ' = ' + x + '²; ' + T('the middle term is ', 'el término medio es ') + '(' + S.sg(p) + ' + ' + S.par(q) + ')' + x + ' = ' + poli(0, p + q, 0) + T('; the last is ', '; el último es ') + S.sg(p) + ' × ' + S.par(q) + ' = ' + S.sg(p * q) + '.']);
  }

  /* 5 · The missing term */
  function genFalta() {
    var a = rnd(2, 9), s = pick([1, -1]), t = rnd(0, 1), hueco = '<span style="display:inline-block;min-width:2.6em;border-bottom:3px solid currentColor">&nbsp;</span>';
    if (t === 0) { var medio = poli(0, s * 2 * a, 0);
      return S.armar('falta', T('Which term goes in the blank?', '¿Qué término va en el espacio?'), bin(1, s * a) + '² = ' + x + '² ' + (s > 0 ? '+' : M) + ' ' + hueco + ' + ' + (a * a), poli(0, 2 * a, 0),
        [poli(0, a, 0), poli(0, a * a, 0), String(2 * a), poli(0, 4 * a, 0)], [T('The middle term is 2 × x × ', 'El término medio es 2 × x × ') + a + ' = ' + poli(0, 2 * a, 0) + '.']); }
    return S.armar('falta', T('Which number goes in the blank to make a perfect square trinomial?', '¿Qué número va en el espacio para formar un trinomio cuadrado perfecto?'), x + '² ' + (s > 0 ? '+' : M) + ' ' + (2 * a) + x + ' + ' + hueco, String(a * a),
      [String(2 * a), String(a), String(4 * a * a)], [T('Half of ', 'La mitad de ') + (2 * a) + T(' is ', ' es ') + a + '; ' + a + '² = ' + (a * a) + '.', x + '² ' + (s > 0 ? '+' : M) + ' ' + (2 * a) + x + ' + ' + (a * a) + ' = ' + bin(1, s * a) + '².']);
  }

  S.iniciar({
    todo: T('All five categories', 'Las cinco categorías'),
    orden: ['suma', 'dif', 'sxd', 'foil', 'falta'],
    cats: {
      suma: { id: T('square-of-sum', 'cuadrado-suma'), nombre: T('Square of a sum', 'Cuadrado de una suma'), desc: '(a + b)² = a² + 2ab + b²', color: '#1565c0', gen: genSuma, tiempo: 40,
        consejo: T('(a + b)² has three terms: the square of the first, twice the product, and the square of the second.', '(a + b)² tiene tres términos: el cuadrado del primero, el doble del producto y el cuadrado del segundo.'), lec: lec('3-1'), inter: pra('3-1') },
      dif: { id: T('square-of-difference', 'cuadrado-diferencia'), nombre: T('Square of a difference', 'Cuadrado de una diferencia'), desc: '(a − b)² = a² − 2ab + b²', color: '#6a1b9a', gen: genDif, tiempo: 40,
        consejo: T('In (a − b)², only the middle term is negative; the last term is always positive.', 'En (a − b)², solo el término medio es negativo; el último siempre es positivo.'), lec: lec('3-1'), inter: pra('3-1') },
      sxd: { id: T('sum-times-difference', 'suma-por-diferencia'), nombre: T('Sum times difference', 'Suma por diferencia'), desc: '(a + b)(a − b) = a² − b²', color: '#00695c', gen: genSxD, tiempo: 35,
        consejo: T('The middle terms cancel: you get a difference of squares.', 'Los términos del medio se anulan: queda una diferencia de cuadrados.'), lec: lec('3-1'), inter: pra('3-1') },
      foil: { id: T('foil', 'binomios'), nombre: T('Two binomials', 'Producto de dos binomios'), desc: '(x + p)(x + q)', color: '#ad1457', gen: genFOIL, tiempo: 45,
        consejo: T('Middle term: add p and q. Last term: multiply p and q. Watch the signs.', 'Término medio: sume p y q. Último término: multiplique p por q. Cuide los signos.'), lec: lec('3-1'), inter: pra('3-1') },
      falta: { id: T('missing-term', 'termino-que-falta'), nombre: T('The missing term', 'El término que falta'), desc: T('Complete the perfect square', 'Completar el cuadrado perfecto'), color: '#5C3900', gen: genFalta, tiempo: 40,
        consejo: T('The last term of a perfect square is (half the middle coefficient)².', 'El último término de un cuadrado perfecto es (la mitad del coeficiente medio)².'), lec: lec('4-2'), inter: pra('4-2') }
    }
  });
})();
