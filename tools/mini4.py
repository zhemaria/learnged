# -*- coding: utf-8 -*-
"""Minigráficas SVG (barras o líneas) para enunciados y opciones del Nivel 4 de Artes del lenguaje."""
import html as H
import math


def _n(v):
    return f"{v:g}"


def mini(t, et, v, u="", tipo="barras", ymin=0, ymax=None, sin_titulo=False):
    W, Hh, x0, x1, y0 = 340, 200, 44, 328, 160
    y1 = 14 if sin_titulo else 34
    ymax = ymax or max(v) * 1.1
    bruto = (ymax - ymin) / 4
    mag = 10 ** math.floor(math.log10(bruto))
    nrm = bruto / mag
    paso_y = (1 if nrm <= 1 else 2 if nrm <= 2 else 2.5 if nrm <= 2.5 else 5 if nrm <= 5 else 10) * mag
    nm = math.ceil((ymax - ymin) / paso_y - 1e-9)
    ymax = ymin + nm * paso_y
    Y = lambda val: y0 - ((val - ymin) / (ymax - ymin)) * (y0 - y1)
    n = len(v)
    paso = (x1 - x0) / n
    X = lambda i: x0 + paso * i + paso / 2
    desc = (("Gráfica sin título" if sin_titulo else t) + ". " + ("Gráfica de líneas" if tipo == "lineas" else "Gráfica de barras") + ". "
            + "; ".join(f"{e}: {_n(val)}{(' ' + u) if u else ''}" for e, val in zip(et, v)) + f". El eje vertical empieza en {_n(ymin)}.")
    s = [f'<svg class="minig" viewBox="0 0 {W} {Hh}" role="img" aria-label="{H.escape(desc)}">']
    if not sin_titulo:
        s.append(f'<text x="{W / 2}" y="18" text-anchor="middle" font-size="13" font-weight="700" fill="#1a2332">{t}</text>')
    for k in range(nm + 1):
        val = ymin + paso_y * k
        yy = Y(val)
        s.append(f'<line x1="{x0}" x2="{x1}" y1="{yy:.1f}" y2="{yy:.1f}" stroke="#e1e6eb"/><text x="{x0 - 5}" y="{yy + 4:.1f}" text-anchor="end" font-size="10.5" fill="#333">{_n(round(val, 1))}</text>')
    s.append(f'<line x1="{x0}" x2="{x1}" y1="{y0}" y2="{y0}" stroke="#555"/>')
    if tipo == "lineas":
        s.append('<polyline points="' + " ".join(f"{X(i):.1f},{Y(val):.1f}" for i, val in enumerate(v)) + '" fill="none" stroke="#b91c1c" stroke-width="2.5"/>')
        s += [f'<circle cx="{X(i):.1f}" cy="{Y(val):.1f}" r="4" fill="#b91c1c" stroke="#fff" stroke-width="1.5"/>' for i, val in enumerate(v)]
    else:
        bw = min(40, paso * 0.6)
        for i, val in enumerate(v):
            top = Y(val)
            s.append(f'<rect x="{X(i) - bw / 2:.1f}" y="{top:.1f}" width="{bw:.1f}" height="{y0 - top:.1f}" rx="3" fill="#b91c1c"/>'
                     f'<text x="{X(i):.1f}" y="{top - 4:.1f}" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1a2332">{_n(val)}</text>')
    s += [f'<text x="{X(i):.1f}" y="{y0 + 15}" text-anchor="middle" font-size="10.5" fill="#333">{e}</text>' for i, e in enumerate(et)]
    if u:
        s.append(f'<text x="{x0}" y="{y0 + 32}" font-size="10.5" fill="#555">Unidad: {u}</text>')
    return "".join(s) + "</svg>"
