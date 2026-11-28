# -*- coding: utf-8 -*-
"""LearnGED · Artes del lenguaje (español) · Nivel 4 · Lección 4.1 · Tramas paralelas y retrospección.
Fuente: clases_leng4/clase_4-1.html (GEDparaHispanos) y gramatica/n4-l4-1.html, adaptadas al marco de LearnGED.
El relato «El reloj del abuelo» y los fragmentos de la práctica son inventados para la lección.
Uso: python3 tools/build_leng4_4_1.py
"""
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_es as LE
from leng_es import C
from build_leng2_7_1 import taller
from build_leng3_6_1 import it

LE.nivel(4)
N = "4-1"

RETRO = '<span class="sb sb-d" data-t="retrospección">Mateo se acordó de una tarde en que tenía siete años. Su abuelo lo había sentado en las rodillas y le había enseñado a leer la hora con ese mismo reloj, que entonces todavía funcionaba: «La aguja corta manda; la larga obedece»</span>'
FRAG = [("a", "Chicago, 2026", "Mateo encontró el reloj en el fondo de una caja de zapatos, debajo de unas fotos en blanco y negro. Tenía la esfera rayada y las manecillas detenidas en las seis y diez. Faltaban tres semanas para que su abuelo cumpliera ochenta años, y Mateo decidió que lo haría andar otra vez."),
        ("b", "Guanajuato, 1968", "La mañana en que Andrés se fue al norte, su padre se quitó el reloj de la muñeca y se lo puso a él. «Para que sepas cuándo volver», le dijo. Andrés tenía veintidós años, una maleta de cartón y la dirección de un primo de Chicago escrita en un papel. El autobús salió a las seis y diez."),
        ("a", "Chicago, 2026", "El relojero de la calle 26 abrió la tapa y silbó: «Esto tiene más de setenta años». Mientras esperaba, " + RETRO + "."),
        ("b", "Guanajuato, 1975", "Andrés volvió al pueblo siete años después, para el entierro de su padre. El autobús se retrasó en la sierra y llegó cuando ya habían cerrado la tumba. Se quedó mucho rato junto a la tierra recién removida, mirando el reloj en su muñeca. No había sabido decirle a tiempo cuándo volver."),
        ("a", "Chicago, 2026", "El día del cumpleaños, el abuelo abrió el paquete y se quedó callado. El reloj caminaba. «Yo lo paré», dijo por fin, «el día que me jubilé. Lo puse a las seis y diez, la hora en que salió mi autobús. Quería acordarme de dónde empezó todo». Mateo sintió miedo de haberlo estropeado. Pero el abuelo le puso el reloj en la muñeca —como su padre había hecho con él— y le dijo: «Ahora te toca a ti saber cuándo volver».")]


