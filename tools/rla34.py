# -*- coding: utf-8 -*-
"""Short helpers for the builders of Levels 3 and 4 of the English RLA path (tools/build_rla3_T_N.py, build_rla4_T_N.py).

  mc(items, pista)            multiple-choice bank: items are (question, right, [wrong, ...], explanation)
  sort(title, intro, groups, pieces)   one sorting exercise: pieces are (text, group index, why)
  gaps(parts, exp, pista)     one drop-down exercise: parts mix text and (right, [wrong, ...]) tuples
  order(title, intro, steps)  one put-in-order exercise
  practice(N, mods)           practice page: mods are (anchor, title, intro, kind, data), kind in om / sort / gaps / order
  text(paragraphs, source)    a reading passage with a read-aloud button and its source line
  final_bank(level, malo)     the quiz questions of every lesson of a level (for the final check)
  final_practice(level, bank, next_html)   the final-check page, same engine as Level 2
Use with:  import leng_en as LN; from leng_en import C; import rla34 as K
"""
import os, sys, random, json, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_en as LN
import leng_es as LE
from leng_en import C


def mc(items, pista=None, en_orden=False):
    out = []
    for it in items:
        q, ok, wrong, exp = it[:4]
        d = {"enun": q, "ops": [ok] + list(wrong), "ok": 0, "exp": exp}
        p = it[4] if len(it) > 4 else pista
        if p:
            d["pista"] = p
        if en_orden:
            d["enOrden"] = True
        out.append(d)
    return out


def labels(items, groups, pista=None):
    """Bank where every question has the same fixed options (shown in order): items are (question, group index, explanation)."""
    out = []
    for q, k, exp in items:
        d = {"enun": q, "ops": list(groups), "ok": k, "enOrden": True, "exp": exp}
        if pista:
            d["pista"] = pista
        out.append(d)
    return out


def sort(title, intro, groups, pieces, extra=""):
    return {"titulo": title, "intro": intro, "grupos": list(groups), "piezas": [{"t": t, "v": v, **({"por": w} if w else {})} for t, v, w in pieces], "extra": extra}


def gaps(parts, exp, pista=None):
    out, r = [], random.Random(str(parts))
    for p in parts:
        if isinstance(p, str):
            out.append(p)
        else:
            ok, wrong = p
            ops = [ok] + list(wrong)
            r.shuffle(ops)
            out.append({"ops": ops, "ok": ops.index(ok)})
    d = {"partes": out, "exp": exp}
    if pista:
        d["pista"] = pista
    return d


def order(title, intro, steps, general="Read the steps again and think about what must happen first."):
    ini = list(range(len(steps)))
    r = random.Random(title)
    while ini == sorted(ini):
        r.shuffle(ini)
    return {"titulo": title, "intro": intro, "pasos": steps, "inicio": ini, "cons": {}, "general": general}


KINDS = {"om": (C.om, "creaBanco"), "sort": (C.clasifica, "creaClasifica"), "gaps": (C.huecos, "creaHuecos"), "order": (C.orden, "creaOrden")}


def practice(N, mods, meta=None):
    html_mods, js = [], ""
    for i, (anchor, title, intro, kind, data) in enumerate(mods, 1):
        maker, fn = KINDS[kind]
        html_mods.append((anchor, title, maker(f"m{i}", intro)))
        js += C.js_datos(f"D{i}", data) + f'{fn}("m{i}", D{i});\n'
    meta = meta or f"{len(mods)} activities · the exercises change every time · two tries on each one"
    return C.pagina_practica(N, LN.title(N), meta, html_mods, js)


def text(paragraphs, source=None, title=None):
    if isinstance(paragraphs, str):
        paragraphs = [paragraphs]
    head = f"<p><strong>{title}</strong></p>" if title else ""
    body = "".join(p if p.lstrip().startswith("<") else f"<p>{p}</p>" for p in paragraphs)
    src = f'<p class="nota-fina">{source}</p>' if source else ""
    return f'<div class="texto-lectura">{head}{body}</div>{src}'


def ok_bad(good, bad, note=None):
    n = f"<p>{note}</p>" if note else ""
    return (f'<p class="oracion-ej" style="background:#fff8e1">✗ {bad}</p>'
            f'<p class="oracion-ej" style="background:#e8f5e9">✓ {good}</p>{n}')


# ---------------------------------------------------------------- final check
def final_bank(level, malo, last="8-3"):
    cap, orig = [], LE._quiz_original

    def capture(items):
        cap.extend(items)
        return orig(items)
    out = []
    for t in range(1, 9):
        for n in range(1, 4):
            if f"{t}-{n}" == last:
                continue
            try:
                m = importlib.import_module(f"build_rla{level}_{t}_{n}")
            except ModuleNotFoundError:
                continue
            LN.level(level)
            cap.clear()
            before = C.quiz_html
            C.quiz_html = capture
            try:
                m.lesson()
            finally:
                C.quiz_html = before
            for q, ops, ok, hints, sol in cap:
                if any(x in q for x in malo):
                    continue
                out.append({"t": t, "l": f"{t}-{n}", "q": q, "o": list(ops), "c": ok, "s": sol})
    LN.level(level)
    return out


def final_practice(level, B, after):
    """Reuse the Level 2 final-check page (build_rla2_8_3.practice) for another level."""
    import build_rla2_8_3 as F2
    LN.level(level)
    keep = (LN.LEVELS[2], LN.LESSONS[2], F2.bank)
    LN.LEVELS[2], LN.LESSONS[2], F2.bank = LN.LEVELS[level], LN.LESSONS[level], (lambda: B)
    try:
        html = F2.practice()
    finally:
        LN.LEVELS[2], LN.LESSONS[2], F2.bank = keep
    html = html.replace("Level 2 final check", f"Level {level} final check")
    html = html.replace("You have mastered Level 2!</strong> You are ready for Level 3.", f"You have mastered Level {level}!</strong> {after}")
    return html
