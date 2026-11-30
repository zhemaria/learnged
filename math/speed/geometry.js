/* LearnGED · Speed practice bank: plane geometry (Level 3). Port of GEDparaHispanos math/fast_geo_plana. CC BY-NC-SA 4.0 */
(function () {
  'use strict';
  var S = SPD, T = S.T, rnd = S.rnd, pick = S.pick, num = S.num, $$ = S.dinero;
  function lec(n, niv) { return (niv ? '../' + T('level-', 'nivel-') + niv + '/' : '') + T('lesson-' + n + '.html', 'leccion-' + n + '.html'); }
  function pra(n, niv) { return (niv ? '../' + T('level-', 'nivel-') + niv + '/' : '') + T('practice-' + n + '.html', 'practica-' + n + '.html'); }
  var FT = T('ft', 'pies'), FT2 = T('sq ft', 'pies²'), IN = T('in', 'pulg.');
  function svg(cuerpo, w, h) { return '<svg viewBox="0 0 ' + w + ' ' + h + '" width="' + w + '" height="' + h + '" role="img" aria-label="' + T('Figure', 'Figura') + '"><g font-family="Segoe UI,Arial" font-size="15" fill="#1f2933" stroke-linejoin="round">' + cuerpo + '</g></svg>'; }
  var F = 'fill="#e0f2f1" stroke="#004d40" stroke-width="3"';

  /* 1 · Perimeter */
  function genPerim() {
    var t = rnd(0, 2), texto, r, dis, ex, fig;
    if (t === 0) { var l = rnd(5, 30), a = rnd(3, 20); if (l === a) l++; r = 2 * (l + a); texto = T('What is the <strong>perimeter</strong> of the rectangle?', '¿Cuál es el <strong>perímetro</strong> del rectángulo?');
      fig = svg('<rect x="30" y="20" width="200" height="90" ' + F + '/><text x="130" y="132" text-anchor="middle">' + l + ' ' + FT + '</text><text x="240" y="70">' + a + ' ' + FT + '</text>', 300, 140);
      dis = [l * a, l + a, 2 * l + a]; ex = ['P = 2(' + l + ' + ' + a + ') = ' + r + ' ' + FT + '.', T('Do not confuse it with the area (', 'No se confunda con el área (') + l + ' × ' + a + ' = ' + (l * a) + ').']; }
    else if (t === 1) { var A = rnd(5, 15), B = rnd(6, 18), C; do { C = rnd(Math.abs(A - B) + 1, A + B - 1); } while (C === A || C === B); r = A + B + C; texto = T('A triangle has sides of <strong>' + A + ', ' + B + ', and ' + C + ' ' + FT + '</strong>. What is its perimeter?', 'Un triángulo tiene lados de <strong>' + A + ', ' + B + ' y ' + C + ' ' + FT + '</strong>. ¿Cuál es su perímetro?');
      dis = [A * B / 2, A + B, r + 2]; ex = [T('Add the three sides: ', 'Se suman los tres lados: ') + A + ' + ' + B + ' + ' + C + ' = ' + r + ' ' + FT + '.']; }
    else { var s = rnd(4, 25); r = 4 * s; texto = T('A square has sides of <strong>' + s + ' ' + FT + '</strong>. What is its perimeter?', 'Un cuadrado tiene lados de <strong>' + s + ' ' + FT + '</strong>. ¿Cuál es su perímetro?'); dis = [s * s, 2 * s, s + 4]; ex = ['P = 4 × ' + s + ' = ' + r + ' ' + FT + '.']; }
    return S.armar('perim', texto, '', r + ' ' + FT, dis.map(function (v) { return num(v) + ' ' + FT; }), ex, { fig: fig });
  }

  /* 2 · Area of basic figures */
  function genArea() {
    var t = rnd(0, 3), b = rnd(4, 20), h = rnd(3, 15), texto, r, dis, ex, fig, nombre;
    if (t === 0) { r = b * h; nombre = T('rectangle', 'rectángulo'); fig = svg('<rect x="30" y="20" width="200" height="90" ' + F + '/><text x="130" y="132" text-anchor="middle">' + b + ' ' + FT + '</text><text x="240" y="70">' + h + ' ' + FT + '</text>', 300, 140); dis = [2 * (b + h), b + h, b * h / 2]; ex = ['A = ' + T('length × width', 'largo × ancho') + ' = ' + b + ' × ' + h + ' = ' + r + ' ' + FT2 + '.']; }
    else if (t === 1) { if (b % 2 && h % 2) b++; r = b * h / 2; nombre = T('triangle', 'triángulo'); fig = svg('<path d="M30 120 L230 120 L90 20 Z" ' + F + '/><line x1="90" y1="20" x2="90" y2="120" stroke="#004d40" stroke-dasharray="5 4" stroke-width="2"/><text x="130" y="140" text-anchor="middle">' + b + ' ' + FT + '</text><text x="96" y="80">' + h + ' ' + FT + '</text>', 280, 150); dis = [b * h, b + h, b * h / 2 + b]; ex = ['A = ½ × ' + T('base × height', 'base × altura') + ' = ½ × ' + b + ' × ' + h + ' = ' + num(r) + ' ' + FT2 + '.', T('Do not forget the ½.', 'No olvide el ½.')]; }
    else if (t === 2) { r = b * h; nombre = T('parallelogram', 'paralelogramo'); var lado = h + rnd(1, 4); fig = svg('<path d="M30 120 L200 120 L250 30 L80 30 Z" ' + F + '/><line x1="80" y1="30" x2="80" y2="120" stroke="#004d40" stroke-dasharray="5 4" stroke-width="2"/><text x="115" y="140" text-anchor="middle">' + b + ' ' + FT + '</text><text x="86" y="80">' + h + ' ' + FT + '</text><text x="236" y="84">' + lado + ' ' + FT + '</text>', 290, 150); dis = [b * lado, b * h / 2, 2 * (b + lado)]; ex = ['A = ' + T('base × height', 'base × altura') + ' = ' + b + ' × ' + h + ' = ' + r + ' ' + FT2 + '.', T('Use the height (dashed line), not the slanted side.', 'Se usa la altura (línea punteada), no el lado inclinado.')]; }
    else { var b2 = b + rnd(2, 10); if ((b + b2) * h % 2) b2++; r = (b + b2) * h / 2; nombre = T('trapezoid', 'trapecio'); fig = svg('<path d="M30 120 L250 120 L200 30 L80 30 Z" ' + F + '/><line x1="80" y1="30" x2="80" y2="120" stroke="#004d40" stroke-dasharray="5 4" stroke-width="2"/><text x="140" y="22" text-anchor="middle">' + b + ' ' + FT + '</text><text x="140" y="140" text-anchor="middle">' + b2 + ' ' + FT + '</text><text x="86" y="80">' + h + ' ' + FT + '</text>', 290, 150); dis = [b * b2 * h / 2, (b + b2) * h, b2 * h]; ex = ['A = ½(b₁ + b₂)h = ½(' + b + ' + ' + b2 + ') × ' + h + ' = ' + num(r) + ' ' + FT2 + '.']; }
    return S.armar('area', T('What is the <strong>area</strong> of the ', '¿Cuál es el <strong>área</strong> del ') + nombre + '?', '', num(r) + ' ' + FT2, dis.map(function (v) { return num(v) + ' ' + FT2; }), ex, { fig: fig });
  }

  /* 3 · Area in context */
  function genContexto() {
    var t = rnd(0, 2);
    if (t === 0) { var l = rnd(10, 20), a = rnd(8, 15), p = pick([2, 3, 4, 5]) + pick([0, 0.5]), A = l * a;
      return S.armar('ctx', T('A room is <strong>' + l + ' ft</strong> by <strong>' + a + ' ft</strong>. Carpet costs <strong>' + $$(p, 2) + ' per square foot</strong>. How much does it cost to carpet the room?', 'Una habitación mide <strong>' + l + ' pies</strong> por <strong>' + a + ' pies</strong>. La alfombra cuesta <strong>' + $$(p, 2) + ' el pie cuadrado</strong>. ¿Cuánto cuesta alfombrar la habitación?'), '', $$(A * p, 2),
        [$$(2 * (l + a) * p, 2), $$(A, 2), $$((l + a) * p, 2)], [T('Area: ', 'Área: ') + l + ' × ' + a + ' = ' + A + ' ' + FT2 + '.', A + ' × ' + $$(p, 2) + ' = ' + $$(A * p, 2) + '.']); }
    if (t === 1) { var b = 2 * rnd(4, 15), h = rnd(5, 20), A2 = b * h / 2, bolsa = pick([20, 25, 50]), n = Math.ceil(A2 / bolsa);
      return S.armar('ctx', T('A triangular garden has a base of <strong>' + b + ' ft</strong> and a height of <strong>' + h + ' ft</strong>. One bag of seed covers <strong>' + bolsa + ' sq ft</strong>. How many bags are needed?', 'Un jardín triangular tiene una base de <strong>' + b + ' pies</strong> y una altura de <strong>' + h + ' pies</strong>. Una bolsa de semillas cubre <strong>' + bolsa + ' pies²</strong>. ¿Cuántas bolsas se necesitan?'), '', String(n),
        [String(Math.ceil(b * h / bolsa)), String(Math.max(1, Math.floor(A2 / bolsa)) === n ? n + 1 : Math.max(1, Math.floor(A2 / bolsa))), String(n + 2)], [T('Area: ', 'Área: ') + '½ × ' + b + ' × ' + h + ' = ' + A2 + ' ' + FT2 + '.', A2 + ' ÷ ' + bolsa + ' = ' + num(A2 / bolsa, 2) + T(' → round up: ', ' → se redondea hacia arriba: ') + n + T(' bags (you cannot buy part of a bag).', ' bolsas (no se puede comprar media bolsa).')]); }
    var L = rnd(20, 60), W = rnd(10, 40), F2 = 2 * (L + W), pr = pick([3, 4, 5, 6]);
    return S.armar('ctx', T('A fence will go around a yard of <strong>' + L + ' ft</strong> by <strong>' + W + ' ft</strong>. The fence costs <strong>' + $$(pr) + ' per foot</strong>. How much will it cost?', 'Se va a cercar un patio de <strong>' + L + ' pies</strong> por <strong>' + W + ' pies</strong>. La cerca cuesta <strong>' + $$(pr) + ' el pie</strong>. ¿Cuánto costará?'), '', $$(F2 * pr),
      [$$(L * W * pr), $$((L + W) * pr), $$(F2)], [T('A fence goes around: it is the perimeter. ', 'Una cerca rodea: es el perímetro. ') + 'P = 2(' + L + ' + ' + W + ') = ' + F2 + ' ' + FT + '.', F2 + ' × ' + $$(pr) + ' = ' + $$(F2 * pr) + '.']);
  }

  /* 4 · Similar figures */
  function genSemejanza() {
    var k = pick([2, 3, 1.5, 2.5]), a = 2 * rnd(2, 8), b = 2 * rnd(2, 9), A = a * k, B = b * k;
    if (Math.random() < 0.5) {
      return S.armar('sem', T('The two triangles are <strong>similar</strong>. The small one has sides <strong>' + a + '</strong> and <strong>' + b + '</strong>; in the large one, the side that matches ' + a + ' is <strong>' + num(A) + '</strong>. How long is the side that matches ' + b + '?', 'Los dos triángulos son <strong>semejantes</strong>. El pequeño tiene lados <strong>' + a + '</strong> y <strong>' + b + '</strong>; en el grande, el lado que corresponde a ' + a + ' mide <strong>' + num(A) + '</strong>. ¿Cuánto mide el lado que corresponde a ' + b + '?'), '', num(B),
        [num(b + A - a), num(b * a / A, 1), num(B + k)], [T('Scale factor: ', 'Factor de escala: ') + num(A) + ' ÷ ' + a + ' = ' + num(k) + '.', b + ' × ' + num(k) + ' = ' + num(B) + '.']);
    }
    var vara = pick([3, 4, 5, 6]), sv = pick([2, 4, 5, 8]), se = sv * pick([5, 6, 8, 10, 12]), alto = vara * se / sv;
    if (alto !== Math.round(alto * 2) / 2) return genSemejanza();
    return S.armar('sem', T('A <strong>' + vara + '-ft</strong> pole casts a shadow of <strong>' + sv + ' ft</strong>. At the same time, a tree casts a shadow of <strong>' + se + ' ft</strong>. How tall is the tree?', 'Un poste de <strong>' + vara + ' pies</strong> proyecta una sombra de <strong>' + sv + ' pies</strong>. A la misma hora, un árbol proyecta una sombra de <strong>' + se + ' pies</strong>. ¿Cuánto mide el árbol?'), '', num(alto) + ' ' + FT,
      [num(se * sv / vara, 1) + ' ' + FT, num(se + vara - sv) + ' ' + FT, num(alto + vara) + ' ' + FT], [T('Height and shadow form similar triangles: ', 'Altura y sombra forman triángulos semejantes: ') + vara + '/' + sv + ' = h/' + se + '.', 'h = ' + vara + ' × ' + se + ' ÷ ' + sv + ' = ' + num(alto) + ' ' + FT + '.']);
  }

  /* 5 · Scale drawings */
  function genEscala() {
    var esc = pick([2, 4, 5, 8, 10]), l = pick([2, 3, 4, 5, 6]) + pick([0, 0.5]), a = pick([1.5, 2, 2.5, 3, 4]), t = rnd(0, 1);
    if (t === 0) return S.armar('esc', T('On a floor plan, <strong>1 in</strong> = <strong>' + esc + ' ft</strong>. A wall measures <strong>' + num(l) + ' in</strong> on the plan. How long is the real wall?', 'En un plano, <strong>1 pulgada</strong> = <strong>' + esc + ' pies</strong>. Una pared mide <strong>' + num(l) + ' pulgadas</strong> en el plano. ¿Cuánto mide la pared real?'), '', num(l * esc) + ' ' + FT,
      [num(l + esc) + ' ' + FT, num(l * esc * 12) + ' ' + FT, num(l * esc / 2) + ' ' + FT], [num(l) + ' × ' + esc + ' = ' + num(l * esc) + ' ' + FT + '.']);
    var R1 = l * esc, R2 = a * esc;
    return S.armar('esc', T('On a plan where <strong>1 in</strong> = <strong>' + esc + ' ft</strong>, a room measures <strong>' + num(l) + ' in</strong> by <strong>' + num(a) + ' in</strong>. What is the real area of the room?', 'En un plano donde <strong>1 pulgada</strong> = <strong>' + esc + ' pies</strong>, una habitación mide <strong>' + num(l) + '</strong> por <strong>' + num(a) + ' pulgadas</strong>. ¿Cuál es el área real de la habitación?'), '', num(R1 * R2) + ' ' + FT2,
      [num(l * a * esc) + ' ' + FT2, num(l * a) + ' ' + FT2, num(2 * (R1 + R2)) + ' ' + FT2], [T('First the real lengths: ', 'Primero las medidas reales: ') + num(l) + ' × ' + esc + ' = ' + num(R1) + T(' ft and ', ' pies y ') + num(a) + ' × ' + esc + ' = ' + num(R2) + ' ' + FT + '.', num(R1) + ' × ' + num(R2) + ' = ' + num(R1 * R2) + ' ' + FT2 + T('. (Multiplying the plan area by ' + esc + ' is a common error.)', '. (Multiplicar el área del plano por ' + esc + ' es un error común.)')]);
  }

  S.iniciar({
    todo: T('All five categories', 'Las cinco categorías'),
    orden: ['perim', 'area', 'ctx', 'sem', 'esc'],
    cats: {
      perim: { id: T('perimeter', 'perimetro'), nombre: T('Perimeter', 'Perímetro'), desc: T('Rectangles, triangles, squares', 'Rectángulos, triángulos, cuadrados'), color: '#1565c0', gen: genPerim, tiempo: 40,
        consejo: T('The perimeter is the distance around: add all the sides.', 'El perímetro es la distancia alrededor: sume todos los lados.'), lec: lec('7-2', 1), inter: pra('7-2', 1) },
      area: { id: T('area', 'area'), nombre: T('Area', 'Área'), desc: T('Rectangle, triangle, parallelogram, trapezoid', 'Rectángulo, triángulo, paralelogramo, trapecio'), color: '#6a1b9a', gen: genArea, tiempo: 50,
        consejo: T('Use the height that makes a right angle with the base. Triangles and trapezoids take ½. Formulas are on the GED formula sheet.', 'Use la altura que forma ángulo recto con la base. Triángulos y trapecios llevan ½. Las fórmulas están en la hoja de fórmulas del GED.'), lec: lec('7-1', 2), inter: pra('7-1', 2) },
      ctx: { id: T('context', 'contexto'), nombre: T('Area and perimeter in context', 'Área y perímetro en contexto'), desc: T('Carpet, seed, fences', 'Alfombra, semillas, cercas'), color: '#00695c', gen: genContexto, tiempo: 70,
        consejo: T('Covering a surface (carpet, paint, seed) is area; going around (fence, frame) is perimeter.', 'Cubrir una superficie (alfombra, pintura, semillas) es área; rodear (cerca, marco) es perímetro.'), lec: lec('7-1', 2), inter: pra('7-1', 2) },
      sem: { id: T('similar', 'semejanza'), nombre: T('Similar figures', 'Figuras semejantes'), desc: T('Matching sides and shadows', 'Lados correspondientes y sombras'), color: '#ad1457', gen: genSemejanza, tiempo: 75,
        consejo: T('In similar figures, every side is multiplied by the same scale factor. Set up a proportion with matching sides.', 'En figuras semejantes, todos los lados se multiplican por el mismo factor de escala. Plantee una proporción con lados correspondientes.'), lec: lec('6-3'), inter: pra('6-3') },
      esc: { id: T('scale', 'escala'), nombre: T('Scale drawings', 'Planos a escala'), desc: T('From the plan to real size', 'Del plano al tamaño real'), color: '#5C3900', gen: genEscala, tiempo: 75,
        consejo: T('Change each length to real size first, then calculate the area.', 'Pase primero cada medida al tamaño real y después calcule el área.'), lec: lec('6-3'), inter: pra('6-3') }
    }
  });
})();
