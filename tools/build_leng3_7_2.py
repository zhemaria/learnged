# -*- coding: utf-8 -*-
"""LearnGED · Artes del lenguaje (español) · Nivel 3 · Lección 7.2 · Texto informativo con vocabulario de dominio y análisis.
Fuente: clases_leng3/clase_7-2.html (GEDparaHispanos) y gramatica/n3-l7-2.html, adaptadas al marco de LearnGED.
El texto modelo se relaciona con el experimento de la luz de la Lección 6.3 (bitácora del prof. José M. Fernández, 2026).
Uso: python3 tools/build_leng3_7_2.py
"""
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_es as LE
from leng_es import C
from build_leng2_7_1 import taller
from build_leng3_6_1 import it

LE.nivel(3)
N = "7-2"


def tm(x): return f'<span class="i-te">{x}</span>'
def de(x): return f'<span class="i-de">{x}</span>'
def an(x): return f'<span class="i-an">{x}</span>'


MODELO = [
    "Las plantas no comen como los animales: fabrican su propio alimento. Lo hacen mediante la " + tm("fotosíntesis") + ", " + de("el proceso en el que usan la energía de la luz para convertir el dióxido de carbono del aire y el agua en " + tm("glucosa") + ", un azúcar que les da energía y materia para crecer.") + " Como resultado, liberan oxígeno.",
    "La fotosíntesis ocurre en los " + tm("cloroplastos") + ", " + de("unas estructuras diminutas de las células de las hojas.") + " Allí se encuentra la " + tm("clorofila") + ", " + de("el pigmento que captura la luz.") + " La clorofila absorbe sobre todo la luz roja y la azul y refleja la verde. " + an("Por eso las hojas sanas se ven verdes: el verde es justamente la luz que la planta no usa."),
    "Una semilla de frijol, sin embargo, puede germinar en la oscuridad. Dentro de ella hay dos " + tm("cotiledones") + ", " + de("las «mitades» del frijol, que guardan alimento.") + " " + an("Mientras dura esa reserva, la plantita crece sin luz; cuando se acaba, solo puede seguir viviendo si hace la fotosíntesis."),
    "En la oscuridad, la plantita reacciona de una forma llamada " + tm("etiolación") + ": " + de("su tallo se alarga muy deprisa y queda delgado y débil, y sus hojas salen pálidas o amarillentas porque sin luz no fabrica clorofila.") + " " + an("Es una estrategia de supervivencia: la planta gasta su reserva en estirarse para alcanzar la luz antes de que se le acabe el alimento.") + " Con poca luz, en cambio, el tallo se inclina hacia donde llega la luz; " + de("ese movimiento se llama " + tm("fototropismo") + "."),
    "En resumen, la luz no es un adorno para la planta: es su fuente de energía. " + an("Por eso, en un experimento como el de la Lección 6.3, la planta más alta no es necesariamente la que mejor creció: para saber cuál está más sana hay que mirar también el grosor del tallo y el color de las hojas.")]


