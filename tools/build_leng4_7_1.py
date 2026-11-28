# -*- coding: utf-8 -*-
"""LearnGED · Artes del lenguaje (español) · Nivel 4 · Lección 7.1 · Ensayo argumentativo: afirmación, contrargumento y refutación.
Fuente: clases_leng4/clase_7-1.html (GEDparaHispanos) y gramatica/n4-l7-1.html, adaptadas al marco de LearnGED.
Datos del ensayo modelo: Ciudad de Chicago, comunicado del 30 de septiembre de 2019 (fin de las multas el 1 de octubre de 2019);
NPR, «"We Wanted Our Patrons Back"», 30 de noviembre de 2019 (aumento del 240 % de las devoluciones en tres semanas, según la comisionada Andrea Telli).
Consultados en noviembre de 2026.
Uso: python3 tools/build_leng4_7_1.py
"""
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_es as LE
from leng_es import C
from build_leng2_7_1 import taller
from build_leng3_6_1 import it

LE.nivel(4)
N = "7-1"
CHI = "https://www.chicago.gov/city/en/depts/mayor/press_room/press_releases/2019/september/EliminateLibraryLateFees.html"
NPR = "https://www.npr.org/2019/11/30/781374759/we-wanted-our-patrons-back-public-libraries-scrap-late-fines-to-alleviate-inequi"


def AF(x): return f'<span class="sb sb-s" data-t="afirmación">{x}</span>'
def RZ(x, n): return f'<span class="sb sb-v" data-t="razón {n} y evidencia">{x}</span>'
def CO(x): return f'<span class="sb sb-a" data-t="contrargumento">{x}</span>'
def RE(x): return f'<span class="sb sb-d" data-t="refutación">{x}</span>'
def TR(x): return f'<span class="tr-box">{x}</span>'


ENS = ["Durante décadas, devolver tarde un libro de la biblioteca costaba unos centavos al día. Parece poco, pero para muchas familias esas multas se acumulaban hasta convertirse en una deuda que les cerraba la puerta. " + AF("Las bibliotecas públicas deberían eliminar las multas por devolución tardía, porque alejan a quienes más necesitan la biblioteca y no consiguen que los libros vuelvan") + ".",
       TR("En primer lugar") + ", " + RZ("las multas pesan sobre todo en quienes tienen menos. Una familia con ingresos estables paga la multa y sigue usando la biblioteca; una familia que no puede pagarla deja de ir, y con ella se van las computadoras, los libros y las clases gratuitas. Cuando Chicago eliminó las multas el 1 de octubre de 2019 —el sistema de bibliotecas más grande del país en hacerlo—, la alcaldía presentó la medida como una forma de quitar barreras, sobre todo a los jóvenes y a las familias de bajos ingresos", 1) + ".",
       TR("Además") + ", " + RZ("las multas no logran su propósito. Según la comisionada de las bibliotecas de Chicago, Andrea Telli, la devolución de materiales aumentó un 240&nbsp;% en las tres semanas siguientes a la eliminación de las multas y de las deudas anteriores. Muchos usuarios contaron que no volvían a la biblioteca porque debían multas", 2) + ". " + TR("Es decir") + ", la multa no hacía que los libros regresaran: los retenía.",
       TR("Es cierto que") + " " + CO("algunos temen que, sin multas, la gente se quede con los libros sin plazo, y que la biblioteca pierda el dinero que recaudaba") + ". " + TR("Sin embargo") + ", " + RE("la experiencia de Chicago muestra lo contrario en lo que más importa: los libros volvieron. Una multa que aleja al usuario y además retiene el libro no protege la colección, sino que la vacía") + ". " + TR("Por otra parte") + ", " + RE("una biblioteca pública no existe para recaudar, sino para prestar") + ".",
       TR("En resumen") + ", las multas castigan a las familias que más necesitan la biblioteca y no cumplen la función de recuperar los libros. " + TR("Por eso") + ", las bibliotecas que todavía las cobran deberían seguir el ejemplo de Chicago."]
