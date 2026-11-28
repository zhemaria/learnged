# -*- coding: utf-8 -*-
"""LearnGED · Artes del lenguaje (español) · Nivel 4 · Lección 4.3 · Punto de vista y técnicas de persuasión.
Fuente: clases_leng4/clase_4-3.html (GEDparaHispanos) y gramatica/n4-l4-3.html, adaptadas al marco de LearnGED.
La carta al editor, su autora, la biblioteca y los datos son inventados para la lección.
Uso: python3 tools/build_leng4_4_3.py
"""
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_es as LE
from leng_es import C
from build_leng2_7_1 import taller
from build_leng3_6_1 import it

LE.nivel(4)
N = "4-3"


def LO(x): return f'<span class="sb sb-s" data-t="lógica">{x}</span>'
def EM(x): return f'<span class="sb sb-a" data-t="emoción">{x}</span>'
def AU(x, t="autoridad"): return f'<span class="sb sb-v" data-t="{t}">{x}</span>'


CARTA = [AU("Trabajo como enfermera de lunes a sábado, en turnos de doce horas") + ". Como yo, muchos vecinos de nuestro barrio solo tienen libre el domingo. Y el domingo, la biblioteca está cerrada.",
         LO("Según el informe anual de la propia biblioteca, el 60&nbsp;% de las sugerencias de los usuarios pide horarios de fin de semana") + ". " + LO("La biblioteca de un barrio vecino abrió los domingos el año pasado y sus visitas aumentaron un 25&nbsp;%") + ".",
         EM("Hace un mes, mi hija de nueve años lloró porque no pudo terminar su tarea: en casa no tenemos internet, y la computadora de la biblioteca era su única opción. ¿Cuántos niños más tienen que quedarse atrás?"),
         "La directora de la biblioteca me explicó que abrir los domingos cuesta dinero. " + AU("Lo entiendo", "credibilidad: reconoce la objeción") + ". Pero " + AU("un bibliotecario jubilado que trabajó treinta años en el sistema") + " " + LO("propone abrir solo de doce a cinco y con ayuda de voluntarios") + ".",
         EM("Nuestra biblioteca no es un edificio: es la puerta de nuestros hijos al futuro") + ". Pido al concejo municipal que la abra los domingos."]


