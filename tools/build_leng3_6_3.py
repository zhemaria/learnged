# -*- coding: utf-8 -*-
"""LearnGED · Artes del lenguaje (español) · Nivel 3 · Lección 6.3 · Seguir y analizar procedimientos científicos.
Fuente: clases_leng3/clase_6-3.html (GEDparaHispanos), gramatica/n3-l6-3.html, infografia-experimento-luz.svg y
tabla_experimento_luz.html (bitácora del experimento del prof. José M. Fernández, 14 de septiembre a 12 de octubre de 2026),
con sus fotos (foto_preparacion, foto_germinacion, foto_dia0, foto_luces, foto_final), adaptadas al marco de LearnGED.
Video: https://youtu.be/3nYqfImBu94
Uso: python3 tools/build_leng3_6_3.py
"""
import os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_es as LE
from leng_es import C
import graf3 as G
from build_leng3_6_1 import tabla_mini, it

LE.nivel(3)
N = "6-3"
IMG = "img/"
PASOS = [("Remoje las semillas.", "La noche antes de sembrar, ponga las 9 semillas en un vaso con agua de 8 a 12 horas. Así germinan más rápido y todas a la vez."),
         ("Prepare y marque las macetas.", "Llene las tres con la misma cantidad de tierra y póngales las etiquetas A, B y C."),
         ("Siembre", "tres semillas por maceta, a una profundidad de 2 a 3&nbsp;cm, y cúbralas con tierra."),
         ("Riegue por primera vez", "con la misma cantidad de agua en cada maceta, por ejemplo, 60&nbsp;ml. Será la misma cantidad durante todo el experimento."),
         ("Deje germinar las tres macetas juntas,", "en el mismo lugar y con luz indirecta, hasta que salgan los brotes en las tres (de 5 a 8 días)."),
         ("Mida y separe (día 0).", "Mida cada plantita y coloque cada maceta en su lugar: A, junto a una ventana soleada; B, en un rincón lejos de la ventana; C, dentro de la caja cerrada."),
         ("Riegue igual a las tres", "cada dos días, a la misma hora. Con la maceta C, abra la caja, riegue y ciérrela enseguida."),
         ("Mida y anote cada dos días, antes de regar:", "la altura desde la tierra hasta el punto más alto del tallo, el color y el número de hojas. Tome una foto con la regla al lado."),
         ("Compare el día final", "(día 20 o 21). Ponga las tres macetas juntas, calcule el promedio de altura de cada una y compárelo con su hipótesis.")]
DIAS = [0, 2, 4, 6, 8, 10, 14, 20, 21]
ALT = {"A": [1.2, 1.8, 2.5, 3.4, 4.5, 5.8, 7.5, 9.5, 10.2], "B": [1.1, 2.1, 3.5, 5.0, 7.2, 9.1, 11.5, 13.8, 14.5], "C": [1.3, 2.8, 5.2, 8.5, 11.0, 13.5, 16.2, 18.1, 18.8]}
F_EXP = "Experimento y fotos del prof. José M. Fernández, del 14 de septiembre al 12 de octubre de 2026."


def foto(arch, alt, cap):
    h = 558 if "dia0" in arch else 670
    return f'<figure class="foto-exp"><img src="{IMG}{arch}" alt="{alt}" loading="lazy" width="1200" height="{h}"><figcaption>{cap}</figcaption></figure>'


def flujo():
    return """<ol class="flujo" aria-label="Diagrama de flujo del experimento">
<li>Remojar las semillas (8 a 12 horas)</li>
<li>Preparar las macetas A, B y C</li>
<li>Sembrar 3 semillas por maceta y regar 60&nbsp;ml</li>
<li>Dejar germinar las tres juntas</li>
<li class="decision"><strong>¿Salieron brotes en las tres macetas?</strong>
<ul class="caminos"><li><strong>No, y ya pasaron 10 días:</strong> volver a sembrar las tres.</li><li><strong>No, todavía no:</strong> esperar y mantener la tierra húmeda.</li><li><strong>Sí:</strong> es el día 0; seguir.</li></ul></li>
<li>Medir y separar: A ventana, B rincón, C caja</li>
<li class="ciclo"><span aria-hidden="true">↻ </span>Cada 2 días: medir, anotar, fotografiar y regar<br><small>Se repite hasta el día 20 o 21.</small></li>
<li>Comparar los promedios con la hipótesis</li></ol>"""


