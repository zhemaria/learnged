# -*- coding: utf-8 -*-
"""LearnGED · Artes del lenguaje (español) · Nivel 4 · Lección 3.1 · Dos o más temas en interacción.
Fuente: clases_leng4/clase_3-1.html (GEDparaHispanos) y gramatica/n4-l3-1.html, adaptadas al marco de LearnGED.
El relato «La máquina de coser» y los fragmentos de la práctica son inventados para la lección.
Uso: python3 tools/build_leng4_3_1.py
"""
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_es as LE
from leng_es import C
from build_leng2_7_1 import taller
from build_leng3_6_1 import it

LE.nivel(4)
N = "3-1"


def A(x): return f'<span class="sb sb-s" data-t="desarraigo">{x}</span>'
def B(x): return f'<span class="sb sb-v" data-t="herencia">{x}</span>'
def X(x): return f'<span class="sb sb-d" data-t="se cruzan">{x}</span>'


RELATO = ["Doña Rosario llegó a Chicago en el invierno de 1989 con una maleta y una máquina de coser de pedal. En el aeropuerto le preguntaron por qué cargaba con un aparato tan pesado. " + A("No supo explicarlo en inglés, ni tampoco en español") + ".",
          "Trabajó once años en una fábrica de uniformes del oeste de la ciudad. Allí cosía mangas, siempre mangas, en máquinas industriales que no se parecían a la suya. En casa, " + A("la vieja máquina se quedó en un rincón, cubierta con un mantel") + ". «" + A("Aquí no hay tiempo para coser bonito") + "», decía.",
          "Cuando nació su nieta Valeria, Rosario tenía ya las manos cansadas. Pero un sábado la niña, que tenía nueve años, levantó el mantel y preguntó qué era aquello. " + A("La abuela tardó en contestar") + ". Luego " + B("sacó una caja de hilos que había traído de Puebla y le enseñó a enhebrar la aguja") + ".",
          "Desde entonces, los sábados olían a tela nueva. " + B("Valeria aprendía las puntadas") + "; Rosario, sin darse cuenta, contaba historias del taller de su madre en Puebla, de los vestidos de quince años, de las clientas que pagaban con gallinas. " + X("Por primera vez en años hablaba de su pueblo sin que se le quebrara la voz") + ".",
          "Valeria tiene hoy treinta años y " + B("diseña ropa en un pequeño estudio de Pilsen") + ". En la pared, junto a sus diplomas, cuelga una foto de la máquina. Cuando le preguntan por qué, contesta que " + X("esa máquina cruzó una frontera para que alguien, algún día, la volviera a usar") + "."]


