# -*- coding: utf-8 -*-
"""LearnGED · Artes del lenguaje (español) · Nivel 4 · Lección 6.2 · Hipótesis, datos y conclusiones.
Fuente: clases_leng4/clase_6-2.html (GEDparaHispanos) y gramatica/n4-l6-2.html, adaptadas al marco de LearnGED.
Datos reales: bitácora y fotos del experimento de la luz del prof. José M. Fernández (14 de septiembre al 12 de octubre de 2026),
publicadas en la Lección 6.3 del Nivel 3. Los experimentos de la sal, la música y los tomates son de ejemplo.
Uso: python3 tools/build_leng4_6_2.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_es as LE
from leng_es import C
from build_leng2_7_1 import taller
from build_leng3_6_1 import it

LE.nivel(4)
N = "6-2"
IMG = "/es/artes-del-lenguaje/nivel-3/img/"
L3 = "/es/artes-del-lenguaje/nivel-3/leccion-6-3.html"
F_EXP = "Experimento, bitácora y fotos del prof. José M. Fernández, del 14 de septiembre al 12 de octubre de 2026."


def foto(arch, alt, cap):
    h = 558 if "dia0" in arch else 670
    return f'<figure class="foto-exp"><img src="{IMG}{arch}" alt="{alt}" loading="lazy" width="1200" height="{h}"><figcaption>{cap}</figcaption></figure>'


def leccion():
    P = C.Practicas()
    s1 = f"""<p>En la Lección 6.1 tradujo los datos del experimento de la luz a una gráfica y a un texto. Ahora hará lo que hace un científico al leer el trabajo de otro: preguntarse si la conclusión se sostiene con los datos. En la prueba de Ciencias del GED y en Artes del lenguaje hay preguntas que piden exactamente eso: ¿qué conclusión respaldan los datos?, ¿cuál va demasiado lejos?, ¿qué habría que hacer para estar más seguros? Y como el experimento lo hizo el profesor de este curso, usted puede ver las fotos, la bitácora y el procedimiento en la <a href="{L3}">Lección 6.3 del Nivel 3</a>.</p>
<ol class="escala" aria-label="La cadena de un experimento"><li>Pregunta</li><li>Hipótesis</li><li>Diseño y variables</li><li>Datos</li><li>Conclusión</li></ol>
{C.tabla("Elementos de un experimento con su definición y su ejemplo en el experimento de la luz", ["Elemento", "Qué es", "En el experimento de la luz"],
         [["Pregunta", "Lo que se quiere averiguar.", "¿Cómo afecta la cantidad de luz al crecimiento de una planta de frijol?"],
          ["Hipótesis", "Una respuesta posible que se pueda comprobar. Suele escribirse: <em>Si…, entonces…, porque…</em>", "Vea la sección 3."],
          ["Variable independiente", "Lo que el investigador cambia a propósito.", "La luz: plena, poca, ninguna."],
          ["Variable dependiente", "Lo que se mide para ver el efecto.", "La altura, el número de hojas, el color y el aspecto del tallo."],
          ["Variables controladas", "Lo que se mantiene igual para que la comparación sea justa.", "El tipo de semilla, el remojo, las macetas, el sustrato, los 60&nbsp;ml de agua cada dos días."],
          ["Conclusión", "Lo que el investigador afirma a partir de los datos.", "Vea la sección 2."]])}
{P("Variables 1", "Una estudiante pone 1 litro de agua en tres ollas iguales: una sin sal, otra con 1 cucharada y otra con 3. Mide cuánto tarda cada una en hervir. ¿Cuál es la variable independiente?", ["Los minutos que tarda en hervir", "La cantidad de sal", "El litro de agua"], 1,
   {0: "Eso es lo que se mide: la dependiente.", 2: "Es igual en las tres: es controlada."}, "Lo que ella <strong>cambia</strong> a propósito.")}"""

    s2 = f"""<p>Lea el método, los resultados y la conclusión. Antes de seguir, escriba en su cuaderno: ¿hay algún dato que no encaje con la conclusión?</p>
