# -*- coding: utf-8 -*-
"""LearnGED · Artes del lenguaje (español) · Nivel 3 · Lección 7.1 · Texto argumentado: tesis, razones con hechos y transiciones.
Fuente: clases_leng3/clase_7-1.html (GEDparaHispanos) y gramatica/n3-l7-1.html, adaptadas al marco de LearnGED.
Datos del texto modelo: Academia Estadounidense de Medicina del Sueño (8 a 10 horas para jóvenes de 13 a 18 años, recomendación de 2016);
CDC, MMWR 67(3), 2018: en la encuesta nacional YRBS de 2015, el 72.7 % de los estudiantes de secundaria dormía menos de 8 horas en noches de escuela;
Academia Estadounidense de Pediatría, declaración de 2014 (no empezar antes de las 8:30); California, ley SB 328, vigente desde el 1 de julio de 2022
(secundarias no antes de las 8:30). Consultados en noviembre de 2026.
Uso: python3 tools/build_leng3_7_1.py
"""
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_es as LE
from leng_es import C
from build_leng2_7_1 import taller
from build_leng3_6_1 import it

LE.nivel(3)
N = "7-1"


def te(x): return f'<span class="t-te">{x}</span>'
def ra(x): return f'<span class="t-ra">{x}</span>'
def he(x): return f'<span class="t-he">{x}</span>'
def tr(x): return f'<span class="t-tr">{x}</span>'


MODELO = [
    "Muchos estudiantes de secundaria salen de casa antes de que amanezca y llegan a su primera clase medio dormidos. " + te("Las escuelas secundarias deberían empezar a las 8:30 de la mañana o más tarde, porque los adolescentes necesitan dormir más y porque la medida ya se ha aplicado con éxito."),
    tr("En primer lugar,") + " " + ra("los adolescentes no duermen lo que necesitan.") + " " + he("La Academia Estadounidense de Medicina del Sueño recomienda que los jóvenes de 13 a 18 años duerman entre 8 y 10 horas.") + " " + tr("Sin embargo,") + " " + he("según los Centros para el Control y la Prevención de Enfermedades (CDC), en 2015 casi tres de cada cuatro estudiantes de secundaria dormían menos de 8 horas en las noches de escuela.") + " " + tr("Además,") + " en la adolescencia el cuerpo tiende a dormirse y a despertarse más tarde, así que acostarse temprano no siempre es la solución.",
    tr("Por otra parte,") + " " + ra("la medida no es una idea imposible: ya se ha aplicado.") + " " + he("En 2014, la Academia Estadounidense de Pediatría recomendó que las escuelas intermedias y secundarias no empezaran antes de las 8:30.") + " California fue más lejos: " + he("desde 2022, una ley estatal prohíbe que sus escuelas secundarias empiecen antes de esa hora.") + " Si un estado con millones de estudiantes pudo organizarse, otros distritos también pueden.",
    tr("Es cierto que") + " cambiar el horario trae problemas: los autobuses, los deportes y los trabajos de la tarde tendrían que ajustarse. " + tr("No obstante,") + " esos son problemas de organización, que se resuelven con planificación, mientras que la falta de sueño afecta cada día la salud y el aprendizaje de los jóvenes.",
    tr("En conclusión,") + " empezar las clases más tarde es una medida que recomiendan los médicos y que ya funciona en un estado entero. " + tr("Por eso,") + " los distritos escolares deberían dar ese paso: sus estudiantes llegarían a clase despiertos y listos para aprender."]
FUENTES = ("Texto escrito para esta lección. Fuentes de los hechos: Academia Estadounidense de Medicina del Sueño, recomendación de horas de sueño de 2016; "
           "CDC, <em>Morbidity and Mortality Weekly Report</em> 67(3), 2018 (encuesta nacional de 2015: el 72.7&nbsp;% dormía menos de 8 horas); "
           "Academia Estadounidense de Pediatría, declaración de 2014; ley SB 328 de California, vigente desde el 1 de julio de 2022. Consultadas en noviembre de 2026.")
ROLES = ["Introducción con la tesis", "Razón 1", "Razón 2", "Objeción y respuesta", "Conclusión"]


