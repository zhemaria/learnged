# -*- coding: utf-8 -*-
"""LearnGED · Artes del lenguaje (español) · Nivel 4 · Lección 8.1 · Investigación extensa: credibilidad, citación y plagio.
Fuente: clases_leng4/clase_8-1.html (GEDparaHispanos) y gramatica/n4-l8-1.html, adaptadas al marco de LearnGED.
Fuentes del proyecto modelo, comprobadas en noviembre de 2026: R. Cartagena, Smithsonian Magazine (2020), «In Puerto Rico, Women Won the Vote
in a Bittersweet Game of Colonial Politics» (ley de 1929; primera elección en 1932, unas 50 000 votantes; sufragio universal en 1935);
National Park Service, «Puerto Rico and the 19th Amendment» (1929 y 1935); Wikipedia, «Liga Social Sufragista» (da 1932 para el voto de todas).
El cambio respecto a la fuente original (Senado de Puerto Rico) se debe a que esa infografía trata del aniversario del Capitolio.
Uso: python3 tools/build_leng4_8_1.py
"""
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_es as LE
from leng_es import C
from build_leng2_7_1 import taller
from build_leng3_6_1 import it

LE.nivel(4)
N = "8-1"
SMI = "https://www.smithsonianmag.com/history/puerto-rico-women-won-vote-bittersweet-game-colonial-politics-180976181/"
NPS = "https://home.nps.gov/articles/puerto-rico-women-s-history.htm"
WIK = "https://en.wikipedia.org/wiki/Liga_Social_Sufragista"


def CI(x): return f'<span class="sb sb-s" data-t="cita en el texto">{x}</span>'


INF = ["La Decimonovena Enmienda prohibió en 1920 negar el voto por razón de sexo en los Estados Unidos, pero no se aplicó a Puerto Rico. Ese mismo año, cuando Genara Pagán intentó inscribirse para votar, se decidió que la enmienda no amparaba a las mujeres de la isla " + CI("(Cartagena, 2020)") + ".",
       "El derecho llegó por etapas. Una ley de 1929 concedió el voto solo a las mujeres que sabían leer y escribir, y unas 50&nbsp;000 lo ejercieron por primera vez en las elecciones de 1932 " + CI("(Cartagena, 2020)") + ". Algunas fuentes dan 1932 como el año del voto de todas las mujeres, pero las fuentes más confiables lo sitúan en 1935 " + CI("(Cartagena, 2020; National Park Service, s.&nbsp;f.)") + ": 1932 fue la primera elección en que se aplicó la ley de 1929.",
       "El sufragio universal, que incluyó también a las mujeres que no sabían leer, se aprobó en 1935 " + CI("(National Park Service, s.&nbsp;f.)") + ". En resumen, entre la Decimonovena Enmienda y el voto de todas las puertorriqueñas pasaron quince años y dos leyes."]
REFS = [f'Cartagena, R. (2020). In Puerto Rico, women won the vote in a bittersweet game of colonial politics. <em>Smithsonian Magazine</em>. {SMI}',
        f'National Park Service. (s.&nbsp;f.). <em>Puerto Rico and the 19th Amendment</em>. {NPS}']