def leccion():
    P = C.Practicas()
    s1 = f"""<p>«La planta come luz». «La planta hace la fotosíntesis: usa la energía de la luz para fabricar su alimento». Las dos oraciones hablan de lo mismo, pero la segunda es la de alguien que sabe del tema. La diferencia está en las <strong>palabras precisas</strong> y en la <strong>explicación</strong>. En esta lección va a escribir como escriben los textos de ciencias y de estudios sociales del GED y, de paso, va a entender por qué las tres macetas del experimento de la Lección 6.3 crecieron como crecieron.</p>
<p>Un <strong>texto informativo</strong> (o explicativo) enseña algo al lector: qué es, cómo funciona, por qué ocurre. No intenta convencer, como el argumentado de la Lección 7.1.</p>
{C.tabla("Diferencias entre el texto argumentado y el informativo", ["", "Texto argumentado", "Texto informativo"],
         [["Propósito", "Convencer.", "Explicar."], ["Idea central", "Una tesis: lo que el autor defiende.", "El tema y lo que se va a explicar de él."],
          ["Desarrollo", "Razones con hechos y una objeción.", "Definiciones, datos, causas, pasos, ejemplos y análisis."],
          ["Lenguaje", "Puede incluir juicios: <em>debería, es mejor</em>.", "Neutral y preciso, con vocabulario de la materia."]])}"""

    mod = "".join(f'<p><span class="num-p" aria-hidden="true">{i}</span>{p}</p>' for i, p in enumerate(MODELO, 1))
    plano = "¿Por qué las plantas necesitan luz? " + " ".join(re.sub("<[^>]+>", "", p) for p in MODELO)
    s2 = f"""<p>Lea el texto y anote en su cuaderno la idea de cada párrafo, los términos de ciencias y la conclusión. Después pulse <strong>Mostrar las marcas</strong> para comparar.</p>
<p>{LE.escuchar(plano, "Escuchar el texto")} <button type="button" class="btn-sec" id="btn-inf" aria-pressed="false">Mostrar las marcas</button></p>
<div class="articulo lectura-inf" id="modelo-inf"><p><strong>¿Por qué las plantas necesitan luz?</strong></p>{mod}</div>
<p class="leyenda-partes" id="ley-inf"><span style="background:#ede9fe">Término de dominio</span><span style="background:#dbeafe">Definición</span><span style="background:#fef3c7">Análisis</span></p>
<p class="fuente">Texto escrito para esta lección a partir de contenidos básicos de biología vegetal.</p>
<script>(function(){{var b=document.getElementById("btn-inf"),t=document.getElementById("modelo-inf"),l=document.getElementById("ley-inf");b.addEventListener("click",function(){{var on=t.classList.toggle("inf-on");l.classList.toggle("ver",on);b.setAttribute("aria-pressed",on?"true":"false");b.textContent=on?"Ocultar las marcas":"Mostrar las marcas";}});}})();</script>
{C.caja("tip", "¿Recuerda la maceta C?", "<p>En la bitácora de la Lección 6.3, la planta de la oscuridad fue la más alta (18.8&nbsp;cm), pero blanca y sin fuerza para sostenerse. El párrafo 4 explica por qué: es la <strong>etiolación</strong>. Y la maceta B, que se inclinaba hacia la ventana lejana, mostraba el <strong>fototropismo</strong>. <a href=\"leccion-6-3.html#s6\">Volver a ver las fotos</a>.</p>")}
{P("Modelo 1", "¿Cuál es la idea del párrafo 2?", ["Qué le pasa a una plantita que crece en la oscuridad", "Dónde ocurre la fotosíntesis y por qué las hojas son verdes", "Cómo usa el frijol el alimento que guarda en la semilla"], 1,
   {0: "Eso es el párrafo 4.", 2: "Eso es el párrafo 3."}, "Cloroplastos, clorofila y el <strong>color verde</strong>.")}
{P("Modelo 2", "¿Por qué puede germinar un frijol en la oscuridad?", ["Porque hace la fotosíntesis sin necesitar la luz", "Porque la oscuridad le da más clorofila a la planta", "Porque usa el alimento guardado en sus cotiledones"], 2,
   {0: "La fotosíntesis necesita luz.", 1: "Es al revés: sin luz no hay clorofila."}, "Párrafo 3: mientras dura la <strong>reserva</strong>, crece sin luz.")}
{P("Modelo 3", "¿Qué oración del texto es <strong>análisis</strong> y no solo un dato?", ["«Por eso las hojas sanas se ven verdes: el verde es la luz que la planta no usa».", "«La fotosíntesis ocurre en los cloroplastos, en las células de las hojas».", "«Como resultado de la fotosíntesis, las plantas liberan oxígeno»."], 0,
   {1: "Es un dato: dice dónde ocurre.", 2: "Es un dato: dice qué se libera."}, "Explica <strong>por qué</strong>: une el dato (refleja el verde) con lo que vemos.")}"""

    s3 = f"""<p>El <strong>vocabulario de dominio</strong> son las palabras propias de una materia. En la Lección 2.3 vio el vocabulario académico, que sirve en todas las materias (<em>analizar, factor, proceso</em>). El de dominio es más específico:</p>
{C.tabla("Ejemplos de vocabulario de dominio por materia", ["Materia", "Palabra común", "Término de dominio"],
         [["Ciencias", "la planta «come» luz", "la planta hace la fotosíntesis"], ["Salud", "las defensas del cuerpo", "el sistema inmunitario, los anticuerpos"],
          ["Estudios sociales", "la ley más importante del país", "la Constitución"], ["Economía", "todo está más caro", "la inflación redujo el poder adquisitivo"]])}
<h3>Tres reglas para usarlo bien</h3>
<ol class="pasos"><li><strong>Defínalo la primera vez que lo use:</strong> «la clorofila, el pigmento que captura la luz», «la etiolación, es decir, …», «un movimiento llamado fototropismo».</li>
<li><strong>Úselo siempre igual.</strong> Si empezó con <em>cotiledones</em>, no lo cambie después por <em>pedacitos del frijol</em>.</li>
<li><strong>No lo amontone.</strong> Tres o cuatro términos bien explicados valen más que diez sin explicar.</li></ol>
{P("Dominio 1", "«El tallo que se inclina hacia la ventana muestra el ___».", ["fototropismo", "fotosíntesis", "etiolación"], 0,
   {1: "La fotosíntesis fabrica alimento.", 2: "La etiolación es estirarse en la oscuridad."}, "<strong>Fototropismo</strong>: movimiento hacia la luz.")}
{P("Dominio 2", "«Una vacuna enseña al ___ a reconocer un virus antes de enfermarnos».", ["sistema digestivo", "sistema nervioso", "sistema inmunitario"], 2,
   {0: "Ese digiere los alimentos.", 1: "Ese lleva las señales del cerebro."}, "El <strong>sistema inmunitario</strong> defiende al cuerpo de los microbios.")}
{P("Dominio 3", "«Si los precios suben y el salario no, baja el ___ de las familias».", ["producto interno", "poder adquisitivo", "presupuesto federal"], 1,
   {0: "Ese mide lo que produce un país.", 2: "Ese es del gobierno, no de las familias."}, "<strong>Poder adquisitivo</strong>: lo que se puede comprar con el dinero que se tiene.")}"""

    s4 = f"""<p>Un texto informativo es claro cuando el lector lo entiende a la primera. Fíjese en estos cambios:</p>
{C.tabla("Explicaciones vagas y su versión clara", ["✖️ Vago", "✔️ Claro", "Qué cambió"],
         [["«La planta hace una cosa con la luz».", "«La planta usa la luz para hacer la fotosíntesis».", "Cambió <em>cosa</em> por el término exacto."],
          ["«Eso pasa por lo otro».", "«Las hojas salen pálidas porque sin luz no se forma clorofila».", "Nombró qué pasa y por qué."],
          ["«El tallo se pone raro».", "«El tallo se alarga y queda delgado y débil».", "Describió con palabras observables."]], fila_th=False)}
<ul><li><strong>Una idea por párrafo</strong>, anunciada en la primera oración (la oración temática).</li>
<li><strong>Evite las palabras comodín:</strong> <em>cosa, algo, eso, hacer, poner, raro</em>.</li>
<li><strong>Del concepto general al detalle:</strong> primero qué es la fotosíntesis; después dónde ocurre; después qué pasa sin luz.</li></ul>
{P("Claridad 1", "¿Qué versión es más clara?", ["En la oscuridad, el tallo se pone raro y no se ve muy bien.", "En la oscuridad, el tallo se alarga muy deprisa y queda delgado.", "En la oscuridad, al tallo le pasan varias cosas distintas."], 1,
   {0: "«Raro» no dice qué se ve.", 2: "«Cosas» es una palabra comodín."}, "Describe lo que se observa con palabras precisas.")}
{P("Claridad 2", "¿Qué oración temática presenta mejor un párrafo sobre los cotiledones?", ["Hay muchas cosas interesantes que decir sobre los frijoles.", "Los frijoles son muy ricos y se comen en muchos países.", "Dentro del frijol hay dos cotiledones que guardan alimento para la plantita."], 2,
   {0: "No anuncia ninguna idea concreta.", 1: "Habla de otro tema."}, "Anuncia exactamente la idea del párrafo.")}
{C.caja("tip", "Si tiene con quién practicar", "<p>«Explíquelo con precisión». Uno explica en voz alta cómo funciona algo (una vacuna, un huracán, el ciclo del agua) con palabras de todos los días. El otro repite la explicación usando tres términos de dominio.</p>")}"""

    s5 = f"""<p>Un texto que solo enumera datos <strong>informa</strong>. Un texto que los explica <strong>analiza</strong>. El análisis responde a dos preguntas: <strong>¿por qué?</strong> y <strong>¿qué significa?</strong></p>
{C.tabla("Del dato al análisis, en tres pasos", ["Paso", "Ejemplo"],
         [["Dato", "La clorofila absorbe la luz roja y la azul, y refleja la verde."], ["Explicación (¿por qué?)", "Por eso las hojas sanas se ven verdes."],
          ["Importancia (¿qué significa?)", "Una hoja amarilla nos avisa de que a la planta le falta clorofila, y sin clorofila no puede fabricar alimento."]])}
<p><strong>Frases que anuncian análisis:</strong> <em>por eso…, esto significa que…, como resultado…, es decir…, esto explica por qué…, la razón es que…</em></p>
{P("Análisis 1", "Dato: <em>«Los huracanes pierden fuerza al llegar a tierra».</em> ¿Qué oración añade análisis?", ["Los huracanes también se llaman ciclones o tifones, según la región.", "Esto ocurre porque sobre tierra ya no tienen el agua tibia del océano que los alimenta.", "Los huracanes tienen nombres de persona que se eligen con años de anticipación."], 1,
   {0: "Es otro dato suelto.", 2: "Es otro dato suelto."}, "Explica <strong>por qué</strong>.")}
{P("Análisis 2", "Dato: <em>«La planta C creció más alta, pero tenía hojas amarillas».</em> ¿Qué oración añade análisis?", ["Esto significa que la altura sola no basta para saber si una planta está sana.", "La planta C estaba dentro de una caja de cartón con la tapa cerrada.", "La planta C fue la tercera de las tres macetas del experimento."], 0,
   {1: "Es un dato del procedimiento.", 2: "Es un dato sin explicación."}, "Dice qué <strong>significa</strong> el dato.")}"""

    s6 = f"""<p>La conclusión de un texto informativo no repite palabra por palabra ni abre un tema nuevo. Hace tres cosas: <strong>retoma</strong> la idea central, la <strong>resume</strong> en pocas palabras y dice <strong>por qué importa</strong>.</p>
<p>La conclusión del texto modelo lo hace: «la luz es su fuente de energía» (resume) y «la planta más alta no es necesariamente la que mejor creció» (por qué importa).</p>
{P("Conclusión 1", "Un texto explica cómo funciona una vacuna. ¿Qué conclusión está ligada al tema?", ["En conclusión, hay muchas otras enfermedades de las que se podría hablar en otro texto.", "En resumen, las primeras vacunas se crearon hace siglos y hoy se aplican en todo el mundo.", "En resumen, la vacuna entrena al sistema inmunitario; por eso protege antes de que llegue el virus."], 2,
   {0: "Abre otro tema.", 1: "Habla de la historia, no de cómo funciona."}, "Retoma la idea central y dice por qué importa.")}
{P("Conclusión 2", "Un texto explica el ciclo del agua. ¿Qué conclusión está ligada al tema?", ["En resumen, el agua de la Tierra se recicla sin parar; por eso la lluvia de hoy pudo ser el mar de ayer.", "En conclusión, la evaporación es el paso en que el agua líquida se convierte en vapor.", "En resumen, hay que cuidar el agua y no desperdiciarla al lavarse los dientes."], 0,
   {1: "Repite un solo dato.", 2: "Es un consejo, no una conclusión del texto."}, "Retoma todo el ciclo y dice qué significa.")}"""

    s7 = f"""<p>Elija un tema y use al menos <strong>tres términos</strong> de su banco de palabras, definidos la primera vez:</p>
{C.tabla("Temas para el taller y sus bancos de palabras", ["Tema", "Banco de palabras"],
         [["El ciclo del agua", "evaporación, condensación, precipitación, escorrentía, infiltración"], ["Cómo funciona una vacuna", "sistema inmunitario, antígeno, anticuerpos, inmunidad"],
          ["Cómo se forma un huracán", "baja presión, ojo del huracán, vientos sostenidos, marejada ciclónica"], ["Qué es la inflación", "precios, poder adquisitivo, índice de precios al consumidor, tasa de interés"],
          ["Cómo se elige al presidente", "Colegio Electoral, electores, votos electorales, voto popular"]])}
<div class="texto-breve"><p><strong>Párrafo 1 · Qué es:</strong> ______ es ______. Es decir, ______.</p>
<p><strong>Párrafo 2 · Cómo funciona o por qué ocurre:</strong> Primero, ______. Esto significa que ______.</p>
<p><strong>Cierre · Conclusión:</strong> En resumen, ______. Por eso, ______ (por qué importa).</p></div>
{taller("3-7-2", "Su texto informativo (dos párrafos y un cierre)", "… es… Es decir, … Primero, … Esto significa que… En resumen, … Por eso, …", 7, 120,
        ["es decir", "se llama", "llamado", "por eso", "esto significa que", "como resultado", "la razón es que", "esto explica por qué", "primero", "después", "en resumen", "porque"],
        ["Uso al menos tres términos de dominio y los defino la primera vez.", "Cada párrafo tiene una sola idea, anunciada en la primera oración.", "No uso palabras comodín: cosa, algo, eso, raro.", "Explico por qué ocurre y qué significa (análisis).", "La conclusión retoma el tema y dice por qué importa."])}
<h3>Rúbrica: así se evaluará su texto</h3>
{C.tabla("Rúbrica del texto informativo: cuatro criterios en cuatro niveles", ["Criterio", "4 · Excelente", "3 · Bien", "2 · En camino", "1 · Inicial"],
         [["Vocabulario de dominio", "Tres o más términos precisos, definidos al usarlos", "Tres términos; alguno sin definir", "Uno o dos términos", "Solo palabras comunes"],
          ["Claridad", "Una idea por párrafo, sin palabras comodín", "Clara, con alguna palabra vaga", "Ideas mezcladas o vagas", "Difícil de entender"],
          ["Análisis", "Explica por qué ocurre y qué significa", "Explica por qué, sin decir qué significa", "Solo enumera datos", "No hay datos ni explicación"],
          ["Conclusión", "Retoma el tema y dice por qué importa", "Retoma el tema", "Repite una oración del texto", "No hay conclusión"]])}
<p><strong>Total:</strong> 16 puntos.</p>"""

    secciones = [("s1", "El texto informativo", s1), ("s2", "Texto modelo: por qué las plantas necesitan luz", s2), ("s3", "El vocabulario de dominio", s3),
                 ("s4", "Explíquelo con claridad", s4), ("s5", "Del dato al análisis", s5), ("s6", "La conclusión ligada al tema", s6), ("s7", "Taller: escriba su texto informativo", s7)]
    tarea = [("Su texto.", "Termine su texto del taller y entréguelo con sus tres términos de dominio en negrita."),
             ("Su glosario.", "Escriba con sus palabras una definición de cada término del texto modelo: fotosíntesis, glucosa, cloroplasto, clorofila, cotiledón, etiolación y fototropismo."),
             ("Las fotos de la 6.3.", "Escriba un párrafo que explique, con los términos de la lección, por qué la maceta C se veía como se veía en la foto del día final. Si hizo el experimento, use su propia maceta C.")]
    quiz = [
        ("¿Cuál es el propósito de un texto <strong>informativo</strong>?", ["Explicar algo al lector", "Convencer al lector de una postura", "Contar una historia inventada"], 0, {1: "Eso es el argumentado.", 2: "Eso es la narración."}, "<strong>Explicar</strong>."),
        ("¿Qué es el <strong>vocabulario de dominio</strong>?", ["Las palabras propias de una materia", "Las palabras que sirven en todas las materias", "Las palabras más largas que conoce el autor"], 0, {1: "Ese es el académico.", 2: "No."}, "Las palabras propias de una <strong>materia</strong>."),
        ("Según el texto modelo, ¿qué es la <strong>fotosíntesis</strong>?", ["El proceso en que la planta usa la luz para fabricar glucosa", "El movimiento con que el tallo se inclina hacia la luz", "El pigmento verde que captura la luz en las hojas"], 0, {1: "Eso es el fototropismo.", 2: "Eso es la clorofila."}, "Usar la luz para fabricar <strong>glucosa</strong>."),
        ("¿Por qué se ven verdes las hojas sanas?", ["Porque la clorofila refleja la luz verde", "Porque la clorofila absorbe la luz verde", "Porque las hojas guardan agua verde dentro"], 0, {1: "Es al revés.", 2: "No."}, "La clorofila <strong>refleja</strong> el verde."),
        ("¿Qué es la <strong>etiolación</strong>?", ["El tallo largo, delgado y pálido de una planta en la oscuridad", "La forma en que el tallo se inclina hacia la ventana", "El alimento que guardan las mitades de la semilla"], 0, {1: "Eso es el fototropismo.", 2: "Eso son los cotiledones."}, "Lo que le pasó a la <strong>maceta C</strong>."),
        ("¿Cuál es la mejor manera de presentar un término de dominio?", ["Definirlo la primera vez que se usa", "Usarlo muchas veces sin explicarlo", "Cambiarlo por un sinónimo cada vez"], 0, {1: "El lector se pierde.", 2: "Confunde al lector."}, "<strong>Definirlo</strong> la primera vez."),
        ("«El vapor de agua se enfría en las nubes: es la ___».", ["condensación", "evaporación", "infiltración"], 0, {1: "Es al revés: de líquido a vapor.", 2: "Es entrar en el suelo."}, "<strong>Condensación</strong>."),
        ("¿Cuál de estas palabras conviene evitar en un texto informativo claro?", ["cosa", "clorofila", "porque"], 0, {1: "Es un término preciso.", 2: "Explica la causa."}, "<strong>Cosa</strong>: es una palabra comodín."),
        ("¿Qué hace el <strong>análisis</strong> en un texto informativo?", ["Explica por qué ocurre algo y qué significa", "Repite los mismos datos con otras palabras", "Da la opinión personal del autor sobre el tema"], 0, {1: "Eso no añade nada.", 2: "El informativo no opina."}, "Explica <strong>por qué</strong> y <strong>qué significa</strong>."),
        ("¿Qué frase anuncia un análisis?", ["Esto significa que…", "Otro dato es que…", "Además, hay que decir que…"], 0, {1: "Añade un dato.", 2: "Añade información."}, "<strong>Esto significa que…</strong>"),
        ("¿Qué hace una buena conclusión informativa?", ["Retoma el tema y dice por qué importa", "Presenta un tema nuevo y diferente", "Copia la primera oración del texto"], 0, {1: "No abre temas.", 2: "No copia."}, "<strong>Retoma</strong> y dice por qué importa."),
        ("Según el texto modelo, ¿por qué la planta más alta no es necesariamente la más sana?", ["Porque hay que mirar también el tallo y el color de las hojas", "Porque las plantas altas siempre tienen menos agua", "Porque la altura no se puede medir bien con una regla"], 0, {1: "El texto no dice eso.", 2: "Sí se puede medir."}, "Hay que mirar el <strong>tallo</strong> y el <strong>color</strong>."),
    ]
    filas = [
        ("Vocabulario de dominio", "Uso términos precisos y los defino la primera vez.", "Uso términos, pero no siempre los defino.", "Uso palabras comunes (<a href=\"#s3\">repase la sección 3</a>)."),
        ("Claridad", "Escribo una idea por párrafo, sin palabras comodín.", "A veces se me escapa un «cosa» o un «eso».", "Mis explicaciones son vagas (<a href=\"#s4\">repase la sección 4</a>)."),
        ("Análisis y conclusión", "Explico por qué y qué significa, y cierro retomando el tema.", "Explico por qué, pero no qué significa.", "Solo enumero datos (<a href=\"#s5\">repase la sección 5</a>)."),
    ]
    cierre = "<p>Ya escribe con vocabulario de dominio, claridad y análisis, y cierra con una conclusión ligada al tema. En la próxima lección escribirá en las materias con <strong>evidencia y tono objetivo</strong>.</p>"
    glosario = [("Texto informativo", "Texto que explica qué es algo, cómo funciona o por qué ocurre."), ("Vocabulario de dominio", "Palabras propias de una materia."),
                ("Palabra comodín", "Palabra vaga que sirve para todo y no dice nada preciso: cosa, algo, eso."), ("Análisis", "Explicación de por qué ocurre algo y qué significa."),
                ("Fotosíntesis", "Proceso en que la planta usa la luz para fabricar su alimento."), ("Fototropismo", "Movimiento de la planta hacia la luz.")]
    conexion = ("<p>En la Lección 7.2 del Nivel 2 escribió un texto informativo con categorías. En la 6.3 de este nivel vio crecer tres macetas con distinta luz. Hoy explica por qué, con las palabras de la ciencia.</p>"
                "<p><strong>Lo que necesita:</strong> su cuaderno y, para el taller, unos 40 minutos.</p>")
    estd = LE.estandares(["W.2", "W.3"], base=["R.4.1", "R.2.1"])
    return C.pagina_leccion(N, LE.titulo(N), "Palabras precisas, explicaciones claras.", ["Escritura", "Vocabulario de dominio"],
                            ["<strong>Distinguir</strong> el texto informativo del argumentado.", "<strong>Usar</strong> y definir el vocabulario de dominio.",
                             "<strong>Escribir</strong> con claridad, sin palabras comodín.", "<strong>Pasar</strong> del dato al análisis y cerrar con una conclusión ligada al tema."],
                            estd, conexion, secciones, tarea, quiz, filas, cierre, ("7-3", LE.titulo("7-3")), glosario, P)


