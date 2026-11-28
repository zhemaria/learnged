# -*- coding: utf-8 -*-
"""LearnGED · Artes del lenguaje (español) · Nivel 4 · Lección 6.3 · Sintetizar fuentes científicas diversas.
Fuente: clases_leng4/clase_6-3.html (GEDparaHispanos) y gramatica/n4-l6-3.html, adaptadas al marco de LearnGED.
Fuente 1: experimento del prof. José M. Fernández (2026). Fuente 2: texto de la lección basado en J. W. Kimball, Biology,
«16.4C: Etiolation» (LibreTexts, CC BY), consultado en noviembre de 2026. Fuente 3: réplica de ejemplo (grupo y datos inventados).
Uso: python3 tools/build_leng4_6_3.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_es as LE
from leng_es import C
from build_leng2_7_1 import taller
from build_leng3_6_1 import it

LE.nivel(4)
N = "6-3"
KIMBALL = "https://bio.libretexts.org/Bookshelves/Introductory_and_General_Biology/Biology_(Kimball)/16%3A_The_Anatomy_and_Physiology_of_Plants/16.04%3A_Plant_Development_-_Fundamentals/16.4C%3A_Etiolation"


def leccion():
    P = C.Practicas()
    s1 = f"""<p>En la Lección 5.3 sintetizó fuentes sobre una decisión de la ciudad. En ciencia ocurre algo frecuente y desconcertante: <strong>dos experimentos sobre lo mismo dan resultados distintos</strong>. ¿Uno está mal? No necesariamente. Muchas veces las dos fuentes tienen razón, cada una en sus condiciones, y una tercera fuente explica por qué. En esta lección vivirá ese caso con el experimento de la luz, una explicación científica y otro experimento que parece contradecirlo.</p>
<div class="texto-breve"><p><strong>Pregunta:</strong> ¿Qué le pasa a una planta de frijol que crece sin luz, y por qué?</p></div>
{C.tabla("Las tres fuentes de la lección, su tipo y lo que aporta cada una", ["Fuente", "Tipo", "Aporta"],
         [["1 · Experimento del profesor", "Experimento, con gráfica y bitácora", "Datos medidos durante 21 días."],
          ["2 · «¿Por qué se estira una planta en la oscuridad?»", "Texto explicativo", "La explicación biológica: el porqué."],
          ["3 · Réplica de otro grupo", "Experimento, con tabla", "Datos medidos durante 35 días, en otras condiciones."]])}
{C.caja("tip", "Experimentos y textos aportan cosas distintas", "<p>Un experimento dice <strong>qué pasó</strong> en unas condiciones concretas. Un texto explicativo dice <strong>por qué suele pasar</strong>. Para sintetizar necesita los dos.</p>")}
{P("Fuentes 1", "¿Qué aporta un texto explicativo que no aporta un experimento?", ["Datos medidos en un lugar concreto", "La explicación de por qué suele ocurrir algo", "La fecha exacta de cada medición"], 1,
   {0: "Eso lo da el experimento.", 2: "Eso lo da la bitácora."}, "El <strong>porqué</strong>.")}"""

    s2 = f"""<p>Lea las tres fuentes. Hay un punto en que la Fuente 1 y la Fuente 3 parecen decir lo contrario. Encuéntrelo antes de seguir.</p>
