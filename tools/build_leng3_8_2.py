# -*- coding: utf-8 -*-
"""LearnGED · Artes del lenguaje (español) · Nivel 3 · Lección 8.2 · Discusiones colegiadas y comprensión auditiva.
Fuente: clases_leng3/clase_8-2.html (GEDparaHispanos) y gramatica/n3-l8-2.html, adaptadas al marco de LearnGED.
Datos reales: población de la ciudad de Chicago en cada censo, 1900–2020 (Oficina del Censo de los EE. UU.): 1 698 575; 2 185 283; 2 701 705;
3 376 438; 3 396 808; 3 620 962; 3 550 404; 3 366 957; 3 005 072; 2 783 726; 2 896 016; 2 695 598; 2 746 388. Consultado en noviembre de 2026.
La discusión modelo es inventada; los datos que citan los participantes son los de la Lección 7.1.
Uso: python3 tools/build_leng3_8_2.py
"""
import os, sys, html as H
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_es as LE
from leng_es import C
import graf3 as G
from build_leng2_8_2 import audio
from build_leng3_6_1 import it, tabla_mini

LE.nivel(3)
N = "8-2"
ANIOS = [str(a) for a in range(1900, 2021, 10)]
POB = [1.70, 2.19, 2.70, 3.38, 3.40, 3.62, 3.55, 3.37, 3.01, 2.78, 2.90, 2.70, 2.75]
MESA = [("Rosa", "moderadora", "Buenas noches. Acordamos un minuto por intervención y pedir la palabra con la mano. El tema es si las secundarias deberían empezar más tarde. Luis, empiezas tú."),
        ("Luis", "", "Gracias. Yo creo que sí. Según los CDC, en 2015 casi tres de cada cuatro estudiantes de secundaria dormían menos de ocho horas. Mi hijo sale de casa a las seis y media y llega dormido a clase."),
        ("Rosa", "moderadora", "Gracias, Luis. Carmen, levantaste la mano."),
        ("Carmen", "", "Si entiendo bien, Luis dice que los jóvenes no duermen lo suficiente y que empezar más tarde lo resolvería. Estoy de acuerdo con el problema, pero no con la solución. Yo entro a trabajar a las siete; si mi hija entra más tarde, no tengo quién la lleve."),
        ("Pedro", "", "¡Pero eso no tiene nada que ver! Lo importante es…"),
        ("Rosa", "moderadora", "Pedro, perdona: Carmen todavía estaba hablando. Te anoto para el siguiente turno. Carmen, ¿terminaste?"),
        ("Carmen", "", "Sí. Solo quería decir que el horario de los padres también cuenta."),
        ("Rosa", "moderadora", "Pedro, ahora sí."),
        ("Pedro", "", "Disculpa, Carmen. Lo que dices es que el cambio complica el transporte de las familias, ¿verdad? Es un punto válido. Pero en California, desde 2022, una ley prohíbe que las secundarias empiecen antes de las ocho y media, y los distritos tuvieron que organizarse. ¿No podríamos pedir más autobuses?"),
        ("Ana", "", "Yo tengo una pregunta para Pedro: ¿sabes cuánto les costó a esos distritos? Porque sin ese dato no sabemos si aquí es posible."),
        ("Pedro", "", "No lo sé. Es una buena pregunta; lo puedo buscar para la próxima reunión."),
        ("Rosa", "moderadora y relatora", "Se acaba el tiempo. Resumo: todos estamos de acuerdo en que los jóvenes duermen poco. Luis y Pedro proponen empezar más tarde; Carmen y Ana señalan el problema del transporte y del costo. Queda pendiente averiguar cuánto costó el cambio en California. Gracias a todos.")]
PRES = ("Buenas tardes. Hoy les voy a mostrar cómo ha cambiado la población de Chicago en los últimos ciento veinte años. Miren la gráfica. En 1900, la ciudad tenía casi un millón setecientos mil habitantes. "
        "Durante la primera mitad del siglo creció sin parar, hasta llegar a su punto más alto en 1950: tres millones seiscientos mil habitantes. A partir de ahí la línea baja. "
        "En 1990 la ciudad había perdido más de ochocientos mil habitantes; según los historiadores, muchas familias se mudaron a los suburbios. "
        "En 2000 hubo una pequeña recuperación, y desde entonces la población se ha mantenido alrededor de dos millones setecientos mil. Es decir, hoy Chicago tiene más o menos la misma población que en 1920. "
        "En resumen, la ciudad creció muy rápido hasta 1950, perdió una parte importante de su población en las décadas siguientes y en los últimos treinta años se ha mantenido estable. Gracias.")