def leccion():
    P = C.Practicas()
    s1 = f"""<p>En el Tema 5 aprendió a evaluar los argumentos de otros: buscar la afirmación, revisar si las razones tienen evidencia. Ahora le toca construir el suyo. En el Nivel 2 escribió textos de opinión; en este nivel da un paso más: una tesis precisa, razones apoyadas en hechos de fuentes confiables, una objeción respondida y párrafos que se encadenan. Es exactamente lo que va a necesitar en la respuesta extendida del GED.</p>
{C.tabla("Diferencias entre un texto de opinión y un texto argumentado", ["Texto de opinión (Nivel 2)", "Texto argumentado (Nivel 3)"],
         [["Una postura: «Creo que…».", "Una <strong>tesis</strong>: la postura más las razones, en una oración precisa."],
          ["Razones con ejemplos de la vida diaria.", "Razones con <strong>hechos</strong>: datos, estudios, leyes, expertos, con su fuente."],
          ["Conectores dentro del párrafo.", "<strong>Transiciones</strong> que unen un párrafo con otro y muestran el camino del razonamiento."],
          ["La objeción es opcional.", "Se reconoce una <strong>objeción</strong> y se responde."]], fila_th=False)}"""

    s2 = f"""<p>La <strong>tesis</strong> es la oración que dice qué defiende y, casi siempre, por qué. Una buena tesis cumple tres condiciones:</p>
{C.tabla("Tres condiciones de una buena tesis, con ejemplos", ["Condición", "✖️ No la cumple", "✔️ La cumple"],
         [["Es <strong>discutible</strong>: alguien podría estar en desacuerdo.", "«Dormir es necesario para la salud». (Nadie lo discute: es un hecho.)", "«Las secundarias deberían empezar a las 8:30 o más tarde»."],
          ["Es <strong>específica</strong>: dice exactamente qué propone.", "«Hay que cambiar algo en las escuelas».", "«…empezar a las 8:30 o más tarde»."],
          ["<strong>Anuncia las razones</strong>: adelanta el camino del texto.", "«Las secundarias deberían empezar más tarde y punto».", "«…porque los adolescentes necesitan dormir más y porque ya se ha hecho con éxito»."]])}
{P("Tesis 1", "Tema: los teléfonos en clase. ¿Cuál es la mejor tesis?", ["Los teléfonos celulares se inventaron hace más de cincuenta años.", "Las escuelas deberían guardar los teléfonos en clase, porque distraen y afectan las notas.", "Los teléfonos en clase son un tema del que se habla mucho hoy en día."], 1,
   {0: "Es un hecho: nadie lo discute.", 2: "No toma postura."}, "Es discutible, específica y anuncia dos razones.")}
{P("Tesis 2", "«Hay que mejorar el transporte». ¿Qué le falta a esta tesis?", ["Una cifra de la cantidad de pasajeros al año", "Un conector como «en conclusión» al final", "Decir qué cambio concreto se propone y por qué"], 2,
   {0: "Las cifras van en las razones, no en la tesis.", 1: "No es eso."}, "Es vaga: ¿más autobuses?, ¿más baratos?, ¿más seguros? Y no dice por qué.")}
{P("Tesis 3", "¿Cuál de estas tesis <strong>anuncia sus razones</strong>?", ["La ciudad debería abrir más clínicas, porque hay largas esperas y muchos barrios sin servicio.", "La ciudad debería abrir más clínicas en todos los barrios de la ciudad que lo necesiten.", "La ciudad debería abrir más clínicas lo antes posible, este mismo año, sin perder tiempo."], 0,
   {1: "Dice dónde, pero no por qué.", 2: "Dice cuándo, pero no por qué."}, "Las otras dos dicen qué, pero no <strong>por qué</strong>.")}"""

    mod = "".join(f'<p><span class="num-p" aria-hidden="true">{i}</span>{p}</p>' for i, p in enumerate(MODELO, 1))
    plano = " ".join(re.sub("<[^>]+>", "", p) for p in MODELO)
    s3 = f"""<p>Lea el texto. Busque la tesis y siga el camino del razonamiento con las transiciones. Después pulse <strong>Mostrar las partes</strong>.</p>
<p>{LE.escuchar(plano, "Escuchar el texto")} <button type="button" class="btn-sec" id="btn-ta" aria-pressed="false">Mostrar las partes</button></p>
<div class="articulo lectura-ta" id="modelo-ta"><p><strong>Que la secundaria empiece más tarde</strong></p>{mod}</div>
<p class="leyenda-partes" id="ley-ta"><span style="background:#dbeafe">Tesis</span><span style="background:#dcfce7">Razón</span><span style="background:#fef3c7">Hecho con su fuente</span><span style="background:#ede9fe">Transición</span></p>
<p class="fuente">{FUENTES}</p>
<script>(function(){{var b=document.getElementById("btn-ta"),t=document.getElementById("modelo-ta"),l=document.getElementById("ley-ta");b.addEventListener("click",function(){{var on=t.classList.toggle("ta-on");l.classList.toggle("ver",on);b.setAttribute("aria-pressed",on?"true":"false");b.textContent=on?"Ocultar las partes":"Mostrar las partes";}});}})();</script>
{P("Modelo 1", "¿Dónde está la tesis del texto modelo?", ["En la primera oración del párrafo 2", "En la última oración del párrafo 1", "En el párrafo 5, la conclusión"], 1,
   {0: "Ahí empieza la primera razón.", 2: "La conclusión la repite, pero no es donde aparece."}, "Tras una oración que presenta el problema, el párrafo 1 termina con la <strong>tesis</strong>.")}
{P("Modelo 2", "¿Qué hecho apoya la razón 1?", ["Una ley de California desde 2022 fija la hora de entrada", "Los autobuses y los deportes tendrían que ajustarse", "Casi tres de cada cuatro estudiantes dormían menos de 8 horas"], 2,
   {0: "Ese apoya la razón 2.", 1: "Eso es la objeción."}, "Viene de los <strong>CDC</strong>.")}
{P("Modelo 3", "¿Qué hace el párrafo 4?", ["Reconoce una objeción y la responde", "Da una tercera razón con un hecho", "Presenta la tesis por primera vez"], 0,
   {1: "No da otra razón: responde a quien no está de acuerdo.", 2: "La tesis está en el párrafo 1."}, "«Es cierto que…» <strong>reconoce</strong>; «No obstante…» <strong>responde</strong>.")}"""

    s4 = f"""<p>Una <strong>razón</strong> dice por qué debemos aceptar la tesis. Un <strong>hecho</strong> demuestra que la razón es verdad. En un texto argumentado, cada razón necesita al menos un hecho, y cada hecho, su fuente.</p>
{C.tabla("Razón sin hecho y razón con hecho", ["Razón sin hecho", "Razón con hecho"],
         [["«Los adolescentes están cansados». ¿Quién lo dice? ¿Cuántos?", "«Según los CDC, en 2015 casi tres de cada cuatro estudiantes de secundaria dormían menos de 8 horas»."]], fila_th=False)}
<p><strong>Frases para presentar un hecho con su fuente:</strong> <em>según…, de acuerdo con…, un estudio de… encontró que…, los datos de… muestran que…, la ley… establece que…</em></p>
{C.caja("ojo", "Recuerde la Lección 6.2", "<p>Un hecho se puede comprobar; un juicio no. En un texto argumentado, la tesis es un juicio, pero las razones se apoyan en hechos.</p>")}
{P("Hechos 1", "«Según la Oficina del Censo, más de 40 millones de personas en los Estados Unidos hablan español en casa». ¿Qué es?", ["Una opinión sin hecho", "Una razón con hecho"], 1,
   {0: "Tiene un dato y una fuente."}, "Un dato con su fuente: se puede comprobar.")}
{P("Hechos 2", "«Todos sabemos que estudiar de noche es lo más difícil del mundo». ¿Qué es?", ["Una opinión sin hecho", "Una razón con hecho"], 0,
   {1: "«Todos sabemos» no es una fuente."}, "«Todos sabemos» y «lo más difícil del mundo» no prueban nada.")}
{P("Hechos 3", "«Me parece que el autobús siempre llega tarde». ¿Qué es?", ["Una razón con hecho", "Una opinión sin hecho"], 1,
   {0: "«Me parece» es una impresión."}, "«Me parece» y «siempre» son una impresión personal, no un dato.")}"""

    s5 = f"""<p>Un texto argumentado de cinco párrafos sigue casi siempre este orden: <strong>introducción con la tesis → razón 1 → razón 2 → objeción y respuesta → conclusión</strong>. Las transiciones son las palabras que abren cada párrafo y le dicen al lector qué relación tiene con el anterior.</p>
{C.tabla("Transiciones entre párrafos según su función", ["Para…", "Transiciones"],
         [["Empezar la primera razón", "En primer lugar · Para empezar · La primera razón es que"], ["Añadir otra razón", "Por otra parte · Además · En segundo lugar · Asimismo"],
          ["Reconocer una objeción", "Es cierto que · Algunos dirán que · Se podría pensar que"], ["Responder a la objeción", "No obstante · Sin embargo · Aun así"],
          ["Mostrar una consecuencia", "Por lo tanto · Por eso · En consecuencia"], ["Concluir", "En conclusión · En definitiva · Por todo lo anterior"]])}
<h3>Ordene el argumento</h3>
<p>Estos párrafos de otro texto, sobre las ciclovías, están desordenados. ¿Qué lugar ocupa cada uno?</p>
{P("Orden 1", "«Algunos dirán que las ciclovías quitan espacio a los autos. No obstante, cada persona en bicicleta es un auto menos en el tráfico».", ROLES, 3,
   {0: "No presenta el tema.", 1: "«Algunos dirán que» no abre una razón.", 2: "«Algunos dirán que» no abre una razón.", 4: "No cierra el texto."}, "Reconoce una objeción y la responde.")}
{P("Orden 2", "«Por otra parte, una ciclovía cuesta mucho menos que ampliar una calle para autos, según el departamento de transporte de la ciudad».", ROLES, 2,
   {0: "No presenta el tema.", 1: "«Por otra parte» añade algo a lo que ya se dijo.", 3: "No responde a nadie.", 4: "No cierra el texto."}, "«Por otra parte» añade la <strong>segunda razón</strong>: el costo.")}
{P("Orden 3", "«En conclusión, las ciclovías son seguras, baratas y descongestionan la ciudad. Por eso, el concejo debería aprobar las nuevas rutas».", ROLES, 4,
   {0: "«En conclusión» no abre un texto.", 1: "No.", 2: "No.", 3: "No."}, "Cierra y pide una acción.")}
<h3>Elija la transición</h3>
{P("Transición 1", "<em>«___ abrir más clínicas cuesta dinero».</em> (El autor va a reconocer una objeción.)", ["Por lo tanto", "En primer lugar", "Es cierto que"], 2,
   {0: "Muestra una consecuencia.", 1: "Abre la primera razón."}, "<strong>Es cierto que</strong> reconoce lo que diría alguien en contra.")}
{P("Transición 2", "<em>«Es cierto que cuesta dinero. ___, atender a tiempo evita gastos mayores en emergencias».</em>", ["No obstante", "Además", "Por ejemplo"], 0,
   {1: "Además suma; aquí hay que contrastar.", 2: "No da un ejemplo."}, "<strong>No obstante</strong> responde a la objeción con un contraste.")}
{C.caja("tip", "Si tiene con quién practicar", "<p>«Ordenen el argumento». Escriban cada párrafo del texto modelo en un papel, sin las transiciones, y mézclenlos. El otro los ordena y dice qué transición pondría al principio de cada uno.</p>")}"""

    s6 = f"""<p>Elija un tema (o proponga uno suyo): ¿Deberían los empleadores dar tiempo pagado para estudiar? · ¿Debería ser gratis el transporte público para los estudiantes adultos? · ¿Deberían las escuelas prohibir los teléfonos celulares en clase? · ¿Debería su ciudad tener más ciclovías?</p>
<p>Antes de escribir, busque <strong>al menos dos hechos con su fuente</strong> (un dato, una ley, un estudio, un experto). Después planifique:</p>
<div class="texto-breve"><p><strong>Párrafo 1 · Tesis:</strong> ______ debería ______, porque ______ y porque ______.</p>
<p><strong>Párrafo 2 · Razón 1:</strong> En primer lugar, ______. Según ______, ______.</p>
<p><strong>Párrafo 3 · Razón 2 y objeción:</strong> Por otra parte, ______. De acuerdo con ______, ______. Es cierto que ______; no obstante, ______.</p>
<p><strong>Cierre · Conclusión:</strong> En conclusión, ______. Por eso, ______.</p></div>
<p>Puede juntar la razón 2 y la objeción en un párrafo y cerrar con una o dos oraciones de conclusión: el plan pide dos o tres párrafos.</p>
{taller("3-7-1", "Su texto argumentado (dos o tres párrafos)", "Tesis… En primer lugar, … Según… Por otra parte, … Es cierto que… No obstante, … En conclusión, …", 8, 150,
        ["en primer lugar", "para empezar", "por otra parte", "además", "asimismo", "en segundo lugar", "es cierto que", "algunos dirán que", "no obstante", "sin embargo", "aun así", "por lo tanto", "por eso", "en consecuencia", "en conclusión", "en definitiva", "según", "de acuerdo con"],
        ["Mi tesis es discutible, específica y anuncia mis razones.", "Cada razón tiene al menos un hecho con su fuente.", "Reconozco una objeción y la respondo.", "Cada párrafo empieza con una transición que muestra su función.", "La conclusión repite la tesis con otras palabras y cierra."])}
<h3>Rúbrica: así se evaluará su texto</h3>
{C.tabla("Rúbrica del texto argumentado: cuatro criterios en cuatro niveles", ["Criterio", "4 · Excelente", "3 · Bien", "2 · En camino", "1 · Inicial"],
         [["Tesis clara", "Discutible, específica y anuncia las razones", "Discutible y específica, sin anunciar razones", "Vaga o difícil de encontrar", "No hay tesis"],
          ["Ideas organizadas", "Orden lógico; cada párrafo cumple una función", "Orden lógico con algún salto", "Ideas mezcladas entre párrafos", "Sin orden reconocible"],
          ["Razones con hechos", "Cada razón tiene un hecho con su fuente", "Hay hechos, pero falta alguna fuente", "Una sola razón con hecho", "Solo opiniones"],
          ["Transiciones", "Variadas y unen los párrafos con sentido", "Correctas pero repetidas", "Pocas o mal usadas", "Ninguna"]])}
<p><strong>Total:</strong> 16 puntos.</p>"""

    secciones = [("s1", "De la opinión al argumento", s1), ("s2", "La tesis", s2), ("s3", "Texto modelo: la hora de entrada", s3),
                 ("s4", "Razones con hechos", s4), ("s5", "El orden y las transiciones", s5), ("s6", "Taller: escriba su texto argumentado", s6)]
    tarea = [("Su texto.", "Termine su texto del taller, revíselo con la lista y la rúbrica, y entréguelo a su maestro o compártalo en el foro del curso."),
             ("El texto de un compañero.", "Lea el de un compañero y responda: ¿cuál es su tesis? ¿Qué hecho es el más fuerte? ¿Qué transición le añadiría?"),
             ("Una carta al editor.", "Busque una carta al editor en un periódico. Subraye la tesis y diga si las razones tienen hechos con fuente.")]
    quiz = [
        ("¿Qué es la <strong>tesis</strong> de un texto argumentado?", ["La oración que dice qué defiende el autor y por qué", "El dato más importante que aparece en el texto", "La última oración del texto, en la conclusión"], 0, {1: "El dato apoya; no es la tesis.", 2: "La conclusión la repite."}, "Qué defiende y <strong>por qué</strong>."),
        ("¿Cuál de estas oraciones es una tesis <strong>discutible</strong>?", ["La ciudad debería prohibir los autos en el centro los domingos.", "Chicago es la tercera ciudad más poblada de los Estados Unidos.", "Los autos funcionan con gasolina, con diésel o con electricidad."], 0, {1: "Es un hecho.", 2: "Es un hecho."}, "Alguien podría no estar de acuerdo."),
        ("¿Cuál es la tesis del texto modelo?", ["Las secundarias deberían empezar a las 8:30 o más tarde", "Los adolescentes duermen menos de 8 horas al día", "California aprobó una ley sobre la hora de entrada"], 0, {1: "Es un hecho que apoya la razón 1.", 2: "Es un hecho que apoya la razón 2."}, "Empezar a las <strong>8:30 o más tarde</strong>."),
        ("Según el texto modelo, ¿cuántas horas deberían dormir los jóvenes de 13 a 18 años?", ["Entre 8 y 10 horas", "Entre 6 y 8 horas", "Exactamente 7 horas"], 0, {1: "Es menos de lo recomendado.", 2: "No."}, "Entre <strong>8 y 10</strong> horas."),
        ("¿Qué hecho del texto modelo apoya la idea de que la medida ya se aplicó?", ["Una ley de California vigente desde 2022", "La recomendación de dormir de 8 a 10 horas", "El problema de los autobuses escolares"], 0, {1: "Apoya la razón 1.", 2: "Es la objeción."}, "La ley de <strong>California</strong>."),
        ("¿Cuál es una <strong>razón con hecho</strong>?", ["Según los CDC, la mayoría de los estudiantes duerme menos de 8 horas.", "Todo el mundo sabe que los jóvenes de hoy duermen muy poco.", "Me parece que los estudiantes están siempre cansados en clase."], 0, {1: "No tiene fuente.", 2: "Es una impresión."}, "Tiene un dato y su <strong>fuente</strong>."),
        ("¿Para qué sirve reconocer una objeción en un argumento?", ["Para responderla y hacer más fuerte la tesis", "Para cambiar de tesis a mitad del texto", "Para que el texto quede más largo y completo"], 0, {1: "La tesis no cambia.", 2: "No es por el largo."}, "Para <strong>responderla</strong>."),
        ("¿Qué transición sirve para <strong>responder</strong> a una objeción?", ["No obstante", "En primer lugar", "Asimismo"], 0, {1: "Abre la primera razón.", 2: "Añade."}, "<strong>No obstante</strong>."),
        ("¿Qué transición sirve para <strong>añadir</strong> otra razón?", ["Por otra parte", "En conclusión", "Es cierto que"], 0, {1: "Concluye.", 2: "Reconoce una objeción."}, "<strong>Por otra parte</strong>."),
        ("¿Cuál es el orden más lógico de un texto argumentado?", ["Tesis, razones, objeción y respuesta, conclusión", "Conclusión, objeción, razones y tesis al final", "Razones, tesis, conclusión y objeción al final"], 0, {1: "Está al revés.", 2: "La tesis va primero."}, "<strong>Tesis → razones → objeción → conclusión</strong>."),
        ("¿Qué le falta a «Hay que cambiar algo en las escuelas» para ser una buena tesis?", ["Ser específica y anunciar sus razones", "Tener una transición al principio", "Llevar una cifra con su fuente"], 0, {1: "La tesis no necesita transición.", 2: "Las cifras van en las razones."}, "Es <strong>vaga</strong> y no dice por qué."),
        ("¿Qué frase presenta un hecho con su fuente?", ["De acuerdo con la Academia de Pediatría…", "En mi opinión personal…", "Todo el mundo sabe que…"], 0, {1: "Presenta una opinión.", 2: "No es una fuente."}, "<strong>De acuerdo con…</strong>"),
    ]
    filas = [
        ("Tesis", "Escribo una tesis discutible, específica y que anuncia mis razones.", "Mi tesis toma postura, pero no anuncia razones.", "Mi tesis es vaga (<a href=\"#s2\">repase la sección 2</a>)."),
        ("Razones con hechos", "Cada razón tiene un hecho con su fuente.", "Tengo hechos, pero me falta alguna fuente.", "Solo tengo opiniones (<a href=\"#s4\">repase la sección 4</a>)."),
        ("Orden y transiciones", "Ordeno los párrafos y los uno con transiciones variadas.", "Uso transiciones, pero repito las mismas.", "No sé cómo unir los párrafos (<a href=\"#s5\">repase la sección 5</a>)."),
    ]
    cierre = "<p>Ya construye un argumento con tesis, razones con hechos, una objeción respondida y transiciones. En la próxima lección escribirá un <strong>texto informativo</strong> con vocabulario de dominio y análisis.</p>"
    glosario = [("Tesis", "Oración que dice qué defiende el autor y por qué."), ("Razón", "Lo que explica por qué aceptar la tesis."),
                ("Hecho", "Dato, ley, estudio o experto que se puede comprobar."), ("Objeción", "Lo que diría alguien que no está de acuerdo."),
                ("Transición", "Palabra o frase que une un párrafo con otro y muestra su función.")]
    conexion = ("<p>En la Lección 7.1 del Nivel 2 escribió un texto de opinión, y en el Tema 5 de este nivel evaluó argumentos. Hoy construye el suyo, como en la respuesta extendida del GED.</p>"
                "<p><strong>Lo que necesita:</strong> su cuaderno y, para el taller, unos 40 minutos y dos hechos con su fuente.</p>")
    estd = LE.estandares(["W.2", "W.1"], base=["R.8.1", "R.8.2", "L.1.9"])
    return C.pagina_leccion(N, LE.titulo(N), "Una tesis, dos hechos, un camino claro.", ["Escritura", "Argumentos"],
                            ["<strong>Escribir</strong> una tesis discutible, específica y que anuncie las razones.", "<strong>Apoyar</strong> cada razón con un hecho y su fuente.",
                             "<strong>Reconocer</strong> una objeción y responderla.", "<strong>Unir</strong> los párrafos con transiciones."],
                            estd, conexion, secciones, tarea, quiz, filas, cierre, ("7-2", LE.titulo("7-2")), glosario, P)


