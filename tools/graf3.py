# -*- coding: utf-8 -*-
"""Gráficas en SVG para el Nivel 3 de Artes del lenguaje (Tema 6).
Doble barra y líneas múltiples. Las series se distinguen por color Y por trama o trazo
(barra lisa / rayada; línea continua con círculos / discontinua con cuadrados): nada depende solo del color.
Cada gráfica lleva una descripción completa con los datos para lectores de pantalla y,
si se pide, una tabla desplegable con los mismos datos.
"""
import html as H

COL = ["#6d28d9", "#c2410c", "#0e7490"]
_n = [0]


def _f(v, dec=None):
    if dec is not None:
        s = f"{v:.{dec}f}"
    else:
        s = f"{v:g}"
    if dec is None and float(v).is_integer() and abs(v) >= 10000:
        s = f"{int(v):,}".replace(",", "\u00a0")  # RAE: espacio en los números de cinco cifras o más
    return s.replace("-", "−")


def _tabla_datos(cap, cats, series, nc, unidad, dec):
    th = f'<th scope="col">{nc}</th>' + "".join(f'<th scope="col">{n}</th>' for n, _ in series)
    tr = "".join(f'<tr><th scope="row">{c}</th>' + "".join(f"<td>{_f(v[i], dec)}</td>" for _, v in series) + "</tr>" for i, c in enumerate(cats))
    return (f'<details class="datos-graf"><summary>Ver los datos en una tabla</summary>'
            f'<table class="tabla"><caption>{cap}{(" (" + unidad + ")") if unidad else ""}</caption><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></details>')


def _desc(tipo, titulo, cats, series, ejeY, dec):
    partes = [f"{n}: " + "; ".join(f"{c}, {_f(v[i], dec)}" for i, c in enumerate(cats)) for n, v in series]
    return f"{tipo}: {titulo}. Eje vertical: {ejeY}. " + ". ".join(partes) + "."


def _marco(W, Hh, L, R, T, B, ymin, ymax, paso, ejeY, dec):
    g = []
    Y = lambda v: T + (Hh - T - B) * (1 - (v - ymin) / (ymax - ymin))
    v = ymin
    while v <= ymax + 1e-9:
        g.append(f'<line x1="{L}" x2="{W - R}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="#dfe5ea"/>'
                 f'<text x="{L - 8}" y="{Y(v) + 4:.1f}" text-anchor="end" font-size="13" fill="#3d4753">{_f(round(v, 6), dec if dec and paso < 1 else None)}</text>')
        v += paso
    g.append(f'<line x1="{L}" x2="{L}" y1="{T}" y2="{Hh - B}" stroke="#1a2330" stroke-width="1.5"/>'
             f'<line x1="{L}" x2="{W - R}" y1="{Hh - B}" y2="{Hh - B}" stroke="#1a2330" stroke-width="1.5"/>'
             f'<text x="15" y="{(Hh - B + T) / 2:.1f}" transform="rotate(-90 15 {(Hh - B + T) / 2:.1f})" text-anchor="middle" font-size="13" font-weight="700" fill="#1a2330">{ejeY}</text>')
    return g, Y


