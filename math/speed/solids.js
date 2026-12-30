/* LearnGED · Speed practice bank: solids, volume and surface area (Level 4). Port of GEDparaHispanos math/fast_geo_3D. CC BY-NC-SA 4.0 */
(function () {
  'use strict';
  var S = SPD, T = S.T, rnd = S.rnd, pick = S.pick, num = S.num, red = S.redondea;
  function lec(n, niv) { return (niv ? '../' + T('level-', 'nivel-') + niv + '/' : '') + T('lesson-' + n + '.html', 'leccion-' + n + '.html'); }
  function pra(n, niv) { return (niv ? '../' + T('level-', 'nivel-') + niv + '/' : '') + T('practice-' + n + '.html', 'practica-' + n + '.html'); }
  var IN = T('in', 'pulg.'), IN2 = T('sq in', 'pulg.²'), IN3 = T('cu in', 'pulg.³'), FT = T('ft', 'pies'), FT3 = T('cu ft', 'pies³');
  var PI = T('Use π ≈ 3.14.', 'Use π ≈ 3.14.');
  function v(x, u) { return num(red(x, 2)) + ' ' + u; }
  function fig(c) { return '<svg viewBox="0 0 220 150" width="220" height="150" role="img" aria-label="' + T('Solid figure', 'Cuerpo geométrico') + '"><g font-family="Segoe UI,Arial" font-size="14" fill="#1f2933" stroke="#004d40" stroke-width="2.5">' + c + '</g></svg>'; }
  var TX = 'stroke="none"';
  function prisma(l, a, h) { return fig('<path d="M30 60 L140 60 L140 130 L30 130 Z" fill="#e0f2f1"/><path d="M30 60 L70 30 L180 30 L140 60 Z M140 60 L180 30 L180 100 L140 130 Z" fill="#cce8e4"/><text x="85" y="146" text-anchor="middle" ' + TX + '>' + l + '</text><text x="168" y="124" ' + TX + '>' + a + '</text><text x="22" y="100" text-anchor="end" ' + TX + '>' + h + '</text>'); }
  function cilindro(r, h) { return fig('<ellipse cx="110" cy="35" rx="55" ry="15" fill="#cce8e4"/><path d="M55 35 L55 115 A55 15 0 0 0 165 115 L165 35" fill="#e0f2f1"/><line x1="110" y1="35" x2="165" y2="35" stroke-dasharray="4 3"/><text x="135" y="28" ' + TX + '>r = ' + r + '</text><text x="172" y="80" ' + TX + '>h = ' + h + '</text>'); }
  function cono(r, h) { return fig('<path d="M110 15 L55 120 A55 15 0 0 0 165 120 Z" fill="#e0f2f1"/><line x1="110" y1="15" x2="110" y2="120" stroke-dasharray="4 3"/><line x1="110" y1="120" x2="165" y2="120" stroke-dasharray="4 3"/><text x="136" y="140" ' + TX + '>r = ' + r + '</text><text x="116" y="80" ' + TX + '>h = ' + h + '</text>'); }
  function esfera(r) { return fig('<circle cx="110" cy="75" r="60" fill="#e0f2f1"/><ellipse cx="110" cy="75" rx="60" ry="14" fill="none" stroke-dasharray="4 3"/><line x1="110" y1="75" x2="170" y2="75"/><text x="140" y="68" ' + TX + '>r = ' + r + '</text>'); }
  function piramide(b, h) { return fig('<path d="M40 120 L150 120 L185 95 L110 20 Z" fill="#e0f2f1"/><path d="M40 120 L110 20 L150 120" fill="#cce8e4"/><line x1="110" y1="20" x2="112" y2="108" stroke-dasharray="4 3"/><text x="95" y="140" ' + TX + '>' + b + '</text><text x="118" y="75" ' + TX + '>h = ' + h + '</text>'); }

  /* 1 · Prisms and cubes */
  function genPrisma() {
    var t = rnd(0, 2), l = rnd(3, 12), a = rnd(2, 9), h = rnd(2, 10);
    if (t === 0) return S.armar('prisma', T('What is the <strong>volume</strong> of the rectangular prism? (V = lwh)', '¿Cuál es el <strong>volumen</strong> del prisma rectangular? (V = lah)'), '', v(l * a * h, IN3),
      [v(2 * (l * a + l * h + a * h), IN3), v(l + a + h, IN3), v(l * a, IN3)], ['V = ' + l + ' × ' + a + ' × ' + h + ' = ' + (l * a * h) + ' ' + IN3 + '.'], { fig: prisma(l + ' ' + IN, a + ' ' + IN, h + ' ' + IN) });
    if (t === 1) { var SA = 2 * (l * a + l * h + a * h);
      return S.armar('prisma', T('What is the <strong>surface area</strong> of the prism? [SA = 2(lw + lh + wh)]', '¿Cuál es el <strong>área total</strong> del prisma? [SA = 2(la + lh + ah)]'), '', v(SA, IN2),
        [v(l * a * h, IN2), v(SA / 2, IN2), v(l * a + l * h + a * h + 10, IN2)], [T('Three pairs of faces: ', 'Tres pares de caras: ') + l + '×' + a + ' = ' + (l * a) + ', ' + l + '×' + h + ' = ' + (l * h) + ', ' + a + '×' + h + ' = ' + (a * h) + '.', '2 × ' + (l * a + l * h + a * h) + ' = ' + SA + ' ' + IN2 + '.'], { fig: prisma(l + ' ' + IN, a + ' ' + IN, h + ' ' + IN) }); }
    var s = rnd(2, 10);
    return S.armar('prisma', T('A cube has edges of <strong>' + s + ' ' + IN + '</strong>. What is its volume? (V = s³)', 'Un cubo tiene aristas de <strong>' + s + ' ' + IN + '</strong>. ¿Cuál es su volumen? (V = a³)'), '', v(s * s * s, IN3),
      [v(6 * s * s, IN3), v(3 * s, IN3), v(s * s, IN3)], ['V = ' + s + ' × ' + s + ' × ' + s + ' = ' + (s * s * s) + ' ' + IN3 + '.']);
  }

  /* 2 · Cylinders */
  function genCilindro() {
    var r = rnd(2, 8), h = rnd(3, 12), t = rnd(0, 2);
    if (t < 2) { var V = 3.14 * r * r * h;
      var texto = t === 0 ? T('What is the <strong>volume</strong> of the cylinder? (V = πr²h) ', '¿Cuál es el <strong>volumen</strong> del cilindro? (V = πr²h) ') + PI
        : T('A cylindrical tank has a radius of <strong>' + r + ' ft</strong> and a height of <strong>' + h + ' ft</strong>. How much water does it hold? ', 'Un tanque cilíndrico tiene <strong>' + r + ' pies</strong> de radio y <strong>' + h + ' pies</strong> de altura. ¿Cuánta agua cabe? ') + PI;
      var u = t === 0 ? IN3 : FT3;
      return S.armar('cil', texto, '', v(V, u), [v(3.14 * 2 * r * h, u), v(3.14 * r * h, u), v(3.14 * (2 * r) * (2 * r) * h, u)],
        ['V = 3.14 × ' + r + '² × ' + h + ' = 3.14 × ' + (r * r) + ' × ' + h + ' = ' + v(V, u) + '.', T('Careful: if they give the diameter, use half of it.', 'Cuidado: si dan el diámetro, use la mitad.')], { fig: t === 0 ? cilindro(r + ' ' + IN, h + ' ' + IN) : '' }); }
    var SA = 2 * 3.14 * r * (r + h);
    return S.armar('cil', T('A can has a radius of <strong>' + r + ' ' + IN + '</strong> and a height of <strong>' + h + ' ' + IN + '</strong>. What is its <strong>surface area</strong>? [SA = 2πrh + 2πr²] ', 'Una lata tiene <strong>' + r + ' ' + IN + '</strong> de radio y <strong>' + h + ' ' + IN + '</strong> de altura. ¿Cuál es su <strong>área total</strong>? [SA = 2πrh + 2πr²] ') + PI, '', v(SA, IN2),
      [v(2 * 3.14 * r * h, IN2), v(3.14 * r * r * h, IN2), v(3.14 * r * (r + h), IN2)], [T('Two circles: ', 'Dos círculos: ') + '2 × 3.14 × ' + (r * r) + ' = ' + num(red(2 * 3.14 * r * r, 2)) + T('; side: ', '; lado: ') + '2 × 3.14 × ' + r + ' × ' + h + ' = ' + num(red(2 * 3.14 * r * h, 2)) + '.', T('Total: ', 'Total: ') + v(SA, IN2) + '.']);
  }

  /* 3 · Cones */
  function genCono() {
    var r = 3 * rnd(1, 3), h = rnd(4, 12), V = 3.14 * r * r * h / 3;
    if (Math.random() < 0.65) return S.armar('cono', T('What is the <strong>volume</strong> of the cone? (V = ⅓πr²h) ', '¿Cuál es el <strong>volumen</strong> del cono? (V = ⅓πr²h) ') + PI, '', v(V, IN3),
      [v(3.14 * r * r * h, IN3), v(3.14 * r * h / 3, IN3), v(V / 2, IN3)], ['V = ⅓ × 3.14 × ' + r + '² × ' + h + ' = ' + v(V, IN3) + '.', T('A cone holds one third of the cylinder with the same base and height.', 'Un cono contiene un tercio del cilindro de igual base y altura.')], { fig: cono(r + ' ' + IN, h + ' ' + IN) });
    var tr = pick([[3, 4, 5], [6, 8, 10], [5, 12, 13]]), rr = tr[0], hh = tr[1], l = tr[2], SA = 3.14 * rr * (rr + l);
    return S.armar('cono', T('A cone has a radius of <strong>' + rr + '</strong> and a slant height of <strong>' + l + '</strong>. What is its <strong>surface area</strong>? [SA = πrs + πr²] ', 'Un cono tiene <strong>' + rr + '</strong> de radio y <strong>' + l + '</strong> de altura inclinada. ¿Cuál es su <strong>área total</strong>? [SA = πrs + πr²] ') + PI, '', num(red(SA, 2)),
      [num(red(3.14 * rr * l, 2)), num(red(3.14 * rr * rr * hh / 3, 2)), num(red(3.14 * rr * (rr + hh), 2))], [T('Base: ', 'Base: ') + '3.14 × ' + (rr * rr) + ' = ' + num(red(3.14 * rr * rr, 2)) + T('; side: ', '; lado: ') + '3.14 × ' + rr + ' × ' + l + ' = ' + num(red(3.14 * rr * l, 2)) + '.', T('Total: ', 'Total: ') + num(red(SA, 2)) + '.']);
  }

  /* 4 · Pyramids */
  function genPiramide() {
    var b = rnd(3, 12), h = 3 * rnd(1, 5);
    if (Math.random() < 0.6) { var V = b * b * h / 3;
      return S.armar('pir', T('What is the <strong>volume</strong> of the square pyramid? (V = ⅓Bh, where B is the area of the base)', '¿Cuál es el <strong>volumen</strong> de la pirámide de base cuadrada? (V = ⅓Bh, donde B es el área de la base)'), '', v(V, IN3),
        [v(b * b * h, IN3), v(b * h / 3, IN3), v(b * b + h, IN3)], ['B = ' + b + '² = ' + (b * b) + '.', 'V = ⅓ × ' + (b * b) + ' × ' + h + ' = ' + v(V, IN3) + '.'], { fig: piramide(b + ' ' + IN, h + ' ' + IN) }); }
    var g = pick([[6, 4, 5], [8, 3, 5], [10, 12, 13], [16, 6, 10], [12, 8, 10]]), bb = g[0], sl = g[2], SA = bb * bb + 2 * bb * sl;
    return S.armar('pir', T('A tent is a square pyramid with a base of <strong>' + bb + ' ft</strong> and a slant height of <strong>' + sl + ' ft</strong>. What is its <strong>surface area</strong>, floor included? [SA = ½ps + B]', 'Una tienda de campaña es una pirámide cuadrada con base de <strong>' + bb + ' pies</strong> y altura inclinada de <strong>' + sl + ' pies</strong>. ¿Cuál es su <strong>área total</strong>, con el piso? [SA = ½ps + B]'), '', num(SA) + ' ' + T('sq ft', 'pies²'),
      [num(2 * bb * sl) + ' ' + T('sq ft', 'pies²'), num(bb * bb + 4 * bb * sl) + ' ' + T('sq ft', 'pies²'), num(bb * bb * g[1] / 3) + ' ' + T('sq ft', 'pies²')], ['B = ' + bb + '² = ' + (bb * bb) + '; p = 4 × ' + bb + ' = ' + (4 * bb) + '.', (bb * bb) + ' + ½ × ' + (4 * bb) + ' × ' + sl + ' = ' + (bb * bb) + ' + ' + (2 * bb * sl) + ' = ' + SA + '.']);
  }

  /* 5 · Spheres */
  function genEsfera() {
    var r = rnd(2, 9);
    if (Math.random() < 0.55) { var V = 4 / 3 * 3.14 * r * r * r;
      return S.armar('esf', T('What is the <strong>volume</strong> of the sphere? (V = ⁴⁄₃πr³) ', '¿Cuál es el <strong>volumen</strong> de la esfera? (V = ⁴⁄₃πr³) ') + PI + T(' Round to the nearest tenth.', ' Redondee a la décima.'), '', num(red(V, 1)) + ' ' + IN3,
        [num(red(4 * 3.14 * r * r, 1)) + ' ' + IN3, num(red(3.14 * r * r * r, 1)) + ' ' + IN3, num(red(4 / 3 * 3.14 * r * r, 1)) + ' ' + IN3], ['V = ⁴⁄₃ × 3.14 × ' + r + '³ = ⁴⁄₃ × 3.14 × ' + (r * r * r) + ' ≈ ' + num(red(V, 1)) + ' ' + IN3 + '.'], { fig: esfera(r + ' ' + IN) }); }
    var SA = 4 * 3.14 * r * r;
    return S.armar('esf', T('A decorative ball with a radius of <strong>' + r + ' ' + IN + '</strong> will be painted. What is its <strong>surface area</strong>? (SA = 4πr²) ', 'Se va a pintar una esfera decorativa de <strong>' + r + ' ' + IN + '</strong> de radio. ¿Cuál es su <strong>área</strong>? (SA = 4πr²) ') + PI, '', v(SA, IN2),
      [v(3.14 * r * r, IN2), v(4 / 3 * 3.14 * r * r * r, IN2), v(4 * 3.14 * r, IN2)], ['SA = 4 × 3.14 × ' + r + '² = 4 × 3.14 × ' + (r * r) + ' = ' + v(SA, IN2) + '.']);
  }

  S.iniciar({
    todo: T('All five categories', 'Las cinco categorías'),
    orden: ['prisma', 'cil', 'cono', 'pir', 'esf'],
    cats: {
      prisma: { id: T('prisms', 'prismas'), nombre: T('Prisms and cubes', 'Prismas y cubos'), desc: T('Volume and surface area', 'Volumen y área total'), color: '#1565c0', gen: genPrisma, tiempo: 60,
        consejo: T('Volume counts the cubes inside (cubic units); surface area adds the faces (square units).', 'El volumen cuenta los cubos de dentro (unidades cúbicas); el área total suma las caras (unidades cuadradas).'), lec: lec('7-1', 3), inter: pra('7-1', 3) },
      cil: { id: T('cylinders', 'cilindros'), nombre: T('Cylinders', 'Cilindros'), desc: T('Tanks and cans', 'Tanques y latas'), color: '#00695c', gen: genCilindro, tiempo: 75,
        consejo: T('V = πr²h. Square the radius first, then multiply. If they give the diameter, divide it by 2.', 'V = πr²h. Primero eleve el radio al cuadrado y después multiplique. Si dan el diámetro, divídalo entre 2.'), lec: lec('7-1', 3), inter: pra('7-1', 3) },
      cono: { id: T('cones', 'conos'), nombre: T('Cones', 'Conos'), desc: T('One third of a cylinder', 'Un tercio de un cilindro'), color: '#ad1457', gen: genCono, tiempo: 75,
        consejo: T('A cone is ⅓ of the cylinder with the same base and height. For the surface area you need the slant height (s).', 'Un cono es ⅓ del cilindro de igual base y altura. Para el área total hace falta la altura inclinada (s).'), lec: lec('2-1'), inter: pra('2-1') },
      pir: { id: T('pyramids', 'piramides'), nombre: T('Pyramids', 'Pirámides'), desc: T('One third of a prism', 'Un tercio de un prisma'), color: '#6a1b9a', gen: genPiramide, tiempo: 75,
        consejo: T('V = ⅓Bh, where B is the area of the base, not the side of the base.', 'V = ⅓Bh, donde B es el área de la base, no el lado de la base.'), lec: lec('2-1'), inter: pra('2-1') },
      esf: { id: T('spheres', 'esferas'), nombre: T('Spheres', 'Esferas'), desc: T('Balls and domes', 'Pelotas y cúpulas'), color: '#5C3900', gen: genEsfera, tiempo: 60,
        consejo: T('Volume uses r³ and ⁴⁄₃; surface area uses r² and 4. The formulas are on the GED formula sheet.', 'El volumen usa r³ y ⁴⁄₃; el área usa r² y 4. Las fórmulas están en la hoja de fórmulas del GED.'), lec: lec('2-1'), inter: pra('2-1') }
    }
  });
})();
