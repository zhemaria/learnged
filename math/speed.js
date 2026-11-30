/* LearnGED · Speed practice engine (English and Spanish; the language comes from <html lang>).
   Shared by the speed practice pages (math/speed/*.js). Ported from the GEDparaHispanos math/fast_* quizzes.
   José M. Fernández · CC BY-NC-SA 4.0

   A bank calls SPD.iniciar({ cats, orden, todo, porCat }) where
     cats[k] = { id, nombre, desc, color, tiempo, gen, consejo, lec, inter }
     gen() returns SPD.armar(...) = { cat, texto, expr, fig, ops, correcta, explica }
   Texts, expressions, options, and explanations may contain HTML written by the bank (never user input). */
(function () {
  'use strict';
  var EN = document.documentElement.lang === 'en';
  function T(en, es) { return EN ? en : es; }
  var MENOS = '−';

  /* ───────── Helpers for the banks ───────── */
  function rnd(a, b) { return a + Math.floor(Math.random() * (b - a + 1)); }
  function pick(arr) { return arr[rnd(0, arr.length - 1)]; }
  function mezclar(a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)); var t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  function mcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { var t = b; b = a % b; a = t; } return a || 1; }
  function mcm(a, b) { return Math.abs(a * b) / mcd(a, b); }
  function redondea(x, d) { var p = Math.pow(10, d || 0); return Math.round(x * p + (x >= 0 ? 1e-9 : -1e-9)) / p; }
  /* number with thousands commas, decimal point, and a true minus sign */
  function num(x, dec) {
    if (typeof x === 'string') return x;
    var s = dec == null ? String(redondea(x, 6)) : redondea(x, dec).toFixed(dec);
    var neg = s.charAt(0) === '-'; if (neg) s = s.slice(1);
    var p = s.split('.'); p[0] = p[0].replace(/\B(?=(\d{3})+(?!\d))/g, ',');
    return (neg ? MENOS : '') + p.join('.');
  }
  function dinero(x, dec) { if (dec == null) dec = Math.abs(x - Math.round(x)) < 1e-9 ? 0 : 2; var s = num(Math.abs(x), dec); return (x < 0 ? MENOS : '') + '$' + s; }
  function un(x) { return /^(8|11|18)/.test(String(x)) ? 'an ' : 'a '; }   /* English article before a number: an 8%, a 15% */
  function pct(x) { return num(x) + '%'; }
  function sg(x) { return x < 0 ? MENOS + Math.abs(x) : String(x); }          /* signed number: −3 or 3 */
  function par(x) { return x < 0 ? '(' + MENOS + Math.abs(x) + ')' : String(x); } /* (−3) or 3 */
  /* a fraction n/d written as a/b with real super/subscripts; simplified unless crudo */
  function fr(n, d, crudo) {
    if (d < 0) { n = -n; d = -d; }
    if (!crudo) { var g = mcd(n, d); n /= g; d /= g; }
    if (d === 1) return sg(n);
    return (n < 0 ? MENOS : '') + '<span class="fr"><sup>' + Math.abs(n) + '</sup>⁄<sub>' + d + '</sub></span>';
  }
  /* mixed number from an improper fraction */
  function mixto(n, d) {
    if (d < 0) { n = -n; d = -d; }
    var g = mcd(n, d); n /= g; d /= g;
    var neg = n < 0, a = Math.abs(n);
    if (d === 1) return sg(n);
    if (a < d) return fr(n, d);
    var w = Math.floor(a / d), r = a % d;
    return (neg ? MENOS : '') + w + (r ? ' ' + fr(r, d) : '');
  }
  /* stacked fraction (fraction bar) for expressions; the hidden slash keeps the plain text readable */
  function frg(a, b) {
    function g(v) { v = String(v); return / /.test(v.replace(/<[^>]*>/g, '')) ? '<span class="sr-only">(</span>' + v + '<span class="sr-only">)</span>' : v; }
    return '<span class="frg"><span>' + g(a) + '</span><span class="sr-only"> / </span><span>' + g(b) + '</span></span>';
  }
  function textoPlano(html) { var d = document.createElement('div'); d.innerHTML = html; return d.textContent.replace(/\s+/g, ' ').trim(); }

  /* Builds a question. The first 3 distinct distractors are used; if there are fewer, numeric ones are made. */
  function armar(cat, texto, expr, correcta, candidatos, explica, extra) {
    extra = extra || {};
    correcta = String(correcta);
    var vistos = {}, dis = [];
    vistos[textoPlano(correcta)] = 1;
    (candidatos || []).forEach(function (c) {
      if (c == null) return; c = String(c);
      var k = textoPlano(c);
      if (!k || /NaN|undefined|Infinity|\d\.\d{4,}/.test(k) || vistos[k] || dis.length >= 3) return;
      vistos[k] = 1; dis.push(c);
    });
    var base = parseFloat(textoPlano(correcta).replace(/[$,%\s]/g, '').replace(MENOS, '-'));
    var intento = 0;
    while (dis.length < 3 && intento < 60) {
      intento++;
      var c2;
      if (extra.relleno) c2 = extra.relleno(intento);
      else if (!isNaN(base)) {
        var paso = Math.max(1, Math.round(Math.abs(base) * 0.1));
        var v = base + pick([-1, 1]) * paso * rnd(1, 3);
        var dec = (String(base).split('.')[1] || '').length;
        c2 = textoPlano(correcta).indexOf('$') >= 0 ? dinero(v, dec ? 2 : 0) : textoPlano(correcta).indexOf('%') >= 0 ? pct(redondea(v, dec)) : num(redondea(v, dec));
      } else {
        /* change the last number of the answer (outside HTML tags), keeping its format */
        var re = /\u2212?\d+(\.\d+)?(?![^<]*>)/g, ult = null, mm;
        while ((mm = re.exec(correcta))) ult = mm;
        if (!ult) break;
        var v0 = parseFloat(ult[0].replace(MENOS, '-')), v1 = v0 + pick([-3, -2, -1, 1, 2, 3, 4]);
        c2 = correcta.slice(0, ult.index) + sg(v1) + correcta.slice(ult.index + ult[0].length);
      }
      var k2 = textoPlano(String(c2));
      if (k2 && !vistos[k2]) { vistos[k2] = 1; dis.push(String(c2)); }
    }
    var ops = extra.fijo ? extra.fijo.slice() : mezclar([correcta].concat(dis));
    return { cat: cat, texto: texto, expr: expr, fig: extra.fig || '', ops: ops, correcta: ops.indexOf(correcta), explica: explica };
  }

  window.SPD = { T: T, EN: EN, MENOS: MENOS, rnd: rnd, pick: pick, mezclar: mezclar, mcd: mcd, mcm: mcm, redondea: redondea,
    num: num, dinero: dinero, pct: pct, un: un, sg: sg, par: par, fr: fr, frg: frg, mixto: mixto, armar: armar, texto: textoPlano, iniciar: iniciar };

  /* ───────── Interface ───────── */
  function iniciar(conf) {
    var CATS = conf.cats, ORDEN = conf.orden, POR = conf.porCat || 4, N1 = conf.n || 10;
    function $(id) { return document.getElementById(id); }

    function construirLista(modo) {
      var lista = [], vistos = {};
      function agregar(cat) {
        for (var t = 0; t < 40; t++) {
          var q = CATS[cat].gen(), clave = q.texto + '|' + q.expr + '|' + q.ops.join(',');
          if (q.correcta >= 0 && !vistos[clave]) { vistos[clave] = 1; lista.push(q); return; }
        }
      }
      if (modo === 'todo') { ORDEN.forEach(function (c) { for (var i = 0; i < POR; i++) agregar(c); }); return mezclar(lista); }
      for (var i = 0; i < N1; i++) agregar(modo);
      return lista;
    }
    window.__rapidez = { CATS: CATS, construirLista: construirLista };

    var IDS = { todo: T('all', 'todo') };
    ORDEN.forEach(function (c) { IDS[c] = CATS[c].id; });
    var MODOS = [{ id: 'todo', nombre: conf.todo || T('All the categories', 'Todas las categorías'), desc: (ORDEN.length * POR) + T(' mixed questions', ' preguntas mezcladas'), color: '#004d40' }]
      .concat(ORDEN.map(function (c) { return { id: c, nombre: CATS[c].nombre, desc: CATS[c].desc + ' · ' + N1 + T(' questions', ' preguntas'), color: CATS[c].color }; }));
    var estado = { modo: 'todo', reloj: true, lista: [], i: 0, aciertos: 0, respuestas: [], restante: 0, temporizador: null, respondida: false, inicio: 0 };

    var ul = $('lista-modos');
    MODOS.forEach(function (m) {
      var li = document.createElement('li'), a = document.createElement('a');
      a.className = 'modo'; a.href = '#' + IDS[m.id]; a.id = 'modo-' + m.id;
      a.style.setProperty('--c', m.color);
      var s = document.createElement('strong'); s.textContent = m.nombre;
      var sp = document.createElement('span'); sp.textContent = m.desc;
      a.appendChild(s); a.appendChild(sp); li.appendChild(a); ul.appendChild(li);
    });

    function elegirModo(id, enfocar) {
      if (!MODOS.some(function (m) { return m.id === id; })) id = 'todo';
      estado.modo = id;
      MODOS.forEach(function (m) { $('modo-' + m.id).setAttribute('aria-current', m.id === id ? 'true' : 'false'); });
      var m = MODOS.filter(function (x) { return x.id === id; })[0], el = $('elegido');
      el.innerHTML = '';
      el.appendChild(document.createTextNode(T('You chose: ', 'Ha elegido: ')));
      var st = document.createElement('strong'); st.textContent = m.nombre + ' (' + m.desc + ')'; el.appendChild(st);
      el.appendChild(document.createTextNode(T('. Press “Start” when you are ready.', '. Pulse «Comenzar» cuando esté listo.')));
      if (enfocar) $('btn-comenzar').focus();
    }
    function leerAncla(enfocar) {
      var h = (location.hash || '').replace('#', ''), id = null;
      Object.keys(IDS).forEach(function (k) { if (IDS[k] === h) id = k; });
      if (id) { mostrar('inicio'); elegirModo(id, enfocar); } else elegirModo(estado.modo, false);
    }
    window.addEventListener('hashchange', function () { detenerReloj(); leerAncla(true); });

    function fijarReloj(conReloj) { estado.reloj = conReloj; $('con-tiempo').setAttribute('aria-pressed', conReloj ? 'true' : 'false'); $('sin-tiempo').setAttribute('aria-pressed', conReloj ? 'false' : 'true'); }
    $('con-tiempo').addEventListener('click', function () { fijarReloj(true); });
    $('sin-tiempo').addEventListener('click', function () { fijarReloj(false); });

    function mostrar(cual) { ['inicio', 'juego', 'resultados'].forEach(function (p) { $('pantalla-' + p).classList.toggle('oculto', p !== cual); }); }

    function comenzar() {
      estado.lista = construirLista(estado.modo);
      estado.i = 0; estado.aciertos = 0; estado.respuestas = []; estado.inicio = Date.now();
      mostrar('juego'); $('reloj').classList.toggle('oculto', !estado.reloj);
      window.scrollTo(0, 0);
      presentar();
    }
    $('btn-comenzar').addEventListener('click', comenzar);

    function presentar() {
      var q = estado.lista[estado.i], cat = CATS[q.cat], n = estado.lista.length;
      estado.respondida = false;
      $('contador').textContent = T('Question ', 'Pregunta ') + (estado.i + 1) + T(' of ', ' de ') + n;
      $('puntos').textContent = T('Correct: ', 'Aciertos: ') + estado.aciertos;
      $('insignia').textContent = cat.nombre; $('insignia').style.background = cat.color;
      $('barra-progreso').style.width = (estado.i / n * 100) + '%';
      $('pregunta-txt').innerHTML = q.texto;
      var ex = $('expresion');
      if (!q.expr) ex.classList.add('oculto'); else { ex.classList.remove('oculto'); ex.innerHTML = q.expr; }
      var fg = $('figura');
      if (!q.fig) fg.classList.add('oculto'); else { fg.classList.remove('oculto'); fg.innerHTML = q.fig; }
      var cont = $('opciones'); cont.innerHTML = '';
      q.ops.forEach(function (o, j) {
        var b = document.createElement('button');
        b.type = 'button'; b.className = 'opcion';
        var tk = document.createElement('span'); tk.className = 'tecla'; tk.setAttribute('aria-hidden', 'true'); tk.textContent = j + 1;
        var tx = document.createElement('span'); tx.innerHTML = o;
        b.appendChild(tk); b.appendChild(tx);
        b.setAttribute('aria-label', T('Option ', 'Opción ') + (j + 1) + ': ' + textoPlano(o));
        b.addEventListener('click', function () { responder(j); });
        cont.appendChild(b);
      });
      $('retro').className = 'retro oculto'; $('retro').innerHTML = '';
      $('btn-siguiente').classList.add('oculto');
      $('aviso-reloj').textContent = '';
      cont.firstChild.focus();
      if (estado.reloj) iniciarReloj(cat.tiempo);
    }

    function iniciarReloj(seg) {
      detenerReloj();
      estado.restante = seg; var total = seg;
      pintarReloj(total);
      estado.temporizador = setInterval(function () {
        estado.restante--;
        pintarReloj(total);
        if (estado.restante === 10) $('aviso-reloj').textContent = T('10 seconds left.', 'Quedan 10 segundos.');
        if (estado.restante <= 0) { detenerReloj(); responder(-1); }
      }, 1000);
    }
    function pintarReloj(total) {
      var urg = estado.restante <= 10;
      $('reloj-num').textContent = estado.restante + ' s';
      $('reloj-num').classList.toggle('urgente', urg);
      $('reloj-barra').style.width = Math.max(0, estado.restante / total * 100) + '%';
      $('reloj-barra').classList.toggle('urgente', urg);
    }
    function detenerReloj() { if (estado.temporizador) { clearInterval(estado.temporizador); estado.temporizador = null; } }

    function responder(j) {
      if (estado.respondida) return;
      estado.respondida = true; detenerReloj();
      var q = estado.lista[estado.i], bien = j === q.correcta;
      if (bien) estado.aciertos++;
      estado.respuestas.push({ q: q, elegida: j, bien: bien });
      Array.prototype.forEach.call($('opciones').querySelectorAll('.opcion'), function (b, k) {
        b.disabled = true;
        if (k === q.correcta) b.classList.add('correcta');
        else if (k === j) b.classList.add('incorrecta');
      });
      var r = $('retro'); r.className = 'retro ' + (bien ? 'ok' : 'no'); r.innerHTML = '';
      var tit = document.createElement('p'); tit.className = 'titulo';
      tit.innerHTML = bien ? T('Correct!', '¡Correcto!') : (j < 0 ? T('Time is up. The correct answer is: ', 'Se acabó el tiempo. La respuesta correcta es: ') : T('Not quite. The correct answer is: ', 'No es correcto. La respuesta correcta es: ')) + (bien ? '' : q.ops[q.correcta]);
      r.appendChild(tit);
      q.explica.forEach(function (l) { var p = document.createElement('p'); p.innerHTML = l; r.appendChild(p); });
      $('puntos').textContent = T('Correct: ', 'Aciertos: ') + estado.aciertos;
      var sig = $('btn-siguiente');
      sig.textContent = estado.i + 1 < estado.lista.length ? T('Next', 'Siguiente') : T('See results', 'Ver resultados');
      sig.classList.remove('oculto'); sig.focus();
    }

    function siguiente() {
      if (!estado.respondida) return;
      estado.i++;
      if (estado.i < estado.lista.length) presentar(); else resultados();
    }
    $('btn-siguiente').addEventListener('click', siguiente);
    $('btn-salir').addEventListener('click', function () { detenerReloj(); if (estado.respuestas.length) resultados(); else mostrar('inicio'); });

    document.addEventListener('keydown', function (e) {
      if ($('pantalla-juego').classList.contains('oculto')) return;
      if (e.target && /^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName)) return;
      if (!estado.respondida && /^[1-4]$/.test(e.key)) {
        var j = parseInt(e.key, 10) - 1;
        if (j < estado.lista[estado.i].ops.length) { e.preventDefault(); responder(j); }
      } else if (estado.respondida && e.key === 'Enter' && document.activeElement !== $('btn-siguiente') && document.activeElement !== $('btn-salir')) {
        e.preventDefault(); siguiente();
      }
    });

    function resultados() {
      detenerReloj(); mostrar('resultados'); window.scrollTo(0, 0);
      var n = estado.respuestas.length, ac = estado.aciertos, pc = n ? Math.round(ac / n * 100) : 0;
      var min = Math.floor((Date.now() - estado.inicio) / 60000), seg = Math.round((Date.now() - estado.inicio) / 1000) % 60;
      $('marcador').textContent = ac + T(' of ', ' de ') + n + ' (' + pc + '%)';
      $('mensaje').textContent = (pc >= 90 ? T('Excellent command. ', 'Excelente dominio. ') : pc >= 70 ? T('Good work; just a little left to polish. ', 'Buen trabajo; queda poco por pulir. ') : T('It is worth reviewing and trying again. ', 'Vale la pena repasar y volver a intentarlo. ')) + T('Total time: ', 'Tiempo total: ') + min + ' min ' + seg + ' s.';
      var por = {};
      estado.respuestas.forEach(function (x) { var c = x.q.cat; por[c] = por[c] || { b: 0, t: 0 }; por[c].t++; if (x.bien) por[c].b++; });
      var tb = $('tabla-desglose'); tb.innerHTML = '';
      var peor = null;
      ORDEN.forEach(function (c) {
        if (!por[c]) return;
        var p = Math.round(por[c].b / por[c].t * 100), tr = document.createElement('tr');
        [CATS[c].nombre, por[c].b + T(' of ', ' de ') + por[c].t, p + '%'].forEach(function (v, k) { var td = document.createElement('td'); td.textContent = v; if (k) td.className = 'n'; tr.appendChild(td); });
        tb.appendChild(tr);
        if (p < 100 && (peor === null || p < peor.p)) peor = { c: c, p: p };
      });
      var cz = $('consejo'); cz.innerHTML = '';
      if (peor) {
        var d = document.createElement('div'); d.className = 'consejo';
        var p1 = document.createElement('p'); p1.style.margin = '0 0 6px';
        var s = document.createElement('strong'); s.textContent = T('To review: ', 'Para repasar: ') + CATS[peor.c].nombre + '. ';
        p1.appendChild(s); p1.appendChild(document.createTextNode(CATS[peor.c].consejo)); d.appendChild(p1);
        var p2 = document.createElement('p'); p2.style.margin = '0';
        function enlace(href, txt) { var a = document.createElement('a'); a.href = href; a.textContent = txt; return a; }
        p2.appendChild(enlace(CATS[peor.c].lec, T('See the explanation in the lesson', 'Ver la explicación en la lección')));
        if (CATS[peor.c].inter) { p2.appendChild(document.createTextNode(' · ')); p2.appendChild(enlace(CATS[peor.c].inter, T('Practice without the clock', 'Practicar sin reloj'))); }
        d.appendChild(p2); cz.appendChild(d);
      }
      var zf = $('zona-fallos'); zf.innerHTML = '';
      var fallos = estado.respuestas.filter(function (x) { return !x.bien; });
      if (fallos.length) {
        var det = document.createElement('details'); det.className = 'fallos';
        var sm = document.createElement('summary'); sm.textContent = T('Review the questions you missed (', 'Revisar las preguntas falladas (') + fallos.length + ')';
        det.appendChild(sm);
        fallos.forEach(function (x) {
          var f = document.createElement('div'); f.className = 'fallo';
          var q1 = document.createElement('p'); q1.className = 'q'; q1.innerHTML = x.q.texto + (x.q.expr ? ' <span class="ex-mini">' + x.q.expr + '</span>' : ''); f.appendChild(q1);
          if (x.q.fig) { var fg = document.createElement('div'); fg.className = 'fig-mini'; fg.innerHTML = x.q.fig; f.appendChild(fg); }
          var m = document.createElement('p'); m.className = 'mal'; m.innerHTML = T('Your answer: ', 'Su respuesta: ') + (x.elegida < 0 ? T('none (time ran out)', 'sin responder (se acabó el tiempo)') : x.q.ops[x.elegida]); f.appendChild(m);
          var b = document.createElement('p'); b.className = 'bien'; b.innerHTML = T('Correct answer: ', 'Respuesta correcta: ') + x.q.ops[x.q.correcta]; f.appendChild(b);
          x.q.explica.forEach(function (l) { var p = document.createElement('p'); p.innerHTML = l; f.appendChild(p); });
          det.appendChild(f);
        });
        zf.appendChild(det);
      }
      $('t-res').focus();
    }
    $('btn-repetir').addEventListener('click', comenzar);
    $('btn-inicio').addEventListener('click', function () { mostrar('inicio'); window.scrollTo(0, 0); $('btn-comenzar').focus(); });

    fijarReloj(true);
    leerAncla(false);
  }
})();
