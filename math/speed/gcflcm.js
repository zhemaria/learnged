/* LearnGED · Speed practice bank: prime factors, GCF, and LCM (Level 1). Port of GEDparaHispanos math/fast_mcm_mcd. CC BY-NC-SA 4.0 */
(function () {
  'use strict';
  var S = SPD, T = S.T, rnd = S.rnd, pick = S.pick, mcd = S.mcd, mcm = S.mcm, fr = S.fr;
  var LEC = T('lesson-4-1-gcf-lcm.html', 'leccion-4-1-mcd-mcm.html'), PRA = T('practice-4-1-gcf-lcm.html', 'practica-4-1-mcd-mcm.html');
  var GCF = T('GCF', 'MCD'), LCM = T('LCM', 'MCM');
  function primos(n) { var f = [], p = 2; while (n > 1) { while (n % p === 0) { f.push(p); n /= p; } p++; } return f; }
  function escribe(f) { var c = {}; f.forEach(function (p) { c[p] = (c[p] || 0) + 1; }); return Object.keys(c).map(function (p) { return c[p] > 1 ? p + '<sup>' + c[p] + '</sup>' : p; }).join(' × '); }
  function compuesto() { var n; do { n = pick([2, 2, 2, 3, 3, 5]) * pick([2, 3, 5, 7]) * pick([1, 2, 3, 5]) * pick([1, 2, 3]); } while (n < 12 || n > 180 || primos(n).length < 3); return n; }
  function esPrimo(n) { return n > 1 && primos(n).length === 1; }

  /* 1 · Prime factors */
  function genPrimos() {
    var t = rnd(0, 2);
    if (t === 0) { var n = compuesto(), f = primos(n), ok = escribe(f);
      var d1 = f.slice(); d1[0] = d1[0] === 2 ? 4 : d1[0] * 2; d1.splice(1, 1);
      var otro = compuesto(); while (otro === n) otro = compuesto();
      return S.armar('primos', T('What is the <strong>prime factorization</strong> of', '¿Cuál es la <strong>descomposición en factores primos</strong> de') + ' <strong>' + n + '</strong>?', '', ok,
        [escribe(d1), escribe(primos(otro)), escribe(f.slice(0, -1).concat([f[f.length - 1] + 2]).filter(function (x) { return x; })), escribe(f.slice(1))],
        [T('Divide by the smallest prime again and again: ', 'Se divide entre el primo más pequeño una y otra vez: ') + f.join(' × ') + ' = ' + n + '.', T('Check: every factor must be prime, and the product must give ', 'Comprobación: cada factor debe ser primo y el producto debe dar ') + n + '.']); }
    if (t === 1) { var m = compuesto(), g = primos(m), mayor = g[g.length - 1];
      return S.armar('primos', T('What is the <strong>greatest prime factor</strong> of', '¿Cuál es el <strong>mayor factor primo</strong> de') + ' <strong>' + m + '</strong>?', '', String(mayor),
        [String(m / g[0]), String(g[0]), String(mayor * 2), String(m)], [m + ' = ' + g.join(' × ') + '.', T('The greatest prime in the list is ', 'El mayor primo de la lista es ') + mayor + '.']); }
    var pr = pick([23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]), no = [];
    while (no.length < 5) { var c = pick([21, 27, 33, 39, 49, 51, 57, 63, 69, 77, 81, 87, 91, 93]); if (no.indexOf(c) < 0) no.push(c); }
    return S.armar('primos', T('Which of these numbers is <strong>prime</strong>?', '¿Cuál de estos números es <strong>primo</strong>?'), '', String(pr), no.map(String),
      [pr + T(' has only two factors: 1 and itself.', ' solo tiene dos divisores: 1 y él mismo.'), T('The others look prime but are not: ', 'Los otros parecen primos, pero no lo son: ') + no.slice(0, 3).map(function (x) { return x + ' = ' + primos(x).join(' × '); }).join('; ') + '.']);
  }

  function parMCD() { var g = pick([2, 3, 4, 5, 6, 8, 9, 12]), a, b; do { a = g * rnd(2, 9); b = g * rnd(2, 9); } while (a === b || mcd(a, b) !== g || a > 120 || b > 120); return [a, b, g]; }

  /* 2 · GCF */
  function genMCD() {
    var p = parMCD(), a = p[0], b = p[1], g = p[2], t = rnd(0, 1);
    var texto = t === 0 ? T('What is the <strong>GCF</strong> (greatest common factor) of', '¿Cuál es el <strong>MCD</strong> (máximo común divisor) de') + ' <strong>' + a + '</strong> ' + T('and', 'y') + ' <strong>' + b + '</strong>?'
      : T('What is the <strong>greatest number</strong> that divides both', '¿Cuál es el <strong>mayor número</strong> que divide exactamente a') + ' <strong>' + a + '</strong> ' + T('and', 'y a') + ' <strong>' + b + '</strong>' + T(' evenly?', '?');
    return S.armar('mcd', texto, '', String(g), [String(mcm(a, b)), String(g / 2 === Math.round(g / 2) && g > 2 ? g / 2 : g * 2), String(Math.min(a, b)), String(a * b)],
      [a + ' = ' + escribe(primos(a)) + '; ' + b + ' = ' + escribe(primos(b)) + '.', T('The GCF uses the common primes with the smaller exponent: ', 'El MCD usa los primos comunes con el menor exponente: ') + g + '.']);
  }

  /* 3 · LCM */
  function genMCM() {
    var a, b; do { a = rnd(4, 18); b = rnd(4, 18); } while (a === b || mcm(a, b) === a * b && Math.random() < 0.5 || mcm(a, b) === Math.max(a, b));
    var L = mcm(a, b), t = rnd(0, 1);
    var texto = t === 0 ? T('What is the <strong>LCM</strong> (least common multiple) of', '¿Cuál es el <strong>MCM</strong> (mínimo común múltiplo) de') + ' <strong>' + a + '</strong> ' + T('and', 'y') + ' <strong>' + b + '</strong>?'
      : T('What is the <strong>least number</strong> (not zero) that is a multiple of both', '¿Cuál es el <strong>menor número</strong> (distinto de cero) que es múltiplo de') + ' <strong>' + a + '</strong> ' + T('and', 'y de') + ' <strong>' + b + '</strong>?';
    return S.armar('mcm', texto, '', String(L), [String(a * b), String(mcd(a, b)), String(L * 2), String(a + b)],
      [a + ' = ' + escribe(primos(a)) + '; ' + b + ' = ' + escribe(primos(b)) + '.', T('The LCM uses every prime with the greater exponent: ', 'El MCM usa todos los primos con el mayor exponente: ') + L + (L !== a * b ? T('. (Multiplying ' + a + ' × ' + b + ' = ' + (a * b) + ' gives a common multiple, but not the least.)', '. (Multiplicar ' + a + ' × ' + b + ' = ' + (a * b) + ' da un múltiplo común, pero no el menor.)') : '.')]);
  }

  /* 4 · Decide: GCF or LCM */
  function genDecidir() {
    var t = rnd(0, 3), texto, ok, ex, r;
    if (t === 0) { var p = parMCD(); texto = T('Ana has <strong>' + p[0] + ' pencils</strong> and <strong>' + p[1] + ' erasers</strong>. She wants to make identical kits with nothing left over. What is the greatest number of kits she can make?', 'Ana tiene <strong>' + p[0] + ' lápices</strong> y <strong>' + p[1] + ' borradores</strong>. Quiere armar paquetes iguales sin que sobre nada. ¿Cuál es el mayor número de paquetes que puede armar?'); r = p[2]; ok = GCF; ex = T('“Greatest” and “split into equal groups”: it is the GCF of ', '«El mayor» y «repartir en grupos iguales»: es el MCD de ') + p[0] + T(' and ', ' y ') + p[1] + ' = ' + r + '.'; }
    else if (t === 1) { var a = pick([6, 8, 10, 12, 15]), b = pick([4, 9, 14, 16, 18, 20]); if (a === b) b += 2; r = mcm(a, b); texto = T('One bus leaves every <strong>' + a + ' minutes</strong> and another every <strong>' + b + ' minutes</strong>. They both leave at 8:00. In how many minutes will they leave together again?', 'Un autobús sale cada <strong>' + a + ' minutos</strong> y otro cada <strong>' + b + ' minutos</strong>. Los dos salen a las 8:00. ¿Dentro de cuántos minutos volverán a salir juntos?'); ok = LCM; ex = T('“Again at the same time”: it is the LCM of ', '«Volver a coincidir»: es el MCM de ') + a + T(' and ', ' y ') + b + ' = ' + r + '.'; }
    else if (t === 2) { var q = parMCD(); r = q[2]; texto = T('A rectangular yard is <strong>' + q[0] + ' ft</strong> by <strong>' + q[1] + ' ft</strong>. What is the largest square tile side (in feet) that covers it with no cutting?', 'Un patio rectangular mide <strong>' + q[0] + ' pies</strong> por <strong>' + q[1] + ' pies</strong>. ¿Cuál es el lado (en pies) de la baldosa cuadrada más grande que lo cubre sin cortar ninguna?'); ok = GCF; ex = T('The side must divide both lengths, and be as large as possible: GCF = ', 'El lado debe dividir las dos medidas y ser lo más grande posible: MCD = ') + r + '.'; }
    else { var c = pick([6, 8, 12]), d = pick([10, 15, 16, 20]); r = mcm(c, d); texto = T('Hot dogs come in packs of <strong>' + c + '</strong> and buns in packs of <strong>' + d + '</strong>. What is the least number of each you can buy to have the same amount?', 'Las salchichas vienen en paquetes de <strong>' + c + '</strong> y los panes en paquetes de <strong>' + d + '</strong>. ¿Cuál es la menor cantidad de cada uno que puede comprar para tener la misma cantidad?'); ok = LCM; ex = T('“Least” and “the same amount” of multiples: LCM of ', '«La menor» cantidad que es múltiplo de los dos: MCM de ') + c + T(' and ', ' y ') + d + ' = ' + r + '.'; }
    var otro = ok === GCF ? LCM : GCF;
    return S.armar('decidir', texto, '', String(r) + ' (' + ok + ')', [String(ok === GCF ? r * 2 : r / 2 === Math.round(r / 2) ? r / 2 : r + 2) + ' (' + ok + ')', String(t % 2 ? mcd.apply(null, t === 1 ? [10, 4] : [6, 4]) : r * 3) + ' (' + otro + ')', String(r + (ok === GCF ? 6 : 12)) + ' (' + otro + ')'],
      [ex, T('Tip: “split” or “the largest” → GCF; “together again” or “the least” → LCM.', 'Pista: «repartir» o «el mayor» → MCD; «volver a coincidir» o «el menor» → MCM.')]);
  }

  /* 5 · Applications to fractions */
  function genAplic() {
    if (Math.random() < 0.5) {
      var p = parMCD(), a = Math.min(p[0], p[1]), b = Math.max(p[0], p[1]), g = p[2];
      return S.armar('aplic', T('Dividing the numerator and the denominator by their GCF, the fraction', 'Al dividir el numerador y el denominador entre su MCD, la fracción') + ' ' + fr(a, b, true) + ' ' + T('becomes:', 'queda:'), '', fr(a, b),
        [fr(a / 2 === Math.round(a / 2) && b / 2 === Math.round(b / 2) && g > 2 ? a / 2 : a + 1, a / 2 === Math.round(a / 2) && b / 2 === Math.round(b / 2) && g > 2 ? b / 2 : b + 1, true), fr(b / g, a / g, true), fr(a / g + 1, b / g, true), fr(a - g, b - g, true)],
        [T('GCF of ', 'MCD de ') + a + T(' and ', ' y ') + b + ' = ' + g + '.', a + ' ÷ ' + g + ' = ' + (a / g) + '; ' + b + ' ÷ ' + g + ' = ' + (b / g) + ' → ' + fr(a, b) + '.']);
    }
    var d1 = pick([4, 6, 8, 9, 10, 12]), d2 = pick([6, 9, 10, 15, 16]); if (d1 === d2 || mcm(d1, d2) === d1 * d2 && Math.random() < 0.5) return genAplic();
    var L = mcm(d1, d2);
    return S.armar('aplic', T('To add', 'Para sumar') + ' ' + fr(1, d1, true) + ' + ' + fr(1, d2, true) + T(', what is the <strong>least common denominator</strong>?', ', ¿cuál es el <strong>mínimo común denominador</strong>?'), '', String(L),
      [String(d1 * d2), String(d1 + d2), String(mcd(d1, d2)), String(L * 2)], [T('The least common denominator is the LCM of the denominators: LCM(', 'El mínimo común denominador es el MCM de los denominadores: MCM(') + d1 + ', ' + d2 + ') = ' + L + '.']);
  }

  S.iniciar({
    todo: T('All five categories', 'Las cinco categorías'),
    orden: ['primos', 'mcd', 'mcm', 'decidir', 'aplic'],
    cats: {
      primos: { id: T('prime-factors', 'factores-primos'), nombre: T('Prime factors', 'Factores primos'), desc: T('Factorization and prime numbers', 'Descomposición y números primos'), color: '#1565c0', gen: genPrimos, tiempo: 50,
        consejo: T('Divide by 2 as long as you can, then by 3, 5, 7… Write the repeated primes with exponents.', 'Divida entre 2 mientras se pueda, después entre 3, 5, 7… Escriba los primos repetidos con exponente.'), lec: LEC, inter: PRA },
      mcd: { id: T('gcf', 'mcd'), nombre: T('GCF', 'MCD'), desc: T('Greatest common factor', 'Máximo común divisor'), color: '#6a1b9a', gen: genMCD, tiempo: 55,
        consejo: T('The GCF is never greater than the smaller number. Use the common primes with the smaller exponent.', 'El MCD nunca es mayor que el número menor. Use los primos comunes con el menor exponente.'), lec: LEC, inter: PRA },
      mcm: { id: T('lcm', 'mcm'), nombre: T('LCM', 'MCM'), desc: T('Least common multiple', 'Mínimo común múltiplo'), color: '#00695c', gen: genMCM, tiempo: 55,
        consejo: T('The LCM is never less than the larger number. Use every prime with the greater exponent.', 'El MCM nunca es menor que el número mayor. Use todos los primos con el mayor exponente.'), lec: LEC, inter: PRA },
      decidir: { id: T('decide', 'decidir'), nombre: T('GCF or LCM?', '¿MCD o MCM?'), desc: T('Word problems', 'Problemas con palabras'), color: '#ad1457', gen: genDecidir, tiempo: 60,
        consejo: T('Split into equal groups or find the largest → GCF. Meet again or find the least common amount → LCM.', 'Repartir en grupos iguales o buscar el mayor → MCD. Volver a coincidir o buscar la menor cantidad común → MCM.'), lec: LEC, inter: PRA },
      aplic: { id: T('fractions', 'fracciones'), nombre: T('With fractions', 'Con fracciones'), desc: T('Simplify with the GCF; common denominator with the LCM', 'Simplificar con el MCD; denominador común con el MCM'), color: '#5C3900', gen: genAplic, tiempo: 45,
        consejo: T('The GCF simplifies fractions in one step; the LCM of the denominators is the least common denominator.', 'El MCD simplifica fracciones en un paso; el MCM de los denominadores es el mínimo común denominador.'), lec: LEC, inter: PRA }
    }
  });
})();