F_CENSO = "Fuente: Oficina del Censo de los Estados Unidos, censos de 1900 a 2020. Cifras redondeadas a una centésima de millón. Consultado en noviembre de 2026."


def g_chicago(tabla=True, fuente=F_CENSO):
    return G.lineas("Población de la ciudad de Chicago según el censo, 1900–2020 (en millones)", ANIOS, [("Población", POB)], 1, 4, 0.5, "Millones de habitantes",
                    ejeX="Año del censo", dec=2, nc="Censo", unidad="millones", fuente=fuente, tabla=tabla, valores=False)


def leccion():
    P = C.Practicas()
    s1 = f"""<p>Una reunión de padres, una junta de vecinos, una entrevista de trabajo en grupo, una clase por Zoom: en todas se discute, y en todas se nota quién llegó preparado y quién escucha de verdad. En el Nivel 2 aprendió las normas básicas de una conversación. Ahora va a participar en una <strong>discusión colegiada</strong>: una conversación seria entre iguales, con un tema preparado, reglas acordadas y el compromiso de escuchar y responder a lo que dicen los demás.</p>
<p>En una discusión colegiada nadie improvisa: todos leyeron lo mismo y traen algo que aportar. Antes de la discusión, llene una <strong>hoja de preparación</strong>:</p>
<div class="texto-breve"><p><strong>El tema:</strong> ¿Deberían las secundarias empezar más tarde?</p>
<p><strong>Mi posición:</strong> Sí / No / Depende, porque ______.</p>
<p><strong>Mi evidencia 1:</strong> ______ (fuente: ______).</p>
<p><strong>Mi evidencia 2:</strong> ______ (fuente: ______).</p>
<p><strong>Una objeción que me pueden hacer:</strong> ______.</p>
<p><strong>Una pregunta para el grupo:</strong> ¿______?</p></div>
{P("Preparado 1", "¿Quién llega mejor preparado a la discusión?", ["Jorge: piensa decir lo que se le ocurra en el momento de hablar", "Marta: trae su posición, dos datos con su fuente y una pregunta", "Lidia: leyó el título del artículo en el autobús, camino a la mesa"], 1,
   {0: "Improvisar no es prepararse.", 2: "El título no basta."}, "Posición, evidencia y una pregunta: la <strong>hoja de preparación</strong> completa.")}
{P("Preparado 2", "¿Para qué sirve anotar una <strong>objeción</strong> que le pueden hacer?", ["Para cambiar de posición en cuanto alguien empiece a hablar", "Para decirla usted primero y así ganar la discusión", "Para tener pensada una respuesta antes de la discusión"], 2,
   {0: "No se trata de cambiar de posición.", 1: "No se trata de ganar."}, "Así no lo toma por sorpresa y responde con calma.")}"""

    s2 = f"""<p>Las normas no las impone nadie desde fuera: el grupo las <strong>acuerda</strong> antes de empezar. Estas son las más comunes:</p>
{C.tabla("Normas de una discusión colegiada y cómo se ven en la práctica", ["Norma", "Cómo se ve"],
         [["Pedir la palabra y respetar el turno", "Levantar la mano (o el botón de Zoom); no interrumpir."], ["Hablar del tema, con evidencia", "«Según…», «En el texto dice…»."],
          ["Responder a lo que dijo el anterior", "Parafrasear antes de añadir o discrepar."], ["Discrepar de las ideas, no de las personas", "«No estoy de acuerdo con ese punto, porque…», nunca «Eso es una tontería»."],
          ["Cuidar el tiempo", "Intervenciones de un minuto como máximo para que todos hablen."]])}
<p>Y estos son los <strong>papeles</strong> que se reparten:</p>
{C.tabla("Papeles de una discusión colegiada", ["Papel", "Qué hace"],
         [["Moderador", "Da la palabra y mantiene el tema."], ["Cronometrista", "Cuida el tiempo."], ["Relator", "Toma notas y resume al final."]])}"""

    tr = "".join(f'<p><strong>{n}</strong>{f" <span class=\"rol\">{r}</span>" if r else ""}<br>{t}</p>' for n, r, t in MESA)
    texto_mesa = " ".join(f"{n}: {t}" for n, r, t in MESA)
    s3 = f"""<p>Cuatro vecinos discuten el tema de la Lección 7.1. Escuche la discusión en <strong>dos pasadas</strong>: la primera para entender las posiciones, la segunda para fijarse en cómo hablan. La voz lee también el nombre de quien habla.</p>
{audio("Mesa de discusión: «¿Deberían las secundarias empezar más tarde?»", texto_mesa, f'<div class="texto-lectura dialogo">{tr}</div>', "Discusión inventada para la lección; los datos que citan los participantes son reales (Lección 7.1).")}
{P("Mesa 1", "¿Qué norma rompe Pedro?", ["Habla de un tema que no es el de la mesa", "Interrumpe a Carmen mientras habla", "Usa un dato que no tiene ninguna fuente"], 1,
   {0: "Habla del tema.", 2: "Su dato de California es real."}, "«¡Pero eso no tiene nada que ver!» mientras Carmen hablaba.")}
{P("Mesa 2", "¿Cómo arregla Pedro su error?", ["Repite su idea más fuerte para que todos lo oigan", "Se queda callado el resto de la discusión", "Se disculpa y parafrasea a Carmen antes de responder"], 2,
   {0: "No: baja el tono.", 1: "No: participa después."}, "«Disculpa, Carmen. Lo que dices es que…».")}
{P("Mesa 3", "¿Qué hace Carmen antes de discrepar con Luis?", ["Parafrasea lo que dijo Luis", "Le pide a Luis la fuente de su dato", "Cambia de tema para no discutir"], 0,
   {1: "No pide la fuente.", 2: "No cambia de tema."}, "«Si entiendo bien, Luis dice que…».")}
{P("Mesa 4", "¿Qué hace Ana con su intervención?", ["Ataca a Pedro porque no está de acuerdo", "Pide un dato que falta para poder decidir", "Resume todo lo que se dijo en la mesa"], 1,
   {0: "Pregunta con respeto.", 2: "Eso lo hace Rosa."}, "Pregunta por el <strong>costo</strong>: una pregunta que hace avanzar la discusión.")}"""

    s4 = f"""<p>En la Lección 8.1 parafraseó textos escritos. En una discusión se parafrasea <strong>de oído</strong>, y sirve para dos cosas: demostrar que escuchó y comprobar que entendió bien antes de responder.</p>
{C.tabla("Frases para parafrasear y resumir en una discusión", ["Para…", "Frases"],
         [["Parafrasear", "Si entiendo bien, lo que dices es que… · O sea, que según tú… · Lo que propones es…, ¿verdad?"],
          ["Pedir que aclaren", "¿Podrías dar un ejemplo? · ¿De dónde sale ese dato?"],
          ["Resumir", "Resumo: … · Hasta ahora se han dicho dos ideas… · En lo que todos coincidimos es…"]])}
{C.caja("tip", "Una buena paráfrasis oral", "<p>Es <strong>más corta</strong> que lo que se dijo, conserva la idea principal y <strong>no añade su opinión</strong>. Fíjese en Carmen: primero repite la idea de Luis con sus palabras, y después dice que no está de acuerdo.</p>")}
{P("Paráfrasis 1", "Ana dice: <em>«Sin saber cuánto costó en California, no podemos saber si aquí es posible»</em>. ¿Cuál es la mejor paráfrasis?", ["O sea, que estás en contra de cambiar el horario de las escuelas.", "Lo que planteas es que nos falta el dato del costo para poder decidir.", "Lo que dices es que en California el cambio costó demasiado dinero."], 1,
   {0: "Ana no dijo que estuviera en contra.", 2: "Ana no dijo que costara mucho."}, "Ana dijo que <strong>falta el dato</strong>.")}"""

    s5 = f"""<p>Muchas presentaciones combinan lo que se oye con lo que se ve: una gráfica, una tabla, una foto. Escuche la presentación <strong>mirando la gráfica</strong>. Antes, lea las preguntas de abajo.</p>
{g_chicago()}
{audio("Presentación: «Chicago en 120 años»", PRES, f'<div class="texto-lectura"><p>{PRES}</p></div>', "Presentación escrita para la lección con datos reales del censo.")}
{C.caja("tip", "Para resumir información visual o numérica", "<p>Diga (1) <strong>qué se mide</strong>, (2) la <strong>tendencia general</strong>, (3) el <strong>punto más alto o más bajo</strong> y (4) <strong>qué significa</strong>. Nada de leer todos los números.</p>")}
{P("Presentación 1", "¿En qué año tuvo Chicago su mayor población?", ["En 2020", "En 1950", "En 1900"], 1,
   {0: "En 2020 tenía 2.75 millones.", 2: "En 1900 tenía 1.70 millones."}, "El punto más alto de la línea: <strong>3.62 millones</strong>.")}
{P("Presentación 2", "¿Qué dato de la presentación viene de los historiadores y <strong>no</strong> de la gráfica?", ["Que en 1950 vivían 3.6 millones de personas", "Que en 2000 hubo una pequeña recuperación", "Que muchas familias se mudaron a los suburbios"], 2,
   {0: "Se ve en la gráfica.", 1: "Se ve en la gráfica."}, "La gráfica muestra cuánto bajó, no <strong>por qué</strong>.")}
{P("Presentación 3", "¿Cuál es el mejor resumen de la presentación?", ["Chicago creció hasta 1950, perdió población hasta 1990 y desde entonces se ha mantenido estable.", "En 1900 Chicago tenía 1.7 millones de habitantes y en 1910 tenía unos 2.2 millones.", "Chicago es una ciudad muy grande que ha tenido muchos habitantes durante todo el siglo."], 0,
   {1: "Solo lee dos números.", 2: "No dice nada concreto."}, "Da la <strong>tendencia completa</strong>.")}"""

    s6 = f"""<p>En la clase en vivo participará en una «Mesa de discusión» de cuatro o cinco personas, con moderador, cronometrista y relator. El tema lo anunciará su maestro; prepare su hoja de preparación de la sección 1.</p>
<p>Si estudia por su cuenta, haga la mesa en casa: elija un tema (¿debería su ciudad tener transporte gratis para estudiantes? ¿deberían las tiendas cobrar las bolsas de plástico?) y discútalo con dos personas de su familia. Usted hace de moderador y, al final, resume las posiciones como Rosa.</p>
<p>Si quiere escucharse después, grábese con esta grabadora (la grabación se queda en su computadora):</p>
<div class="grabadora" data-nombre="mi-mesa-de-discusion"><p>La grabadora necesita JavaScript.</p></div>
<h3>Rúbrica de la discusión</h3>
{C.tabla("Rúbrica de la discusión colegiada: cuatro criterios en cuatro niveles", ["Criterio", "4 · Excelente", "3 · Bien", "2 · En camino", "1 · Inicial"],
         [["Llega preparado", "Posición, dos evidencias con fuente y una pregunta", "Posición y una evidencia", "Solo una opinión", "Sin preparación"],
          ["Sigue las normas", "Pide la palabra, respeta el tiempo y discrepa con respeto", "Sigue casi todas las normas", "Interrumpe o se sale del tema a veces", "No sigue las normas"],
          ["Expresa sus ideas con claridad", "Ideas claras, ordenadas y con evidencia", "Claras, con poca evidencia", "Confusas o muy largas", "No participa"],
          ["Parafrasea y resume", "Parafrasea antes de responder y resume con precisión", "Parafrasea a veces", "Responde sin mostrar que escuchó", "No parafrasea ni resume"]])}
<p><strong>Total:</strong> 16 puntos.</p>"""

    secciones = [("s1", "Llegar preparado", s1), ("s2", "Las normas de una discusión colegiada", s2), ("s3", "Discusión modelo: la hora de entrada", s3),
                 ("s4", "Parafrasear y resumir lo que dicen otros", s4), ("s5", "Escuchar una presentación con datos", s5), ("s6", "Su mesa de discusión", s6)]
    tarea = [("Resuma la presentación.", "Resuma «Chicago en 120 años» en tres o cuatro oraciones, siguiendo los cuatro pasos del recuadro."),
             ("Parafrasee a un compañero.", "Elija una idea de otro estudiante (en clase o en el foro) y escríbala con sus palabras: «Si entiendo bien, ___ dice que…»."),
             ("Escuche y resuma.", "Escuche una noticia de radio o un pódcast de cinco minutos y resuma en tres oraciones lo que oyó.")]
    quiz = [
        ("¿Qué significa llegar <strong>preparado</strong> a una discusión colegiada?", ["Traer una posición, evidencia con su fuente y una pregunta", "Haber dormido bien la noche antes de la reunión", "Llevar escrito todo lo que se va a decir, palabra por palabra"], 0, {1: "No es eso.", 2: "No se lee un discurso."}, "Posición, <strong>evidencia</strong> y pregunta."),
        ("¿Quién acuerda las normas de una discusión colegiada?", ["El propio grupo, antes de empezar", "Solo el participante que habla más", "Nadie: cada uno hace lo que quiere"], 0, {1: "No.", 2: "No."}, "El <strong>grupo</strong>."),
        ("¿Qué hace el <strong>relator</strong>?", ["Toma notas y resume al final", "Da la palabra a los participantes", "Cuida que nadie pase del minuto"], 0, {1: "Eso es el moderador.", 2: "Eso es el cronometrista."}, "Toma <strong>notas</strong> y <strong>resume</strong>."),
        ("¿Cuál es una forma respetuosa de discrepar?", ["«No estoy de acuerdo con ese punto, porque…»", "«Eso que dices es una tontería»", "«Tú nunca sabes de lo que hablas»"], 0, {1: "Ataca la idea con desprecio.", 2: "Ataca a la persona."}, "Discrepar de la <strong>idea</strong>, con una razón."),
        ("En la discusión modelo, ¿qué propone Pedro para resolver el problema del transporte?", ["Pedir más autobuses", "Que los padres entren más tarde al trabajo", "Que los jóvenes caminen a la escuela"], 0, {1: "No lo dice.", 2: "No lo dice."}, "Pedir más <strong>autobuses</strong>."),
        ("¿Qué queda pendiente al final de la discusión modelo?", ["Averiguar cuánto costó el cambio en California", "Decidir quién será el próximo moderador", "Votar si se cambia el horario de la escuela"], 0, {1: "No se habló de eso.", 2: "No se votó."}, "Averiguar el <strong>costo</strong>."),
        ("¿Para qué sirve parafrasear a otro antes de responderle?", ["Para mostrar que escuchó y comprobar que entendió", "Para ganar tiempo mientras piensa qué decir", "Para repetir su idea y hacerla suya"], 0, {1: "No es el propósito.", 2: "No."}, "Mostrar que <strong>escuchó</strong>."),
        ("¿Qué frase sirve para parafrasear?", ["«Si entiendo bien, lo que dices es que…»", "«Yo opino exactamente lo contrario»", "«Eso no tiene nada que ver con el tema»"], 0, {1: "Eso es discrepar.", 2: "Eso interrumpe."}, "<strong>Si entiendo bien…</strong>"),
        ("Una buena paráfrasis oral…", ["es más corta y conserva la idea principal", "es más larga y añade su opinión", "repite las mismas palabras exactas"], 0, {1: "No añade opinión.", 2: "Usa otras palabras."}, "Más <strong>corta</strong>, misma idea."),
        ("Según la gráfica, ¿cuántos habitantes tenía Chicago en 2020, aproximadamente?", ["2.7 millones", "3.6 millones", "1.7 millones"], 0, {1: "Eso es 1950.", 2: "Eso es 1900."}, "<strong>2.7 millones</strong>."),
        ("Según la presentación, Chicago tiene hoy una población parecida a la de…", ["1920", "1950", "1900"], 0, {1: "En 1950 tenía mucho más.", 2: "En 1900 tenía mucho menos."}, "<strong>1920</strong>: unos 2.7 millones."),
        ("Para resumir una gráfica, ¿qué conviene decir?", ["Qué se mide, la tendencia, el punto clave y qué significa", "Todos los números de la gráfica, uno por uno", "Si la gráfica le parece bonita o no"], 0, {1: "No hace falta leerlos todos.", 2: "No es un resumen."}, "Los <strong>cuatro pasos</strong>."),
    ]
    filas = [
        ("Preparación", "Llego con posición, dos evidencias con fuente y una pregunta.", "Llego con mi posición y una evidencia.", "Improviso (<a href=\"#s1\">repase la sección 1</a>)."),
        ("Normas", "Pido la palabra, respeto el tiempo y discrepo de las ideas.", "A veces interrumpo.", "No sigo las normas (<a href=\"#s2\">repase la sección 2</a>)."),
        ("Parafrasear y resumir", "Parafraseo antes de responder y resumo con precisión.", "Parafraseo a veces.", "Respondo sin mostrar que escuché (<a href=\"#s4\">repase la sección 4</a>)."),
        ("Escuchar con datos", "Escucho mirando la gráfica y resumo la tendencia.", "Entiendo los números, pero no la tendencia.", "Me pierdo (<a href=\"#s5\">repase la sección 5</a>)."),
    ]
    cierre = "<p>Ya discute con preparación, normas y respeto, y resume lo que escucha. En la última lección del nivel hará la <strong>presentación multimedia</strong>, el <strong>proyecto final</strong> y la <strong>evaluación del Nivel 3</strong>.</p>"
    glosario = [("Discusión colegiada", "Conversación seria entre iguales, con tema preparado y normas acordadas."), ("Moderador", "Da la palabra y mantiene el tema."),
                ("Cronometrista", "Cuida el tiempo de cada intervención."), ("Relator", "Toma notas y resume al final."), ("Paráfrasis oral", "Lo que dijo otro, repetido con sus palabras, más corto y sin opinar.")]
    conexion = ("<p>En la Lección 8.1 del Nivel 2 practicó la conversación, y en la 8.2, la comprensión auditiva. Hoy da un paso más: discutir con evidencia y escuchar presentaciones con datos.</p>"
                "<p><strong>Lo que necesita:</strong> auriculares o altavoz, su cuaderno y, si quiere grabarse, un micrófono.</p>")
    estd = LE.estandares(["R.7.4", "R.2.2"], base=["R.8.2"], fund=["SL.1", "SL.2", "SL.4"])
    return C.pagina_leccion(N, LE.titulo(N), "Escuchar, parafrasear, responder.", ["Comunicación oral", "Escuchar"],
                            ["<strong>Prepararse</strong> para una discusión con posición, evidencia y una pregunta.", "<strong>Seguir</strong> las normas y los papeles de una discusión colegiada.",
                             "<strong>Parafrasear</strong> y resumir lo que dicen otros.", "<strong>Escuchar</strong> una presentación con datos y resumirla."],
                            estd, conexion, secciones, tarea, quiz, filas, cierre, ("8-3", LE.titulo("8-3")), glosario, P)


