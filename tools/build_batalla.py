# -*- coding: utf-8 -*-
"""LearnGED · Batalla naval cartesiana / Coordinate Battleship (un solo archivo bilingüe: ?lang=en o ?lang=es).

Parte de la «Batalla Naval Cartesiana» de GEDparaHispanos (zhemaria.github.io/artes-del-lenguaje/juegos), de la que conserva los
sonidos (tools/juegos_src/batalla_sonidos.js, copia literal). El juego se rehízo para que practique de verdad la destreza del GED:
  · Leer las coordenadas: los barcos se ven y solo se dispara escribiendo el par ordenado (en el original bastaba con hacer clic);
  · Ubicar el punto: el radar da un par y hay que hacer clic en su casilla;
  · Batalla clásica: los barcos están ocultos.
Cuando el alumno se equivoca, el juego reconoce los errores típicos (x e y cambiadas, signo de x, signo de y) y da la pista; al final
resume esos errores. Tablero de −5 a 5 o de −10 a 10. Colores, fuentes y Leo de LearnGED; avisos dentro de la página.
Fuente: tools/juegos_src/batalla.html · Salida: math/level-4/coordinate-battleship.html
"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "tools", "juegos_src")


def main():
    s = open(os.path.join(SRC, "batalla.html"), encoding="utf-8").read()
    son = open(os.path.join(SRC, "batalla_sonidos.js"), encoding="utf-8").read()
    assert "/*__SONIDOS__*/" in s
    s = s.replace("/*__SONIDOS__*/", "// Sonidos de la Batalla Naval Cartesiana de GEDparaHispanos (Web Audio, sin archivos)\n" + son)
    out = os.path.join(ROOT, "math", "level-4", "coordinate-battleship.html")
    open(out, "w", encoding="utf-8").write(s)
    print("ok", os.path.relpath(out, ROOT))


if __name__ == "__main__":
    main()