<div class="texto-breve"><p><strong>Método.</strong> Nueve semillas de frijol remojadas 12 horas, tres por maceta, en tres macetas iguales con el mismo sustrato. Las macetas estuvieron juntas hasta que brotaron las plantas. El día 0 se midieron los brotes y se separaron: A junto a una ventana (luz plena), B en un rincón (poca luz) y C dentro de una caja cerrada en un clóset (oscuridad). Todas recibieron 60&nbsp;ml de agua cada dos días. Se midió la altura promedio de cada maceta y se anotaron el número de hojas y el color.</p></div>
{C.tabla("Resultados del último día (día 21)", ["Maceta", "Altura promedio", "Hojas", "Aspecto"],
         [["A · luz plena", "10.2&nbsp;cm", "12 a 14", "Tallos gruesos, hojas grandes, verde oscuro."],
          ["B · poca luz", "14.5&nbsp;cm", "6 a 8", "Tallo largo y delgado, inclinado hacia la luz; hojas pequeñas, verde claro."],
          ["C · oscuridad", "18.8&nbsp;cm", "2, muy pequeñas", "La más alta, pero no se sostiene sola; color blanco o amarillo. Desde el día 8, una planta se dobló por su peso."]])}
<div class="fotos-exp">
{foto("exp-luz-dia0.jpg", "Las tres macetas con plantitas de dos hojas, junto a una regla. La maceta C está dentro de una caja de cartón abierta.", "Día 0: medición de los brotes antes de separar las macetas.")}
{foto("exp-luz-final.jpg", "Las tres macetas juntas el día final, con una regla. A: plantas bajas, verde oscuro, con muchas hojas. B: tallos más altos, delgados y verde claro. C: las más altas, de tallos blancos y amarillentos que no se sostienen.", "Día final: comparación con la regla.")}
</div>
<p class="fuente">{F_EXP}</p>
<div class="texto-breve"><p><strong>Conclusión del investigador:</strong> «La falta de luz provoca que la planta crezca rápidamente buscando el sol, pero debilita su estructura y le impide producir clorofila».</p></div>
{P("Resultados 1", "¿Qué maceta tuvo más hojas al final?", ["La A, con luz plena", "La B, con poca luz", "La C, en oscuridad"], 0,
   {1: "Tuvo de 6 a 8.", 2: "Solo tuvo 2, muy pequeñas."}, "La A: de <strong>12 a 14</strong> hojas.")}"""

    s3 = f"""<p>Imagine que, antes de empezar, alguien escribió esta hipótesis. Es la que se le ocurre a la mayoría de la gente:</p>