def leccion():
    P = C.Practicas()
    s1 = f"""<p>En el Nivel 3 estudió las estructuras de los textos informativos: cronología, comparación, causa y efecto. Los relatos también tienen estructura, y a menudo no siguen el orden del calendario: empiezan por el final, saltan al pasado o cuentan dos historias a la vez. El autor no lo hace por capricho: el orden en que cuenta cambia lo que sentimos y lo que entendemos. En el GED, las preguntas sobre textos literarios piden con frecuencia el <strong>efecto</strong> de una escena o de un salto en el tiempo.</p>
<p>Todo relato tiene dos órdenes. El <strong>orden cronológico</strong> es el de los hechos tal como ocurrieron, del más antiguo al más reciente. El <strong>orden narrativo</strong> es el que elige el autor para contarlos.</p>
{C.tabla("Técnicas para organizar el tiempo en un relato", ["Técnica", "Qué hace", "Ejemplo"],
         [["Orden lineal", "Cuenta los hechos en el mismo orden en que ocurrieron.", "Nace, crece, emigra, envejece."],
          ["Retrospección (o <em>flashback</em>)", "Interrumpe el presente para contar algo que pasó antes.", "Mientras espera en el hospital, recuerda el día en que conoció a su esposa."],
          ["Anticipación", "Adelanta algo que pasará después.", "«Años más tarde, recordaría esa tarde como la última feliz»."],
          ["Comienzo por el medio (<em>in medias res</em>)", "Empieza en plena acción y explica después cómo se llegó ahí.", "El relato abre con la protagonista ya en la sala del juicio."],
          ["Tramas paralelas", "Alterna dos historias, a menudo en épocas o lugares distintos, que al final se tocan.", "Capítulos que alternan la vida de una abuela en 1960 y la de su nieta hoy."]])}
{P("Técnicas 1", "«Nadie sabía todavía que aquel niño sería el primer médico de la familia». ¿Qué técnica es?", ["Retrospección", "Anticipación", "Orden lineal"], 1,
   {0: "No vuelve al pasado: adelanta el futuro.", 2: "Salta hacia adelante en el tiempo."}, "«Sería» <strong>adelanta</strong> lo que pasará.")}"""

    s2 = f"""<p>El autor avisa al lector cuando cambia de tiempo o de trama. Busque estas señales:</p>
<ul><li><strong>Encabezados con lugar y fecha:</strong> «Chicago, 2026», «Guanajuato, 1968».</li>
<li><strong>Marcadores de tiempo:</strong> <em>años antes, aquella mañana, cuando era niño, mucho después, al día siguiente</em>.</li>
<li><strong>Verbos que recuerdan:</strong> <em>se acordó de, recordó, le vino a la memoria</em>.</li>
<li><strong>El pluscuamperfecto</strong> (<em>había enseñado, había dicho</em>): indica un hecho anterior al pasado que se está contando.</li>
<li><strong>Un espacio en blanco</strong>, una línea de asteriscos o un cambio de capítulo.</li></ul>
{P("Señales 1", "«Ella le había prometido volver antes del invierno». ¿Qué señala «había prometido»?", ["Un hecho que ocurrirá en el futuro", "Un hecho anterior al pasado que se cuenta", "Lo que ocurre en el presente del relato"], 1,
   {0: "No es futuro.", 2: "Es anterior al presente del relato."}, "El <strong>pluscuamperfecto</strong> marca un hecho anterior.")}"""

    fr = "".join(f'<div class="frag trama-{t}"><p class="frag-cab">{i} · {cab}</p><p>{x}</p></div>' for i, (t, cab, x) in enumerate(FRAG, 1))
    plano = "El reloj del abuelo. " + " ".join(f"{cab}. " + re.sub("<[^>]+>", "", x) for _, cab, x in FRAG)
    s3 = f"""<p>El relato alterna dos tramas, cada una con su borde: la de Mateo (borde continuo) y la de su abuelo Andrés de joven (borde de rayas). Léalo entero. Después pulse <strong>Mostrar la retrospección</strong>.</p>
<p>{LE.escuchar(plano, "Escuchar el relato")} <button type="button" class="btn-sec" id="btn-41" aria-pressed="false">Mostrar la retrospección</button></p>
<div class="articulo lectura-sub" id="relato-41"><p><strong>El reloj del abuelo</strong></p>{fr}</div>
<p class="leyenda-partes ver" id="ley-41a"><span>Trama A · Mateo, Chicago (borde continuo)</span><span>Trama B · Andrés, Guanajuato (borde de rayas)</span></p>
<p class="leyenda-partes" id="ley-41"><span class="ley-d">Retrospección (subrayado doble)</span></p>
<p class="fuente">Relato escrito para esta lección; los personajes son inventados.</p>
<script>(function(){{var b=document.getElementById("btn-41"),t=document.getElementById("relato-41"),l=document.getElementById("ley-41");b.addEventListener("click",function(){{var on=t.classList.toggle("sub-on");l.classList.toggle("ver",on);b.setAttribute("aria-pressed",on?"true":"false");b.textContent=on?"Ocultar las marcas":"Mostrar la retrospección";}});}})();</script>
{P("Relato 1", "¿Qué señales indican que el fragmento 3 contiene una retrospección?", ["«Se acordó de» y el pluscuamperfecto «había enseñado»", "El encabezado «Chicago, 2026»", "Que el relojero abre la tapa del reloj"], 0,
   {1: "El encabezado marca la trama, no el recuerdo.", 2: "Eso ocurre en el presente del relato."}, "Un <strong>verbo de recuerdo</strong> y el <strong>pluscuamperfecto</strong>.")}"""

    pasos = [("1968", "Andrés sale de Guanajuato con el reloj de su padre (fragmento 2)."), ("1975", "Vuelve tarde al entierro de su padre (fragmento 4)."),
             ("Hacia 2016", "Enseña a Mateo, de siete años, a leer la hora (recuerdo del fragmento 3)."), ("Después", "Al jubilarse, para el reloj a las seis y diez (lo revela el fragmento 5)."),
             ("2026", "Mateo encuentra el reloj, lo lleva a arreglar y se lo regala (fragmentos 1, 3 y 5).")]
    lt = '<div class="linea-t"><p class="lt-frase">Orden cronológico de «El reloj del abuelo»</p><ol class="lt">' + "".join(f'<li><span class="lt-n">{n}</span>{t}</li>' for n, t in pasos) + "</ol></div>"
    s4 = f"""<p>El relato se cuenta en el orden 1-2-3-4-5, pero los hechos ocurrieron en otro. Antes de abrir la línea de tiempo, intente ordenarlos usted en su cuaderno.</p>
<details class="transc"><summary>Ver la línea de tiempo de la historia</summary>{lt}</details>
{C.caja("tip", "Fíjese en el dato escondido", "<p>Que el abuelo paró el reloj a propósito ocurre <strong>antes</strong> que el comienzo del relato, pero el autor lo cuenta al <strong>final</strong>. Ese es el efecto más fuerte de la estructura: el lector entiende de golpe por qué el reloj marcaba las seis y diez.</p>")}
{P("Cronología 1", "¿Cuál es el hecho más antiguo que se cuenta en el fragmento 3?", ["El relojero abre la tapa del reloj", "Mateo espera en la relojería", "El abuelo enseña a Mateo a leer la hora"], 2,
   {0: "Ocurre en 2026.", 1: "Ocurre en 2026."}, "El recuerdo es de cuando Mateo tenía <strong>siete años</strong>.")}"""

    s5 = f"""<p>Para explicar el efecto de una estructura, hágase una pregunta: <strong>¿qué se perdería si la historia se contara en orden cronológico?</strong></p>
{C.tabla("Efectos de las técnicas de organización del tiempo con ejemplos del relato", ["Efecto", "Cómo se logra", "En el relato"],
         [["Comparación entre épocas", "Las tramas paralelas ponen una vida al lado de otra.", "Andrés recibe el reloj de su padre; Mateo lo recibe de Andrés: el mismo gesto, cincuenta y ocho años después."],
          ["El lector sabe más que el personaje", "Una trama le da al lector un dato que el personaje de la otra no tiene.", "Por el fragmento 2 sabemos que las seis y diez es la hora del autobús; Mateo no lo sabe."],
          ["Sorpresa", "Se guarda un dato del pasado para el final.", "«Yo lo paré» cambia el sentido de todo lo anterior."],
          ["Profundidad del personaje", "La retrospección explica un vínculo o una herida.", "El recuerdo del fragmento 3 muestra que el reloj ya unía a abuelo y nieto."]])}
{C.caja("tip", "Si tiene con quién practicar: «El orden importa»", "<p>Cuenten juntos el relato en orden cronológico, de 1968 a 2026. Después comenten: ¿en qué momento se pierde la emoción? ¿Por qué?</p>")}
{P("Efecto 1", "¿Qué efecto tiene que el lector sepa, por el fragmento 2, que el autobús salió a las seis y diez?", ["Ninguno: es un dato sin importancia", "Que el relato sea más fácil de resumir", "Que el lector sepa más que Mateo"], 2,
   {0: "Es la hora en que se detuvo el reloj.", 1: "El efecto es emocional, no de resumen."}, "El lector <strong>sabe más</strong> que el personaje.")}"""

    s6 = f"""<p>Elija una tarea:</p>
<ul><li><strong>Analice:</strong> en un párrafo de 5 a 7 oraciones, explique el efecto de contar «El reloj del abuelo» con dos tramas alternadas y de dejar para el final que el abuelo paró el reloj. Apóyese en citas.</li>
<li><strong>Escriba:</strong> cuente una escena de su vida en presente e interrúmpala con una retrospección marcada con un recuerdo y el pluscuamperfecto (5 a 7 oraciones). Debajo, en una oración, explique qué aporta el recuerdo.</li></ul>
{taller("4-4-1", "El orden importa", "Análisis: El autor alterna… Si el relato se contara en orden cronológico, se perdería… / Escena: Mientras…, recordé que…", 5, 90,
        ["recordó", "había", "si se contara", "el efecto"], ["Nombro la técnica y sus señales.", "Distingo el orden de los hechos del orden del relato.", "Explico qué se ganaría o perdería en orden lineal.", "Apoyo con citas o con un recuerdo bien marcado."])}
<h3>Rúbrica: así se evaluará su trabajo</h3>
{C.tabla("Rúbrica de las estructuras narrativas: tres criterios en cuatro niveles", ["Criterio", "4 · Excelente", "3 · Bien", "2 · En camino", "1 · Inicial"],
         [["Reconoce la estructura narrativa", "Nombra la técnica y sus señales con precisión", "Nombra la técnica sin las señales", "Confunde técnicas parecidas", "No la reconoce"],
          ["Reconstruye el orden cronológico", "Distingue con claridad el orden de los hechos y el del relato", "Algún desajuste menor", "Mezcla los dos órdenes", "No distingue los órdenes"],
          ["Explica el efecto de la organización", "Explica qué se gana y qué se perdería en orden lineal, con citas", "Explica el efecto sin citas", "Efecto vago («es más interesante»)", "Sin efecto"]])}
<p><strong>Total:</strong> 12 puntos.</p>"""

    secciones = [("s1", "Dos órdenes: el de los hechos y el del relato", s1), ("s2", "Las señales de un salto en el tiempo", s2), ("s3", "Texto modelo: el reloj del abuelo", s3),
                 ("s4", "Reconstruya el orden cronológico", s4), ("s5", "El efecto de la estructura", s5), ("s6", "Taller: el orden importa", s6)]
    tarea = [("El taller.", "Termine su trabajo y revíselo con la rúbrica."),
             ("Película o serie.", "Piense en una que use retrospecciones o tramas paralelas. Anote qué cuenta cada trama y en qué momento se juntan."),
             ("Reordene.", "Escriba en cinco oraciones la línea de tiempo de una historia familiar que le hayan contado, y después una sola oración que la empiece por el final.")]
    quiz = [
        ("¿Qué es el <strong>orden narrativo</strong>?", ["El orden que elige el autor para contar los hechos", "El orden en que ocurrieron los hechos", "El número de capítulos del libro"], 0, {1: "Ese es el orden cronológico.", 2: "No."}, "El orden del <strong>relato</strong>."),
        ("¿Qué hace una <strong>retrospección</strong>?", ["Interrumpe el presente para contar algo anterior", "Adelanta algo que pasará después", "Alterna dos historias de épocas distintas"], 0, {1: "Eso es la anticipación.", 2: "Eso son las tramas paralelas."}, "Vuelve al <strong>pasado</strong>."),
        ("«Diez años más tarde, sus hijos le preguntarían por qué se quedó». Es…", ["anticipación", "retrospección", "orden lineal"], 0, {1: "No vuelve al pasado.", 2: "Salta adelante."}, "Adelanta el futuro."),
        ("Un relato abre con la protagonista ya en la sala del juicio. ¿Qué técnica usa?", ["Comienzo por el medio", "Orden lineal", "Anticipación"], 0, {1: "No empieza por el principio.", 2: "No adelanta: empieza en plena acción."}, "<em>In medias res</em>."),
        ("¿Qué tiempo verbal señala un hecho anterior al pasado que se cuenta?", ["El pluscuamperfecto: «había dicho»", "El futuro: «dirá»", "El presente: «dice»"], 0, {1: "No.", 2: "No."}, "El <strong>pluscuamperfecto</strong>."),
        ("En «El reloj del abuelo», ¿qué señala que hay dos tramas?", ["Los encabezados con lugar y fecha", "Los diálogos entre comillas", "El título del relato"], 0, {1: "No.", 2: "No."}, "«Chicago, 2026», «Guanajuato, 1968»."),
        ("¿Cuál es el hecho más antiguo del relato?", ["Andrés sale de Guanajuato con el reloj", "El abuelo enseña a Mateo a leer la hora", "Mateo encuentra el reloj en una caja"], 0, {1: "Es de hacia 2016.", 2: "Es de 2026."}, "1968."),
        ("¿Por qué el autor deja para el final que el abuelo paró el reloj?", ["Para crear sorpresa y cambiar el sentido de lo anterior", "Porque lo olvidó al principio", "Para que el relato fuera más corto"], 0, {1: "Es una decisión del autor.", 2: "No."}, "<strong>Sorpresa</strong>."),
        ("¿Qué efecto tienen las tramas paralelas en el relato?", ["Invitan a comparar el mismo gesto en dos épocas", "Hacen que el lector olvide al abuelo", "Explican la historia de Guanajuato"], 0, {1: "No.", 2: "No."}, "Comparación entre <strong>épocas</strong>."),
        ("En el fragmento 4, «No había sabido decirle a tiempo cuándo volver» se relaciona con…", ["las palabras del padre en 1968", "el relojero de la calle 26", "el cumpleaños del abuelo"], 0, {1: "No.", 2: "No."}, "«Para que sepas cuándo volver»."),
        ("¿Qué pregunta ayuda a explicar el efecto de una estructura?", ["¿Qué se perdería si se contara en orden cronológico?", "¿Cuántas páginas tiene el relato?", "¿Quién es el autor del relato?"], 0, {1: "No.", 2: "No."}, "Comparar con el orden lineal."),
        ("«En la primera página: “Ese verano murió mi mejor amigo”». ¿Qué efecto tiene esa anticipación?", ["Las escenas felices se leen con tristeza", "El final es una sorpresa", "Elimina las emociones del cuento"], 0, {1: "Ya se sabe el final.", 2: "Al contrario."}, "La anticipación tiñe todo lo que sigue."),
    ]
    filas = [
        ("Técnicas", "Reconozco la retrospección, la anticipación, el comienzo por el medio y las tramas paralelas.", "Reconozco algunas.", "Las confundo (<a href=\"#s1\">repase la sección 1</a>)."),
        ("Orden cronológico", "Reconstruyo el orden de los hechos.", "Con algún error.", "Me pierdo en los saltos (<a href=\"#s4\">repase la sección 4</a>)."),
        ("Efecto", "Explico qué se gana con el orden elegido.", "Lo explico de forma vaga.", "No sé qué efecto tiene (<a href=\"#s5\">repase la sección 5</a>)."),
    ]
    cierre = "<p>Ya distingue el orden de los hechos del orden del relato y explica su efecto. En la próxima lección verá la <strong>retórica y el estilo</strong> del autor.</p>"
    glosario = [("Orden cronológico", "Orden en que ocurrieron los hechos."), ("Orden narrativo", "Orden en que el autor los cuenta."),
                ("Retrospección", "Salto al pasado dentro del relato (<em>flashback</em>)."), ("Anticipación", "Adelanto de algo que pasará después."),
                ("<em>In medias res</em>", "Comienzo en plena acción."), ("Tramas paralelas", "Dos historias que se alternan y al final se tocan."),
                ("Pluscuamperfecto", "Tiempo verbal de un hecho anterior a otro pasado: <em>había dicho</em>.")]
    conexion = ("<p>En la Lección 4.1 del Nivel 3 estudió las estructuras de los textos informativos. Hoy verá cómo los relatos juegan con el tiempo y por qué.</p>"
                "<p><strong>Lo que necesita:</strong> su cuaderno para reconstruir la línea de tiempo del relato.</p>")
    estd = LE.estandares(["R.3.1", "R.5.4"], base=["R.3.3"])
    return C.pagina_leccion(N, LE.titulo(N), "El orden en que se cuenta cambia lo que se entiende.", ["Estructura", "Literatura"],
                            ["<strong>Distinguir</strong> el orden cronológico del orden narrativo.", "<strong>Reconocer</strong> la retrospección, la anticipación, el comienzo por el medio y las tramas paralelas.",
                             "<strong>Reconstruir</strong> la línea de tiempo de un relato.", "<strong>Explicar</strong> el efecto de la estructura."],
                            estd, conexion, secciones, tarea, quiz, filas, cierre, ("4-2", LE.titulo("4-2")), glosario, P)