def leccion():
    P = C.Practicas()
    s1 = f"""<p>Cada día alguien intenta convencerle: un anuncio, un político, un vendedor, una publicación en las redes, un vecino. En el Nivel 3 aprendió a buscar las razones y la evidencia de un argumento. En esta lección se pregunta <strong>cómo</strong> le intenta convencer el autor y <strong>desde dónde</strong> habla. Es la base de la respuesta extendida del GED, donde tendrá que decidir cuál de dos textos argumenta mejor.</p>
<p>El punto de vista de un autor en un texto informativo o argumentativo tiene cuatro partes:</p>
{C.tabla("Cuatro partes del punto de vista del autor con preguntas guía", ["Parte", "Pregunta"],
         [["Postura", "¿Está a favor o en contra? ¿De qué?"], ["Perspectiva", "¿Desde dónde habla? ¿Como madre, como empresario, como médico, como víctima, como experto?"],
          ["Propósito", "¿Qué quiere que el lector piense o haga?"], ["Selección", "¿Qué datos muestra y cuáles no menciona?"]])}
{C.caja("tip", "Autor y narrador", "<p>En un cuento, quien cuenta la historia (el narrador) no es necesariamente el autor: puede ser un personaje en primera persona, con sus propios prejuicios. En un texto argumentativo, en cambio, el punto de vista es el del autor, que firma lo que defiende.</p>")}
{P("Punto de vista 1", "«Como dueño de una panadería del barrio desde hace quince años, les pido que voten en contra del nuevo supermercado». ¿Qué parte del punto de vista aparece en «como dueño de una panadería»?", ["La postura", "La perspectiva", "La selección"], 1,
   {0: "La postura es estar en contra del supermercado.", 2: "La selección son los datos que elige."}, "Dice <strong>desde dónde</strong> habla.")}"""

    s2 = f"""<p>Desde la antigua Grecia se distinguen tres maneras de convencer. Sus nombres clásicos son <em>logos</em>, <em>pathos</em> y <em>ethos</em>; puede encontrarlos así en otros materiales.</p>
{C.tabla("Las tres apelaciones de la persuasión con sus herramientas y ejemplos", ["Apelación", "Convence con…", "Ejemplo"],
         [["A la lógica (<em>logos</em>)", "Datos, estadísticas, hechos, razonamientos de causa y efecto.", "«El 60&nbsp;% de los usuarios pide horario de fin de semana»."],
          ["A la emoción (<em>pathos</em>)", "Historias personales, imágenes, palabras cargadas, preguntas que conmueven.", "«Mi hija lloró porque no pudo terminar su tarea»."],
          ["A la autoridad o la credibilidad (<em>ethos</em>)", "La experiencia del autor, la opinión de expertos, la honestidad al reconocer lo que no le favorece.", "«Como enfermera con veinte años de experiencia…»."]])}
{C.caja("ojo", "Ninguna es mala por sí misma", "<p>Los mejores textos combinan las tres. El problema aparece cuando una sustituye a las demás: emoción sin datos, datos sin fuente o un «experto» que no lo es.</p>")}
{P("Apelación 1", "«Como mecánico con veinticinco años de oficio, les aseguro que ese repuesto no sirve». ¿Qué apelación usa?", ["A la lógica", "A la emoción", "A la autoridad"], 2,
   {0: "No da datos.", 1: "No busca conmover."}, "La <strong>experiencia</strong> del autor.")}"""

    mod = "".join(f'<p><span class="num-p" aria-hidden="true">{i}</span>{p}</p>' for i, p in enumerate(CARTA, 1))
    plano = "Que la biblioteca abra los domingos. " + " ".join(re.sub("<[^>]+>", "", p).replace("&nbsp;", " ") for p in CARTA)
    s3 = f"""<p>Lea la carta. Para cada párrafo, decida qué apelación usa la autora. Después pulse <strong>Mostrar las apelaciones</strong> y compare.</p>
<p>{LE.escuchar(plano, "Escuchar la carta")} <button type="button" class="btn-sec" id="btn-43" aria-pressed="false">Mostrar las apelaciones</button></p>
<div class="articulo lectura-sub" id="carta-43"><p><strong>Que la biblioteca abra los domingos</strong></p>{mod}</div>
<p class="leyenda-partes" id="ley-43"><span class="ley-s">Lógica (continuo)</span><span class="ley-a">Emoción (rayas)</span><span class="ley-v">Autoridad o credibilidad (puntos)</span></p>
<p class="fuente">Carta escrita para esta lección; la autora, la biblioteca y los datos son de ejemplo.</p>
<script>(function(){{var b=document.getElementById("btn-43"),t=document.getElementById("carta-43"),l=document.getElementById("ley-43");b.addEventListener("click",function(){{var on=t.classList.toggle("sub-on");l.classList.toggle("ver",on);b.setAttribute("aria-pressed",on?"true":"false");b.textContent=on?"Ocultar las marcas":"Mostrar las apelaciones";}});}})();</script>
{P("Carta 1", "¿Qué apelación usa sobre todo el párrafo 3?", ["A la emoción", "A la lógica", "A la autoridad"], 0,
   {1: "No hay datos: hay una historia.", 2: "No habla de experiencia ni de expertos."}, "Una historia personal y una pregunta que conmueve.")}
{P("Carta 2", "¿Por qué «Lo entiendo», en el párrafo 4, da credibilidad a la autora?", ["Porque cita un dato con su fuente", "Porque reconoce la objeción del costo", "Porque cuenta una historia triste"], 1,
   {0: "No hay dato en esa frase.", 2: "La historia está en el párrafo 3."}, "Reconocer lo que no le favorece la hace más <strong>creíble</strong>.")}"""

    s4 = f"""<p>Además de las tres apelaciones, los textos persuasivos usan técnicas concretas. Algunas son legítimas; otras rozan la manipulación, y en la Lección 5.1 las estudiará como falacias.</p>
{C.tabla("Técnicas de persuasión con un ejemplo y si son legítimas o problemáticas", ["Técnica", "Ejemplo", "¿Cuidado?"],
         [["Testimonio", "«Mi hija lloró porque no pudo terminar la tarea».", "Legítimo si representa un problema real; débil si es el único apoyo."],
          ["Llamada a la acción", "«Pido al concejo que la abra».", "Legítima: dice qué se quiere."],
          ["Palabras cargadas", "«Una decisión vergonzosa».", "Cuidado: juzgan sin demostrar (Lección 2.3)."],
          ["«Todos lo hacen»", "«Todo el barrio está de acuerdo».", "Problemática: que muchos lo piensen no lo hace verdad."],
          ["Miedo", "«Si no abren, nuestros hijos fracasarán».", "Problemática si exagera las consecuencias."],
          ["Reconocer la objeción", "«Cuesta dinero. Lo entiendo. Pero…»", "Muy eficaz: da credibilidad."]])}
{P("Técnica 1", "«Nueve de cada diez vecinos ya firmaron. ¿A qué espera usted?» ¿Qué técnica usa?", ["Reconocer la objeción", "Llamada a la acción con datos y fuente", "«Todos lo hacen»"], 2,
   {0: "No reconoce ninguna postura contraria.", 1: "No da fuente ni razones."}, "Que muchos firmen no prueba que tengan razón.")}"""

    s5 = f"""<p>Para valorar si un texto persuasivo es eficaz, no basta con que le guste: aplique estos criterios.</p>
<ul><li><strong>Equilibrio:</strong> ¿combina lógica, emoción y credibilidad, o depende de una sola?</li><li><strong>Fuentes:</strong> ¿los datos dicen de dónde salen?</li>
<li><strong>Proporción:</strong> ¿la emoción acompaña a los hechos o los reemplaza? ¿Exagera?</li><li><strong>Objeciones:</strong> ¿reconoce y responde a quien piensa distinto?</li>
<li><strong>Lo que omite:</strong> ¿hay algo importante que no dice?</li></ul>
<p>Aplicados a la carta de la sección 3: está equilibrada (las tres apelaciones), cita la fuente del 60&nbsp;% (el informe de la biblioteca), la emoción es proporcionada y reconoce la objeción del costo. Sus puntos débiles: el 25&nbsp;% del barrio vecino no dice de dónde sale, y no explica quiénes serían los voluntarios ni cuánto costaría el plan.</p>
<p>Compárela con esta versión, escrita para la lección:</p>
<div class="texto-breve"><p>«¡Es una vergüenza que la biblioteca cierre los domingos! Todo el barrio está furioso. Si no la abren, nuestros hijos fracasarán en la escuela. ¿Es que a nadie le importan los niños?».</p></div>
{P("Eficacia 1", "¿Por qué la versión breve convence menos que la carta?", ["Porque es más corta que la carta", "Porque solo usa emoción, exagera y no da datos", "Porque pide algo distinto que la carta"], 1,
   {0: "La longitud no decide.", 2: "Pide lo mismo."}, "Palabras cargadas, «todos lo hacen» y miedo, <strong>sin datos</strong>.")}
{C.caja("tip", "Si tiene con quién practicar: «¿Cómo me convence?»", "<p>Elijan juntos un anuncio de televisión o de internet. Cada uno dice qué apelación usa y si funciona con él, y por qué.</p>")}"""

    s6 = f"""<p>Elija un texto persuasivo: un anuncio, una carta al editor, un discurso, una publicación en las redes o la versión débil de la sección 5. Escriba un párrafo de 5 a 7 oraciones que:</p>
<ul><li>identifique el punto de vista del autor (postura y perspectiva);</li><li>analice una técnica o apelación con su cita;</li><li>valore la eficacia con al menos dos de los criterios de la sección 5.</li></ul>
{taller("4-4-3", "Mi análisis de un texto persuasivo", "El autor está a favor de… y habla como… Usa una apelación a… en «…». El texto es (poco) eficaz porque…", 5, 90,
        ["habla como", "apelación", "fuente", "objeción", "omite"], ["Identifico la postura y la perspectiva.", "Nombro una apelación o técnica con su cita.", "Aplico dos criterios de eficacia.", "Señalo algo que el autor omite."])}
<h3>Rúbrica: así se evaluará su análisis</h3>
{C.tabla("Rúbrica del punto de vista y la persuasión: tres criterios en cuatro niveles", ["Criterio", "4 · Excelente", "3 · Bien", "2 · En camino", "1 · Inicial"],
         [["Identifica el punto de vista", "Postura y perspectiva claras, y algo que el autor omite", "Postura y perspectiva", "Solo la postura", "No lo identifica"],
          ["Clasifica las técnicas de persuasión", "Nombra la apelación o técnica y la cita con exactitud", "La nombra sin cita", "La confunde con otra", "No la identifica"],
          ["Valora la eficacia con evidencia", "Aplica dos o más criterios con ejemplos del texto", "Aplica un criterio", "Opina sin criterios", "Sin valoración"]])}
<p><strong>Total:</strong> 12 puntos.</p>"""

    secciones = [("s1", "El punto de vista del autor", s1), ("s2", "Las tres apelaciones", s2), ("s3", "Texto modelo: una carta al editor", s3),
                 ("s4", "Otras técnicas de persuasión", s4), ("s5", "¿Convence? Valorar la eficacia", s5), ("s6", "Taller: analice un texto persuasivo", s6)]
    tarea = [("El taller.", "Termine su análisis y revíselo con la rúbrica."),
             ("Reescriba la versión débil.", "Hágala eficaz: añada un dato con fuente, una credencial y una objeción respondida."),
             ("Su carta al editor.", "Escriba 5 o 6 oraciones sobre un problema de su barrio, con las tres apelaciones.")]
    quiz = [
        ("¿Qué es la <strong>perspectiva</strong> del autor?", ["Desde dónde habla: como madre, experto, vecino…", "Si está a favor o en contra", "Los datos que decide no mencionar"], 0, {1: "Eso es la postura.", 2: "Eso es la selección."}, "Desde <strong>dónde</strong> habla."),
        ("¿Qué parte del punto de vista revela lo que el autor <strong>no</strong> menciona?", ["La selección", "La postura", "El propósito"], 0, {1: "No.", 2: "No."}, "Elegir datos también es opinar."),
        ("«Según el Departamento de Salud, el 30&nbsp;% de los niños del condado no tiene seguro médico». ¿Qué apelación usa?", ["A la lógica", "A la emoción", "A la autoridad"], 0, {1: "No busca conmover.", 2: "La autoridad sería la experiencia del autor; aquí lo central es el dato."}, "Un <strong>dato</strong> con su fuente."),
        ("«Mi madre murió esperando una cama de hospital». ¿Qué apelación usa?", ["A la emoción", "A la lógica", "A la autoridad"], 0, {1: "No hay datos.", 2: "No hay experto."}, "Una historia personal dolorosa."),
        ("¿Cuándo es un problema la apelación a la emoción?", ["Cuando reemplaza a los datos en lugar de acompañarlos", "Siempre que aparece en un texto", "Cuando el texto también tiene datos"], 0, {1: "No es mala por sí misma.", 2: "Al contrario: eso es equilibrio."}, "Emoción <strong>sin</strong> hechos."),
        ("En la carta, ¿qué hace la autora en «Lo entiendo»?", ["Reconoce la objeción del costo", "Da un dato con su fuente", "Cuenta una historia personal"], 0, {1: "No.", 2: "No."}, "Gana <strong>credibilidad</strong>."),
        ("¿Qué punto débil tiene la carta?", ["El 25&nbsp;% del barrio vecino no dice de dónde sale", "No pide nada concreto", "Solo usa la emoción"], 0, {1: "Pide abrir los domingos.", 2: "Usa las tres apelaciones."}, "Un dato <strong>sin fuente</strong>."),
        ("«Si no abren, nuestros hijos fracasarán». ¿Qué técnica es?", ["Miedo que exagera las consecuencias", "Reconocer la objeción", "Llamada a la acción con datos"], 0, {1: "No reconoce nada.", 2: "No da datos."}, "<strong>Miedo</strong> desproporcionado."),
        ("¿Qué criterio de eficacia pregunta si el texto combina lógica, emoción y credibilidad?", ["Equilibrio", "Fuentes", "Lo que omite"], 0, {1: "Ese pregunta de dónde salen los datos.", 2: "Ese busca lo que falta."}, "<strong>Equilibrio</strong>."),
        ("«Un estudio demuestra que este té cura el insomnio». ¿Qué le falta?", ["Decir qué estudio es y quién lo hizo", "Una historia más emotiva", "Una pregunta retórica"], 0, {1: "No.", 2: "No."}, "La <strong>fuente</strong>."),
        ("Un texto lo publica la constructora que se beneficia de la obra. ¿Qué debe hacer el lector?", ["Preguntarse qué gana el autor y qué omite", "Creerlo porque da muchos detalles", "Descartarlo sin leerlo"], 0, {1: "Los detalles no bastan.", 2: "Hay que leerlo críticamente."}, "Analizar la <strong>perspectiva</strong> y la selección."),
        ("En la respuesta extendida del GED, ¿qué hay que decidir?", ["Cuál de dos textos argumenta mejor", "Con cuál de los dos textos está de acuerdo", "Cuál de los dos textos es más largo"], 0, {1: "No se pide la opinión personal.", 2: "No."}, "Qué argumento está mejor <strong>apoyado</strong>."),
    ]
    filas = [
        ("Punto de vista", "Identifico postura, perspectiva, propósito y lo que se omite.", "Identifico la postura y la perspectiva.", "Solo veo si está a favor o en contra (<a href=\"#s1\">repase la sección 1</a>)."),
        ("Apelaciones", "Distingo lógica, emoción y autoridad en un texto.", "Las distingo en ejemplos claros.", "Las confundo (<a href=\"#s2\">repase la sección 2</a>)."),
        ("Eficacia", "Valoro un texto con varios criterios.", "Con un criterio.", "Solo digo si me gusta (<a href=\"#s5\">repase la sección 5</a>)."),
    ]
    cierre = "<p>Ya identifica el punto de vista y valora la persuasión. Con esto termina el Tema 4. En el Tema 5 aprenderá a evaluar argumentos: su <strong>validez, relevancia y suficiencia</strong>.</p>"
    glosario = [("Postura", "Si el autor está a favor o en contra."), ("Perspectiva", "Desde dónde habla el autor."), ("Apelación a la lógica", "Convencer con datos y razonamientos (<em>logos</em>)."),
                ("Apelación a la emoción", "Convencer con historias y sentimientos (<em>pathos</em>)."), ("Apelación a la autoridad", "Convencer con experiencia y credibilidad (<em>ethos</em>)."),
                ("Llamada a la acción", "Petición concreta de lo que se quiere que haga el lector.")]
    conexion = ("<p>En la Lección 5.1 del Nivel 3 buscó la afirmación, las razones y la evidencia de un argumento. Hoy se pregunta cómo le intenta convencer el autor, una destreza central de la respuesta extendida del GED.</p>"
                "<p><strong>Lo que necesita:</strong> un anuncio o una carta al editor para el taller.</p>")
    estd = LE.estandares(["R.6.1", "R.6.4"], base=["R.8.2"])
    return C.pagina_leccion(N, LE.titulo(N), "¿Cómo me convence y desde dónde habla?", ["Retórica", "Argumentación"],
                            ["<strong>Identificar</strong> la postura, la perspectiva, el propósito y la selección del autor.", "<strong>Distinguir</strong> las apelaciones a la lógica, la emoción y la autoridad.",
                             "<strong>Reconocer</strong> técnicas legítimas y problemáticas de persuasión.", "<strong>Valorar</strong> la eficacia de un texto persuasivo con criterios."],
                            estd, conexion, secciones, tarea, quiz, filas, cierre, ("5-1", LE.titulo("5-1")), glosario, P)


