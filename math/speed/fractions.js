/* LearnGED · Speed practice bank: fractions (Level 1). Port of GEDparaHispanos math/fast_fracciones. CC BY-NC-SA 4.0 */
(function () {
  'use strict';
  var S = SPD, T = S.T, rnd = S.rnd, pick = S.pick, fr = S.fr, mx = S.mixto, mcd = S.mcd, mcm = S.mcm, M = S.MENOS;
  function lec(n) { return T('lesson-' + n + '.html', 'leccion-' + n + '.html'); }
  function pra(n) { return T('practice-' + n + '.html', 'practica-' + n + '.html'); }
  var Q = T('What is the result? Write it in simplest form.', '¿Cuál es el resultado? Escríbalo simplificado.');
  function crudo(n, d) { return fr(n, d, true); }
  function simp(n, d) { var g = mcd(n, d); return g > 1 ? T(' Simplify: ', ' Se simplifica: ') + crudo(n, d) + ' = ' + mx(n, d) + '.' : ''; }

  /* 1 · Same denominators */
  function genHomo() {
    var d = rnd(4, 12), a = rnd(1, d - 1), b = rnd(1, d - 1), resta = Math.random() < 0.4, n;
    if (resta) { if (a === b) a = b + 1 > d - 1 ? b - 1 : b + 1; if (a < b) { var t = a; a = b; b = t; } n = a - b; } else n = a + b;
    if (n <= 0) return genHomo();
    var expr = crudo(a, d) + (resta ? ' ' + M + ' ' : ' + ') + crudo(b, d);
    return S.armar('homo', Q, expr, mx(n, d), [crudo(n, d + d), mx(n + 1, d), crudo(resta ? a + b : Math.abs(a - b) || a, d), crudo(n, d * 2 + 1)],
      [T('The denominators are equal: ', 'Los denominadores son iguales: ') + (resta ? T('subtract', 'se restan') : T('add', 'se suman')) + T(' the numerators and keep the denominator.', ' los numeradores y se conserva el denominador.'), crudo(a, d) + (resta ? ' ' + M + ' ' : ' + ') + crudo(b, d) + ' = ' + crudo(n, d) + '.' + simp(n, d) + (n > d ? T(' As a mixed number: ', ' Como número mixto: ') + mx(n, d) + '.' : '')]);
  }

  /* 2 · Different denominators */
  function genHetero() {
    var t = rnd(0, 1), b1, b2;
    if (t === 0) { b1 = pick([2, 3, 4, 5]); b2 = b1 * pick([2, 3]); } else { var par = pick([[2, 3], [3, 4], [2, 5], [3, 5], [4, 5], [2, 7], [3, 7]]); b1 = par[0]; b2 = par[1]; }
    var a1 = rnd(1, b1 - 1), a2 = rnd(1, b2 - 1), resta = Math.random() < 0.45, L = mcm(b1, b2);
    var n1 = a1 * L / b1, n2 = a2 * L / b2;
    if (resta && n1 <= n2) { if (n1 === n2) return genHetero(); var tmp = [a1, b1, n1]; a1 = a2; b1 = b2; n1 = n2; a2 = tmp[0]; b2 = tmp[1]; n2 = tmp[2]; }
    var n = resta ? n1 - n2 : n1 + n2;
    var expr = crudo(a1, b1) + (resta ? ' ' + M + ' ' : ' + ') + crudo(a2, b2);
    return S.armar('hetero', Q, expr, mx(n, L), [crudo(resta ? Math.abs(a1 - a2) || 1 : a1 + a2, b1 + b2), mx(resta ? n1 + n2 : Math.abs(n1 - n2) || 1, L), mx(n + 1, L), crudo(resta ? Math.abs(a1 - a2) || 1 : a1 + a2, L)],
      [T('Common denominator: ', 'Denominador común: ') + L + '. ' + crudo(a1, b1) + ' = ' + crudo(n1, L) + ', ' + crudo(a2, b2) + ' = ' + crudo(n2, L) + '.', crudo(n1, L) + (resta ? ' ' + M + ' ' : ' + ') + crudo(n2, L) + ' = ' + crudo(n, L) + '.' + simp(n, L) + (n > L && mcd(n, L) === 1 ? T(' As a mixed number: ', ' Como número mixto: ') + mx(n, L) + '.' : ''), T('Never add the denominators.', 'Nunca se suman los denominadores.')]);
  }

  /* 3 · Multiply */
  function genMult() {
    var t = rnd(0, 2), a, b, c, d, expr, n, den, ex;
    if (t < 2) { b = rnd(2, 9); d = rnd(2, 9); a = rnd(1, b - 1); c = rnd(1, d - 1); expr = crudo(a, b) + ' × ' + crudo(c, d); n = a * c; den = b * d;
      ex = [T('Multiply straight across: numerator × numerator and denominator × denominator.', 'Se multiplica en línea: numerador por numerador y denominador por denominador.'), crudo(a, b) + ' × ' + crudo(c, d) + ' = ' + crudo(n, den) + '.' + simp(n, den)]; }
    else { b = rnd(3, 9); a = rnd(1, b - 1); c = rnd(2, 12); expr = c + ' × ' + crudo(a, b); n = a * c; den = b;
      ex = [T('A whole number is that number over 1: ', 'Un entero es ese número sobre 1: ') + c + ' = <span class="fr"><sup>' + c + '</sup>⁄<sub>1</sub></span>.', c + ' × ' + a + ' = ' + n + ' → ' + crudo(n, b) + '.' + simp(n, b) + (n > b && mcd(n, b) === 1 ? T(' As a mixed number: ', ' Como número mixto: ') + mx(n, b) + '.' : '')]; }
    return S.armar('mult', Q, expr, mx(n, den), [crudo(t < 2 ? a * d : a * c, t < 2 ? b * c : b * c), mx(t < 2 ? a + c : a + c, t < 2 ? b + d : b), mx(n + 1, den), crudo(t < 2 ? a * d + c * b : a, t < 2 ? den : b * c)], ex);
  }

  /* 4 · Divide */
  function genDiv() {
    var t = rnd(0, 1), a, b, c, d, expr, n, den;
    if (t === 0) { b = rnd(2, 9); d = rnd(2, 9); a = rnd(1, b - 1); c = rnd(1, d - 1); expr = crudo(a, b) + ' ÷ ' + crudo(c, d); n = a * d; den = b * c; }
    else { a = rnd(2, 6); d = rnd(2, 6); c = rnd(1, d - 1); b = 1; expr = a + ' ÷ ' + crudo(c, d); n = a * d; den = c; }
    var ex = [T('Dividing is multiplying by the reciprocal of the second fraction: ', 'Dividir es multiplicar por el recíproco de la segunda fracción: ') + crudo(c, d) + ' → ' + crudo(d, c) + '.',
      (t ? a : crudo(a, b)) + ' × ' + crudo(d, c) + ' = ' + crudo(n, den) + '.' + simp(n, den) + (n > den && den > 1 && mcd(n, den) === 1 ? T(' As a mixed number: ', ' Como número mixto: ') + mx(n, den) + '.' : '')];
    return S.armar('div', Q, expr, mx(n, den), [mx(a * c, b * d), mx(b * c, a * d), mx(n + den, den), mx(a * c + 1, b * d)], ex);
  }

  /* 5 · Mixed numbers */
  function genMixto() {
    var t = rnd(0, 3);
    if (t === 0) { var d = rnd(2, 9), w = rnd(1, 9), r = rnd(1, d - 1), im = w * d + r;
      return S.armar('mixto', T('Write the mixed number as an improper fraction.', 'Escriba el número mixto como fracción impropia.'), w + ' ' + crudo(r, d), crudo(im, d), [crudo(w * r + d, d), crudo(w + r, d), crudo(im, d * w), crudo(w * d, r)],
        [T('Whole × denominator + numerator: ', 'Entero × denominador + numerador: ') + w + ' × ' + d + ' + ' + r + ' = ' + im + '.', T('Keep the denominator: ', 'Se conserva el denominador: ') + crudo(im, d) + '.']); }
    if (t === 1) { var d2 = rnd(2, 9), n2; do { n2 = rnd(d2 + 1, d2 * 9); } while (n2 % d2 === 0);
      var w2 = Math.floor(n2 / d2), r2 = n2 % d2;
      return S.armar('mixto', T('Write the improper fraction as a mixed number.', 'Escriba la fracción impropia como número mixto.'), crudo(n2, d2), w2 + ' ' + crudo(r2, d2), [r2 + ' ' + crudo(w2, d2), (w2 + 1) + ' ' + crudo(r2, d2), w2 + ' ' + crudo(d2 - r2, d2)],
        [n2 + ' ÷ ' + d2 + ' = ' + w2 + T(' with a remainder of ', ' con residuo ') + r2 + '.', T('The remainder goes over the same denominator: ', 'El residuo va sobre el mismo denominador: ') + w2 + ' ' + crudo(r2, d2) + '.']); }
    var d3 = pick([2, 3, 4, 5, 6, 8]), d4 = pick([2, 3, 4, 6, 8]), w3 = rnd(1, 5), w4 = rnd(1, 4), r3 = rnd(1, d3 - 1), r4 = rnd(1, d4 - 1), L = mcm(d3, d4);
    var A = (w3 * d3 + r3) * L / d3, B = (w4 * d4 + r4) * L / d4, resta = t === 3;
    if (resta && A <= B) { var tw = w3; w3 = w4 + rnd(1, 3); A = (w3 * d3 + r3) * L / d3; if (A <= B) return genMixto(); }
    var n = resta ? A - B : A + B;
    return S.armar('mixto', Q, w3 + ' ' + crudo(r3, d3) + (resta ? ' ' + M + ' ' : ' + ') + w4 + ' ' + crudo(r4, d4), mx(n, L), [mx(n + L, L), n > L ? mx(n - L, L) : mx(n + 2, L), resta ? mx(A + B, L) : (w3 + w4) + ' ' + crudo(r3 + r4, d3 + d4), mx(n + 1, L)],
      [T('Change each mixed number to an improper fraction with the common denominator ', 'Se pasa cada mixto a fracción impropia con denominador común ') + L + ': ' + crudo(A, L) + (resta ? ' ' + M + ' ' : ' + ') + crudo(B, L) + '.', '= ' + crudo(n, L) + ' = ' + mx(n, L) + '.']);
  }

  /* 6 · Simplify and compare */
  function genSimp() {
    if (Math.random() < 0.5) {
      var d = rnd(2, 9), n; do { n = rnd(1, d - 1); } while (mcd(n, d) !== 1); var k = rnd(2, 8);
      return S.armar('simp', T('Simplify the fraction.', 'Simplifique la fracción.'), crudo(n * k, d * k), crudo(n, d), [crudo(n * k / (k > 2 && k % 2 === 0 ? 2 : 1), d * k / (k > 2 && k % 2 === 0 ? 2 : 1)), crudo(n + 1, d), crudo(n, d + 1), crudo(d, n)],
        [T('Divide the numerator and the denominator by their greatest common factor, ', 'Se dividen el numerador y el denominador entre su máximo común divisor, ') + k + ':', (n * k) + ' ÷ ' + k + ' = ' + n + '; ' + (d * k) + ' ÷ ' + k + ' = ' + d + ' → ' + crudo(n, d) + '.']);
    }
    var b1 = rnd(3, 9), b2 = rnd(3, 9), a1 = rnd(1, b1 - 1), a2 = rnd(1, b2 - 1);
    if (a1 * b2 === a2 * b1) return genSimp();
    var mayor = a1 * b2 > a2 * b1 ? crudo(a1, b1) : crudo(a2, b2);
    return S.armar('simp', T('Which fraction is <strong>greater</strong>?', '¿Qué fracción es <strong>mayor</strong>?'), crudo(a1, b1) + ' &nbsp;' + T('or', 'o') + '&nbsp; ' + crudo(a2, b2), mayor,
      [a1 * b2 > a2 * b1 ? crudo(a2, b2) : crudo(a1, b1), T('They are equal', 'Son iguales'), T('It cannot be known', 'No se puede saber')],
      [T('Cross-multiply: ', 'Se multiplica en cruz: ') + a1 + ' × ' + b2 + ' = ' + (a1 * b2) + T(' and ', ' y ') + a2 + ' × ' + b1 + ' = ' + (a2 * b1) + '.', T('The larger product goes with the greater fraction: ', 'El producto mayor corresponde a la fracción mayor: ') + mayor + '.'],
      { fijo: [crudo(a1, b1), crudo(a2, b2), T('They are equal', 'Son iguales'), T('It cannot be known', 'No se puede saber')] });
  }

  S.iniciar({
    todo: T('All six categories', 'Las seis categorías'),
    orden: ['homo', 'hetero', 'mult', 'div', 'mixto', 'simp'],
    cats: {
      homo: { id: T('same-denominator', 'mismo-denominador'), nombre: T('Same denominators', 'Mismo denominador'), desc: T('Add and subtract like fractions', 'Sumar y restar fracciones homogéneas'), color: '#1565c0', gen: genHomo, tiempo: 35,
        consejo: T('With equal denominators, add or subtract only the numerators.', 'Con denominadores iguales, se suman o restan solo los numeradores.'), lec: lec('4-2'), inter: pra('4-2') },
      hetero: { id: T('different-denominators', 'distinto-denominador'), nombre: T('Different denominators', 'Distinto denominador'), desc: T('Find a common denominator first', 'Primero un denominador común'), color: '#6a1b9a', gen: genHetero, tiempo: 75,
        consejo: T('Find the least common denominator, rewrite both fractions, and then add or subtract the numerators.', 'Busque el mínimo común denominador, reescriba las dos fracciones y después sume o reste los numeradores.'), lec: lec('4-2'), inter: pra('4-2') },
      mult: { id: T('multiply', 'multiplicar'), nombre: T('Multiply', 'Multiplicar'), desc: T('Fractions and whole numbers', 'Fracciones y enteros'), color: '#00695c', gen: genMult, tiempo: 45,
        consejo: T('Numerator × numerator and denominator × denominator; simplify at the end (or before, by canceling).', 'Numerador por numerador y denominador por denominador; simplifique al final (o antes, cancelando).'), lec: lec('4-3'), inter: pra('4-3') },
      div: { id: T('divide', 'dividir'), nombre: T('Divide', 'Dividir'), desc: T('Multiply by the reciprocal', 'Multiplicar por el recíproco'), color: '#ad1457', gen: genDiv, tiempo: 60,
        consejo: T('Keep the first fraction, change ÷ to ×, and flip the second fraction.', 'Deje la primera fracción, cambie ÷ por × y voltee la segunda fracción.'), lec: lec('4-3'), inter: pra('4-3') },
      mixto: { id: T('mixed-numbers', 'mixtos'), nombre: T('Mixed numbers', 'Números mixtos'), desc: T('Convert, add, and subtract', 'Convertir, sumar y restar'), color: '#5C3900', gen: genMixto, tiempo: 90,
        consejo: T('To operate with mixed numbers, change them to improper fractions first.', 'Para operar con mixtos, conviértalos primero en fracciones impropias.'), lec: lec('4-4'), inter: pra('4-4') },
      simp: { id: T('simplify-compare', 'simplificar-comparar'), nombre: T('Simplify and compare', 'Simplificar y comparar'), desc: T('Lowest terms; which is greater', 'Mínima expresión; cuál es mayor'), color: '#2e7d32', gen: genSimp, tiempo: 40,
        consejo: T('Divide both terms by the greatest common factor. To compare, cross-multiply.', 'Divida los dos términos entre el máximo común divisor. Para comparar, multiplique en cruz.'), lec: lec('4-1'), inter: pra('4-1') }
    }
  });
})();