TESIS = [("Los teléfonos en clase", "Las escuelas deberían guardar los teléfonos en clase, porque distraen y bajan la concentración.", "Muchos estudiantes de secundaria tienen hoy un teléfono celular propio con internet.", "Los teléfonos en clase son un tema que preocupa a muchas familias y a los maestros."),
         ("El transporte para estudiantes adultos", "La ciudad debería dar transporte gratis a los estudiantes adultos, porque el costo les impide ir a clase.", "La ciudad tiene autobuses, trenes y bicicletas de alquiler para todos sus habitantes.", "Habría que hacer algo con el transporte para los que estudian de noche en la ciudad."),
         ("Las ciclovías", "El concejo debería construir más ciclovías protegidas, porque reducen los accidentes y cuestan poco.", "Una ciclovía es un carril de la calle reservado solo para las bicicletas y los patines.", "Las bicicletas y los autos tienen que compartir todos los días las calles de la ciudad."),
         ("El tiempo para estudiar", "Las empresas deberían dar dos horas pagadas para estudiar, porque así retienen y preparan a su gente.", "Muchos adultos estudian por la noche, después de terminar su jornada de trabajo.", "Estudiar y trabajar a la vez es algo de lo que se habla bastante en las empresas."),
         ("La comida en las escuelas", "Las escuelas deberían ofrecer fruta fresca en cada almuerzo, porque mejora la dieta y cuesta poco.", "Las escuelas públicas del país sirven el almuerzo a millones de niños cada día.", "La comida de las escuelas podría ser un poco diferente de lo que es hoy en día."),
         ("Los árboles en el barrio", "La ciudad debería plantar árboles en cada cuadra, porque dan sombra y refrescan el barrio en verano.", "Los árboles absorben dióxido de carbono del aire y producen oxígeno.", "Los árboles son bonitos y a casi todo el mundo le gustan en su calle."),
         ("Las bibliotecas", "Las bibliotecas deberían abrir hasta las nueve, porque muchos adultos estudian después del trabajo.", "Las bibliotecas públicas prestan libros, películas y computadoras sin cobrar a sus lectores.", "Las bibliotecas son lugares importantes para toda la comunidad, de día y de noche."),
         ("El horario de los parques", "La ciudad debería abrir los parques hasta las diez en verano, porque de día hace calor y las familias trabajan.", "Chicago tiene más de 500 parques, administrados por el distrito de parques de la ciudad.", "Los parques de la ciudad podrían funcionar de otra manera durante los meses de verano.")]