A1 = "«Como dueño de una panadería del barrio desde hace quince años, les pido que voten en contra del nuevo supermercado. Las pequeñas tiendas damos empleo a los vecinos y conocemos a nuestros clientes por su nombre»."
A2 = "«Soy chofer de autobús. Cada mañana veo a niños esperar en una parada sin techo, bajo la nieve. La ciudad gastó el año pasado dos millones en adornos navideños. Con una parte se podrían techar todas las paradas del barrio»."
A3 = "«El nuevo parque tendrá canchas, juegos infantiles y un jardín comunitario. La constructora, que financia la obra, promete terminarlo en seis meses»."
PDV = [(A1, "¿Desde qué perspectiva habla el autor?", ["Como comerciante del barrio", "Como cliente del supermercado", "Como funcionario de la ciudad"], "«Dueño de una panadería»."),
       (A1, "¿Qué omite el autor?", ["Que el supermercado podría tener precios más bajos", "Cuántos años tiene su panadería en el barrio", "Qué les pide a los vecinos que voten"], "No menciona ninguna ventaja del supermercado."),
       (A2, "¿Cuál es la postura del autor?", ["Que la ciudad ponga techo a las paradas", "Que se eliminen los adornos de Navidad", "Que los niños no salgan cuando nieva"], "Propone usar parte del dinero para techar las paradas."),
       (A2, "¿Desde qué perspectiva habla?", ["Como chofer que lo ve cada día", "Como padre de uno de los niños", "Como experto en presupuestos"], "«Soy chofer de autobús»."),
       (A3, "¿Qué debería hacer sospechar al lector?", ["Que la constructora, que se beneficia, hace la promesa", "Que el parque tendrá un jardín comunitario", "Que el texto menciona canchas y juegos"], "La fuente tiene interés en lo que afirma."),
       (A3, "¿Qué omite el texto?", ["Qué gana la constructora con la obra", "Qué tendrá el parque nuevo", "Cuánto tardarán en terminarlo"], "La selección también es punto de vista."),
       ("«Los profesores llevamos tres años sin aumento. Mientras tanto, el alquiler en esta ciudad subió un 20&nbsp;%. Pedimos lo justo».", "¿Cuál es el propósito del autor?", ["Conseguir apoyo para un aumento de salario", "Informar del precio de los alquileres", "Explicar cómo se calcula un salario"], "«Pedimos lo justo»."),
       ("«Como madre de un niño con asma, apoyo prohibir que los camiones esperen con el motor encendido frente a la escuela».", "¿Qué parte del punto de vista aparece en «como madre de un niño con asma»?", ["La perspectiva", "La selección de datos", "La objeción"], "Dice desde dónde habla.")]