def barras_dobles(titulo, cats, series, ymax, paso, ejeY, ejeX="", ymin=0, dec=None, unidad="", nc="", fuente="",
                  tabla=True, valores=True, ancho=620, alto=330):
    """series: [(nombre, [valores])] con dos series: la primera lisa, la segunda rayada."""
    _n[0] += 1
    pid = f"raya{_n[0]}"
    L, R, T, B = 62, 14, 22, 52 if ejeX else 34
    g, Y = _marco(ancho, alto, L, R, T, B, ymin, ymax, paso, ejeY, dec)
    g.insert(0, f'<defs><pattern id="{pid}" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
                f'<rect width="8" height="8" fill="#fff"/><rect width="4" height="8" fill="{COL[1]}"/></pattern></defs>')
    n = len(cats)
    gw = (ancho - L - R) / n
    bw = min(gw * 0.34, 46)
    for i, c in enumerate(cats):
        x0 = L + i * gw + gw / 2 - bw
        for k, (_, v) in enumerate(series):
            x = x0 + k * bw
            fill = COL[0] if k == 0 else f"url(#{pid})"
            g.append(f'<rect x="{x:.1f}" y="{Y(v[i]):.1f}" width="{bw - 2:.1f}" height="{Y(ymin) - Y(v[i]):.1f}" fill="{fill}" stroke="{COL[k]}" stroke-width="1.5"/>')
            if valores:
                g.append(f'<text x="{x + bw / 2 - 1:.1f}" y="{Y(v[i]) - 5:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="#1a2330">{_f(v[i], dec)}</text>')
        g.append(f'<text x="{L + i * gw + gw / 2:.1f}" y="{alto - B + 19}" text-anchor="middle" font-size="13" fill="#1a2330">{c}</text>')
    if ejeX:
        g.append(f'<text x="{(ancho - R + L) / 2:.1f}" y="{alto - 8}" text-anchor="middle" font-size="13" font-weight="700" fill="#1a2330">{ejeX}</text>')
    ley = "".join(f'<li><svg width="26" height="16" aria-hidden="true"><defs><pattern id="{pid}l" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="8" height="8" fill="#fff"/><rect width="4" height="8" fill="{COL[1]}"/></pattern></defs><rect x="1" y="1" width="24" height="14" fill="{COL[0] if k == 0 else 'url(#' + pid + 'l)'}" stroke="{COL[k]}" stroke-width="1.5"/></svg>{nom} ({"lisa" if k == 0 else "rayada"})</li>' for k, (nom, _) in enumerate(series))
    desc = _desc("Gráfica de doble barra", titulo, cats, [(f"{n} ({'lisa' if k == 0 else 'rayada'})", v) for k, (n, v) in enumerate(series)], ejeY, dec)
    svg = f'<svg viewBox="0 0 {ancho} {alto}" role="img" aria-label="{H.escape(desc)}" style="width:100%;min-width:540px;max-width:{ancho}px;height:auto;display:block;margin:6px auto;">{"".join(g)}</svg>'
    pie = f'<p class="fuente">{fuente}</p>' if fuente else ""
    tab = _tabla_datos(titulo, cats, series, nc or ejeX or "Categoría", unidad, dec) if tabla else ""
    return f'<figure class="figura grafica"><figcaption class="graf-tit">{titulo}</figcaption><ul class="leyenda-graf" aria-label="Leyenda">{ley}</ul><div class=\"graf-scroll\" tabindex=\"0\" role=\"group\" aria-label=\"Gráfica (deslice a los lados si no cabe)\">{svg}</div><p class="graf-hint">Si la gráfica no cabe en la pantalla, deslícela hacia los lados.</p>{pie}{tab}</figure>'


def lineas(titulo, cats, series, ymin, ymax, paso, ejeY, ejeX="", dec=None, unidad="", nc="", fuente="",
           tabla=True, valores=True, ancho=620, alto=350, xs=None):
    """series: [(nombre, [valores])]: la primera continua con círculos, la segunda discontinua con cuadrados."""
    L, R, T, B = 62, 18, 26, 52 if ejeX else 34
    g, Y = _marco(ancho, alto, L, R, T, B, ymin, ymax, paso, ejeY, dec)
    n = len(cats)
    gw = (ancho - L - R) / n
    if xs:
        pad = 22
        X = lambda i: L + pad + (xs[i] - xs[0]) / (xs[-1] - xs[0]) * (ancho - L - R - 2 * pad)
    else:
        X = lambda i: L + i * gw + gw / 2
    for i, c in enumerate(cats):
        g.append(f'<text x="{X(i):.1f}" y="{alto - B + 19}" text-anchor="middle" font-size="13" fill="#1a2330">{c}</text>')
    dash = ["", ' stroke-dasharray="9 5"', ' stroke-dasharray="2 5"']
    for k, (_, v) in enumerate(series):
        pts = " ".join(f"{X(i):.1f},{Y(y):.1f}" for i, y in enumerate(v))
        g.append(f'<polyline points="{pts}" fill="none" stroke="{COL[k]}" stroke-width="3"{dash[k]}/>')
        for i, y in enumerate(v):
            if k == 0:
                g.append(f'<circle cx="{X(i):.1f}" cy="{Y(y):.1f}" r="5" fill="{COL[0]}"/>')
            elif k == 1:
                g.append(f'<rect x="{X(i) - 5:.1f}" y="{Y(y) - 5:.1f}" width="10" height="10" fill="{COL[1]}"/>')
            else:
                g.append(f'<path d="M{X(i):.1f} {Y(y) - 6:.1f} l6 6 l-6 6 l-6 -6z" fill="{COL[2]}"/>')
    if valores and len(series) == 2:
        a, b = series[0][1], series[1][1]
        for i in range(n):
            if a[i] == b[i]:
                g.append(f'<text x="{X(i):.1f}" y="{Y(a[i]) - 10:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="#1a2330">{_f(a[i], dec)}</text>')
                continue
            for k, v in enumerate((a, b)):
                arriba = v[i] > (b if k == 0 else a)[i]
                y = Y(v[i]) - 10 if arriba else Y(v[i]) + 20
                g.append(f'<text x="{X(i):.1f}" y="{y:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="{COL[k]}">{_f(v[i], dec)}</text>')
    if ejeX:
        g.append(f'<text x="{(ancho - R + L) / 2:.1f}" y="{alto - 8}" text-anchor="middle" font-size="13" font-weight="700" fill="#1a2330">{ejeX}</text>')
    trazo = ["continua, ●", "discontinua, ■", "punteada, ◆"]
    mk = ['<circle cx="17" cy="8" r="4.5" fill="{c}"/>', '<rect x="12.5" y="3.5" width="9" height="9" fill="{c}"/>', '<path d="M17 2 l6 6 l-6 6 l-6 -6z" fill="{c}"/>']
    ley = "".join(f'<li><svg width="34" height="16" aria-hidden="true"><line x1="1" x2="33" y1="8" y2="8" stroke="{COL[k]}" stroke-width="3"{dash[k]}/>{mk[k].format(c=COL[k])}</svg>{nom} ({trazo[k]})</li>' for k, (nom, _) in enumerate(series))
    desc = _desc("Gráfica de líneas", titulo, cats, [(f"{n} ({trazo[k].split(',')[0]})", v) for k, (n, v) in enumerate(series)], ejeY, dec)
    svg = f'<svg viewBox="0 0 {ancho} {alto}" role="img" aria-label="{H.escape(desc)}" style="width:100%;min-width:540px;max-width:{ancho}px;height:auto;display:block;margin:6px auto;">{"".join(g)}</svg>'
    pie = f'<p class="fuente">{fuente}</p>' if fuente else ""
    tab = _tabla_datos(titulo, cats, series, nc or ejeX or "Categoría", unidad, dec) if tabla else ""
    return f'<figure class="figura grafica"><figcaption class="graf-tit">{titulo}</figcaption><ul class="leyenda-graf" aria-label="Leyenda">{ley}</ul><div class=\"graf-scroll\" tabindex=\"0\" role=\"group\" aria-label=\"Gráfica (deslice a los lados si no cabe)\">{svg}</div><p class="graf-hint">Si la gráfica no cabe en la pantalla, deslícela hacia los lados.</p>{pie}{tab}</figure>'


def barras(titulo, cats, vals, ymax, paso, ejeY, ejeX="", ymin=0, fmt=None, nc="", fuente="", unidad="", ancho=620, alto=340, tabla=True):
    """Gráfica de barras de una sola serie. cats puede llevar «|» para partir el rótulo en dos líneas."""
    L, R, T, B = 66, 14, 22, 58 if ejeX else 44
    g, Y = _marco(ancho, alto, L, R, T, B, ymin, ymax, paso, ejeY, None)
    n = len(cats)
    gw = (ancho - L - R) / n
    bw = min(gw * 0.6, 70)
    fmt = fmt or (lambda v: _f(v))
    for i, c in enumerate(cats):
        x = L + i * gw + gw / 2
        g.append(f'<rect x="{x - bw / 2:.1f}" y="{Y(vals[i]):.1f}" width="{bw:.1f}" height="{Y(ymin) - Y(vals[i]):.1f}" fill="{COL[0]}"/>'
                 f'<text x="{x:.1f}" y="{Y(vals[i]) - 6:.1f}" text-anchor="middle" font-size="13" font-weight="700" fill="#1a2330">{fmt(vals[i])}</text>')
        partes = c.split("|")
        g.append("".join(f'<text x="{x:.1f}" y="{alto - B + 18 + j * 15}" text-anchor="middle" font-size="12.5" fill="#1a2330">{p}</text>' for j, p in enumerate(partes)))
    if ejeX:
        g.append(f'<text x="{(ancho - R + L) / 2:.1f}" y="{alto - 6}" text-anchor="middle" font-size="13" font-weight="700" fill="#1a2330">{ejeX}</text>')
    limpio = [c.replace("|", " ") for c in cats]
    desc = f"Gráfica de barras: {titulo}. Eje vertical: {ejeY}. " + "; ".join(f"{c}, {fmt(v)}" for c, v in zip(limpio, vals)) + "."
    svg = f'<svg viewBox="0 0 {ancho} {alto}" role="img" aria-label="{H.escape(desc)}" style="width:100%;min-width:540px;max-width:{ancho}px;height:auto;display:block;margin:6px auto;">{"".join(g)}</svg>'
    pie = f'<p class="fuente">{fuente}</p>' if fuente else ""
    tab = _tabla_datos(titulo, limpio, [(ejeY, vals)], nc or "Categoría", unidad, None) if tabla else ""
    return (f'<figure class="figura grafica"><figcaption class="graf-tit">{titulo}</figcaption><div class="graf-scroll" tabindex="0" role="group" aria-label="Gráfica (deslice a los lados si no cabe)">{svg}</div>'
            f'<p class="graf-hint">Si la gráfica no cabe en la pantalla, deslícela hacia los lados.</p>{pie}{tab}</figure>')
