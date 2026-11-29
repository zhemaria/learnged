# -*- coding: utf-8 -*-
"""LearnGED · traducción de los exámenes de práctica por segmentos (español → inglés).

Localiza en un HTML los trozos de texto visibles: el texto entre etiquetas, los atributos que se leen (aria-label, placeholder, title,
alt, content de meta description) y, dentro de los <script>, el texto de las cadenas de JavaScript (y el de las etiquetas HTML que esas
cadenas contienen). No toca comentarios, CSS, nombres de funciones ni claves de una sola palabra sin acentos.
Cada segmento se traduce con un diccionario JSON {español: inglés} guardado en tools/examen_src/en/<nombre>.json; el mismo texto se
traduce igual en todo el archivo, así que las claves que coinciden con lo que se muestra (temas, destrezas) siguen casando.
Uso:
  python3 tools/traduce.py pendientes sociales.html [n]   → lista los segmentos sin traducir (JSON), n como máximo
  from traduce import traducir;  html_en = traducir(html_es, dic)
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LETRA = re.compile(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ¿¡]")
ESP = re.compile(r"[áéíóúüñÁÉÍÓÚÜÑ¿¡]")
ATRS = re.compile(r'\b(aria-label|placeholder|title|alt|data-tip)="([^"]*)"')
# palabras que, solas, son código y no texto
CODIGO = re.compile(r"^[a-z][a-zA-Z0-9]*$|^[a-z0-9]+(-[a-z0-9]+)+$|^[A-Z0-9_]+$|^[#.]?[\w-]+\.(html|js|css|png|jpg|svg)$")


def _es_texto(t, en_js):
    t = t.strip()
    if not t or not LETRA.search(t):
        return False
    if re.match(r"^(https?:|mailto:|data:|/|\.\./|#)", t):
        return False
    if " " not in t and not ESP.search(t):
        if en_js:
            return False            # una palabra sin acento en JS suele ser una clave o un valor de código
        if CODIGO.match(t):
            return False
    if en_js and re.match(r"^[\w.-]+(\s*[,;:]\s*[\w.-]+)*$", t) and not ESP.search(t) and " " not in t:
        return False
    if re.search(r"[{};]\s*$|^\s*[.#]?[\w-]+\s*\{|=>|\bfunction\b|document\.|\bvar\b|\bconst\b", t):
        return False
    return True


def _trozos_html(s, a, b, en_js, out):
    """Texto entre etiquetas y atributos legibles en s[a:b] (que puede ser el contenido de una cadena JS)."""
    seg = s[a:b]
    pos = 0
    for m in re.finditer(r"<[^<>]*>", seg):
        _texto(s, a + pos, a + m.start(), en_js, out)
        for at in ATRS.finditer(m.group(0)):
            ini = a + m.start() + at.start(2)
            fin = ini + len(at.group(2))
            if _es_texto(at.group(2), False):
                out.append((ini, fin))
        pos = m.end()
    _texto(s, a + pos, b, en_js, out)


def _texto(s, a, b, en_js, out):
    t = s[a:b]
    if not t.strip():
        return
    # separa las entidades al borde y deja el texto central
    # restos de etiquetas cortadas dentro de una cadena JS («\">Área», «<a href=\"»): solo cuenta lo que queda fuera
    if ">" in t:
        k = t.rindex(">") + 1
        a, t = a + k, t[k:]
    if "<" in t:
        k = t.index("<")
        b, t = a + k, t[:k]
    if not t.strip() or re.search(r'[\w-]=\\?"|^\s*\\?"\s*[\w-]+=|^\s*\\?"\s*$', t):
        return
    izq = len(t) - len(t.lstrip())
    der = len(t) - len(t.rstrip())
    ini, fin = a + izq, b - der
    # una palabra suelta en JS que se concatena con otras («"Quedan " + n») es texto, no una clave
    pegada = en_js and t != t.strip() and re.match(r"^[A-Za-zÁÉÍÓÚÑáéíóúñ¿¡]+[.,:;!?]?$", t.strip())
    if pegada or _es_texto(s[ini:fin], en_js and "<" not in s[a:b]):
        out.append((ini, fin))


def _js(s, a, b, out):
    """Recorre el código JS de s[a:b] y procesa el contenido de sus cadenas."""
    i = a
    prev = ""
    while i < b:
        c = s[i]
        if c == "/" and s[i + 1:i + 2] == "/":
            i = s.find("\n", i)
            i = b if i < 0 else i
            continue
        if c == "/" and s[i + 1:i + 2] == "*":
            i = s.find("*/", i) + 2
            continue
        if c == "/" and prev in "=(,:[!&|?{};+-*%<>~^" + "\n":
            j = i + 1
            while j < b and s[j] != "/":
                j += 2 if s[j] == "\\" else 1
                if s[j:j + 1] == "\n":
                    break
            if s[j:j + 1] == "/":
                i = j + 1
                while i < b and s[i].isalpha():
                    i += 1
                prev = "/"
                continue
        if c in "\"'":
            j = i + 1
            while j < b and s[j] != c:
                if s[j] == "\\":
                    j += 1
                elif s[j] == "\n":
                    break
                j += 1
            _cadena(s, i + 1, j, out, c)
            i = j + 1
            prev = "a"
            continue
        if c == "`":
            j = i + 1
            ini = j
            while j < b and s[j] != "`":
                if s[j] == "\\":
                    j += 2
                    continue
                if s[j:j + 2] == "${":
                    _cadena(s, ini, j, out, "`")
                    prof, k = 1, j + 2
                    while k < b and prof:
                        if s[k] == "{":
                            prof += 1
                        elif s[k] == "}":
                            prof -= 1
                        elif s[k] in "\"'`":   # cadenas dentro de la expresión
                            q = s[k]
                            k += 1
                            while k < b and s[k] != q:
                                k += 2 if s[k] == "\\" else 1
                        k += 1
                    _js(s, j + 2, k - 1, out)
                    j = k
                    ini = j
                    continue
                j += 1
            _cadena(s, ini, j, out, "`")
            i = j + 1
            prev = "a"
            continue
        if not c.isspace():
            prev = c
        i += 1


COMILLA = {}   # (inicio, fin) del segmento → comilla de la cadena JS que lo contiene


def _cadena(s, a, b, out, q=None):
    if a >= b:
        return
    n0 = len(out)
    if "<" in s[a:b] and re.search(r"<[a-zA-Z/!]", s[a:b]):
        _trozos_html(s, a, b, False, out)   # el texto entre etiquetas se muestra, aunque esté dentro de una cadena JS
    else:
        _texto(s, a, b, True, out)
    for seg in out[n0:]:
        COMILLA[seg] = q


def segmentos(s):
    """Lista ordenada de (inicio, fin) de los segmentos traducibles."""
    out = []
    COMILLA.clear()
    pos = 0
    for m in re.finditer(r"<(script|style)\b[^>]*>(.*?)</\1>", s, re.S | re.I):
        _trozos_html(s, pos, m.start(), False, out)
        # la etiqueta de apertura puede llevar atributos legibles
        if m.group(1).lower() == "script":
            _js(s, m.start(2), m.end(2), out)
        pos = m.end()
    _trozos_html(s, pos, len(s), False, out)
    # <title> y meta description
    for m in re.finditer(r'<meta name="description" content="([^"]*)"', s):
        out.append((m.start(1), m.end(1)))
    out = sorted(set(out))
    return [(a, b) for a, b in out if b > a]


def pendientes(s, dic):
    vistos, lista = set(), []
    for a, b in segmentos(s):
        t = s[a:b]
        if t not in dic and t not in vistos:
            vistos.add(t)
            lista.append(t)
    return lista


def traducir(s, dic, estricto=True):
    """Devuelve s con cada segmento traducido. Con estricto, falla si queda alguno sin traducir."""
    faltan = []
    partes, ult = [], 0
    for a, b in segmentos(s):
        t = s[a:b]
        if t in dic:
            v = dic[t]
            q = COMILLA.get((a, b))
            if q in ("'", '"'):
                v = re.sub(r"(?<!\\)" + q, "\\" + q, v)      # una comilla del texto no puede cerrar la cadena JS
            elif q == "`":
                v = v.replace("`", "\\`").replace("${", "\\${")
            partes.append(s[ult:a] + v)
            ult = b
        else:
            faltan.append(t)
    partes.append(s[ult:])
    out = "".join(partes)
    # claves «=palabra»: cadenas JS de una sola palabra que sí se muestran (opciones de menús, rótulos)
    for k, v in dic.items():
        if k.startswith("="):
            out = out.replace('"' + k[1:] + '"', '"' + v + '"').replace("'" + k[1:] + "'", "'" + v + "'")
        elif k.startswith("~"):          # «~texto»: sustitución literal de un trozo que el analizador no aísla
            out = out.replace(k[1:], v)
    if estricto and faltan:
        raise SystemExit(f"faltan {len(faltan)} segmentos, p. ej.: {faltan[:5]}")
    return out


def cargar(nombre):
    """Une todos los lotes tools/examen_src/en/<nombre>.*.json (cada lote es un objeto {español: inglés})."""
    import glob
    base = nombre.replace(".html", "")
    dic = {}
    for ruta in sorted(glob.glob(os.path.join(ROOT, "tools", "examen_src", "en", base + ".*.json"))):
        dic.update(json.load(open(ruta, encoding="utf-8")))
    return dic


if __name__ == "__main__":
    if sys.argv[1] == "pendientes":
        nombre = sys.argv[2]
        s = open(os.path.join(ROOT, "tools", "examen_src", nombre), encoding="utf-8").read()
        lista = pendientes(s, cargar(nombre))
        n = int(sys.argv[3]) if len(sys.argv) > 3 else len(lista)
        ini = int(sys.argv[4]) if len(sys.argv) > 4 else 0
        for k, t in enumerate(lista[ini:ini + n], ini):
            print(json.dumps(t, ensure_ascii=False))
        print(f"// {len(lista)} pendientes, {sum(len(x) for x in lista)} caracteres", file=sys.stderr)
