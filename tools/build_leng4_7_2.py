# -*- coding: utf-8 -*-
"""LearnGED · Artes del lenguaje (español) · Nivel 4 · Lección 7.2 · Texto explicativo complejo con análisis.
Fuente: clases_leng4/clase_7-2.html (GEDparaHispanos) y gramatica/n4-l7-2.html, adaptadas al marco de LearnGED.
Datos del texto modelo: Encyclopedia of Chicago (Chicago History Museum), «Water-Related Epidemics» y «Public Health»
(túneles bajo el lago; túnel de cuatro millas, 1892-1893; Canal Sanitario y de Navegación, 1900; pasteurización obligatoria, 1909;
cloración, 1912); Missouri v. Illinois, 200 U.S. 496 (1906). Consultados en noviembre de 2026.
Uso: python3 tools/build_leng4_7_2.py
"""
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_es as LE
from leng_es import C
from build_leng2_7_1 import taller
from build_leng3_6_1 import it

LE.nivel(4)
N = "7-2"
ENC = "https://encyclopedia.chicagohistory.org/pages/300057.html"


def DA(x): return f'<span class="sb sb-v" data-t="dato">{x}</span>'
def AN(x): return f'<span class="sb sb-s" data-t="análisis">{x}</span>'
def TR(x): return f'<span class="tr-box">{x}</span>'


RIO = [DA("Chicago toma su agua potable del lago Míchigan. En el siglo XIX, el río Chicago desembocaba en ese mismo lago, y por el río corrían las aguas residuales de la ciudad") + ". " + TR("Es decir") + ", " + AN("la ciudad bebía, en parte, el agua que ella misma ensuciaba") + ".",
       DA("A medida que la ciudad crecía y usaba más agua, el río llevaba al lago cada vez más aguas residuales") + ". " + AN("La paradoja es que el progreso agravaba el problema") + ". " + TR("Como consecuencia") + ", " + DA("las enfermedades que se transmiten por el agua, como la fiebre tifoidea, se convirtieron en una amenaza constante") + ".",
       "La primera respuesta fue alejarse de la contaminación: " + DA("desde la década de 1860, un túnel bajo el lago tomaba el agua lejos de la orilla, y en 1892-1893 se abrió otro a cuatro millas") + ". " + TR("Sin embargo") + ", " + AN("estos túneles no atacaban la causa: las aguas residuales seguían llegando al lago; solo se buscaba agua más lejos de ellas") + ".",
       "La solución de fondo llegó en 1900, cuando " + DA("se abrió el Canal Sanitario y de Navegación, que invirtió de forma permanente la corriente del río: en lugar de ir al lago, el agua se dirigió hacia el río Des Plaines y, desde allí, hacia el Misisipi") + ". " + TR("A diferencia de") + " los túneles, " + AN("esta obra sí alejaba el problema del agua potable") + ". " + TR("Pero") + " también lo trasladaba: " + DA("el estado de Misuri, río abajo, demandó a Illinois ante la Corte Suprema de los Estados Unidos, que en 1906 falló a favor de Illinois") + ".",
       DA("Los casos de tifoidea disminuyeron. La Encyclopedia of Chicago considera la inversión del río «esencial» en ese descenso, pero señala también la pasteurización obligatoria de la leche, desde 1909, y la cloración del agua, desde 1912") + ". " + TR("Por eso") + ", " + AN("sería un error atribuir toda la mejora a una sola obra: fue el resultado de varias medidas que se sumaron a lo largo de décadas") + "."]
FUENTES = (f'Texto escrito para esta lección con datos de la Encyclopedia of Chicago (Chicago History Museum), «<a href="{ENC}" target="_blank" rel="noopener">Water-Related Epidemics</a>» y «Public Health», '
           "y del caso <em>Missouri v. Illinois</em> (1906) de la Corte Suprema. Consultados en noviembre de 2026.")


