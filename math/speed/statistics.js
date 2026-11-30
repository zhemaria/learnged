/* LearnGED · Speed practice bank: statistics (Level 2). Port of GEDparaHispanos math/fast_estadistica. CC BY-NC-SA 4.0 */
(function () {
  'use strict';
  var S = SPD, T = S.T, rnd = S.rnd, pick = S.pick, num = S.num, $$ = S.dinero, mezclar = S.mezclar;
  function lec(n) { return T('lesson-' + n + '.html', 'leccion-' + n + '.html'); }
  function pra(n) { return T('practice-' + n + '.html', 'practica-' + n + '.html'); }
  function suma(a) { return a.reduce(function (s, x) { return s + x; }, 0); }
  function orden(a) { return a.slice().sort(function (x, y) { return x - y; }); }
  function mediana(a) { var o = orden(a), n = o.length; return n % 2 ? o[(n - 1) / 2] : (o[n / 2 - 1] + o[n / 2]) / 2; }
  function lista(a) { return a.map(function (x) { return num(x); }).join(', '); }
  /* n values whose mean is a whole number */
  function conMedia(n, lo, hi) { var a; do { a = []; for (var i = 0; i < n; i++) a.push(rnd(lo, hi)); } while (suma(a) % n); return a; }

  /* 1 · Mean */
  function genMedia() {
    var t = rnd(0, 2), a, texto, ctx = '';
    if (t === 0) { a = conMedia(pick([5, 6]), 4, 40); texto = T('What is the <strong>mean</strong> of these numbers?', '¿Cuál es la <strong>media</strong> de estos números?'); }
    else if (t === 1) { a = conMedia(5, 60, 100); texto = T('Rosa’s test scores were ', 'Las calificaciones de Rosa fueron ') + lista(a) + T('. What is her <strong>average</strong> score?', '. ¿Cuál es su <strong>promedio</strong>?'); }
    else { a = conMedia(pick([4, 5]), 8, 30); texto = T('Pedro spent these amounts on lunch during the week: ', 'Pedro gastó estas cantidades en el almuerzo durante la semana: ') + a.map(function (x) { return $$(x); }).join(', ') + T('. What is the <strong>mean</strong> daily amount?', '. ¿Cuál es el gasto <strong>medio</strong> por día?'); }
    var m = suma(a) / a.length, f = t === 2 ? function (x) { return $$(x); } : function (x) { return num(x); };
    return S.armar('media', texto, t === 0 ? lista(a) : '', f(m), [f(mediana(a)), f(suma(a)), f(m + pick([-2, 2, 3])), f(Math.max.apply(null, a) - Math.min.apply(null, a))],
      [T('Mean = sum ÷ number of values.', 'Media = suma ÷ cantidad de datos.'), T('Sum: ', 'Suma: ') + num(suma(a)) + '; ' + num(suma(a)) + ' ÷ ' + a.length + ' = ' + f(m) + '.']);
  }

  /* 2 · Median */
  function genMediana() {
    var n = pick([5, 6, 7]), a = [], v; while (a.length < n) { v = rnd(2, 60); if (a.indexOf(v) < 0) a.push(v); }
    var o = orden(a), med = mediana(a), t = rnd(0, 1);
    if (n === 6 && t === 0) { /* also allow .5 medians */ }
    var texto = t === 0 ? T('What is the <strong>median</strong> of these numbers?', '¿Cuál es la <strong>mediana</strong> de estos números?') : T('These are the weekly hours worked by ' + n + ' employees. What is the <strong>median</strong>?', 'Estas son las horas trabajadas en la semana por ' + n + ' empleados. ¿Cuál es la <strong>mediana</strong>?');
    var ex = [T('First order them: ', 'Primero se ordenan: ') + lista(o) + '.', n % 2 ? T('With ' + n + ' values, the median is the middle one: ', 'Con ' + n + ' datos, la mediana es el del centro: ') + num(med) + '.' : T('With ' + n + ' values, take the mean of the two in the middle: (', 'Con ' + n + ' datos, se promedian los dos del centro: (') + o[n / 2 - 1] + ' + ' + o[n / 2] + ') ÷ 2 = ' + num(med) + '.'];
    return S.armar('mediana', texto, lista(a), num(med), [num(a[Math.floor(n / 2)]), num(S.redondea(suma(a) / n, 1)), num(o[Math.floor(n / 2) + 1]), num(o[Math.floor(n / 2) - 1])], ex);
  }

  /* 3 · Mode */
  function genModa() {
    var t = rnd(0, 2), a, texto, r, dis, ex;
    if (t === 0) { var m = rnd(3, 20); a = [m, m, m]; while (a.length < 8) { var v = rnd(2, 25); if (v !== m && a.filter(function (x) { return x === v; }).length < 2) a.push(v); } a = mezclar(a);
      texto = T('What is the <strong>mode</strong> of these numbers?', '¿Cuál es la <strong>moda</strong> de estos números?'); r = String(m); dis = [num(mediana(a)), String(Math.max.apply(null, a)), String(a.length)];
      ex = [T('The mode is the value that appears most often: ', 'La moda es el valor que más se repite: ') + m + T(' appears 3 times.', ' aparece 3 veces.')];
      return S.armar('moda', texto, lista(a), r, dis, ex); }
    if (t === 1) { var tallas = [6, 7, 8, 9, 10, 11], f = mezclar([2, 3, 4, 5, 7, 9]).slice(0, 6), mx = Math.max.apply(null, f), tm = tallas[f.indexOf(mx)];
      var tabla = '<table><tr><th scope="col">' + T('Shoe size', 'Talla de zapato') + '</th>' + tallas.map(function (x) { return '<td>' + x + '</td>'; }).join('') + '</tr><tr><th scope="col">' + T('Pairs sold', 'Pares vendidos') + '</th>' + f.map(function (x) { return '<td>' + x + '</td>'; }).join('') + '</tr></table>';
      r = String(tm); dis = [String(mx), String(tallas[f.indexOf(Math.min.apply(null, f))]), String(tallas[(f.indexOf(mx) + 2) % 6])];
      return S.armar('moda', T('The table shows the shoe sizes sold in a store in one day. What is the <strong>mode</strong> of the sizes?', 'La tabla muestra las tallas de zapato vendidas en un día. ¿Cuál es la <strong>moda</strong> de las tallas?'), '', r, dis,
        [T('The mode is the size sold most often: size ', 'La moda es la talla que más se vendió: la ') + tm + T(', with ', ', con ') + mx + T(' pairs. (Careful: the answer is the size, not the number of pairs.)', ' pares. (Cuidado: la respuesta es la talla, no el número de pares.)')], { fig: tabla }); }
    var p = rnd(2, 10), q = p + rnd(2, 8); a = [p, p, q, q]; while (a.length < 8) { var w = rnd(1, 20); if (w !== p && w !== q && a.indexOf(w) < 0) a.push(w); } a = mezclar(a);
    r = p + T(' and ', ' y ') + q; dis = [String(p), String(q), T('There is no mode', 'No hay moda')];
    return S.armar('moda', T('What is the <strong>mode</strong> of these numbers?', '¿Cuál es la <strong>moda</strong> de estos números?'), lista(a), r, dis,
      [p + T(' and ', ' y ') + q + T(' each appear twice, more than any other value: the set has two modes (bimodal).', ' aparecen dos veces cada uno, más que cualquier otro: el conjunto tiene dos modas (bimodal).')]);
  }

  /* 4 · Range */
  function genRango() {
    var t = rnd(0, 1), a = [], texto;
    if (t === 0) { while (a.length < 7) a.push(rnd(3, 90)); texto = T('What is the <strong>range</strong> of these numbers?', '¿Cuál es el <strong>rango</strong> de estos números?'); }
    else { while (a.length < 7) a.push(rnd(-8, 25)); texto = T('These were the low temperatures (°F) for a week in January. What is the <strong>range</strong>?', 'Estas fueron las temperaturas mínimas (°F) de una semana de enero. ¿Cuál es el <strong>rango</strong>?'); }
    var mx = Math.max.apply(null, a), mn = Math.min.apply(null, a), r = mx - mn;
    if (r === 0) return genRango();
    return S.armar('rango', texto, a.map(function (x) { return S.sg(x); }).join(', '), String(r), [String(mx + mn), String(mx - Math.abs(mn) === r ? mx + 1 : mx - Math.abs(mn)), String(mx), num(mediana(a))],
      [T('Range = greatest − least.', 'Rango = mayor − menor.'), mx + ' − ' + S.par(mn) + ' = ' + r + (mn < 0 ? T(' (subtracting a negative is adding).', ' (restar un negativo es sumar).') : '.')]);
  }

  /* 5 · Combined: missing value, the score needed, a new value, mean or median */
  function genComb() {
    var t = rnd(0, 3);
    if (t === 0) { var n = 5, m = rnd(70, 90), a = []; for (var i = 0; i < 4; i++) a.push(rnd(m - 15, Math.min(100, m + 15))); var x = n * m - suma(a); if (x < 40 || x > 100) return genComb();
      return S.armar('comb', T('The mean of five scores is <strong>' + m + '</strong>. Four of them are ' + lista(a) + '. What is the fifth score?', 'La media de cinco calificaciones es <strong>' + m + '</strong>. Cuatro son ' + lista(a) + '. ¿Cuál es la quinta?'), '', String(x),
        [String(m), num(S.redondea(suma(a) / 4, 0)), String(x + 5), String(n * m)], [T('The five scores must add up to ', 'Las cinco deben sumar ') + n + ' × ' + m + ' = ' + (n * m) + '.', T('The four known ones add up to ', 'Las cuatro conocidas suman ') + suma(a) + '; ' + (n * m) + ' − ' + suma(a) + ' = ' + x + '.']); }
    if (t === 1) { var meta = pick([80, 85, 90]), b = []; for (var j = 0; j < 3; j++) b.push(rnd(meta - 12, meta + 6)); var nec = 4 * meta - suma(b); if (nec > 100 || nec < 50) return genComb();
      return S.armar('comb', T('Juan has 3 test scores: ' + lista(b) + '. What does he need on the 4th test to have an average of <strong>' + meta + '</strong>?', 'Juan tiene 3 calificaciones: ' + lista(b) + '. ¿Cuánto necesita en el 4.º examen para tener un promedio de <strong>' + meta + '</strong>?'), '', String(nec),
        [String(meta), String(nec + 4), String(nec - 6), num(S.redondea(suma(b) / 3, 0))], [T('Four tests with an average of ', 'Cuatro exámenes con promedio ') + meta + T(' add up to ', ' suman ') + (4 * meta) + '.', (4 * meta) + ' − ' + suma(b) + ' = ' + nec + '.']); }
    if (t === 2) { var c = conMedia(4, 10, 30), m0 = suma(c) / 4, nuevo; do { nuevo = rnd(5, 45); } while ((suma(c) + nuevo) % 5); var m1 = (suma(c) + nuevo) / 5;
      return S.armar('comb', T('The mean of ' + lista(c) + ' is ' + m0 + '. If the value <strong>' + nuevo + '</strong> is added, what is the new mean?', 'La media de ' + lista(c) + ' es ' + m0 + '. Si se agrega el dato <strong>' + nuevo + '</strong>, ¿cuál es la nueva media?'), '', num(m1),
        [num(S.redondea((m0 + nuevo) / 2, 1)), num(m0), num(m1 + 2), num(suma(c) + nuevo)], [T('New sum: ', 'Nueva suma: ') + suma(c) + ' + ' + nuevo + ' = ' + (suma(c) + nuevo) + '.', (suma(c) + nuevo) + ' ÷ 5 = ' + num(m1) + T('. (Averaging the old mean with the new value is wrong.)', '. (Promediar la media vieja con el dato nuevo es un error.)')]); }
    var s = []; while (s.length < 4) s.push(rnd(28, 40) * 1000); var alto = rnd(150, 250) * 1000; s.push(alto);
    var me = suma(s) / 5, md = mediana(s), A = T('The median', 'La mediana'), B = T('The mean', 'La media');
    return S.armar('comb', T('Salaries at a small company: ', 'Sueldos en una empresa pequeña: ') + s.map(function (x) { return $$(x); }).join(', ') + T('. Which measure better describes a typical salary?', '. ¿Qué medida describe mejor un sueldo típico?'), '', A,
      [B, T('The range', 'El rango'), T('The greatest value', 'El valor mayor')], [T('The mean is ', 'La media es ') + $$(me) + T(' and the median is ', ' y la mediana es ') + $$(md) + '.', T('The very high salary pulls the mean up; the median is not affected by that extreme value.', 'El sueldo muy alto sube la media; la mediana no se ve afectada por ese valor extremo.')], { fijo: [A, B, T('The range', 'El rango'), T('The greatest value', 'El valor mayor')] });
  }

  S.iniciar({
    todo: T('All five categories', 'Las cinco categorías'),
    orden: ['media', 'mediana', 'moda', 'rango', 'comb'],
    cats: {
      media: { id: T('mean', 'media'), nombre: T('Mean', 'Media'), desc: T('The average of a set of data', 'El promedio de un conjunto de datos'), color: '#1565c0', gen: genMedia, tiempo: 60,
        consejo: T('Add all the values and divide by how many there are.', 'Sume todos los datos y divida entre cuántos son.'), lec: lec('8-1'), inter: pra('8-1') },
      mediana: { id: T('median', 'mediana'), nombre: T('Median', 'Mediana'), desc: T('The middle value, after ordering', 'El valor central, después de ordenar'), color: '#6a1b9a', gen: genMediana, tiempo: 60,
        consejo: T('Always order the data first. With an even number of values, average the two in the middle.', 'Ordene siempre los datos primero. Con un número par de datos, promedie los dos del centro.'), lec: lec('8-1'), inter: pra('8-1') },
      moda: { id: T('mode', 'moda'), nombre: T('Mode', 'Moda'), desc: T('The most frequent value', 'El valor más frecuente'), color: '#00695c', gen: genModa, tiempo: 40,
        consejo: T('The mode is the value that repeats most. There can be two modes, or none.', 'La moda es el valor que más se repite. Puede haber dos modas, o ninguna.'), lec: lec('8-1'), inter: pra('8-1') },
      rango: { id: T('range', 'rango'), nombre: T('Range', 'Rango'), desc: T('Greatest minus least', 'Mayor menos menor'), color: '#ad1457', gen: genRango, tiempo: 40,
        consejo: T('Range = greatest − least. With negative numbers, subtracting a negative is adding.', 'Rango = mayor − menor. Con números negativos, restar un negativo es sumar.'), lec: lec('8-1'), inter: pra('8-1') },
      comb: { id: T('combined', 'combinado'), nombre: T('Combined problems', 'Problemas combinados'), desc: T('Missing value, score needed, extreme values', 'Dato faltante, nota necesaria, valores extremos'), color: '#5C3900', gen: genComb, tiempo: 90,
        consejo: T('Work with the total: mean × number of values gives the sum that the data must have.', 'Trabaje con el total: media × número de datos da la suma que deben tener los datos.'), lec: lec('8-1'), inter: pra('8-1') }
    }
  });
})();