DOM = [("Ciencias", "La planta usa la energía de la luz para fabricar su alimento: este proceso se llama ___.", "fotosíntesis", "fototropismo", "respiración", "Fabricar alimento con luz es la fotosíntesis."),
       ("Ciencias", "El agua de la lluvia que corre por el suelo hasta los ríos se llama ___.", "escorrentía", "evaporación", "condensación", "Escorrentía: el agua que corre sobre la superficie."),
       ("Ciencias", "El agua que se filtra hacia el subsuelo y llega a las aguas subterráneas sigue el proceso de ___.", "infiltración", "precipitación", "evaporación", "Infiltración: el agua entra en el suelo."),
       ("Ciencias", "La fuerza que atrae los objetos hacia el centro de la Tierra es la ___.", "gravedad", "fricción", "presión", "La gravedad atrae hacia la Tierra; la fricción frena el movimiento."),
       ("Salud", "Las proteínas que el cuerpo fabrica para reconocer y atacar un virus se llaman ___.", "anticuerpos", "antibióticos", "antígenos", "Los anticuerpos los fabrica el cuerpo; los antibióticos son medicamentos contra bacterias."),
       ("Salud", "La fuerza con que la sangre empuja las paredes de las arterias es la ___.", "presión arterial", "frecuencia cardiaca", "temperatura corporal", "La frecuencia cardiaca es el número de latidos por minuto."),
       ("Salud", "Los medicamentos que combaten las infecciones causadas por bacterias son los ___.", "antibióticos", "anticuerpos", "analgésicos", "No sirven contra los virus; los analgésicos calman el dolor."),
       ("Estudios sociales", "La ley más alta del país, que organiza el gobierno y protege los derechos, es la ___.", "Constitución", "legislatura", "enmienda", "Una enmienda es un cambio a la Constitución."),
       ("Estudios sociales", "El reparto del poder entre el Congreso, el presidente y los tribunales se llama ___.", "separación de poderes", "sufragio universal", "voto popular", "Cada rama tiene funciones distintas y se controlan entre sí."),
       ("Estudios sociales", "Un cambio o una adición a la Constitución se llama ___.", "enmienda", "decreto", "tratado", "La Constitución tiene 27 enmiendas."),
       ("Estudios sociales", "El grupo de electores que elige formalmente al presidente es el ___.", "Colegio Electoral", "Congreso", "Tribunal Supremo", "Para ganar se necesitan 270 votos electorales."),
       ("Economía", "El aumento general y sostenido de los precios se llama ___.", "inflación", "recesión", "inversión", "La recesión es cuando la economía se contrae."),
       ("Economía", "Cuando hay mucha demanda de un producto y poca oferta, su precio tiende a ___.", "subir", "bajar", "mantenerse igual", "Si muchos quieren algo escaso, el precio sube."),
       ("Economía", "El dinero extra que se paga por un préstamo, calculado como porcentaje, es la ___.", "tasa de interés", "tasa de desempleo", "tasa de cambio", "La tasa de cambio compara dos monedas.")]