def leccion():
    P = C.Practicas()
    s1 = f"""<p>Una receta, las instrucciones para armar un mueble, la forma de tomar un medicamento, un experimento de ciencias: todos son <strong>procedimientos</strong>. Si se salta un paso o cambia el orden, el resultado sale mal. En el examen de Ciencias del GED hay preguntas sobre experimentos: qué se hizo primero, qué se mide, qué se mantiene igual. En esta lección va a leer un experimento real, uno que el autor de este curso hizo con tres macetas de frijol, y lo va a ver en texto, en infografía, en video y en fotos.</p>
<p>Los textos de procedimiento tienen una estructura muy reconocible. Cada parte responde una pregunta:</p>
{C.tabla("Partes de un procedimiento científico y la pregunta que responde cada una", ["Parte", "Responde a…", "Cómo se reconoce"],
         [["Pregunta o propósito", "¿Qué queremos averiguar?", "Va al principio, muchas veces en forma de pregunta."],
          ["Materiales", "¿Qué necesito?", "Una lista con cantidades exactas."],
          ["Pasos", "¿Qué hago y en qué orden?", "Números, verbos en imperativo (<em>remoje, siembre, mida</em>) y marcas de tiempo (<em>la noche antes, el día 0, cada dos días</em>)."],
          ["Medidas", "¿Cuánto? ¿Cuándo? ¿Cómo?", "Cifras con unidad: 60&nbsp;ml, 2 a 3&nbsp;cm, de 8 a 12 horas."],
          ["Advertencias y notas", "¿Qué puede salir mal?", "Recuadros con ⚠️ o 💡, o palabras como <em>ojo, importante, si…</em>"]])}
<h3>Las variables de un experimento</h3>
<p>Un <strong>experimento controlado</strong> cambia una sola cosa a la vez para saber qué efecto tiene. Por eso todo procedimiento científico separa tres tipos de variable:</p>
<ul><li><strong>Variable independiente:</strong> la que se cambia a propósito. En este experimento, la cantidad de luz.</li>
<li><strong>Variable dependiente:</strong> la que se mide para ver el efecto. Aquí, la altura de la planta.</li>
<li><strong>Variables controladas:</strong> las que se mantienen iguales para que la comparación sea justa: la semilla, la tierra, la maceta, el agua, la temperatura.</li></ul>
{C.caja("tip", "Las órdenes con «usted»", "<p>El procedimiento da las órdenes con <em>usted</em> (<em>remoje, siembre, riegue</em>), como casi todos los manuales e instrucciones en español. Con <em>tú</em> sería <em>remoja, siembra, riega</em>. Las dos formas son correctas; lo importante es no mezclarlas en un mismo texto.</p>")}
{P("Variables 1", "¿Cuál es la <strong>variable independiente</strong>, la que se cambia a propósito?", ["La altura de la planta medida en centímetros", "La cantidad de luz que recibe cada maceta", "La cantidad de agua que se echa en cada riego"], 1,
   {0: "Esa se mide: es la dependiente.", 2: "El agua se mantiene igual: es controlada."}, "La <strong>luz</strong>: A recibe luz plena, B poca luz y C oscuridad. Es lo único que cambia.")}
{P("Variables 2", "¿Por qué las tres macetas reciben <strong>la misma</strong> cantidad de agua?", ["Porque el frijol necesita exactamente 60&nbsp;ml de agua", "Porque así las plantas crecen más rápido y sanas", "Para que la luz sea lo único diferente entre ellas"], 2,
   {0: "La cantidad podría ser otra; lo importante es que sea igual.", 1: "No es por eso."}, "El agua es una <strong>variable controlada</strong>: si cambiara, no se sabría si el efecto es de la luz o del agua.")}"""

    pasos = "".join(f"<li><strong>{a}</strong> {b}</li>" for a, b in PASOS)
    plano = ("El efecto de la luz en el crecimiento de una planta. Pregunta: ¿Cómo afecta la cantidad de luz al crecimiento de una planta de frijol? "
             "Materiales: 9 semillas de frijol del mismo paquete, 3 macetas iguales con platito, tierra para macetas de la misma bolsa, un vaso medidor, una regla con centímetros, una caja de cartón con tapa, cinta y marcador, y la hoja de registro. Procedimiento. "
             + " ".join(f"Paso {i}. {a} {b}" for i, (a, b) in enumerate(PASOS, 1)).replace("&nbsp;", " ")
             + " Ojo: si en alguna maceta no sale ninguna semilla en diez días, vuelva a sembrar las tres a la vez. Un resultado que puede sorprender: la planta de la maceta C suele crecer más alta que las otras, pero delgada, con el tallo débil y las hojas pálidas o amarillentas.")
    s2 = f"""<p>Lea el procedimiento completo antes de empezar, como hacen los científicos. Mientras lee, fíjese en los verbos del principio de cada paso y en las medidas.</p>
<p>{LE.escuchar(plano, "Escuchar el procedimiento")}</p>
<div class="articulo"><p><strong>El efecto de la luz en el crecimiento de una planta</strong></p>
<p><strong>Pregunta:</strong> ¿Cómo afecta la cantidad de luz al crecimiento de una planta de frijol?</p>
<p><strong>Materiales:</strong> 9 semillas de frijol del mismo paquete · 3 macetas iguales con platito · tierra para macetas de la misma bolsa · un vaso medidor · una regla con centímetros · una caja de cartón con tapa · cinta y marcador · la hoja de registro.</p>
<p><strong>Procedimiento:</strong></p><ol class="pasos">{pasos}</ol>
<p>⚠️ <strong>Ojo:</strong> si en alguna maceta no sale ninguna semilla en diez días, vuelva a sembrar las tres a la vez. Es mejor empezar de nuevo que comparar plantas de distinta edad.</p>
<p>⚠️ <strong>Un resultado que puede sorprender:</strong> la planta de la maceta C (oscuridad) suele crecer más alta que las otras, pero delgada, con el tallo débil y las hojas pálidas o amarillentas: se estira buscando la luz. No es un error del experimento.</p></div>
<p class="fuente">Procedimiento escrito por el prof. José M. Fernández para esta lección.</p>"""

    s3 = f"""<p>Seguir un procedimiento no es solo leer los pasos: es imaginar cómo queda todo después de cada uno. Antes de hacer algo, pregúntese: ¿qué paso va antes?, ¿qué tengo cuando termino este paso?, ¿qué pasaría si me lo salto?</p>
{C.caja("tip", "Ejecución mental", "<p>Cierre los ojos un momento e imagine que tiene las tres macetas delante. Recorra los pasos 1 a 6 en voz alta: ¿qué tiene en las manos en cada uno? Después responda.</p>")}
{P("Seguir 1", "¿Qué paso va justo <strong>después</strong> de sembrar las semillas?", ["Medir las plantitas con la regla", "Regar por primera vez con 60&nbsp;ml", "Meter la maceta C en la caja"], 1,
   {0: "Medir es el paso 6, cuando ya hay brotes.", 2: "Eso se hace el día 0, en el paso 6."}, "El <strong>paso 4</strong>: regar por primera vez.")}
{P("Seguir 2", "Al terminar el paso 5, ¿qué tiene?", ["Tres macetas separadas según la luz que reciben", "Nueve semillas remojadas en un vaso con agua", "Tres macetas con brotes, juntas en el mismo lugar"], 2,
   {0: "Se separan en el paso 6, el día 0.", 1: "Eso es al terminar el paso 1."}, "<strong>Tres macetas con brotes, juntas</strong>: se separan en el paso 6.")}
{P("Seguir 3", "¿Por qué se dejan germinar las tres macetas <strong>juntas</strong> antes de separarlas?", ["Para que las tres empiecen el experimento en igualdad", "Porque la caja de cartón todavía no está lista", "Porque así se gasta menos agua al regar"], 0,
   {1: "No es por la caja.", 2: "El agua es la misma de todas formas."}, "Si una empezara con otra luz, se compararían plantas que no salieron en las mismas condiciones.")}
{P("Seguir 4", "¿Qué pasaría si se mide <strong>después</strong> de regar, y no antes?", ["No pasaría nada: el orden de esos dos pasos da igual", "La tierra mojada podría mover las plantitas y cambiar la medida", "Las plantas crecerían más rápido ese día por el agua"], 1,
   {0: "El paso 8 dice «antes de regar» por una razón.", 2: "El agua no hace crecer la planta en minutos."}, "Por eso el paso 8 dice «antes de regar»: así siempre se mide en las mismas condiciones.")}
{P("Seguir 5", "Una semilla de la maceta B no germinó, pero las otras dos sí. ¿Qué dice el procedimiento?", ["Hay que volver a sembrar las tres macetas desde cero", "Hay que pasar una plantita de la maceta A a la B", "Nada obliga a empezar de nuevo: solo si no sale ninguna en diez días"], 2,
   {0: "La advertencia habla de cuando no sale ninguna.", 1: "Eso cambiaría las condiciones."}, "La advertencia habla de cuando no sale <strong>ninguna</strong> semilla en una maceta.")}
{C.caja("tip", "Si tiene con quién practicar", "<p>Uno lee en voz alta un procedimiento de la vida diaria (una receta, cómo poner una lavadora) saltándose un paso a propósito. El otro tiene que descubrir cuál falta.</p>")}"""

    s4 = f"""<p>Un <strong>diagrama de flujo</strong> representa un procedimiento con cajas y flechas: cada caja es un paso y cada flecha dice «después». Algunas cajas tienen una pregunta y, según la respuesta, el camino sigue por un lado o por otro.</p>
{flujo()}
{C.caja("tip", "Lo que hace el diagrama", "<p>Convierte la advertencia del texto (⚠️ «si no sale ninguna semilla en diez días…») en una <strong>decisión</strong> con varios caminos, y convierte «cada dos días» en un <strong>ciclo</strong> que se repite. Es lo que mejor sabe hacer un diagrama de flujo.</p>")}
{P("Diagrama 1", "¿Qué parte del texto se convirtió en la caja de <strong>decisión</strong>?", ["La lista de materiales del principio", "La advertencia sobre las semillas que no germinan", "La pregunta que el experimento quiere responder"], 1,
   {0: "Los materiales no tienen caminos.", 2: "La pregunta del experimento no es una decisión."}, "El ⚠️ del texto se convierte en una pregunta con caminos distintos.")}
{P("Diagrama 2", "¿Qué indica la caja del <strong>ciclo</strong> (↻)?", ["Que esos pasos se repiten cada dos días", "Que hay que volver a empezar todo el experimento", "Que ese paso se puede saltar si no hay tiempo"], 0,
   {1: "Solo se repiten esos pasos.", 2: "No se salta."}, "Medir, anotar, fotografiar y regar se repite hasta el día 20 o 21.")}"""

    s5 = f"""<p>El mismo experimento puede contarse de varias formas. Cada una muestra unas cosas mejor que otras. Compararlas es parte del estándar: ¿qué da el texto que no da la imagen?, ¿qué da la imagen que no da el texto?</p>
<h3>La infografía</h3>
<figure class="foto-exp"><a href="{IMG}infografia-experimento-luz.svg" target="_blank" rel="noopener"><img src="{IMG}infografia-experimento-luz.svg" alt="Infografía del experimento en dos fases. Fase 1, preparación y germinación: remojar las semillas, sembrar y regar igual las tres macetas, dejarlas germinar juntas. Día 0. Fase 2, ubicación, registro y análisis: separar según la luz (A junto a una ventana soleada, B en un rincón, C dentro de una caja cerrada), regar y medir cada dos días del día 1 al 20, y comparar el día final. Abajo: la única diferencia entre A, B y C es la luz." loading="lazy" width="1600" height="1000"></a>
<figcaption>Guía paso a paso: el efecto de la luz en el crecimiento de una planta. Pulse la imagen para verla en grande.</figcaption></figure>
{C.tabla("Comparación: el texto del procedimiento y la infografía", ["Aspecto", "El texto", "La infografía"],
         [["Número de pasos", "9 pasos numerados seguidos.", "6 pasos en dos fases, separadas por el día 0."],
          ["Medidas exactas", "Las da todas: 8 a 12 horas, 2 a 3&nbsp;cm, 60&nbsp;ml, 5 a 8 días.", "Da casi todas, pero no la cantidad de agua."],
          ["Dónde va cada maceta", "Lo dice en una oración.", "Lo muestra: se ve la ventana, el rincón y la caja."],
          ["Hasta qué día se mide", "Hasta el día 20 o 21.", "Del día 1 al día 20."],
          ["Qué hacer si no germinan", "Lo explica en la advertencia.", "No lo menciona."]])}
<h3>El video</h3>
<p>El mismo procedimiento, ahora en un video de unos seis minutos: diapositivas ilustradas con una voz que explica cada paso. Mírelo completo y fíjese en tres cosas: qué coincide con el texto, qué añade y qué <strong>no</strong> coincide.</p>
<div class="video-caja"><iframe src="https://www.youtube-nocookie.com/embed/3nYqfImBu94" title="Video: El efecto de la luz en el crecimiento de una planta, procedimiento paso a paso" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture; fullscreen" allowfullscreen></iframe></div>
<p>Si el video no se ve aquí, <a href="https://youtu.be/3nYqfImBu94" target="_blank" rel="noopener noreferrer">ábralo en YouTube</a> (se abre en una pestaña nueva). Puede activar los subtítulos con el botón <strong>CC</strong>.</p>
<details class="caja caja-tip"><summary><strong>Lo que muestra el video, parte por parte</strong></summary>
<p><strong>Inicio.</strong> Título «Procedimiento paso a paso» y un índice con las seis partes.</p>
<p><strong>1 · Preparación y materiales.</strong> La pregunta «¿Cuál es la hipótesis principal del experimento?». La lista de materiales: 9 semillas, 3 macetas, etiquetas, regla y agua. Paso 1: poner las 9 semillas en un vaso de agua; paso 2: remojarlas de 8 a 12 horas.</p>
<p><strong>2 · Siembra paso a paso.</strong> Cuatro pasos unidos con flechas: llenar con tierra hasta 2&nbsp;cm del borde, poner las etiquetas A, B y C, sembrar 3 semillas por maceta a 2–3&nbsp;cm de profundidad y echar 60&nbsp;ml de agua a cada una. Después, dejar germinar las macetas con luz indirecta hasta que salgan los brotes.</p>
<p><strong>3 · Medición del Día 0.</strong> «El Día 0 no ocurre cuando se entierran las semillas»: es el día en que las tres macetas tienen brotes. Acciones: medir, anotar los datos y tomar una foto del grupo. Una tabla indica dónde va cada maceta: A, luz plena, en la ventana; B, poca luz, en un rincón; C, ninguna luz, en una caja; todas a la misma temperatura.</p>
<p><strong>4 · Monitoreo de 21 días.</strong> Del día 1 al 21, regar igual a las tres, cada dos días y a la misma hora. Los días pares, medir y anotar la altura, el color y el número de hojas antes de regar. Una tabla dice cómo se mide cada cosa: la altura con la regla, el color mirando y las hojas contando.</p>
<p><strong>5 · Resultados y deducción.</strong> «¿Qué planta creció más bajo sus condiciones?» y «Compare el promedio calculado de altura con su hipótesis original».</p>
<p><strong>6 · Conclusiones finales.</strong> Promedio de altura frente a hipótesis original, y la pregunta «¿Se cumplió su hipótesis?», con un dibujo de tres plantas: luz plena, poca luz y oscuridad.</p></details>
<h3>Compare: el texto, la infografía y el video</h3>
{C.tabla("Qué muestra mejor cada formato del procedimiento", ["Formato", "Lo que hace mejor", "Lo que le falta o hay que revisar"],
         [["Texto", "Todas las medidas y la advertencia de qué hacer si no germinan.", "No muestra cómo se ve cada paso."],
          ["Infografía", "Todo el proceso de un vistazo, en una sola página.", "No da la cantidad de agua ni la advertencia."],
          ["Video", "Una voz que explica cada paso mientras se ve; aclara muy bien qué es el Día 0.", "Algunos dibujos no coinciden con el texto: hay que verlo con ojo crítico."]])}
{C.caja("ojo", "Mire con ojo crítico", "<p>Los dibujos del video se hicieron con inteligencia artificial, y algunos tienen errores. Busque, por ejemplo, cuántas macetas aparecen en la diapositiva de los materiales, de qué clase son las semillas y cómo es la planta de la oscuridad en el dibujo final. ¿Coincide con lo que dice el texto de la sección 2 (⚠️ «Un resultado que puede sorprender»)? Un buen lector no cree una imagen solo porque se ve bonita: la compara con el texto.</p>")}
{P("Formatos 1", "¿Qué información da el <strong>texto</strong> que <strong>no</strong> da la infografía?", ["Que la maceta C va dentro de una caja", "La cantidad exacta de agua: 60&nbsp;ml", "Que las semillas se remojan de 8 a 12 horas"], 1,
   {0: "La infografía lo dibuja.", 2: "La infografía también lo dice."}, "La infografía dice «la misma cantidad de agua», pero no <strong>cuánta</strong>.")}
{P("Formatos 2", "En el dibujo final del video, la planta de la oscuridad aparece <strong>pequeña</strong>. ¿Qué dice el texto?", ["Que no llega a germinar en ningún caso", "Que crece igual que la planta de la ventana", "Que suele crecer más alta, pero delgada y pálida"], 2,
   {0: "Sí germina.", 1: "No: crece distinto."}, "El dibujo <strong>contradice</strong> el texto: por eso hay que comparar los formatos.")}"""

    g = G.lineas("Altura promedio de las plantas de cada maceta, en centímetros", [f"{d}" for d in DIAS],
                 [("A · luz plena", ALT["A"]), ("B · poca luz", ALT["B"]), ("C · oscuridad", ALT["C"])], 0, 20, 4, "Centímetros", ejeX="Día del experimento",
                 dec=1, nc="Día", unidad="altura promedio en cm", fuente=F_EXP, valores=False, xs=DIAS, alto=380)
    s6 = f"""<p>El autor de este curso hizo el experimento en su casa, con sus tres macetas, entre el 14 de septiembre y el 12 de octubre de 2026. Siguió el procedimiento, anotó todo en una <strong>bitácora</strong> (un diario del experimento) y tomó fotos. Mírelas en orden y compárelas con los pasos de la sección 2.</p>
<div class="fotos-exp">
{foto("exp-luz-preparacion.jpg", "Un vaso con agua y semillas de frijol en el fondo, junto a tres macetas con tierra marcadas A (luz plena), B (poca luz) y C (oscuridad), sobre una mesa de madera.", "<strong>Pasos 1 y 2</strong> (14 de septiembre): las semillas en remojo y las macetas marcadas.")}
{foto("exp-luz-germinacion.jpg", "Las tres macetas juntas en la mesa. En A y en C asoman pequeños brotes verdes; en B todavía no se ve ninguno.", "<strong>Paso 5</strong> (20 de septiembre): asoman los primeros brotes en A y C; se espera un día más.")}
{foto("exp-luz-dia0.jpg", "Las tres macetas con plantitas de dos hojas, junto a una regla. La maceta C está dentro de una caja de cartón abierta.", "<strong>Paso 6, día 0</strong> (21 de septiembre): se mide y se toma la foto con la regla antes de separar las macetas.")}
{foto("exp-luz-ubicacion.jpg", "Tres fotos lado a lado: la maceta A junto a una ventana, con plantas verdes y hojas anchas; la B en un rincón, con tallos largos y delgados que se inclinan; la C dentro de una caja, con tallos muy largos, blancos y doblados.", "<strong>Pasos 7 y 8</strong>: cada maceta en su lugar. Fíjese en el color y en la forma de los tallos.")}
{foto("exp-luz-final.jpg", "Las tres macetas juntas el día final, con una regla. A: plantas bajas, verde oscuro, con muchas hojas. B: tallos más altos, delgados y verde claro. C: las más altas, de tallos blancos y amarillentos que no se sostienen.", "<strong>Paso 9, día final</strong> (12 de octubre): las tres macetas juntas para comparar.")}
</div>
<h3>Los datos de la bitácora</h3>
{g}
{C.tabla("Resultados del día final (día 21), según la bitácora", ["Maceta", "Altura promedio", "Hojas", "Cómo estaba la planta"],
         [["A · luz plena", "10.2&nbsp;cm", "12 a 14", "La más baja, pero con tallos gruesos, hojas grandes y verde oscuro."],
          ["B · poca luz", "14.5&nbsp;cm", "6 a 8", "Tallo alargado y delgado, inclinado hacia la luz. Hojas pequeñas, verde claro."],
          ["C · oscuridad", "18.8&nbsp;cm", "2, muy pequeñas", "La más alta, pero no se sostiene sola. Blanca y amarilla por falta de clorofila."]])}
<p class="fuente">{F_EXP} La bitácora registra los días 2, 4, 6, 8, 10, 14 y 20, y el día final.</p>
<div class="texto-breve"><p><strong>Conclusión de la bitácora:</strong> «La falta de luz provoca que la planta crezca rápidamente buscando el sol, pero debilita su estructura y le impide producir clorofila».</p></div>
{C.caja("tip", "Una palabra nueva: etiolación", "<p>La bitácora llama <strong>etiolación</strong> a lo que le pasó a la maceta C: una planta sin luz se estira muy rápido, con el tallo largo y débil, y pierde el color verde. Es justo lo que anunciaba la advertencia ⚠️ «Un resultado que puede sorprender».</p>")}
{P("Resultados 1", "¿Qué maceta creció <strong>más alta</strong>?", ["La A, junto a la ventana", "La B, en el rincón", "La C, en la caja cerrada"], 2,
   {0: "La A fue la más baja: 10.2&nbsp;cm.", 1: "La B quedó en medio: 14.5&nbsp;cm."}, "La <strong>C</strong>: 18.8&nbsp;cm. Pero más alta no quiere decir más sana.")}
{P("Resultados 2", "¿Qué conclusión respaldan los datos y las fotos?", ["La planta con más luz creció menos, pero fue la más sana.", "La oscuridad es lo mejor para que crezca una planta de frijol.", "Las tres plantas crecieron igual, porque recibieron la misma agua."], 0,
   {1: "Creció más, pero débil, blanca y sin sostenerse.", 2: "Las alturas son muy distintas: 10.2, 14.5 y 18.8&nbsp;cm."}, "La A fue la más baja, pero la más verde, con más hojas y el tallo más firme.")}
{P("Resultados 3", "Entre el día 10 y el día 14 hay cuatro días, no dos. ¿Qué paso del procedimiento no se cumplió del todo?", ["El paso 6: medir y separar las macetas", "El paso 8: medir y anotar cada dos días", "El paso 9: comparar el día final"], 1,
   {0: "El día 0 sí se midió.", 2: "El día final sí se comparó."}, "El paso 8 pide medir <strong>cada dos días</strong>. En un experimento real a veces se pierde una medición; un buen informe lo dice.")}"""

    secciones = [("s1", "Cómo está hecho un procedimiento", s1), ("s2", "Lectura: el efecto de la luz en una planta", s2), ("s3", "Seguir los pasos", s3),
                 ("s4", "Del texto al diagrama de flujo", s4), ("s5", "El texto, la infografía y el video", s5), ("s6", "Los resultados del experimento", s6)]
    tarea = [("Su hipótesis.", "Antes de mirar otra vez los resultados, escriba qué maceta esperaba que creciera más alta y cuál más sana, con una oración que empiece con «Si…, entonces…, porque…». ¿Se cumplió?"),
             ("Su procedimiento.", "Escriba en pasos numerados algo que sepa hacer bien (una receta, cambiar una llanta, preparar un biberón). Use verbos en imperativo y al menos dos medidas exactas."),
             ("Su diagrama.", "Convierta su procedimiento en un diagrama de flujo con al menos una pregunta de decisión."),
             ("Si se anima.", "Haga el experimento en su casa y compare sus resultados con los de la bitácora.")]
    quiz = [
        ("¿Cuál es el <strong>primer</strong> paso del procedimiento?", ["Remojar las semillas", "Sembrar tres semillas por maceta", "Preparar y marcar las macetas"], 0, {1: "Ese es el paso 3.", 2: "Ese es el paso 2."}, "<strong>Remojar</strong> las semillas."),
        ("¿Qué paso va justo <strong>antes</strong> de medir y separar las macetas?", ["Dejar germinar las tres juntas", "Regar por primera vez las macetas", "Comparar los promedios de altura"], 0, {1: "Ese es el paso 4.", 2: "Ese es el último."}, "El paso 5: <strong>dejar germinar</strong>."),
        ("¿Qué es el <strong>día 0</strong>?", ["El día en que las tres macetas ya tienen brotes", "El día en que se ponen las semillas en agua", "El día en que se compara con la hipótesis"], 0, {1: "Eso es la noche antes de sembrar.", 2: "Eso es el día final."}, "Cuando las tres tienen <strong>brotes</strong>."),
        ("¿Dónde se coloca la maceta B?", ["En un rincón, lejos de la ventana", "Junto a una ventana muy soleada", "Dentro de una caja de cartón cerrada"], 0, {1: "Esa es la A.", 2: "Esa es la C."}, "En un <strong>rincón</strong>."),
        ("¿Cuál es una <strong>variable controlada</strong> del experimento?", ["La cantidad de agua de cada riego", "La cantidad de luz de cada maceta", "La altura de cada planta al final"], 0, {1: "Esa es la independiente.", 2: "Esa es la dependiente."}, "El <strong>agua</strong>: es igual en las tres."),
        ("¿Por qué el experimento cambia <strong>solo la luz</strong>?", ["Para saber que el efecto se debe a la luz", "Para que el experimento dure menos días", "Porque es la variable más fácil de medir"], 0, {1: "No es por el tiempo.", 2: "La luz no se mide: se cambia."}, "Para saber que el efecto es de la <strong>luz</strong>."),
        ("¿Desde dónde hasta dónde se mide la altura de la planta?", ["Desde la tierra hasta el punto más alto del tallo", "Desde el platito de abajo hasta la hoja más estirada", "Desde el borde de la maceta hasta la punta de una hoja"], 0, {1: "No se mide desde el platito.", 2: "No se mide desde el borde."}, "Desde la <strong>tierra</strong> hasta lo más alto del <strong>tallo</strong>."),
        ("Al terminar el paso 3, ¿qué tiene?", ["Tres macetas con semillas sembradas, todavía sin regar", "Tres macetas con brotes de unos pocos centímetros", "Nueve semillas dentro de un vaso con agua"], 0, {1: "Los brotes salen después del paso 5.", 2: "Eso es después del paso 1."}, "Semillas sembradas, <strong>sin regar</strong> todavía."),
        ("En el diagrama de flujo, ¿qué representa una caja con una pregunta?", ["Una decisión con dos o más caminos", "Un paso que se repite varias veces", "Un material que hace falta comprar"], 0, {1: "Eso es el ciclo.", 2: "No."}, "Una <strong>decisión</strong>."),
        ("¿Qué dice la infografía sobre el riego que el texto dice de otra forma?", ["Dice «la misma cantidad de agua», sin dar la cifra", "Dice que hay que regar todos los días a la misma hora", "Dice que la maceta C no se riega nunca"], 0, {1: "Dice cada dos días.", 2: "La C también se riega."}, "No da la cifra de <strong>60&nbsp;ml</strong>."),
        ("Según la bitácora, ¿qué maceta tenía más hojas el día final?", ["La A, con luz plena", "La B, con poca luz", "La C, en la oscuridad"], 0, {1: "La B tenía de 6 a 8.", 2: "La C solo tenía 2."}, "La <strong>A</strong>: de 12 a 14 hojas."),
        ("¿Qué es la <strong>etiolación</strong>?", ["Lo que le pasa a una planta sin luz: se estira y pierde el verde", "El momento en que la semilla saca el primer brote", "La medida de la altura de la planta con una regla"], 0, {1: "Eso es la germinación.", 2: "Eso es medir."}, "Una planta sin luz se <strong>estira</strong> y pierde el <strong>verde</strong>."),
    ]
    filas = [
        ("Partes y variables", "Reconozco las partes de un procedimiento y las tres variables.", "Confundo a veces la independiente y la dependiente.", "No las distingo (<a href=\"#s1\">repase la sección 1</a>)."),
        ("Seguir los pasos", "Sé qué va antes y después, y qué pasa si me salto un paso.", "Sigo el orden, pero no veo las consecuencias.", "Me pierdo en los pasos (<a href=\"#s3\">repase la sección 3</a>)."),
        ("Formatos", "Comparo texto, diagrama, infografía y video, y veo qué da cada uno.", "Veo las diferencias más claras.", "No sé qué comparar (<a href=\"#s5\">repase la sección 5</a>)."),
        ("Resultados", "Leo la gráfica y las fotos y saco una conclusión respaldada.", "Leo los datos, pero dudo en la conclusión.", "No relaciono los datos con las fotos (<a href=\"#s6\">repase la sección 6</a>)."),
    ]
    cierre = "<p>Ya sigue y analiza un procedimiento científico en texto, diagrama, infografía, video y fotos. Con esto termina el Tema 6. En el Tema 7 pasará a escribir: un <strong>texto argumentado</strong> con tesis, razones con hechos y transiciones.</p>"
    glosario = [("Procedimiento", "Serie de pasos en orden para hacer algo."), ("Variable independiente", "Lo que se cambia a propósito en un experimento."),
                ("Variable dependiente", "Lo que se mide para ver el efecto."), ("Variable controlada", "Lo que se mantiene igual para que la comparación sea justa."),
                ("Diagrama de flujo", "Dibujo de un procedimiento con cajas, flechas, decisiones y ciclos."), ("Bitácora", "Diario donde se anota lo que pasa en un experimento, con fechas y medidas."),
                ("Etiolación", "Lo que le pasa a una planta sin luz: se estira, se debilita y pierde el color verde.")]
    conexion = ("<p>En la Lección 4.1 de este nivel leyó estructuras de texto, entre ellas la secuencia. En las Lecciones 6.1 y 6.2 leyó gráficas y textos con datos. Hoy junta todo: un procedimiento en varios formatos y sus resultados.</p>"
                "<p><strong>Lo que necesita:</strong> su cuaderno, auriculares o altavoz para el video y, si quiere hacer el experimento, los materiales de la sección 2.</p>")
    estd = LE.estandares(["R.3.1", "R.7.3", "R.7.2"], base=["R.5.4", "R.7.4"])
    return C.pagina_leccion(N, LE.titulo(N), "Paso a paso, con ojo crítico.", ["Procedimientos", "Ciencias", "Multimedia"],
                            ["<strong>Reconocer</strong> las partes de un procedimiento y sus variables.", "<strong>Seguir</strong> los pasos y prever qué pasa si se cambian.",
                             "<strong>Pasar</strong> de un texto a un diagrama de flujo.", "<strong>Comparar</strong> texto, infografía, video y fotos, y sacar conclusiones de los resultados."],
                            estd, conexion, secciones, tarea, quiz, filas, cierre, ("7-1", LE.titulo("7-1")), glosario, P)