PR = [("Mañana hay una mesa sobre el precio de la vivienda. ¿Qué prepara?", "Mi posición, dos datos con su fuente y una pregunta para el grupo", "Un discurso de diez minutos para leerlo completo en voz alta", "Nada: prefiero escuchar a los demás y ver qué se me ocurre", "La hoja de preparación: posición, evidencia y pregunta."),
      ("¿Qué evidencia es mejor llevar a la mesa?", "«Según la Oficina del Censo, el alquiler medio subió en mi condado»", "«Todo el mundo sabe que los alquileres están por las nubes»", "«Mi cuñado dice que pronto ya nadie va a poder pagar»", "Un dato con su fuente se puede comprobar."),
      ("Le toca ser moderador. ¿Qué hace al empezar?", "Recordar las normas acordadas y dar la palabra al primero", "Dar su opinión durante cinco minutos antes que nadie", "Dejar que hable quien levante más la voz primero", "El moderador abre recordando las normas."),
      ("Le toca ser cronometrista. ¿Qué hace?", "Avisar con respeto cuando alguien llega al minuto", "Interrumpir a quien no esté de acuerdo con usted", "Cortar la discusión a los cinco minutos aunque falten turnos", "Su trabajo es que todos tengan tiempo."),
      ("Alguien dice algo con lo que usted no está de acuerdo. ¿Qué hace?", "Pido la palabra, lo parafraseo y explico mi razón", "Le digo enseguida que está equivocado, sin esperar turno", "Me callo y lo comento después con otra persona", "Respeta el turno, muestra que escuchó y discrepa de la idea."),
      ("Durante la mesa, alguien da un dato que usted no conocía. ¿Qué hace?", "Pregunto con respeto de dónde sale el dato", "Digo que es falso porque yo no lo había oído", "Lo apunto como cierto sin pedir la fuente", "Pedir la fuente es parte de una discusión seria."),
      ("Usted es el relator. ¿Qué anota?", "Las posiciones, la evidencia principal y lo que queda pendiente", "Todas las palabras de todos, sin dejar ninguna fuera", "Solo lo que dijeron las personas que tienen razón", "El relator resume lo esencial para el cierre."),
      ("La discusión es por Zoom. ¿Cómo pide la palabra?", "Uso el botón de levantar la mano y espero mi turno", "Activo el micrófono y empiezo a hablar enseguida", "Escribo mi opinión completa en el chat mientras otro habla", "En línea también se respeta el turno.")]
