# -*- coding: utf-8 -*-
"""LearnGED · Artes del lenguaje (español) · Nivel 3 · Lección 8.1 · Proyecto de investigación corto: fuentes, notas y paráfrasis.
Fuente: clases_leng3/clase_8-1.html (GEDparaHispanos) y gramatica/n3-l8-1.html, adaptadas al marco de LearnGED.
Datos del proyecto modelo: Oficina del Censo (Chicago: 503 185 habitantes en 1880 y 1 698 575 en 1900); WTTW, «How Chicago Reversed Its River:
An Animated History» (Distrito Sanitario, 1889; río invertido el 2 de enero de 1900; demanda de Misuri, Missouri v. Illinois, 1906);
Hill, L. (2000), The Chicago River: A natural and unnatural history (mito de la epidemia de 1885; corrección del Chicago Tribune, 29 de septiembre de 2005).
Consultados en noviembre de 2026.
Uso: python3 tools/build_leng3_8_1.py
"""
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_es as LE
from leng_es import C
from build_leng2_7_1 import taller
from build_leng3_6_1 import it

LE.nivel(3)
N = "8-1"
WTTW = "https://www.wttw.com/chicago-river-tour/how-chicago-reversed-river-animated"
MODELO = ["En el siglo XIX, Chicago creció a una velocidad asombrosa: según el censo, pasó de unos 500&#8239;000 habitantes en 1880 a casi 1.7 millones en 1900. Los desechos de esa ciudad, de sus casas y de sus mataderos iban a parar al río Chicago, y el río desembocaba en el lago Michigan, el mismo lago del que la ciudad sacaba el agua para beber. Las enfermedades que se transmiten por el agua, como la fiebre tifoidea, eran una amenaza constante (WTTW, s. f.).",
          "La solución fue tan atrevida como sencilla de explicar: si el río llevaba la suciedad al lago, había que hacer que corriera al revés, lejos del lago y hacia el sistema del río Misisipi. En 1889 se creó el Distrito Sanitario para construir un canal, y el 2 de enero de 1900 se abrió la última presa: desde entonces, el río corre en sentido contrario. El estado de Misuri, preocupado por el agua de San Luis, río abajo, demandó al Distrito Sanitario, pero perdió el caso ante el Tribunal Supremo (WTTW, s. f.).",
          "Muchas páginas de internet repiten que en 1885 murieron 90&#8239;000 personas por una epidemia y que eso provocó la obra. Sin embargo, la investigadora Libby Hill revisó los registros de mortalidad y los periódicos de la época y no encontró esa epidemia; en 1885 no hubo muertes por cólera (Hill, 2000). En 2005, el <em>Chicago Tribune</em> publicó una corrección por haber repetido el dato. La amenaza para el agua sí era real, pero la catástrofe de 1885 es un mito."]