<div class="texto-breve"><p><strong>Hipótesis:</strong> Si una planta de frijol recibe menos luz, entonces crecerá menos, porque necesita la luz para fabricar su alimento.</p></div>
<p class="fuente">Hipótesis escrita para esta lección, como ejemplo.</p>
<p>Ahora, cotéjela con los datos. La planta con menos luz (C) fue la más alta: 18.8&nbsp;cm, frente a 10.2&nbsp;cm de la de luz plena. Si «crecer» significa «ganar altura», la hipótesis <strong>no se confirmó</strong>: los datos dicen lo contrario.</p>
<p>Pero mire el resto de los datos: la C tenía solo 2 hojas diminutas, no era verde y no se sostenía. La A, la más baja, tenía hasta 14 hojas grandes y tallos gruesos. Si «crecer» significa «desarrollarse sana», la hipótesis <strong>sí apunta</strong> en la dirección correcta.</p>
{C.caja("tip", "Dos lecciones de una vez", "<p>(1) Una hipótesis que no se confirma no es un fracaso: es un resultado, y a veces el más interesante. (2) Importa cómo se mide: la palabra «crecer» era ambigua. Una buena hipótesis dice exactamente qué se va a medir: «tendrá menos altura», «tendrá menos hojas», «será menos verde».</p>")}
{P("Hipótesis 1", "¿Qué hipótesis está mejor formulada?", ["La música clásica es buena para el cerebro de todos", "Si se estudia con música clásica, se recordarán más palabras", "La memoria es muy importante para estudiar"], 1,
   {0: "No dice qué se va a medir.", 2: "No es una predicción que se pueda comprobar."}, "Dice qué se <strong>cambia</strong> y qué se <strong>medirá</strong>.")}"""

    s4 = f"""<p>Una conclusión suele tener varias partes. Hay que evaluarlas una por una, porque unas pueden estar muy bien respaldadas y otras menos. Para cada parte, pregúntese: ¿qué dato lo muestra? ¿Se midió o se observó? ¿Es un dato o una explicación?</p>
{C.tabla("Evaluación, parte por parte, de la conclusión del investigador", ["Parte de la conclusión", "Juicio", "Por qué"],
         [["«La falta de luz provoca que la planta crezca rápidamente…»", "<strong>Respaldada</strong> por datos medidos", "El día 6 la C ya medía 8.5&nbsp;cm, frente a 3.4&nbsp;cm de la A; al final, 18.8 frente a 10.2. Las tres macetas recibieron la misma agua y el mismo sustrato, así que la diferencia de luz es la explicación más probable."],
          ["«…buscando el sol…»", "<strong>Es una explicación</strong>", "No se midió: es una interpretación de por qué crece. Concuerda con lo observado (la planta de B se inclinó hacia la ventana) y con lo que explica la biología, pero es una explicación, no un dato."],
          ["«…pero debilita su estructura…»", "<strong>Respaldada por observación</strong>", "Tallo delgado, una planta que se dobla por su peso el día 8, plantas que no se sostienen solas. Está en la bitácora y en las fotos, aunque el grosor del tallo no se midió con números."],
          ["«…y le impide producir clorofila».", "<strong>Inferida</strong>", "La clorofila da el color verde a las plantas. No se midió: se infiere del color blanco y amarillo de las plantas de C. Es una inferencia razonable, pero un laboratorio la confirmaría con un análisis."]])}
{C.caja("tip", "La pregunta clave", "<p>¿La conclusión dice más de lo que los datos permiten? La del investigador se queda bastante cerca de sus datos: habla de «la planta» en estas condiciones y une lo medido (la altura) con lo observado (el tallo, el color). Para el GED, esa es la destreza: <strong>separar lo medido, lo observado y lo interpretado</strong>.</p>")}
{P("Respaldo 1", "«…y le impide producir clorofila». ¿Qué tipo de afirmación es?", ["Una medición hecha en un laboratorio", "Un dato que se midió con la regla", "Una inferencia razonable a partir del color"], 2,
   {0: "No hubo análisis de laboratorio.", 1: "La regla mide la altura."}, "La clorofila no se midió: se <strong>infiere</strong>.")}"""

    s5 = f"""<p>Estas conclusiones, escritas para la lección, parecen salir del mismo experimento, pero no están sustentadas. Fíjese en el error de cada una:</p>
{C.tabla("Conclusiones no sustentadas sobre el experimento y el error que cometen", ["Conclusión", "Error"],
         [["«Todas las plantas crecen más en la oscuridad».", "<strong>Generaliza de más:</strong> solo se probó el frijol, con tres semillas por maceta."],
          ["«La oscuridad es buena para las plantas, porque crecen más».", "<strong>Ignora datos en contra:</strong> las hojas, el color y el tallo muestran lo contrario."],
          ["«Las plantas de C se debilitaron por falta de agua».", "<strong>Lo contradice el diseño:</strong> las tres recibieron la misma agua."],
          ["«Con más días, la planta de C llegaría al metro de altura».", "<strong>Extrapola sin base:</strong> la C se estaba frenando: del día 0 al 10 ganó 12.2&nbsp;cm, pero del día 14 al 20 solo 1.9&nbsp;cm."],
          ["«La luz solo afecta a la altura».", "<strong>Se queda con un solo dato:</strong> la luz cambió también las hojas, el color y la firmeza."]])}
{P("No sustentada 1", "«En los meses en que se venden más helados, también hay más ahogados en las playas. Los helados causan ahogamientos». ¿Qué error comete?", ["Generaliza a partir de un solo verano", "Confunde que ocurran juntos con que uno cause el otro", "Ignora cuántas playas tiene el país"], 1,
   {0: "No se habla de un solo verano.", 2: "El número de playas no es el problema."}, "Los dos aumentan en verano: el <strong>calor</strong> es la causa común.")}"""

    s6 = f"""<p>Todo experimento tiene límites, también los de los laboratorios más grandes. Reconocerlos no le quita valor: dice cuánta confianza podemos tener en la conclusión y cómo mejorarlo. Un lector crítico siempre los busca.</p>
{C.tabla("Límites del experimento de la luz y cómo se podrían superar", ["Límite", "Por qué importa", "Cómo mejorarlo"],
         [["Tres semillas por maceta y una sola vez", "Con pocos casos, una planta rara cambia mucho el promedio.", "Más semillas y repetir el experimento."],
          ["La luz no se midió con un aparato", "«Poca luz» depende del rincón y del día.", "Medir la luz con un luxómetro o una aplicación del celular."],
          ["El clóset y la caja pueden tener otra temperatura o humedad", "Podría haber una segunda variable además de la luz.", "Medir la temperatura en los tres lugares."],
          ["El día 0 las plantas de C ya eran un poco más altas y pálidas", "Había una pequeña diferencia antes de empezar.", "Repartir las plántulas al azar entre las macetas."],
          ["Solo hay promedios", "No sabemos cuánto variaban las tres plantas de cada maceta.", "Anotar también la altura de cada planta."]])}
{C.caja("tip", "Límite no es error", "<p>Estos límites no anulan la conclusión, porque las diferencias entre las macetas son grandes y coinciden con lo que explica la biología. Pero si las diferencias hubieran sido pequeñas (por ejemplo, 10.2 frente a 10.8&nbsp;cm), con tres semillas no podríamos concluir nada.</p>")}
{C.caja("tip", "Si tiene con quién practicar: «¿Los datos lo respaldan?»", "<p>Una persona propone una conclusión sobre el experimento (correcta o exagerada) y la otra tiene que responder con un dato a favor o en contra.</p>")}
{P("Límites 1", "Con música, 18 palabras recordadas de promedio; en silencio, 17. Diez personas por grupo. ¿Respaldan los datos que «la música mejora mucho la memoria»?", ["Sí: el grupo con música recordó más palabras", "No: la diferencia es de una palabra con pocos voluntarios", "Sí: porque usaron la misma lista de palabras"], 1,
   {0: "Una palabra de diferencia puede deberse al azar.", 2: "Eso es una variable controlada, no una prueba del efecto."}, "Diferencia <strong>pequeña</strong> y grupos <strong>pequeños</strong>.")}"""

    s7 = f"""<p>Escriba un párrafo de 5 a 7 oraciones que evalúe la conclusión del investigador. Debe:</p>