PF = [("«Yo apoyo que la biblioteca abra los domingos, porque muchos vecinos trabajan de lunes a sábado»", "Si entiendo bien, apoyas abrir los domingos porque es el único día libre de muchos vecinos.", "O sea, que quieres que la biblioteca cierre los sábados para abrir los domingos.", "O sea, que tienes razón y que hay que abrirla ya mismo, sin discutir más."),
      ("«El transporte gratis ayudaría a los estudiantes, pero no sé de dónde saldría el dinero»", "Lo que dices es que la idea te parece útil, pero te preocupa cómo pagarla.", "Lo que dices es que estás totalmente en contra del transporte gratis para estudiantes.", "Lo que dices es que el gobierno gasta mal el dinero y que hay que cambiarlo."),
      ("«En mi trabajo, desde que hay clases de inglés, los empleados ascienden más»", "Si entiendo bien, en tu trabajo has visto que las clases de inglés ayudan a ascender.", "Si entiendo bien, en tu trabajo todos los empleados ya hablan inglés perfectamente.", "Si entiendo bien, todas las empresas del país deberían obligar a estudiar inglés."),
      ("«Las ciclovías son buenas, pero en mi calle quitaron estacionamiento y hay más tráfico»", "O sea, que ves ventajas en las ciclovías, pero en tu calle trajeron problemas.", "O sea, que en tu calle eliminaron la ciclovía para poner más estacionamiento.", "O sea, que las ciclovías son un desastre y que la ciudad no sabe lo que hace."),
      ("«No estoy en contra del cambio de horario; solo pido que se pregunte antes a las familias»", "Lo que propones es consultar a las familias antes de decidir el horario.", "Lo que propones es rechazar el cambio de horario porque perjudica a todos.", "Lo que propones es justo lo que yo dije antes, y por eso estás de acuerdo conmigo."),
      ("«Según el censo, la ciudad perdió población, pero algunos barrios crecieron»", "Si entiendo bien, la ciudad en total bajó, aunque no todos los barrios bajaron.", "Si entiendo bien, según el censo todos los barrios de la ciudad perdieron gente.", "Si entiendo bien, la ciudad pierde gente porque no cuida a sus barrios."),
      ("«Yo leí que dormir poco afecta las notas, pero no recuerdo la fuente; la buscaré»", "O sea, que leíste esa relación, pero todavía tienes que confirmar de dónde sale.", "O sea, que dormir poco mejora las notas, según un estudio que ya conoces bien.", "O sea, que no hay que creer nada de lo que se publica sobre el sueño."),
      ("«Me parece bien la idea de Luis, y añado que también ayudaría a los maestros»", "Lo que dices es que estás de acuerdo con Luis y que la idea beneficiaría además a los maestros.", "Lo que dices es que no estás de acuerdo con Luis porque olvidó a los maestros.", "Lo que dices es que los maestros son más importantes que los estudiantes.")]