def leccion():
    P = C.Practicas()
    s1 = f"""<p>Si busca en internet «río de Chicago 1885», va a encontrar muchas páginas que dicen que ese año murieron 90&#8239;000 personas de cólera y tifoidea, y que por eso la ciudad invirtió el curso de su río. Es una historia impresionante… y es falsa. Una investigadora revisó los registros de la época y no encontró esas muertes. Esta lección trata de eso: de investigar de verdad, con fuentes que se pueden comprobar, con notas propias y con sus propias palabras. Lo que prepare aquí será la base de su proyecto final en la Lección 8.3.</p>
<h3>Los pasos de una investigación corta</h3>
<ol class="proceso"><li>Escribir una pregunta concreta</li><li>Buscar fuentes: al menos una impresa y una digital</li><li>Comprobar que son confiables</li><li>Tomar notas con la fuente de cada una</li><li>Parafrasear: escribir con sus palabras</li><li>Preparar la lista de fuentes</li></ol>
<p>Todo empieza por la <strong>pregunta de investigación</strong>. Tiene que ser lo bastante concreta para responderla en unas páginas:</p>
{C.tabla("Preguntas de investigación: demasiado amplia, demasiado cerrada y concreta", ["Tipo", "Ejemplo"],
         [["✖️ Demasiado amplia", "«¿Cuál es la historia de Chicago?»"], ["✖️ Demasiado cerrada", "«¿En qué año se invirtió el río?» (se responde con una fecha)"],
          ["✔️ Concreta", "«¿Por qué Chicago invirtió el curso de su río y qué consecuencias tuvo?»"]])}
{P("Pregunta 1", "¿Cuál es la mejor pregunta de investigación?", ["¿Qué ha pasado con la salud de las personas en el mundo durante toda la historia?", "¿En qué año exacto se aprobó en el país la primera vacuna contra la polio?", "¿Cómo cambió la vacuna contra la polio la salud de los niños en los Estados Unidos?"], 2,
   {0: "Es demasiado amplia.", 1: "Se responde con un año."}, "Es <strong>concreta</strong> y pide explicar.")}
{P("Pregunta 2", "«¿Qué es la música?» ¿Qué problema tiene como pregunta de investigación?", ["Se responde con un solo dato, sin investigar", "Es tan amplia que no se puede responder en unas páginas", "Tiene demasiadas palabras técnicas para el lector"], 1,
   {0: "Al contrario: no tiene una sola respuesta.", 2: "No tiene palabras técnicas."}, "Es <strong>demasiado amplia</strong>. Una versión concreta: «¿Cómo llegó la salsa a Chicago?».")}"""

    s2 = f"""<p>Las <strong>fuentes impresas</strong> son libros, periódicos, revistas o folletos en papel (también sus versiones digitales). Las <strong>fuentes digitales</strong> son páginas web, videos, bases de datos o pódcasts. Unas y otras pueden ser buenas o malas. Antes de usar una, hágale cuatro preguntas:</p>
{C.tabla("Cuatro preguntas para saber si una fuente es confiable", ["Pregunta", "Señal de confianza", "Señal de alerta"],
         [["¿Quién lo dice?", "Autor con nombre; institución conocida (gobierno, universidad, museo, medio serio).", "Sin autor; página anónima."],
          ["¿Cómo lo sabe?", "Cita documentos, datos o estudios.", "Afirma sin decir de dónde lo sacó."],
          ["¿Cuándo se publicó?", "Tiene fecha; está al día si el tema cambia.", "Sin fecha o muy antigua para un tema actual."],
          ["¿Para qué existe?", "Informar o enseñar.", "Vender, atraer clics o asustar."]])}
{C.caja("tip", "¿Y Wikipedia?", "<p>Es un buen punto de partida, no un punto de llegada. Lea el artículo para orientarse y después vaya a las fuentes que cita al final. Justamente, el artículo sobre el mito de 1885 cita la investigación de Libby Hill y la corrección que publicó el <em>Chicago Tribune</em>.</p>")}
{P("Fuente 1", "Un video sin autor que dice «la verdad que nadie te cuenta» sobre el río de Chicago. ¿Qué hacer?", ["Confiar en él", "Dudar de él"], 1, {0: "Sin autor, sin fuentes y con un título para atraer clics."}, "<strong>Dudar</strong>: sin autor, sin fuentes y con un título para atraer clics.")}
{P("Fuente 2", "Un libro de una investigadora que cita los registros de mortalidad de 1885. ¿Qué hacer?", ["Confiar en él", "Dudar de él"], 0, {1: "Tiene autora con nombre y dice cómo lo sabe."}, "<strong>Confiar</strong>: autora con nombre que dice cómo lo sabe.")}
{P("Fuente 3", "Una página de una tienda que vende filtros de agua y explica que el agua de la ciudad es peligrosa. ¿Qué hacer?", ["Confiar en ella", "Dudar de ella"], 1, {0: "Su propósito es vender: puede exagerar."}, "<strong>Dudar</strong>: su propósito es vender.")}"""

    mod = "".join(f'<p><span class="num-p" aria-hidden="true">{i}</span>{p}</p>' for i, p in enumerate(MODELO, 1))
    plano = "¿Por qué Chicago invirtió el curso de su río? " + " ".join(re.sub("<[^>]+>", "", p).replace("&#8239;", " ") for p in MODELO)
    s3 = f"""<p>Fíjese en tres cosas: cómo se dice de dónde sale cada dato, cómo se usan palabras propias y cómo se comprobó el mito.</p>
<p>{LE.escuchar(plano, "Escuchar el texto")}</p>
<div class="articulo"><p><strong>¿Por qué Chicago invirtió el curso de su río?</strong></p>{mod}</div>
<p class="fuente">Texto escrito para esta lección con datos comprobados en las fuentes de la lista de la sección 6 y en los censos de 1880 y 1900. Consultados en noviembre de 2026.</p>
{P("Modelo 1", "¿Por qué era peligroso que los desechos llegaran al lago Michigan?", ["Porque el lago se llenaba y se desbordaba sobre las calles", "Porque de ese lago salía el agua que bebía la ciudad", "Porque los barcos ya no podían navegar por el lago"], 1,
   {0: "El texto no dice eso.", 2: "El texto no dice eso."}, "Párrafo 1: el lago era la fuente del <strong>agua potable</strong>.")}
{P("Modelo 2", "¿Cómo se comprobó que la epidemia de 1885 es un mito?", ["Muchas páginas de internet dicen que sí ocurrió", "Un video sin autor explicó que nunca pasó nada", "Una investigadora revisó registros y periódicos y no la encontró"], 2,
   {0: "Muchas páginas pueden repetir el mismo error.", 1: "Un video sin autor no prueba nada."}, "Párrafo 3: se fue a las <strong>fuentes de la época</strong>.")}
{P("Modelo 3", "¿Qué indica «(WTTW, s. f.)» al final del párrafo 2?", ["De qué fuente salen los datos de ese párrafo", "Que el párrafo es una opinión del autor", "Que el dato todavía no está comprobado"], 0,
   {1: "No: es una referencia.", 2: "No: indica de dónde sale."}, "Es la referencia dentro del texto; la entrada completa está en la lista de fuentes.")}"""

    s4 = f"""<p>Una buena nota es <strong>corta</strong>, responde a su pregunta y dice <strong>de dónde sale</strong>. No copie oraciones enteras: anote palabras clave, números y nombres. Si copia una frase exacta porque la va a citar, póngala entre comillas para no confundirla después con sus palabras.</p>
<div class="dos-textos"><div class="texto-breve"><p><strong>Fuente:</strong> WTTW (s. f.)<br><strong>Tema:</strong> la solución</p><ul><li>1889: se crea el Distrito Sanitario</li><li>2 ene. 1900: se abre la última presa → el río corre al revés</li><li>Misuri demanda; gana Chicago en el Tribunal Supremo</li></ul></div>
<div class="texto-breve"><p><strong>Fuente:</strong> Hill (2000)<br><strong>Tema:</strong> el mito de 1885</p><ul><li>No hay registros de 90&#8239;000 muertes</li><li>1885: ninguna muerte por cólera</li><li>El <em>Tribune</em> corrige en 2005</li></ul></div></div>
{P("Nota 1", "Su pregunta es <strong>cuándo y cómo</strong> se invirtió el río. ¿Cuál es la mejor nota del párrafo 2?", ["En 1889 se creó el Distrito Sanitario para construir un canal, y el 2 de enero de 1900 se abrió", "WTTW: 1889 Distrito Sanitario → canal; 2 ene. 1900, última presa abierta → río al revés", "El río de Chicago es muy interesante y su historia tiene mucho que contar"], 1,
   {0: "Copia la oración sin comillas.", 2: "No dice nada útil."}, "Breve, con fechas y con la <strong>fuente</strong>.")}
{P("Nota 2", "¿Qué le falta a esta nota? <em>«1885: ninguna muerte por cólera; no hubo epidemia»</em>.", ["Una oración completa con sujeto y verbo", "Un título más largo para la nota", "La fuente de donde sale el dato"], 2,
   {0: "Las notas no necesitan oraciones completas.", 1: "No hace falta."}, "Sin la fuente no podrá citarla después: (Hill, 2000).")}"""

    s5 = f"""<p><strong>Parafrasear</strong> es decir la idea de otro con sus palabras y con su propia estructura, sin cambiar el sentido, y diciendo de quién es la idea. Cambiar dos o tres palabras de la oración original no es parafrasear: sigue siendo copiar.</p>
{C.tabla("Original, copia disfrazada y paráfrasis", ["Versión", "Texto"],
         [["Original", "«Los desechos de esa ciudad, de sus casas y de sus mataderos iban a parar al río Chicago, y el río desembocaba en el lago Michigan, el mismo lago del que la ciudad sacaba el agua para beber»."],
          ["✖️ Copia disfrazada", "Los residuos de la ciudad, de sus hogares y de sus mataderos llegaban al río Chicago, y el río terminaba en el lago Michigan, el mismo lago del que la ciudad tomaba el agua para tomar."],
          ["✔️ Paráfrasis", "Según WTTW, Chicago se estaba envenenando a sí misma: tiraba la basura al río, el río la llevaba al lago y de ese lago salía el agua que bebía la gente."]])}
<h3>Cinco pasos para parafrasear</h3>
<ol class="pasos"><li>Lea el fragmento hasta entenderlo.</li><li>Tápelo o cierre la página.</li><li>Escriba la idea de memoria, como se la explicaría a un amigo.</li><li>Compare con el original: ¿dice lo mismo?, ¿copió alguna frase?</li><li>Añada la fuente: <em>según…, de acuerdo con…, (Hill, 2000)</em>.</li></ol>
{P("Paráfrasis 1", "Original: <em>«Misuri demandó al Distrito Sanitario, pero perdió el caso ante el Tribunal Supremo»</em>. ¿Cuál es una paráfrasis correcta?", ["Misuri demandó al Distrito Sanitario, pero perdió su caso ante el Tribunal Supremo.", "Según WTTW, el Tribunal Supremo obligó a Chicago a volver a cambiar el curso del río.", "Según WTTW, Misuri llevó el asunto a los tribunales, pero el Tribunal Supremo no le dio la razón."], 2,
   {0: "Es una copia: solo cambia una palabra.", 1: "Cambia el sentido: Chicago ganó."}, "Mismo sentido, otras palabras y otra estructura, <strong>con la fuente</strong>.")}
{P("Paráfrasis 2", "Original: <em>«En 1885 no hubo muertes por cólera»</em>. ¿Cuál <strong>cambia el sentido</strong>?", ["Según Hill, el cólera no mató a nadie en Chicago en 1885.", "En 1885 murieron muy pocas personas de cólera.", "De acuerdo con Hill, ese año no se registró ninguna muerte por cólera."], 1,
   {0: "Dice lo mismo con otras palabras.", 2: "Dice lo mismo con otras palabras."}, "«Muy pocas» no es lo mismo que «ninguna».")}
{C.caja("tip", "Si tiene con quién practicar", "<p>«Dígalo con sus palabras». Uno lee en voz alta un párrafo de una noticia. El otro lo explica sin mirar. Después comparan con el original: ¿se cambió el sentido?, ¿se repitió alguna frase igual?</p>")}"""

    s6 = f"""<p>Al final de su trabajo va la <strong>lista de fuentes</strong>, en orden alfabético por el apellido del autor (o por el nombre de la institución, si no hay autor). En este curso usamos un formato sencillo, basado en el de la APA:</p>
{C.tabla("Formato de la lista de fuentes por tipo", ["Tipo", "Orden de los elementos"],
         [["Libro (impreso)", "Apellido, Inicial. (Año). <em>Título en cursiva</em>. Editorial."],
          ["Página web (digital)", "Autor o institución. (Año o s. f.). <em>Título de la página en cursiva</em>. Nombre del sitio. Dirección web"],
          ["Artículo de periódico", "Apellido, Inicial. (Año, día de mes). Título del artículo. <em>Nombre del periódico</em>."]])}
<p><strong>s. f.</strong> significa «sin fecha». Dentro del texto basta con poner el autor y el año entre paréntesis: (Hill, 2000), (WTTW, s. f.).</p>
<h3>Fuentes del proyecto modelo</h3>
<div class="texto-breve lista-fuentes"><p>Hill, L. (2000). <em>The Chicago River: A natural and unnatural history</em>. Lake Claremont Press.</p>
<p>WTTW. (s. f.). <em>How Chicago reversed its river: An animated history</em>. The Chicago Tour with Geoffrey Baer. <a href="{WTTW}" target="_blank" rel="noopener">{WTTW}</a></p></div>
{C.caja("tip", "Fuentes en inglés", "<p>Una fuente en inglés se cita con su título original, sin traducirlo. La primera fuente es impresa (un libro) y la segunda es digital (una página web): el proyecto cumple la regla de usar las dos clases.</p>")}
{P("Lista 1", "¿Qué entrada de libro está bien hecha?", ["<em>The Chicago River</em>, Libby Hill, Lake Claremont Press, en el año 2000.", "Hill, L. (2000). <em>The Chicago River: A natural and unnatural history</em>. Lake Claremont Press.", "Lake Claremont Press. (2000). Hill, L. <em>The Chicago River</em>."], 1,
   {0: "El orden no es el del formato.", 2: "La editorial no va primero."}, "Autor, año, título en cursiva y editorial, en ese orden.")}
{P("Lista 2", "En una entrada de página web sin fecha, ¿qué se escribe en lugar del año?", ["(sin año, no se sabe)", "(2026), el año en que la leí", "(s. f.)"], 2,
   {0: "Se usa una abreviatura.", 1: "No: el año es el de publicación."}, "<strong>(s. f.)</strong>: «sin fecha».")}"""

    s7 = f"""<p>Elija un tema que le interese y que pueda usar en su proyecto final (Lección 8.3). Algunas ideas: la historia de su barrio · un invento que cambió el trabajo · una enfermedad y cómo se previene · un personaje latino de la historia de los Estados Unidos · el origen de una comida de su país.</p>
<p>Busque dos fuentes: una <strong>impresa</strong> (un libro o un periódico de la biblioteca, o su versión digital) y una <strong>digital</strong> (una página de una institución confiable). La Biblioteca Pública de Chicago presta libros y da acceso gratis a bases de datos con su tarjeta.</p>
{taller("3-8-1", "Su investigación corta", "Mi pregunta: ¿…? · Nota 1 (fuente: …): … · Nota 2 (fuente: …): … · Nota 3 (fuente: …): … · Mi paráfrasis: Según …, … · Lista de fuentes: …", 5, 80,
        ["según", "de acuerdo con", "s. f."],
        ["Mi pregunta es concreta: no es demasiado amplia ni se responde con un dato.", "Tengo una fuente impresa y una digital, las dos confiables.", "Tengo tres notas breves, cada una con su fuente.", "Mi paráfrasis cambia las palabras y la estructura sin cambiar el sentido.", "Mi lista de fuentes está en orden alfabético y con el formato correcto."])}
<h3>Rúbrica: así se evaluará su investigación</h3>
{C.tabla("Rúbrica de la investigación corta: cuatro criterios en cuatro niveles", ["Criterio", "4 · Excelente", "3 · Bien", "2 · En camino", "1 · Inicial"],
         [["Fuentes impresas y digitales", "Una impresa y una digital, las dos confiables", "Dos fuentes confiables del mismo tipo", "Una fuente confiable", "Fuentes dudosas o ninguna"],
          ["Notas pertinentes", "Tres notas breves, ligadas a la pregunta y con su fuente", "Notas útiles; a alguna le falta la fuente", "Notas copiadas o fuera del tema", "Sin notas"],
          ["Paráfrasis sin copiar", "Palabras y estructura propias, mismo sentido, con la fuente", "Propia, con alguna frase muy parecida", "Cambia solo algunas palabras", "Copia el original"],
          ["Lista de fuentes", "Completa, en orden y con el formato correcto", "Completa, con errores de formato", "Incompleta", "No hay lista"]])}
<p><strong>Total:</strong> 16 puntos.</p>"""

    secciones = [("s1", "Los pasos de una investigación corta", s1), ("s2", "Fuentes impresas y digitales: ¿son confiables?", s2), ("s3", "Proyecto modelo: el río que corre al revés", s3),
                 ("s4", "Tomar notas", s4), ("s5", "Parafrasear sin copiar", s5), ("s6", "La lista de fuentes", s6), ("s7", "Taller: su investigación corta", s7)]
    tarea = [("Su paráfrasis.", "Entregue su paráfrasis y su fuente en formato de lista, o compártalas en el foro del curso."),
             ("La de un compañero.", "Revise la de un compañero: ¿se entiende sin leer el original?, ¿dice de dónde sale?"),
             ("Caza un mito.", "Busque una «noticia» que circule por redes sociales y compruebe con dos fuentes confiables si es verdad.")]
    quiz = [
        ("¿Cuál es el primer paso de una investigación corta?", ["Escribir una pregunta concreta", "Preparar la lista de fuentes", "Copiar los párrafos más útiles"], 0, {1: "Es el último.", 2: "No se copia."}, "Una <strong>pregunta concreta</strong>."),
        ("¿Cuál es una fuente <strong>impresa</strong>?", ["Un libro de la biblioteca", "Un video de una página web", "Un pódcast de historia"], 0, {1: "Es digital.", 2: "Es digital."}, "Un <strong>libro</strong>."),
        ("¿Qué señal indica que una fuente es <strong>poco confiable</strong>?", ["No dice quién la escribió ni de dónde saca los datos", "Es una página de una universidad con fecha reciente", "Cita documentos de un archivo público de la época"], 0, {1: "Es una señal de confianza.", 2: "Es una señal de confianza."}, "Sin <strong>autor</strong> y sin <strong>fuentes</strong>."),
        ("¿Cómo conviene usar Wikipedia en una investigación?", ["Como punto de partida, para llegar a las fuentes que cita", "Como única fuente, porque la escribe mucha gente", "No se puede usar nunca para nada"], 0, {1: "No basta.", 2: "Sirve para orientarse."}, "Como <strong>punto de partida</strong>."),
        ("Según el proyecto modelo, ¿cuándo empezó el río a correr al revés?", ["El 2 de enero de 1900", "En el verano de 1885", "En 1889, al crearse el Distrito"], 0, {1: "1885 es el año del mito.", 2: "En 1889 se creó el Distrito."}, "El <strong>2 de enero de 1900</strong>."),
        ("¿Qué demostró Libby Hill sobre la epidemia de 1885?", ["Que no hay registros de esas muertes: es un mito", "Que murieron exactamente 90&#8239;000 personas", "Que la epidemia fue de gripe y no de cólera"], 0, {1: "Eso es el mito.", 2: "No hubo esa epidemia."}, "Es un <strong>mito</strong>."),
        ("¿Qué es una buena nota de investigación?", ["Breve, con palabras clave, ligada a la pregunta y con la fuente", "Una copia exacta del párrafo más largo de la fuente", "Un resumen de todo lo que se sabe sobre el tema"], 0, {1: "Eso es copiar.", 2: "Es demasiado."}, "<strong>Breve</strong> y con la <strong>fuente</strong>."),
        ("¿Qué es una <strong>copia disfrazada</strong>?", ["Cambiar solo algunas palabras y dejar la misma estructura", "Escribir la idea con palabras y estructura propias", "Citar entre comillas las palabras exactas"], 0, {1: "Eso es parafrasear.", 2: "Eso es citar."}, "Cambiar solo <strong>algunas palabras</strong>."),
        ("¿Qué paso ayuda a no copiar al parafrasear?", ["Tapar el original y escribir la idea de memoria", "Cambiar cada palabra por un sinónimo del diccionario", "Copiar la oración y cambiar el orden de dos palabras"], 0, {1: "Sigue siendo copia.", 2: "Sigue siendo copia."}, "<strong>Tapar</strong> el original."),
        ("¿Qué significa «s. f.» en una lista de fuentes?", ["Sin fecha", "Sin fuente", "Según la fuente"], 0, {1: "No.", 2: "No."}, "<strong>Sin fecha</strong>."),
        ("¿Cómo se ordenan las entradas de la lista de fuentes?", ["En orden alfabético por el apellido del autor", "En el orden en que se encontraron", "De la más reciente a la más antigua"], 0, {1: "No.", 2: "No."}, "Por <strong>apellido</strong>, en orden alfabético."),
        ("¿Cómo se cita dentro del texto el libro de Libby Hill del año 2000?", ["(Hill, 2000)", "(Libby, 2000)", "(2000, Hill, libro)"], 0, {1: "Va el apellido.", 2: "Primero el apellido."}, "<strong>(Hill, 2000)</strong>."),
    ]
    filas = [
        ("Pregunta y fuentes", "Escribo una pregunta concreta y elijo fuentes confiables de los dos tipos.", "Mi pregunta es buena, pero dudo con las fuentes.", "No sé si una fuente es confiable (<a href=\"#s2\">repase la sección 2</a>)."),
        ("Notas", "Tomo notas breves, ligadas a mi pregunta y con su fuente.", "A veces olvido anotar la fuente.", "Copio párrafos enteros (<a href=\"#s4\">repase la sección 4</a>)."),
        ("Paráfrasis", "Parafraseo con palabras y estructura propias, sin cambiar el sentido.", "A veces me quedo muy cerca del original.", "Solo cambio algunas palabras (<a href=\"#s5\">repase la sección 5</a>)."),
        ("Lista de fuentes", "Hago la lista en orden y con el formato correcto.", "Tengo la lista, con errores de formato.", "No sé hacerla (<a href=\"#s6\">repase la sección 6</a>)."),
    ]
    cierre = "<p>Ya sabe investigar: pregunta concreta, fuentes confiables, notas, paráfrasis y lista de fuentes. En la próxima lección practicará las <strong>discusiones colegiadas</strong> y la comprensión auditiva.</p>"
    glosario = [("Pregunta de investigación", "Pregunta concreta que guía la búsqueda de información."), ("Fuente impresa", "Libro, periódico, revista o folleto en papel (o su versión digital)."),
                ("Fuente digital", "Página web, video, base de datos o pódcast."), ("Paráfrasis", "La idea de otro con palabras y estructura propias, con su fuente."),
                ("Copia disfrazada", "Texto que cambia solo algunas palabras del original."), ("Mito", "Historia que mucha gente repite, pero que no se puede comprobar o es falsa.")]
    conexion = ("<p>En la 7.3 citó y parafraseó una fuente dada. Hoy busca usted las fuentes. Lo que prepare aquí lo usará en el proyecto final de la Lección 8.3.</p>"
                "<p><strong>Lo que necesita:</strong> su cuaderno, acceso a internet y, si puede, su tarjeta de la biblioteca.</p>")
    estd = LE.estandares(["W.1", "W.3"], base=["R.8.3", "R.7.4"], fund=[])
    return C.pagina_leccion(N, LE.titulo(N), "Pregunte, compruebe y dígalo con sus palabras.", ["Investigación", "Fuentes"],
                            ["<strong>Escribir</strong> una pregunta de investigación concreta.", "<strong>Evaluar</strong> si una fuente impresa o digital es confiable.",
                             "<strong>Tomar notas</strong> y parafrasear sin copiar.", "<strong>Preparar</strong> una lista de fuentes con un formato sencillo."],
                            estd, conexion, secciones, tarea, quiz, filas, cierre, ("8-2", LE.titulo("8-2")), glosario, P)