FUENTES = (f'Ensayo escrito para esta lección con datos de: Ciudad de Chicago, <a href="{CHI}" target="_blank" rel="noopener">comunicado del 30 de septiembre de 2019</a>; '
           f'NPR, <a href="{NPR}" target="_blank" rel="noopener">«“We Wanted Our Patrons Back”»</a>, 30 de noviembre de 2019. Consultados en noviembre de 2026.')


def leccion():
    P = C.Practicas()
    s1 = f"""<p>En el Nivel 3 escribió un texto argumentado de un párrafo largo, con tesis, razones y una objeción respondida. Ahora da el salto al <strong>ensayo completo</strong>, de cuatro o cinco párrafos. Es la destreza que pide la respuesta extendida del GED: allí no escribirá su opinión sobre un tema, sino que analizará dos textos; pero para juzgar bien un argumento ajeno, primero hay que saber construir uno propio. Todo lo que aprendió en los Temas 4 y 5 (apelaciones, falacias, evidencia suficiente) se usa aquí al revés: ahora quien convence es usted.</p>
<ol class="pasos"><li><strong>Introducción:</strong> presenta el tema con un dato o una situación, y termina con su afirmación.</li>
<li><strong>Desarrollo (párrafos 2 y 3):</strong> un párrafo por razón. Cada razón, con su evidencia y una explicación de por qué la apoya.</li>
<li><strong>Contrargumento:</strong> la mejor objeción de quien piensa distinto, presentada con justicia, y su refutación.</li>
<li><strong>Conclusión:</strong> recoge las razones, reafirma la postura y, si conviene, propone qué hacer.</li></ol>
{P("Esquema 1", "¿En qué párrafo del ensayo va la mejor objeción de quien piensa distinto?", ["En la introducción", "En el párrafo del contrargumento", "En la conclusión"], 1,
   {0: "La introducción termina con su afirmación.", 2: "La conclusión recoge las razones."}, "El <strong>contrargumento</strong>, con su refutación.")}"""

    s2 = f"""<p>La <strong>afirmación</strong> (o tesis) es la postura que defiende todo el ensayo. Una buena afirmación cumple cuatro condiciones:</p>
{C.tabla("Condiciones de una afirmación precisa con ejemplos débiles y mejorados", ["Condición", "Débil", "Precisa"],
         [["Es <strong>discutible</strong>: alguien razonable podría opinar lo contrario.", "Las bibliotecas prestan libros.", "Las bibliotecas públicas deberían eliminar las multas por devolución tardía."],
          ["Es <strong>concreta</strong>: dice qué, quién y, si hace falta, cuándo.", "Hay que mejorar las bibliotecas.", "Las bibliotecas públicas de Illinois deberían dejar de cobrar multas este año."],
          ["Se puede <strong>defender con evidencia</strong>, no solo con gustos.", "Las bibliotecas son aburridas.", "Las multas alejan de la biblioteca a las familias de menos ingresos."],
          ["<strong>Anuncia las razones</strong> (en el Nivel 4, es lo recomendable).", "Las multas deberían eliminarse.", "Las multas deberían eliminarse, porque alejan a quienes más necesitan la biblioteca y no consiguen que los libros vuelvan."]])}
{P("Afirmación 1", "¿Qué afirmación <strong>no es discutible</strong>?", ["Chicago debería ampliar sus ciclovías protegidas", "Chicago está a orillas del lago Míchigan", "Chicago debería bajar el precio del transporte"], 1,
   {0: "Alguien razonable podría opinar lo contrario.", 2: "Alguien razonable podría opinar lo contrario."}, "Es un <strong>hecho</strong> geográfico.")}"""

    mod = "".join(f'<p><span class="num-p" aria-hidden="true">{i}</span>{p}</p>' for i, p in enumerate(ENS, 1))
    plano = "Una biblioteca sin multas es una biblioteca para todos. " + " ".join(re.sub("<[^>]+>", "", p).replace("&nbsp;", " ") for p in ENS)
    s3 = f"""<p>Lea el ensayo y busque la afirmación, las dos razones, el contrargumento, la refutación y las transiciones. Después pulse <strong>Mostrar las partes</strong>.</p>
<p>{LE.escuchar(plano, "Escuchar el ensayo")} <button type="button" class="btn-sec" id="btn-71" aria-pressed="false">Mostrar las partes</button></p>
<div class="articulo lectura-sub" id="ens-71"><p><strong>Una biblioteca sin multas es una biblioteca para todos</strong></p>{mod}</div>
<p class="leyenda-partes" id="ley-71"><span class="ley-s">Afirmación (continuo)</span><span class="ley-v">Razones y evidencia (puntos)</span><span class="ley-a">Contrargumento (rayas)</span><span class="ley-d">Refutación (doble)</span><span class="tr-box">Transiciones (recuadro)</span></p>
<p class="fuente">{FUENTES}</p>
<script>(function(){{var b=document.getElementById("btn-71"),t=document.getElementById("ens-71"),l=document.getElementById("ley-71");b.addEventListener("click",function(){{var on=t.classList.toggle("sub-on");l.classList.toggle("ver",on);b.setAttribute("aria-pressed",on?"true":"false");b.textContent=on?"Ocultar las marcas":"Mostrar las partes";}});}})();</script>
{P("Ensayo 1", "¿Qué evidencia sostiene la razón 2, que las multas no logran su propósito?", ["Que una familia con ingresos estables paga la multa", "Que la devolución de materiales aumentó un 240&nbsp;% sin multas", "Que una biblioteca existe para prestar"], 1,
   {0: "Eso apoya la razón 1.", 2: "Eso es parte de la refutación."}, "Un dato con su fuente: la comisionada Andrea Telli.")}"""

    s4 = f"""<p>Un ensayo que ignora a quien piensa distinto parece débil o poco honrado. Para anticiparlo, pregúntese: ¿qué me diría la persona más razonable que no está de acuerdo conmigo? Preséntelo con justicia (sin hacer un «hombre de paja», Lección 5.1) y después respóndalo de una de estas tres maneras:</p>
{C.tabla("Tres maneras de refutar un contrargumento con ejemplos", ["Estrategia", "Qué hace", "Ejemplo"],
         [["Mostrar evidencia contraria", "Los datos dicen otra cosa.", "«Se teme que no devuelvan los libros; sin embargo, las devoluciones aumentaron un 240&nbsp;%»."],
          ["Mostrar que pesa menos", "La objeción es cierta, pero menos importante que sus razones.", "«Es verdad que se pierde lo recaudado, pero la función de la biblioteca es prestar, no recaudar»."],
          ["Conceder y proponer", "Acepta parte de la objeción y ofrece una solución.", "«Es razonable cobrar un libro que nunca se devuelve; por eso propongo eliminar las multas por retraso, no por pérdida»."]])}
<div class="texto-breve"><p>Es cierto que <strong>[contrargumento justo]</strong>. Sin embargo, <strong>[refutación con evidencia o razonamiento]</strong>. Por eso, <strong>[vuelta a su afirmación]</strong>.</p></div>
{C.caja("tip", "Si tiene con quién practicar: «Anticipe la objeción»", "<p>Una persona dice una afirmación; la otra le responde con el mejor contrargumento que se le ocurra. La primera tiene un minuto para refutarlo con la fórmula.</p>")}
{P("Refutación 1", "Contrargumento: «Abrir los domingos cuesta dinero». ¿Qué refutación es válida?", ["Es falso: abrir una biblioteca no cuesta nada", "Eso solo lo dicen los que nunca leen", "Es cierto, pero podría abrirse cinco horas con voluntarios"], 2,
   {0: "Niega un hecho evidente.", 1: "Ataca a la persona."}, "<strong>Concede y propone</strong>.")}"""

    s5 = f"""<p>Convence más quien suena justo. Revise su ensayo con estas dos listas:</p>
{C.tabla("Rasgos que conviene evitar y rasgos que conviene preferir en un ensayo argumentativo", ["Evite", "Prefiera"],
         [["«Yo creo que…», «en mi opinión…» en cada párrafo", "La afirmación directa: «Las multas deberían eliminarse»."],
          ["Insultos y palabras cargadas: «una medida absurda», «los que defienden las multas no piensan»", "Palabras neutras y precisas (Lección 2.3)."],
          ["Exageraciones: «todos», «nunca», «una catástrofe»", "Cifras y matices: «muchas familias», «aumentó un 240&nbsp;%»."],
          ["Falacias: generalizar de un caso, atacar a la persona, falso dilema", "Razones con evidencia suficiente que se siguen de verdad (Lección 5.1)."],
          ["Solo emoción", "Lógica y credibilidad, con la emoción justa (Lección 4.3)."]])}
<h3>Transiciones para argumentar</h3>
{C.tabla("Transiciones útiles en el ensayo argumentativo según su función", ["Para…", "Transiciones"],
         [["Ordenar las razones", "<em>en primer lugar, además, por otra parte, por último</em>"], ["Presentar el contrargumento", "<em>es cierto que, algunos sostienen que, se podría objetar que</em>"],
          ["Refutar", "<em>sin embargo, no obstante, aun así, pero</em>"], ["Explicar la evidencia", "<em>es decir, esto muestra que, lo cual indica que</em>"],
          ["Concluir", "<em>en resumen, por eso, en conclusión, por todo lo anterior</em>"]])}
{P("Tono 1", "«Las multas son una idea absurda de burócratas sin corazón». ¿Qué problema tiene?", ["Palabras cargadas que juzgan sin demostrar", "Es un dato con su fuente", "Es un razonamiento válido"], 0,
   {1: "No hay dato ni fuente.", 2: "No razona: insulta."}, "Mejor: palabras <strong>neutras</strong> y precisas.")}"""

    s6 = f"""<p>Elija un tema (o proponga uno suyo) y escriba un ensayo de 4 o 5 párrafos con el esquema de la sección 1:</p>
<ul><li>¿Debería ser gratuito el transporte público para los estudiantes de educación para adultos?</li><li>¿Deberían las empresas permitir trabajar desde casa al menos un día por semana?</li>
<li>¿Debería enseñarse educación financiera como materia obligatoria en la escuela secundaria?</li><li>¿Deberían las bibliotecas abrir los domingos? (puede usar la carta de la Lección 4.3)</li></ul>
<p>Si no tiene datos reales, use ejemplos concretos y razonamientos válidos; <strong>no invente cifras</strong>. Antes de escribir, dedique unos minutos a planificar: afirmación, dos razones con su evidencia y el contrargumento más fuerte. El GED le da 45 minutos para su respuesta extendida: cuando se sienta listo, practique con ese tiempo.</p>
{taller("4-7-1", "Mi ensayo argumentativo", "Párrafo 1: situación + afirmación con dos razones. Párrafo 2: En primer lugar,… Párrafo 3: Además,… Párrafo 4: Es cierto que…; sin embargo,… Párrafo 5: En resumen,…", 15, 350,
        ["en primer lugar", "además", "es cierto que", "sin embargo", "en resumen"],
        ["Mi afirmación es discutible, concreta y anuncia las razones.", "Cada razón tiene evidencia y explicación.", "Presento con justicia la mejor objeción y la refuto.", "Mi tono es objetivo, sin falacias ni exageraciones.", "Uso transiciones variadas entre párrafos."])}
<h3>Rúbrica: así se evaluará su ensayo</h3>
{C.tabla("Rúbrica del ensayo argumentativo: cinco criterios en cuatro niveles", ["Criterio", "4 · Excelente", "3 · Bien", "2 · En camino", "1 · Inicial"],
         [["Afirmación precisa", "Discutible, concreta y anuncia las razones", "Discutible y concreta", "Vaga o casi un hecho", "Sin afirmación clara"],
          ["Desarrollo con razones válidas", "Dos razones con evidencia suficiente y explicada", "Dos razones, una con poca evidencia", "Razones sin evidencia", "Opiniones sueltas"],
          ["Contrargumento abordado y refutado", "Objeción justa y refutación convincente", "Objeción y refutación débil", "Menciona la objeción sin responderla", "Ignora la objeción"],
          ["Tono objetivo", "Neutro, preciso, sin falacias ni exageraciones", "Alguna palabra cargada", "Varias exageraciones o una falacia", "Tono agresivo o solo emocional"],
          ["Organización con transiciones", "Párrafos claros y transiciones variadas", "Párrafos claros, transiciones repetidas", "Ideas mezcladas entre párrafos", "Sin párrafos ni transiciones"]])}
<p><strong>Total:</strong> 20 puntos.</p>"""

    secciones = [("s1", "El esquema del ensayo argumentativo", s1), ("s2", "Una afirmación precisa", s2), ("s3", "Ensayo modelo: una biblioteca sin multas", s3),
                 ("s4", "Anticipar y refutar el contrargumento", s4), ("s5", "Razonamiento válido y tono objetivo", s5), ("s6", "Taller: escriba su ensayo", s6)]
    tarea = [("Su ensayo.", "Termínelo y revíselo con la lista y la rúbrica. Escúchelo con el botón de voz para notar las repeticiones."),
             ("El mejor contrargumento.", "Pida a alguien de su familia o de su trabajo que le diga por qué no está de acuerdo con su afirmación. Si su objeción es mejor que la que escribió, cámbiela."),
             ("Con tiempo.", "Otro día, escriba un ensayo sobre otro tema de la lista en 45 minutos, como en el GED.")]
    quiz = [
        ("¿Dónde va la afirmación en el ensayo?", ["Al final de la introducción", "En la conclusión solamente", "En el párrafo del contrargumento"], 0, {1: "La conclusión la reafirma.", 2: "No."}, "Al final de la <strong>introducción</strong>."),
        ("¿Qué condición NO cumple «Hay que mejorar las bibliotecas»?", ["Ser concreta", "Ser una oración", "Hablar de bibliotecas"], 0, {1: "Sí lo es.", 2: "Sí habla."}, "No dice qué, quién ni cuándo."),
        ("¿Qué afirmación anuncia sus razones?", ["Las multas deberían eliminarse, porque alejan a los usuarios y no recuperan los libros", "Las multas deberían eliminarse", "Las multas existen desde hace décadas"], 0, {1: "No anuncia razones.", 2: "Es un hecho."}, "Incluye el <strong>porque</strong>."),
        ("¿Cuántas razones tiene el ensayo modelo?", ["Dos", "Una", "Cinco"], 0, {1: "No.", 2: "Tiene cinco párrafos, no cinco razones."}, "Una por párrafo de desarrollo."),
        ("Según la comisionada Andrea Telli, ¿cuánto aumentó la devolución de materiales tras eliminar las multas?", ["Un 240&nbsp;%", "Un 24&nbsp;%", "Un 2&nbsp;%"], 0, {1: "No.", 2: "No."}, "En las tres semanas siguientes."),
        ("¿Qué hace un buen contrargumento?", ["Presenta con justicia la mejor objeción", "Presenta la objeción más débil", "Repite la afirmación con otras palabras"], 0, {1: "Eso sería un hombre de paja.", 2: "No."}, "Así la refutación vale."),
        ("«Es razonable cobrar un libro que nunca se devuelve; por eso propongo eliminar solo las multas por retraso». ¿Qué estrategia usa?", ["Conceder y proponer", "Mostrar evidencia contraria", "Atacar a la persona"], 0, {1: "No da datos.", 2: "No."}, "Acepta parte y <strong>propone</strong>."),
        ("«O eliminamos las multas, o las bibliotecas desaparecerán». ¿Qué falacia es?", ["Falso dilema", "Generalización apresurada", "Ataque a la persona"], 0, {1: "No.", 2: "No."}, "Hay más opciones."),
        ("¿Qué transición sirve para refutar?", ["sin embargo", "en primer lugar", "en resumen"], 0, {1: "Ordena razones.", 2: "Concluye."}, "<strong>Sin embargo</strong>."),
        ("«Nadie en todo el país va a la biblioteca por culpa de las multas». ¿Qué problema tiene?", ["Exagera", "Es un dato con fuente", "Tiene tono objetivo"], 0, {1: "No hay fuente.", 2: "No."}, "«Nadie en todo el país»."),
        ("¿Qué hace la conclusión?", ["Recoge las razones y reafirma la postura", "Presenta una razón nueva", "Presenta la objeción"], 0, {1: "No se añaden razones al final.", 2: "Eso va antes."}, "Recoge y <strong>reafirma</strong>."),
        ("Si no tiene datos reales para su ensayo, ¿qué debe hacer?", ["Usar ejemplos concretos y razonamientos válidos", "Inventar cifras que suenen bien", "No escribir el ensayo"], 0, {1: "Nunca invente cifras.", 2: "No."}, "Sin cifras inventadas."),
    ]
    filas = [
        ("Afirmación", "Escribo una afirmación discutible, concreta y con razones.", "Discutible, pero vaga.", "Escribo un hecho o un gusto (<a href=\"#s2\">repase la sección 2</a>)."),
        ("Contrargumento", "Presento la mejor objeción y la refuto.", "La menciono sin refutarla bien.", "La ignoro (<a href=\"#s4\">repase la sección 4</a>)."),
        ("Tono y organización", "Tono objetivo y transiciones variadas.", "Alguna palabra cargada o transiciones repetidas.", "Exagero o mezclo las ideas (<a href=\"#s5\">repase la sección 5</a>)."),
    ]
    cierre = "<p>Ya escribe un ensayo argumentativo completo. En la próxima lección escribirá un <strong>texto explicativo complejo</strong>, con análisis.</p>"
    glosario = [("Afirmación (tesis)", "Postura que defiende todo el ensayo."), ("Contrargumento", "La mejor objeción de quien piensa distinto."),
                ("Refutación", "Respuesta al contrargumento con evidencia o razonamiento."), ("Transición", "Palabra o expresión que une las ideas y muestra su relación."),
                ("Tono objetivo", "Neutro y preciso, sin insultos ni exageraciones.")]
    conexion = ("<p>En la Lección 7.1 del Nivel 3 escribió un texto argumentado de un párrafo. Hoy escribe un ensayo de cuatro o cinco párrafos con todo lo que aprendió en los Temas 4 y 5.</p>"
                "<p><strong>Lo que necesita:</strong> unos 45 minutos para el taller y un tema que le interese.</p>")
    estd = LE.estandares(["W.1"], base=["R.8.2", "L.1.1"])
    return C.pagina_leccion(N, LE.titulo(N), "Ahora quien convence es usted.", ["Escritura", "Argumentación"],
                            ["<strong>Organizar</strong> un ensayo argumentativo de cuatro o cinco párrafos.", "<strong>Formular</strong> una afirmación discutible, concreta y con razones.",
                             "<strong>Anticipar</strong> y refutar el mejor contrargumento.", "<strong>Mantener</strong> un tono objetivo y un razonamiento válido."],
                            estd, conexion, secciones, tarea, quiz, filas, cierre, ("7-2", LE.titulo("7-2")), glosario, P)