<ul><li>relacionar la hipótesis de la sección 3 con los datos: ¿se confirmó?;</li><li>juzgar al menos dos partes de la conclusión con datos concretos (cifras u observaciones);</li><li>señalar un límite del experimento y cómo se podría mejorar.</li></ul>
{taller("4-6-2", "Mi evaluación de la conclusión", "La hipótesis… (no) se confirmó, porque… La parte «…» está respaldada por… En cambio, «…» es una inferencia… Un límite del experimento es…; se podría mejorar…", 5, 100,
        ["hipótesis", "respaldada", "inferencia", "límite", "mejorar"], ["Digo si la hipótesis se confirmó, con datos.", "Juzgo dos partes de la conclusión.", "Separo lo medido, lo observado y lo interpretado.", "Señalo un límite y propongo una mejora."])}
<h3>Rúbrica: así se evaluará su trabajo</h3>
{C.tabla("Rúbrica de la evaluación científica: tres criterios en cuatro niveles", ["Criterio", "4 · Excelente", "3 · Bien", "2 · En camino", "1 · Inicial"],
         [["Relaciona hipótesis, datos y conclusión", "Explica si la hipótesis se confirmó, con datos, y cómo llega el investigador a su conclusión", "Relaciona dos de los tres elementos", "Los menciona por separado", "Los confunde"],
          ["Juzga si los datos respaldan la conclusión", "Evalúa parte por parte, distinguiendo lo medido, lo observado y lo interpretado", "Evalúa la conclusión con datos, sin separar sus partes", "Opina sin datos", "No la evalúa"],
          ["Detecta conclusiones no sustentadas", "Señala lo que no se sostiene o un límite, y propone cómo mejorarlo", "Señala un límite sin propuesta", "Límite vago («faltan datos»)", "No ve ninguno"]])}