PA = [("El canal tardó ocho años en construirse y en la obra trabajaron miles de obreros.", "Hicieron falta miles de trabajadores y casi ocho años de obra para terminar el canal.", "El canal demoró ocho años en construirse y en la obra laboraron miles de obreros.", "El canal se construyó en ocho meses con unos pocos obreros."),
      ("La biblioteca presta computadoras portátiles a los vecinos que tienen tarjeta.", "Con la tarjeta de la biblioteca, cualquier vecino puede llevarse prestada una computadora portátil.", "La biblioteca presta laptops a los residentes que tienen su tarjeta de usuario.", "La biblioteca vende computadoras portátiles baratas a los vecinos que las necesitan."),
      ("El agua hierve a una temperatura más baja en las montañas que al nivel del mar.", "En lo alto de una montaña, el agua empieza a hervir antes de llegar a la temperatura que necesita en la costa.", "El agua hierve a una temperatura menor arriba en las montañas que al nivel del océano.", "El agua hierve a una temperatura más alta en las montañas que en la costa, porque hace más frío."),
      ("Muchos trabajadores agrícolas migraban cada temporada siguiendo las cosechas.", "Cada temporada, una gran parte de los jornaleros del campo se mudaba adonde hubiera cosecha.", "Muchos obreros agrícolas emigraban cada estación del año persiguiendo las cosechas.", "Los trabajadores agrícolas vivían siempre en el mismo lugar durante todo el año."),
      ("La vacuna no cura la enfermedad, sino que ayuda a prevenirla.", "Una vacuna sirve para no enfermarse, no para sanar a quien ya está enfermo.", "La vacuna no sana la enfermedad, sino que ayuda a evitarla antes de que llegue.", "La vacuna cura la enfermedad en muy pocos días a quien ya la tiene y está enfermo."),
      ("El diploma de secundaria abre la puerta a programas de formación técnica.", "Tener el diploma permite entrar en muchos programas que preparan para un oficio.", "El diploma de secundaria abre las puertas a muchos programas de capacitación técnica.", "Sin el diploma de secundaria no existe ninguna forma de aprender un oficio en este país."),
      ("Las abejas polinizan una gran parte de los cultivos que comemos.", "Buena parte de lo que se cultiva para comer depende de que las abejas lleven el polen de flor en flor.", "Las abejas polinizan una gran porción de las cosechas que consumimos todos los días.", "Las abejas se comen una gran parte de los cultivos que crecen en los campos del país."),
      ("En 1900, la población de Chicago se acercaba a 1.7 millones de habitantes.", "Al empezar el siglo XX, en Chicago vivían casi 1.7 millones de personas.", "En 1900, los habitantes de Chicago se acercaban a 1.7 millones de personas.", "En 1900, Chicago ya tenía más de 3 millones de habitantes.")]