def leccion():
    P = C.Practicas()
    s1 = f"""<p>En la Lección 7.1 escribió para convencer. Ahora escribirá para <strong>hacer entender</strong>: explicar por qué ocurre algo, cómo funciona o qué consecuencias tuvo. En el trabajo, en un informe o en una carta a una oficina, esta es la escritura que más se usa. Y en el GED, la respuesta extendida también exige explicar: decir qué hace un texto y por qué eso lo hace más o menos convincente. La diferencia entre un texto explicativo pobre y uno complejo está en el <strong>análisis</strong>: no basta con poner datos, hay que decir qué significan.</p>
{C.tabla("Diferencias entre describir, explicar con análisis y argumentar", ["Tipo", "Responde a…", "Ejemplo"],
         [["Describir", "¿Qué pasó? ¿Cómo es?", "En 1900 se abrió un canal y el río Chicago cambió de dirección."],
          ["Explicar con análisis", "¿Por qué pasó? ¿Qué significa? ¿Qué relación hay?", "El río cambió de dirección para que las aguas residuales dejaran de llegar al lago del que la ciudad bebía."],
          ["Argumentar", "¿Qué debería hacerse? ¿Quién tiene razón?", "La ciudad debería invertir más en limpiar el río."]])}
<p>Un texto explicativo complejo no se queda en una causa ni en una lista: muestra varias causas, el proceso y las consecuencias, y cómo se relacionan entre sí.</p>
{P("Tipos 1", "«El río cambió de dirección para que las aguas residuales dejaran de llegar al lago». ¿Qué hace esta oración?", ["Describe", "Explica con análisis", "Argumenta"], 1,
   {0: "No solo dice qué pasó: dice por qué.", 2: "No dice qué debería hacerse."}, "Responde a <strong>por qué</strong>.")}"""

    mod = "".join(f'<p><span class="num-p" aria-hidden="true">{i}</span>{p}</p>' for i, p in enumerate(RIO, 1))
    plano = "El río que corre al revés. " + " ".join(re.sub("<[^>]+>", "", p) for p in RIO)
    s2 = f"""<p>Lea el texto. Cada vez que el autor da un dato, fíjese en si después dice qué significa. Pulse <strong>Mostrar datos y análisis</strong> para comparar.</p>
<p>{LE.escuchar(plano, "Escuchar el texto")} <button type="button" class="btn-sec" id="btn-72" aria-pressed="false">Mostrar datos y análisis</button></p>
<div class="articulo lectura-sub" id="rio-72"><p><strong>El río que corre al revés</strong></p>{mod}</div>
<p class="leyenda-partes" id="ley-72"><span class="ley-v">Dato pertinente (puntos)</span><span class="ley-s">Análisis (continuo)</span><span class="tr-box">Transición (recuadro)</span></p>
<p class="fuente">{FUENTES}</p>
<script>(function(){{var b=document.getElementById("btn-72"),t=document.getElementById("rio-72"),l=document.getElementById("ley-72");b.addEventListener("click",function(){{var on=t.classList.toggle("sub-on");l.classList.toggle("ver",on);b.setAttribute("aria-pressed",on?"true":"false");b.textContent=on?"Ocultar las marcas":"Mostrar datos y análisis";}});}})();</script>
{C.caja("tip", "Por qué es complejo", "<p>No da una sola causa ni una sola solución. Explica un problema con su paradoja (párrafo 2), dos soluciones que se comparan (párrafos 3 y 4), una consecuencia no buscada (la demanda de Misuri) y un resultado con varias causas (párrafo 5).</p>")}
{P("Modelo 1", "¿Por qué los túneles no eran la solución de fondo?", ["Porque se construyeron demasiado lejos de la ciudad", "Porque no impedían que las aguas residuales llegaran al lago", "Porque la Corte Suprema los prohibió"], 1,
   {0: "Alejarse era justamente su propósito.", 2: "La demanda fue contra el canal."}, "Buscaban agua más lejos, pero no atacaban la <strong>causa</strong>.")}"""

    s3 = f"""<p>Investigar da muchos datos; escribir bien es elegir. Un dato es <strong>pertinente</strong> si ayuda a responder la pregunta que guía el texto. Los demás pueden ser verdaderos e interesantes, pero distraen.</p>
<div class="texto-breve"><p><strong>Pregunta guía del texto modelo:</strong> ¿Por qué le dio Chicago la vuelta a su río y qué consiguió con ello?</p></div>
{C.tabla("Datos verdaderos sobre Chicago: cuáles sirven para la pregunta guía", ["Dato", "¿Pertinente?"],
         [["El río llevaba las aguas residuales al lago del que se bebía.", "Sí: es la causa."], ["En 1912 se empezó a clorar el agua de la ciudad.", "Sí: explica parte del resultado."],
          ["El río se tiñe de verde cada Día de San Patricio.", "No: es curioso, pero no responde a la pregunta."], ["El Gran Incendio de Chicago ocurrió en 1871.", "No: es otro tema."],
          ["Misuri demandó a Illinois por el canal.", "Sí: es una consecuencia de la obra."]])}
{C.caja("tip", "La prueba de la pregunta", "<p>Ante cada dato, pregúntese: «¿esto ayuda a explicar por qué o qué se consiguió?». Si la respuesta es «no, pero es curioso», déjelo fuera.</p>")}
{C.caja("tip", "Si tiene con quién practicar: «Seleccione y analice»", "<p>Una persona escribe en tarjetas ocho datos sobre su barrio o su trabajo. La otra elige una pregunta guía y se queda solo con los tres datos que sirven para responderla.</p>")}
{P("Pertinente 1", "Pregunta guía: ¿Por qué aumentaron las devoluciones de libros en Chicago? ¿Qué dato es pertinente?", ["La biblioteca central tiene muchos pisos", "Se eliminaron las multas y se perdonaron las deudas", "Las bibliotecas prestan también películas"], 1,
   {0: "No explica las devoluciones.", 2: "No explica las devoluciones."}, "Es la <strong>causa</strong> directa.")}"""

    s4 = f"""<p>Un dato sin análisis deja al lector solo. El análisis responde a la pregunta <strong>«¿y qué?»</strong>: qué significa el dato y por qué importa para la explicación.</p>
<ol class="escala" aria-label="Del dato al análisis"><li>Dato: lo que pasó o se midió</li><li>Significado: «esto muestra que…», «es decir…»</li><li>Importancia: «por eso…», «a diferencia de…»</li></ol>
<div class="dos-versiones"><div class="texto-breve"><p><strong>Solo descripción</strong></p><p>Desde la década de 1860 un túnel tomaba el agua lejos de la orilla. En 1892 se abrió otro a cuatro millas. En 1900 se abrió el canal.</p></div>
<div class="texto-breve"><p><strong>Con análisis</strong></p><p>Los túneles buscaban agua más lejos de la contaminación, pero no la detenían. A diferencia de ellos, el canal de 1900 impidió que las aguas residuales llegaran al lago; por eso fue la solución de fondo.</p></div></div>
<p>Tipos de análisis que puede hacer:</p>
<ul><li><strong>Causa:</strong> por qué ocurrió («El progreso agravaba el problema…»).</li><li><strong>Comparación:</strong> en qué se parecen o difieren dos hechos («A diferencia de los túneles…»).</li>
<li><strong>Consecuencia:</strong> qué provocó («También trasladaba el problema río abajo…»).</li><li><strong>Matiz:</strong> qué límites tiene una conclusión («Sería un error atribuirlo todo a una sola obra…»).</li></ul>
{P("Análisis 1", "«Las devoluciones aumentaron un 240&nbsp;%». ¿Qué oración añade análisis?", ["La biblioteca anunció la cifra en 2019.", "Esto muestra que las multas retenían los libros en lugar de recuperarlos.", "La cifra se refiere a las tres semanas siguientes."], 1,
   {0: "Es otro dato.", 2: "Es otro dato."}, "Responde a <strong>«¿y qué?»</strong>.")}"""

    s5 = f"""<p>En un texto complejo, las transiciones dicen al lector qué relación hay entre una idea y la siguiente. Repetir siempre «y» o «también» esconde esas relaciones.</p>
{C.tabla("Transiciones según la relación que expresan", ["Relación", "Transiciones"],
         [["Adición", "<em>además, asimismo, también, por otra parte</em>"], ["Causa", "<em>porque, ya que, debido a que, puesto que</em>"],
          ["Consecuencia", "<em>por eso, como consecuencia, por lo tanto, así que</em>"], ["Contraste", "<em>sin embargo, en cambio, a diferencia de, no obstante</em>"],
          ["Ejemplo", "<em>por ejemplo, como, es el caso de</em>"], ["Explicación", "<em>es decir, o sea, en otras palabras</em>"],
          ["Tiempo", "<em>primero, a partir de, más tarde, finalmente</em>"], ["Resumen", "<em>en resumen, en conclusión, en definitiva</em>"]])}
{P("Transición 1", "«La planta de luz plena fue la más baja. ___, fue la más sana». ¿Qué transición va?", ["Por lo tanto", "Por ejemplo", "Sin embargo"], 2,
   {0: "No es una consecuencia.", 1: "No es un ejemplo."}, "Relación de <strong>contraste</strong>.")}"""

    s6 = f"""<p>Elija una pregunta guía y escriba un texto explicativo de 2 o 3 párrafos (8 a 12 oraciones):</p>
<ul><li>¿Por qué la planta de frijol que creció a oscuras fue la más alta, pero la menos sana? Use los datos del experimento (Lección 6.2) y la explicación de la etiolación (Lección 6.3).</li>
<li>¿Por qué bajaron los casos de tifoidea en Chicago a principios del siglo XX? Use los datos del texto modelo, pero con sus palabras y su propio orden.</li>
<li>Una pregunta suya sobre algo que conozca bien: un proceso de su trabajo, un cambio en su barrio, un fenómeno de la naturaleza.</li></ul>
<p>Seleccione solo los datos pertinentes, analice cada uno («¿y qué?») y use al menos cuatro transiciones de relaciones distintas.</p>
{taller("4-7-2", "Mi texto explicativo", "Pregunta guía: ¿…? Párrafo 1: el problema y su causa… Es decir,… Párrafo 2: … Sin embargo,… Por eso,… Párrafo 3: En resumen,…", 10, 220,
        ["es decir", "como consecuencia", "sin embargo", "a diferencia de", "por eso", "en resumen"],
        ["Cada dato responde a la pregunta guía.", "Después de cada dato importante digo qué significa.", "Muestro varias causas o etapas relacionadas.", "Uso al menos cuatro transiciones de relaciones distintas."])}
<h3>Rúbrica: así se evaluará su texto</h3>
{C.tabla("Rúbrica de la escritura explicativa: cuatro criterios en cuatro niveles", ["Criterio", "4 · Excelente", "3 · Bien", "2 · En camino", "1 · Inicial"],
         [["Desarrolla ideas complejas", "Varias causas o etapas, relacionadas entre sí", "Varias causas, poco relacionadas", "Una sola causa", "Lista de hechos"],
          ["Selecciona contenido pertinente", "Todos los datos responden a la pregunta guía", "Un dato que sobra", "Varios datos que distraen", "Datos sin relación con la pregunta"],
          ["Incorpora análisis", "Cada dato importante va seguido de su significado", "Analiza casi todos los datos", "Análisis aislado", "Solo describe"],
          ["Usa transiciones variadas", "Cuatro o más relaciones distintas, bien elegidas", "Tres relaciones", "Repite «y», «también»", "Sin transiciones"]])}
<p><strong>Total:</strong> 16 puntos.</p>"""

    secciones = [("s1", "Explicar no es opinar ni solo describir", s1), ("s2", "Texto modelo: por qué Chicago le dio la vuelta a su río", s2), ("s3", "Seleccionar el contenido pertinente", s3),
                 ("s4", "Del dato al análisis", s4), ("s5", "Transiciones variadas", s5), ("s6", "Taller: explique un fenómeno", s6)]
    tarea = [("Su texto.", "Termínelo y revíselo con la lista y la rúbrica."),
             ("Datos y análisis.", "Subraye en dos colores un artículo de divulgación (ciencia, historia, salud): un color para los datos y otro para el análisis. ¿Qué proporción hay de cada uno?"),
             ("Añada análisis.", "Tome un párrafo de un manual o de un aviso de su trabajo que solo describa y añádale dos oraciones de análisis.")]
    quiz = [
        ("¿Qué distingue un texto explicativo complejo de uno pobre?", ["El análisis: decir qué significan los datos", "La cantidad de datos curiosos", "Las palabras más difíciles"], 0, {1: "Los datos curiosos distraen.", 2: "No."}, "El <strong>análisis</strong>."),
        ("¿Qué pregunta responde el análisis?", ["¿Y qué?", "¿Cuándo?", "¿Quién lo escribió?"], 0, {1: "Eso es un dato.", 2: "No."}, "Qué significa y por qué importa."),
        ("¿Cuándo es pertinente un dato?", ["Cuando ayuda a responder la pregunta guía", "Cuando es el más curioso", "Cuando tiene una fecha exacta"], 0, {1: "Curioso no es pertinente.", 2: "No basta."}, "La <strong>prueba de la pregunta</strong>."),
        ("En el texto modelo, ¿cuál es la paradoja del párrafo 2?", ["El progreso agravaba el problema", "El río corría hacia el Misisipi", "Los túneles eran muy caros"], 0, {1: "Eso es el párrafo 4.", 2: "No se dice."}, "Más agua, más aguas residuales en el lago."),
        ("¿En qué se diferencian los túneles y el canal?", ["El canal impedía que la contaminación llegara al lago", "Los túneles se construyeron después", "El canal tomaba el agua más lejos"], 0, {1: "Fueron antes.", 2: "Eso hacían los túneles."}, "El canal atacaba la <strong>causa</strong>."),
        ("¿Qué consecuencia no buscada tuvo el canal?", ["Misuri demandó a Illinois", "Aumentó la tifoidea", "Se cerraron los túneles"], 0, {1: "Disminuyó.", 2: "No se dice."}, "Trasladó el problema <strong>río abajo</strong>."),
        ("¿Por qué sería un error atribuir toda la baja de la tifoidea al canal?", ["Hubo otras medidas: pasteurización y cloración", "Porque el canal no funcionó", "Porque la tifoidea aumentó"], 0, {1: "Sí funcionó.", 2: "Disminuyó."}, "Un resultado con <strong>varias causas</strong>."),
        ("«El canal se abrió en 1900». Esta oración…", ["describe", "analiza", "argumenta"], 0, {1: "No dice qué significa.", 2: "No propone nada."}, "Solo informa."),
        ("«Hubo otras medidas sanitarias; ___, la pasteurización de la leche». ¿Qué transición va?", ["por ejemplo", "sin embargo", "en conclusión"], 0, {1: "No hay contraste.", 2: "No es el final."}, "Relación de <strong>ejemplo</strong>."),
        ("«Las devoluciones subieron ___ se eliminaron las multas».", ["porque", "aunque", "sin embargo"], 0, {1: "No hay contraste.", 2: "No hay contraste."}, "Relación de <strong>causa</strong>."),
        ("«Esto muestra que…» introduce…", ["el significado de un dato", "un dato nuevo", "un contrargumento"], 0, {1: "No.", 2: "No."}, "Análisis."),
        ("¿Qué es un matiz en un texto explicativo?", ["Señalar los límites de una conclusión", "Repetir la conclusión", "Añadir un dato curioso"], 0, {1: "No.", 2: "No."}, "«Sería un error atribuirlo todo a…»."),
    ]
    filas = [
        ("Pertinencia", "Elijo solo los datos que responden a la pregunta guía.", "Se me cuela algún dato que sobra.", "Pongo todo lo que encuentro (<a href=\"#s3\">repase la sección 3</a>)."),
        ("Análisis", "Digo qué significa cada dato importante.", "Analizo a veces.", "Solo describo (<a href=\"#s4\">repase la sección 4</a>)."),
        ("Transiciones", "Uso transiciones de relaciones distintas.", "Uso tres relaciones.", "Repito «y» y «también» (<a href=\"#s5\">repase la sección 5</a>)."),
    ]
    cierre = "<p>Ya escribe textos explicativos con análisis. En la próxima lección escribirá en las materias —ciencias e historia— y aprenderá a <strong>revisar su texto por su cuenta</strong>.</p>"
    glosario = [("Texto explicativo", "El que hace entender por qué ocurre algo, cómo funciona o qué consecuencias tuvo."), ("Análisis", "Lo que dice qué significa un dato y por qué importa."),
                ("Pertinente", "Que ayuda a responder la pregunta guía."), ("Pregunta guía", "La pregunta que el texto se propone responder."),
                ("Paradoja", "Situación que parece contradictoria: aquí, el progreso que agrava un problema.")]
    conexion = ("<p>En la Lección 7.2 del Nivel 3 escribió un texto informativo con vocabulario de dominio. Hoy añade el análisis: decir qué significan los datos.</p>"
                "<p><strong>Lo que necesita:</strong> sus notas de las Lecciones 6.2 y 6.3 si elige explicar el experimento de la luz.</p>")
    estd = LE.estandares(["W.2"], base=["W.1", "L.1.1"])
    return C.pagina_leccion(N, LE.titulo(N), "No basta con poner datos: hay que decir qué significan.", ["Escritura", "Explicación"],
                            ["<strong>Distinguir</strong> describir, explicar con análisis y argumentar.", "<strong>Seleccionar</strong> solo los datos pertinentes para una pregunta guía.",
                             "<strong>Añadir</strong> análisis a cada dato: causa, comparación, consecuencia y matiz.", "<strong>Usar</strong> transiciones variadas según la relación entre las ideas."],
                            estd, conexion, secciones, tarea, quiz, filas, cierre, ("7-3", LE.titulo("7-3")), glosario, P)


