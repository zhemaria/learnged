/* LearnGED · Speed practice bank: linear equations (Level 3). Port of GEDparaHispanos math/fast_algebra. CC BY-NC-SA 4.0 */
(function () {
  'use strict';
  var S = SPD, T = S.T, rnd = S.rnd, pick = S.pick, sg = S.sg, par = S.par, M = S.MENOS, frg = S.frg, $$ = S.dinero;
  function lec(n) { return T('lesson-' + n + '.html', 'leccion-' + n + '.html'); }
  function pra(n) { return T('practice-' + n + '.html', 'practica-' + n + '.html'); }
  var x = '<i>x</i>', Q = T('Solve for <i>x</i>.', 'Resuelva para <i>x</i>.');
  function nz(a, b) { var v; do { v = rnd(a, b); } while (v === 0); return v; }
  function mas(b) { return b < 0 ? ' ' + M + ' ' + Math.abs(b) : ' + ' + b; }
  function coef(a) { return a === 1 ? x : a === -1 ? M + x : sg(a) + x; }
  function sol(v) { return x + ' = ' + sg(v); }

  /* 1 · One and two steps: ax + b = c */
  function genDosPasos() {
    var a = nz(-9, 9), s = rnd(-10, 12), b = rnd(-15, 15); if (a === 1 && b === 0) b = 5;
    var c = a * s + b;
    return S.armar('dos', Q, coef(a) + mas(b) + ' = ' + sg(c), sol(s), [sol(s + 1), sol(-s), sol(c + b), sol((c + b) / a === Math.round((c + b) / a) ? (c + b) / a : s + 2)],
      [T('Undo the addition first: ', 'Primero se deshace la suma: ') + coef(a) + ' = ' + sg(c) + (b < 0 ? ' + ' + Math.abs(b) : ' ' + M + ' ' + b) + ' = ' + sg(c - b) + '.', T('Then divide by ', 'Después se divide entre ') + sg(a) + ': ' + x + ' = ' + sg(c - b) + ' ÷ ' + par(a) + ' = ' + sg(s) + '.']);
  }

  /* 2 · Variables on both sides */
  function genAmbos() {
    var a = nz(-6, 9), c; do { c = nz(-6, 9); } while (c === a); var s = rnd(-9, 9), b = rnd(-12, 12), d = (a - c) * s + b;
    return S.armar('ambos', Q, coef(a) + mas(b) + ' = ' + coef(c) + mas(d), sol(s), [sol(-s), sol(s + 1), sol((d + b) / (a - c) === Math.round((d + b) / (a - c)) ? (d + b) / (a - c) : s - 2), sol(d - b)],
      [(c < 0 ? T('Gather the x terms on one side: add ', 'Se reúnen las x en un lado: se suma ') + coef(-c) : T('Gather the x terms on one side: subtract ', 'Se reúnen las x en un lado: se resta ') + coef(c)) + T(' on both sides → ', ' en los dos lados → ') + coef(a - c) + mas(b) + ' = ' + sg(d) + '.',
       coef(a - c) + ' = ' + sg(d - b) + ' → ' + x + ' = ' + sg(s) + '.']);
  }

  /* 3 · Parentheses */
  function genParentesis() {
    var a = nz(-6, 7), b = nz(-9, 9), s = rnd(-8, 10), c = a * (s + b), t = rnd(0, 1);
    if (t === 0) {
      return S.armar('par', Q, sg(a) + '(' + x + mas(b) + ') = ' + sg(c), sol(s), [sol(c / a + b), sol((c - b) / a === Math.round((c - b) / a) ? (c - b) / a : s + 3), sol(-s), sol(s + 1)],
        [T('Distribute: ', 'Se distribuye: ') + coef(a) + mas(a * b) + ' = ' + sg(c) + T(' (or divide both sides by ', ' (o se dividen los dos lados entre ') + sg(a) + ').', x + mas(b) + ' = ' + sg(c / a) + ' → ' + x + ' = ' + sg(s) + '.']);
    }
    var k = rnd(2, 5), e = rnd(-10, 10), d = k * (s - b) + e;
    if (k * (s - b) + e !== d) return genParentesis();
    return S.armar('par', Q, k + '(' + x + mas(-b) + ')' + mas(e) + ' = ' + sg(d), sol(s), [sol(s + b), sol(-s), sol(s - 1), sol((d - e) / k)],
      [T('Distribute: ', 'Se distribuye: ') + k + x + mas(-k * b) + mas(e) + ' = ' + sg(d) + ' → ' + k + x + mas(-k * b + e) + ' = ' + sg(d) + '.', k + x + ' = ' + sg(d + k * b - e) + ' → ' + x + ' = ' + sg(s) + '.']);
  }

  /* 4 · Fractions */
  function genFracciones() {
    var a = pick([2, 3, 4, 5, 6]), q = rnd(-6, 8), s = a * q, b = rnd(-9, 9), c = q + b, t = rnd(0, 1);
    if (t === 0) {
      return S.armar('frac', Q, frg(x, a) + mas(b) + ' = ' + sg(c), sol(s), [sol(q), sol((c + b) * a), sol(s + a), sol(c * a)],
        [T('Undo the addition: ', 'Se deshace la suma: ') + frg(x, a) + ' = ' + sg(c - b) + '.', T('Multiply by ', 'Se multiplica por ') + a + ': ' + x + ' = ' + sg(c - b) + ' × ' + a + ' = ' + sg(s) + '.']);
    }
    var n = pick([2, 3]), d = pick([3, 4, 5]); if (n >= d) d = n + 1; var k = rnd(-5, 6), s2 = d * k, r2 = n * k;
    return S.armar('frac', Q, S.fr(n, d, true) + x + ' = ' + sg(r2), sol(s2), [sol(r2 * n / d === Math.round(r2 * n / d) ? r2 * n / d : s2 + d), sol(r2 * d), sol(k), sol(s2 + n)],
      [T('Multiply both sides by the reciprocal, ', 'Se multiplican los dos lados por el recíproco, ') + S.fr(d, n, true) + ':', x + ' = ' + sg(r2) + ' × ' + S.fr(d, n, true) + ' = ' + sg(s2) + '.']);
  }

  /* 5 · Word problems */
  function genProblemas() {
    var t = rnd(0, 2);
    if (t === 0) { var cuota = pick([20, 25, 30, 40]), hora = pick([8, 10, 12, 15]), h = rnd(2, 9), tot = cuota + hora * h;
      return S.armar('prob', T('A plumber charges a <strong>' + $$(cuota) + '</strong> visit fee plus <strong>' + $$(hora) + '</strong> per hour. The bill was <strong>' + $$(tot) + '</strong>. How many hours did he work?', 'Un plomero cobra <strong>' + $$(cuota) + '</strong> por la visita más <strong>' + $$(hora) + '</strong> por hora. La cuenta fue de <strong>' + $$(tot) + '</strong>. ¿Cuántas horas trabajó?'), '',
        String(h), [String(Math.round(tot / hora)), String(h + 1), String(Math.round((tot + cuota) / hora)), String(tot - cuota)],
        [cuota + ' + ' + hora + 'h = ' + tot + '.', hora + 'h = ' + (tot - cuota) + ' → h = ' + h + '.']); }
    if (t === 1) { var n = rnd(5, 30), s = 2 * n + 1;
      return S.armar('prob', T('The sum of two consecutive whole numbers is <strong>' + s + '</strong>. What is the smaller number?', 'La suma de dos números enteros consecutivos es <strong>' + s + '</strong>. ¿Cuál es el menor?'), '',
        String(n), [String(n + 1), String(Math.floor(s / 3)), String(n - 1), String(s - 1)], ['n + (n + 1) = ' + s + ' → 2n + 1 = ' + s + '.', '2n = ' + (s - 1) + ' → n = ' + n + '.']); }
    var mayor = rnd(2, 4), menor = rnd(5, 20), tot2 = menor * (mayor + 1);
    return S.armar('prob', T('Luis is <strong>' + mayor + ' times</strong> as old as his nephew. Together they are <strong>' + tot2 + '</strong> years old. How old is the nephew?', 'Luis tiene <strong>' + mayor + ' veces</strong> la edad de su sobrino. Juntos suman <strong>' + tot2 + '</strong> años. ¿Cuántos años tiene el sobrino?'), '',
      String(menor), [String(menor * mayor), String(Math.round(tot2 / mayor)), String(menor + 2), String(tot2 / 2 === Math.round(tot2 / 2) ? tot2 / 2 : menor - 1)],
      [T('Nephew: n; Luis: ', 'Sobrino: n; Luis: ') + mayor + 'n. n + ' + mayor + 'n = ' + tot2 + '.', (mayor + 1) + 'n = ' + tot2 + ' → n = ' + menor + '.']);
  }

  S.iniciar({
    todo: T('All five categories', 'Las cinco categorías'),
    orden: ['dos', 'ambos', 'par', 'frac', 'prob'],
    cats: {
      dos: { id: T('two-steps', 'dos-pasos'), nombre: T('Two steps', 'Dos pasos'), desc: 'ax + b = c', color: '#1565c0', gen: genDosPasos, tiempo: 60,
        consejo: T('Undo in reverse order: first the addition or subtraction, then the multiplication.', 'Deshaga en orden inverso: primero la suma o la resta, después la multiplicación.'), lec: lec('4-2'), inter: pra('4-2') },
      ambos: { id: T('both-sides', 'ambos-lados'), nombre: T('Variables on both sides', 'Variables en ambos lados'), desc: 'ax + b = cx + d', color: '#6a1b9a', gen: genAmbos, tiempo: 75,
        consejo: T('Move the x terms to one side and the numbers to the other, doing the same on both sides.', 'Lleve las x a un lado y los números al otro, haciendo lo mismo en los dos lados.'), lec: lec('4-2'), inter: pra('4-2') },
      par: { id: T('parentheses', 'parentesis'), nombre: T('Parentheses', 'Paréntesis'), desc: T('Distribute first', 'Primero distribuir'), color: '#00695c', gen: genParentesis, tiempo: 75,
        consejo: T('Distribute the number in front to every term inside the parentheses, signs included.', 'Distribuya el número de delante a cada término del paréntesis, con su signo.'), lec: lec('4-3'), inter: pra('4-3') },
      frac: { id: T('fractions', 'fracciones'), nombre: T('With fractions', 'Con fracciones'), desc: T('x/a + b = c; (n/d)x = c', 'x/a + b = c; (n/d)x = c'), color: '#ad1457', gen: genFracciones, tiempo: 75,
        consejo: T('To undo a division, multiply. To undo a fraction coefficient, multiply by its reciprocal.', 'Para deshacer una división, multiplique. Para deshacer un coeficiente fraccionario, multiplique por su recíproco.'), lec: lec('4-3'), inter: pra('4-3') },
      prob: { id: T('word-problems', 'problemas'), nombre: T('Word problems', 'Problemas'), desc: T('Write the equation and solve it', 'Plantear la ecuación y resolverla'), color: '#5C3900', gen: genProblemas, tiempo: 90,
        consejo: T('Name the unknown, write the equation from the words, and check the answer in the story.', 'Nombre la incógnita, escriba la ecuación a partir de las palabras y compruebe la respuesta en el problema.'), lec: lec('4-3'), inter: pra('4-3') }
    }
  });
})();