<div class="texto-breve"><p><strong>Fuente 1 · Experimento del profesor José M. Fernández (2026) · 21 días</strong></p>
<p>Tres macetas de frijol con la misma agua y el mismo sustrato: A con luz plena, B con poca luz y C en oscuridad. Al día 21, la C era la más alta (18.8&nbsp;cm), pero tenía solo 2 hojas diminutas, era blanca o amarilla y no se sostenía. La bitácora anota que el día 20 estaba «casi sin vida».</p></div>
<div class="texto-breve"><p><strong>Fuente 2 · Texto explicativo · «¿Por qué se estira una planta en la oscuridad?»</strong></p>
<p>Cuando una planta crece sin luz, su tallo se alarga muy deprisa, sus hojas quedan pequeñas y su color es pálido, amarillo o blanco. Este fenómeno se llama <strong>etiolación</strong>. El color se debe a que, sin luz, la planta no fabrica clorofila, el pigmento verde que le permite producir su alimento con la luz del sol.</p>
<p>Estirarse es una estrategia de supervivencia: una semilla que germina bajo la tierra o a la sombra necesita alcanzar la luz cuanto antes. Unas hormonas vegetales, las auxinas, controlan ese alargamiento del tallo. Mientras tanto, la planta vive de las reservas que traía la semilla.</p>
<p>Pero esas reservas se acaban. Si la planta encuentra la luz a tiempo, se vuelve verde y empieza a fabricar su propio alimento. Si no la encuentra, deja de crecer, se debilita y muere.</p>
<p class="fuente">Texto escrito para esta lección a partir de J. W. Kimball, <em>Biology</em>, «<a href="{KIMBALL}" target="_blank" rel="noopener">16.4C: Etiolation</a>» (LibreTexts), que ilustra el fenómeno precisamente con plántulas de frijol. Consultado en noviembre de 2026.</p></div>
<div class="texto-breve"><p><strong>Fuente 3 · Réplica de otro grupo de estudiantes · 35 días</strong></p>
<p>Otro grupo repitió el experimento con frijol, tres macetas y las mismas condiciones de luz, pero en un sótano más frío y midiendo durante 35 días. (Grupo y datos de ejemplo, inventados para esta lección.)</p>
{C.tabla("Altura promedio en centímetros en la réplica", ["Día", "Luz plena", "Poca luz", "Oscuridad"],
         [["7", "3.5", "5.0", "9.0"], ["14", "7.0", "10.5", "15.0"], ["21", "10.0", "14.0", "16.0"], ["28", "13.0", "18.0", "16.0 · plantas dobladas"], ["35", "16.0", "22.0", "16.0 · plantas secas"]])}
<p><strong>Conclusión del grupo:</strong> «La planta en oscuridad no es la que más crece: al final, la de poca luz es la más alta».</p></div>
{P("Discrepancia 1", "¿En qué parecen contradecirse las Fuentes 1 y 3?", ["En si la planta oscura se alarga deprisa al principio", "En qué planta termina siendo la más alta", "En si la planta oscura está sana"], 1,
   {0: "Las dos muestran que sí.", 2: "Las dos muestran que no."}, "Fuente 1: la oscura (18.8 frente a 14.5); Fuente 3: la de poca luz (22 frente a 16).")}"""

    s3 = f"""<p>Como en la Lección 5.3, la matriz pone lo que dice cada fuente sobre las mismas preguntas. Cópiela en su cuaderno y complete las tres celdas marcadas con «?».</p>
{C.tabla("Matriz de síntesis de las tres fuentes sobre las plantas sin luz", ["Pregunta", "Fuente 1 · Profesor", "Fuente 2 · Texto", "Fuente 3 · Réplica"],
         [["¿La planta sin luz se alarga deprisa?", "Sí: 13.5&nbsp;cm el día 10, la más alta.", "Sí: «su tallo se alarga muy deprisa».", "Sí: 15&nbsp;cm el día 14, la más alta."],
          ["¿Está sana?", "No: 2 hojas, blanca, no se sostiene.", "<strong>?</strong>", "No: dobladas el día 28, secas el día 35."],
          ["¿Hasta cuándo crece?", "<strong>?</strong>", "Mientras duran las reservas de la semilla.", "Hasta el día 21, más o menos; después, nada."],
          ["¿Por qué ocurre?", "No lo explica: lo interpreta («buscando el sol»).", "Las auxinas y las reservas de la semilla.", "<strong>?</strong>"]])}