PE = [("¿Por qué Chicago invirtió la corriente de su río?", ["El río llevaba las aguas residuales al lago del que se bebía", "El río se tiñe de verde cada Día de San Patricio", "Chicago es una de las ciudades más pobladas del país"], "Es la causa."),
      ("¿Por qué bajaron los casos de tifoidea en Chicago?", ["En 1912 se empezó a clorar el agua de la ciudad", "El Gran Incendio de Chicago ocurrió en 1871", "Chicago tiene muchos edificios muy altos"], "Una de las medidas sanitarias."),
      ("¿Por qué la planta en oscuridad fue la más alta pero la menos sana?", ["Sin luz no fabrica clorofila y vive de las reservas de la semilla", "El frijol es una planta muy usada en la cocina de América Latina", "Las macetas del experimento eran de plástico y del mismo tamaño"], "Explica el fenómeno."),
      ("¿Por qué aumentaron las devoluciones de libros en Chicago?", ["Se eliminaron las multas y se perdonaron las deudas", "La biblioteca central tiene muchos pisos y libros", "Las bibliotecas prestan también películas y música"], "Causa directa."),
      ("¿Por qué la gente usa más el autobús en el centro de la ciudad?", ["Casi todas las rutas de autobús pasan por el centro", "Los autobuses de la ciudad son de color azul y blanco", "El precio de la gasolina cambia cada semana"], "Explica la diferencia."),
      ("¿Por qué se inclinó hacia la ventana la planta de poca luz?", ["Las plantas crecen hacia la fuente de luz", "La maceta B se regó con 60&nbsp;ml cada dos días", "El experimento duró 21 días en total"], "Es la explicación (fototropismo)."),
      ("¿Por qué las multas alejaban a las familias de la biblioteca?", ["Las deudas acumuladas hacían que no se atrevieran a volver", "La biblioteca central abre de lunes a sábado por la mañana", "Las bibliotecas públicas existen desde hace siglos"], "Causa del alejamiento."),
      ("¿Qué consecuencias tuvo el canal de 1900 fuera de Chicago?", ["Misuri demandó a Illinois porque el agua residual iba río abajo", "El canal se abrió después de varios años de obras", "Chicago tomaba su agua potable del lago desde el siglo XIX"], "Consecuencia fuera de la ciudad.")]