def leccion():
    P = C.Practicas()
    s1 = f"""<p>En el Nivel 3 hizo una investigación breve con dos o tres fuentes. Ahora trabajará como se trabaja en el <em>college</em>: con varias fuentes que no siempre coinciden, decidiendo en cuáles confiar y citándolas en un formato estándar. Es la última lección de contenido del nivel y la que más usará después del GED: en un curso universitario, en un informe del trabajo o simplemente para no creerse cualquier cosa que circule por internet.</p>
<ol class="pasos"><li><strong>Formule una pregunta precisa:</strong> ni tan amplia que no se pueda responder («¿Cómo fue la historia de Puerto Rico?»), ni tan cerrada que se responda con un dato («¿En qué año…?»).</li>
<li><strong>Busque fuentes variadas:</strong> artículos, documentos oficiales, libros, enciclopedias.</li><li><strong>Evalúe</strong> cada fuente antes de usarla (sección 2).</li>
<li><strong>Tome notas con la referencia:</strong> cada dato, con su fuente y su página o dirección. Así no se pierde al citar.</li>
<li><strong>Corrobore</strong> los datos importantes en más de una fuente (sección 3).</li><li><strong>Escriba con sus palabras</strong> y cite lo que no es suyo (secciones 4 y 5).</li></ol>
{P("Pregunta 1", "¿Qué pregunta de investigación es la más adecuada?", ["¿Cómo fue toda la historia de Puerto Rico?", "¿Cómo y cuándo consiguieron el voto las mujeres de Puerto Rico?", "¿En qué año nació Genara Pagán?"], 1,
   {0: "Es demasiado amplia.", 2: "Se responde con un solo dato."}, "Ni muy amplia ni muy cerrada.")}"""

    s2 = f"""{C.tabla("Cinco preguntas para evaluar la credibilidad de una fuente", ["Pregunta", "Señales de confianza", "Señales de alerta"],
         [["<strong>Autoría:</strong> ¿quién lo escribe?", "Autor con nombre, institución conocida, especialista en el tema", "Sin autor, cuenta anónima, nadie responde por lo que dice"],
          ["<strong>Actualidad:</strong> ¿cuándo?", "Fecha visible y adecuada al tema", "Sin fecha en un tema que cambia (salud, leyes, tecnología)"],
          ["<strong>Propósito:</strong> ¿para qué?", "Informar o explicar", "Vender, provocar, ganar clics o votos"],
          ["<strong>Evidencia:</strong> ¿con qué pruebas?", "Datos con su origen, documentos, citas", "Afirmaciones sin pruebas, mayúsculas y signos de exclamación"],
          ["<strong>Corroboración:</strong> ¿lo confirman otras fuentes?", "Fuentes independientes dicen lo mismo", "Solo esa fuente lo dice"]])}
<p>Así se evalúan las cuatro fuentes del proyecto modelo (sección 6), sobre cuándo consiguieron el voto las mujeres de Puerto Rico:</p>
{C.tabla("Evaluación de la credibilidad de las cuatro fuentes del proyecto modelo", ["Fuente", "Evaluación"],
         [[f'A · <a href="{SMI}" target="_blank" rel="noopener">Artículo de Rosa Cartagena</a> en <em>Smithsonian Magazine</em> (2020)', "<strong>Muy confiable:</strong> autora con nombre, revista de una institución de investigación, fecha, datos concretos y fuentes históricas."],
          [f'B · <a href="{NPS}" target="_blank" rel="noopener">Artículo del National Park Service</a> (sin fecha)', "<strong>Confiable, pero breve:</strong> institución oficial del gobierno; sin autor ni fecha, y con pocas explicaciones."],
          [f'C · <a href="{WIK}" target="_blank" rel="noopener">«Liga Social Sufragista»</a>, de Wikipedia en inglés', "<strong>Útil para empezar:</strong> cualquiera puede editarla; hay que comprobar sus datos en otras fuentes."],
          ["D · Un blog anónimo que dice que las puertorriqueñas votan desde 1920 por la Decimonovena Enmienda (inventado para la lección)", "<strong>No confiable:</strong> sin autor, sin pruebas, y lo contradicen todas las demás fuentes."]])}
{C.caja("tip", "Si tiene con quién practicar: «¿Es confiable?»", "<p>Cada persona trae una noticia o publicación que haya visto esta semana. Pásenle juntas las cinco preguntas y decidan si la usarían en un trabajo.</p>")}
{P("Confiable 1", "Un dato aparece en un blog y en Wikipedia, pero Wikipedia cita ese mismo blog como fuente. ¿Está corroborado?", ["Sí: aparece en dos sitios distintos", "No: las dos remiten a la misma fuente", "Sí: Wikipedia siempre confirma los datos"], 1,
   {0: "Dos sitios que copian lo mismo no son independientes.", 2: "Wikipedia depende de sus fuentes."}, "Las fuentes deben ser <strong>independientes</strong>.")}"""

    s3 = f"""<p>Al investigar el voto de las puertorriqueñas aparecen fechas distintas:</p>
{C.tabla("Fechas que da cada fuente sobre el voto femenino en Puerto Rico", ["Dato", "Fuente A · Smithsonian", "Fuente B · National Park Service", "Fuente C · Wikipedia"],
         [["Ley del voto para las que sabían leer y escribir", "1929 (primera votación en 1932)", "1929", "1929"],
          ["Voto de todas las mujeres", "1935", "1935", "1932"]])}
<p>¿Qué hacer? Lo mismo que en la Lección 6.3: precisar la diferencia y buscar la explicación.</p>
<ul><li><strong>Ley de las alfabetizadas:</strong> las tres fuentes coinciden en 1929. La Fuente A añade un dato útil: la primera elección en que se aplicó fue la de 1932.</li>
<li><strong>Voto de todas:</strong> las Fuentes A y B, independientes y confiables, coinciden en 1935. La Fuente C queda en minoría; probablemente confunde la primera elección de 1932 con el voto de todas. No se usa para ese dato.</li></ul>
{C.caja("tip", "La regla", "<p>Un dato importante necesita al menos <strong>dos fuentes confiables e independientes</strong>. Si las fuentes no coinciden, explique la diferencia en su texto o use la versión mejor respaldada, y diga de dónde sale.</p>")}
{P("Discrepancia 1", "¿Por qué no se usa la Fuente C para el año del voto de todas las mujeres?", ["Porque está escrita en inglés", "Porque las dos fuentes confiables dicen 1935 y ella queda en minoría", "Porque no menciona a Puerto Rico"], 1,
   {0: "El idioma no es el problema.", 2: "Sí lo menciona."}, "La versión <strong>mejor respaldada</strong> es 1935.")}"""

    s4 = f"""<p>Hay <strong>plagio</strong> cuando presenta como suyas las palabras o las ideas de otra persona. No importa si fue sin querer: copiar sin comillas, o cambiar solo algunas palabras, también es plagio. Observe estos ejemplos a partir de un fragmento del texto de la Lección 7.2:</p>
<div class="texto-breve"><p><strong>Fuente original:</strong> «Estos túneles no atacaban la causa: las aguas residuales seguían llegando al lago; solo se buscaba agua más lejos de ellas».</p></div>
{C.tabla("Cuatro formas de usar la fuente: dos son plagio y dos son correctas", ["Forma", "Ejemplo", "¿Correcta?"],
         [["Copia sin comillas", "Los túneles no atacaban la causa: las aguas residuales seguían llegando al lago.", "<strong>No: plagio.</strong>"],
          ["Paráfrasis demasiado cercana", "Esos túneles no combatían el origen: las aguas sucias continuaban llegando al lago; solo se buscaba agua más alejada de ellas.", "<strong>No: plagio.</strong> Cambia algunas palabras, pero conserva la estructura y el orden del original."],
          ["Paráfrasis con cita", "Alejar la toma de agua no resolvía el problema, porque la contaminación seguía entrando en el lago (Lección 7.2).", "<strong>Sí.</strong>"],
          ["Cita textual breve", "Los túneles, como explica la Lección 7.2, «no atacaban la causa».", "<strong>Sí.</strong>"]])}
{C.caja("tip", "Cómo parafrasear bien", "<p>(1) Lea el fragmento hasta entenderlo; (2) tápelo; (3) escriba la idea con sus palabras y su propia estructura; (4) compare con el original para no haber copiado sin querer; (5) cite la fuente igual: la idea sigue siendo de otra persona.</p>")}
{P("Plagio 1", "Original: «Las devoluciones aumentaron un 240&nbsp;% después de eliminar las multas». Versión: Al quitar las multas, la cantidad de libros devueltos se multiplicó. ¿Qué es?", ["Plagio: la idea es ajena y no se cita", "Paráfrasis correcta con fuente", "Cita textual correcta"], 0,
   {1: "Falta la fuente.", 2: "No hay comillas."}, "Las palabras son propias, pero la idea no: falta la <strong>fuente</strong>.")}"""

    s5 = f"""<p>El formato <strong>APA</strong> (de la Asociación Estadounidense de Psicología, 7.ª edición) es el más usado en los <em>colleges</em> de los Estados Unidos. Tiene dos partes que se corresponden:</p>
<h3>a) La cita dentro del texto</h3>
{C.tabla("Formas de la cita dentro del texto en formato APA", ["Caso", "Ejemplo"],
         [["Paráfrasis", "Unas 50&nbsp;000 mujeres votaron en 1932 (Cartagena, 2020)."], ["Con el autor en la oración", "Cartagena (2020) explica que la primera ley solo incluía a las alfabetizadas."],
          ["Cita textual: añada la página si la hay", "«…» (Apellido, año, p.&nbsp;45). Si la fuente es una página web sin números de página, se omite."],
          ["Autor institucional, sin fecha", "(National Park Service, s.&nbsp;f.)"], ["Dos fuentes para el mismo dato", "(Cartagena, 2020; National Park Service, s.&nbsp;f.)"]])}
<h3>b) La lista de referencias</h3>
<p>Va al final, con el título <strong>Referencias</strong>, en orden alfabético por el apellido o el nombre de la institución, y con sangría francesa (la segunda línea entra más).</p>
{C.tabla("Modelos de referencias en formato APA según el tipo de fuente", ["Tipo", "Modelo"],
         [["Artículo de revista en línea", "Apellido, Inicial. (año). Título del artículo. <em>Nombre de la revista</em>. URL"],
          ["Página web de una institución, sin fecha", "Institución. (s.&nbsp;f.). <em>Título de la página</em>. URL"],
          ["Artículo de Wikipedia o de una página que cambia", "Título del artículo. (s.&nbsp;f.). En <em>Wikipedia</em>. Recuperado el día de mes de año, de URL"],
          ["Libro", "Apellido, Inicial. (año). <em>Título del libro</em>. Editorial."]])}
{C.caja("ojo", "Cada cita, su referencia", "<p>Cada cita del texto tiene su referencia, y cada referencia, al menos una cita. Si una fuente no la usó, no la ponga en la lista. La abreviatura <em>s.&nbsp;f.</em> significa «sin fecha».</p>")}
{P("APA 1", "¿Cuál es la cita dentro del texto correcta para un artículo de Rosa Cartagena de 2020?", ["(Rosa, 2020)", "(Cartagena, 2020)", "(Cartagena, Rosa, Smithsonian)"], 1,
   {0: "Se usa el apellido.", 2: "Solo el apellido y el año."}, "Apellido y año.")}"""

    mod = "".join(f'<p><span class="num-p" aria-hidden="true">{i}</span>{p}</p>' for i, p in enumerate(INF, 1))
    refs = "".join(f'<p class="ref-apa">{r}</p>' for r in REFS)
    plano = " ".join(re.sub("<[^>]+>", "", p).replace("&nbsp;", " ") for p in INF)
    s6 = f"""<p>Lea el informe. Pulse <strong>Mostrar las citas</strong> y compruebe que cada una tiene su referencia al final.</p>
<div class="texto-breve"><p><strong>Pregunta:</strong> ¿Cómo y cuándo consiguieron el derecho al voto las mujeres de Puerto Rico?</p></div>
<p>{LE.escuchar(plano, "Escuchar el informe")} <button type="button" class="btn-sec" id="btn-81" aria-pressed="false">Mostrar las citas</button></p>
<div class="articulo lectura-sub" id="inf-81"><p><strong>Por etapas: cómo consiguieron el voto las mujeres de Puerto Rico</strong></p>{mod}<p><strong>Referencias</strong></p>{refs}</div>
<p class="leyenda-partes" id="ley-81"><span class="ley-s">Cita dentro del texto (subrayado continuo)</span></p>
<p class="fuente">Informe escrito para esta lección con fuentes reales, comprobadas en noviembre de 2026. Fíjese en que Wikipedia no aparece en las referencias: sirvió para empezar, pero su dato no coincidía con las fuentes confiables y no se citó.</p>
<script>(function(){{var b=document.getElementById("btn-81"),t=document.getElementById("inf-81"),l=document.getElementById("ley-81");b.addEventListener("click",function(){{var on=t.classList.toggle("sub-on");l.classList.toggle("ver",on);b.setAttribute("aria-pressed",on?"true":"false");b.textContent=on?"Ocultar las marcas":"Mostrar las citas";}});}})();</script>
{P("Proyecto 1", "¿Por qué el informe cita dos fuentes juntas en el párrafo 2?", ["Para que el texto parezca más largo", "Para mostrar que un dato importante está corroborado", "Porque APA lo exige en todos los párrafos"], 1,
   {0: "No es una cuestión de longitud.", 2: "No es obligatorio en todos."}, "Dos fuentes confiables e <strong>independientes</strong>.")}"""

    s7 = f"""<p>Elija una pregunta (o formule una suya) y busque al menos dos fuentes confiables:</p>
<ul><li>¿Qué bibliotecas de los Estados Unidos han eliminado las multas y qué resultados han tenido?</li><li>¿Cuándo y por qué se tiñe de verde el río Chicago?</li>
<li>¿Qué recomiendan los expertos sobre las horas de sueño de los adolescentes?</li><li>¿Cómo consiguieron el voto las mujeres de su país de origen?</li></ul>
<p>Escriba en el cuadro: (1) su pregunta; (2) una evaluación breve de cada fuente con los cinco criterios; (3) un párrafo de respuesta, con sus palabras y con citas APA dentro del texto; (4) la lista de referencias.</p>
{taller("4-8-1", "Mi mini investigación", "Pregunta: ¿…? Fuente A: … (autoría, actualidad, propósito, evidencia, corroboración). Respuesta: … (Apellido, año). Referencias: …", 8, 200,
        ["según", "s. f.", "Referencias", "corrobora"], ["Evalúo cada fuente con los cinco criterios.", "Cada dato ajeno tiene su cita APA.", "Parafraseo con mis palabras y mi estructura.", "Mi lista de referencias está completa y en orden alfabético."])}
<h3>Rúbrica: así se evaluará su investigación</h3>
{C.tabla("Rúbrica de la investigación: cuatro criterios en cuatro niveles", ["Criterio", "4 · Excelente", "3 · Bien", "2 · En camino", "1 · Inicial"],
         [["Evalúa la credibilidad de las fuentes", "Aplica los cinco criterios y corrobora los datos importantes", "Aplica tres o cuatro criterios", "Juzga sin criterios", "No evalúa"],
          ["Aplica la citación estándar", "Cada dato ajeno tiene su cita APA dentro del texto", "Alguna cita incompleta", "Citas sin formato", "Sin citas"],
          ["Parafrasea y cita para evitar el plagio", "Paráfrasis con palabras y estructura propias; citas textuales entre comillas", "Una paráfrasis demasiado cercana", "Varias frases copiadas", "Texto copiado"],
          ["Organiza la lista de referencias", "Completa, en orden alfabético y con el modelo APA", "Un error de formato", "Faltan datos o fuentes", "Sin lista"]])}
<p><strong>Total:</strong> 16 puntos.</p>"""

    secciones = [("s1", "Los pasos de una investigación", s1), ("s2", "¿Es confiable? Cinco preguntas", s2), ("s3", "Cuando las fuentes no coinciden", s3),
                 ("s4", "Evitar el plagio: citar y parafrasear", s4), ("s5", "Citar en formato APA", s5), ("s6", "Proyecto modelo: el voto de las puertorriqueñas", s6), ("s7", "Taller: su mini investigación", s7)]
    tarea = [("Su investigación.", "Termínela y revísela con la lista y la rúbrica."),
             ("Ponga a prueba una publicación.", "Elija algo que le hayan reenviado por mensaje o por las redes y pásele las cinco preguntas. ¿Lo compartiría?"),
             ("Tres referencias.", "Haga tres referencias APA de fuentes que use a menudo (un periódico, una página del gobierno, un libro).")]
    quiz = [
        ("¿Qué pregunta de investigación es demasiado amplia?", ["¿Cómo fue la historia de Puerto Rico?", "¿Cuándo votaron por primera vez las puertorriqueñas?", "¿Qué bibliotecas eliminaron las multas?"], 0, {1: "Es precisa.", 2: "Es precisa."}, "No se puede responder en un trabajo."),
        ("¿Qué criterio falla en una publicación sin autor que dice «¡Compártelo antes de que lo borren!»?", ["Autoría y evidencia", "Solo la actualidad", "Ninguno"], 0, {1: "Fallan más cosas.", 2: "Fallan varios."}, "Nadie responde por ella y no da pruebas."),
        ("Una página de una marca de colchones explica «la ciencia del sueño» y termina con un botón de compra. ¿Qué criterio hace dudar?", ["El propósito: vender", "La actualidad", "La autoría"], 0, {1: "No.", 2: "No."}, "Hay que <strong>corroborar</strong> sus datos."),
        ("¿Cuántas fuentes necesita un dato importante?", ["Al menos dos confiables e independientes", "Una sola, si es famosa", "Todas las que existan"], 0, {1: "No.", 2: "No hace falta."}, "La regla de la <strong>corroboración</strong>."),
        ("¿Qué es una paráfrasis demasiado cercana?", ["Cambiar algunas palabras y conservar la estructura del original", "Escribir la idea con palabras y estructura propias", "Citar entre comillas"], 0, {1: "Eso es una buena paráfrasis.", 2: "Eso es una cita textual."}, "También es <strong>plagio</strong>."),
        ("Si parafrasea bien una idea ajena, ¿debe citarla?", ["Sí: la idea sigue siendo de otra persona", "No: ya son sus palabras", "Solo si es un libro"], 0, {1: "La idea no es suya.", 2: "Siempre."}, "Siempre se cita."),
        ("¿Qué significa la abreviatura <em>s.&nbsp;f.</em> en APA?", ["Sin fecha", "Sin firma", "Sin fuente"], 0, {1: "No.", 2: "No."}, "<strong>Sin fecha</strong>."),
        ("¿Cómo se citan juntas dos fuentes?", ["(Cartagena, 2020; National Park Service, s.&nbsp;f.)", "(Cartagena y National Park Service, 2020)", "(Cartagena, 2020) (National Park Service)"], 0, {1: "No.", 2: "No."}, "Separadas por <strong>punto y coma</strong>."),
        ("¿En qué orden va la lista de referencias?", ["Alfabético", "Por fecha", "Por importancia"], 0, {1: "No.", 2: "No."}, "Por apellido o institución."),
        ("¿Qué es la sangría francesa?", ["La segunda línea y las siguientes entran más", "La primera línea entra más", "Todo centrado"], 0, {1: "Esa es la sangría normal.", 2: "No."}, "Así el apellido se ve primero."),
        ("Consultó cinco fuentes y citó tres. ¿Cuántas van en las referencias?", ["Tres", "Cinco", "Ninguna"], 0, {1: "Solo las citadas.", 2: "No."}, "Solo las que se <strong>citan</strong>."),
        ("Según las fuentes confiables, ¿cuándo pudieron votar todas las puertorriqueñas?", ["Desde 1935", "Desde 1920", "Desde 1929"], 0, {1: "La enmienda no se aplicó a la isla.", 2: "En 1929, solo las que sabían leer."}, "Smithsonian y National Park Service."),
    ]
    filas = [
        ("Credibilidad", "Aplico las cinco preguntas y corroboro.", "Aplico algunas.", "Creo lo primero que encuentro (<a href=\"#s2\">repase la sección 2</a>)."),
        ("Plagio", "Parafraseo con mi estructura y cito siempre.", "A veces me quedo cerca del original.", "Copio (<a href=\"#s4\">repase la sección 4</a>)."),
        ("APA", "Cito en el texto y hago la lista de referencias.", "Cito, con algún error de formato.", "No sé citar (<a href=\"#s5\">repase la sección 5</a>)."),
    ]
    cierre = "<p>Ya investiga con varias fuentes, evalúa su credibilidad y cita sin plagio. En la próxima lección verá las <strong>estrategias y los formatos de pregunta del GED</strong>.</p>"
    glosario = [("Credibilidad", "Cuánto se puede confiar en una fuente."), ("Corroborar", "Confirmar un dato en otra fuente independiente."), ("Plagio", "Presentar como propias las palabras o las ideas de otra persona."),
                ("Paráfrasis", "La idea de otro dicha con palabras y estructura propias, y con su cita."), ("APA", "Formato de citación de la Asociación Estadounidense de Psicología."),
                ("Sangría francesa", "La que hace entrar la segunda línea y las siguientes de cada referencia.")]
    conexion = ("<p>En la Lección 8.1 del Nivel 3 hizo una investigación corta con notas, paráfrasis y lista de fuentes. Hoy trabaja con más fuentes, resuelve discrepancias y cita en formato APA.</p>"
                "<p><strong>Lo que necesita:</strong> acceso a internet para buscar al menos dos fuentes.</p>")
    estd = LE.estandares(["R.8.2", "W.1"], base=["R.7.4"])
    return C.pagina_leccion(N, LE.titulo(N), "Confiar, corroborar, citar.", ["Investigación", "Fuentes"],
                            ["<strong>Seguir</strong> los pasos de una investigación.", "<strong>Evaluar</strong> la credibilidad de una fuente con cinco preguntas.",
                             "<strong>Resolver</strong> discrepancias entre fuentes.", "<strong>Parafrasear</strong> sin plagio y citar en formato APA."],
                            estd, conexion, secciones, tarea, quiz, filas, cierre, ("8-2", LE.titulo("8-2")), glosario, P)