NO = [("Hill (2000)", "La investigadora revisó los registros de mortalidad y los periódicos de 1885 y no encontró ninguna epidemia de cólera ni de tifoidea que causara miles de muertes.", "¿Es verdad la epidemia de 1885?", "Hill (2000): revisó registros y periódicos de 1885 → no hubo epidemia masiva", "La investigadora revisó los registros de mortalidad y los periódicos de 1885 y no encontró", "Hill (2000): las investigadoras trabajan muchas horas en las bibliotecas"),
      ("WTTW (s. f.)", "El estado de Misuri, preocupado por el agua de San Luis, río abajo, demandó al Distrito Sanitario, pero perdió el caso ante el Tribunal Supremo.", "¿Qué consecuencias tuvo invertir el río?", "WTTW (s. f.): Misuri demandó al Distrito Sanitario; ganó Chicago en el Tribunal Supremo", "El estado de Misuri, preocupado por el agua de San Luis, río abajo, demandó al", "WTTW (s. f.): San Luis está en el estado de Misuri, a orillas del Misisipi"),
      ("BLS (2024)", "En 2024, el ingreso semanal mediano fue de 738 dólares sin diploma y de 930 dólares con diploma de secundaria o GED.", "¿Cuánto cambia el ingreso con el diploma?", "BLS (2024): mediana semanal 738 dólares sin diploma, 930 con diploma → +192", "En 2024, el ingreso semanal mediano fue de 738 dólares sin diploma y de 930", "BLS (2024): la oficina publica sus datos en internet todos los años"),
      ("Archivo de fuentes", "La Orden Ejecutiva 8802 se firmó el 25 de junio de 1941, seis días antes de la fecha anunciada para la marcha sobre Washington.", "¿Por qué firmó Roosevelt la Orden 8802?", "Archivo: Orden 8802 firmada el 25 jun. 1941, 6 días antes de la marcha anunciada", "La Orden Ejecutiva 8802 se firmó el 25 de junio de 1941, seis días antes de la fecha", "Archivo: Roosevelt fue presidente de los Estados Unidos durante doce años"),
      ("CDC (2018)", "En 2015, casi tres de cada cuatro estudiantes de secundaria dormían menos de 8 horas en las noches de escuela.", "¿Duermen lo suficiente los adolescentes?", "CDC (2018): en 2015, casi 3 de cada 4 de secundaria → menos de 8 h por noche", "En 2015, casi tres de cada cuatro estudiantes de secundaria dormían menos de 8 horas en", "CDC (2018): los CDC tienen su sede central en la ciudad de Atlanta"),
      ("Lección 7.2", "Sin luz, la planta no fabrica clorofila, así que sus hojas salen pálidas o amarillentas.", "¿Cómo afecta la falta de luz a una planta?", "Lección 7.2: sin luz → no hay clorofila → hojas pálidas o amarillentas", "Sin luz, la planta no fabrica clorofila, así que sus hojas salen pálidas o", "Lección 7.2: los frijoles se comen en muchos países de América Latina")]