AFS = [("Tema: el transporte público.", ["El tren debería ser gratis para los estudiantes adultos, porque aumenta la asistencia", "El transporte público es un tema del que se habla mucho en la ciudad", "El tren de Chicago tiene varias líneas que llegan a muchos barrios"], "Discutible, concreta y con razones."),
       ("Tema: el trabajo desde casa.", ["Las empresas deberían permitir trabajar desde casa un día por semana", "El trabajo desde casa es más bonito que ir cada día a la oficina", "Muchas personas trabajan hoy desde su casa en todo el mundo"], "La segunda es un gusto; la tercera, un hecho."),
       ("Tema: la educación financiera.", ["La educación financiera debería ser obligatoria, porque evita deudas", "La educación financiera es algo que tiene que ver con el dinero", "A mí me gustan mucho las matemáticas y también el dinero"], "Las otras no toman postura."),
       ("Tema: las bibliotecas.", ["Las bibliotecas del condado deberían abrir los domingos de 12 a 5", "Las bibliotecas deberían mejorar de alguna manera en el futuro", "Las bibliotecas son lugares donde hay libros y computadoras"], "Concreta: qué, quién, cuándo."),
       ("Tema: la comida en las escuelas.", ["Las escuelas deberían ofrecer desayuno gratis, porque mejora la atención", "La comida de las escuelas es un asunto que preocupa a las familias", "El desayuno es la primera comida del día para mucha gente"], "Postura y razón."),
       ("Tema: los parques.", ["La ciudad debería poner más luces en los parques para que sean seguros", "Los parques de la ciudad son muy verdes y bonitos en primavera", "Hay parques grandes y pequeños en todos los barrios"], "Defendible con evidencia."),
       ("¿Qué afirmación es <strong>demasiado vaga</strong>?", ["Hay que hacer algo con la salud de la gente", "Las clínicas del condado deberían abrir los sábados", "El seguro debería cubrir las vacunas para adultos"], "No dice qué ni quién."),
       ("¿Qué afirmación <strong>no es discutible</strong>?", ["Chicago está a orillas del lago Míchigan", "Chicago debería ampliar sus ciclovías protegidas", "Chicago debería bajar el precio del transporte"], "Es un hecho geográfico.")]