PROC = [("Medir el pulso antes y después del ejercicio", ["Siéntese y descanse cinco minutos.", "Ponga dos dedos en la muñeca, del lado del pulgar, hasta sentir el pulso.", "Cuente los latidos durante 30 segundos y multiplique por dos.", "Anote el resultado como «pulso en reposo».", "Haga sentadillas durante un minuto.", "Mida el pulso otra vez, enseguida y de la misma forma, y anótelo."],
         ["Tome un vaso de agua fría antes de empezar a contar los latidos.", "Cuente los latidos durante cinco minutos seguidos sin parar.", "Pida a otra persona que le tome la presión en el otro brazo."]),
        ("Germinar un frijol en un vaso", ["Moje un poco de algodón y escúrralo.", "Ponga el algodón en el fondo de un vaso transparente.", "Coloque el frijol entre el algodón y la pared del vaso.", "Deje el vaso en un lugar con luz indirecta.", "Humedezca el algodón cada día, sin encharcarlo.", "Observe el frijol y anote los cambios cada día."],
         ["Pinte el frijol con un marcador de color para reconocerlo.", "Ponga el vaso dentro del refrigerador durante toda la noche.", "Llene el vaso de agua hasta el borde para que no se seque."]),
        ("Lavarse bien las manos", ["Mójese las manos con agua limpia.", "Cierre la llave y póngase jabón.", "Frote las manos, entre los dedos y debajo de las uñas, durante al menos 20 segundos.", "Enjuáguese bien las manos con agua limpia.", "Séquese con una toalla limpia o al aire."],
         ["Póngase crema en las manos antes de echarse el jabón.", "Frote las manos solamente cinco segundos, sin tocar las uñas.", "Enjuáguese con el agua de un recipiente que ya se usó."]),
        ("Hacer un filtro de agua casero (solo para observar; esa agua no se bebe)", ["Corte el fondo de una botella de plástico vacía.", "Quite la tapa y ponga la botella boca abajo sobre un vaso.", "Ponga una bola de algodón en el cuello de la botella.", "Agregue capas de carbón, arena fina, arena gruesa y piedritas, en ese orden.", "Vierta despacio agua turbia por arriba.", "Compare el agua que cae en el vaso con el agua turbia."],
         ["Agregue unas gotas de jabón al agua turbia para limpiarla mejor.", "Agite la botella con fuerza para mezclar todas las capas de arena.", "Beba el agua del vaso para ver si sabe distinto de la turbia."]),
        ("El experimento de la luz (Lección 6.3)", ["Remoje las semillas de 8 a 12 horas.", "Prepare y marque las macetas A, B y C.", "Siembre tres semillas por maceta.", "Riegue con la misma cantidad de agua cada maceta.", "Deje germinar las tres macetas juntas.", "El día 0, mida y separe las macetas según la luz.", "Cada dos días, mida antes de regar y anote.", "El día final, compare los promedios con la hipótesis."],
         ["Ponga más agua en la maceta que esté más pequeña.", "Cambie de lugar las macetas cada dos días.", "Siembre cada maceta con un tipo de frijol distinto."])]