<details class="transc"><summary>Ver las respuestas de las celdas marcadas</summary>
<ul><li><strong>Fuente 2, ¿está sana?:</strong> no; hojas pequeñas, color pálido, sin clorofila, y si no encuentra la luz se debilita y muere.</li>
<li><strong>Fuente 1, ¿hasta cuándo crece?:</strong> hasta el día 21, pero se va frenando: 12.2&nbsp;cm del día 0 al 10, y solo 1.9&nbsp;cm del día 14 al 20.</li>
<li><strong>Fuente 3, ¿por qué?:</strong> no da ninguna explicación; solo datos y una conclusión.</li></ul></details>
{P("Matriz 1", "Según la Fuente 2, ¿por qué deja de crecer la planta sin luz?", ["Porque se le acaban las reservas de la semilla", "Porque recibe demasiada agua", "Porque las auxinas la hacen crecer más rápido"], 0,
   {1: "Todas recibieron la misma agua.", 2: "Las auxinas explican que se alargue, no que se detenga."}, "Vive de las <strong>reservas</strong>, y estas se acaban.")}"""

    s4 = f"""<p><strong>La discrepancia:</strong> la Fuente 1 dice que la planta en oscuridad terminó más alta que la de poca luz (18.8 frente a 14.5&nbsp;cm); la Fuente 3, que terminó más baja (16 frente a 22&nbsp;cm). Antes de decidir quién tiene razón, siga estos pasos:</p>
<ol class="pasos"><li><strong>Precise dónde difieren exactamente.</strong> No difieren en todo: las dos muestran que la planta sin luz se alarga deprisa al principio y que no está sana. Difieren en quién es más alta al final.</li>
<li><strong>Compare las condiciones.</strong> El profesor midió 21 días; la réplica, 35. La réplica estaba en un sótano más frío. ¿Comparan el mismo momento?</li>
<li><strong>Compare en el mismo punto.</strong> El día 21, la réplica da 16.0&nbsp;cm en oscuridad y 14.0 en poca luz: ¡la oscura también era la más alta! Hasta el día 21, las dos fuentes coinciden.</li>
<li><strong>Busque la explicación en una tercera fuente.</strong> La Fuente 2 dice que la planta sin luz vive de las reservas de la semilla y que, cuando se acaban, deja de crecer y muere. Eso explica por qué en la réplica se queda en 16&nbsp;cm y por qué la del profesor se iba frenando y estaba «casi sin vida».</li>
<li><strong>Diga qué queda abierto.</strong> No sabemos si el frío del sótano influyó (las plantas de la réplica crecieron algo menos), ni cuántos días habría tardado en morir la planta del profesor.</li></ol>
{C.caja("tip", "Resultado", "<p>Las dos fuentes de datos tienen razón, cada una en su tiempo de medición. La conclusión del grupo («la planta en oscuridad no es la que más crece») es cierta a los 35 días, pero no a los 21. La discrepancia no se resuelve eligiendo a un ganador, sino <strong>explicando por qué los resultados difieren</strong>.</p>")}
{C.caja("tip", "Si tiene con quién practicar: «Resuelva la discrepancia»", "<p>Una persona defiende la Fuente 1 y la otra la Fuente 3. Después, juntas, usen la Fuente 2 para explicar por qué las dos tienen parte de razón.</p>")}
{P("Resolver 1", "Dos mediciones de la temperatura del agua de un lago dan 18&nbsp;°C y 24&nbsp;°C el mismo día. ¿Qué pregunta ayuda más a resolver la discrepancia?", ["¿Cuál de las dos cifras es mayor?", "¿A qué hora y a qué profundidad se midió cada una?", "¿Cuál de los dos termómetros es más nuevo?"], 1,
   {0: "Ya se sabe; no explica nada.", 2: "No es lo más probable."}, "Las <strong>condiciones</strong> de medición.")}"""

    s5 = f"""<p>Una síntesis científica responde a la pregunta con las tres fuentes, resuelve la discrepancia y dice qué falta saber:</p>