CLARA = [("El agua se evapora con el calor del sol y sube a la atmósfera como vapor.", "El agua hace algo con el sol y después se va para arriba, hacia el cielo.", "Con eso del calor que hace, el agua sube y pasa lo que siempre pasa.", "Nombra el proceso (se evapora), la causa (el calor) y el resultado (vapor)."),
         ("La vacuna enseña al sistema inmunitario a reconocer el virus antes de una infección.", "La vacuna hace que el cuerpo se prepare bien para la cosa esa que nos enferma.", "La vacuna sirve para algo bueno que pasa por dentro, en las defensas del cuerpo.", "Usa términos precisos y dice qué hace la vacuna."),
         ("El huracán se debilita al tocar tierra, porque pierde el agua tibia del océano.", "El huracán se pone más flojo cuando llega a tierra, por lo del agua del mar.", "Cuando llega a tierra, al huracán le pasan muchas cosas y cambia bastante.", "Dice qué pasa y por qué, sin palabras comodín."),
         ("La inflación reduce el poder adquisitivo: con el mismo salario se compra menos.", "La inflación hace que el dinero ya no sea como era antes de que pasara todo eso.", "Con la inflación las cosas se ponen muy difíciles para la gente de todos lados.", "Define el efecto con un ejemplo concreto."),
         ("La Constitución divide el gobierno en tres ramas: legislativa, ejecutiva y judicial.", "La Constitución pone el gobierno en varias partes y cada una de ellas hace lo suyo.", "En la Constitución hay algo escrito sobre cómo se reparte el gobierno del país.", "Nombra las tres ramas con su término."),
         ("Las hojas de la planta C salieron amarillentas porque sin luz no se formó clorofila.", "Las hojas de la planta C salieron muy raras por lo de la caja de cartón.", "A la planta C le pasó eso que siempre les pasa a las plantas sin luz.", "Describe lo observado y su causa con el término preciso."),
         ("El corazón bombea la sangre, que lleva oxígeno a todas las células del cuerpo.", "El corazón mueve la sangre para que llegue lo necesario a todas partes.", "El corazón hace su trabajo y así el cuerpo tiene lo que le hace falta.", "Dice qué lleva la sangre y adónde."),
         ("Una enmienda es un cambio a la Constitución, y necesita la aprobación de tres cuartas partes de los estados.", "Una enmienda es cuando se cambia algo de la ley y los estados tienen que decir que sí a eso.", "Una enmienda es un cambio, y para hacerlo hay que seguir unos pasos que son bastante largos.", "Define el término y da el dato preciso del proceso."),
         ("La fricción es la fuerza que frena un objeto cuando roza con otro.", "La fricción es lo que pasa cuando las cosas se tocan y se ponen más lentas.", "La fricción es una fuerza que tiene algo que ver con el movimiento de las cosas.", "Define la fuerza y su efecto con precisión."),
         ("Cuando sube la tasa de interés, pedir un préstamo cuesta más dinero.", "Cuando sube eso de los intereses, los préstamos se ponen más complicados.", "Con los intereses arriba, pasa algo raro con los préstamos de la gente.", "Relaciona la causa y el efecto con el término exacto.")]
