/* LearnGED · Speed practice bank: integers (Level 2). Port of GEDparaHispanos math/fast_enteros. CC BY-NC-SA 4.0 */
(function () {
  'use strict';
  var S = SPD, T = S.T, rnd = S.rnd, pick = S.pick, sg = S.sg, par = S.par, M = S.MENOS;
  function lec(n) { return T('lesson-' + n + '.html', 'leccion-' + n + '.html'); }
  function pra(n) { return T('practice-' + n + '.html', 'practica-' + n + '.html'); }

  /* 1 · Add and subtract */
  function genSuma() {
    var a = rnd(2, 19), b = rnd(2, 19), t = rnd(0, 3), expr, r, ex;
    if (t === 0) { expr = par(-a) + ' + ' + par(-b); r = -(a + b);
      ex = [T('Both numbers are negative: add their absolute values and keep the negative sign.', 'Los dos números son negativos: se suman sus valores absolutos y se conserva el signo negativo.'), a + ' + ' + b + ' = ' + (a + b) + ' → ' + sg(r)]; }
    else if (t === 1) { if (a === b) b++; expr = par(-a) + ' + ' + b; r = b - a;
      ex = [T('The signs are different: subtract the absolute values and keep the sign of the number with the larger absolute value.', 'Los signos son distintos: se restan los valores absolutos y se conserva el signo del número de mayor valor absoluto.'), Math.max(a, b) + ' ' + M + ' ' + Math.min(a, b) + ' = ' + Math.abs(b - a) + T(', with the sign of ', ', con el signo de ') + (a > b ? M + a : b) + ' → ' + sg(r)]; }
    else if (t === 2) { expr = a + ' ' + M + ' ' + par(-b); r = a + b;
      ex = [T('Subtracting a negative is the same as adding its opposite: ', 'Restar un negativo es lo mismo que sumar su opuesto: ') + a + ' ' + M + ' ' + par(-b) + ' = ' + a + ' + ' + b + '.', T('Result: ', 'Resultado: ') + r]; }
    else { expr = par(-a) + ' ' + M + ' ' + b; r = -(a + b);
      ex = [T('Subtracting ', 'Restar ') + b + T(' is adding ', ' es sumar ') + par(-b) + ': ' + par(-a) + ' + ' + par(-b) + '.', T('Two negatives: add ', 'Dos negativos: se suma ') + a + ' + ' + b + ' = ' + (a + b) + T(' and keep the sign → ', ' y se conserva el signo → ') + sg(r)]; }
    return S.armar('suma', T('What is the result?', '¿Cuál es el resultado?'), expr, sg(r), [sg(-r), sg(a - b), sg(b - a), sg(r + pick([-2, 2]))], ex);
  }

  /* 2 · Multiply and divide */
  function genMult() {
    var a = rnd(2, 12), b = rnd(2, 12), t = rnd(0, 3), expr, r, regla;
    var mismo = T('Same signs give a positive result.', 'Signos iguales dan resultado positivo.'), dist = T('Different signs give a negative result.', 'Signos distintos dan resultado negativo.');
    if (t === 0) { expr = par(-a) + ' × ' + par(-b); r = a * b; regla = mismo; }
    else if (t === 1) { expr = par(-a) + ' × ' + b; r = -a * b; regla = dist; }
    else if (t === 2) { expr = par(-a * b) + ' ÷ ' + par(-b); r = a; regla = mismo; }
    else { expr = (a * b) + ' ÷ ' + par(-b); r = -a; regla = dist; }
    var op = t < 2 ? a + ' × ' + b + ' = ' + (a * b) : (a * b) + ' ÷ ' + b + ' = ' + a;
    return S.armar('mult', T('What is the result?', '¿Cuál es el resultado?'), expr, sg(r), [sg(-r), sg(t < 2 ? -(a + b) : -(a * b - b)), sg(t < 2 ? a + b : b), sg(r + (r > 0 ? 1 : -1))], [regla, op + ' → ' + sg(r)]);
  }

  /* 3 · Parentheses and combined operations */
  function genComb() {
    var t = rnd(0, 2), a, b, c, expr, r, ex, dis;
    if (t === 0) { a = rnd(2, 6); b = rnd(1, 6); c = b + rnd(2, 8); expr = a + ' × (' + b + ' ' + M + ' ' + c + ')'; r = a * (b - c);
      ex = [T('First the parentheses: ', 'Primero el paréntesis: ') + b + ' ' + M + ' ' + c + ' = ' + sg(b - c) + '.', T('Then multiply: ', 'Después se multiplica: ') + a + ' × ' + par(b - c) + ' = ' + sg(r) + '.'];
      dis = [sg(-r), sg(a * b - c), sg(a * (c - b) + 2)]; }
    else if (t === 1) { a = rnd(2, 9); b = a + rnd(2, 9); expr = M + '(' + a + ' ' + M + ' ' + b + ')'; r = b - a;
      ex = [T('The minus sign in front changes the sign of everything inside: ', 'El signo menos de delante cambia el signo de todo lo de dentro: ') + M + '(' + a + ' ' + M + ' ' + b + ') = ' + M + a + ' + ' + b + '.', T('Result: ', 'Resultado: ') + r];
      dis = [sg(-r), sg(-(a + b)), sg(a + b)]; }
    else { a = rnd(2, 9); b = rnd(2, 9); c = rnd(3, 20); expr = par(-a) + '(' + b + ') + ' + c; r = -a * b + c;
      ex = [T('Multiply first: ', 'Primero se multiplica: ') + par(-a) + '(' + b + ') = ' + sg(-a * b) + '.', T('Then add: ', 'Después se suma: ') + sg(-a * b) + ' + ' + c + ' = ' + sg(r) + '.'];
      dis = [sg(-a * (b + c)), sg(a * b + c), sg(-r)]; }
    return S.armar('comb', T('What is the value of the expression?', '¿Cuál es el valor de la expresión?'), expr, sg(r), dis, ex);
  }

  /* 4 · Powers and roots */
  function genPot() {
    var t = rnd(0, 4), n, expr, r, ex, dis;
    if (t === 0) { n = rnd(2, 12); expr = '(' + M + n + ')²'; r = n * n;
      ex = ['(' + M + n + ')² = ' + par(-n) + ' × ' + par(-n) + ' = ' + r + '.', T('A negative number raised to an even power is positive.', 'Un número negativo elevado a una potencia par es positivo.')]; dis = [sg(-r), sg(-2 * n), String(2 * n)]; }
    else if (t === 1) { n = rnd(2, 5); expr = '(' + M + n + ')³'; r = -n * n * n;
      ex = ['(' + M + n + ')³ = ' + par(-n) + ' × ' + par(-n) + ' × ' + par(-n) + ' = ' + sg(r) + '.', T('A negative number raised to an odd power is negative.', 'Un número negativo elevado a una potencia impar es negativo.')]; dis = [sg(-r), sg(-3 * n), String(n * n)]; }
    else if (t === 2) { n = rnd(2, 9); expr = M + n + '²'; r = -n * n;
      ex = [T('Classic trap: the exponent applies only to ', 'Trampa clásica: el exponente afecta solo al ') + n + T(', not to the minus sign.', ', no al signo menos.'), M + n + '² = ' + M + '(' + n + ' × ' + n + ') = ' + sg(r) + T('. Compare: (−', '. Compare: (−') + n + ')² = ' + (n * n) + '.']; dis = [String(n * n), sg(-2 * n), String(2 * n)]; }
    else if (t === 3) { n = pick([2, 3]); var k = n === 2 ? 4 : 4; expr = '(' + M + n + ')⁴'; r = Math.pow(n, 4);
      ex = [T('The exponent 4 is even, so the result is positive.', 'El exponente 4 es par, así que el resultado es positivo.'), n + '⁴ = ' + r + '.']; dis = [sg(-r), sg(-4 * n), String(4 * n)]; }
    else { n = rnd(2, 12); var b = rnd(1, 15), suma = Math.random() < 0.5; expr = '√' + (n * n) + (suma ? ' + ' : ' ' + M + ' ') + b; r = suma ? n + b : n - b;
      ex = ['√' + (n * n) + ' = ' + n + T(', because ', ', porque ') + n + ' × ' + n + ' = ' + (n * n) + '.', n + (suma ? ' + ' : ' ' + M + ' ') + b + ' = ' + sg(r) + '.']; dis = [sg(n * n + (suma ? b : -b)), sg(suma ? n - b : n + b), sg(r + 1)]; }
    return S.armar('pot', T('What is the value?', '¿Cuál es el valor?'), expr, sg(r), dis, ex);
  }

  /* 5 · Absolute value */
  function genAbs() {
    var t = rnd(0, 2), a, b, expr, r, ex, dis;
    if (t === 0) { a = rnd(2, 40); expr = '|' + M + a + '|'; r = a;
      ex = [T('Absolute value is the distance to zero, and a distance is never negative.', 'El valor absoluto es la distancia al cero, y una distancia nunca es negativa.'), '|' + M + a + '| = ' + a + '.']; dis = [sg(-a), '0', String(a + 1)]; }
    else if (t === 1) { a = rnd(5, 20); b = rnd(2, 15); var neg = Math.random() < 0.5;
      expr = neg ? '|' + M + a + '| ' + M + ' |' + b + '|' : '|' + a + '| + |' + M + b + '|'; r = neg ? a - b : a + b;
      ex = [T('First each absolute value: ', 'Primero cada valor absoluto: ') + (neg ? '|' + M + a + '| = ' + a + ', |' + b + '| = ' + b : '|' + a + '| = ' + a + ', |' + M + b + '| = ' + b) + '.', T('Then operate: ', 'Después se opera: ') + a + (neg ? ' ' + M + ' ' : ' + ') + b + ' = ' + sg(r) + '.'];
      dis = [sg(neg ? -a - b : a - b), sg(neg ? a + b : -(a + b)), sg(-r)]; }
    else { a = rnd(1, 9); b = a + rnd(2, 12); expr = '|' + a + ' ' + M + ' ' + b + '|'; r = b - a;
      ex = [T('First the inside: ', 'Primero lo de dentro: ') + a + ' ' + M + ' ' + b + ' = ' + sg(a - b) + '.', '|' + sg(a - b) + '| = ' + r + '.']; dis = [sg(a - b), String(a + b), sg(-(a + b))]; }
    return S.armar('abs', T('What is the value?', '¿Cuál es el valor?'), expr, sg(r), dis, ex);
  }

  S.iniciar({
    todo: T('All five categories', 'Las cinco categorías'),
    orden: ['suma', 'mult', 'comb', 'pot', 'abs'],
    cats: {
      suma: { id: T('add-subtract', 'sumar-restar'), nombre: T('Add and subtract', 'Sumar y restar'), desc: T('Same and different signs; subtracting a negative', 'Signos iguales y distintos; restar un negativo'), color: '#1565c0', gen: genSuma, tiempo: 30,
        consejo: T('Same signs: add and keep the sign. Different signs: subtract and keep the sign of the larger absolute value. Subtracting a negative is adding.', 'Signos iguales: se suma y se conserva el signo. Signos distintos: se resta y queda el signo del mayor valor absoluto. Restar un negativo es sumar.'), lec: lec('1-2'), inter: pra('1-2') },
      mult: { id: T('multiply-divide', 'multiplicar-dividir'), nombre: T('Multiply and divide', 'Multiplicar y dividir'), desc: T('The rule of signs', 'La regla de los signos'), color: '#6a1b9a', gen: genMult, tiempo: 30,
        consejo: T('Same signs give a positive result; different signs give a negative result. It is the same rule for × and ÷.', 'Signos iguales dan positivo; signos distintos dan negativo. Es la misma regla para × y ÷.'), lec: lec('1-3'), inter: pra('1-3') },
      comb: { id: T('combined', 'combinadas'), nombre: T('Parentheses and combined', 'Paréntesis y combinadas'), desc: T('Distribute the minus sign; multiply before adding', 'Distribuir el menos; multiplicar antes de sumar'), color: '#00695c', gen: genComb, tiempo: 45,
        consejo: T('Solve the parentheses first, then multiply or divide, and add or subtract at the end. A minus sign in front of parentheses changes every sign inside.', 'Resuelva primero los paréntesis, después multiplique o divida, y sume o reste al final. Un menos delante del paréntesis cambia todos los signos de dentro.'), lec: lec('1-3'), inter: pra('1-3') },
      pot: { id: T('powers-roots', 'potencias-raices'), nombre: T('Powers and roots', 'Potencias y raíces'), desc: T('(−n)² versus −n²; square roots', '(−n)² frente a −n²; raíces cuadradas'), color: '#ad1457', gen: genPot, tiempo: 45,
        consejo: T('Even power of a negative: positive. Odd power: negative. Without parentheses, −n² is the opposite of n².', 'Potencia par de un negativo: positivo. Potencia impar: negativo. Sin paréntesis, −n² es el opuesto de n².'), lec: lec('2-2'), inter: pra('2-2') },
      abs: { id: T('absolute-value', 'valor-absoluto'), nombre: T('Absolute value', 'Valor absoluto'), desc: T('Distance to zero', 'Distancia al cero'), color: '#5C3900', gen: genAbs, tiempo: 40,
        consejo: T('The absolute value is a distance, so it is never negative. If there is an operation inside the bars, do it first.', 'El valor absoluto es una distancia, así que nunca es negativo. Si hay una operación dentro de las barras, hágala primero.'), lec: lec('1-1'), inter: pra('1-1') }
    }
  });
})();