CR = [("Una publicación sin autor dice: «¡El agua de la llave causa cáncer! Compártelo antes de que lo borren».", "¿Qué criterio falla más claramente?", ["Evidencia: no presenta ninguna prueba", "Actualidad: la fecha es demasiado antigua", "Autoría: la escribió un especialista"], "Además, quiere provocar y nadie responde por ella."),
      ("Un informe del Departamento de Educación de los EE. UU. publicado este año, con tablas de datos y su metodología.", "¿Cómo lo evalúa?", ["Confiable: institución, fecha y evidencia", "Poco confiable: tiene demasiados números", "No confiable: el gobierno nunca informa"], "Cumple autoría, actualidad y evidencia."),
      ("Una página de una marca de colchones explica «la ciencia del sueño» y termina con un botón de compra.", "¿Qué criterio debe hacerle dudar?", ["El propósito: quiere vender un producto", "La autoría: tiene demasiados autores", "La actualidad: se publicó demasiado pronto"], "Puede tener datos ciertos, pero hay que corroborarlos."),
      ("Un artículo de salud de 2009 sobre el tratamiento de una enfermedad.", "¿Qué criterio debe hacerle dudar?", ["La actualidad: en salud, los datos cambian", "El propósito: un artículo siempre quiere vender", "La autoría: un artículo nunca tiene autor"], "Busque una versión reciente."),
      ("Un dato aparece en un blog y en Wikipedia, pero Wikipedia cita ese mismo blog como fuente.", "¿Está corroborado?", ["No: las dos remiten a la misma fuente", "Sí: aparece en dos sitios distintos", "Sí: Wikipedia siempre confirma los datos"], "Las fuentes deben ser independientes."),
      ("Artículo de Rosa Cartagena en <em>Smithsonian Magazine</em> (2020), con fechas, nombres y fuentes históricas.", "¿Cómo lo evalúa?", ["Muy confiable por sus pruebas", "Poco confiable: es de una revista", "No confiable: es de 2020"], "Autora, institución, fecha y evidencia."),
      ("Un video de alguien con un millón de seguidores afirma que una dieta «quema grasa mientras duerme».", "¿Por qué no basta con la cantidad de seguidores?", ["La popularidad no prueba que sea cierto", "Porque un millón de seguidores es poco", "Porque los videos no se pueden citar en APA"], "Popular no es lo mismo que confiable."),
      ("Una noticia de un periódico conocido, con el nombre del periodista, la fecha y declaraciones de dos expertos con nombre.", "¿Qué hace falta para usarla en un trabajo?", ["Nada más: es confiable; se cita en APA", "Que la confirme un video en las redes", "Que no tenga el nombre del periodista"], "Cumple los criterios.")]
