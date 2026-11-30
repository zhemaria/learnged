/* LearnGED · Speed practice bank: percent and proportions in everyday problems (Level 2).
   Port of GEDparaHispanos math/fast_porciento (GED Q.3). CC BY-NC-SA 4.0 */
(function () {
  'use strict';
  var S = SPD, T = S.T, rnd = S.rnd, pick = S.pick, num = S.num, $$ = S.dinero, pct = S.pct;
  function lec(n) { return T('lesson-' + n + '.html', 'leccion-' + n + '.html'); }
  function pra(n) { return T('practice-' + n + '.html', 'practica-' + n + '.html'); }

  /* 1 · Unit rates */
  function genUnitaria() {
    var t = rnd(0, 2), texto, r, dis, ex;
    if (t === 0) { var n = pick([4, 6, 8, 10, 12]), u = rnd(50, 250) / 100, tot = S.redondea(n * u, 2);
      texto = T('A pack of <strong>' + n + '</strong> bottles of water costs <strong>' + $$(tot, 2) + '</strong>. How much does each bottle cost?', 'Un paquete de <strong>' + n + '</strong> botellas de agua cuesta <strong>' + $$(tot, 2) + '</strong>. ¿Cuánto cuesta cada botella?');
      r = $$(u, 2); dis = [$$(tot * n, 2), $$(u + 0.1, 2), $$(u * 10, 2)]; ex = [T('Unit price = total ÷ number of items: ', 'Precio unitario = total ÷ número de artículos: ') + $$(tot, 2) + ' ÷ ' + n + ' = ' + $$(u, 2) + '.']; }
    else if (t === 1) { var h = rnd(3, 6), v = pick([45, 50, 55, 60, 65]), mi = h * v;
      texto = T('A truck travels <strong>' + mi + ' miles</strong> in <strong>' + h + ' hours</strong> at a constant speed. What is its speed?', 'Un camión recorre <strong>' + mi + ' millas</strong> en <strong>' + h + ' horas</strong> a velocidad constante. ¿Cuál es su velocidad?');
      r = v + T(' miles per hour', ' millas por hora'); dis = [(mi * h) + T(' miles per hour', ' millas por hora'), (v + 5) + T(' miles per hour', ' millas por hora'), (v - 10) + T(' miles per hour', ' millas por hora')];
      ex = [T('Speed = distance ÷ time: ', 'Velocidad = distancia ÷ tiempo: ') + mi + ' ÷ ' + h + ' = ' + v + '.']; }
    else { var a = pick([12, 16, 24]), pa = S.redondea(a * rnd(18, 30) / 100, 2), b = pick([18, 20, 32]), pb = S.redondea(b * rnd(18, 30) / 100, 2);
      var ua = pa / a, ub = pb / b; if (Math.abs(ua - ub) < 0.01) return genUnitaria();
      texto = T('Which is the better buy: <strong>' + a + ' ounces for ' + $$(pa, 2) + '</strong> or <strong>' + b + ' ounces for ' + $$(pb, 2) + '</strong>?', '¿Qué conviene más: <strong>' + a + ' onzas por ' + $$(pa, 2) + '</strong> o <strong>' + b + ' onzas por ' + $$(pb, 2) + '</strong>?');
      var A = T('The ' + a + '-ounce one', 'La de ' + a + ' onzas'), B = T('The ' + b + '-ounce one', 'La de ' + b + ' onzas');
      r = ua < ub ? A : B; dis = [ua < ub ? B : A, T('They cost the same per ounce', 'Cuestan lo mismo por onza'), T('It cannot be known', 'No se puede saber')];
      return S.armar('unit', texto, '', r, dis, [T('Compare the price per ounce: ', 'Se compara el precio por onza: ') + $$(pa, 2) + ' ÷ ' + a + ' ≈ ' + $$(ua, 3).replace(/0$/, '') + '; ' + $$(pb, 2) + ' ÷ ' + b + ' ≈ ' + $$(ub, 3).replace(/0$/, '') + '.', T('The lower price per ounce is the better buy.', 'El menor precio por onza es la mejor compra.')], { fijo: [A, B, dis[1], dis[2]] }); }
    return S.armar('unit', texto, '', r, dis, ex);
  }

  /* 2 · Direct proportion (rule of three) */
  function genDirecta() {
    var t = rnd(0, 2), texto, r, dis, ex;
    if (t === 0) { var p1 = pick([2, 4, 6]), c1 = pick([2, 3, 4, 6]), p2, c2; do { p2 = pick([3, 4, 6, 8, 10, 12]); c2 = c1 * p2 / p1; } while (p2 === p1 || Math.round(c2 * 2) !== c2 * 2);
      texto = T('A recipe for <strong>' + p1 + ' people</strong> uses <strong>' + c1 + ' cups</strong> of flour. How many cups are needed for <strong>' + p2 + ' people</strong>?', 'Una receta para <strong>' + p1 + ' personas</strong> lleva <strong>' + c1 + ' tazas</strong> de harina. ¿Cuántas tazas se necesitan para <strong>' + p2 + ' personas</strong>?');
      r = num(c2) + T(' cups', ' tazas'); dis = [num(c1 + p2 - p1) + T(' cups', ' tazas'), num(c1 * p2) + T(' cups', ' tazas'), num(c2 + 1) + T(' cups', ' tazas')];
      ex = [c1 + '/' + p1 + ' = x/' + p2 + '.', 'x = ' + c1 + ' × ' + p2 + ' ÷ ' + p1 + ' = ' + num(c2) + '.']; }
    else if (t === 1) { var esc = pick([20, 25, 40, 50]), inch = pick([1.5, 2, 2.5, 3, 3.5, 4]), mi = esc * inch;
      texto = T('On a map, <strong>1 inch</strong> represents <strong>' + esc + ' miles</strong>. Two cities are <strong>' + num(inch) + ' inches</strong> apart on the map. How far apart are they really?', 'En un mapa, <strong>1 pulgada</strong> representa <strong>' + esc + ' millas</strong>. Dos ciudades están a <strong>' + num(inch) + ' pulgadas</strong> en el mapa. ¿A qué distancia están en realidad?');
      r = num(mi) + T(' miles', ' millas'); dis = [num(esc + inch) + T(' miles', ' millas'), num(esc / inch, 1) + T(' miles', ' millas'), num(mi + esc) + T(' miles', ' millas')];
      ex = [num(inch) + ' × ' + esc + ' = ' + num(mi) + T(' miles.', ' millas.')]; }
    else { var v = pick([40, 50, 60]), h1 = rnd(2, 5), m1 = v * h1, m2 = v * (h1 + rnd(1, 4)), h2 = m2 / v;
      texto = T('A bus travels <strong>' + m1 + ' miles</strong> in <strong>' + h1 + ' hours</strong>. At the same speed, how long does it take to travel <strong>' + m2 + ' miles</strong>?', 'Un autobús recorre <strong>' + m1 + ' millas</strong> en <strong>' + h1 + ' horas</strong>. A la misma velocidad, ¿cuánto tarda en recorrer <strong>' + m2 + ' millas</strong>?');
      r = h2 + T(' hours', ' horas'); dis = [(h2 + 1) + T(' hours', ' horas'), (h1 + 1) + T(' hours', ' horas'), num(m2 / h1, 0) + T(' hours', ' horas')];
      ex = [T('Speed: ', 'Velocidad: ') + m1 + ' ÷ ' + h1 + ' = ' + v + T(' miles per hour.', ' millas por hora.'), m2 + ' ÷ ' + v + ' = ' + h2 + T(' hours.', ' horas.')]; }
    return S.armar('dir', texto, '', r, dis, ex);
  }

  /* 3 · Percent in context */
  function genPorciento() {
    var t = rnd(0, 2), texto, r, dis, ex;
    if (t === 0) { var n, p, b; do { n = pick([20, 25, 40, 50]); p = pick([60, 70, 80, 90]); b = n * p / 100; } while (b !== Math.round(b));
      texto = T('Luis answered <strong>' + b + ' of ' + n + '</strong> questions correctly. What percent did he get right?', 'Luis contestó bien <strong>' + b + ' de ' + n + '</strong> preguntas. ¿Qué porcentaje contestó bien?');
      r = pct(p); dis = [pct(100 - p), pct(b), pct(p - 5)]; ex = [b + ' ÷ ' + n + ' = ' + num(p / 100) + ' → ' + p + '%.']; }
    else if (t === 1) { var tv = 50 * rnd(4, 14), imp = tv * 0.1025;
      texto = T('A TV costs <strong>' + $$(tv) + '</strong>, and the sales tax in Chicago is <strong>10.25%</strong>. What is the total price?', 'Un televisor cuesta <strong>' + $$(tv) + '</strong> y el impuesto de ventas en Chicago es del <strong>10.25%</strong>. ¿Cuál es el precio total?');
      r = $$(tv * 1.1025, 2); dis = [$$(imp, 2), $$(tv + 10.25, 2), $$(tv * 1.1, 2)];
      ex = [T('Tax: ', 'Impuesto: ') + '0.1025 × ' + $$(tv) + ' = ' + $$(imp, 2) + '.', $$(tv) + ' + ' + $$(imp, 2) + ' = ' + $$(tv * 1.1025, 2) + '.']; }
    else { var c = 4 * rnd(8, 20), pr = pick([15, 20]);
      texto = T('Dinner cost <strong>' + $$(c) + '</strong>, and you want to leave ' + S.un(pr) + '<strong>' + pr + '%</strong> tip. How much is the tip?', 'La cena costó <strong>' + $$(c) + '</strong> y quiere dejar <strong>' + pr + '%</strong> de propina. ¿Cuánto deja de propina?');
      r = $$(c * pr / 100, 2); dis = [$$(c * (1 + pr / 100), 2), $$(c * pr / 10, 2), $$(pr, 2)]; ex = [num(pr / 100) + ' × ' + $$(c) + ' = ' + $$(c * pr / 100, 2) + '.']; }
    return S.armar('porc', texto, '', r, dis, ex);
  }

  /* 4 · Find the original amount; interest */
  function genOriginal() {
    var t = rnd(0, 2), texto, r, dis, ex;
    if (t === 0) { var p = pick([20, 25, 40]), orig = 20 * rnd(3, 10), ahora = orig * (1 - p / 100);
      texto = T('A jacket is <strong>' + p + '% off</strong> and now costs <strong>' + $$(ahora) + '</strong>. What was the original price?', 'Una chaqueta está rebajada un <strong>' + p + '%</strong> y ahora cuesta <strong>' + $$(ahora) + '</strong>. ¿Cuál era el precio original?');
      r = $$(orig); dis = [$$(ahora * (1 + p / 100)), $$(ahora + p), $$(ahora / (p / 100))];
      ex = [T('If ', 'Si se descuenta el ') + p + T('% is taken off, ', '%, queda el ') + (100 - p) + T('% is left: ', '%: ') + num(1 - p / 100) + ' × x = ' + $$(ahora) + '.', 'x = ' + $$(ahora) + ' ÷ ' + num(1 - p / 100) + ' = ' + $$(orig) + T('. (Adding ' + p + '% back does not work.)', '. (Volver a sumar el ' + p + '% no funciona.)')]; }
    else if (t === 1) { var p2 = pick([10, 15, 20, 25]), sal = 100 * rnd(15, 40), parte = sal * p2 / 100;
      texto = T('<strong>' + p2 + '%</strong> of Ana’s monthly salary is <strong>' + $$(parte) + '</strong>. What is her full monthly salary?', 'El <strong>' + p2 + '%</strong> del salario mensual de Ana es <strong>' + $$(parte) + '</strong>. ¿Cuál es su salario mensual completo?');
      r = $$(sal); dis = [$$(parte * p2 / 100), $$(parte * (1 + p2 / 100)), $$(sal / 10)]; ex = [$$(parte) + ' ÷ ' + num(p2 / 100) + ' = ' + $$(sal) + '.']; }
    else { var P = 1000 * rnd(1, 5), tr = pick([2, 3, 4, 5]), an = rnd(2, 4), I = P * tr / 100 * an;
      texto = T('Carlos deposited <strong>' + $$(P) + '</strong> in an account at <strong>' + tr + '%</strong> simple interest per year. How much interest does he earn in <strong>' + an + ' years</strong>?', 'Carlos depositó <strong>' + $$(P) + '</strong> en una cuenta al <strong>' + tr + '%</strong> de interés simple anual. ¿Cuánto interés gana en <strong>' + an + ' años</strong>?');
      r = $$(I); dis = [$$(P * tr / 100), $$(P + I), $$(P * tr * an)]; ex = ['I = P × r × t = ' + $$(P) + ' × ' + num(tr / 100) + ' × ' + an + ' = ' + $$(I) + '.']; }
    return S.armar('orig', texto, '', r, dis, ex);
  }

  /* 5 · Inverse proportion */
  function genInversa() {
    var t = rnd(0, 1), texto, r, dis, ex;
    if (t === 0) { var w1 = pick([2, 3, 4, 6]), d1 = pick([6, 8, 12, 18, 24]), tot = w1 * d1, opc = [2, 3, 4, 6, 8, 12].filter(function (w) { return w !== w1 && tot % w === 0; }); var w2 = pick(opc), d2 = tot / w2;
      texto = T('<strong>' + w1 + ' workers</strong> paint a house in <strong>' + d1 + ' days</strong>. How many days would <strong>' + w2 + ' workers</strong> take, working at the same pace?', '<strong>' + w1 + ' trabajadores</strong> pintan una casa en <strong>' + d1 + ' días</strong>. ¿Cuántos días tardarían <strong>' + w2 + ' trabajadores</strong> al mismo ritmo?');
      r = num(d2) + T(' days', ' días'); dis = [num(d1 * w2 / w1, 1) + T(' days', ' días'), num(d1 + w2 - w1) + T(' days', ' días'), num(tot) + T(' days', ' días')];
      ex = [T('More workers, fewer days: it is an inverse proportion.', 'Más trabajadores, menos días: es una proporción inversa.'), T('Total work: ', 'Trabajo total: ') + w1 + ' × ' + d1 + ' = ' + tot + '; ' + tot + ' ÷ ' + w2 + ' = ' + num(d2) + '.']; }
    else { var v1 = pick([40, 50, 60]), h1 = pick([3, 4, 6]), dist = v1 * h1, v2s = [30, 40, 45, 50, 60, 75, 80].filter(function (v) { return v !== v1 && dist % v === 0; }); if (!v2s.length) return genInversa(); var v2 = pick(v2s), h2 = dist / v2;
      texto = T('At <strong>' + v1 + ' miles per hour</strong> a trip takes <strong>' + h1 + ' hours</strong>. How long does it take at <strong>' + v2 + ' miles per hour</strong>?', 'A <strong>' + v1 + ' millas por hora</strong> un viaje dura <strong>' + h1 + ' horas</strong>. ¿Cuánto dura a <strong>' + v2 + ' millas por hora</strong>?');
      r = num(h2) + T(' hours', ' horas'); dis = [num(h1 * v2 / v1, 1) + T(' hours', ' horas'), num(h1 + 1) + T(' hours', ' horas'), num(dist) + T(' hours', ' horas')];
      ex = [T('Faster means less time: inverse proportion. Distance: ', 'Más rápido es menos tiempo: proporción inversa. Distancia: ') + v1 + ' × ' + h1 + ' = ' + dist + T(' miles.', ' millas.'), dist + ' ÷ ' + v2 + ' = ' + num(h2) + T(' hours.', ' horas.')]; }
    return S.armar('inv', texto, '', r, dis, ex);
  }

  S.iniciar({
    todo: T('All five categories', 'Las cinco categorías'),
    orden: ['unit', 'dir', 'porc', 'orig', 'inv'],
    cats: {
      unit: { id: T('unit-rates', 'tasas'), nombre: T('Unit rates', 'Tasas unitarias'), desc: T('Price per item, speed, better buy', 'Precio por unidad, velocidad, mejor compra'), color: '#1565c0', gen: genUnitaria, tiempo: 60,
        consejo: T('A unit rate is “how much for 1”: divide the total by the number of units.', 'Una tasa unitaria es «cuánto por 1»: divida el total entre el número de unidades.'), lec: lec('4-1'), inter: pra('4-1') },
      dir: { id: T('rule-of-three', 'regla-de-tres'), nombre: T('Rule of three', 'Regla de tres'), desc: T('Recipes, maps, and trips', 'Recetas, mapas y viajes'), color: '#6a1b9a', gen: genDirecta, tiempo: 60,
        consejo: T('Set up two equal ratios with the same units in the same place, and cross-multiply.', 'Plantee dos razones iguales con las mismas unidades en el mismo lugar y multiplique en cruz.'), lec: lec('4-2'), inter: pra('4-2') },
      porc: { id: T('percent', 'porcentaje'), nombre: T('Percent in context', 'Porcentaje en contexto'), desc: T('Scores, sales tax, tips', 'Calificaciones, impuestos, propinas'), color: '#00695c', gen: genPorciento, tiempo: 60,
        consejo: T('Change the percent to a decimal and multiply. If they ask for the total, add the tax or tip to the price.', 'Pase el porcentaje a decimal y multiplique. Si piden el total, sume el impuesto o la propina al precio.'), lec: lec('5-3'), inter: pra('5-3') },
      orig: { id: T('original', 'original'), nombre: T('Original amount and interest', 'Cantidad original e interés'), desc: T('Price before the discount; I = Prt', 'Precio antes del descuento; I = Prt'), color: '#ad1457', gen: genOriginal, tiempo: 75,
        consejo: T('To go back to the original price, divide by the percent that is left (for 25% off, divide by 0.75).', 'Para volver al precio original, divida entre el porcentaje que queda (con 25% de descuento, divida entre 0.75).'), lec: lec('6-1'), inter: pra('6-1') },
      inv: { id: T('inverse', 'inversa'), nombre: T('Inverse proportion', 'Proporción inversa'), desc: T('More workers, fewer days', 'Más trabajadores, menos días'), color: '#5C3900', gen: genInversa, tiempo: 75,
        consejo: T('If one quantity goes up and the other goes down, multiply to find the total, then divide.', 'Si una cantidad sube y la otra baja, multiplique para hallar el total y después divida.'), lec: lec('4-3'), inter: pra('4-3') }
    }
  });
})();