REF = [("«Sin multas, la gente no devolverá los libros».", "¿Qué refutación es válida?", ["Sin embargo, en Chicago las devoluciones aumentaron un 240&nbsp;% sin multas", "Sin embargo, quienes dicen eso no conocen bien las bibliotecas", "Sin embargo, los libros no son tan importantes como parecen"], "Evidencia contraria."),
       ("«Trabajar desde casa reduce la comunicación del equipo».", "¿Qué refutación es válida?", ["Es cierto, pero un día a la semana limita el problema y ahorra horas de viaje", "Quien piensa eso es un jefe que quiere controlar a todo el mundo siempre", "O trabajamos siempre en casa, o la empresa no tiene ningún futuro"], "Muestra que pesa menos. La segunda ataca a la persona; la tercera es un falso dilema."),
       ("«El desayuno escolar gratis es caro para la ciudad».", "¿Qué refutación es válida?", ["Es cierto, pero los estudiantes que desayunan rinden más", "Eso es mentira: el desayuno no le cuesta nada a la ciudad", "A quien le preocupa el dinero no le importan los niños"], "Acepta el dato y lo pone en la balanza."),
       ("«La educación financiera es responsabilidad de las familias».", "¿Qué refutación es válida?", ["Es razonable, pero muchas familias no recibieron esa formación", "Las familias no saben nada de nada sobre el dinero", "Si se deja a las familias, todos los jóvenes se arruinarán"], "Concede y razona. La tercera es una pendiente resbaladiza."),
       ("Afirmación: «La ciudad debería ampliar las ciclovías». Contrargumento: «Quitan espacio a los carros».", "¿Qué respuesta es un hombre de paja?", ["O sea que quieres que todos vayan en carro y contaminen", "Es cierto que quitan un carril, pero reducen los accidentes", "Es verdad; por eso propongo empezar por las calles anchas"], "Deforma la postura del otro."),
       ("Un estudiante escribe su contrargumento.", "¿Qué hace un buen contrargumento?", ["Presenta con justicia la mejor objeción de quien piensa distinto", "Presenta la objeción más débil para vencerla con facilidad", "Repite la afirmación con otras palabras para insistir en ella"], "Así la refutación tiene valor."),
       ("«Las luces en los parques gastan mucha electricidad».", "¿Qué refutación es válida?", ["Es cierto, pero las luces LED gastan poco y pueden apagarse de madrugada", "Eso no importa porque la electricidad es gratis para la ciudad", "Quien dice eso quiere que los parques sean peligrosos de noche"], "Concede y propone."),
       ("«Abrir los domingos cuesta dinero».", "¿Qué refutación es válida?", ["Es cierto, pero podría abrirse cinco horas, con voluntarios", "Es falso: abrir una biblioteca no cuesta absolutamente nada", "Eso solo lo dicen los que nunca leen un libro en su vida"], "Concede y propone.")]