ORIG = "Original: «El canal invirtió la corriente del río para alejar las aguas residuales del lago».<br>Versión: "
PL = [(ORIG + "El canal invirtió la corriente del río para alejar las aguas residuales del lago.", ["Plagio: copia sin comillas ni fuente", "Paráfrasis correcta con fuente", "Cita textual correcta con fuente"], "Copia literal sin marcar."),
      (ORIG + "El canal dio vuelta a la corriente del río para apartar las aguas sucias del lago.", ["Plagio: solo cambia algunas palabras", "Paráfrasis correcta con fuente", "Cita textual correcta con fuente"], "Misma estructura y sin fuente."),
      (ORIG + "Para proteger el lago, Chicago hizo que su río corriera en sentido contrario (Lección 7.2).", ["Paráfrasis correcta con fuente", "Plagio: copia sin comillas ni fuente", "Plagio: solo cambia algunas palabras"], "Palabras y estructura propias."),
      ("Original: «La altura no es lo mismo que la salud».<br>Versión: Como concluye el informe del experimento, «la altura no es lo mismo que la salud».", ["Cita textual correcta con fuente", "Plagio: copia sin comillas ni fuente", "Paráfrasis demasiado cercana"], "Comillas y fuente."),
      ("Original: «Las devoluciones aumentaron un 240&nbsp;% después de eliminar las multas».<br>Versión: Al quitar las multas, la cantidad de libros devueltos se multiplicó.", ["Plagio: la idea es ajena y no se cita", "Paráfrasis correcta con fuente", "Cita textual correcta con fuente"], "Las palabras son propias, pero falta la fuente."),
      ("Original: «Sin luz, la planta no fabrica clorofila».<br>Versión: «Sin luz, la planta no fabrica clorofila» (Lección 6.3).", ["Cita textual correcta con fuente", "Plagio: copia sin comillas ni fuente", "Plagio: solo cambia algunas palabras"], "Entre comillas y con fuente."),
      ("Original: «La ciudad bebía su propia agua contaminada».<br>Versión: La ciudad tomaba su misma agua sucia (Lección 7.2).", ["Plagio: paráfrasis demasiado cercana", "Paráfrasis correcta con fuente", "Cita textual correcta con fuente"], "Aunque cita, cambia palabra por palabra: o comillas, o paráfrasis de verdad."),
      ("Original: «Las multas alejaban a las familias de la biblioteca».", ["Muchas familias dejaban de usar la biblioteca por miedo a las deudas (Telli, 2019)", "Las multas apartaban a las familias de la biblioteca (Telli, 2019)", "Las multas alejaban a las familias de la biblioteca"], "Las otras son demasiado cercanas o una copia sin comillas.")]