<p><strong>Total:</strong> 12 puntos.</p>"""

    secciones = [("s1", "La cadena de un experimento", s1), ("s2", "El informe del experimento de la luz", s2), ("s3", "¿Se confirmó la hipótesis?", s3),
                 ("s4", "¿Los datos respaldan la conclusión?", s4), ("s5", "Conclusiones que no se sostienen", s5), ("s6", "Los límites de un experimento", s6), ("s7", "Taller: evalúe la conclusión", s7)]
    tarea = [("El taller.", "Termine su evaluación y revísela con la rúbrica."),
             ("Una hipótesis precisa.", "Reescriba la hipótesis de la sección 3 para que diga exactamente qué se medirá. Escriba dos versiones: una sobre la altura y otra sobre las hojas."),
             ("Diseñe una mejora.", "En cinco oraciones, explique cómo repetiría el experimento para tener más confianza en la conclusión.")]
    quiz = [
        ("¿Qué es una <strong>hipótesis</strong>?", ["Una respuesta posible que se puede comprobar", "La conclusión final de un experimento", "La lista de materiales que se usan"], 0, {1: "La conclusión va al final.", 2: "No."}, "Suele escribirse: <em>Si…, entonces…, porque…</em>"),
        ("¿Qué es la <strong>variable dependiente</strong>?", ["Lo que se mide para ver el efecto", "Lo que el investigador cambia a propósito", "Lo que se mantiene igual"], 0, {1: "Esa es la independiente.", 2: "Esas son las controladas."}, "Lo que se <strong>mide</strong>."),
        ("En el experimento de la luz, ¿cuál es una variable <strong>controlada</strong>?", ["Los 60&nbsp;ml de agua cada dos días", "La cantidad de luz", "La altura de las plantas"], 0, {1: "Es la independiente.", 2: "Es la dependiente."}, "Igual en las tres macetas."),
        ("¿Se confirmó la hipótesis «con menos luz, crecerá menos» en cuanto a la altura?", ["No: la planta sin luz fue la más alta", "Sí: la planta sin luz fue la más baja", "No se midió la altura"], 0, {1: "Fue al revés.", 2: "Sí se midió."}, "18.8&nbsp;cm frente a 10.2&nbsp;cm."),
        ("¿Por qué era ambigua la palabra «crecer» en la hipótesis?", ["Podía significar ganar altura o desarrollarse sana", "Porque está mal escrita", "Porque no se puede medir nada"], 0, {1: "No.", 2: "Sí se puede: hay que decir qué."}, "Una buena hipótesis dice qué se <strong>medirá</strong>."),
        ("«…buscando el sol…» es…", ["una explicación, no un dato", "un dato medido con regla", "una variable controlada"], 0, {1: "No se midió.", 2: "No."}, "Interpreta <strong>por qué</strong>."),
        ("¿Qué respalda que la oscuridad «debilita su estructura»?", ["Observaciones: tallos delgados y plantas que no se sostienen", "Una medición del grosor con un aparato", "El número de semillas sembradas"], 0, {1: "El grosor no se midió.", 2: "No."}, "Respaldada por <strong>observación</strong>."),
        ("«Todas las plantas crecen más en la oscuridad». ¿Qué error comete?", ["Generaliza de más: solo se probó el frijol", "Contradice el diseño", "Extrapola a más días"], 0, {1: "No.", 2: "No."}, "Una sola especie, pocas semillas."),
        ("«Las plantas de C se debilitaron por falta de agua». ¿Qué error comete?", ["Lo contradice el diseño: todas recibieron la misma agua", "Generaliza a otras especies", "Ignora el color"], 0, {1: "No.", 2: "No."}, "El agua era <strong>controlada</strong>."),
        ("¿Por qué no se puede decir que la planta C llegaría al metro?", ["Su crecimiento se estaba frenando", "Porque no se midió nunca", "Porque era la más baja"], 0, {1: "Sí se midió.", 2: "Era la más alta."}, "Solo 1.9&nbsp;cm del día 14 al 20."),
        ("¿Qué límite tiene el experimento?", ["Solo tres semillas por maceta y una sola vez", "Que se usaron macetas iguales", "Que se regó con la misma agua"], 0, {1: "Eso es bueno: controla variables.", 2: "Eso es bueno: controla variables."}, "Pocos casos."),
        ("¿Un límite anula la conclusión?", ["No necesariamente: indica cuánta confianza tener", "Sí, siempre", "Solo si el experimento se hizo en casa"], 0, {1: "No.", 2: "Todos los experimentos tienen límites."}, "Límite no es <strong>error</strong>."),
    ]
    filas = [
        ("Hipótesis y variables", "Identifico la hipótesis y las tres clases de variables.", "Confundo a veces la dependiente y la independiente.", "No las distingo (<a href=\"#s1\">repase la sección 1</a>)."),
        ("Respaldo", "Separo lo medido, lo observado y lo interpretado.", "Sé si hay datos, pero no los separo.", "Acepto cualquier conclusión (<a href=\"#s4\">repase la sección 4</a>)."),
        ("Límites", "Señalo límites y propongo mejoras.", "Señalo un límite.", "No veo ninguno (<a href=\"#s6\">repase la sección 6</a>)."),
    ]
    cierre = "<p>Ya evalúa si los datos respaldan una conclusión. En la próxima lección aprenderá a <strong>sintetizar fuentes científicas diversas</strong>.</p>"
    glosario = [("Hipótesis", "Respuesta posible que se puede comprobar."), ("Variable independiente", "Lo que se cambia a propósito."), ("Variable dependiente", "Lo que se mide."),
                ("Variable controlada", "Lo que se mantiene igual."), ("Extrapolar", "Suponer qué pasaría más allá de los datos medidos."), ("Clorofila", "Sustancia que da el color verde a las plantas y les permite usar la luz.")]
    conexion = (f"<p>En la <a href=\"{L3}\">Lección 6.3 del Nivel 3</a> leyó el procedimiento del experimento de la luz, y en la 6.1 de este nivel tradujo sus datos. Hoy juzga si su conclusión se sostiene.</p>"
                "<p><strong>Lo que necesita:</strong> su cuaderno para cotejar la conclusión con los datos.</p>")
    estd = LE.estandares(["R.8.3", "R.8.4"], base=["R.2.8"])
    return C.pagina_leccion(N, LE.titulo(N), "¿La conclusión se sostiene con los datos?", ["Ciencias", "Evaluación"],
                            ["<strong>Identificar</strong> la pregunta, la hipótesis y las variables de un experimento.", "<strong>Decidir</strong> si los datos confirman la hipótesis.",
                             "<strong>Separar</strong> en una conclusión lo medido, lo observado y lo interpretado.", "<strong>Reconocer</strong> conclusiones no sustentadas y los límites de un experimento."],
                            estd, conexion, secciones, tarea, quiz, filas, cierre, ("6-3", LE.titulo("6-3")), glosario, P)


E1 = "Una estudiante quiere saber si la sal hace hervir antes el agua. Pone 1 litro de agua en tres ollas iguales, en el mismo fogón: una sin sal, otra con 1 cucharada y otra con 3. Mide cuántos minutos tarda cada una en hervir."
E2 = "Un grupo prueba si la música clásica ayuda a memorizar. Veinte voluntarios estudian la misma lista de 30 palabras durante 10 minutos: diez con música y diez en silencio. Después cuentan cuántas palabras recuerda cada uno."
E3 = "Un jardinero riega cuatro tomateras con distinta cantidad de agua al día (0.5, 1, 1.5 y 2 litros) durante un mes. Todas están en el mismo patio y tienen la misma tierra. Al final pesa los tomates de cada planta."
LUZ = "Experimento de la luz: maceta A con luz plena, B con poca luz, C en oscuridad; misma agua y mismo sustrato."
HIP = [(E1, "¿Cuál es la variable independiente?", ["La cantidad de sal en cada olla", "Los minutos que tarda en hervir", "La cantidad de agua"], "Es lo que la estudiante cambia."),
       (E1, "¿Cuál es la variable dependiente?", ["Los minutos que tarda en hervir", "La cantidad de sal en cada olla", "El tamaño y el material de las ollas"], "Es lo que se mide."),
       (E1, "¿Cuál es una variable controlada?", ["El litro de agua en cada olla", "La cantidad de sal en cada olla", "El tiempo que tarda en hervir"], "Se mantiene igual en las tres."),
       (E2, "¿Qué hipótesis está mejor formulada?", ["Si se estudia con música clásica, se recordarán más palabras", "La música clásica es buena para el cerebro de todas las personas", "La memoria es muy importante para estudiar cualquier materia"], "Dice qué se cambia y qué se medirá."),
       (E3, "¿Cuál es la variable dependiente?", ["El peso de los tomates", "La cantidad de agua al día", "El tipo de tierra"], "Lo que se mide al final."),
       (E3, "¿Cuál es una variable controlada?", ["La tierra y el patio", "Los litros de agua al día", "El peso de los tomates"], "Iguales para las cuatro plantas."),
       (LUZ, "¿Cuál es la variable independiente?", ["La cantidad de luz", "La altura de las plantas", "Los 60&nbsp;ml de agua"], "Lo único que cambia entre las macetas."),
       ("Hipótesis: «Si una planta recibe menos luz, entonces crecerá menos». Resultado: la planta sin luz fue la más alta, pero con 2 hojas y sin color verde.", "¿Qué conclusión sobre la hipótesis es la más precisa?", ["En altura no se confirmó; en hojas y color, sí apunta bien", "Se confirmó por completo en todos los datos medidos", "No se puede decir nada porque faltan datos de altura"], "Depende de qué se entienda por «crecer».")]
RES = [("Datos: sin sal, 9 min; 1 cucharada, 9 min; 3 cucharadas, 9.5 min. Conclusión: «La sal hace que el agua hierva mucho antes».", ["No: los tiempos son casi iguales y la de más sal tardó más", "Sí: la olla con sal hirvió antes que las otras dos", "Sí: porque se usaron tres ollas iguales en el fogón"], "Los datos dicen casi lo contrario."),
       ("Datos: con música, 18 palabras de promedio; en silencio, 17. Diez personas por grupo. Conclusión: «La música clásica mejora mucho la memoria».", ["No: la diferencia es de una palabra con pocos voluntarios", "Sí: el grupo con música recordó más palabras", "Sí: porque se usó la misma lista de palabras"], "Una diferencia tan pequeña puede deberse al azar."),
       ("Datos: 0.5&nbsp;L, 0.8&nbsp;kg de tomates; 1&nbsp;L, 1.6&nbsp;kg; 1.5&nbsp;L, 2.1&nbsp;kg; 2&nbsp;L, 1.2&nbsp;kg. Conclusión: «Cuanta más agua, más tomates».", ["Solo en parte: con 2 litros la cosecha bajó", "Sí: la planta de 2 litros fue la que más dio", "No: el agua no tuvo ningún efecto"], "Más agua ayudó hasta 1.5&nbsp;L; después, la cosecha cayó."),
       ("Experimento de la luz: el día 6, la maceta C medía 8.5&nbsp;cm y la A, 3.4&nbsp;cm. Conclusión: «Sin luz, el frijol gana altura más rápido».", ["Sí: es un dato medido, con la misma agua y sustrato", "No: en ese experimento solo se midieron las hojas", "No: el agua fue distinta en cada una de las macetas"], "Altura medida y variables controladas."),
       ("Experimento de la luz: las plantas de C eran blancas o amarillas. Conclusión: «Les faltaba clorofila».", ["Una inferencia razonable a partir del color", "Una medición hecha en un laboratorio", "Un dato que se midió con una regla"], "La clorofila no se midió; se infiere."),
       ("Experimento de la luz: «La planta crece rápido buscando el sol».", ["«buscando el sol»", "«la planta crece»", "«crece rápido»"], "Interpreta por qué; no se midió."),
       ("Una encuesta a 1000 personas elegidas al azar en todo el país encuentra que el 60&nbsp;% prefiere el transporte público. Conclusión: «La mayoría de la población de ese país prefiere el transporte público».", ["Sí: la muestra es grande y elegida al azar", "No: 1000 personas no sirven para nada", "No: la encuesta no dice qué prefieren"], "Muestra grande y representativa."),
       ("Una encuesta a 15 personas en la puerta de un gimnasio encuentra que todas hacen ejercicio. Conclusión: «Todos los vecinos del barrio hacen ejercicio».", ["No: la muestra es pequeña y no representa al barrio", "Sí: el 100&nbsp;% de los encuestados hace ejercicio", "Sí: porque se preguntó a personas reales"], "A la puerta del gimnasio solo hay deportistas.")]
RESQ = ["¿Los datos la respaldan?", "¿Los datos la respaldan?", "¿Los datos la respaldan?", "¿Los datos la respaldan?", "¿Qué tipo de afirmación es?", "¿Qué parte es una explicación y no un dato?", "¿Los datos la respaldan?", "¿Los datos la respaldan?"]
CON = [(LUZ, "«Todas las plantas crecen más en la oscuridad». ¿Qué error comete?", ["Generaliza de más: solo se probó el frijol", "Contradice el diseño del experimento", "Extrapola a más días de los medidos"], "Tres semillas de una sola especie."),
       (LUZ, "«Las plantas de C se debilitaron por falta de agua». ¿Qué error comete?", ["Contradice el diseño: todas recibieron 60&nbsp;ml", "Generaliza de más a otras especies", "Confunde lo que ocurre con su causa"], "El agua fue una variable controlada."),
       (LUZ, "«La oscuridad es buena para las plantas, porque crecen más». ¿Qué error comete?", ["Ignora los datos en contra: hojas, color y firmeza", "Contradice el diseño del experimento de la luz", "Extrapola a un año entero de crecimiento"], "Se queda solo con la altura."),
       (LUZ, "«Con más días, la planta de C llegaría al metro de altura». ¿Qué error comete?", ["Extrapola sin base: su crecimiento se frenaba", "Ignora el color de las hojas de la planta", "Generaliza a todas las semillas del mundo"], "Del día 14 al 20 solo creció 1.9&nbsp;cm."),
       ("En los meses en que se venden más helados, también hay más ahogados en las playas.", "«Los helados causan ahogamientos». ¿Qué error comete?", ["Confunde que ocurran juntos con que uno cause el otro", "Generaliza a partir de un solo verano de datos", "Ignora cuántas playas tiene el país en total"], "Los dos aumentan en verano: el calor es la causa común."),
       ("Un medicamento se probó en 40 hombres adultos y redujo la presión en el 70&nbsp;% de los casos.", "«El medicamento funciona en niños». ¿Qué error comete?", ["Generaliza a un grupo que no se estudió", "Contradice los datos del 70&nbsp;% de los casos", "Ignora que eran 40 personas en total"], "No se probó en niños."),
       ("Datos de tomates: 1.5&nbsp;L, 2.1&nbsp;kg; 2&nbsp;L, 1.2&nbsp;kg.", "¿Qué conclusión SÍ respaldan los datos?", ["En este patio, 1.5 litros al día dio la mejor cosecha", "Las tomateras necesitan siempre 2 litros al día", "El agua no influye en la cosecha de tomates"], "Se queda en lo que se midió."),
       (LUZ, "¿Qué conclusión SÍ respaldan los datos?", ["Sin luz, este frijol ganó altura pero no hojas sanas", "La luz no tiene ningún efecto en el crecimiento", "El frijol crece mejor y más sano en la oscuridad"], "Fiel a lo medido y observado.")]


def tb(t, q): return f'<div class="texto-breve"><p>{t}</p></div><p><strong>{q}</strong></p>'


def practica():
    m1 = [it(tb(t, q), o, e, "Independiente: lo que se cambia. Dependiente: lo que se mide. Controladas: lo que se mantiene igual.") for t, q, o, e in HIP]
    m2 = [it(tb(t, q), o, e, "¿Qué dato lo muestra? ¿Se midió, se observó o es una explicación?") for (t, o, e), q in zip(RES, RESQ)]
    m3 = [it(tb(t, q), o, e, "¿Generaliza de más, ignora datos en contra, contradice el diseño o extrapola?") for t, q, o, e in CON]
    mods = [("hipotesis", "Hipótesis y variables", C.om("m1", "Lea el experimento y responda.") + '<p class="fuente">Experimentos de ejemplo, salvo el de la luz (datos reales del prof. José M. Fernández, 2026).</p>'),
            ("respaldo", "¿Los datos lo respaldan?", C.om("m2", "Juzgue si los datos respaldan la conclusión.")),
            ("no-sustentada", "La conclusión no sustentada", C.om("m3", "Identifique el error de la conclusión."))]
    js = C.js_datos("M1", m1) + C.js_datos("M2", m2) + C.js_datos("M3", m3) + 'creaBanco("m1", M1);\ncreaBanco("m2", M2);\ncreaBanco("m3", M3);\n'
    return C.pagina_practica(N, LE.titulo(N), "Tres actividades · los ejercicios cambian cada vez · dos intentos en cada uno", mods, js)


if __name__ == "__main__":
    LE.construye(N, leccion, practica, horas="Unas 3 a 4 horas")