ORD = [("Lucía firmó los papeles de la casa con las manos temblorosas. Pensó en el cuarto alquilado donde había dormido con sus tres hijos durante cinco años. Esa noche, por primera vez, cada niño tuvo su propia cama.", "¿Qué ocurrió primero?", ["Vivir cinco años en un cuarto alquilado", "Firmar los papeles de la casa", "Que cada niño tuviera su cama"], "«Había dormido»: anterior a la firma."),
       ("El juez leyó la sentencia: inocente. Pedro abrazó a su abogada. Tres años antes lo habían detenido a la salida de la fábrica, sin explicaciones.", "¿En qué orden ocurrieron los hechos?", ["Detención → sentencia → abrazo", "Sentencia → detención → abrazo", "Abrazo → sentencia → detención"], "El relato empieza por el final: comienzo por el medio."),
       ("Capítulo 1: Ponce, 1950. Capítulo 2: Nueva York, 1985. Capítulo 3: Ponce, 1952. Capítulo 4: Nueva York, 1987.", "¿Qué estructura tiene la novela?", ["Dos tramas paralelas que se alternan", "Orden lineal, de 1950 a 1987, sin saltos", "Una sola retrospección al final del libro"], "Dos lugares y épocas que se alternan."),
       ("Al llegar al aeropuerto, Rosa se dio cuenta de que había olvidado el pasaporte. Dos horas antes, lo había sacado del cajón para revisarlo y lo había dejado sobre la mesa.", "¿Qué ocurrió primero?", ["Sacar el pasaporte del cajón", "Llegar al aeropuerto", "Darse cuenta del olvido"], "«Dos horas antes» y el pluscuamperfecto."),
       ("La niña tocó el piano en el concierto de fin de curso. Recordó el primer día, cuando no sabía ni dónde poner las manos. Al terminar, su maestra lloraba.", "¿Cuál es el orden cronológico?", ["Primer día → concierto → la maestra llora", "Concierto → primer día → la maestra llora", "La maestra llora → concierto → primer día"], "El recuerdo del primer día es lo más antiguo."),
       ("«Nunca imaginé que aquel billete de lotería cambiaría mi vida», dice el narrador. Luego cuenta cómo lo compró, sin ganas, un martes de lluvia.", "¿Qué conoce el lector antes que los hechos?", ["Que el billete le cambiará la vida", "El día exacto en que compró el billete", "Cuánto dinero ganó con el billete"], "Una anticipación al principio."),
       ("Mientras su nieto le leía las noticias, don Felipe se acordó de la primera vez que vio un periódico: tenía doce años y no sabía leer. Aprendió a los cuarenta, en una escuela nocturna.", "¿Qué ocurrió primero?", ["Ver un periódico sin saber leer", "Aprender a leer en la escuela nocturna", "Escuchar a su nieto leer las noticias"], "A los doce años."),
       ("Trama A: una hija busca a su madre en 2020. Trama B: la madre deja a su bebé en un orfanato en 1990. Las tramas se alternan hasta que se encuentran.", "¿Cuál es el hecho más antiguo?", ["La madre deja al bebé en el orfanato", "La hija empieza a buscar a su madre", "La madre y la hija se encuentran"], "1990, trama B.")]