def tb(x):
    return f'<div class="texto-breve"><p>{x}</p></div>'


def practica():
    m1 = [it(f"<p><strong>{s}</strong></p>", [a, b, c], n, "Piense en las normas: preparación con evidencia, respeto del turno y de las personas, y escuchar antes de responder.") for s, a, b, c, n in PR]
    m2 = [it(tb(f"<strong>Intervención:</strong> {i}") + "<p><strong>¿Cuál es la mejor paráfrasis?</strong></p>", [a, b, c],
             "Conserva la idea y no añade nada. Una de las otras cambia lo que se dijo; la otra mete una opinión que nadie expresó.",
             "Una paráfrasis no cambia lo que dijo la persona ni añade opiniones que no expresó.") for i, a, b, c in PF]
    EJ = "Datos de ejemplo."
    gb = G.barras_dobles("Estudiantes en clases de la tarde y de la noche", ["Inglés", "GED", "Computación", "Ciudadanía"], [("Tarde", [30, 22, 18, 12]), ("Noche", [45, 40, 20, 10])], 50, 10, "Estudiantes", tabla=False, fuente=EJ)
    gl = G.lineas("Visitas a la clínica por mes", ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio"], [("Con cita", [120, 125, 130, 140, 150, 160]), ("Sin cita", [90, 85, 70, 60, 50, 45])], 0, 180, 30, "Visitas", tabla=False, fuente=EJ)
    tg = tabla_mini("Precio promedio en dólares de un galón de gasolina por estación del año", ["Estación", "Precio"], [["Invierno", "3.10"], ["Primavera", "3.45"], ["Verano", "3.80"], ["Otoño", "3.30"]])
    Q = "<p><strong>¿Cuál es el mejor resumen?</strong></p>"
    pre = "Un buen resumen dice qué se mide, la tendencia y lo más importante. No lee todos los números ni añade opiniones."
    m3 = [it(e + Q, ops, n, pre) for e, ops, n in [
        (g_chicago(tabla=False, fuente="Fuente: Oficina del Censo de los Estados Unidos."), ["Chicago creció hasta 1950, bajó hasta 1990 y desde entonces está casi estable.", "Chicago tenía 1.70 millones de habitantes en 1900 y 2.19 millones en 1910, y siguió así.", "Chicago es una de las ciudades más grandes, bonitas y conocidas de todo el país."], "Qué se mide, la tendencia completa y los puntos clave, sin leer todos los números."),
        (gb, ["En casi todas las clases hay más estudiantes de noche, sobre todo en Inglés y GED.", "En la clase de Inglés hay 30 estudiantes por la tarde y 45 estudiantes por la noche.", "Las clases de la noche son mucho mejores que las de la tarde para los estudiantes adultos."], "Da la tendencia (más de noche), lo que destaca y no opina."),
        (tg, ["El precio sube del invierno al verano, cuando es más caro, y baja en otoño.", "En invierno el galón de gasolina costaba 3.10 dólares y en primavera, 3.45 dólares.", "La gasolina es demasiado cara para todos y el gobierno debería bajar su precio ya."], "Tendencia y punto más alto, sin juicios."),
        (tb("<strong>Fragmento de una presentación:</strong> «Hace diez años, el centro tenía tres clases y cuarenta estudiantes. Hoy tiene nueve clases, más de doscientos estudiantes y una lista de espera de cincuenta personas. Y todavía funciona en el mismo edificio». (Presentación inventada.)"), ["El centro ha crecido mucho en diez años y ya no tiene espacio para todos los que quieren estudiar.", "Hace diez años el centro tenía solamente tres clases y cuarenta estudiantes en total.", "El centro es, sin duda, el mejor lugar de toda la ciudad para estudiar de noche."], "Resume la idea y su consecuencia (falta de espacio), sin opinar."),
        (gl, ["Las visitas con cita aumentaron cada mes, mientras que las visitas sin cita disminuyeron.", "En enero hubo 120 visitas con cita y 90 visitas sin cita en la clínica del barrio.", "La gente prefiere pedir cita porque la clínica atiende mucho mejor a los pacientes así."], "Compara las dos series y su tendencia, sin inventar la causa."),
        (tb("<strong>Fragmento de una presentación:</strong> «En nuestra encuesta, 7 de cada 10 vecinos dijeron que usarían una biblioteca de herramientas. La mayoría la usaría para arreglos de la casa, y casi la mitad estaría dispuesta a ayudar como voluntario». (Presentación inventada.)"), ["La encuesta muestra mucho interés en una biblioteca de herramientas, sobre todo para arreglos de la casa.", "En la encuesta, 7 de cada 10 vecinos respondieron a todas las preguntas que hizo el grupo.", "Los vecinos deberían abrir una biblioteca de herramientas en el barrio cuanto antes."], "La segunda confunde el dato; la tercera es una propuesta, no un resumen.")]]
    mods = [("preparado", "¿Llega preparado?", C.om("m1", "Elija lo que haría un buen participante de una discusión colegiada.")),
            ("parafrasee", "Parafrasee la intervención", C.om("m2", "Elija la paráfrasis que conserva la idea sin cambiarla ni añadir opiniones.")),
            ("resuma", "Resuma la información", C.om("m3", "Elija el mejor resumen de la gráfica, la tabla o la presentación."))]
    js = C.js_datos("M1", m1) + C.js_datos("M2", m2) + C.js_datos("M3", m3) + 'creaBanco("m1", M1);\ncreaBanco("m2", M2);\ncreaBanco("m3", M3);\n'
    return C.pagina_practica(N, LE.titulo(N), "Tres actividades · los ejercicios cambian cada vez · dos intentos en cada uno", mods, js)


if __name__ == "__main__":
    LE.construye(N, leccion, practica, horas="Unas 3 horas")