APEL = ["Lógica", "Emoción", "Autoridad"]
M2 = [("Según el Departamento de Salud, el 30&nbsp;% de los niños del condado no tiene seguro médico.", 0, "Dato con su fuente."),
      ("Imagine la cara de su hijo el día de su graduación.", 1, "Imagen que conmueve."),
      ("Como mecánico con veinticinco años de oficio, les aseguro que ese repuesto no sirve.", 2, "Experiencia del autor."),
      ("Si el tren pasa cada diez minutos en lugar de cada veinte, la espera media se reduce a la mitad.", 0, "Razonamiento."),
      ("Mi madre murió esperando una cama de hospital.", 1, "Historia personal dolorosa."),
      ("La Asociación de Bibliotecarios recomienda este programa de lectura.", 2, "Opinión de expertos."),
      ("Cada niño merece dormir en una casa caliente.", 1, "Apela a los sentimientos y a la justicia."),
      ("El programa costó 50&nbsp;000 dólares y atendió a 1000 familias: 50 dólares por familia.", 0, "Cálculo con datos."),
      ("He sido enfermera durante treinta años; sé lo que significa un turno doble.", 2, "Credibilidad por experiencia."),
      ("Una abuela de ochenta años tuvo que subir doce pisos porque el ascensor llevaba un mes roto.", 1, "Caso concreto que conmueve."),
      ("Tres estudios de universidades distintas llegaron a la misma conclusión.", 0, "Evidencia acumulada."),
      ("El jefe de bomberos, que ha visto cientos de incendios, insiste en revisar las alarmas.", 2, "Autoridad de un experto.")]
