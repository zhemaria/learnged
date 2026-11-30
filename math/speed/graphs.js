/* LearnGED · Speed practice bank: statistical graphs (Level 3). Port of GEDparaHispanos math/fast_graph. CC BY-NC-SA 4.0 */
(function () {
  'use strict';
  var S = SPD, T = S.T, rnd = S.rnd, pick = S.pick, num = S.num, $$ = S.dinero, pct = S.pct, mezclar = S.mezclar;
  function lec(n, niv) { return (niv ? '../' + T('level-', 'nivel-') + niv + '/' : '') + T('lesson-' + n + '.html', 'leccion-' + n + '.html'); }
  function pra(n, niv) { return (niv ? '../' + T('level-', 'nivel-') + niv + '/' : '') + T('practice-' + n + '.html', 'practica-' + n + '.html'); }
  var MESES = T('Jan Feb Mar Apr May Jun', 'Ene Feb Mar Abr May Jun').split(' ');
  var COL = ['#1565c0', '#00897b', '#f9a825', '#ad1457', '#6a1b9a', '#5C3900'];
  function caja(c, w, h, titulo) { return '<svg viewBox="0 0 ' + w + ' ' + h + '" width="' + w + '" height="' + h + '" role="img" aria-label="' + titulo + '"><g font-family="Segoe UI,Arial" font-size="13" fill="#1f2933">' + c + '</g></svg>'; }
  /* axes with grid; returns the y position function */
  function ejes(max, paso, w, h, x0, y0) {
    var s = '', py = function (v) { return y0 - v / max * (y0 - 20); };
    for (var v = 0; v <= max; v += paso) s += '<line x1="' + x0 + '" y1="' + py(v) + '" x2="' + (w - 10) + '" y2="' + py(v) + '" stroke="#d5dde3"/><text x="' + (x0 - 6) + '" y="' + (py(v) + 4) + '" text-anchor="end">' + num(v) + '</text>';
    s += '<line x1="' + x0 + '" y1="20" x2="' + x0 + '" y2="' + y0 + '" stroke="#1f2933"/><line x1="' + x0 + '" y1="' + y0 + '" x2="' + (w - 10) + '" y2="' + y0 + '" stroke="#1f2933"/>';
    return { s: s, py: py };
  }
  function barras(et, val, max, paso, titulo, colores) {
    var w = 380, h = 220, x0 = 46, y0 = 180, e = ejes(max, paso, w, h, x0, y0), s = e.s, an = (w - x0 - 20) / et.length;
    et.forEach(function (l, i) { var x = x0 + 8 + i * an, y = e.py(val[i]); s += '<rect x="' + x + '" y="' + y + '" width="' + (an - 16) + '" height="' + (y0 - y) + '" fill="' + (colores ? colores[i] : '#1565c0') + '"/><text x="' + (x + (an - 16) / 2) + '" y="' + (y0 + 18) + '" text-anchor="middle">' + l + '</text>'; });
    return caja(s, w, h, titulo);
  }
  function lineas(et, series, max, paso, titulo, nombres) {
    var w = 380, h = 230, x0 = 46, y0 = 180, e = ejes(max, paso, w, h, x0, y0), s = e.s, an = (w - x0 - 40) / (et.length - 1);
    et.forEach(function (l, i) { s += '<text x="' + (x0 + 14 + i * an) + '" y="' + (y0 + 18) + '" text-anchor="middle">' + l + '</text>'; });
    series.forEach(function (val, k) {
      var pts = val.map(function (v, i) { return (x0 + 14 + i * an) + ',' + e.py(v); }).join(' ');
      s += '<polyline points="' + pts + '" fill="none" stroke="' + COL[k * 3] + '" stroke-width="3"' + (k ? ' stroke-dasharray="7 4"' : '') + '/>';
      val.forEach(function (v, i) { s += '<circle cx="' + (x0 + 14 + i * an) + '" cy="' + e.py(v) + '" r="4" fill="' + COL[k * 3] + '"/>'; });
      if (nombres) s += '<line x1="' + (x0 + 10 + k * 130) + '" y1="214" x2="' + (x0 + 36 + k * 130) + '" y2="214" stroke="' + COL[k * 3] + '" stroke-width="3"' + (k ? ' stroke-dasharray="7 4"' : '') + '/><text x="' + (x0 + 42 + k * 130) + '" y="218">' + nombres[k] + '</text>';
    });
    return caja(s, w, h, titulo);
  }
  function circular(et, p, titulo) {
    var s = '', a0 = -Math.PI / 2, cx = 110, cy = 110, r = 90;
    p.forEach(function (v, i) {
      var a1 = a0 + v / 100 * 2 * Math.PI, gr = a1 - a0 > Math.PI ? 1 : 0;
      s += '<path d="M' + cx + ' ' + cy + ' L' + (cx + r * Math.cos(a0)) + ' ' + (cy + r * Math.sin(a0)) + ' A' + r + ' ' + r + ' 0 ' + gr + ' 1 ' + (cx + r * Math.cos(a1)) + ' ' + (cy + r * Math.sin(a1)) + ' Z" fill="' + COL[i] + '" stroke="#fff" stroke-width="2"/>';
      s += '<rect x="220" y="' + (30 + i * 26) + '" width="16" height="16" fill="' + COL[i] + '"/><text x="242" y="' + (43 + i * 26) + '">' + et[i] + ': ' + v + '%</text>';
      a0 = a1;
    });
    return caja(s, 380, 220, titulo);
  }
  function hist(et, val, max, paso, titulo) {
    var w = 380, h = 220, x0 = 46, y0 = 180, e = ejes(max, paso, w, h, x0, y0), s = e.s, an = (w - x0 - 20) / et.length;
    et.forEach(function (l, i) { var x = x0 + i * an, y = e.py(val[i]); s += '<rect x="' + x + '" y="' + y + '" width="' + an + '" height="' + (y0 - y) + '" fill="#00897b" stroke="#fff" stroke-width="2"/><text x="' + (x + an / 2) + '" y="' + (y0 + 18) + '" text-anchor="middle" font-size="12">' + l + '</text>'; });
    return caja(s, w, h, titulo);
  }

  /* 1 · Bar graphs */
  function genBarras() {
    var suc = T(['North', 'South', 'East', 'West', 'Center'], ['Norte', 'Sur', 'Este', 'Oeste', 'Centro']), val = suc.map(function () { return 10 * rnd(3, 18); });
    var fig = barras(suc, val, 200, 40, T('Units sold by store', 'Unidades vendidas por sucursal')), t = rnd(0, 2), i = rnd(0, 4), j; do { j = rnd(0, 4); } while (j === i || val[j] === val[i]);
    if (t === 0) { var dif = Math.abs(val[i] - val[j]), may = val[i] > val[j] ? i : j, men = may === i ? j : i;
      return S.armar('barras', T('How many <strong>more</strong> units did the ' + suc[may] + ' store sell than the ' + suc[men] + ' store?', '¿Cuántas unidades <strong>más</strong> vendió la sucursal ' + suc[may] + ' que la ' + suc[men] + '?'), '', num(dif),
        [num(val[may] + val[men]), num(val[may]), num(dif + 10)], [T('Read each bar: ', 'Se lee cada barra: ') + suc[may] + ' = ' + val[may] + ', ' + suc[men] + ' = ' + val[men] + '.', val[may] + ' − ' + val[men] + ' = ' + dif + '.'], { fig: fig }); }
    if (t === 1) { var tot = val.reduce(function (a, b) { return a + b; }, 0);
      return S.armar('barras', T('How many units did the five stores sell <strong>in total</strong>?', '¿Cuántas unidades vendieron las cinco sucursales <strong>en total</strong>?'), '', num(tot),
        [num(tot - val[0]), num(tot + 20), num(Math.max.apply(null, val) * 5)], [val.join(' + ') + ' = ' + tot + '.'], { fig: fig }); }
    var prom = val.reduce(function (a, b) { return a + b; }, 0) / 5;
    return S.armar('barras', T('What is the <strong>mean</strong> number of units sold per store?', '¿Cuál es el <strong>promedio</strong> de unidades vendidas por sucursal?'), '', num(prom),
      [num(S.redondea(prom + 10, 1)), num((Math.max.apply(null, val) + Math.min.apply(null, val)) / 2) === num(prom) ? num(prom - 6) : num((Math.max.apply(null, val) + Math.min.apply(null, val)) / 2), num(val.reduce(function (a, b) { return a + b; }, 0))],
      [T('Sum: ', 'Suma: ') + val.reduce(function (a, b) { return a + b; }, 0) + '; ÷ 5 = ' + num(prom) + '.'], { fig: fig });
  }

  /* 2 · Line graphs */
  function genLineas() {
    var v = [rnd(2, 6) * 10]; for (var k = 1; k < 6; k++) v.push(Math.max(10, Math.min(150, v[k - 1] + 10 * rnd(-2, 4))));
    var t = rnd(0, 2), fig = lineas(MESES, [v], 160, 40, T('Monthly sales (in thousands of dollars)', 'Ventas mensuales (en miles de dólares)'));
    if (t === 0) { var difs = v.slice(1).map(function (x, i) { return x - v[i]; }), mx = Math.max.apply(null, difs), idx = difs.indexOf(mx);
      if (difs.filter(function (d) { return d === mx; }).length > 1 || mx <= 0) return genLineas();
      var par = function (i) { return MESES[i] + T(' to ', ' a ') + MESES[i + 1]; };
      return S.armar('lineas', T('Between which two consecutive months was the <strong>greatest increase</strong>?', '¿Entre qué dos meses consecutivos hubo el <strong>mayor aumento</strong>?'), '', par(idx),
        [0, 1, 2, 3, 4].filter(function (i) { return i !== idx; }).map(par), [T('The steepest rising segment is the greatest increase: ', 'El tramo que sube con más inclinación es el mayor aumento: ') + par(idx) + ' (+' + mx + ').'], { fig: fig }); }
    if (t === 1) { if (v[3] === v[0]) return genLineas(); var pc = (v[3] - v[0]) / v[0] * 100; if (Math.abs(pc - Math.round(pc)) > 1e-9) return genLineas();
      return S.armar('lineas', T('What was the <strong>percent change</strong> in sales from ' + MESES[0] + ' to ' + MESES[3] + '?', '¿Cuál fue el <strong>porcentaje de cambio</strong> de las ventas de ' + MESES[0] + ' a ' + MESES[3] + '?'), '', (pc > 0 ? '+' : '') + pct(pc),
        [(pc > 0 ? '+' : '') + pct(v[3] - v[0]), (pc > 0 ? '+' : '') + pct(S.redondea((v[3] - v[0]) / v[3] * 100, 1)), (pc > 0 ? '+' : '') + pct(S.redondea(pc / 2, 1))],
        [T('Change: ', 'Cambio: ') + v[3] + ' − ' + v[0] + ' = ' + (v[3] - v[0]) + '.', (v[3] - v[0]) + ' ÷ ' + v[0] + ' = ' + num(pc / 100) + ' → ' + pct(pc) + '.'], { fig: fig }); }
    var w = [rnd(2, 5) * 10], paso = 10 * rnd(1, 2); for (var k2 = 1; k2 < 6; k2++) w.push(w[0] + paso * k2);
    var fig2 = lineas(T('W1 W2 W3 W4 W5 W6', 'S1 S2 S3 S4 S5 S6').split(' '), [w], Math.ceil((w[5] + 20) / 40) * 40, 40, T('Weekly sign-ups', 'Inscripciones por semana'));
    return S.armar('lineas', T('The trend continues the same way. How many sign-ups are expected in <strong>week 8</strong>?', 'La tendencia continúa igual. ¿Cuántas inscripciones se esperan en la <strong>semana 8</strong>?'), '', String(w[0] + paso * 7),
      [String(w[5] + paso), String(w[0] * 8), String(w[0] + paso * 8)], [T('It goes up ', 'Sube ') + paso + T(' each week. Week 6: ', ' cada semana. Semana 6: ') + w[5] + '.', w[5] + ' + 2 × ' + paso + ' = ' + (w[0] + paso * 7) + '.'], { fig: fig2 });
  }

  /* 3 · Circle graphs */
  function genCircular() {
    var et = T(['Rent', 'Food', 'Transportation', 'Utilities', 'Savings'], ['Renta', 'Comida', 'Transporte', 'Servicios', 'Ahorro']), p;
    do { p = [rnd(6, 9) * 5, rnd(3, 5) * 5, rnd(2, 3) * 5, rnd(1, 3) * 5]; p.push(100 - p[0] - p[1] - p[2] - p[3]); } while (p[4] < 5 || new Set(p).size < 5);
    var fig = circular(et, p, T('Family budget', 'Presupuesto familiar')), ing = 500 * rnd(5, 10), t = rnd(0, 1), i = rnd(0, 4);
    if (t === 0) return S.armar('circ', T('The family’s monthly income is <strong>' + $$(ing) + '</strong>. How much do they spend on <strong>' + et[i].toLowerCase() + '</strong>?', 'El ingreso mensual de la familia es de <strong>' + $$(ing) + '</strong>. ¿Cuánto gasta en <strong>' + et[i].toLowerCase() + '</strong>?'), '', $$(ing * p[i] / 100),
      [$$(ing * p[(i + 1) % 5] / 100), $$(p[i] * 10), $$(ing - ing * p[i] / 100)], [p[i] + '% ' + T('of', 'de') + ' ' + $$(ing) + ' = ' + num(p[i] / 100) + ' × ' + $$(ing) + ' = ' + $$(ing * p[i] / 100) + '.'], { fig: fig });
    var j; do { j = rnd(0, 4); } while (j === i);
    return S.armar('circ', T('What percent of the budget do <strong>' + et[i].toLowerCase() + '</strong> and <strong>' + et[j].toLowerCase() + '</strong> take together?', '¿Qué porcentaje del presupuesto suman <strong>' + et[i].toLowerCase() + '</strong> y <strong>' + et[j].toLowerCase() + '</strong>?'), '', pct(p[i] + p[j]),
      [pct(Math.abs(p[i] - p[j])), pct(100 - p[i] - p[j]), pct(p[i] + p[j] + 5)], [p[i] + '% + ' + p[j] + '% = ' + (p[i] + p[j]) + '%.'], { fig: fig });
  }

  /* 4 · Histograms */
  function genHist() {
    var et = ['50–59', '60–69', '70–79', '80–89', '90–99'], v;
    do { v = [rnd(2, 6), rnd(5, 10), rnd(8, 15), rnd(6, 12), rnd(2, 6)]; } while (new Set(v).size < 4);
    var tot = v.reduce(function (a, b) { return a + b; }, 0), fig = hist(et, v, 16, 4, T('Test scores', 'Calificaciones del examen')), t = rnd(0, 2);
    if (t === 0) return S.armar('hist', T('The histogram shows the scores of ' + tot + ' students. How many students scored <strong>80 or more</strong>?', 'El histograma muestra las calificaciones de ' + tot + ' estudiantes. ¿Cuántos sacaron <strong>80 o más</strong>?'), '', String(v[3] + v[4]),
      [String(v[3]), String(v[2] + v[3] + v[4]), String(tot - v[3] - v[4])], [T('Add the bars for 80–89 and 90–99: ', 'Se suman las barras de 80–89 y 90–99: ') + v[3] + ' + ' + v[4] + ' = ' + (v[3] + v[4]) + '.'], { fig: fig });
    if (t === 1) { var k = v.indexOf(Math.max.apply(null, v)); if (v.filter(function (x) { return x === v[k]; }).length > 1) return genHist();
      return S.armar('hist', T('In which interval are the <strong>most</strong> students?', '¿En qué intervalo hay <strong>más</strong> estudiantes?'), '', et[k], et.filter(function (x, i) { return i !== k; }),
        [T('The tallest bar is ', 'La barra más alta es ') + et[k] + ', ' + T('with ', 'con ') + v[k] + '.'], { fig: fig }); }
    var b = v[0] + v[1], pc = S.redondea(b / tot * 100, 0);
    return S.armar('hist', T('About what percent of the ' + tot + ' students scored <strong>below 70</strong>?', '¿Aproximadamente qué porcentaje de los ' + tot + ' estudiantes sacó <strong>menos de 70</strong>?'), '', pct(pc),
      [pct(b), pct(S.redondea(v[1] / tot * 100, 0)), pct(100 - pc)], [T('Below 70: ', 'Menos de 70: ') + v[0] + ' + ' + v[1] + ' = ' + b + '.', b + ' ÷ ' + tot + ' ≈ ' + num(b / tot, 2) + ' → ' + T('about ', 'cerca de ') + pc + '%.'], { fig: fig });
  }

  /* 5 · Conclusions and choosing a graph */
  function genInfer() {
    if (Math.random() < 0.5) {
      var casos = [
        [T('how a city’s population changed over 10 years', 'cómo cambió la población de una ciudad en 10 años'), T('A line graph', 'Una gráfica de líneas')],
        [T('what part of a budget goes to each expense', 'qué parte de un presupuesto va a cada gasto'), T('A circle graph', 'Una gráfica circular')],
        [T('the number of students in each of five classes', 'el número de estudiantes de cada una de cinco clases'), T('A bar graph', 'Una gráfica de barras')],
        [T('how many workers fall in each range of commute times', 'cuántos trabajadores hay en cada rango de tiempo de traslado'), T('A histogram', 'Un histograma')]];
      var c = pick(casos), todos = casos.map(function (x) { return x[1]; });
      return S.armar('infer', T('Which type of graph is <strong>most appropriate</strong> to show ' + c[0] + '?', '¿Qué tipo de gráfica es <strong>más apropiada</strong> para mostrar ' + c[0] + '?'), '', c[1], todos.filter(function (x) { return x !== c[1]; }),
        [T('Lines show change over time; circles show parts of a whole; bars compare categories; histograms show how many values fall in each interval.', 'Las líneas muestran cambios en el tiempo; las circulares, partes de un todo; las barras comparan categorías; los histogramas, cuántos datos caen en cada intervalo.')]);
    }
    var a = [], b = []; for (var i = 0; i < 6; i++) { a.push(10 * rnd(4, 9)); b.push(10 * rnd(2, 6)); }
    var nom = T(['Center', 'North'], ['Centro', 'Norte']), fig = lineas(MESES, [a, b], 100, 20, T('Clients per month', 'Clientes por mes'), nom);
    var mas = a.filter(function (x, i) { return x > b[i]; }).length, ok = T('The ' + nom[0] + ' branch had more clients than the ' + nom[1] + ' branch in ' + mas + ' of the 6 months.', 'La sucursal ' + nom[0] + ' tuvo más clientes que la ' + nom[1] + ' en ' + mas + ' de los 6 meses.');
    return S.armar('infer', T('Which statement is <strong>supported</strong> by the graph?', '¿Qué afirmación está <strong>respaldada</strong> por la gráfica?'), '', ok,
      [T('The ' + nom[0] + ' branch had more clients than the ' + nom[1] + ' branch in ' + ((mas + 2) % 7) + ' of the 6 months.', 'La sucursal ' + nom[0] + ' tuvo más clientes que la ' + nom[1] + ' en ' + ((mas + 2) % 7) + ' de los 6 meses.'),
       T('The ' + nom[1] + ' branch will have more clients next year.', 'La sucursal ' + nom[1] + ' tendrá más clientes el próximo año.'),
       T('The ' + nom[0] + ' branch earned more money every month.', 'La sucursal ' + nom[0] + ' ganó más dinero todos los meses.')],
      [T('Compare the two lines month by month: the solid line is above in ', 'Se comparan las dos líneas mes por mes: la continua está arriba en ') + mas + T(' months.', ' meses.'), T('The graph does not show the future or money: those statements cannot be concluded.', 'La gráfica no muestra el futuro ni el dinero: esas afirmaciones no se pueden concluir.')], { fig: fig });
  }

  S.iniciar({
    todo: T('All five categories', 'Las cinco categorías'),
    orden: ['barras', 'lineas', 'circ', 'hist', 'infer'],
    cats: {
      barras: { id: T('bar', 'barras'), nombre: T('Bar graphs', 'Gráficas de barras'), desc: T('Compare, add, and average', 'Comparar, sumar y promediar'), color: '#1565c0', gen: genBarras, tiempo: 60,
        consejo: T('Read the scale on the vertical axis carefully before reading each bar.', 'Lea con cuidado la escala del eje vertical antes de leer cada barra.'), lec: lec('8-2', 1), inter: pra('8-2', 1) },
      lineas: { id: T('line', 'lineas'), nombre: T('Line graphs', 'Gráficas de líneas'), desc: T('Change over time and trends', 'Cambios en el tiempo y tendencias'), color: '#00695c', gen: genLineas, tiempo: 65,
        consejo: T('The steeper the segment, the greater the change. For percent change, divide by the starting value.', 'Cuanto más inclinado el tramo, mayor el cambio. Para el porcentaje de cambio, divida entre el valor inicial.'), lec: lec('8-2', 1), inter: pra('8-2', 1) },
      circ: { id: T('circle', 'circular'), nombre: T('Circle graphs', 'Gráficas circulares'), desc: T('Parts of a whole', 'Partes de un todo'), color: '#ad1457', gen: genCircular, tiempo: 60,
        consejo: T('The sectors add up to 100%. To find an amount, multiply the total by the percent of the sector.', 'Los sectores suman 100%. Para hallar una cantidad, multiplique el total por el porcentaje del sector.'), lec: lec('8-2', 2), inter: pra('8-2', 2) },
      hist: { id: T('histogram', 'histograma'), nombre: T('Histograms', 'Histogramas'), desc: T('Data grouped in intervals', 'Datos agrupados en intervalos'), color: '#6a1b9a', gen: genHist, tiempo: 60,
        consejo: T('Each bar counts the values in an interval. “80 or more” means adding several bars.', 'Cada barra cuenta los datos de un intervalo. «80 o más» significa sumar varias barras.'), lec: lec('7-3'), inter: pra('7-3') },
      infer: { id: T('conclusions', 'conclusiones'), nombre: T('Conclusions', 'Conclusiones'), desc: T('What the graph supports; which graph to use', 'Qué respalda la gráfica; qué gráfica usar'), color: '#5C3900', gen: genInfer, tiempo: 75,
        consejo: T('A conclusion is supported only if you can see it in the data. Predictions and causes need more information.', 'Una conclusión está respaldada solo si se ve en los datos. Predicciones y causas necesitan más información.'), lec: lec('7-3'), inter: pra('7-3') }
    }
  });
})();