CONC = [("El ciclo del agua tiene cuatro etapas principales. Con el calor, el agua se evapora; en el aire frío, el vapor se condensa y forma nubes; las gotas caen como precipitación; y el agua corre o se infiltra hasta volver a los ríos y al mar.", "En resumen, el agua de la Tierra se recicla sin parar, y por eso la misma agua puede ser mar, nube y lluvia.", "En conclusión, la condensación es el paso en el que el vapor de agua se enfría en el aire y forma las nubes.", "En conclusión, cuidar el agua que usamos cada día en la casa es responsabilidad de toda la comunidad.", "La segunda repite un solo dato; la tercera es un consejo que el texto no explicó."),
        ("Las vacunas contienen un antígeno, una parte o versión inofensiva del microbio. El sistema inmunitario lo reconoce y fabrica anticuerpos. Si un día llega el microbio de verdad, el cuerpo ya sabe defenderse.", "En resumen, la vacuna entrena al cuerpo antes de la infección; por eso protege sin que haya que enfermarse.", "En conclusión, los anticuerpos son unas proteínas que fabrica el sistema inmunitario cuando reconoce un microbio.", "En conclusión, además de vacunarse, también hay que comer bien, dormir y hacer ejercicio para estar sano.", "La conclusión ligada retoma la idea central y dice por qué importa."),
        ("Los huracanes se forman sobre aguas tibias del océano. El aire caliente y húmedo sube, se forma una zona de baja presión y los vientos empiezan a girar alrededor de un centro tranquilo: el ojo.", "En resumen, el huracán se alimenta del calor del océano; por eso se forma en el mar y se debilita en tierra.", "En conclusión, el ojo es la parte tranquila y sin nubes que queda justo en el centro del huracán.", "En conclusión, las familias que viven cerca de la costa deberían tener siempre un plan de emergencia.", "El consejo puede ser útil, pero no es la conclusión de este texto informativo."),
        ("La inflación es el aumento general de los precios. Cuando los precios suben más rápido que los salarios, las familias pueden comprar menos con el mismo dinero: baja su poder adquisitivo.", "En resumen, la inflación no solo sube los precios: reduce lo que cada salario puede comprar.", "En conclusión, la inflación es el aumento general y sostenido de los precios en un país.", "En conclusión, el gobierno debería subir los salarios de todos los trabajadores del país.", "La segunda copia la primera oración; la tercera es una opinión."),
        ("El presidente de los Estados Unidos no se elige directamente por el voto popular. Los votantes de cada estado eligen a unos electores, que forman el Colegio Electoral. Para ganar, un candidato necesita al menos 270 de los 538 votos electorales.", "En resumen, el presidente se decide en el Colegio Electoral, y por eso importa ganar en cada estado, no solo en el total del país.", "En conclusión, hay 538 votos electorales en total en el Colegio Electoral, repartidos entre los estados.", "En conclusión, el Congreso tiene dos cámaras: el Senado y la Cámara de Representantes.", "La tercera abre un tema nuevo; la segunda solo repite un número."),
        ("En la oscuridad, la plantita de frijol gasta el alimento de sus cotiledones en estirar el tallo. Sin luz no fabrica clorofila, así que sus hojas salen pálidas, y cuando se acaba la reserva ya no puede alimentarse.", "En resumen, sin luz la planta puede crecer un tiempo, pero no puede mantenerse viva: la luz es su fuente de energía.", "En conclusión, los cotiledones son las dos mitades del frijol que guardan el alimento de la plantita.", "En conclusión, el frijol es uno de los alimentos más importantes y queridos de toda América Latina.", "Solo la primera retoma la idea central del párrafo y dice qué significa.")]