TEC = ["Retrospección", "Anticipación", "Presente del relato"]
RET = [("Años después, Marta entendería por qué su padre nunca hablaba de la guerra.", 1, "«Años después… entendería»."), ("Mientras esperaba el autobús, recordó el día en que llegó a la ciudad.", 0, "Verbo de recuerdo."),
       ("Abrió la puerta y encontró la carta sobre la mesa.", 2, "Lo que pasa ahora en la historia."), ("Ella le había prometido volver antes del invierno.", 0, "Pluscuamperfecto: hecho anterior."),
       ("Nadie sabía todavía que aquel niño sería el primer médico de la familia.", 1, "«Sería»: adelanta el futuro."), ("Cuando tenía siete años, su abuelo le había enseñado a pescar en ese mismo río.", 0, "Marcador de tiempo y pluscuamperfecto."),
       ("Sirvió el café, se sentó junto a la ventana y esperó.", 2, "Acciones del presente del relato."), ("Esa fue la última vez que vio a su hermano.", 1, "Anuncia algo que se sabrá después: no lo volverá a ver."),
       ("Le vino a la memoria la cocina de su madre, el olor a café y a pan.", 0, "«Le vino a la memoria»."), ("El reloj marcó las doce y el teléfono sonó.", 2, "Presente del relato."),
       ("Diez años más tarde, sus hijos le preguntarían por qué se quedó.", 1, "«Diez años más tarde… preguntarían»."), ("Aquella mañana de 1980, su madre había cosido el vestido toda la noche.", 0, "Fecha pasada y pluscuamperfecto.")]