DA_AN = ["Describe", "Analiza"]
AN2 = [("El canal se abrió en 1900.", 0, "Solo informa."), ("El canal fue la solución de fondo porque impidió que la contaminación llegara al lago.", 1, "Explica por qué importa."),
       ("Los túneles tomaban el agua cada vez más lejos de la orilla.", 0, "Datos sin interpretación."), ("A diferencia de los túneles, el canal sí atacaba la causa del problema.", 1, "Comparación."),
       ("La planta en oscuridad medía 18.8&nbsp;cm el día 21.", 0, "Un dato."), ("Esa altura no indica salud: la planta se estiró buscando luz y se debilitó.", 1, "Interpreta el dato."),
       ("Las devoluciones aumentaron un 240&nbsp;%.", 0, "Un dato."), ("Esto muestra que las multas no hacían volver los libros, sino que los retenían.", 1, "Responde a «¿y qué?»."),
       ("La cloración comenzó en 1912.", 0, "Un dato con fecha."), ("Por eso, sería un error atribuir toda la mejora a una sola medida.", 1, "Matiz: el límite de la conclusión.")]
TRS = [("Los túneles buscaban agua más limpia. ___, no detenían la contaminación.", ["Sin embargo", "Por ejemplo", "Además"], "Contraste."),
       ("La ciudad usaba cada vez más agua. ___, llegaban más aguas residuales al lago.", ["Como consecuencia", "En cambio", "Por ejemplo"], "Consecuencia."),
       ("Hubo otras medidas sanitarias; ___, la pasteurización de la leche.", ["por ejemplo", "sin embargo", "en conclusión"], "Ejemplo."),
       ("La ciudad bebía su propia agua sucia; ___, el agua potable y las residuales se mezclaban.", ["es decir", "además", "en cambio"], "Explicación."),
       ("La planta no recibía luz, ___ no podía fabricar clorofila.", ["por lo que", "aunque", "por ejemplo"], "Consecuencia."),
       ("La planta de luz plena fue la más baja. ___, fue la más sana.", ["Sin embargo", "Por lo tanto", "Por ejemplo"], "Contraste."),
       ("Las multas alejaban a los usuarios. ___, no hacían que los libros volvieran.", ["Además", "En cambio", "Es decir"], "Adición: otra razón en la misma dirección."),
       ("Las devoluciones subieron ___ se eliminaron las multas.", ["porque", "aunque", "sin embargo"], "Causa."),
       ("___, el canal protegió el agua de Chicago, pero trasladó el problema río abajo.", ["En resumen", "Por ejemplo", "Además"], "Resumen al final."),
       ("___ de los túneles, el canal sí atacaba la causa.", ["A diferencia", "Por eso", "Es decir"], "Contraste.")]