def leccion():
    P = C.Practicas()
    s1 = f"""<p>En el Nivel 3 aprendió a encontrar el tema central de un texto. Pero los textos más ricos —los cuentos, las memorias, muchos ensayos— no tienen un solo tema: tienen dos o tres que avanzan juntos, se tocan y se transforman unos a otros. En el examen GED aparecen preguntas como «¿Qué tema desarrolla el autor en los párrafos 3 y 4?» o «¿Cómo se relaciona la idea X con la idea Y?». Esta lección le da un método para responderlas con evidencia.</p>
<p>El <strong>asunto</strong> es de qué trata el texto: los hechos, los personajes, la situación. El <strong>tema</strong> es la idea general que el texto transmite sobre la vida, y que serviría también para otras historias.</p>
{C.tabla("Diferencia entre asunto y tema con ejemplos", ["Asunto (qué pasa)", "Tema como palabra", "Tema como idea completa"],
         [["Una abuela emigrante guarda una máquina de coser que no usa.", "el desarraigo", "Emigrar obliga a dejar atrás partes de uno mismo."],
          ["Un hombre trabaja dos turnos para pagar los estudios de su hija.", "el sacrificio", "El sacrificio de una generación abre puertas a la siguiente."],
          ["Dos hermanos dejan de hablarse por una herencia.", "la ambición", "El dinero puede romper los lazos más fuertes."]])}
{C.caja("tip", "Formule el tema como una oración", "<p>Una sola palabra («la familia») es demasiado vaga. Una oración completa dice qué piensa el texto sobre esa palabra. Para comprobarla, pregúntese: ¿serviría para otra historia distinta? Si solo sirve para esta, todavía es el asunto.</p>")}
{P("Tema 1", "«Don Julián trabajó cuarenta años en la misma panadería. El día de su jubilación se despertó a las tres de la mañana, como siempre, y no supo qué hacer con sus manos». ¿Cuál es el tema?",
   ["Don Julián se jubila de la panadería después de cuarenta años", "El trabajo puede convertirse en parte de la identidad", "Los panaderos se acostumbran a madrugar toda la vida"], 1,
   {0: "Eso es el asunto: solo sirve para esta historia.", 2: "Es un dato sobre panaderos, no una idea sobre la vida."}, "Una idea completa que serviría para otras historias.")}"""

    s2 = f"""<p>Para descubrir los temas de un texto complejo, fíjese en lo que el autor repite o cambia:</p>
<ul><li><strong>El título:</strong> casi siempre señala un tema o el objeto que los une.</li>
<li><strong>Los cambios del personaje:</strong> lo que piensa o siente al principio y lo que piensa o siente al final.</li>
<li><strong>Los objetos que vuelven:</strong> una foto, una carta, una casa que aparece una y otra vez suele ser un símbolo.</li>
<li><strong>Las palabras repetidas</strong> o los campos de palabras (<em>pérdida, lejos, olvido</em>… frente a <em>enseñar, aprender, heredar</em>…).</li>
<li><strong>El final:</strong> muchas veces es donde los temas se juntan.</li></ul>
{P("Pistas 1", "En un cuento, la misma carta sin abrir aparece en el primer párrafo, en el cuarto y en el último. ¿Qué indica probablemente?", ["Que el autor se equivocó al repetirla", "Que es un detalle sin importancia", "Que es un símbolo ligado a un tema"], 2,
   {0: "Los autores repiten a propósito.", 1: "Lo que vuelve suele importar."}, "Los <strong>objetos que vuelven</strong> suelen ser símbolos.")}"""

    mod = "".join(f'<p><span class="num-p" aria-hidden="true">{i}</span>{p}</p>' for i, p in enumerate(RELATO, 1))
    plano = "La máquina de coser. " + " ".join(re.sub("<[^>]+>", "", p) for p in RELATO)
    s3 = f"""<p>Lea el relato. Mientras lee, anote en su cuaderno qué se pierde y qué se transmite en cada párrafo. Después pulse <strong>Mostrar los temas</strong>.</p>
<p>{LE.escuchar(plano, "Escuchar el relato")} <button type="button" class="btn-sec" id="btn-31" aria-pressed="false">Mostrar los temas</button></p>
<div class="articulo lectura-sub" id="relato-31"><p><strong>La máquina de coser</strong></p>{mod}</div>
<p class="leyenda-partes" id="ley-31"><span class="ley-s">Tema A: el desarraigo (continuo)</span><span class="ley-v">Tema B: la herencia (puntos)</span><span class="ley-d">Los temas se cruzan (doble)</span></p>
<p class="fuente">Relato escrito para esta lección; los personajes son inventados.</p>
<script>(function(){{var b=document.getElementById("btn-31"),t=document.getElementById("relato-31"),l=document.getElementById("ley-31");b.addEventListener("click",function(){{var on=t.classList.toggle("sub-on");l.classList.toggle("ver",on);b.setAttribute("aria-pressed",on?"true":"false");b.textContent=on?"Ocultar las marcas":"Mostrar los temas";}});}})();</script>
{P("Relato 1", "¿Qué detalle del párrafo 2 muestra el desarraigo?", ["Que trabajó once años en una fábrica", "Que la máquina quedó tapada en un rincón", "Que cosía mangas en máquinas industriales"], 1,
   {0: "Es un dato del trabajo, no de lo que dejó atrás.", 2: "Describe el trabajo; el símbolo es la máquina tapada."}, "Lo propio <strong>se esconde</strong> para sobrevivir.")}"""

    s4 = f"""<p>Un tema no aparece completo en una sola oración: se <strong>desarrolla</strong>, es decir, cambia y se profundiza a lo largo del texto. Un organizador de desarrollo temático le ayuda a seguirlo párrafo por párrafo:</p>
{C.tabla("Organizador del desarrollo de los dos temas del relato, párrafo por párrafo", ["Párrafo", "Tema A · el desarraigo", "Tema B · la herencia"],
         [["1", "Llega con un objeto que no sabe explicar: algo de su vida anterior que no cabe en la nueva.", "—"],
          ["2", "La máquina queda tapada: lo propio se esconde para sobrevivir («no hay tiempo para coser bonito»).", "—"],
          ["3", "La abuela «tarda en contestar»: el pasado todavía duele.", "La nieta destapa la máquina; la abuela le enseña. Empieza la herencia."],
          ["4", "El dolor se suaviza: habla de su pueblo «sin que se le quebrara la voz».", "La nieta aprende puntadas e historias."],
          ["5", "La frontera ya no es solo pérdida: tuvo un sentido.", "La nieta convierte la herencia en su oficio."]])}
<p>Fíjese en la <strong>dirección</strong> de cada tema: el desarraigo baja (de la herida al alivio) mientras la herencia sube (de nada a una profesión). No es casualidad: una cosa causa la otra.</p>
{P("Desarrollo 1", "¿Cómo se desarrolla el tema de la herencia en el relato?", ["Desaparece cuando la nieta crece", "Se mantiene igual del principio al final", "Crece: de una máquina tapada a un oficio"], 2,
   {0: "Al final, la nieta diseña ropa.", 1: "Compare el párrafo 2 con el 5."}, "Sube de <strong>nada</strong> a una <strong>profesión</strong>.")}"""

    s5 = f"""<p>Los temas interactúan cuando uno influye en el otro. Las formas más frecuentes son:</p>
{C.tabla("Formas en que dos temas pueden interactuar en un texto", ["Relación", "Qué ocurre", "En el relato"],
         [["Uno resuelve al otro", "Un tema ofrece la salida al problema del otro.", "Transmitir el oficio alivia el dolor de haber emigrado."],
          ["Uno causa al otro", "Un tema provoca el otro.", "Sin la máquina traída de lejos, no habría herencia que transmitir."],
          ["Se oponen", "Los temas tiran en direcciones contrarias.", "Al principio: la necesidad de sobrevivir frente al deseo de conservar lo propio."],
          ["Un símbolo los une", "Un objeto representa a los dos a la vez.", "La máquina es, al mismo tiempo, lo que se dejó atrás y lo que se hereda."]])}
<p>Para explicar la interacción, use esta fórmula:</p>
<div class="texto-breve"><p>En el texto, <strong>[tema A]</strong> y <strong>[tema B]</strong> se relacionan porque <strong>[cómo influye uno en el otro]</strong>. Se ve cuando <strong>[evidencia, con cita y párrafo]</strong>.</p></div>
{C.caja("tip", "Si tiene con quién practicar: «Temas que se cruzan»", "<p>Piensen en una película o una novela que los dos conozcan. Cada uno propone un tema como oración completa; después busquen juntos una escena donde los dos temas aparezcan a la vez.</p>")}
{P("Cruce 1", "«Una anciana guarda la llave de la casa que perdió en la guerra. Se la da a su nieta el día en que esta compra su primer apartamento». ¿Qué une la pérdida y la esperanza?", ["La guerra, que la nieta no conoció", "La llave, símbolo de los dos temas", "El apartamento, que borra el pasado"], 1,
   {0: "La guerra solo explica la pérdida.", 2: "No borra el pasado: lo continúa."}, "Un <strong>símbolo</strong> une los dos temas.")}"""

    s6 = f"""<p>Elija uno de estos textos:</p>
<ul><li>El relato «La máquina de coser», con dos temas distintos de los que ya trabajó (por ejemplo, el trabajo y la dignidad, o el silencio y la memoria).</li><li>Una película, una novela o una canción que conozca bien.</li></ul>
<p>Escriba un párrafo de 5 a 7 oraciones: formule los dos temas como ideas completas, explique cómo se desarrolla cada uno, diga cómo interactúan con la fórmula de la sección 5 y apóyelo con al menos dos citas o momentos concretos.</p>
{taller("4-3-1", "Dos temas que se cruzan", "En el texto, … y … se relacionan porque… Al principio… Al final… Se ve cuando «…» (párrafo …).", 5, 90,
        ["se relacionan porque", "al principio", "al final", "se ve cuando"], ["Formulo los dos temas como ideas completas.", "Explico cómo cambia cada tema.", "Digo cómo interactúan.", "Apoyo con dos citas o momentos concretos."])}
<h3>Rúbrica: así se evaluará su párrafo</h3>
{C.tabla("Rúbrica de los temas en interacción: tres criterios en cuatro niveles", ["Criterio", "4 · Excelente", "3 · Bien", "2 · En camino", "1 · Inicial"],
         [["Identifica dos o más temas", "Dos temas formulados como ideas completas", "Dos temas, uno solo como palabra", "Confunde tema y asunto", "Un solo tema o ninguno"],
          ["Analiza su desarrollo", "Explica cómo cambia cada tema del principio al final", "Describe el desarrollo de uno solo", "Enumera momentos sin explicar el cambio", "Sin desarrollo"],
          ["Explica la interacción con evidencia", "Relación clara apoyada en dos o más citas", "Relación clara con una cita", "Relación vaga", "Sin relación ni evidencia"]])}
<p><strong>Total:</strong> 12 puntos.</p>"""

    secciones = [("s1", "Asunto y tema", s1), ("s2", "Cuando un texto tiene más de un tema", s2), ("s3", "Texto modelo: la máquina de coser", s3),
                 ("s4", "Cómo se desarrolla un tema", s4), ("s5", "Dónde se cruzan los temas", s5), ("s6", "Taller: explique la relación entre dos temas", s6)]
    tarea = [("El taller.", "Termine su párrafo y revíselo con la rúbrica."),
             ("Un organizador propio.", "Haga un organizador como el de la sección 4 para un cuento, un capítulo o una película: dos columnas, una por tema, y una fila por cada momento importante."),
             ("Un símbolo de su familia.", "¿Hay un objeto que represente a la vez lo que se dejó atrás y lo que se conserva? Escriba tres oraciones sobre él.")]
    quiz = [
        ("¿Qué es el <strong>tema</strong> de un texto?", ["La idea general que transmite sobre la vida", "Los hechos que les pasan a los personajes", "El lugar y la época en que ocurre la historia"], 0, {1: "Eso es el asunto.", 2: "Eso es el escenario."}, "Una idea general que serviría para otras historias."),
        ("¿Cuál está formulado como tema completo?", ["El sacrificio de los padres abre puertas a sus hijos", "El sacrificio", "Un padre trabaja dos turnos para su hija"], 0, {1: "Una palabra es demasiado vaga.", 2: "Eso es el asunto."}, "Una <strong>oración</strong> que dice qué piensa el texto."),
        ("¿Cómo se comprueba que una oración es un tema y no el asunto?", ["Preguntándose si serviría para otra historia distinta", "Contando cuántas palabras tiene la oración", "Buscando si aparece escrita en el título"], 0, {1: "La longitud no importa.", 2: "El tema casi nunca está escrito."}, "Si solo sirve para esta historia, es el asunto."),
        ("Un objeto que aparece una y otra vez en un cuento suele ser…", ["un símbolo", "un error del autor", "un dato sin importancia"], 0, {1: "Se repite a propósito.", 2: "Lo que vuelve importa."}, "Un <strong>símbolo</strong>."),
        ("¿Dónde se juntan muchas veces los temas de un texto?", ["En el final", "En la primera oración", "En la lista de personajes"], 0, {1: "Ahí suelen empezar.", 2: "No."}, "En el <strong>final</strong>."),
        ("En «La máquina de coser», ¿qué muestra que el desarraigo todavía duele en el párrafo 3?", ["La abuela tarda en contestar", "La nieta levanta el mantel", "La abuela saca una caja de hilos"], 0, {1: "Es lo que hace la nieta.", 2: "Eso inicia la herencia."}, "El silencio muestra el dolor."),
        ("En el relato, ¿cómo se desarrolla el desarraigo?", ["Baja: de la herida al alivio", "Sube: cada vez duele más", "No cambia en todo el relato"], 0, {1: "Al final habla sin que se le quiebre la voz.", 2: "Compare el principio y el final."}, "Del dolor al <strong>alivio</strong>."),
        ("¿Qué relación hay entre el desarraigo y la herencia en el relato?", ["Transmitir el oficio alivia el dolor de emigrar", "La herencia provoca que la abuela emigre", "No hay ninguna relación entre los dos"], 0, {1: "Emigró antes de nacer la nieta.", 2: "Se cruzan en los párrafos 4 y 5."}, "Uno <strong>resuelve</strong> al otro."),
        ("¿Por qué la máquina es un símbolo de los dos temas?", ["Es lo que se dejó atrás y lo que se hereda", "Es el objeto más caro de la familia", "Es la máquina que usaba en la fábrica"], 0, {1: "El precio no importa.", 2: "Las de la fábrica eran distintas."}, "Representa los <strong>dos</strong> temas a la vez."),
        ("«Cuanto mejor habla inglés, menos español hablan sus hijos en casa». ¿Cómo se relacionan el progreso y la pérdida?", ["El progreso trae una pérdida inesperada", "La pérdida impide que haya progreso", "Son dos hechos que no se relacionan"], 0, {1: "El progreso sí ocurre.", 2: "Uno va unido al otro."}, "Avanzan en direcciones <strong>contrarias</strong>."),
        ("¿Qué debe llevar una explicación de cómo interactúan dos temas?", ["Cómo influye uno en el otro y una evidencia con cita", "Solo el nombre de los dos temas", "Un resumen de todo lo que pasa"], 0, {1: "Falta la relación y la evidencia.", 2: "Resumir no es explicar."}, "La <strong>fórmula</strong> de la sección 5."),
        ("Al principio, Ana dice «Este país no es para mí»; al final, enseña español a los niños del barrio. ¿Cómo se desarrolla la pertenencia?", ["Del rechazo a sentirse parte de la comunidad", "De la alegría a la decepción", "No cambia: sigue sintiéndose extranjera"], 0, {1: "Va al revés.", 2: "Compare el principio y el final."}, "Del <strong>rechazo</strong> a la <strong>pertenencia</strong>."),
    ]
    filas = [
        ("Asunto y tema", "Formulo el tema como una idea completa.", "Lo nombro con una palabra.", "Confundo tema y asunto (<a href=\"#s1\">repase la sección 1</a>)."),
        ("Desarrollo", "Explico cómo cambia cada tema del principio al final.", "Veo el cambio en uno solo.", "No veo cambios (<a href=\"#s4\">repase la sección 4</a>)."),
        ("Interacción", "Explico cómo se relacionan dos temas con evidencia.", "Lo explico sin citas.", "Los veo por separado (<a href=\"#s5\">repase la sección 5</a>)."),
    ]
    cierre = "<p>Ya sigue dos temas a la vez y explica cómo se cruzan. En la próxima lección verá cómo elegir la <strong>evidencia más sólida</strong> y hacer inferencias complejas.</p>"
    glosario = [("Asunto", "De qué trata el texto: los hechos y los personajes."), ("Tema", "Idea general que el texto transmite y que serviría para otras historias."),
                ("Desarrollo del tema", "Cómo cambia y se profundiza un tema a lo largo del texto."), ("Símbolo", "Objeto que representa una idea."),
                ("Organizador de desarrollo temático", "Tabla que sigue cada tema párrafo por párrafo.")]
    conexion = ("<p>En la Lección 3.1 del Nivel 3 encontró el tema central y escribió un resumen objetivo. Hoy da un paso más: seguir <strong>dos temas a la vez</strong> y explicar cómo se influyen.</p>"
                "<p><strong>Lo que necesita:</strong> su cuaderno y unos 20 minutos para leer con calma el relato.</p>")
    estd = LE.estandares(["R.2.6", "R.3.3"], base=["R.2.4"])
    return C.pagina_leccion(N, LE.titulo(N), "Los temas avanzan juntos y se transforman.", ["Comprensión crítica", "Tema"],
                            ["<strong>Distinguir</strong> el asunto del tema y formular el tema como idea completa.", "<strong>Seguir</strong> el desarrollo de dos temas a lo largo de un texto.",
                             "<strong>Explicar</strong> cómo interactúan los temas.", "<strong>Apoyar</strong> el análisis con citas del texto."],
                            estd, conexion, secciones, tarea, quiz, filas, cierre, ("3-2", LE.titulo("3-2")), glosario, P)