ARG = [("Tiempo pagado para estudiar", ["Los empleadores deberían dar dos horas pagadas a la semana para estudiar, porque así retienen a sus trabajadores y los preparan mejor.", "En primer lugar, formar a los empleados que ya se tienen cuesta menos que contratar y entrenar a otros nuevos.", "Por otra parte, un trabajador que termina el GED o aprende inglés puede asumir tareas de más responsabilidad.", "Es cierto que dos horas menos de trabajo tienen un costo. Sin embargo, ese costo se recupera con empleados más preparados que no se van.", "En definitiva, el tiempo para estudiar no es un regalo: es una inversión para la empresa y para el trabajador."]),
       ("Los teléfonos en clase", ["Las escuelas deberían guardar los teléfonos durante las clases, porque distraen a los estudiantes y les quitan concentración.", "Para empezar, cada notificación interrumpe lo que el estudiante está haciendo, y volver a concentrarse toma tiempo.", "Además, sin el teléfono en la mano, los estudiantes participan más en las discusiones de la clase.", "Algunos padres temen no poder comunicarse con sus hijos en una emergencia. No obstante, la escuela siempre puede llamar a la familia desde la oficina.", "Por todo lo anterior, guardar los teléfonos ayudaría a que la clase cumpla su función: enseñar y aprender."]),
       ("Transporte gratis para estudiantes adultos", ["La ciudad debería ofrecer transporte gratis a los estudiantes adultos, porque el costo los aleja de las clases y porque su educación beneficia a todos.", "En primer lugar, para quien gana poco, pagar el pasaje varias veces por semana para ir a clase es un gasto que pesa.", "Por otra parte, un adulto que termina sus estudios puede conseguir un empleo mejor y pagar más impuestos.", "Se podría pensar que la ciudad no tiene dinero para eso. Aun así, el gasto sería pequeño comparado con lo que gana la ciudad.", "En conclusión, un pasaje gratis es una ayuda pequeña que puede cambiar el futuro de un estudiante y de su ciudad."]),
       ("Árboles en el patio de la escuela", ["La escuela debería plantar árboles en su patio, porque dan sombra en los días de calor y sirven para las clases de ciencias.", "En primer lugar, la sombra de los árboles mantiene más frescos el suelo y el aire en los días de calor.", "Además, los estudiantes podrían medir y observar los árboles en sus clases de ciencias durante todo el año.", "Es cierto que plantar y cuidar árboles da trabajo. Sin embargo, las familias y los estudiantes podrían organizar jornadas de voluntarios.", "En definitiva, unos cuantos árboles convertirían un patio de cemento en un lugar más fresco y en un aula al aire libre."])]