PLQ = ["¿Qué es la versión?"] * 7 + ["¿Qué versión es una paráfrasis correcta?"]
CIT = [("¿Cuál es la cita dentro del texto correcta para un artículo de Rosa Cartagena de 2020?", ["(Cartagena, 2020)", "(Rosa, 2020)", "(Cartagena, Rosa, Smithsonian)"], "Solo el apellido y el año."),
       ("¿Cuál es la cita correcta para una página del National Park Service sin fecha?", ["(National Park Service, s.&nbsp;f.)", "(National Park Service, 0000)", "(Park, sin fecha, National)"], "Autor institucional y la abreviatura <em>s.&nbsp;f.</em>"),
       ("Dos fuentes confirman el mismo dato. ¿Cómo se citan juntas?", ["(Cartagena, 2020; National Park Service, s.&nbsp;f.)", "(Cartagena y National Park Service, 2020)", "(Cartagena, 2020) y luego (Park) (s.&nbsp;f.)"], "Separadas por punto y coma."),
       ("¿Qué referencia sigue el modelo APA?", ["Cartagena, R. (2020). In Puerto Rico, women won the vote… <em>Smithsonian Magazine</em>. https://…", "<em>Smithsonian Magazine</em>, Rosa Cartagena, «In Puerto Rico, women won the vote…», año 2020", "R. Cartagena — In Puerto Rico, women won the vote… — 2020 — https://… — Smithsonian"], "Autor, fecha, título, revista en cursiva, URL."),
       ("¿En qué orden van estas referencias: National Park Service; Cartagena, R.; Pagán, G.?", ["Cartagena, National Park Service, Pagán", "National Park Service, Cartagena, Pagán", "Pagán, National Park Service, Cartagena"], "Orden alfabético: C, N, P."),
       ("¿Qué significa la sangría francesa?", ["La segunda línea y las siguientes entran más", "La primera línea entra más que las demás", "Todas las líneas van centradas en la página"], "Así el apellido se ve primero."),
       ("¿Dónde va la página en una cita textual de un libro?", ["Al final: (Apellido, año, p.&nbsp;45)", "Al principio: (p.&nbsp;45, Apellido, año)", "En la lista de referencias, nunca en el texto"], "Autor, año y página."),
       ("Consultó cinco fuentes y citó tres. ¿Cuántas van en la lista de referencias?", ["Tres", "Cinco", "Ninguna"], "Solo las que se citan.")]