VA = [("Las multas alejan de la biblioteca a muchas familias de bajos ingresos.", ["Tono objetivo", "Palabras cargadas", "Exageración"], "Preciso y neutro."),
      ("Las multas son una idea absurda de burócratas sin corazón.", ["Palabras cargadas", "Tono objetivo", "Razonamiento válido"], "Juzga sin demostrar."),
      ("Nadie en todo el país va a la biblioteca por culpa de las multas.", ["Exageración", "Tono objetivo", "Dato con fuente"], "«Nadie en todo el país»."),
      ("Mi vecino dejó de ir a la biblioteca, así que todos dejaron de ir.", ["Generalización apresurada", "Razonamiento válido", "Tono objetivo"], "De un caso a todos."),
      ("O eliminamos las multas, o las bibliotecas desaparecerán.", ["Falso dilema", "Razonamiento válido", "Dato con fuente"], "Hay más opciones."),
      ("Según la comisionada de las bibliotecas, las devoluciones aumentaron un 240&nbsp;%.", ["Dato con fuente", "Exageración", "Palabras cargadas"], "Cifra atribuida."),
      ("El concejal está en contra, pero él ni siquiera tiene carné de biblioteca.", ["Ataque a la persona", "Tono objetivo", "Dato con fuente"], "Critica a la persona, no su argumento."),
      ("Si dejamos que abran los domingos, pronto querrán abrir toda la noche y la ciudad se arruinará.", ["Pendiente resbaladiza", "Tono objetivo", "Dato con fuente"], "Cadena de desastres sin prueba."),
      ("Abrir los domingos permitiría usar la biblioteca a quienes trabajan de lunes a sábado.", ["Razonamiento válido", "Exageración", "Ataque a la persona"], "La consecuencia se sigue."),
      ("Yo creo que, en mi opinión personal, a mí me parece que deberían abrir.", ["Tono poco firme y repetitivo", "Dato con fuente", "Razonamiento válido"], "Mejor: «Las bibliotecas deberían abrir…».")]