<div class="texto-breve"><p>Las tres fuentes coinciden en que <strong>[lo común]</strong>. Las Fuentes <strong>[x]</strong> y <strong>[y]</strong> difieren en <strong>[la discrepancia]</strong>, pero la diferencia se explica porque <strong>[condición]</strong>, como indica <strong>[fuente]</strong>. Por eso, <strong>[conclusión integrada]</strong>. Queda por saber <strong>[lo abierto]</strong>.</p></div>
<details class="transc"><summary>Ver un ejemplo de síntesis</summary>
<p>Las tres fuentes coinciden en que una planta de frijol sin luz se alarga deprisa al principio, pero no desarrolla hojas ni color verde. El experimento del profesor y la réplica difieren en qué planta termina más alta, pero la diferencia se explica por el tiempo de medición: el día 21 las dos muestran a la planta oscura como la más alta, y solo después, al agotarse las reservas de la semilla, como explica el texto, se detiene y muere. Por eso, la oscuridad produce un crecimiento rápido pero breve y débil, mientras que la luz produce un crecimiento más lento pero sostenido. Queda por saber si el frío del sótano influyó en la réplica.</p></details>
{P("Síntesis 1", "¿Qué síntesis es la mejor respaldada?", ["La réplica demuestra que el experimento del profesor estaba mal hecho", "Sin luz, el frijol se alarga deprisa mientras duran las reservas, y después se detiene", "La oscuridad es lo que más hace crecer al frijol"], 1,
   {0: "El día 21 las dos coinciden.", 2: "Solo es cierto al principio."}, "Usa las tres fuentes y resuelve la discrepancia.")}"""

    s6 = f"""<p>Escriba una síntesis de 5 a 7 oraciones que responda a la pregunta de la sección 1: <strong>¿qué le pasa a una planta de frijol que crece sin luz, y por qué?</strong> Use las tres fuentes, explique la discrepancia con evidencia y termine con lo que queda por saber. No copie el ejemplo de la sección 5.</p>
{taller("4-6-3", "Mi síntesis científica", "Las tres fuentes coinciden en que… Las Fuentes 1 y 3 difieren en…, pero… Por eso,… Queda por saber…", 5, 100,
        ["coinciden", "difieren", "se explica", "queda por saber"], ["Uso datos concretos de las tres fuentes.", "Preciso la discrepancia y comparo en el mismo día.", "La explico con la Fuente 2.", "Termino con lo que queda abierto."])}
<h3>Rúbrica: así se evaluará su síntesis</h3>
{C.tabla("Rúbrica de la síntesis científica: tres criterios en cuatro niveles", ["Criterio", "4 · Excelente", "3 · Bien", "2 · En camino", "1 · Inicial"],
         [["Reúne información de fuentes diversas", "Usa las tres fuentes con datos concretos de cada una", "Usa las tres, una sin datos", "Usa dos fuentes", "Usa una sola"],
          ["Resuelve discrepancias con evidencia", "Precisa la discrepancia, compara en el mismo punto y la explica con la Fuente 2", "Explica la discrepancia sin comparar en el mismo punto", "Elige un «ganador» sin explicar", "No ve la discrepancia"],
          ["Construye una síntesis coherente y respaldada", "Conclusión integrada que ninguna fuente da sola, con lo que queda abierto", "Conclusión integrada sin lo abierto", "Resume cada fuente por separado", "Sin conclusión"]])}