TEMAS = [("Don Julián trabajó cuarenta años en la misma panadería. El día de su jubilación, sus compañeros le regalaron un reloj. Esa noche, en casa, se despertó a las tres de la mañana, como siempre, y no supo qué hacer con sus manos.", ["El trabajo puede convertirse en una parte de la identidad", "Don Julián se jubila de la panadería después de cuarenta años", "Los relojes son el mejor regalo para una jubilación"], "La segunda es el asunto; la tercera no la sostiene el texto."),
         ("Marta ahorró tres años para comprarse un carro. Cuando por fin lo tuvo, descubrió que lo que más disfrutaba eran los domingos en el autobús con su madre, que ya no podía caminar mucho. Vendió el carro y siguió tomando el autobús.", ["Lo que más valoramos no siempre es lo que perseguimos", "Marta vende su carro y vuelve a tomar el autobús", "El transporte público es mejor que el carro propio"], "Idea general sobre la vida."),
         ("En la escuela nadie hablaba con Samuel porque tartamudeaba. Un día la maestra le pidió que leyera su poema en voz alta. Tardó mucho. Al terminar, el salón se quedó en silencio y después todos aplaudieron.", ["El valor de mostrarse puede vencer el rechazo", "Samuel lee un poema en voz alta en su escuela", "Los poemas siempre reciben aplausos en clase"], "Formulado como idea completa."),
         ("La tienda de la esquina cerró después de sesenta años. En su lugar abrieron una cadena de café. Los vecinos mayores pasan ahora por delante sin entrar; los jóvenes hacen fila desde temprano.", ["Los cambios de un barrio dividen a las generaciones", "Una tienda cerró y abrieron una cadena de café", "El café de las cadenas es mejor que el de las tiendas"], "La reacción opuesta de mayores y jóvenes señala el tema."),
         ("Lucía siempre decía que no necesitaba a nadie. Cuando se rompió la pierna, fue el vecino al que nunca saludaba quien le subió la compra durante un mes.", ["Nadie es tan autosuficiente como cree", "Lucía se rompe la pierna y su vecino la ayuda", "Los vecinos deben subir la compra a los enfermos"], "Lo que el personaje creía al principio se desmiente."),
         ("Cada noche, al volver de su segundo empleo, Ramiro revisaba la tarea de su hija aunque se le cerraran los ojos. Ella nunca se lo agradeció. Veinte años después, en su graduación de enfermera, buscó entre el público a su padre antes que a nadie.", ["El sacrificio de los padres da frutos aunque tarde", "Ramiro tiene dos empleos y revisa la tarea de su hija", "Las hijas siempre estudian lo mismo que sus padres"], "El final da sentido al esfuerzo del principio."),
         ("Los dos hermanos se pelearon por la casa de sus padres. Diez años sin hablarse. La casa, mientras tanto, se fue cayendo: nadie la cuidaba porque ninguno quería ceder.", ["El orgullo puede destruir lo que se quiere conservar", "Dos hermanos discuten por la casa de sus padres", "Las casas viejas se caen si no se reparan"], "La casa que se cae es símbolo de la relación."),
         ("La abuela no sabía leer, pero conocía de memoria todas las plantas del monte y para qué servía cada una. Su nieto, que estudia biología, ahora graba sus explicaciones con el teléfono.", ["El conocimiento no depende solo de la escuela", "La abuela no sabe leer y su nieto estudia biología", "Las plantas del monte curan todas las enfermedades"], "Idea general que el fragmento sugiere.")]
