/* LearnGED · Speed practice bank: probability and counting (Level 3). Port of GEDparaHispanos math/fast_probabilidad. CC BY-NC-SA 4.0 */
(function () {
  'use strict';
  var S = SPD, T = S.T, rnd = S.rnd, pick = S.pick, fr = S.fr, num = S.num, pct = S.pct;
  function lec(n) { return T('lesson-' + n + '.html', 'leccion-' + n + '.html'); }
  function pra(n) { return T('practice-' + n + '.html', 'practica-' + n + '.html'); }
  function fact(n) { return n <= 1 ? 1 : n * fact(n - 1); }
  function P(n, r) { return fact(n) / fact(n - r); }
  function C(n, r) { return P(n, r) / fact(r); }
  function relleno(n, d) { return function (i) { var a = Math.max(1, n + pick([-2, -1, 1, 2]) * i % 5), b = d + pick([0, 1, -1]) * (i % 3); return b > a ? fr(a, b) : fr(a, a + 2); }; }

  /* 1 · Simple probability */
  function genSimple() {
    var t = rnd(0, 2);
    if (t === 0) { var r = rnd(2, 8), a = rnd(2, 8), v = rnd(1, 6), tot = r + a + v, col = pick([[r, T('red', 'roja')], [a, T('blue', 'azul')], [v, T('green', 'verde')]]);
      return S.armar('simple', T('A bag has <strong>' + r + ' red</strong>, <strong>' + a + ' blue</strong>, and <strong>' + v + ' green</strong> marbles. One is picked at random. What is the probability that it is <strong>' + col[1] + '</strong>?', 'Una bolsa tiene <strong>' + r + ' canicas rojas</strong>, <strong>' + a + ' azules</strong> y <strong>' + v + ' verdes</strong>. Se saca una al azar. ¿Cuál es la probabilidad de que sea <strong>' + col[1] + '</strong>?'), '', fr(col[0], tot),
        [fr(col[0], tot - col[0]), fr(tot - col[0], tot), fr(1, 3), fr(col[0] + 1, tot)], [T('Favorable outcomes ÷ total outcomes: ', 'Casos favorables ÷ casos posibles: ') + col[0] + ' ÷ ' + tot + ' = ' + fr(col[0], tot) + '.'], { relleno: relleno(col[0], tot) }); }
    if (t === 1) { var k = pick([2, 4]), f = 6 - k;
      return S.armar('simple', T('A die is rolled. What is the probability of getting a number <strong>greater than ' + k + '</strong>?', 'Se lanza un dado. ¿Cuál es la probabilidad de sacar un número <strong>mayor que ' + k + '</strong>?'), '', fr(f, 6),
        [fr(k, 6), fr(f + 1, 6), fr(1, 6), fr(f, 5)], [T('Greater than ', 'Mayores que ') + k + ': ' + Array.apply(null, Array(f)).map(function (x, i) { return k + 1 + i; }).join(', ') + ' → ' + f + T(' of 6.', ' de 6.'), fr(f, 6, true) + ' = ' + fr(f, 6) + '.']); }
    var tot2 = pick([52]), q = pick([[4, T('a king', 'un rey')], [13, T('a heart', 'un corazón')], [26, T('a red card', 'una carta roja')], [12, T('a face card (J, Q, K)', 'una figura (J, Q, K)')]]);
    return S.armar('simple', T('A card is drawn from a standard deck of 52. What is the probability that it is <strong>' + q[1] + '</strong>?', 'Se saca una carta de una baraja estándar de 52. ¿Cuál es la probabilidad de que sea <strong>' + q[1] + '</strong>?'), '', fr(q[0], 52),
      [fr(1, q[0]), fr(52 - q[0], 52), fr(q[0], 48), fr(1, 52)], [q[0] + T(' favorable cards of 52: ', ' cartas favorables de 52: ') + fr(q[0], 52, true) + ' = ' + fr(q[0], 52) + '.']);
  }

  /* 2 · Complement and "or" */
  function genComplemento() {
    var t = rnd(0, 2);
    if (t === 0) { var d = pick([5, 7, 8, 9, 10, 12]), n = rnd(1, d - 1);
      return S.armar('comp', T('The probability that it rains tomorrow is ' + fr(n, d) + '. What is the probability that it does <strong>not</strong> rain?', 'La probabilidad de que llueva mañana es ' + fr(n, d) + '. ¿Cuál es la probabilidad de que <strong>no</strong> llueva?'), '', fr(d - n, d),
        [fr(n, d), fr(1, d), fr(d, d - n > 0 ? d + n : d + 1)], [T('An event and its complement add up to 1: ', 'Un suceso y su complemento suman 1: ') + '1 − ' + fr(n, d) + ' = ' + fr(d - n, d) + '.'], { relleno: relleno(d - n, d) }); }
    if (t === 1) { var p = pick([15, 20, 25, 35, 40, 65, 70]);
      return S.armar('comp', T('There is a <strong>' + p + '%</strong> chance that a flight is late. What is the chance that it is on time?', 'Hay un <strong>' + p + '%</strong> de probabilidad de que un vuelo se retrase. ¿Cuál es la probabilidad de que llegue a tiempo?'), '', pct(100 - p),
        [pct(p), pct(50), pct(100 + p)], ['100% − ' + p + '% = ' + (100 - p) + '%.']); }
    var r = rnd(2, 6), a = rnd(2, 6), v = rnd(2, 6), tot = r + a + v;
    return S.armar('comp', T('A bag has ' + r + ' red, ' + a + ' blue, and ' + v + ' green marbles. What is the probability of picking <strong>red or blue</strong>?', 'Una bolsa tiene ' + r + ' canicas rojas, ' + a + ' azules y ' + v + ' verdes. ¿Cuál es la probabilidad de sacar <strong>roja o azul</strong>?'), '', fr(r + a, tot),
      [fr(r * a, tot * tot), fr(r, tot), fr(v, tot), fr(r + a, tot + 1)], [T('“Or” with events that cannot happen together: add. ', '«O» con sucesos que no pueden ocurrir juntos: se suman. ') + fr(r, tot, true) + ' + ' + fr(a, tot, true) + ' = ' + fr(r + a, tot) + '.'], { relleno: relleno(r + a, tot) });
  }

  /* 3 · Compound events */
  function genCompuesto() {
    var t = rnd(0, 3);
    if (t === 0) { var n = rnd(2, 4), d = Math.pow(2, n);
      return S.armar('comp2', T('A coin is tossed <strong>' + n + ' times</strong>. What is the probability of getting heads every time?', 'Se lanza una moneda <strong>' + n + ' veces</strong>. ¿Cuál es la probabilidad de que salga cara todas las veces?'), '', fr(1, d),
        [fr(1, 2 * n), fr(n, d), fr(1, 2), fr(1, d * 2)], [T('Independent events: multiply. ', 'Sucesos independientes: se multiplica. ') + Array(n + 1).join('½ × ').slice(0, -3) + ' = ' + fr(1, d) + '.']); }
    if (t === 1) return S.armar('comp2', T('A die is rolled and a coin is tossed. What is the probability of getting a <strong>6 and heads</strong>?', 'Se lanza un dado y una moneda. ¿Cuál es la probabilidad de sacar <strong>6 y cara</strong>?'), '', fr(1, 12),
      [fr(1, 8), fr(2, 3), fr(1, 6), fr(7, 12)], [fr(1, 6) + ' × ' + fr(1, 2) + ' = ' + fr(1, 12) + '.']);
    var r = rnd(2, 6), a = rnd(2, 6), tot = r + a, con = t === 2;
    var num1 = r * (con ? r : r - 1), den1 = tot * (con ? tot : tot - 1);
    return S.armar('comp2', T('A bag has ' + r + ' red and ' + a + ' blue marbles. Two are picked <strong>' + (con ? 'with replacement' : 'without replacement') + '</strong>. What is the probability that both are red?', 'Una bolsa tiene ' + r + ' canicas rojas y ' + a + ' azules. Se sacan dos <strong>' + (con ? 'con reemplazo' : 'sin reemplazo') + '</strong>. ¿Cuál es la probabilidad de que las dos sean rojas?'), '', fr(num1, den1),
      [fr(r * (con ? r - 1 : r), tot * (con ? tot - 1 : tot)), fr(2 * r, tot), fr(r, tot), fr(r * r, tot * tot + 1)],
      [fr(r, tot, true) + ' × ' + fr(con ? r : r - 1, con ? tot : tot - 1, true) + ' = ' + fr(num1, den1) + '.', con ? T('With replacement, the second pick is the same as the first.', 'Con reemplazo, la segunda extracción es igual que la primera.') : T('Without replacement, there is one marble less (and one red less) for the second pick.', 'Sin reemplazo, para la segunda queda una canica menos (y una roja menos).')], { relleno: relleno(num1, den1) });
  }

  /* 4 · Counting principle */
  function genConteo() {
    var t = rnd(0, 2);
    if (t === 0) { var a = rnd(2, 5), b = rnd(3, 6), c = rnd(2, 4);
      return S.armar('conteo', T('A menu has <strong>' + a + ' soups</strong>, <strong>' + b + ' main dishes</strong>, and <strong>' + c + ' desserts</strong>. How many different meals with one of each can be made?', 'Un menú tiene <strong>' + a + ' sopas</strong>, <strong>' + b + ' platos fuertes</strong> y <strong>' + c + ' postres</strong>. ¿Cuántas comidas distintas con uno de cada uno se pueden armar?'), '', String(a * b * c),
        [String(a + b + c), String(a * b + c), String(a * b * c * 2)], [T('Counting principle: multiply the choices at each stage. ', 'Principio de conteo: se multiplican las opciones de cada etapa. ') + a + ' × ' + b + ' × ' + c + ' = ' + (a * b * c) + '.']); }
    if (t === 1) { var n = pick([3, 4]);
      return S.armar('conteo', T('A PIN has <strong>' + n + ' digits</strong> (0 to 9), and digits may repeat. How many PINs are possible?', 'Un PIN tiene <strong>' + n + ' dígitos</strong> (del 0 al 9) y se pueden repetir. ¿Cuántos PIN son posibles?'), '', num(Math.pow(10, n)),
        [num(P(10, n)), num(10 * n), num(Math.pow(9, n))], ['10' + (n === 3 ? ' × 10 × 10' : ' × 10 × 10 × 10') + ' = ' + num(Math.pow(10, n)) + '.']); }
    return S.armar('conteo', T('How many 3-digit numbers can be made with the digits 1 to 9 <strong>without repeating</strong> any?', '¿Cuántos números de 3 cifras se pueden formar con los dígitos del 1 al 9 <strong>sin repetir</strong> ninguno?'), '', num(504),
      [num(729), num(84), num(27)], ['9 × 8 × 7 = 504' + T(': one digit fewer at each place.', ': un dígito menos en cada lugar.')]);
  }

  /* 5 · Permutations and combinations */
  function genPermComb() {
    var t = rnd(0, 3), n;
    if (t === 0) { n = rnd(4, 6);
      return S.armar('perm', T('In how many ways can <strong>' + n + ' people</strong> stand in a line?', '¿De cuántas maneras se pueden formar <strong>' + n + ' personas</strong> en una fila?'), '', num(fact(n)),
        [num(n * n), num(fact(n - 1)), num(n * (n - 1))], [n + '! = ' + Array.apply(null, Array(n)).map(function (x, i) { return n - i; }).join(' × ') + ' = ' + num(fact(n)) + '.']); }
    if (t === 1) { n = rnd(6, 12);
      return S.armar('perm', T('A club of <strong>' + n + '</strong> members chooses a president and a secretary. In how many ways can it be done?', 'Un club de <strong>' + n + '</strong> miembros elige presidente y secretario. ¿De cuántas maneras puede hacerlo?'), '', num(P(n, 2)),
        [num(C(n, 2)), num(n * 2), num(n * n)], [T('The order matters (the jobs are different): ', 'El orden importa (los cargos son distintos): ') + '<sub>' + n + '</sub>P<sub>2</sub> = ' + n + ' × ' + (n - 1) + ' = ' + P(n, 2) + '.']); }
    if (t === 2) { n = rnd(5, 10);
      return S.armar('perm', T('How many different committees of <strong>3 people</strong> can be chosen from <strong>' + n + '</strong>?', '¿Cuántos comités distintos de <strong>3 personas</strong> se pueden elegir entre <strong>' + n + '</strong>?'), '', num(C(n, 3)),
        [num(P(n, 3)), num(n * 3), num(C(n, 2))], [T('A committee has no order: combination. ', 'Un comité no tiene orden: combinación. ') + '<sub>' + n + '</sub>C<sub>3</sub> = ' + P(n, 3) + ' ÷ 6 = ' + C(n, 3) + '.']); }
    var A = T('Choosing 4 toppings for a pizza', 'Elegir 4 ingredientes para una pizza'), B = T('Giving 1st, 2nd, and 3rd place in a race', 'Dar el 1.º, 2.º y 3.er lugar en una carrera');
    return S.armar('perm', T('In which situation does the <strong>order matter</strong>?', '¿En qué situación <strong>importa el orden</strong>?'), '', B,
      [A, T('Choosing 2 books to take on a trip', 'Elegir 2 libros para llevar de viaje'), T('Picking 5 cards for a hand', 'Sacar 5 cartas para una mano')],
      [T('Places in a race are different positions: changing the order changes the result (permutation).', 'Los lugares de una carrera son posiciones distintas: cambiar el orden cambia el resultado (permutación).'), T('Toppings, books, and cards in a hand are groups without order (combination).', 'Ingredientes, libros y cartas de una mano son grupos sin orden (combinación).')]);
  }

  S.iniciar({
    todo: T('All five categories', 'Las cinco categorías'),
    orden: ['simple', 'comp', 'comp2', 'conteo', 'perm'],
    cats: {
      simple: { id: T('simple', 'simple'), nombre: T('Simple probability', 'Probabilidad simple'), desc: T('Marbles, dice, and cards', 'Canicas, dados y cartas'), color: '#1565c0', gen: genSimple, tiempo: 45,
        consejo: T('Probability = favorable outcomes ÷ total outcomes. Simplify the fraction.', 'Probabilidad = casos favorables ÷ casos posibles. Simplifique la fracción.'), lec: T('../level-2/lesson-8-3.html', '../nivel-2/leccion-8-3.html'), inter: T('../level-2/practice-8-3.html', '../nivel-2/practica-8-3.html') },
      comp: { id: T('complement', 'complemento'), nombre: T('Complement and “or”', 'Complemento y «o»'), desc: T('Not happening; one or the other', 'Que no ocurra; uno u otro'), color: '#0e7490', gen: genComplemento, tiempo: 45,
        consejo: T('P(not A) = 1 − P(A). For “A or B” with events that cannot happen together, add the probabilities.', 'P(no A) = 1 − P(A). Para «A o B» con sucesos que no ocurren juntos, se suman las probabilidades.'), lec: lec('8-2'), inter: pra('8-2') },
      comp2: { id: T('compound', 'compuestos'), nombre: T('Compound events', 'Sucesos compuestos'), desc: T('“And”: with and without replacement', '«Y»: con y sin reemplazo'), color: '#9d174d', gen: genCompuesto, tiempo: 60,
        consejo: T('For “A and B,” multiply. Without replacement, the second fraction has one less in the total.', 'Para «A y B», se multiplica. Sin reemplazo, la segunda fracción tiene uno menos en el total.'), lec: lec('8-2'), inter: pra('8-2') },
      conteo: { id: T('counting', 'conteo'), nombre: T('Counting principle', 'Principio de conteo'), desc: T('Menus, PINs, and numbers', 'Menús, claves y números'), color: '#b45309', gen: genConteo, tiempo: 45,
        consejo: T('Multiply the number of choices at each step. If repeating is not allowed, each step has one choice fewer.', 'Multiplique el número de opciones de cada paso. Si no se puede repetir, cada paso tiene una opción menos.'), lec: lec('8-1'), inter: pra('8-1') },
      perm: { id: T('permutations', 'permutaciones'), nombre: T('Permutations and combinations', 'Permutaciones y combinaciones'), desc: T('Does the order matter?', '¿Importa el orden?'), color: '#166534', gen: genPermComb, tiempo: 60,
        consejo: T('If the order matters (places, jobs), it is a permutation; if not (groups, committees), a combination. On the calculator: nPr and nCr.', 'Si importa el orden (lugares, cargos), es permutación; si no (grupos, comités), combinación. En la calculadora: nPr y nCr.'), lec: lec('8-1'), inter: pra('8-1') }
    }
  });
})();