TRANS = [("La introducción presenta la tesis.", "«___, las clínicas de barrio atienden a quien no tiene auto».", "En primer lugar", "En conclusión", "No obstante", "Abre la primera razón."),
         ("El párrafo anterior dio la primera razón.", "«___, una clínica cerca de casa evita muchas visitas a la sala de emergencias».", "Por otra parte", "Es cierto que", "En primer lugar", "Añade una segunda razón."),
         ("El párrafo anterior dio dos razones.", "«___ abrir una clínica cuesta dinero».", "Es cierto que", "Por lo tanto", "Además", "Reconoce una objeción."),
         ("El párrafo reconoce que cuesta dinero.", "«Es cierto que cuesta dinero. ___, atender a tiempo ahorra gastos mayores después».", "No obstante", "Asimismo", "Por ejemplo", "Responde a la objeción con un contraste."),
         ("Ya se dieron las razones y se respondió la objeción.", "«___, más clínicas de barrio harían una ciudad más sana».", "En definitiva", "Para empezar", "Sin embargo", "Anuncia el cierre."),
         ("El párrafo anterior dijo que muchos trabajadores no tienen auto.", "«___, necesitan servicios que puedan alcanzar a pie o en autobús».", "Por lo tanto", "En primer lugar", "Algunos dirán que", "Muestra una consecuencia de lo anterior."),
         ("El párrafo anterior dio la primera razón a favor de las ciclovías.", "«___, cuestan mucho menos que ampliar una calle para autos».", "Asimismo", "Aun así", "En conclusión", "Añade otra razón del mismo lado."),
         ("La tesis defiende abrir la biblioteca de noche.", "«___ abrir de noche obliga a pagar más horas al personal».", "Algunos dirán que", "En consecuencia", "En segundo lugar", "Presenta lo que diría alguien en contra."),
         ("El párrafo presentó la objeción del costo del personal.", "«___, muchos estudiantes adultos no tienen otro lugar tranquilo para estudiar».", "Aun así", "Además", "Por ejemplo", "Responde a la objeción: a pesar del costo, hay una razón más fuerte."),
         ("El texto defiende más árboles en la escuela.", "«___, unos cuantos árboles harían del patio un aula al aire libre».", "Por todo lo anterior", "Es cierto que", "En primer lugar", "Resume y concluye.")]