DESA = [("Al principio: «Este país no es para mí», decía Ana en sus cartas. Al final: Ana enseña español a los hijos de sus vecinos en la biblioteca del barrio.", "¿Cómo se desarrolla el tema de la pertenencia?", ["Del rechazo a sentirse parte de la comunidad", "De la alegría inicial a la decepción final", "No cambia: sigue sintiéndose extranjera"], "Compare el principio con el final."),
        ("Al principio: Tomás presume de que nunca ha pedido ayuda a nadie. A la mitad: pierde su empleo y le avergüenza ir al banco de comida. Al final: él mismo organiza los turnos de voluntarios del banco de comida.", "¿Cómo se desarrolla el tema del orgullo?", ["Del orgullo que aísla a la ayuda que une", "De la humildad al orgullo por su éxito", "Del trabajo estable a la riqueza final"], "Tres etapas: orgullo, crisis, transformación."),
        ("Al principio: la madre prohíbe a su hija ir a la universidad lejos de casa. Al final: la madre guarda en la cartera una foto de su hija con la toga.", "¿Cómo cambia la actitud de la madre?", ["Del miedo a perderla al orgullo por lo que logró", "De la confianza inicial a la desconfianza", "No cambia: sigue en contra de la universidad"], "La foto en la cartera muestra el cambio."),
        ("Al principio: el jardín del edificio es un lote lleno de basura. A la mitad: dos vecinas plantan tomates sin pedir permiso. Al final: veinte familias tienen su parcela y celebran juntas la cosecha.", "¿Cómo se desarrolla el tema de la comunidad?", ["De vecinos aislados a una comunidad unida", "De una comunidad unida a vecinos enfrentados", "Del jardín bonito al lote abandonado"], "Lo que empieza con dos termina con veinte."),
        ("Al principio: Raúl escribe a su madre cada semana. A la mitad: las cartas son cada mes. Al final: solo la llama en Navidad y dice que «ya no tiene tiempo».", "¿Cómo se desarrolla el tema de la distancia?", ["La distancia física se vuelve distancia afectiva", "La relación con su madre es cada vez más cercana", "Raúl regresa a vivir con su madre al final"], "La frecuencia baja: el vínculo se enfría."),
        ("Al principio: Elena oculta en el trabajo que habla poco inglés. A la mitad: un cliente que solo habla español necesita ayuda y ella lo atiende. Al final: la empresa le pide que capacite a otros en atención en español.", "¿Cómo se desarrolla el tema de la identidad?", ["De esconder su idioma a valorarlo como fortaleza", "De sentirse orgullosa a sentirse avergonzada", "De trabajar en la empresa a perder el empleo"], "Lo que ocultaba se vuelve su valor."),
        ("Al principio: el anciano no deja que nadie toque su bicicleta. Al final: se la regala al niño del tercer piso, que la había mirado todo el verano.", "¿Cómo se desarrolla el tema del desapego?", ["De aferrarse a un objeto a regalarlo con gusto", "De la generosidad a la desconfianza", "No cambia: sigue sin dejar que la toquen"], "El regalo final contrasta con el principio."),
        ("Al principio: «Las matemáticas no son para mí», dice Rosa. A la mitad: estudia con su hijo para ayudarlo con la tarea. Al final: aprueba el examen de matemáticas del GED.", "¿Cómo se desarrolla el tema de la confianza en uno mismo?", ["De creer que no puede a probar que sí puede", "De la seguridad inicial al fracaso final", "De estudiar sola a dejar de estudiar"], "El final desmiente la frase del principio.")]