EFI = [("A: «¡Es una vergüenza! Todo el barrio está furioso. Si no lo arreglan, alguien morirá».<br>B: «El semáforo de la calle 18 lleva dos meses dañado. La policía registró cuatro choques allí desde entonces. Pedimos que lo reparen esta semana».", "¿Cuál convence mejor y por qué?", ["B: da datos con fuente y una petición concreta", "A: tiene más emoción y mucha más fuerza", "Los dos por igual, porque piden lo mismo"], "A depende solo de la emoción y exagera."),
       ("«Sé que subir la cuota del club cuesta a todos. Lo entiendo, porque a mí también. Pero sin ese dinero no podremos pagar el seguro de la cancha».", "¿Qué técnica hace eficaz este texto?", ["Reconoce la objeción y la responde", "Usa «todos lo hacen» para presionar", "Exagera las consecuencias para asustar"], "Da credibilidad."),
       ("«Nueve de cada diez vecinos ya firmaron. ¿A qué espera usted?».", "¿Qué problema tiene este argumento?", ["Que muchos firmen no prueba que tengan razón", "Usa demasiados datos con su fuente", "Reconoce demasiado la postura contraria"], "Técnica de «todos lo hacen»."),
       ("«Un estudio demuestra que este té cura el insomnio».", "¿Qué le falta para ser eficaz?", ["Decir qué estudio es y quién lo hizo", "Contar una historia más emotiva", "Usar una pregunta retórica al final"], "Dato sin fuente."),
       ("Texto A: solo historias tristes de vecinos.<br>Texto B: una historia, dos datos con fuente y la opinión de un experto.", "¿Cuál es más eficaz según el criterio de equilibrio?", ["El B, porque combina las tres apelaciones", "El A, porque conmueve más al lector", "Ninguno, porque los dos usan la emoción"], "El equilibrio fortalece el argumento."),
       ("«Si dejamos que abran una tienda más en la avenida, pronto el barrio será un caos y nadie podrá vivir aquí».", "¿Qué problema tiene?", ["Exagera las consecuencias para provocar miedo", "Cita una fuente poco confiable", "No dice qué es lo que pide"], "Miedo desproporcionado."),
       ("«Como médica de urgencias, he atendido a muchos ciclistas heridos en esta calle. Los datos de la ciudad muestran 12 accidentes este año. Una ciclovía protegida salvaría vidas».", "¿Por qué es eficaz?", ["Combina autoridad, datos y una propuesta clara", "Usa solo la emoción para convencer", "Evita dar cualquier cifra o dato"], "Las tres apelaciones juntas."),
       ("Una carta pide más fondos para la escuela, pero no dice cuánto dinero, para qué ni de dónde saldría.", "¿Qué criterio falla?", ["Lo que omite: faltan datos clave para decidir", "El equilibrio entre emoción y autoridad", "El reconocimiento de la objeción"], "Omite información esencial.")]


