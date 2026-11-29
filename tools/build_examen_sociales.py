# -*- coding: utf-8 -*-
"""LearnGED · Examen de práctica de Estudios Sociales (español), traído de GEDparaHispanos.

Fuente: tools/examen_src/sociales.html, copia de zhemaria/examen/sociales/index.html (35 preguntas, 70 minutos, informe con la lección
de cada error, código de grupo y envío por correo con el bloque GED-DATOS que lee el procesador de grupo). Este builder solo cambia:
  · la marca (LearnGED) y EmailJS local (/js/email.min.js);
  · los enlaces del informe: cada pregunta remite a la lección de Estudios Sociales de LearnGED (es/estudios-sociales/leccion-T-N.html);
  · los números del banco al estilo del examen GED (punto decimal, coma de miles);
  · el trato: tú en todo el examen, porque recrea el examen oficial (decisión del prof. Fernández, 29-11-2026);
  · la calculadora TI-30XS de LearnGED (el examen oficial de Estudios Sociales la permite; no da hoja de fórmulas);
  · el «modo GED» (tools/examen_ged_b.py): la pantalla del examen oficial con los colores de LearnGED.
Salida: es/estudios-sociales/examen.html
Uso: python3 tools/build_examen_sociales.py
"""
import re
import examen_port as P
import examen_ged_b


def main():
    s = P.leer("sociales.html")
    tit = P.titulos("es/estudios-sociales/index.html")
    # 1. Lecciones del informe → LearnGED
    def lec(m):
        k = m.group(1)
        return f'"{k}":{{t:"{tit[k.replace(".", "-")]}", f:"leccion-{k.replace(".", "-")}.html"}}'
    s, n = re.subn(r'"(\d\.\d)":\{t:"[^"]*", f:"soc-\d-\d\.html"\}', lec, s)
    assert n == 22, n
    s = s.replace('const CURSO = "https://zhemaria.github.io/sociales/";', 'const CURSO = "/es/estudios-sociales/";')
    s = s.replace('target="_blank" rel="noopener">📘 Lección', 'target="_blank" rel="noopener">📘 Lección')
    # 2. Números al estilo GED
    s = P.numeros_eeuu(s, "const questions = [", "\n      ];")
    # 3. Tú en todo el examen
    for a, b in [("Responda las 35 preguntas, puede volver atrás\n            y cambiar lo que quiera mientras dure el tiempo, y al finalizar recibirá",
                  "Responde las 35 preguntas, puedes volver atrás\n            y cambiar lo que quieras mientras dure el tiempo, y al finalizar recibirás"),
                 ("No podr\\u00e1 volver a cambiar respuestas.", "No podr\\u00e1s volver a cambiar respuestas."),
                 ('<button class="start-button" onclick="startExam()">Comenzar Examen</button>', '<button class="start-button" onclick="startExam()">Comenzar el examen</button>')]:
        assert a in s, a
        s = s.replace(a, b)
    # 4. Marca, correo local, calculadora, 9999
    s = P.marca(s, "es", "#1e3a5f", calculadora=True)
    s = P.grupo_9999(s)
    s = P.tema_learnged(s)
    s = s.replace("<title>Examen de Estudios Sociales GED - Enfoque DOK 2/3</title>", "<title>Examen de práctica de Estudios Sociales GED — LearnGED</title>", 1)
    # 5. Modo GED
    s, pantalla = examen_ged_b.aplicar(s, "Estudios Sociales", calculadora=True, formulas=False, lang="es", fin="entregarExamen")
    a = '<p><strong>⏱️ Duración:</strong> 70 minutos | <strong>📝 Preguntas:</strong> 35</p>'
    assert a in s
    s = s.replace(a, a + '\n            <ul style="text-align:left;margin:12px 0">\n' + pantalla + '            </ul>', 1)
    a = '<h1 class="start-title">'
    s = s.replace(a, '<p style="margin:0 0 6px;font-weight:700"><a href="/es/" style="color:#1E3A5F">LearnGED</a> · <a href="/es/estudios-sociales/" style="color:#1E3A5F">Curso de Estudios Sociales</a></p>\n        ' + a, 1)
    P.escribir("es/estudios-sociales/examen.html", s)


if __name__ == "__main__":
    main()