def tit(t):
    return f'<p class="rel"><strong>{t}</strong></p>'


def practica():
    por = "Imagine que lo está haciendo: ¿qué necesita tener listo antes de este paso? ¿Qué no puede hacer todavía?"
    m1 = []
    for t, p, _ in PROC:
        m1.append(it(tit(t) + "<p><strong>¿Cuál es el primer paso?</strong></p>", [p[0], p[1], p[-1]], f"Primero: «{p[0]}»", por))
        for i in range(len(p) - 1):
            ant = p[i - 1] if i > 0 else p[-1]
            des = p[i + 2] if i + 2 < len(p) else p[0]
            ops = []
            for o in (p[i + 1], des, ant):
                if o not in ops:
                    ops.append(o)
            m1.append(it(tit(t) + f'<div class="texto-breve"><p>Acaba de hacer este paso: «{p[i]}»</p></div><p><strong>¿Qué paso sigue?</strong></p>', ops, f"Sigue: «{p[i + 1]}»", por))
    ppf = "Recorra los pasos en su mente: ¿en qué momento se queda sin poder seguir? Ojo: un paso puede sonar razonable y aun así arruinar el procedimiento."
    m2 = []
    for t, p, x in PROC:
        for i in range(1, len(p) - 1):
            resto = [q for k, q in enumerate(p) if k != i]
            lista = tit(t) + '<ol class="pasos">' + "".join(f"<li>{q}</li>" for q in resto) + "</ol>"
            m2.append(it(lista + "<p><strong>Falta un paso. ¿Cuál es?</strong></p>", [p[i], x[i % 3], x[(i + 1) % 3]], f"Falta: «{p[i]}». Va entre «{p[i - 1]}» y «{p[i + 1]}».", ppf))

    def fl(cajas):
        return '<ol class="flujo mini" aria-label="Diagrama de flujo">' + "".join(f'<li class="decision">{c[1:]}</li>' if c[0] == "?" else f"<li>{c}</li>" for c in cajas) + "</ol>"

    def tx(t):
        return f'<div class="texto-breve"><p><strong>Texto.</strong> {t}</p></div>'
    T1 = tx("Hierva una taza de agua durante un minuto. Déjela enfriar diez minutos. Agregue una cucharadita de sal y revuelva hasta que no se vea. Si todavía se ve sal, revuelva un minuto más.")
    D1 = fl(["Hervir el agua", "Agregar la sal y revolver", "?¿Todavía se ve sal? Sí: revolver un minuto más. No: terminar."])
    T2 = tx("Para medir la temperatura con un termómetro digital, lávelo con agua y jabón. Póngalo debajo de la lengua y cierre la boca. Espere el pitido, que suele tardar menos de un minuto, y lea el número.")
    D2 = fl(["Lavar el termómetro", "Ponerlo debajo de la lengua", "Esperar el pitido", "Leer la temperatura", "?¿Más de 100.4&nbsp;°F? Sí: anotar como fiebre. No: anotar normal."])
    T3 = tx("Llene una tina con agua. Ponga los objetos uno por uno en el agua: una moneda, un corcho, una llave y una manzana. Anote cuáles flotan y cuáles se hunden.")
    D3 = fl(["Llenar la tina con agua", "Poner un objeto en el agua", "?¿Flota? Anotar «flota» o «se hunde».", "?¿Quedan objetos? Sí: volver al paso 2. No: terminar."])
    ptd = "Busque la opción primero en el texto y después en el diagrama: ¿está en los dos o solo en uno?"
    m3 = [it(e + f"<p><strong>{q}</strong></p>", ops, n, ptd) for e, q, ops, n in [
        (T1 + D1, "¿Qué información da el texto que no da el diagrama?", ["Cuánto tiempo se hierve y se deja enfriar el agua", "Que hay que revolver después de poner la sal", "Que se revuelve otra vez si todavía se ve sal"], "El diagrama no dice «un minuto» ni «diez minutos»; además, se saltó el paso de dejar enfriar."),
        (T1 + D1, "¿Qué paso del texto falta en el diagrama?", ["Dejar enfriar el agua diez minutos", "Hervir el agua durante un minuto", "Agregar la sal y revolverla"], "El diagrama pasa de hervir a agregar la sal."),
        (T2 + D2, "¿Qué información da el diagrama que no da el texto?", ["Qué temperatura se considera fiebre", "Que hay que lavar antes el termómetro", "Que se pone debajo de la lengua y se cierra la boca"], "La decisión del diagrama añade el límite de 100.4&nbsp;°F, que el texto no menciona."),
        (T2 + D2, "¿Qué detalle del texto no aparece en el diagrama?", ["Que el pitido suele tardar menos de un minuto", "Que hay que esperar el pitido del termómetro", "Que al final se lee el número en la pantalla"], "El diagrama dice «esperar el pitido», pero no cuánto suele tardar."),
        (T3 + D3, "¿Qué muestra el diagrama mejor que el texto?", ["Que el paso de poner un objeto se repite con cada uno", "Qué objetos exactos hay que poner en el agua de la tina", "Que la tina se llena con agua antes de empezar a probar"], "La pregunta «¿Quedan objetos?» forma un ciclo que vuelve al paso 2."),
        (T3 + D3, "¿Qué información da el texto que el diagrama no da?", ["La lista de objetos: moneda, corcho, llave y manzana", "Que hay que anotar si cada objeto flota o se hunde", "Que los objetos se ponen en el agua uno por uno"], "El diagrama dice «un objeto», pero no cuáles.")]]
    mods = [("orden", "Ordene: ¿qué paso sigue?", C.om("m1", "Lea el paso que acaba de hacer y elija el que sigue.") + '<p class="fuente">Procedimientos de la vida diaria y de la lección.</p>'),
            ("falta", "¿Qué paso falta?", C.om("m2", "Al procedimiento le falta un paso. Encuéntrelo.")),
            ("diagrama", "Texto y diagrama", C.om("m3", "Compare el texto con el diagrama de flujo."))]
    js = C.js_datos("M1", m1) + C.js_datos("M2", m2) + C.js_datos("M3", m3) + 'creaBanco("m1", M1);\ncreaBanco("m2", M2);\ncreaBanco("m3", M3);\n'
    return C.pagina_practica(N, LE.titulo(N), "Tres actividades · los ejercicios cambian cada vez · dos intentos en cada uno", mods, js)


if __name__ == "__main__":
    LE.construye(N, leccion, practica, horas="Unas 3 a 4 horas")