def tb(x):
    return f'<div class="texto-breve"><p>{x}</p></div>'


def practica():
    m1 = [it(f'<p class="rel"><strong>{m}</strong></p>' + tb(o) + "<p><strong>¿Qué término completa la oración?</strong></p>", [a, b, c], f"«{a}». {n}",
             "Lea la definición que da la oración y busque el término que significa exactamente eso.") for m, o, a, b, c, n in DOM]
    m2 = [it("<p><strong>¿Qué versión es más clara y precisa?</strong></p>", [a, b, c], n, "Busque la versión sin palabras comodín («cosa», «eso», «algo») y con los términos exactos.") for a, b, c, n in CLARA]
    m3 = [it(tb(t) + "<p><strong>¿Qué conclusión está ligada al tema?</strong></p>", [a, b, c], n,
             "La conclusión retoma la idea central de todo el párrafo y dice por qué importa; no repite un solo dato ni abre otro tema.") for t, a, b, c, n in CONC]
    mods = [("termino", "El término preciso", C.om("m1", "Elija el término de dominio que completa la oración.") + '<p class="fuente">Oraciones creadas para practicar.</p>'),
            ("clara", "La versión más clara", C.om("m2", "Elija la explicación que se entiende a la primera.")),
            ("conclusion", "La conclusión ligada al tema", C.om("m3", "Elija el cierre que retoma el tema y dice por qué importa."))]
    js = C.js_datos("M1", m1) + C.js_datos("M2", m2) + C.js_datos("M3", m3) + 'creaBanco("m1", M1);\ncreaBanco("m2", M2);\ncreaBanco("m3", M3);\n'
    return C.pagina_practica(N, LE.titulo(N), "Tres actividades · los ejercicios cambian cada vez · dos intentos en cada uno", mods, js)


if __name__ == "__main__":
    LE.construye(N, leccion, practica, horas="Unas 3 a 4 horas")