LI = [("¿Qué entrada de libro está bien hecha?", "Cisneros, S. (1984). <em>The house on Mango Street</em>. Arte Público Press.", "Sandra Cisneros. <em>The house on Mango Street</em>. Arte Público Press, 1984.", "Cisneros, S. <em>The house on Mango Street</em>. (Arte Público Press, 1984).", "Apellido, inicial, año entre paréntesis, título en cursiva y editorial."),
      ("¿Qué entrada de libro está bien hecha?", "García Márquez, G. (1967). <em>Cien años de soledad</em>. Editorial Sudamericana.", "García Márquez, Gabriel, <em>Cien años de soledad</em>, 1967, Sudamericana.", "(1967). García Márquez, G. <em>Cien años de soledad</em>. Editorial Sudamericana.", "El año va después del autor, no al principio."),
      ("¿Qué entrada de página web está bien hecha?", "LearnGED. (2026). <em>Archivo de fuentes</em>. https://www.learnged.com/es/estudios-sociales/fuentes/", "<em>Archivo de fuentes</em>. https://www.learnged.com/es/estudios-sociales/fuentes/ LearnGED.", "https://www.learnged.com/es/estudios-sociales/fuentes/ (LearnGED, Archivo de fuentes, 2026).", "Institución, año, título en cursiva y dirección, en ese orden."),
      ("¿Qué entrada de página web sin fecha está bien hecha?", f"WTTW. (s. f.). <em>How Chicago reversed its river: An animated history</em>. The Chicago Tour with Geoffrey Baer. {WTTW}", f"WTTW. (2026, leída hoy). <em>How Chicago reversed its river</em>. {WTTW}", f"WTTW. <em>Cómo Chicago invirtió su río</em> (traducción mía). {WTTW}", "«s. f.» si no hay fecha; el título va en su idioma original."),
      ("En la lista de fuentes, ¿cuál va primero?", "Allende, I. (1982). <em>La casa de los espíritus</em>. Plaza &amp; Janés.", "Cisneros, S. (1984). <em>The house on Mango Street</em>. Arte Público Press.", "García Márquez, G. (1967). <em>Cien años de soledad</em>. Editorial Sudamericana.", "Orden alfabético por apellido: Allende, Cisneros, García Márquez."),
      ("¿Cómo se cita dentro del texto el libro de Libby Hill del año 2000?", "(Hill, 2000)", "(Libby, 2000)", "(2000, Hill, libro)", "Apellido y año entre paréntesis."),
      ("¿Qué le falta a esta entrada? <em class=\"sin-cursiva\">Hill, L. (2000). The Chicago River: A natural and unnatural history. Lake Claremont Press.</em>", "La cursiva en el título del libro", "El nombre completo de la autora", "La dirección de una página web", "El título de un libro va en cursiva."),
      ("Una fuente no tiene autor con nombre. ¿Qué se escribe en su lugar?", "El nombre de la institución que la publica", "La palabra «Anónimo» en mayúsculas", "Su propio nombre como investigador", "Por ejemplo: «Oficina del Censo de los Estados Unidos. (2021)…».")]


