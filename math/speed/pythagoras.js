/* LearnGED · Speed practice bank: the Pythagorean theorem (Level 3). Port of GEDparaHispanos math/fast_pitagoras. CC BY-NC-SA 4.0 */
(function () {
  'use strict';
  var S = SPD, T = S.T, rnd = S.rnd, pick = S.pick, num = S.num;
  function lec(n) { return T('lesson-' + n + '.html', 'leccion-' + n + '.html'); }
  function pra(n) { return T('practice-' + n + '.html', 'practica-' + n + '.html'); }
  var TRIPLES = [[3, 4, 5], [5, 12, 13], [8, 15, 17], [7, 24, 25], [6, 8, 10], [9, 12, 15], [12, 16, 20], [9, 40, 41], [20, 21, 29], [15, 20, 25], [10, 24, 26]];
  function terna() { var t = pick(TRIPLES), k = t[2] > 20 ? 1 : pick([1, 1, 2]); return [t[0] * k, t[1] * k, t[2] * k]; }
  function u(s) { return s ? ' ' + s : ''; }
  /* right triangle with labels for the legs (a vertical, b horizontal) and the hypotenuse */
  function triangulo(la, lb, lc) {
    return '<svg viewBox="0 0 260 170" width="260" height="170" role="img" aria-label="' + T('Right triangle', 'Triángulo rectángulo') + '"><g font-family="Segoe UI,Arial" font-size="16" fill="#1f2933">' +
      '<path d="M40 140 L220 140 L40 30 Z" fill="#e0f2f1" stroke="#004d40" stroke-width="3"/><path d="M40 125 h15 v15" fill="none" stroke="#004d40" stroke-width="2"/>' +
      '<text x="30" y="90" text-anchor="end">' + la + '</text><text x="130" y="162" text-anchor="middle">' + lb + '</text><text x="140" y="76" text-anchor="start">' + lc + '</text></g></svg>';
  }
  var FORM = 'a² + b² = c²', UNI = [T('ft', 'pies'), T('in', 'pulg.'), T('yd', 'yd')];

  /* 1 · Hypotenuse */
  function genHip() {
    var t = terna(), a = t[0], b = t[1], c = t[2], uni = pick(UNI), ej = Math.random() < 0.3;
    if (ej) { a = rnd(3, 12); b = rnd(3, 12); c = Math.sqrt(a * a + b * b); if (c === Math.round(c)) return genHip(); }
    var r = ej ? num(c, 1) : num(c);
    return S.armar('hip', T('How long is the <strong>hypotenuse</strong>?', '¿Cuánto mide la <strong>hipotenusa</strong>?') + (ej ? T(' Round to the nearest tenth.', ' Redondee a la décima.') : ''), '', r + u(uni),
      [num(a + b) + u(uni), num(S.redondea(Math.sqrt(Math.abs(b * b - a * a)), 1)) + u(uni), num(a * a + b * b) + u(uni), num(ej ? S.redondea(c + 1, 1) : c + 2) + u(uni)],
      [FORM + ': ' + a + '² + ' + b + '² = ' + (a * a) + ' + ' + (b * b) + ' = ' + (a * a + b * b) + '.', 'c = √' + (a * a + b * b) + ' = ' + r + (ej ? ' (' + T('rounded', 'redondeado') + ')' : '') + '.'],
      { fig: triangulo(a + u(uni), b + u(uni), 'c = ?') });
  }

  /* 2 · Leg */
  function genCat() {
    var t = terna(), a = t[0], b = t[1], c = t[2], uni = pick(UNI);
    return S.armar('cat', T('How long is the missing <strong>leg</strong> <i>a</i>?', '¿Cuánto mide el <strong>cateto</strong> <i>a</i> que falta?'), '', num(a) + u(uni),
      [num(S.redondea(Math.sqrt(b * b + c * c), 1)) + u(uni), num(c - b) + u(uni), num(c * c - b * b) + u(uni), num(a + 1) + u(uni)],
      [T('The hypotenuse is the longest side, so subtract: ', 'La hipotenusa es el lado mayor, así que se resta: ') + 'a² = c² − b² = ' + (c * c) + ' − ' + (b * b) + ' = ' + (a * a) + '.', 'a = √' + (a * a) + ' = ' + a + '.'],
      { fig: triangulo('a = ?', b + u(uni), c + u(uni)) });
  }

  /* 3 · Is it a right triangle? */
  function genVerif() {
    var t = rnd(0, 1);
    if (t === 0) {
      var ok = terna(), malos = [];
      while (malos.length < 3) { var a = rnd(4, 15), b = rnd(a, 18), c = rnd(b + 1, a + b - 1), ya = malos.some(function (m) { return m[0] === a && m[1] === b && m[2] === c; }); if (a * a + b * b !== c * c && !ya) malos.push([a, b, c]); }
      var f = function (s) { return s.join(', '); };
      return S.armar('verif', T('Which set of side lengths forms a <strong>right triangle</strong>?', '¿Qué conjunto de lados forma un <strong>triángulo rectángulo</strong>?'), '', f(ok), malos.map(f),
        [T('Check whether the two shorter sides squared add up to the longest side squared: ', 'Se comprueba si los cuadrados de los lados menores suman el cuadrado del mayor: ') + ok[0] + '² + ' + ok[1] + '² = ' + (ok[0] * ok[0] + ok[1] * ok[1]) + ' = ' + ok[2] + '².',
         T('For example, ', 'Por ejemplo, ') + malos[0][0] + '² + ' + malos[0][1] + '² = ' + (malos[0][0] * malos[0][0] + malos[0][1] * malos[0][1]) + T(', but ', ', pero ') + malos[0][2] + '² = ' + (malos[0][2] * malos[0][2]) + '.']);
    }
    var esRect = Math.random() < 0.5, s3 = esRect ? terna() : null;
    if (!esRect) { var p = rnd(4, 14), q = rnd(p, 16), r; do { r = rnd(q + 1, p + q - 1); } while (p * p + q * q === r * r); s3 = [p, q, r]; }
    var SI = T('Yes, because', 'Sí, porque') + ' ' + s3[0] + '² + ' + s3[1] + '² = ' + s3[2] + '²', NO = T('No, because', 'No, porque') + ' ' + s3[0] + '² + ' + s3[1] + '² ≠ ' + s3[2] + '²';
    return S.armar('verif', T('A triangle has sides of <strong>' + s3.join(', ') + '</strong>. Is it a right triangle?', 'Un triángulo tiene lados de <strong>' + s3.join(', ') + '</strong>. ¿Es un triángulo rectángulo?'), '', esRect ? SI : NO,
      [esRect ? NO : SI, T('Yes, because it has three different sides', 'Sí, porque tiene tres lados distintos'), T('It cannot be known without the angles', 'No se puede saber sin los ángulos')],
      [s3[0] + '² + ' + s3[1] + '² = ' + (s3[0] * s3[0] + s3[1] * s3[1]) + '; ' + s3[2] + '² = ' + (s3[2] * s3[2]) + '.', esRect ? T('They are equal: it is a right triangle (the converse of the theorem).', 'Son iguales: es rectángulo (recíproco del teorema).') : T('They are different: it is not a right triangle.', 'Son distintos: no es rectángulo.')],
      { fijo: [SI, NO, T('Yes, because it has three different sides', 'Sí, porque tiene tres lados distintos'), T('It cannot be known without the angles', 'No se puede saber sin los ángulos')] });
  }

  /* 4 · Diagonals and distance */
  function genDiag() {
    var t = terna(), a = t[0], b = t[1], c = t[2];
    if (Math.random() < 0.5) {
      var tv = pick([[24, 32, 40], [30, 40, 50], [36, 48, 60], [48, 20, 52]]), esTV = Math.random() < 0.5;
      if (esTV) return S.armar('diag', T('A rectangular TV screen is <strong>' + tv[1] + ' in</strong> wide and <strong>' + tv[0] + ' in</strong> tall. How long is its diagonal?', 'Una pantalla rectangular mide <strong>' + tv[1] + ' pulgadas</strong> de ancho y <strong>' + tv[0] + ' pulgadas</strong> de alto. ¿Cuánto mide su diagonal?'), '', tv[2] + ' ' + T('in', 'pulg.'),
        [(tv[0] + tv[1]) + ' ' + T('in', 'pulg.'), (tv[2] + 4) + ' ' + T('in', 'pulg.'), num(S.redondea(Math.sqrt(tv[1] * tv[1] - tv[0] * tv[0]), 1)) + ' ' + T('in', 'pulg.')], ['d² = ' + tv[1] + '² + ' + tv[0] + '² = ' + (tv[1] * tv[1] + tv[0] * tv[0]) + '.', 'd = √' + (tv[1] * tv[1] + tv[0] * tv[0]) + ' = ' + tv[2] + ' ' + T('in.', 'pulgadas.')]);
      return S.armar('diag', T('A rectangle is <strong>' + b + '</strong> by <strong>' + a + '</strong>. How long is its diagonal?', 'Un rectángulo mide <strong>' + b + '</strong> por <strong>' + a + '</strong>. ¿Cuánto mide su diagonal?'), '', String(c),
        [String(a + b), String(c + 1), String(2 * (a + b))], [T('The diagonal splits the rectangle into two right triangles: ', 'La diagonal divide el rectángulo en dos triángulos rectángulos: ') + 'd² = ' + b + '² + ' + a + '² = ' + (a * a + b * b) + '.', 'd = ' + c + '.']);
    }
    var x1 = rnd(-5, 3), y1 = rnd(-5, 3), sx = pick([1, -1]), sy = pick([1, -1]), x2 = x1 + sx * (a > 9 ? b : a), y2 = y1 + sy * (a > 9 ? a : b);
    var dx = Math.abs(x2 - x1), dy = Math.abs(y2 - y1), dd = Math.sqrt(dx * dx + dy * dy);
    if (dd !== Math.round(dd) || dx > 15 || dy > 15) return genDiag();
    return S.armar('diag', T('What is the <strong>distance</strong> between the points A(' + S.sg(x1) + ', ' + S.sg(y1) + ') and B(' + S.sg(x2) + ', ' + S.sg(y2) + ')?', '¿Cuál es la <strong>distancia</strong> entre los puntos A(' + S.sg(x1) + ', ' + S.sg(y1) + ') y B(' + S.sg(x2) + ', ' + S.sg(y2) + ')?'), '', String(dd),
      [String(dx + dy), String(dd + 2), String(dx * dx + dy * dy)], [T('Horizontal change: ', 'Cambio horizontal: ') + dx + T('; vertical change: ', '; cambio vertical: ') + dy + '.', 'd = √(' + dx + '² + ' + dy + '²) = √' + (dx * dx + dy * dy) + ' = ' + dd + '.']);
  }

  /* 5 · Applications */
  function genAplic() {
    var t = rnd(0, 2), tr = terna();
    if (t === 0) { var esc = pick([[6, 8, 10], [5, 12, 13], [9, 12, 15], [12, 16, 20], [8, 15, 17]]);
      return S.armar('aplic', T('A <strong>' + esc[2] + '-foot</strong> ladder leans against a wall. Its base is <strong>' + esc[0] + ' ft</strong> from the wall. How high up the wall does it reach?', 'Una escalera de <strong>' + esc[2] + ' pies</strong> está apoyada en una pared. Su base está a <strong>' + esc[0] + ' pies</strong> de la pared. ¿A qué altura de la pared llega?'), '', esc[1] + T(' ft', ' pies'),
        [(esc[2] - esc[0]) + T(' ft', ' pies'), num(S.redondea(Math.sqrt(esc[2] * esc[2] + esc[0] * esc[0]), 1)) + T(' ft', ' pies'), (esc[1] + 2) + T(' ft', ' pies')],
        [T('The ladder is the hypotenuse. ', 'La escalera es la hipotenusa. ') + 'h² = ' + esc[2] + '² − ' + esc[0] + '² = ' + (esc[2] * esc[2] - esc[0] * esc[0]) + '.', 'h = ' + esc[1] + T(' ft.', ' pies.')]); }
    if (t === 1) { var n = tr[0], e = tr[1];
      return S.armar('aplic', T('A person walks <strong>' + n + ' blocks north</strong> and then <strong>' + e + ' blocks east</strong>. How far is she in a straight line from where she started?', 'Una persona camina <strong>' + n + ' cuadras al norte</strong> y después <strong>' + e + ' cuadras al este</strong>. ¿A qué distancia en línea recta está del punto de partida?'), '', tr[2] + T(' blocks', ' cuadras'),
        [(n + e) + T(' blocks', ' cuadras'), (tr[2] + 2) + T(' blocks', ' cuadras'), Math.abs(e - n) + T(' blocks', ' cuadras')], [T('North and east form a right angle: ', 'Norte y este forman un ángulo recto: ') + 'd² = ' + n + '² + ' + e + '² = ' + (n * n + e * e) + '.', 'd = ' + tr[2] + '.']); }
    var lado = rnd(30, 90), lado2 = rnd(30, 90), dg = Math.sqrt(lado * lado + lado2 * lado2);
    return S.armar('aplic', T('A rectangular park is <strong>' + lado + ' yd</strong> by <strong>' + lado2 + ' yd</strong>. How long is the path that crosses it on the diagonal? Round to the nearest yard.', 'Un parque rectangular mide <strong>' + lado + ' yardas</strong> por <strong>' + lado2 + ' yardas</strong>. ¿Cuánto mide el camino que lo cruza en diagonal? Redondee a la yarda.'), '', num(Math.round(dg)) + T(' yd', ' yardas'),
      [num(lado + lado2) + T(' yd', ' yardas'), num(Math.round(dg) + 3) + T(' yd', ' yardas'), num(Math.round(Math.sqrt(Math.abs(lado * lado - lado2 * lado2))) || 1) + T(' yd', ' yardas')],
      ['d² = ' + lado + '² + ' + lado2 + '² = ' + (lado * lado + lado2 * lado2) + '.', 'd = √' + (lado * lado + lado2 * lado2) + ' ≈ ' + num(dg, 2) + ' → ' + Math.round(dg) + T(' yd (use the calculator).', ' yardas (use la calculadora).')]);
  }

  S.iniciar({
    todo: T('All five categories', 'Las cinco categorías'),
    orden: ['hip', 'cat', 'verif', 'diag', 'aplic'],
    cats: {
      hip: { id: T('hypotenuse', 'hipotenusa'), nombre: T('Hypotenuse', 'Hipotenusa'), desc: T('Find the longest side', 'Hallar el lado mayor'), color: '#1565c0', gen: genHip, tiempo: 50,
        consejo: T('Square the legs, add, and take the square root: c = √(a² + b²).', 'Eleve los catetos al cuadrado, sume y saque la raíz: c = √(a² + b²).'), lec: lec('6-2'), inter: pra('6-2') },
      cat: { id: T('leg', 'cateto'), nombre: T('Leg', 'Cateto'), desc: T('Find a shorter side', 'Hallar un lado menor'), color: '#6a1b9a', gen: genCat, tiempo: 50,
        consejo: T('To find a leg, subtract: a² = c² − b². The answer must be less than the hypotenuse.', 'Para un cateto, se resta: a² = c² − b². La respuesta debe ser menor que la hipotenusa.'), lec: lec('6-2'), inter: pra('6-2') },
      verif: { id: T('check', 'verificar'), nombre: T('Right triangle or not', '¿Es rectángulo?'), desc: T('The converse of the theorem', 'El recíproco del teorema'), color: '#00695c', gen: genVerif, tiempo: 50,
        consejo: T('A triangle is right only if the two shorter sides squared add up exactly to the longest side squared.', 'Un triángulo es rectángulo solo si los cuadrados de los dos lados menores suman exactamente el cuadrado del mayor.'), lec: lec('6-2'), inter: pra('6-2') },
      diag: { id: T('diagonal', 'diagonal'), nombre: T('Diagonals and distance', 'Diagonales y distancia'), desc: T('Rectangles and points on the plane', 'Rectángulos y puntos del plano'), color: '#ad1457', gen: genDiag, tiempo: 55,
        consejo: T('A diagonal or the distance between two points is the hypotenuse of a hidden right triangle.', 'Una diagonal o la distancia entre dos puntos es la hipotenusa de un triángulo rectángulo escondido.'), lec: lec('6-2'), inter: pra('6-2') },
      aplic: { id: T('applications', 'aplicaciones'), nombre: T('Applications', 'Aplicaciones'), desc: T('Ladders, walks, and paths', 'Escaleras, recorridos y caminos'), color: '#5C3900', gen: genAplic, tiempo: 75,
        consejo: T('Draw the situation and find the right angle: the side across from it is the hypotenuse.', 'Dibuje la situación y busque el ángulo recto: el lado opuesto a él es la hipotenusa.'), lec: lec('6-2'), inter: pra('6-2') }
    }
  });
})();