def tb(t, q): return f'<div class="texto-breve"><p>{t}</p></div><p><strong>{q}</strong></p>'


def practica():
    m1 = [it(tb(t, q), o, e, "Postura: ¿a favor o en contra? Perspectiva: ¿desde dónde habla? Selección: ¿qué no dice?") for t, q, o, e in PDV]
    m2 = [{"enun": f'<div class="texto-breve"><p>«{p[:-1]}».</p></div><p><strong>¿Qué apelación usa sobre todo?</strong></p>', "ops": APEL, "ok": k, "enOrden": True,
           "pista": "¿Datos y razonamientos, historias que conmueven o experiencia y expertos?", "exp": e} for p, k, e in M2]
    m3 = [it(tb(t, q), o, e, "Aplique los criterios: equilibrio, fuentes, proporción, objeciones y lo que omite.") for t, q, o, e in EFI]
    mods = [("pdv", "El punto de vista", C.om("m1", "Lea el texto y responda sobre el punto de vista del autor.") + '<p class="fuente">Textos y personajes creados para esta lección.</p>'),
            ("apelacion", "Lógica, emoción o autoridad", C.om("m2", "Elija la apelación que usa la frase.")),
            ("eficacia", "¿Cuál convence mejor?", C.om("m3", "Valore la eficacia del texto."))]
    js = C.js_datos("M1", m1) + C.js_datos("M2", m2) + C.js_datos("M3", m3) + 'creaBanco("m1", M1);\ncreaBanco("m2", M2);\ncreaBanco("m3", M3);\n'
    return C.pagina_practica(N, LE.titulo(N), "Tres actividades · los ejercicios cambian cada vez · dos intentos en cada uno", mods, js)


if __name__ == "__main__":
    LE.construye(N, leccion, practica, horas="Unas 3 a 4 horas")