def tb(t, q): return f'<div class="texto-breve"><p>{t}</p></div><p><strong>{q}</strong></p>'


def practica():
    m1 = [it(tb(f"<strong>Pregunta guía:</strong> {t}", "¿Qué dato es pertinente?"), o, e, "Aplique la prueba de la pregunta: ¿ayuda a responderla o solo es curioso?") for t, o, e in PE]
    m2 = [{"enun": tb(f"«{t[:-1]}».", "¿Describe o analiza?"), "ops": DA_AN, "ok": k, "enOrden": True, "pista": "¿Solo informa un dato, o dice qué significa y por qué importa?", "exp": e} for t, k, e in AN2]
    m3 = [it(tb(f"«{t[:-1]}».", "¿Qué transición completa la oración?"), o, e, "Decida la relación: ¿contraste, consecuencia, ejemplo, explicación, adición, causa o resumen?") for t, o, e in TRS]
    mods = [("pertinente", "El contenido pertinente", C.om("m1", "Elija el dato que ayuda a responder la pregunta guía.")),
            ("analisis", "Descripción o análisis", C.om("m2", "Decida si la oración describe o analiza.")),
            ("transicion", "La transición adecuada", C.om("m3", "Elija la transición que expresa la relación correcta."))]
    js = C.js_datos("M1", m1) + C.js_datos("M2", m2) + C.js_datos("M3", m3) + 'creaBanco("m1", M1);\ncreaBanco("m2", M2);\ncreaBanco("m3", M3);\n'
    return C.pagina_practica(N, LE.titulo(N), "Tres actividades · los ejercicios cambian cada vez · dos intentos en cada uno", mods, js)


if __name__ == "__main__":
    LE.construye(N, leccion, practica, horas="Unas 3 a 4 horas")