def tb(t, q): return f'<div class="texto-breve"><p>{t}</p></div><p><strong>{q}</strong></p>'


def practica():
    m1 = [it(tb(t, "¿Qué afirmación es la más precisa?") if t.startswith("Tema") else f"<p><strong>{t}</strong></p>", o, e, "Discutible, concreta, defendible con evidencia y, si es posible, con sus razones.") for t, o, e in AFS]
    m2 = [it(tb(t if t.startswith("«") is False else "Contrargumento: " + t, q), o, e, "Una refutación válida usa evidencia, muestra que la objeción pesa menos o concede y propone; nunca ataca a la persona.") for t, q, o, e in REF]
    m3 = [it(tb(f"«{t[:-1]}».", "¿Qué rasgo tiene esta frase?"), o, e, "¿Es neutra y precisa? ¿Exagera, insulta o comete una falacia?") for t, o, e in VA]
    mods = [("afirmacion", "La afirmación precisa", C.om("m1", "Elija la afirmación más precisa.")),
            ("refutacion", "La refutación válida", C.om("m2", "Elija la mejor respuesta al contrargumento.") + '<p class="fuente">Argumentos de ejemplo, creados para practicar.</p>'),
            ("tono", "Razonamiento válido y tono objetivo", C.om("m3", "Diga qué rasgo tiene la frase."))]
    js = C.js_datos("M1", m1) + C.js_datos("M2", m2) + C.js_datos("M3", m3) + 'creaBanco("m1", M1);\ncreaBanco("m2", M2);\ncreaBanco("m3", M3);\n'
    return C.pagina_practica(N, LE.titulo(N), "Tres actividades · los ejercicios cambian cada vez · dos intentos en cada uno", mods, js)


if __name__ == "__main__":
    LE.construye(N, leccion, practica, horas="Unas 4 a 5 horas")