EFE = [("Un relato empieza con un hombre que sale de la cárcel después de veinte años y, después, cuenta por qué entró.", "¿Qué efecto tiene empezar por el final?", ["Crea curiosidad: el lector quiere saber qué pasó", "Hace que el relato sea más fácil de resumir", "Evita que el lector sienta lástima del personaje"], "Comienzo por el medio: genera intriga."),
       ("Una novela alterna la vida de una abuela que cruza la frontera en 1970 con la de su nieta que entra a la universidad en 2020.", "¿Qué efecto tienen las tramas paralelas?", ["Invitan a comparar dos generaciones", "Hacen que el lector olvide a la abuela", "Explican con datos la inmigración"], "Poner dos vidas lado a lado."),
       ("En la primera página, el narrador dice: «Ese verano murió mi mejor amigo». El resto del cuento narra el verano día a día.", "¿Qué efecto tiene esa anticipación?", ["Cada escena feliz se lee con tristeza", "Elimina toda la tensión del cuento", "Hace que el final sea una sorpresa"], "La anticipación tiñe todo lo que sigue."),
       ("En medio de una discusión con su hijo, el padre recuerda la vez que él mismo le gritó a su propio padre a la misma edad.", "¿Qué aporta la retrospección?", ["Muestra que el conflicto se repite entre generaciones", "Interrumpe la discusión para que el lector descanse", "Explica cómo terminó la discusión con su hijo"], "El recuerdo da profundidad al presente."),
       ("Un cuento policiaco revela al final que el narrador, que parecía un testigo, era el culpable. Las pistas estaban en escenas del pasado contadas a lo largo del relato.", "¿Qué efecto tiene guardar ese dato para el final?", ["Sorpresa: obliga a releer todo de otra manera", "Claridad: el lector lo sabe desde el principio", "Lentitud: el cuento se hace mucho más largo"], "El dato escondido cambia el sentido de lo anterior."),
       ("Una trama sigue a una familia que espera noticias de un barco. La otra trama, alternada, muestra al barco en plena tormenta.", "¿Qué efecto produce alternar las dos tramas?", ["Tensión: el lector sabe lo que la familia no sabe", "Calma: las dos tramas ocurren muy lejos", "Confusión: no se distinguen las escenas"], "El lector sabe más que los personajes."),
       ("Un relato sobre una mudanza se interrumpe tres veces con recuerdos de la casa vieja: la primera Navidad, el nacimiento de un hijo, la muerte de la abuela.", "¿Para qué sirven esas retrospecciones?", ["Muestran por qué cuesta tanto dejar la casa", "Explican cuánto costó la casa nueva", "Anticipan lo que pasará en la casa nueva"], "Cada recuerdo pesa en la decisión."),
       ("Si «El reloj del abuelo» se contara en orden cronológico, empezaría en Guanajuato en 1968 y terminaría en Chicago en 2026.", "¿Qué se perdería?", ["La sorpresa de «Yo lo paré» y el paralelo entre épocas", "Las fechas de los hechos más importantes", "El nombre del nieto y el del relojero"], "El orden crea la sorpresa y la comparación.")]