def tb(x):
    return f'<div class="texto-breve"><p>{x}</p></div>'


def practica():
    m1 = [it(tb(f"<strong>Original:</strong> «{o}»") + "<p><strong>¿Cuál es una paráfrasis correcta?</strong></p>", [p, c, s],
             f"Cambia las palabras y la forma de la oración sin cambiar el sentido. «{c}» solo cambia algunas palabras: es copia disfrazada. La otra cambia lo que dice el original.",
             "¿Esa opción solo cambió algunas palabras y dejó la misma oración? ¿O cambió lo que dice el original?") for o, p, c, s in PA]
    m2 = [it(tb(f"<strong>Fuente: {f}.</strong> «{fr}»") + f'<p class="rel"><strong>Su pregunta:</strong> {q}</p><p><strong>¿Cuál es la mejor nota?</strong></p>', [b, c, d],
             "Breve, con palabras clave, ligada a su pregunta y con la fuente. La otra copia sin comillas; la tercera no responde a la pregunta.",
             "Una buena nota es breve, responde a su pregunta y dice de dónde sale. ¿Esa opción copia o se sale del tema?") for f, fr, q, b, c, d in NO]
    m3 = [it(f"<p><strong>{q}</strong></p>", [a, b, c], n, "Recuerde el orden: autor (o institución), año entre paréntesis, título en cursiva, editorial o sitio, y la dirección si es digital.") for q, a, b, c, n in LI]
    mods = [("parafrasis", "Paráfrasis o copia", C.om("m1", "Lea el original y elija la paráfrasis correcta.") + '<p class="fuente">Oraciones creadas para practicar.</p>'),
            ("nota", "La mejor nota", C.om("m2", "Lea el fragmento y su pregunta. Elija la mejor nota.")),
            ("lista", "La lista de fuentes", C.om("m3", "Elija la entrada o la respuesta correcta."))]
    js = C.js_datos("M1", m1) + C.js_datos("M2", m2) + C.js_datos("M3", m3) + 'creaBanco("m1", M1);\ncreaBanco("m2", M2);\ncreaBanco("m3", M3);\n'
    return C.pagina_practica(N, LE.titulo(N), "Tres actividades · los ejercicios cambian cada vez · dos intentos en cada uno", mods, js)


if __name__ == "__main__":
    LE.construye(N, leccion, practica, horas="Unas 3 a 4 horas")
