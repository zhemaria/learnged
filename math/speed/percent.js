/* LearnGED · Speed practice bank: percent (Level 2). Port of GEDparaHispanos math/fast_porcentaje. CC BY-NC-SA 4.0 */
(function () {
  'use strict';
  var S = SPD, T = S.T, rnd = S.rnd, pick = S.pick, num = S.num, $$ = S.dinero, pct = S.pct;
  function lec(n) { return T('lesson-' + n + '.html', 'leccion-' + n + '.html'); }
  function pra(n) { return T('practice-' + n + '.html', 'practica-' + n + '.html'); }
  var P = [5, 10, 15, 20, 25, 30, 40, 50, 60, 75, 80];

  /* 1 · Find the part */
  function genParte() {
    var p = pick(P), b = 20 * rnd(2, 25), r = p * b / 100, t = rnd(0, 2), texto, ex;
    if (t === 0) texto = T('What is <strong>' + p + '%</strong> of <strong>' + num(b) + '</strong>?', '¿Cuánto es el <strong>' + p + '%</strong> de <strong>' + num(b) + '</strong>?');
    else if (t === 1) { b = 4 * rnd(5, 10); r = p * b / 100; if (r !== Math.round(r)) { p = 25; r = b / 4; }
      texto = T('There are <strong>' + b + '</strong> students in a class, and <strong>' + p + '%</strong> of them work at night. How many work at night?', 'En un salón hay <strong>' + b + '</strong> estudiantes, y el <strong>' + p + '%</strong> trabaja de noche. ¿Cuántos trabajan de noche?'); }
    else { b = 10 * rnd(4, 30); r = p * b / 100;
      texto = T('A jacket costs <strong>' + $$(b) + '</strong>. How much is ' + S.un(p) + '<strong>' + p + '%</strong> discount?', 'Una chaqueta cuesta <strong>' + $$(b) + '</strong>. ¿De cuánto es un descuento del <strong>' + p + '%</strong>?'); }
    var din = t === 2, f = function (x) { return din ? $$(x) : num(x); };
    ex = [T('Part = percent × whole. Write the percent as a decimal: ', 'Parte = porcentaje × total. El porcentaje se escribe como decimal: ') + p + '% = ' + num(p / 100) + '.', num(p / 100) + ' × ' + num(b) + ' = ' + f(r) + '.'];
    return S.armar('parte', texto, '', f(r), [f(b * p / 10), f(b - r), f(b / p), f(r + b / 10)], ex);
  }

  /* 2 · Find the percent */
  function genPorcentaje() {
    var p = pick(P), b = 20 * rnd(2, 20), parte = p * b / 100, t = rnd(0, 2), texto;
    if (t === 0) texto = T('What <strong>percent</strong> of <strong>' + num(b) + '</strong> is <strong>' + num(parte) + '</strong>?', '¿Qué <strong>porcentaje</strong> de <strong>' + num(b) + '</strong> es <strong>' + num(parte) + '</strong>?');
    else if (t === 1) texto = T('Of a monthly income of <strong>' + $$(b * 10) + '</strong>, a family pays <strong>' + $$(parte * 10) + '</strong> for rent. What percent of the income is the rent?', 'De un ingreso mensual de <strong>' + $$(b * 10) + '</strong>, una familia paga <strong>' + $$(parte * 10) + '</strong> de renta. ¿Qué porcentaje del ingreso es la renta?');
    else texto = T('A store has sold <strong>' + num(parte) + '</strong> of its <strong>' + num(b) + '</strong> tickets. What percent has it sold?', 'Una tienda lleva vendidos <strong>' + num(parte) + '</strong> de sus <strong>' + num(b) + '</strong> boletos. ¿Qué porcentaje ha vendido?');
    var k = t === 1 ? 10 : 1;
    var ex = [T('Percent = part ÷ whole × 100.', 'Porcentaje = parte ÷ total × 100.'), num(parte * k) + ' ÷ ' + num(b * k) + ' = ' + num(p / 100) + ' → ' + p + '%.'];
    return S.armar('porc', texto, '', pct(p), [pct(100 - p), pct(Math.round(b / parte * 10) / 10), pct(p / 10), pct(p + 10)], ex);
  }

  /* 3 · Find the whole */
  function genTotal() {
    var p = pick([10, 20, 25, 40, 50, 75]), b = 20 * rnd(3, 30), parte = p * b / 100, t = rnd(0, 1), texto, din = t === 1;
    if (t === 0) texto = T('<strong>' + num(parte) + '</strong> is <strong>' + p + '%</strong> of what number?', '<strong>' + num(parte) + '</strong> es el <strong>' + p + '%</strong> de ¿qué número?');
    else texto = T('A store asks for ' + S.un(p) + '<strong>' + p + '%</strong> down payment on a sofa. Ana paid <strong>' + $$(parte) + '</strong>. What is the full price?', 'Una tienda pide un pago inicial del <strong>' + p + '%</strong> por un sofá. Ana pagó <strong>' + $$(parte) + '</strong>. ¿Cuál es el precio completo?');
    var f = function (x) { return din ? $$(x) : num(x); };
    var ex = [T('Whole = part ÷ percent (as a decimal).', 'Total = parte ÷ porcentaje (como decimal).'), num(parte) + ' ÷ ' + num(p / 100) + ' = ' + f(b) + '.'];
    return S.armar('total', texto, '', f(b), [f(parte * p / 100), f(parte + p), f(parte * 2), f(b / 2)], ex);
  }

  /* 4 · Increase and decrease */
  function genCambio() {
    var t = rnd(0, 2), texto, r, dis, ex;
    if (t === 0) { var b = 10 * rnd(4, 30), p = pick([10, 15, 20, 25, 30]), nuevo = b * (1 - p / 100);
      texto = T('An item costs <strong>' + $$(b) + '</strong> and is on sale at <strong>' + p + '% off</strong>. What is the sale price?', 'Un artículo de <strong>' + $$(b) + '</strong> está rebajado un <strong>' + p + '%</strong>. ¿Cuál es el precio de oferta?');
      r = $$(nuevo); dis = [$$(b * p / 100), $$(b * (1 + p / 100)), $$(b - p)];
      ex = [T('Discount: ', 'Descuento: ') + num(p / 100) + ' × ' + $$(b) + ' = ' + $$(b * p / 100) + '.', $$(b) + ' − ' + $$(b * p / 100) + ' = ' + $$(nuevo) + T('. Faster: ', '. Más rápido: ') + num(1 - p / 100) + ' × ' + $$(b) + '.']; }
    else if (t === 1) { var v = 100 * rnd(6, 15), p2 = pick([5, 10, 20, 25]), n2 = v * (1 + p2 / 100);
      texto = T('The rent went up from <strong>' + $$(v) + '</strong> to <strong>' + $$(n2) + '</strong>. What was the percent increase?', 'La renta subió de <strong>' + $$(v) + '</strong> a <strong>' + $$(n2) + '</strong>. ¿Cuál fue el porcentaje de aumento?');
      r = pct(p2); dis = [pct(S.redondea((n2 - v) / n2 * 100, 1)), pct(p2 * 2), pct(100 + p2)];
      ex = [T('Change: ', 'Cambio: ') + $$(n2) + ' − ' + $$(v) + ' = ' + $$(n2 - v) + '.', T('Percent change = change ÷ original: ', 'Porcentaje de cambio = cambio ÷ original: ') + $$(n2 - v) + ' ÷ ' + $$(v) + ' = ' + num(p2 / 100) + ' → ' + p2 + '%.']; }
    else { var v3 = 50 * rnd(4, 20), p3 = pick([10, 20, 25, 40]), n3 = v3 * (1 - p3 / 100);
      texto = T('The price of a phone went down from <strong>' + $$(v3) + '</strong> to <strong>' + $$(n3) + '</strong>. By what percent did it go down?', 'El precio de un teléfono bajó de <strong>' + $$(v3) + '</strong> a <strong>' + $$(n3) + '</strong>. ¿Qué porcentaje bajó?');
      r = pct(p3); dis = [pct(S.redondea((v3 - n3) / n3 * 100, 1)), pct(100 - p3), pct(p3 / 2)];
      ex = [T('Decrease: ', 'Disminución: ') + $$(v3) + ' − ' + $$(n3) + ' = ' + $$(v3 - n3) + '.', T('Divide by the original price: ', 'Se divide entre el precio original: ') + $$(v3 - n3) + ' ÷ ' + $$(v3) + ' = ' + num(p3 / 100) + ' → ' + p3 + '%.']; }
    return S.armar('cambio', texto, '', r, dis, ex);
  }

  /* 5 · Applications: tip, sales tax, simple interest, commission */
  function genAplic() {
    var t = rnd(0, 3), texto, r, dis, ex;
    if (t === 0) { var c = 4 * rnd(8, 25), p = pick([15, 18, 20]), pr = c * p / 100;
      texto = T('A restaurant bill is <strong>' + $$(c) + '</strong>. How much is ' + S.un(p) + '<strong>' + p + '%</strong> tip?', 'La cuenta de un restaurante es de <strong>' + $$(c) + '</strong>. ¿De cuánto es una propina del <strong>' + p + '%</strong>?');
      r = $$(pr, 2); dis = [$$(c + pr, 2), $$(c * p / 10, 2), $$(pr + 1, 2)]; ex = [num(p / 100) + ' × ' + $$(c) + ' = ' + $$(pr, 2) + '.']; }
    else if (t === 1) { var base = 20 * rnd(3, 30), tasa = pick([6, 8, 10]), imp = base * tasa / 100;
      texto = T('A purchase of <strong>' + $$(base) + '</strong> has ' + S.un(tasa) + '<strong>' + tasa + '%</strong> sales tax. What is the total to pay?', 'Una compra de <strong>' + $$(base) + '</strong> tiene un impuesto de ventas del <strong>' + tasa + '%</strong>. ¿Cuál es el total a pagar?');
      r = $$(base + imp, 2); dis = [$$(imp, 2), $$(base - imp, 2), $$(base + tasa, 2)]; ex = [T('Tax: ', 'Impuesto: ') + num(tasa / 100) + ' × ' + $$(base) + ' = ' + $$(imp, 2) + '.', T('Total: ', 'Total: ') + $$(base) + ' + ' + $$(imp, 2) + ' = ' + $$(base + imp, 2) + '.']; }
    else if (t === 2) { var Pp = 500 * rnd(2, 10), tr = pick([2, 3, 4, 5]), an = rnd(2, 5), I = Pp * tr / 100 * an;
      texto = T('<strong>' + $$(Pp) + '</strong> is deposited at <strong>' + tr + '%</strong> simple interest per year. How much interest does it earn in <strong>' + an + ' years</strong>?', 'Se depositan <strong>' + $$(Pp) + '</strong> al <strong>' + tr + '%</strong> de interés simple anual. ¿Cuánto interés ganan en <strong>' + an + ' años</strong>?');
      r = $$(I); dis = [$$(Pp * tr / 100), $$(Pp + I), $$(Pp * tr * an)]; ex = ['I = P × r × t = ' + $$(Pp) + ' × ' + num(tr / 100) + ' × ' + an + ' = ' + $$(I) + '.']; }
    else { var v = 1000 * rnd(2, 12), com = pick([3, 4, 5, 6]), g = v * com / 100;
      texto = T('A salesperson earns ' + S.un(com) + '<strong>' + com + '%</strong> commission. This week she sold <strong>' + $$(v) + '</strong>. How much commission did she earn?', 'Una vendedora gana una comisión del <strong>' + com + '%</strong>. Esta semana vendió <strong>' + $$(v) + '</strong>. ¿Cuánto ganó de comisión?');
      r = $$(g); dis = [$$(g * 10), $$(v - g), $$(g / 10)]; ex = [num(com / 100) + ' × ' + $$(v) + ' = ' + $$(g) + '.']; }
    return S.armar('aplic', texto, '', r, dis, ex);
  }

  S.iniciar({
    todo: T('All five categories', 'Las cinco categorías'),
    orden: ['parte', 'porc', 'total', 'cambio', 'aplic'],
    cats: {
      parte: { id: T('part', 'parte'), nombre: T('Find the part', 'Hallar la parte'), desc: T('What is p% of a number', 'Cuánto es el p% de un número'), color: '#1565c0', gen: genParte, tiempo: 50,
        consejo: T('Part = percent × whole. Change the percent to a decimal first: 15% = 0.15.', 'Parte = porcentaje × total. Primero pase el porcentaje a decimal: 15% = 0.15.'), lec: lec('5-1'), inter: pra('5-1') },
      porc: { id: T('percent', 'porcentaje'), nombre: T('Find the percent', 'Hallar el porcentaje'), desc: T('What percent one number is of another', 'Qué porcentaje es un número de otro'), color: '#6a1b9a', gen: genPorcentaje, tiempo: 55,
        consejo: T('Percent = part ÷ whole × 100. The whole is the number after “of.”', 'Porcentaje = parte ÷ total × 100. El total es el número que sigue a «de».'), lec: lec('5-1'), inter: pra('5-1') },
      total: { id: T('whole', 'total'), nombre: T('Find the whole', 'Hallar el total'), desc: T('A number from its part and percent', 'Un número a partir de su parte y su porcentaje'), color: '#00695c', gen: genTotal, tiempo: 55,
        consejo: T('Whole = part ÷ percent. The answer must be greater than the part.', 'Total = parte ÷ porcentaje. La respuesta debe ser mayor que la parte.'), lec: lec('5-1'), inter: pra('5-1') },
      cambio: { id: T('change', 'cambio'), nombre: T('Increase and discount', 'Aumento y descuento'), desc: T('Sale prices and percent change', 'Precios rebajados y porcentaje de cambio'), color: '#ad1457', gen: genCambio, tiempo: 60,
        consejo: T('Percent change = (new − original) ÷ original. Always divide by the original amount.', 'Porcentaje de cambio = (nuevo − original) ÷ original. Divida siempre entre la cantidad original.'), lec: lec('5-2'), inter: pra('5-2') },
      aplic: { id: T('applications', 'aplicaciones'), nombre: T('Applications', 'Aplicaciones'), desc: T('Tip, sales tax, simple interest, commission', 'Propina, impuesto, interés simple, comisión'), color: '#5C3900', gen: genAplic, tiempo: 60,
        consejo: T('Read whether the question asks for the amount of the tip or tax, or for the total to pay.', 'Lea si la pregunta pide la cantidad de la propina o del impuesto, o el total a pagar.'), lec: lec('5-3'), inter: pra('5-3') }
    }
  });
})();