def tb(t, q): return f'<div class="texto-breve"><p>{t}</p></div><p><strong>{q}</strong></p>'


def practica():
    m1 = [it(tb(t, q), o, e, "Busque las señales: fechas, «antes», «recordó», el pluscuamperfecto.") for t, q, o, e in ORD]
    m2 = [{"enun": f'<div class="texto-breve"><p>«{p[:-1]}».</p></div><p><strong>¿Retrospección, anticipación o presente del relato?</strong></p>', "ops": TEC, "ok": k, "enOrden": True,
           "pista": "¿Vuelve al pasado (había, recordó), salta al futuro (sería, años después) o cuenta lo que pasa ahora?", "exp": e} for p, k, e in RET]
    m3 = [it(tb(t, q), o, e, "Pregúntese qué se perdería si se contara en orden cronológico.") for t, q, o, e in EFE]
    mods = [("orden", "Orden narrativo y orden cronológico", C.om("m1", "Lea el fragmento y responda sobre el orden de los hechos.") + '<p class="fuente">Fragmentos y personajes creados para esta lección.</p>'),
            ("retro", "Retrospección y anticipación", C.om("m2", "Clasifique la oración.")),
            ("efecto", "El efecto de la estructura", C.om("m3", "Elija el efecto que produce la estructura."))]
    js = C.js_datos("M1", m1) + C.js_datos("M2", m2) + C.js_datos("M3", m3) + 'creaBanco("m1", M1);\ncreaBanco("m2", M2);\ncreaBanco("m3", M3);\n'
    return C.pagina_practica(N, LE.titulo(N), "Tres actividades · los ejercicios cambian cada vez · dos intentos en cada uno", mods, js)


if __name__ == "__main__":
    LE.construye(N, leccion, practica, horas="Unas 3 a 4 horas")
