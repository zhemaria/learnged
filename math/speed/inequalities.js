/* LearnGED · Speed practice bank: inequalities (Level 3). Port of GEDparaHispanos math/fast_desigualdad. CC BY-NC-SA 4.0 */
(function () {
  'use strict';
  var S = SPD, T = S.T, rnd = S.rnd, pick = S.pick, sg = S.sg, par = S.par, M = S.MENOS, frg = S.frg;
  function lec(n) { return T('lesson-' + n + '.html', 'leccion-' + n + '.html'); }
  function pra(n) { return T('practice-' + n + '.html', 'practica-' + n + '.html'); }
  var x = '<i>x</i>', Q = T('Solve the inequality.', 'Resuelva la desigualdad.');
  var OPS = ['<', '>', '≤', '≥'], INV = { '<': '>', '>': '<', '≤': '≥', '≥': '≤' };
  function esc(o) { return o === '<' ? '&lt;' : o === '>' ? '&gt;' : o; }
  function d(o, v) { return x + ' ' + esc(o) + ' ' + sg(v); }
  function nz(a, b) { var v; do { v = rnd(a, b); } while (v === 0); return v; }
  function mas(b) { return b < 0 ? ' ' + M + ' ' + Math.abs(b) : ' + ' + b; }
  function opciones(o, v, extra) { return [d(INV[o], v), d(o, -v), d(o, v + 1)].concat(extra || []); }

  /* 1 · One step */
  function genUnPaso() {
    var o = pick(OPS), t = rnd(0, 2), v = rnd(-9, 12), a, b, expr, ex;
    if (t === 0) { a = nz(-12, 12); b = v + a; expr = x + mas(a) + ' ' + esc(o) + ' ' + sg(b); ex = [(a > 0 ? T('Subtract ', 'Se resta ') + a : T('Add ', 'Se suma ') + Math.abs(a)) + T(' on both sides: ', ' en los dos lados: ') + d(o, v) + '.', T('Adding or subtracting never flips the sign.', 'Sumar o restar nunca invierte el signo.')]; }
    else if (t === 1) { a = rnd(2, 9); b = a * v; expr = a + x + ' ' + esc(o) + ' ' + sg(b); ex = [T('Divide both sides by ', 'Se dividen los dos lados entre ') + a + ': ' + d(o, v) + '.', T('Dividing by a positive number does not flip the sign.', 'Dividir entre un positivo no invierte el signo.')]; }
    else { a = rnd(2, 6); b = rnd(-5, 6); v = a * b; expr = frg(x, a) + ' ' + esc(o) + ' ' + sg(b); ex = [T('Multiply both sides by ', 'Se multiplican los dos lados por ') + a + ': ' + d(o, v) + '.']; }
    return S.armar('uno', Q, expr, d(o, v), opciones(o, v, [d(o, b)]), ex);
  }

  /* 2 · Flip the sign */
  function genVolteo() {
    var o = pick(OPS), t = rnd(0, 2), v = rnd(-8, 9), a, b, c, expr, ex;
    if (t === 0) { a = -rnd(2, 9); b = a * v; expr = sg(a) + x + ' ' + esc(o) + ' ' + sg(b); ex = [T('Divide both sides by ', 'Se dividen los dos lados entre ') + sg(a) + '.', T('Dividing by a negative number <strong>flips the sign</strong>: ', 'Dividir entre un negativo <strong>invierte el signo</strong>: ') + d(INV[o], v) + '.']; }
    else if (t === 1) { expr = M + x + ' ' + esc(o) + ' ' + sg(-v); ex = [T('Multiply both sides by −1 and flip the sign: ', 'Se multiplican los dos lados por −1 y se invierte el signo: ') + d(INV[o], v) + '.']; }
    else { a = rnd(2, 6); c = rnd(-10, 15); b = c - a * v; expr = sg(c) + ' ' + M + ' ' + a + x + ' ' + esc(o) + ' ' + sg(b);
      ex = [T('Subtract ', 'Se resta ') + sg(c) + ': ' + M + a + x + ' ' + esc(o) + ' ' + sg(b - c) + '.', T('Divide by ', 'Se divide entre ') + M + a + T(' and flip the sign: ', ' y se invierte el signo: ') + d(INV[o], v) + '.']; }
    return S.armar('volteo', Q, expr, d(INV[o], v), [d(o, v), d(INV[o], -v), d(o, -v), d(INV[o], v + 1)], ex);
  }

  /* 3 · Two steps and parentheses */
  function genDosPasos() {
    var o = pick(OPS), v = rnd(-6, 9), t = rnd(0, 1), a, b, c, k, m, expr, ex;
    if (t === 0) { a = rnd(2, 8); b = nz(-12, 12); c = a * v + b; expr = a + x + mas(b) + ' ' + esc(o) + ' ' + sg(c);
      ex = [a + x + ' ' + esc(o) + ' ' + sg(c - b) + '.', T('Divide by ', 'Se divide entre ') + a + ': ' + d(o, v) + '.']; }
    else { k = rnd(2, 5); m = nz(-6, 6); c = k * (v + m); expr = k + '(' + x + mas(m) + ') ' + esc(o) + ' ' + sg(c);
      ex = [T('Distribute: ', 'Se distribuye: ') + k + x + mas(k * m) + ' ' + esc(o) + ' ' + sg(c) + '.', k + x + ' ' + esc(o) + ' ' + sg(c - k * m) + ' → ' + d(o, v) + '.']; }
    return S.armar('dos', Q, expr, d(o, v), opciones(o, v), ex);
  }

  /* 4 · Variables on both sides */
  function genAmbos() {
    var o = pick(OPS), v = rnd(-6, 8), a = rnd(2, 9), c, b = nz(-12, 12), dd; do { c = rnd(1, 9); } while (c === a);
    dd = (a - c) * v + b;
    var expr = a + x + mas(b) + ' ' + esc(o) + ' ' + c + x + mas(dd), r = a > c ? d(o, v) : d(INV[o], v);
    var ex = [T('Subtract ', 'Se resta ') + c + x + T(' on both sides: ', ' en los dos lados: ') + sg(a - c) + x + mas(b) + ' ' + esc(o) + ' ' + sg(dd) + '.', sg(a - c) + x + ' ' + esc(o) + ' ' + sg(dd - b) + '. ' + (a > c ? T('Divide by ', 'Se divide entre ') + (a - c) + '.' : T('Divide by ', 'Se divide entre ') + sg(a - c) + T(', a negative number: flip the sign.', ', que es negativo: se invierte el signo.')), r + '.'];
    return S.armar('ambos', Q, expr, r, [a > c ? d(INV[o], v) : d(o, v), d(o, -v), d(INV[o], -v), d(o, v + 2)], ex);
  }

  /* 5 · The number line */
  function recta(v, o) {
    var w = 360, h = 70, x0 = 20, paso = (w - 40) / 10, ini = v - 5, px = function (n) { return x0 + (n - ini) * paso; };
    var s = '<svg viewBox="0 0 ' + w + ' ' + h + '" width="' + w + '" height="' + h + '" role="img" aria-label="' + T('Number line', 'Recta numérica') + '"><g font-family="Segoe UI,Arial" font-size="13" fill="#1f2933">';
    s += '<line x1="8" y1="30" x2="' + (w - 8) + '" y2="30" stroke="#1f2933" stroke-width="2"/><path d="M8 30l8-5v10zM' + (w - 8) + ' 30l-8-5v10z"/>';
    for (var n = ini; n <= ini + 10; n++) s += '<line x1="' + px(n) + '" y1="24" x2="' + px(n) + '" y2="36" stroke="#1f2933"/><text x="' + px(n) + '" y="56" text-anchor="middle">' + sg(n) + '</text>';
    var der = o === '>' || o === '≥', fin = der ? w - 14 : 14;
    s += '<line x1="' + px(v) + '" y1="30" x2="' + fin + '" y2="30" stroke="#1565c0" stroke-width="6"/>';
    s += '<circle cx="' + px(v) + '" cy="30" r="7" fill="' + (o === '≤' || o === '≥' ? '#1565c0' : '#fff') + '" stroke="#1565c0" stroke-width="3"/>';
    return s + '</g></svg>';
  }
  function genRecta() {
    var o = pick(OPS), v = rnd(-6, 6);
    var abierto = o === '<' || o === '>', der = o === '>' || o === '≥';
    var otro = { '<': '≤', '≤': '<', '>': '≥', '≥': '>' }[o];
    return S.armar('recta', T('Which inequality does the graph show?', '¿Qué desigualdad muestra la gráfica?'), '', d(o, v), [d(otro, v), d(INV[o], v), d(INV[otro], v)],
      [(abierto ? T('Open circle: the number ', 'Círculo vacío: el número ') + sg(v) + T(' is not included (&lt; or &gt;).', ' no está incluido (&lt; o &gt;).') : T('Filled circle: the number ', 'Círculo lleno: el número ') + sg(v) + T(' is included (≤ or ≥).', ' está incluido (≤ o ≥).')),
       (der ? T('The ray goes to the right: greater values.', 'La flecha va a la derecha: valores mayores.') : T('The ray goes to the left: smaller values.', 'La flecha va a la izquierda: valores menores.')) + ' → ' + d(o, v) + '.'], { fig: recta(v, o) });
  }

  S.iniciar({
    todo: T('All five categories', 'Las cinco categorías'),
    orden: ['uno', 'volteo', 'dos', 'ambos', 'recta'],
    cats: {
      uno: { id: T('one-step', 'un-paso'), nombre: T('One step', 'Un paso'), desc: T('Add, subtract, multiply, or divide by a positive', 'Sumar, restar, multiplicar o dividir entre un positivo'), color: '#1565c0', gen: genUnPaso, tiempo: 30,
        consejo: T('Solve as an equation. The sign stays the same when you add, subtract, or work with positive numbers.', 'Resuelva como una ecuación. El signo se mantiene al sumar, restar u operar con positivos.'), lec: lec('5-1'), inter: pra('5-1') },
      volteo: { id: T('flip', 'invertir'), nombre: T('Flip the sign', 'Invertir el signo'), desc: T('Multiply or divide by a negative', 'Multiplicar o dividir entre un negativo'), color: '#6a1b9a', gen: genVolteo, tiempo: 45,
        consejo: T('Multiplying or dividing both sides by a negative number flips the inequality sign.', 'Multiplicar o dividir los dos lados entre un negativo invierte el signo de la desigualdad.'), lec: lec('5-1'), inter: pra('5-1') },
      dos: { id: T('two-steps', 'dos-pasos'), nombre: T('Two steps', 'Dos pasos'), desc: T('ax + b, and parentheses', 'ax + b, y paréntesis'), color: '#00695c', gen: genDosPasos, tiempo: 60,
        consejo: T('First undo the addition or subtraction; then divide. Distribute if there are parentheses.', 'Primero deshaga la suma o la resta; después divida. Distribuya si hay paréntesis.'), lec: lec('5-2'), inter: pra('5-2') },
      ambos: { id: T('both-sides', 'ambos-lados'), nombre: T('Both sides', 'Ambos lados'), desc: T('x on both sides of the sign', 'x a los dos lados del signo'), color: '#ad1457', gen: genAmbos, tiempo: 75,
        consejo: T('Gather the x terms. If the coefficient of x ends up negative, flip the sign when you divide.', 'Reúna las x. Si el coeficiente de x queda negativo, invierta el signo al dividir.'), lec: lec('5-2'), inter: pra('5-2') },
      recta: { id: T('number-line', 'recta'), nombre: T('Number line', 'Recta numérica'), desc: T('Read the graph of an inequality', 'Leer la gráfica de una desigualdad'), color: '#5C3900', gen: genRecta, tiempo: 30,
        consejo: T('Open circle: < or >. Filled circle: ≤ or ≥. The direction of the ray tells you greater or less.', 'Círculo vacío: < o >. Círculo lleno: ≤ o ≥. La dirección de la flecha indica mayor o menor.'), lec: lec('5-1'), inter: pra('5-1') }
    }
  });
})();