def tb(x):
    return f'<div class="texto-breve"><p>{x}</p></div>'


def practica():
    pte = "Una tesis toma postura (alguien podría no estar de acuerdo), dice qué se propone y por qué."
    m1 = []
    for i, (t, buena, hecho, vaga) in enumerate(TESIS):
        sin = buena.split(", porque")[0] + [". Es algo que hay que hacer cuanto antes en todas partes.", ". Así lo pienso, y creo que así debería ser en todo el país."][i % 2]
        ops = [buena, hecho, sin] if i % 2 else [buena, sin, vaga]
        n = ("Es discutible, específica y anuncia sus razones. " + (f"«{hecho}» es un hecho que nadie discute; la otra toma postura, pero no dice por qué." if i % 2 else f"La otra postura no dice por qué; «{vaga}» ni siquiera toma postura."))
        m1.append(it(f'<p class="rel"><strong>Tema:</strong> {t}</p><p><strong>¿Cuál es la mejor tesis?</strong></p>', ops, n, pte))
    R = ["la introducción con la tesis", "la razón 1", "la razón 2", "la objeción y su respuesta", "la conclusión"]
    por = "Recuerde el orden: tesis → razón 1 → razón 2 → objeción y respuesta → conclusión. Las transiciones del principio le dan la pista."
    m2 = []
    for t, p in ARG:
        m2.append(it(f'<p class="rel"><strong>{t}</strong></p><p><strong>¿Qué párrafo va primero?</strong></p>', [p[0], p[3], p[4]], "Primero va la introducción, que termina con la tesis.", por))
        for i in range(4):
            otros = [k for k in range(5) if k not in (i, i + 1)]
            d1, d2 = otros[(i + 1) % len(otros)], otros[(i + 2) % len(otros)]
            m2.append(it(f'<p class="rel"><strong>{t}</strong></p>' + tb(f"Acaba de leer {R[i]}: «{p[i]}»") + "<p><strong>¿Qué párrafo sigue?</strong></p>",
                         [p[i + 1], p[d1], p[d2]], f"Sigue {R[i + 1]}. Fíjese en la transición con que empieza.", por))
    ptr = "¿Este párrafo añade, reconoce una objeción, la responde, muestra una consecuencia o concluye?"
    m3 = [it(tb(f"<strong>Antes:</strong> {a}") + tb(f"<strong>Este párrafo:</strong> {b}") + "<p><strong>¿Qué transición va en el espacio?</strong></p>", [c, d1, d2], f"«{c}». {n}", ptr)
          for a, b, c, d1, d2, n in TRANS]
    mods = [("tesis", "La mejor tesis", C.om("m1", "Elija la tesis discutible, específica y que anuncia sus razones.") + '<p class="fuente">Tesis y textos breves creados para practicar.</p>'),
            ("ordene", "Ordene el argumento", C.om("m2", "Lea el párrafo y elija el que sigue.")),
            ("transiciones", "Las transiciones", C.om("m3", "Elija la transición que une los dos párrafos."))]
    js = C.js_datos("M1", m1) + C.js_datos("M2", m2) + C.js_datos("M3", m3) + 'creaBanco("m1", M1);\ncreaBanco("m2", M2);\ncreaBanco("m3", M3);\n'
    return C.pagina_practica(N, LE.titulo(N), "Tres actividades · los ejercicios cambian cada vez · dos intentos en cada uno", mods, js)


if __name__ == "__main__":
    LE.construye(N, leccion, practica, horas="Unas 3 a 4 horas")