def tb(t, q): return f'<div class="texto-breve"><p>{t}</p></div><p><strong>{q}</strong></p>'


def practica():
    m1 = [it(tb(t, q), o, e, "Pase las cinco preguntas: autoría, actualidad, propósito, evidencia y corroboración.") for t, q, o, e in CR]
    m2 = [it(tb(t, q), o, e, "¿Hay comillas? ¿Hay fuente? ¿La estructura es propia o copia la del original?") for (t, o, e), q in zip(PL, PLQ)]
    m3 = [it(f"<p><strong>{t}</strong></p>", o, e, "APA: apellido o institución, año (o s.&nbsp;f.), y la lista en orden alfabético.") for t, o, e in CIT]
    mods = [("confiable", "¿Es confiable?", C.om("m1", "Evalúe la fuente.") + '<p class="fuente">Fuentes de ejemplo, salvo el artículo de Smithsonian Magazine.</p>'),
            ("plagio", "¿Cita correcta o plagio?", C.om("m2", "Decida si la versión es plagio, paráfrasis o cita.")),
            ("apa", "La cita en formato APA", C.om("m3", "Elija la forma correcta en APA."))]
    js = C.js_datos("M1", m1) + C.js_datos("M2", m2) + C.js_datos("M3", m3) + 'creaBanco("m1", M1);\ncreaBanco("m2", M2);\ncreaBanco("m3", M3);\n'
    return C.pagina_practica(N, LE.titulo(N), "Tres actividades · los ejercicios cambian cada vez · dos intentos en cada uno", mods, js)


if __name__ == "__main__":
    LE.construye(N, leccion, practica, horas="Unas 3 a 4 horas")