CRUCE = [("Un padre trabaja de noche para pagar la escuela de su hijo y casi nunca puede verlo. El hijo crece sintiendo que su padre no lo quiere. Años después descubre los recibos de la colegiatura en una caja.", "¿Cómo se relacionan el sacrificio y la incomprensión?", ["El sacrificio causa la distancia que lleva a la incomprensión", "La incomprensión del hijo hace que el padre trabaje de noche", "El sacrificio y la incomprensión no tienen relación"], "Uno causa al otro."),
         ("Una joven quiere estudiar arte, pero su familia necesita que trabaje. Pinta en las noches, después del turno, en el reverso de los recibos de la tienda.", "¿Cómo se relacionan el deber familiar y la vocación?", ["Se oponen, y la joven busca espacio para los dos", "El deber familiar hace desaparecer la vocación", "La vocación resuelve los problemas de la familia"], "Tiran en direcciones contrarias."),
         ("Una anciana guarda la llave de la casa que perdió en la guerra. Se la da a su nieta el día en que esta compra su primer apartamento.", "¿Qué une los temas de la pérdida y la esperanza?", ["La llave, que es un símbolo de los dos", "El apartamento, que borra el pasado", "La guerra, que la nieta no conoció"], "Un objeto representa los dos temas."),
         ("Un hombre pierde su empleo en la fábrica. Para no quedarse en casa, empieza a arreglar las bicicletas de los niños del barrio. Al año tiene un pequeño taller y dos aprendices.", "¿Cómo interactúan la pérdida y la reinvención?", ["La pérdida del empleo provoca la reinvención", "La reinvención hace que pierda el empleo", "Se oponen: la pérdida impide reinventarse"], "Uno causa al otro."),
         ("Dos amigas de la infancia se separan cuando una se muda a otro estado. Durante años se escriben poco. Cuando una enferma, la otra cruza el país en autobús para cuidarla.", "¿Qué muestra mejor que la distancia y la amistad se cruzan?", ["El viaje en autobús para cuidarla", "Que una se mudó a otro estado", "Que durante años se escribieron poco"], "Es el momento en que la amistad vence a la distancia."),
         ("En un pueblo pequeño todos se conocen. Eso hace que nadie pase hambre, pero también que nadie pueda equivocarse sin que todos lo sepan.", "¿Cómo se relacionan la solidaridad y la falta de privacidad?", ["Las dos nacen de lo mismo: que todos se conocen", "La solidaridad elimina la falta de privacidad", "Describen dos pueblos distintos del cuento"], "Una misma causa produce los dos temas."),
         ("Un inmigrante aprende inglés para conseguir un mejor trabajo. Cuanto mejor lo habla, menos español hablan sus hijos en casa.", "¿Cómo se relacionan el progreso y la pérdida?", ["El progreso trae consigo una pérdida inesperada", "El progreso se detiene por la pérdida del idioma", "No hay ninguna relación entre los dos hechos"], "Avanzan en direcciones contrarias."),
         ("En «La máquina de coser», una abuela emigrante enseña a su nieta a coser con la máquina que trajo de su pueblo.", "¿Cómo interactúan el desarraigo y la herencia?", ["Transmitir el oficio alivia el dolor de emigrar", "La abuela emigró para poder enseñar a su nieta", "Los dos temas no se relacionan en el relato"], "Un tema resuelve al otro.")]


