/* LearnGED · Speed practice bank: order of operations (Level 2). Port of GEDparaHispanos math/fast_orden. CC BY-NC-SA 4.0 */
(function () {
  'use strict';
  var S = SPD, T = S.T, rnd = S.rnd, pick = S.pick, sg = S.sg, par = S.par, M = S.MENOS;
  function lec(n) { return T('lesson-' + n + '.html', 'leccion-' + n + '.html'); }
  function pra(n) { return T('practice-' + n + '.html', 'practica-' + n + '.html'); }
  var CALC = T('What is the value of the expression?', '¿Cuál es el valor de la expresión?');
  var frg = S.frg;

  /* 1 · Priority: × and ÷ before + and −; left to right */
  function genJerarquia() {
    var t = rnd(0, 3), a, b, c, d, expr, r, mal, ex;
    if (t === 0) { a = rnd(2, 15); b = rnd(2, 9); c = rnd(2, 9); expr = a + ' + ' + b + ' × ' + c; r = a + b * c; mal = (a + b) * c;
      ex = [T('Multiply first: ', 'Primero se multiplica: ') + b + ' × ' + c + ' = ' + (b * c) + '.', T('Then add: ', 'Después se suma: ') + a + ' + ' + (b * c) + ' = ' + r + '.']; }
    else if (t === 1) { c = rnd(2, 9); b = c * rnd(2, 9); a = b / c + rnd(5, 30); expr = a + ' ' + M + ' ' + b + ' ÷ ' + c; r = a - b / c; mal = (a - b) % c === 0 ? (a - b) / c : a - b;
      ex = [T('Divide first: ', 'Primero se divide: ') + b + ' ÷ ' + c + ' = ' + (b / c) + '.', T('Then subtract: ', 'Después se resta: ') + a + ' ' + M + ' ' + (b / c) + ' = ' + r + '.']; }
    else if (t === 2) { a = rnd(3, 9); b = rnd(3, 9); c = rnd(2, 6); d = rnd(2, 6); expr = a + ' × ' + b + ' ' + M + ' ' + c + ' × ' + d; r = a * b - c * d; mal = (a * b - c) * d;
      ex = [T('Both multiplications first: ', 'Primero las dos multiplicaciones: ') + a + ' × ' + b + ' = ' + (a * b) + ' ' + T('and', 'y') + ' ' + c + ' × ' + d + ' = ' + (c * d) + '.', T('Then subtract: ', 'Después se resta: ') + (a * b) + ' ' + M + ' ' + (c * d) + ' = ' + sg(r) + '.']; }
    else { b = rnd(2, 6); c = rnd(2, 5); a = b * rnd(2, 8); expr = a + ' ÷ ' + b + ' × ' + c; r = a / b * c; mal = a / (b * c);
      if (mal !== Math.round(mal)) mal = a / b + c;
      ex = [T('× and ÷ have the same priority: go from left to right.', '× y ÷ tienen la misma prioridad: se va de izquierda a derecha.'), a + ' ÷ ' + b + ' = ' + (a / b) + '; ' + (a / b) + ' × ' + c + ' = ' + r + '.']; }
    return S.armar('jer', CALC, expr, sg(r), [sg(mal), sg(r + pick([-2, 2, 4])), sg(r * 2)], ex);
  }

  /* 2 · Signs */
  function genSignos() {
    var t = rnd(0, 2), a, b, c, expr, r, dis, ex;
    if (t === 0) { a = rnd(2, 12); b = rnd(2, 6); c = rnd(2, 6); expr = M + a + ' + ' + b + ' × ' + par(-c); r = -a - b * c;
      ex = [T('Multiply first: ', 'Primero se multiplica: ') + b + ' × ' + par(-c) + ' = ' + sg(-b * c) + '.', sg(-a) + ' + ' + par(-b * c) + ' = ' + sg(r) + '.']; dis = [sg((-a + b) * -c), sg(-a + b * c), sg(-r)]; }
    else if (t === 1) { a = rnd(2, 8); b = rnd(2, 8); c = rnd(2, 20); expr = par(-a) + ' × ' + par(-b) + ' ' + M + ' ' + c; r = a * b - c;
      ex = [par(-a) + ' × ' + par(-b) + ' = ' + (a * b) + T(' (same signs: positive).', ' (signos iguales: positivo).'), (a * b) + ' ' + M + ' ' + c + ' = ' + sg(r) + '.']; dis = [sg(-a * b - c), sg(-(a * b) + c), sg(a * (b - c))]; }
    else { a = rnd(2, 20); b = rnd(2, 6); c = rnd(2, 6); expr = a + ' ' + M + ' ' + par(-b) + ' × ' + c; r = a + b * c;
      ex = [T('Multiply first: ', 'Primero se multiplica: ') + par(-b) + ' × ' + c + ' = ' + sg(-b * c) + '.', a + ' ' + M + ' ' + par(-b * c) + ' = ' + a + ' + ' + (b * c) + ' = ' + r + '.']; dis = [sg(a - b * c), sg((a + b) * c), sg(-r)]; }
    return S.armar('sig', CALC, expr, sg(r), dis, ex);
  }

  /* 3 · Exponents */
  function genExp() {
    var t = rnd(0, 3), a, b, c, expr, r, dis, ex;
    if (t === 0) { a = rnd(2, 12); b = rnd(2, 5); c = rnd(2, 4); expr = a + ' + ' + b + '² × ' + c; r = a + b * b * c;
      ex = [T('Exponent first: ', 'Primero la potencia: ') + b + '² = ' + (b * b) + '.', T('Then multiply: ', 'Después se multiplica: ') + (b * b) + ' × ' + c + ' = ' + (b * b * c) + T('; and add: ', '; y se suma: ') + a + ' + ' + (b * b * c) + ' = ' + r + '.']; dis = [String((a + b * b) * c), String(a + (b * c) * (b * c)), String(a + 2 * b * c)]; }
    else if (t === 1) { a = rnd(1, 6); b = rnd(1, 6); expr = '(' + a + ' + ' + b + ')²'; r = (a + b) * (a + b);
      ex = [T('Parentheses first: ', 'Primero el paréntesis: ') + a + ' + ' + b + ' = ' + (a + b) + '.', (a + b) + '² = ' + r + T('. It is not ', '. No es ') + a + '² + ' + b + '² = ' + (a * a + b * b) + '.']; dis = [String(a * a + b * b), String(2 * (a + b)), String(r + 2 * a)]; }
    else if (t === 2) { a = rnd(2, 6); b = rnd(2, 5); expr = a + ' × ' + b + '²'; r = a * b * b;
      ex = [T('The exponent goes only on ', 'El exponente afecta solo al ') + b + ': ' + b + '² = ' + (b * b) + '.', a + ' × ' + (b * b) + ' = ' + r + T('. It is not (', '. No es (') + a + ' × ' + b + ')² = ' + (a * a * b * b) + '.']; dis = [String(a * a * b * b), String(a * b * 2), String(a * 2 * b)]; }
    else { a = rnd(2, 3); var e = a === 2 ? 3 : 2, c2 = rnd(2, 6), b2 = c2 * rnd(2, 6); expr = a + (e === 3 ? '³' : '²') + ' + ' + b2 + ' ÷ ' + c2; r = Math.pow(a, e) + b2 / c2;
      ex = [a + (e === 3 ? '³' : '²') + ' = ' + Math.pow(a, e) + T('; ', '; ') + b2 + ' ÷ ' + c2 + ' = ' + (b2 / c2) + '.', Math.pow(a, e) + ' + ' + (b2 / c2) + ' = ' + r + '.']; dis = [String(a * e + b2 / c2), String((Math.pow(a, e) + b2) / c2), String(r + 2)]; }
    return S.armar('exp', CALC, expr, sg(r), dis, ex);
  }

  /* 4 · Nested groups and the fraction bar */
  function genAnidadas() {
    var t = rnd(0, 2), a, b, c, d, expr, r, dis, ex;
    if (t === 0) { a = rnd(2, 6); b = rnd(2, 9); c = rnd(5, 12); d = rnd(1, c - 1); expr = a + ' × [' + b + ' + (' + c + ' ' + M + ' ' + d + ')]'; r = a * (b + c - d);
      ex = [T('From the inside out: ', 'De adentro hacia afuera: ') + '(' + c + ' ' + M + ' ' + d + ') = ' + (c - d) + '.', '[' + b + ' + ' + (c - d) + '] = ' + (b + c - d) + '; ' + a + ' × ' + (b + c - d) + ' = ' + r + '.']; dis = [String(a * b + c - d), String(a * (b + c + d)), String(a * b + (c - d))]; }
    else if (t === 1) { a = rnd(10, 40); b = rnd(2, 5); c = rnd(6, 12); d = rnd(1, 5); expr = a + ' ' + M + ' ' + b + '[' + c + ' ' + M + ' (' + d + ' + 1)]'; r = a - b * (c - d - 1);
      ex = ['(' + d + ' + 1) = ' + (d + 1) + '; [' + c + ' ' + M + ' ' + (d + 1) + '] = ' + (c - d - 1) + '.', b + ' × ' + (c - d - 1) + ' = ' + (b * (c - d - 1)) + '; ' + a + ' ' + M + ' ' + (b * (c - d - 1)) + ' = ' + sg(r) + '.']; dis = [sg((a - b) * (c - d - 1)), sg(a - b * c - d - 1), sg(a - b * (c - d + 1))]; }
    else { d = rnd(2, 6); var q = rnd(2, 9); var den1 = rnd(1, 9), den2 = den1 + d; var tot = q * d; a = rnd(1, tot - 1); b = tot - a;
      expr = frg(a + ' + ' + b, den2 + ' ' + M + ' ' + den1); r = q;
      ex = [T('The fraction bar groups like parentheses: solve the top and the bottom first.', 'La barra de fracción agrupa como un paréntesis: se resuelven primero arriba y abajo.'), T('Top: ', 'Arriba: ') + tot + T('. Bottom: ', '. Abajo: ') + d + '. ' + tot + ' ÷ ' + d + ' = ' + q + '.']; dis = [String(tot), String(tot - d), String(q + d)]; }
    return S.armar('anid', CALC, expr, sg(r), dis, ex);
  }

  /* 5 · Find the error / what goes first / parentheses */
  function genErrores() {
    var t = rnd(0, 2), a, b, c, d, expr, ex;
    if (t === 0) {
      a = rnd(2, 9); b = rnd(2, 5); c = rnd(5, 9); d = rnd(1, 4);
      expr = a + ' + ' + b + ' × (' + c + ' ' + M + ' ' + d + ')²';
      var ok = T('The subtraction in the parentheses', 'La resta del paréntesis');
      return S.armar('err', T('Which operation must be done <strong>first</strong>?', '¿Qué operación debe hacerse <strong>primero</strong>?'), expr, ok,
        [T('The power', 'La potencia'), T('The multiplication', 'La multiplicación'), T('The addition', 'La suma')],
        [T('Order: Parentheses, Exponents, Multiplication and Division, Addition and Subtraction (PEMDAS).', 'Orden: paréntesis, exponentes, multiplicación y división, suma y resta (PEMDAS).'), '(' + c + ' ' + M + ' ' + d + ') = ' + (c - d) + T(' goes first; then ', ' va primero; después ') + (c - d) + '² = ' + ((c - d) * (c - d)) + '.']);
    }
    if (t === 1) {
      a = rnd(2, 9); b = rnd(2, 6); c = rnd(2, 6);
      var bien = a + b * c, malo = (a + b) * c;
      expr = a + ' + ' + b + ' × ' + c;
      return S.armar('err', T('A student wrote: ', 'Un estudiante escribió: ') + expr + ' = ' + (a + b) + ' × ' + c + ' = ' + malo + T('. What did he do wrong?', '. ¿Qué hizo mal?'), '',
        T('He added before multiplying; the answer is ', 'Sumó antes de multiplicar; la respuesta es ') + bien,
        [T('Nothing; the answer is ', 'Nada; la respuesta es ') + malo, T('He should have subtracted; the answer is ', 'Debía restar; la respuesta es ') + (a - b * c < 0 ? M + Math.abs(a - b * c) : a - b * c), T('He multiplied wrong; the answer is ', 'Multiplicó mal; la respuesta es ') + (malo + c)],
        [T('Multiplication comes before addition: ', 'La multiplicación va antes de la suma: ') + b + ' × ' + c + ' = ' + (b * c) + '.', a + ' + ' + (b * c) + ' = ' + bien + '.']);
    }
    a = rnd(2, 6); b = rnd(2, 6); c = rnd(2, 5); d = rnd(1, 5);
    var objetivo = (a + b) * c - d;
    var cands = ['(' + a + ' + ' + b + ') × ' + c + ' ' + M + ' ' + d, a + ' + (' + b + ' × ' + c + ') ' + M + ' ' + d, a + ' + ' + b + ' × (' + c + ' ' + M + ' ' + d + ')', '(' + a + ' + ' + b + ' × ' + c + ' ' + M + ' ' + d + ')'];
    var vals = [(a + b) * c - d, a + b * c - d, a + b * (c - d), a + b * c - d];
    var dis = cands.slice(1).filter(function (x, i) { return vals[i + 1] !== objetivo; });
    if (dis.length < 2) return genErrores();
    return S.armar('err', T('Which placement of parentheses gives a result of ', '¿Qué colocación de paréntesis da como resultado ') + '<strong>' + objetivo + '</strong>?', a + ' + ' + b + ' × ' + c + ' ' + M + ' ' + d, cands[0],
      dis.concat(['(' + a + ' + ' + b + ') × (' + c + ' ' + M + ' ' + d + ')'].filter(function () { return (a + b) * (c - d) !== objetivo; })),
      ['(' + a + ' + ' + b + ') = ' + (a + b) + '; ' + (a + b) + ' × ' + c + ' = ' + ((a + b) * c) + '; ' + ((a + b) * c) + ' ' + M + ' ' + d + ' = ' + objetivo + '.']);
  }

  S.iniciar({
    todo: T('All five categories', 'Las cinco categorías'),
    orden: ['jer', 'sig', 'exp', 'anid', 'err'],
    cats: {
      jer: { id: T('priority', 'jerarquia'), nombre: T('Priority', 'Jerarquía'), desc: T('× and ÷ before + and −; left to right', '× y ÷ antes que + y −; de izquierda a derecha'), color: '#1565c0', gen: genJerarquia, tiempo: 45,
        consejo: T('Multiply and divide before adding and subtracting. Operations with the same priority go from left to right.', 'Multiplique y divida antes de sumar y restar. Las operaciones de la misma prioridad van de izquierda a derecha.'), lec: lec('3-1'), inter: pra('3-1') },
      sig: { id: T('signs', 'signos'), nombre: T('With signs', 'Con signos'), desc: T('Negative numbers inside the expression', 'Números negativos dentro de la expresión'), color: '#6a1b9a', gen: genSignos, tiempo: 50,
        consejo: T('Apply the order of operations and the rule of signs at the same time: first × with its signs, then add.', 'Aplique a la vez el orden de las operaciones y la regla de los signos: primero × con sus signos, después la suma.'), lec: lec('3-2'), inter: pra('3-2') },
      exp: { id: T('exponents', 'exponentes'), nombre: T('Exponents', 'Exponentes'), desc: T('Powers before × and ÷', 'Potencias antes de × y ÷'), color: '#00695c', gen: genExp, tiempo: 55,
        consejo: T('The exponent goes on the number right next to it, unless there are parentheses. (a + b)² is not a² + b².', 'El exponente afecta al número que tiene al lado, salvo que haya paréntesis. (a + b)² no es a² + b².'), lec: lec('3-2'), inter: pra('3-2') },
      anid: { id: T('nested', 'anidadas'), nombre: T('Nested groups', 'Agrupaciones anidadas'), desc: T('Brackets, parentheses, and the fraction bar', 'Corchetes, paréntesis y la barra de fracción'), color: '#ad1457', gen: genAnidadas, tiempo: 60,
        consejo: T('Work from the innermost group outward. The fraction bar groups the top and the bottom.', 'Trabaje del grupo más interno hacia afuera. La barra de fracción agrupa lo de arriba y lo de abajo.'), lec: lec('3-1'), inter: pra('3-1') },
      err: { id: T('errors', 'errores'), nombre: T('Find the error', 'Encontrar el error'), desc: T('What goes first; where the parentheses go', 'Qué va primero; dónde van los paréntesis'), color: '#5C3900', gen: genErrores, tiempo: 60,
        consejo: T('Before calculating, mark the order: parentheses, exponents, × and ÷, + and −.', 'Antes de calcular, marque el orden: paréntesis, exponentes, × y ÷, + y −.'), lec: lec('3-3'), inter: pra('3-3') }
    }
  });
})();