<p><strong>Total:</strong> 12 puntos.</p>"""

    secciones = [("s1", "Una pregunta, tres fuentes", s1), ("s2", "Las tres fuentes", s2), ("s3", "La matriz de síntesis científica", s3),
                 ("s4", "Resolver la discrepancia", s4), ("s5", "Escribir la síntesis", s5), ("s6", "Taller: su síntesis científica", s6)]
    tarea = [("El taller.", "Termine su síntesis y revísela con la rúbrica."),
             ("Una discrepancia real.", "Busque dos noticias sobre un mismo estudio de salud o de alimentación que digan cosas distintas. Anote en qué difieren y qué condición podría explicarlo (la muestra, el tiempo, el lugar, quién lo pagó)."),
             ("La réplica perfecta.", "En cinco oraciones, explique cómo repetiría el experimento de la luz para resolver lo que quedó abierto.")]
    quiz = [
        ("¿Qué aporta un experimento a una síntesis científica?", ["Qué pasó en unas condiciones concretas", "Por qué suele ocurrir un fenómeno", "La opinión del autor del texto"], 0, {1: "Eso lo da el texto explicativo.", 2: "No."}, "Datos de <strong>qué pasó</strong>."),
        ("¿Cómo se llama el fenómeno de la planta que se estira sin luz?", ["Etiolación", "Fotosíntesis", "Germinación"], 0, {1: "Es el proceso de fabricar alimento con la luz.", 2: "Es cuando brota la semilla."}, "<strong>Etiolación</strong>."),
        ("¿Por qué la planta sin luz es pálida?", ["Porque no fabrica clorofila", "Porque recibe poca agua", "Porque la semilla era blanca"], 0, {1: "Todas recibieron la misma agua.", 2: "No."}, "Sin luz, no hay <strong>clorofila</strong>."),
        ("Según la Fuente 2, ¿de qué vive la planta mientras se estira?", ["De las reservas de la semilla", "De la luz del clóset", "De las auxinas del agua"], 0, {1: "No había luz.", 2: "No."}, "Las <strong>reservas</strong> de la semilla."),
        ("¿Cuánto medía la planta oscura de la réplica el día 21?", ["16.0&nbsp;cm", "18.8&nbsp;cm", "22.0&nbsp;cm"], 0, {1: "Es la del profesor.", 2: "Es la de poca luz el día 35."}, "Tabla de la Fuente 3."),
        ("El día 21, ¿qué planta era la más alta en la réplica?", ["La de oscuridad", "La de poca luz", "La de luz plena"], 0, {1: "Medía 14.0.", 2: "Medía 10.0."}, "Coincide con la Fuente 1."),
        ("¿Qué condición explica mejor la discrepancia entre las Fuentes 1 y 3?", ["El tiempo de medición: 21 días frente a 35", "El color de las macetas", "El nombre de quien hizo cada experimento"], 0, {1: "No."}, "El día 21, las dos <strong>coinciden</strong>."),
        ("¿Cómo se resuelve bien una discrepancia?", ["Explicando por qué los resultados difieren", "Eligiendo la fuente más reciente", "Descartando las dos fuentes"], 0, {1: "No."}, "No se elige un ganador."),
        ("¿Qué queda abierto después de comparar las fuentes?", ["Si el frío del sótano influyó en la réplica", "Si la planta oscura se alarga al principio", "Si la planta oscura tiene hojas verdes"], 0, {1: "Eso está claro.", 2: "Está claro que no."}, "Las fuentes no lo resuelven."),
        ("Un estudio pagado por el fabricante dice que un jarabe funciona; uno universitario, que no. ¿Qué conviene hacer?", ["Tener en cuenta el interés y buscar estudios independientes", "Creer al primero porque es más conocido", "No pensar más en el tema"], 0, {1: "No.", 2: "No."}, "El interés obliga a <strong>contrastar</strong>."),
        ("Encuesta A (todo el estado): 45&nbsp;% usa el autobús. Encuesta B (centro de la ciudad): 80&nbsp;%. ¿Qué explica la diferencia?", ["La muestra: en el centro hay más autobuses", "Que una de las dos mintió", "Que cambió el precio del boleto"], 0, {1: "No hace falta suponerlo.", 2: "No hay ese dato."}, "Muestras <strong>distintas</strong>."),
        ("¿Qué debe incluir el final de una síntesis científica?", ["Lo que queda por saber", "Un resumen de cada fuente", "El nombre del experimento ganador"], 0, {1: "No se resume por separado.", 2: "No hay ganador."}, "Lo <strong>abierto</strong>."),
    ]
    filas = [
        ("Reunir fuentes", "Uso datos de experimentos y explicaciones de textos.", "Uso dos fuentes.", "Uso una sola (<a href=\"#s1\">repase la sección 1</a>)."),
        ("Discrepancias", "Comparo en el mismo punto y explico la diferencia con otra fuente.", "Veo la discrepancia, pero elijo un ganador.", "No la veo (<a href=\"#s4\">repase la sección 4</a>)."),
        ("Síntesis", "Escribo una conclusión integrada y digo qué falta.", "Integro sin decir qué falta.", "Resumo por separado (<a href=\"#s5\">repase la sección 5</a>)."),
    ]
    cierre = f"<p>Ya sintetiza fuentes científicas y resuelve discrepancias con evidencia. Con esto termina el Tema 6. En el Tema 7 escribirá un <strong>ensayo argumentativo</strong> completo, con contrargumento y refutación.</p><p class=\"fuente\">Fuente de la explicación biológica: J. W. Kimball, <em>Biology</em>, «<a href=\"{KIMBALL}\" target=\"_blank\" rel=\"noopener\">16.4C: Etiolation</a>», LibreTexts. Consultado en noviembre de 2026.</p>"
    glosario = [("Etiolación", "Alargamiento rápido, pálido y débil de una planta que crece sin luz."), ("Auxinas", "Hormonas vegetales que controlan el alargamiento del tallo."),
                ("Réplica", "Repetición de un experimento por otras personas o en otras condiciones."), ("Discrepancia", "Diferencia entre lo que dicen dos fuentes."),
                ("Reservas de la semilla", "Alimento guardado en la semilla, del que vive la plántula hasta que puede usar la luz.")]
    conexion = ("<p>En la Lección 5.3 sintetizó un texto, una gráfica y una tabla; en la 6.2 evaluó la conclusión del experimento de la luz. Hoy lo compara con una réplica y con una explicación científica.</p>"
                "<p><strong>Lo que necesita:</strong> su cuaderno para copiar la matriz de síntesis.</p>")
    estd = LE.estandares(["R.7.4", "R.9.3"], base=["R.7.2"])
    return C.pagina_leccion(N, LE.titulo(N), "Dos experimentos distintos pueden tener razón.", ["Ciencias", "Síntesis"],
                            ["<strong>Reunir</strong> datos de experimentos y explicaciones de textos.", "<strong>Organizar</strong> varias fuentes científicas en una matriz.",
                             "<strong>Resolver</strong> una discrepancia comparando en el mismo punto.", "<strong>Escribir</strong> una síntesis científica que diga qué queda abierto."],
                            estd, conexion, secciones, tarea, quiz, filas, cierre, ("7-1", LE.titulo("7-1")), glosario, P)


RESUMEN = ('<div class="texto-breve"><p><strong>Las tres fuentes, en breve</strong></p>'
           '<p><strong>Fuente 1 · Profesor (21 días):</strong> la planta en oscuridad terminó con 18.8&nbsp;cm, 2 hojas diminutas y «casi sin vida» el día 20; la de luz plena, con 12 a 14 hojas.</p>'
           '<p><strong>Fuente 2 · Texto:</strong> la etiolación; las auxinas alargan el tallo; la planta vive de las reservas de la semilla y, si no encuentra la luz, muere.</p>'
           '<p><strong>Fuente 3 · Réplica (35 días):</strong> el día 21, la planta oscura medía 16&nbsp;cm; el día 35, la de poca luz llegó a 22&nbsp;cm y la oscura estaba seca.</p></div>')
FU = ["Fuente 1 · Profesor", "Fuente 2 · Texto", "Fuente 3 · Réplica"]
AT = [("Las auxinas controlan el alargamiento del tallo.", 1, "Explicación biológica: texto."), ("La planta de poca luz llegó a 22&nbsp;cm el día 35.", 2, "Solo la réplica midió 35 días."),
      ("La maceta de luz plena terminó con 12 a 14 hojas.", 0, "Experimento del profesor."), ("Sin luz, la planta vive de las reservas de la semilla.", 1, "Texto explicativo."),
      ("La planta en oscuridad estaba «casi sin vida» el día 20.", 0, "Bitácora del profesor."), ("El día 21, la planta en oscuridad medía 16&nbsp;cm.", 2, "En la réplica; en la del profesor, 18.8&nbsp;cm."),
      ("Ese fenómeno se llama etiolación.", 1, "El texto le pone nombre."), ("Las plantas en oscuridad estaban secas el día 35.", 2, "Réplica."),
      ("La maceta en oscuridad medía 18.8&nbsp;cm al final.", 0, "Experimento del profesor.")]
DI = [("Fuente 1: la planta en oscuridad terminó más alta que la de poca luz. Fuente 3: terminó más baja.", "¿Qué condición explica mejor la diferencia?", ["El tiempo de medición: 21 días frente a 35", "El color de las macetas de cada grupo", "El nombre de quien hizo cada experimento"], "El día 21, las dos coinciden."),
      ("Estudio A (en julio): un fertilizante aumentó la cosecha de lechuga un 30&nbsp;%. Estudio B (en enero, en invernadero sin calefacción): el mismo fertilizante no tuvo efecto.", "¿Qué condición puede explicar la diferencia?", ["La temperatura: con frío las plantas crecen poco", "El tipo de letra con que se escribió cada informe", "Que los dos estudios usaron la misma lechuga"], "Una condición distinta entre los estudios."),
      ("Encuesta A (500 adultos de todo el estado): el 45&nbsp;% usa el autobús. Encuesta B (100 adultos del centro de la ciudad): el 80&nbsp;% usa el autobús.", "¿Qué explica la discrepancia?", ["La muestra: en el centro hay más autobuses", "Que una de las dos encuestas mintió", "Que el boleto cambió de precio ese año"], "Muestras distintas dan resultados distintos."),
      ("Estudio A: un jarabe redujo la tos en 3 días. Estudio B: el mismo jarabe no la redujo. El estudio A lo pagó la empresa que vende el jarabe; el B, una universidad.", "¿Qué conviene hacer?", ["Tener en cuenta el interés y buscar estudios independientes", "Creer al estudio A porque se hizo primero y es más conocido", "Descartar los dos estudios y no pensar más en el tema"], "El interés no anula, pero obliga a contrastar."),
      ("Fuente 1 y Fuente 3 sobre la planta en oscuridad.", "¿En qué coinciden las dos?", ["En que se alarga deprisa al principio y no está sana", "En que es la más alta al final del experimento", "En que midieron durante el mismo número de días"], "Coinciden en mucho; difieren en el final."),
      ("Fuente 1: el día 20, la planta oscura estaba «casi sin vida». Fuente 2: si no encuentra la luz, se debilita y muere.", "¿Qué relación hay entre las dos?", ["Se complementan: el texto explica lo observado", "Se contradicen por completo en todo", "No tienen ninguna relación entre sí"], "El dato y su explicación."),
      ("Dos mediciones de la temperatura del agua de un lago dan 18&nbsp;°C y 24&nbsp;°C el mismo día.", "¿Qué pregunta ayuda más a resolver la discrepancia?", ["¿A qué hora y a qué profundidad se midió cada una?", "¿Cuál de los dos termómetros es más bonito?", "¿Cuál de las dos cifras es la mayor?"], "Las condiciones de medición."),
      ("Fuente 1 (21 días) y Fuente 3 (35 días).", "¿Qué queda abierto después de comparar las fuentes?", ["Si el frío del sótano influyó en la réplica", "Si la planta oscura se alarga al principio", "Si la planta oscura tiene hojas verdes"], "Las fuentes no lo resuelven.")]
SI = [("Fuentes 1, 2 y 3 de la lección.", "¿Qué síntesis es la mejor respaldada?", ["Sin luz, el frijol se alarga mientras duran las reservas, y después se detiene y muere", "La réplica demuestra que el experimento del profesor estaba mal hecho", "La oscuridad es lo que más hace crecer al frijol, según el profesor"], "Usa las tres fuentes y resuelve la discrepancia."),
      ("Estudio A (julio): el fertilizante aumentó la cosecha un 30&nbsp;%. Estudio B (enero, sin calefacción): no tuvo efecto. Texto: las plantas crecen muy poco con temperaturas bajas.", "¿Qué síntesis es la mejor respaldada?", ["El fertilizante parece eficaz con buen clima, pero no compensa el frío", "El fertilizante no sirve para nada, como demuestra el estudio B", "El fertilizante funciona siempre, como demuestra el estudio A"], "Integra las tres y no va más allá."),
      ("Encuesta A (todo el estado): 45&nbsp;% usa el autobús. Encuesta B (centro de la ciudad): 80&nbsp;%. Mapa: casi todas las rutas de autobús pasan por el centro.", "¿Qué síntesis es la mejor respaldada?", ["El uso del autobús es mayor donde hay más rutas, como en el centro", "La encuesta B está equivocada porque da una cifra muy alta", "La mayoría de la gente del estado usa el autobús cada día"], "El mapa explica la diferencia."),
      ("Fuentes 1, 2 y 3 de la lección.", "¿Qué le falta a la síntesis «La planta en oscuridad crece deprisa, como muestran el profesor y la réplica»?", ["Explicar por qué después se detiene y qué queda abierto", "El número exacto de semillas de cada maceta", "La fecha en que se publicó el texto explicativo"], "Le faltan la Fuente 2 y la discrepancia."),
      ("Estudio A (pagado por el fabricante): el jarabe reduce la tos. Estudio B (universidad): no la reduce. Estudio C (otra universidad): efecto pequeño.", "¿Qué síntesis es la más prudente?", ["El efecto es dudoso: los estudios independientes no lo confirman", "El jarabe funciona, porque así lo dice el primer estudio", "El jarabe es peligroso y debería prohibirse en las farmacias"], "Pesa las fuentes según su independencia y no va más allá."),
      ("Medición A: 18&nbsp;°C a 5 metros de profundidad, de madrugada. Medición B: 24&nbsp;°C en la superficie, a mediodía.", "¿Qué síntesis es la mejor?", ["Las dos pueden ser correctas: arriba y a mediodía el agua está más caliente", "La medición A es falsa porque da una temperatura más baja", "El termómetro de la medición B debía de estar roto"], "Las condiciones explican la diferencia.")]


def tb(t, q): return f'<div class="texto-breve"><p>{t}</p></div><p><strong>{q}</strong></p>'


def practica():
    m1 = [{"enun": tb(t, "¿De qué fuente sale este dato o esta idea?"), "ops": FU, "ok": k, "enOrden": True,
           "pista": "¿Es una medición del profesor (21 días), una explicación del texto o una medición de la réplica (35 días)?", "exp": e} for t, k, e in AT]
    m2 = [it(tb(t, q), o, e, "Busque una condición distinta entre las fuentes: el tiempo, el lugar, la muestra o quién lo pagó.") for t, q, o, e in DI]
    m3 = [it(tb(t, q), o, e, "La mejor síntesis usa todas las fuentes, explica la diferencia y no afirma más de lo que muestran.") for t, q, o, e in SI]
    mods = [("atribuir", "Atribuya cada dato a su fuente", "<p>Atribuya cada dato o idea a su fuente.</p>" + RESUMEN + C.om("m1")),
            ("discrepancia", "Identifique y explique la discrepancia", C.om("m2", "Responda sobre la discrepancia entre las fuentes.") + '<p class="fuente">Estudios, encuestas y réplica de ejemplo, creados para practicar.</p>'),
            ("sintesis", "La síntesis mejor respaldada", C.om("m3", "Elija la síntesis mejor respaldada."))]
    js = C.js_datos("M1", m1) + C.js_datos("M2", m2) + C.js_datos("M3", m3) + 'creaBanco("m1", M1);\ncreaBanco("m2", M2);\ncreaBanco("m3", M3);\n'
    return C.pagina_practica(N, LE.titulo(N), "Tres actividades · los ejercicios cambian cada vez · dos intentos en cada uno", mods, js)


if __name__ == "__main__":
    LE.construye(N, leccion, practica, horas="Unas 3 a 4 horas")
