/* LearnGED · Speed practice bank: algebraic language (Level 3). Port of GEDparaHispanos math/fast_len_alg. CC BY-NC-SA 4.0 */
(function () {
  'use strict';
  var S = SPD, T = S.T, rnd = S.rnd, pick = S.pick, M = S.MENOS;
  function lec(n) { return T('lesson-' + n + '.html', 'leccion-' + n + '.html'); }
  function pra(n) { return T('practice-' + n + '.html', 'practica-' + n + '.html'); }
  var x = '<i>x</i>', Q = T('Which expression means:', '¿Qué expresión significa:'), QE = T('Which equation means:', '¿Qué ecuación significa:');
  function frase(s) { return '«' + s + '»'; }
  function fraseEN(s) { return '“' + s + '”'; }
  function F(en, es) { return T(fraseEN(en), frase(es)); }
  function cuenta(q) { return T('', '') + q + (S.EN ? '' : '?'); }
  var frg = S.frg;

  /* 1 · Add and subtract */
  function genSuma() {
    var n = rnd(2, 15), t = rnd(0, 3), f, ok, dis, ex;
    if (t === 0) { f = F('a number increased by ' + n, 'un número aumentado en ' + n); ok = x + ' + ' + n; dis = [n + x, x + ' ' + M + ' ' + n, n + ' ' + M + ' ' + x]; ex = T('“Increased by” means add.', '«Aumentado en» significa sumar.'); }
    else if (t === 1) { f = F(n + ' less than a number', n + ' menos que un número'); ok = x + ' ' + M + ' ' + n; dis = [n + ' ' + M + ' ' + x, x + ' + ' + n, n + x]; ex = T('Classic trap: “' + n + ' less than x” starts with x and takes away ' + n + ': x − ' + n + '.', 'Trampa clásica: «' + n + ' menos que x» parte de x y le quita ' + n + ': x − ' + n + '.'); }
    else if (t === 2) { f = F('the sum of a number and ' + n, 'la suma de un número y ' + n); ok = x + ' + ' + n; dis = [n + x, x + ' ' + M + ' ' + n, x + ' × ' + n]; ex = T('“The sum” means add.', '«La suma» significa sumar.'); }
    else { f = F('a number decreased by ' + n, 'un número disminuido en ' + n); ok = x + ' ' + M + ' ' + n; dis = [n + ' ' + M + ' ' + x, x + ' + ' + n, frg(x, n)]; ex = T('“Decreased by” means subtract from the number.', '«Disminuido en» significa restar al número.'); }
    return S.armar('suma', Q + ' ' + f + (S.EN ? '?' : '?'), '', ok, dis, [ex]);
  }

  /* 2 · Multiply and divide */
  function genMult() {
    var n = rnd(3, 12), t = rnd(0, 3), f, ok, dis, ex;
    if (t === 0) { f = F('twice a number', 'el doble de un número'); ok = '2' + x; dis = [x + '²', x + ' + 2', frg(x, '2')]; ex = T('Twice = two times: 2x. Trap: x² is x times x.', 'El doble = dos veces: 2x. Trampa: x² es x por x.'); }
    else if (t === 1) { f = F('three times a number', 'el triple de un número'); ok = '3' + x; dis = [x + '³', x + ' + 3', frg(x, '3')]; ex = T('Three times = 3x.', 'El triple = tres veces: 3x.'); }
    else if (t === 2) { f = F('a number divided by ' + n, 'un número dividido entre ' + n); ok = frg(x, n); dis = [frg(n, x), n + x, x + ' ' + M + ' ' + n]; ex = T('The number goes on top and ' + n + ' on the bottom. The order matters.', 'El número va arriba y el ' + n + ' abajo. El orden importa.'); }
    else { f = F('the product of ' + n + ' and a number', 'el producto de ' + n + ' y un número'); ok = n + x; dis = [n + ' + ' + x, frg(x, n), x + '<sup>' + n + '</sup>']; ex = T('“Product” means multiply.', '«Producto» significa multiplicar.'); }
    return S.armar('mult', Q + ' ' + f + '?', '', ok, dis, [ex]);
  }

  /* 3 · Grouping */
  function genGrupo() {
    var n = rnd(2, 9), t = rnd(0, 3), f, ok, dis, ex;
    if (t === 0) { f = F('twice the sum of a number and ' + n, 'el doble de la suma de un número y ' + n); ok = '2(' + x + ' + ' + n + ')'; dis = ['2' + x + ' + ' + n, x + ' + 2 · ' + n, '(' + x + ' + ' + n + ')²']; ex = T('“The sum” goes in parentheses, and everything is doubled.', '«La suma» va entre paréntesis y todo se duplica.'); }
    else if (t === 1) { f = F('the square of the sum of a number and ' + n, 'el cuadrado de la suma de un número y ' + n); ok = '(' + x + ' + ' + n + ')²'; dis = [x + '² + ' + (n * n), x + '² + ' + n, '2(' + x + ' + ' + n + ')']; ex = T('First the sum, then the square: (x + ' + n + ')². It is not x² + ' + (n * n) + '.', 'Primero la suma y después el cuadrado: (x + ' + n + ')². No es x² + ' + (n * n) + '.'); }
    else if (t === 2) { f = F(n + ' times the difference of a number and 4', n + ' veces la diferencia de un número y 4'); ok = n + '(' + x + ' ' + M + ' 4)'; dis = [n + x + ' ' + M + ' 4', n + '(4 ' + M + ' ' + x + ')', n + x + ' ' + M + ' ' + (4 * n + 1)]; ex = T('The difference (x − 4) goes in parentheses and is multiplied by ' + n + '.', 'La diferencia (x − 4) va entre paréntesis y se multiplica por ' + n + '.'); }
    else { f = F('half the sum of a number and ' + n, 'la mitad de la suma de un número y ' + n); ok = frg(x + ' + ' + n, '2'); dis = [frg(x, '2') + ' + ' + n, '2(' + x + ' + ' + n + ')', x + ' + ' + frg(n, '2')]; ex = T('The whole sum is divided by 2.', 'Toda la suma se divide entre 2.'); }
    return S.armar('grupo', Q + ' ' + f + '?', '', ok, dis, [ex]);
  }

  /* 4 · From symbols to words */
  function genPalabras() {
    var n = rnd(3, 9), t = rnd(0, 3), e, ok, dis;
    if (t === 0) { e = '2' + x + ' + ' + n; ok = T(n + ' more than twice a number', n + ' más que el doble de un número'); dis = [T('twice the sum of a number and ' + n, 'el doble de la suma de un número y ' + n), T(n + ' more than a number squared', n + ' más que el cuadrado de un número'), T('twice a number, minus ' + n, 'el doble de un número menos ' + n)]; }
    else if (t === 1) { e = x + ' ' + M + ' ' + n; ok = T(n + ' less than a number', n + ' menos que un número'); dis = [T('a number less than ' + n, 'un número menos que ' + n), T(n + ' minus a number', n + ' menos un número'), T(n + ' more than a number', n + ' más que un número')]; }
    else if (t === 2) { e = frg(x, n); ok = T('a number divided by ' + n, 'un número dividido entre ' + n); dis = [T(n + ' divided by a number', n + ' dividido entre un número'), T(n + ' times a number', n + ' veces un número'), T('a number minus ' + n, 'un número menos ' + n)]; }
    else { e = '3(' + x + ' + ' + n + ')'; ok = T('three times the sum of a number and ' + n, 'el triple de la suma de un número y ' + n); dis = [T('three times a number, plus ' + n, 'el triple de un número más ' + n), T('the sum of three times a number and ' + n, 'la suma del triple de un número y ' + n), T('a number plus three times ' + n, 'un número más el triple de ' + n)]; }
    return S.armar('palabras', T('Which phrase describes the expression?', '¿Qué frase describe la expresión?'), e, ok, dis,
      [T('Read the order of the operations: what is done to x first, and what comes after.', 'Lea el orden de las operaciones: qué se le hace primero a x y qué viene después.'), e + ' → ' + ok + '.']);
  }

  /* 5 · Equations */
  function genEcuacion() {
    var t = rnd(0, 3), f, ok, dis, ex, n, m;
    if (t === 0) { n = rnd(3, 15); m = n + rnd(5, 30); f = F('a number increased by ' + n + ' is ' + m, 'un número aumentado en ' + n + ' es ' + m); ok = x + ' + ' + n + ' = ' + m; dis = [x + ' = ' + n + ' + ' + m, n + x + ' = ' + m, x + ' ' + M + ' ' + n + ' = ' + m]; ex = T('“Is” means “=”. Then x = ' + (m - n) + '.', '«Es» significa «=». Entonces x = ' + (m - n) + '.'); }
    else if (t === 1) { n = rnd(2, 9); m = 2 * rnd(3, 15) - n; f = F('twice a number minus ' + n + ' is ' + m, 'el doble de un número menos ' + n + ' es ' + m); ok = '2' + x + ' ' + M + ' ' + n + ' = ' + m; dis = ['2(' + x + ' ' + M + ' ' + n + ') = ' + m, n + ' ' + M + ' 2' + x + ' = ' + m, x + '² ' + M + ' ' + n + ' = ' + m]; ex = T('Twice the number (2x), minus ' + n + ', equals ' + m + '.', 'El doble del número (2x), menos ' + n + ', es igual a ' + m + '.'); }
    else if (t === 2) { n = 3 * rnd(3, 20); f = F('three times a number is ' + n, 'el triple de un número es ' + n); ok = '3' + x + ' = ' + n; dis = [x + ' + 3 = ' + n, x + '³ = ' + n, frg(x, '3') + ' = ' + n]; ex = T('3x = ' + n + ', so x = ' + (n / 3) + '.', '3x = ' + n + ', así que x = ' + (n / 3) + '.'); }
    else { m = 2 * rnd(10, 40) + 1; f = F('the sum of a number and the next consecutive number is ' + m, 'la suma de un número y su consecutivo es ' + m); ok = x + ' + (' + x + ' + 1) = ' + m; dis = [x + ' + ' + x + ' = ' + m, x + '(' + x + ' + 1) = ' + m, x + ' + 1 = ' + m]; ex = T('The next consecutive number is x + 1. Then 2x + 1 = ' + m + ' and x = ' + ((m - 1) / 2) + '.', 'El consecutivo de x es x + 1. Entonces 2x + 1 = ' + m + ' y x = ' + ((m - 1) / 2) + '.'); }
    return S.armar('ecua', QE + ' ' + f + '?', '', ok, dis, [ex]);
  }

  S.iniciar({
    todo: T('All five categories', 'Las cinco categorías'),
    orden: ['suma', 'mult', 'grupo', 'palabras', 'ecua'],
    cats: {
      suma: { id: T('add-subtract', 'sumar-restar'), nombre: T('Add and subtract', 'Sumar y restar'), desc: T('Increased by, less than, decreased by', 'Aumentado en, menos que, disminuido en'), color: '#1565c0', gen: genSuma, tiempo: 30,
        consejo: T('“n less than x” is x − n: the order is reversed with respect to the words.', '«n menos que x» es x − n: el orden se invierte respecto de las palabras.'), lec: lec('4-1'), inter: pra('4-1') },
      mult: { id: T('multiply-divide', 'multiplicar-dividir'), nombre: T('Multiply and divide', 'Multiplicar y dividir'), desc: T('Twice, three times, product, divided by', 'Doble, triple, producto, dividido entre'), color: '#6a1b9a', gen: genMult, tiempo: 30,
        consejo: T('Twice is 2x, not x². “Divided by” keeps the order: the first one goes on top.', 'El doble es 2x, no x². «Dividido entre» respeta el orden: el primero va arriba.'), lec: lec('4-1'), inter: pra('4-1') },
      grupo: { id: T('grouping', 'agrupar'), nombre: T('Grouping', 'Agrupaciones'), desc: T('Twice the sum, square of the sum, half the sum', 'Doble de la suma, cuadrado de la suma, mitad de la suma'), color: '#00695c', gen: genGrupo, tiempo: 45,
        consejo: T('When the words say “the sum” or “the difference” of something, that part goes in parentheses.', 'Cuando las palabras dicen «la suma» o «la diferencia» de algo, esa parte va entre paréntesis.'), lec: lec('4-1'), inter: pra('4-1') },
      palabras: { id: T('to-words', 'a-palabras'), nombre: T('From symbols to words', 'De símbolos a palabras'), desc: T('Read an expression aloud', 'Leer una expresión en voz alta'), color: '#ad1457', gen: genPalabras, tiempo: 40,
        consejo: T('Read the expression in the order the operations are done to x.', 'Lea la expresión en el orden en que se le hacen las operaciones a x.'), lec: lec('4-1'), inter: pra('4-1') },
      ecua: { id: T('equations', 'ecuaciones'), nombre: T('Equations', 'Ecuaciones'), desc: T('“Is” means equals', '«Es» significa igual'), color: '#5C3900', gen: genEcuacion, tiempo: 45,
        consejo: T('Translate each part, and put the “=” where the words say “is” or “equals.”', 'Traduzca cada parte y ponga el «=» donde las palabras dicen «es» o «es igual a».'), lec: lec('4-2'), inter: pra('4-2') }
    }
  });
})();