def tb(t, q): return f'<div class="texto-breve"><p>{t}</p></div><p><strong>{q}</strong></p>'


def practica():
    m1 = [it(tb(t, "¿Cuál es el tema?"), o, e, "Descarte la opción que solo cuenta lo que pasa (el asunto) y la que el texto no sostiene.") for t, o, e in TEMAS]
    m2 = [it(tb(t, q), o, e, "Compare cómo está el personaje o la situación al principio y al final.") for t, q, o, e in DESA]
    m3 = [it(tb(t, q), o, e, "¿Uno causa al otro, uno resuelve al otro, se oponen o un símbolo los une?") for t, q, o, e in CRUCE]
    mods = [("temas", "Los temas de un texto", C.om("m1", "Lea el fragmento y elija el tema formulado como idea completa.") + '<p class="fuente">Fragmentos y personajes creados para esta lección.</p>'),
            ("desarrollo", "El desarrollo de un tema", C.om("m2", "Elija cómo cambia el tema del principio al final.")),
            ("cruce", "Dónde se cruzan", C.om("m3", "Elija cómo interactúan los dos temas."))]
    js = C.js_datos("M1", m1) + C.js_datos("M2", m2) + C.js_datos("M3", m3) + 'creaBanco("m1", M1);\ncreaBanco("m2", M2);\ncreaBanco("m3", M3);\n'
    return C.pagina_practica(N, LE.titulo(N), "Tres actividades · los ejercicios cambian cada vez · dos intentos en cada uno", mods, js)


if __name__ == "__main__":
    LE.construye(N, leccion, practica, horas="Unas 3 a 4 horas")
