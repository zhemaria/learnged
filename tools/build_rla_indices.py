# -*- coding: utf-8 -*-
"""Reasoning through language arts, English path: the index page of each level.

  rla/level-N/index.html   the eight topics of the level and their lessons

A lesson link appears only when its page exists, so run this script again after each new lesson.
Then run tools/build_planes.py, tools/build_portada.py and pon_inicio() from tools/build_indices.py.
Use: python3 tools/build_rla_indices.py
"""
import html, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_planes as P
import build_leng_indices as BL
import leng_en as LN

e = html.escape
RAIZ = P.RAIZ


def index_level(n):
    name, topics = LN.LEVELS[n]
    lessons = LN.LESSONS[n]
    base = f"rla/level-{n}"
    done = [k for k in lessons if os.path.exists(os.path.join(RAIZ, base, f"lesson-{k}.html"))]
    c = [f"<h1>Language arts · Level {n}: {e(name)}</h1>",
         f'<p class="intro">{len(lessons)} lessons in 8 topics, in English. Each lesson has its own practice page. It is best to go in order.</p>']
    if n == 1:
        c.append('<div class="empiece"><img src="/img/leo-saludo.svg" alt=""><p><strong>Who is this for?</strong> Adults who understand spoken English and want to read and write it better. '
                 'The <strong>🔊 Voice</strong> button at the top of each lesson reads the page out loud. If you are still learning English, you can take the GED in Spanish: '
                 '<a href="/es/artes-del-lenguaje/" lang="es">Artes del lenguaje en español</a>.</p></div>')
    if len(done) < len(lessons):
        c.append(P.estado("en", f"<strong>In preparation.</strong> {len(done)} of the {len(lessons)} lessons are ready; the others will be published topic by topic."))
    c.append(P.indice("en", [(f"topic-{k}", f"Topic {k}") for k in topics]))
    for k, tt in topics.items():
        items = []
        for cl, tl in lessons.items():
            if int(cl.split("-")[0]) != k:
                continue
            num = cl.replace("-", ".")
            if cl in done:
                items.append(f'<li><span class="n">{num}</span><a class="lec" href="lesson-{cl}.html">{e(tl)}</a> <a class="prac" href="practice-{cl}.html">Practice</a></li>')
            else:
                items.append(f'<li><span class="n">{num}</span><span class="pronto">{e(tl)}</span></li>')
        c.append(P.bloque(f"topic-{k}", f"Topic {k} · {e(tt)}", f'<ul class="lecciones">{"".join(items)}</ul>', "en"))
    c.append('<p><a href="/rla/ged-standards.html">GED® and CCR standards for language arts</a> · <a href="/rla/">Course plan</a></p>')
    return "".join(c)


def write(path, title, body, crumbs):
    s = P.pagina("en", title, "/" + os.path.dirname(path) + "/", "/es/artes-del-lenguaje/", body, crumbs[-1][1])
    s = s.replace("</head>", BL.CSS.replace("#eaf4fa", "#e8eefc").replace("#b9d7ea", "#c7d5f7") + '\n<link rel="stylesheet" href="/rla/rla.css">\n</head>', 1)
    s = s.replace("built by tools/build_planes.py", "built by tools/build_rla_indices.py")
    s = s.replace("</body>", '<script src="/rla/leng.js"></script>\n</body>', 1)
    steps = "".join(f'<a href="{u}">{e(t)}</a> <span aria-hidden="true">›</span> ' for u, t in crumbs[:-1])
    s = s.replace('<span aria-hidden="true">›</span> <span aria-current="page">', f'<span aria-hidden="true">›</span> {steps}<span aria-current="page">', 1)
    p = os.path.join(RAIZ, path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(s)
    print("ok", path)


def main():
    for n in LN.LESSONS:
        write(f"rla/level-{n}/index.html", f"Language arts · Level {n}", index_level(n), [("/rla/", "Language arts"), (None, f"Level {n}")])


if __name__ == "__main__":
    main()
