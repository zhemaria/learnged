# -*- coding: utf-8 -*-
"""LearnGED · Artes del lenguaje (español) · Nivel 4 · Lección 2.1 · Contexto, etimología y diccionarios especializados.
Fuente: clases_leng4/clase_2-1.html (GEDparaHispanos) y gramatica/n4-l2-1.html, adaptadas al marco de LearnGED.
Datos del texto modelo: Edward Jenner (1796); Real Expedición Filantrópica de la Vacuna (salió de La Coruña el 30 de noviembre de 1803 con 22 niños;
regresó Balmis en 1806); Isabel Zendal, reconocida por la Organización Mundial de la Salud como la primera enfermera en una misión sanitaria internacional.
Etimologías: Diccionario de la lengua española (RAE). Consultados en noviembre de 2026.
Uso: python3 tools/build_leng4_2_1.py
"""
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_es as LE
from leng_es import C
from build_leng2_7_1 import taller
from build_leng3_6_1 import it

LE.nivel(4)
N = "2-1"


def te(x, t="término especializado"): return f'<span class="sb sb-s" data-t="{t}">{x}</span>'
def pi(x, t): return f'<span class="sb sb-v" data-t="{t}">{x}</span>'


MODELO = ["A finales del siglo XVIII, la viruela era una de las enfermedades más temidas del mundo. En 1796, el médico inglés Edward Jenner observó que quienes ordeñaban vacas y se contagiaban de una forma leve de la enfermedad quedaban protegidos contra la viruela humana. Jenner comprobó que podía " + te("inocular") + " ese material, " + pi("es decir, introducirlo a propósito en el cuerpo por un pequeño corte", "pista: definición") + ", para crear " + te("inmunidad") + ". De la vaca (en latín, <em>vacca</em>) tomó su nombre el procedimiento: la vacuna.",
          "El problema era el transporte. En aquella época no había forma de conservar el material durante un viaje largo: se echaba a perder en pocos días. Por eso, cuando la Corona española decidió llevar la vacuna a sus territorios de ultramar, el médico Francisco Javier Balmis ideó una solución tan audaz como " + te("ingeniosa") + ".",
          "En noviembre de 1803 zarpó de La Coruña la Real Expedición Filantrópica de la Vacuna con 22 niños de un orfanato que nunca habían tenido viruela. Cada nueve o diez días se vacunaba a uno de ellos con el líquido de la " + te("pústula") + " del niño anterior: " + pi("la pequeña ampolla que la vacuna formaba en el brazo", "pista: reformulación") + ". Así, de brazo en brazo, la vacuna llegó viva al otro lado del océano. Los cuidaba Isabel Zendal, rectora del orfanato, a quien la Organización Mundial de la Salud reconoce como la primera enfermera en una misión sanitaria internacional.",
          "La expedición, que duró hasta 1806, no fue una cura " + te("efímera") + ": " + pi("en los lugares por donde pasó se crearon juntas de vacunación para que el trabajo continuara durante años", "pista: contraste con lo que dura poco") + ". Es una de las primeras campañas sanitarias internacionales de la historia."]
FUENTES = ("Texto escrito para esta lección. Datos: historia de la Real Expedición Filantrópica de la Vacuna (Biblioteca Nacional de Medicina de los EE. UU. y Real Academia de la Historia); "
           "reconocimiento de Isabel Zendal por la Organización Mundial de la Salud. Consultados en noviembre de 2026.")
BANCO = ["<em>m.</em> Asiento largo en el que pueden sentarse varias personas.", "<em>m.</em> Empresa que guarda el dinero de sus clientes, presta y hace otras operaciones financieras.",
         "<em>m.</em> Conjunto numeroso de peces que nadan juntos.", "<em>m.</em> Lugar donde se guardan órganos, sangre u otros materiales del cuerpo para usarlos en medicina. <em>Banco de sangre.</em>"]


def entrada(lema, etim, aceps):
    return f'<div class="entrada-dicc"><p class="lema">{lema} <span class="etim">{etim}</span></p><ol>' + "".join(f"<li>{a}</li>" for a in aceps) + "</ol></div>"


def leccion():
    P = C.Practicas()
    s1 = f"""<p>En el Nivel 3 aprendió las raíces griegas y latinas y a definir una palabra con sus palabras. En el examen GED va a encontrar términos de ciencias, de historia y de documentos oficiales que quizá nunca ha visto. No hay diccionario en el examen: tiene que <strong>deducir</strong> el significado con lo que el texto le da. Fuera del examen, en cambio, los mejores diccionarios del español son gratuitos, y saber usarlos es una herramienta para toda la vida.</p>
<p>El contexto deja pistas. Algunas son evidentes; otras exigen leer el párrafo entero. Estas son las cinco más útiles:</p>
{C.tabla("Cinco tipos de pistas de contexto con sus señales y un ejemplo", ["Pista", "Señales", "Ejemplo"],
         [["Definición o reformulación", "<em>es decir, o sea, esto es</em>, dos puntos, rayas", "El informe era <strong>exhaustivo</strong>: no dejaba fuera ningún detalle."],
          ["Ejemplo", "<em>como, por ejemplo, entre ellos</em>", "Evite las bebidas <strong>estimulantes</strong>, como el café o las de energía."],
          ["Contraste", "<em>pero, sin embargo, a diferencia de, en cambio</em>", "Su hermano es generoso; ella, en cambio, es <strong>mezquina</strong>."],
          ["Causa y efecto", "<em>porque, por eso, así que</em>", "El jarabe <strong>palió</strong> la tos, así que por fin pudo dormir."],
          ["Sentido general", "No hay señal: se deduce de todo el párrafo.", "El testigo fue <strong>reticente</strong>. Respondía con monosílabos, evitaba mirar al juez y repetía «no recuerdo»."]])}
{C.caja("tip", "El método en tres pasos", "<p>(1) Busque la pista y nombre su tipo; (2) proponga un significado con sus palabras; (3) sustituya la palabra por su propuesta y relea: si la oración conserva el sentido, acertó.</p>")}
{P("Contexto 1", "«Su hermano es generoso; ella, en cambio, es <strong>mezquina</strong>». ¿Qué significa?", ["Alegre, que siempre sonríe", "Tacaña, que no quiere dar", "Trabajadora, que no descansa"], 1,
   {0: "Busque el contraste.", 2: "Busque el contraste."}, "Pista de <strong>contraste</strong>: «en cambio» la opone a «generoso».")}
{P("Contexto 2", "«El jarabe <strong>palió</strong> la tos, así que por fin pudo dormir». ¿Qué significa?", ["Empeoró, hizo más fuerte", "Provocó, hizo aparecer", "Alivió, hizo menos intensa"], 2,
   {0: "Si pudo dormir, la tos no empeoró.", 1: "Si pudo dormir, la tos no apareció."}, "Pista de <strong>causa y efecto</strong>: si pudo dormir, la tos bajó.")}
{P("Contexto 3", "«El testigo fue <strong>reticente</strong>. Respondía con monosílabos, evitaba mirar al juez y repetía “no recuerdo”». ¿Qué significa?", ["Que no quiere decir lo que sabe", "Que habla con mucha seguridad", "Que está enfermo y muy cansado"], 0,
   {1: "Responde con monosílabos.", 2: "Nada habla de enfermedad."}, "<strong>Sentido general</strong>: todo el párrafo describe a alguien que se calla.")}"""

    mod = "".join(f'<p><span class="num-p" aria-hidden="true">{i}</span>{p}</p>' for i, p in enumerate(MODELO, 1))
    plano = "La vacuna que cruzó el océano. " + " ".join(re.sub("<[^>]+>", "", p) for p in MODELO)
    s2 = f"""<p>Lea el texto. Cuando encuentre un término que no conoce, no se detenga: busque la pista. Después pulse <strong>Mostrar los términos y las pistas</strong>.</p>
<p>{LE.escuchar(plano, "Escuchar el texto")} <button type="button" class="btn-sec" id="btn-21" aria-pressed="false">Mostrar los términos y las pistas</button></p>
<div class="articulo lectura-sub" id="modelo-21"><p><strong>La vacuna que cruzó el océano</strong></p>{mod}</div>
<p class="leyenda-partes" id="ley-21"><span class="ley-s">Término especializado (subrayado continuo)</span><span class="ley-v">Pista de contexto (subrayado de puntos)</span></p>
<p class="fuente">{FUENTES}</p>
<script>(function(){{var b=document.getElementById("btn-21"),t=document.getElementById("modelo-21"),l=document.getElementById("ley-21");b.addEventListener("click",function(){{var on=t.classList.toggle("sub-on");l.classList.toggle("ver",on);b.setAttribute("aria-pressed",on?"true":"false");b.textContent=on?"Ocultar las marcas":"Mostrar los términos y las pistas";}});}})();</script>
{P("Modelo 1", "¿Qué significa «inocular» según el párrafo 1?", ["Ordeñar las vacas para obtener la leche", "Introducir a propósito una sustancia en el cuerpo", "Curar una enfermedad que ya se tiene"], 1,
   {0: "Eso hacían las ordeñadoras, no es inocular.", 2: "No cura: previene."}, "La pista es una <strong>definición</strong> introducida por «es decir».")}
{P("Modelo 2", "«No fue una cura efímera: … se crearon juntas de vacunación para que el trabajo continuara durante años». ¿Qué significa «efímera»?", ["Que cuesta mucho dinero", "Que es muy peligrosa", "Que dura poco tiempo"], 2,
   {0: "Nada habla de dinero.", 1: "Nada habla de peligro."}, "Se opone a «continuara durante años»: <strong>contraste</strong>.")}"""

    s3 = f"""<p>La <strong>etimología</strong> es el origen de una palabra. Saber de dónde viene ayuda a entender por qué significa lo que significa y a recordarla. El español es una lengua de muchas raíces:</p>
{C.tabla("Palabras del español según su origen, con el significado de la raíz", ["Origen", "Palabra", "De dónde viene"],
         [["Latín (la mayor parte del vocabulario)", "candidato", "<em>candidatus</em>, «vestido de blanco»: en Roma, quien aspiraba a un cargo vestía una toga blanqueada."],
          ["Latín", "calcular", "<em>calculus</em>, «piedrecita»: se contaba con piedras."],
          ["Latín", "músculo", "<em>musculus</em>, «ratoncito»: por la forma que hace bajo la piel."],
          ["Latín", "trabajo", "del latín vulgar <em>tripaliare</em>, «torturar», de <em>tripalium</em>, un instrumento de tortura de tres palos."],
          ["Griego", "democracia · teléfono", "<em>demos</em> «pueblo» + <em>kratos</em> «poder» · <em>tele</em> «lejos» + <em>phoné</em> «voz»."],
          ["Árabe (unas cuatro mil palabras, según el cálculo más citado; muchas empiezan por <em>al-</em>)", "almohada · azúcar · ojalá", "<em>Ojalá</em> viene de una expresión árabe que significa «si Dios quiere»."],
          ["Lenguas de América", "huracán · hamaca · canoa (taíno)<br>tomate · aguacate · tiza (náhuatl)", "Palabras que el español tomó de los pueblos del Caribe y de México."]])}
{C.caja("ojo", "La etimología orienta, pero no decide", "<p>Las palabras cambian de significado con los siglos. Hoy <em>trabajo</em> no significa «tortura», ni un candidato tiene que vestir de blanco. Para saber qué significa una palabra hoy, manda el contexto. Y desconfíe de las historias demasiado bonitas: se suele contar que a los soldados romanos se les pagaba con sal, y que de ahí viene <em>salario</em>; la palabra sí viene de <em>sal</em>, pero los historiadores discuten que ese pago existiera.</p>")}
{P("Etimología 1", "«Candidato» viene del latín <em>candidatus</em>, «vestido de blanco». ¿Por qué?", ["Los candidatos debían ser personas de piel muy clara", "En Roma, quien aspiraba a un cargo vestía una toga blanca", "El blanco era el color de los ganadores en Roma"], 1,
   {0: "No tiene que ver con la piel.", 2: "No tiene que ver con ganar."}, "La toga blanqueada distinguía a quien pedía el voto.")}
{P("Etimología 2", "Hoy «trabajo» no significa «tortura», aunque venga de <em>tripalium</em>. ¿Qué enseña esto?", ["La etimología de esa palabra está equivocada", "Hay que usar las palabras con su sentido original", "El significado actual lo decide el uso, no el origen"], 2,
   {0: "La etimología es correcta; el significado cambió.", 1: "El sentido original ya no se usa."}, "Las palabras <strong>cambian</strong> de significado con los siglos.")}"""

    s4 = f"""<p>Las academias de la lengua publican en línea, gratis, las referencias más confiables del español. Cada una sirve para una pregunta distinta:</p>
{C.tabla("Referencias especializadas del español, para qué sirven y un ejemplo de consulta", ["Referencia", "Para qué sirve", "Ejemplo de consulta"],
         [["<a href=\"https://dle.rae.es\" target=\"_blank\" rel=\"noopener\"><em>Diccionario de la lengua española</em></a> (DLE, de la RAE)", "Qué significa una palabra, en cuántos sentidos, de dónde viene y cómo se usa.", "¿Qué significa <em>inocuo</em> y de dónde viene?"],
          ["<a href=\"https://www.rae.es/dpd/\" target=\"_blank\" rel=\"noopener\"><em>Diccionario panhispánico de dudas</em></a> (DPD)", "Cómo se dice o se escribe correctamente cuando duda.", "¿«Detrás mío» o «detrás de mí»? (La norma recomienda <em>detrás de mí</em>.)"],
          ["<a href=\"https://www.asale.org/damer/\" target=\"_blank\" rel=\"noopener\"><em>Diccionario de americanismos</em></a> (de la Asociación de Academias)", "Qué significa una palabra en cada país de América.", "<em>Guagua</em>: «autobús» en Cuba, Puerto Rico y la República Dominicana; «bebé» en los países andinos."],
          ["Glosarios de cada materia", "El significado técnico en ciencias, salud, derecho o economía.", "Las «Palabras clave» de las lecciones de Ciencias y de Estudios Sociales de LearnGED, o los glosarios en español de las agencias del gobierno."]])}
{C.caja("tip", "Un mismo idioma, muchas variantes", "<p>En el GED y en el trabajo usará el español general, el que se entiende en todos los países. El <em>Diccionario de americanismos</em> le ayuda a reconocer cuándo una palabra de su país no la entiende todo el mundo, y a elegir la general cuando escribe para un público amplio.</p>")}
{P("Referencia 1", "Duda entre «detrás mío» y «detrás de mí». ¿Qué referencia consulta?", ["El Diccionario de americanismos", "El Diccionario panhispánico de dudas", "Un glosario de ciencias"], 1,
   {0: "Ese dice qué significa una palabra en cada país.", 2: "Ese da términos técnicos."}, "El <strong>DPD</strong> resuelve las dudas de uso.")}"""

    s5 = f"""<p>Una entrada tiene partes fijas. Esta es una versión simplificada, escrita para la lección, con la misma organización que el DLE:</p>
{entrada("banco", "Del germánico <em>bank</em>, «asiento».", BANCO)}
{C.tabla("Partes de una entrada de diccionario y abreviaturas frecuentes", ["Parte", "Qué le dice"],
         [["Lema", "La palabra, en su forma básica: singular, masculino o infinitivo. Para <em>vacunaron</em> busque <em>vacunar</em>."], ["Etimología", "De qué lengua y de qué palabra viene."],
          ["Acepciones numeradas", "Cada uno de los significados. Su trabajo es elegir el que encaja en su contexto."],
          ["Abreviaturas", "<em>m.</em> masculino · <em>f.</em> femenino · <em>adj.</em> adjetivo · <em>tr.</em> verbo transitivo · <em>intr.</em> intransitivo · <em>prnl.</em> pronominal · <em>coloq.</em> coloquial · <em>desus.</em> en desuso · <em>Am.</em> América · <em>Méx.</em> México"]])}
{P("Entrada 1", "«Donó medio litro al <strong>banco</strong> del hospital». ¿Qué acepción corresponde?", ["La 2: empresa que guarda el dinero de los clientes", "La 1: asiento largo para varias personas", "La 4: lugar donde se guardan sangre u órganos"], 2,
   {0: "Se habla de donar en un hospital.", 1: "Se habla de donar en un hospital."}, "Se habla de donar <strong>sangre</strong> en un hospital.")}
{P("Entrada 2", "Para saber qué significa «vacunaron», ¿qué lema busca?", ["vacunaron", "vacunar", "vacunado"], 1,
   {0: "Los verbos no se buscan conjugados.", 2: "Busque el infinitivo."}, "Los verbos se buscan en <strong>infinitivo</strong>.")}"""

    s6 = f"""<p>Elija un término especializado que haya encontrado esta semana: en una noticia, en un documento del trabajo, en una receta médica o en una lección de ciencias o de estudios sociales. Prepare su ficha:</p>
<ol class="pasos"><li><strong>Palabra</strong> y oración donde la encontró.</li><li><strong>Pista y significado deducido:</strong> qué tipo de pista le dio el contexto y qué cree que significa.</li>
<li><strong>Etimología</strong> según el DLE.</li><li><strong>Acepción</strong> del DLE que corresponde a su oración (con su número).</li><li><strong>Comparación:</strong> ¿acertó con el contexto? ¿Qué le aclaró el diccionario?</li></ol>
{taller("4-2-1", "La ficha de mi palabra", "1. Palabra y oración… 2. Pista y significado… 3. Etimología… 4. Acepción n.º… 5. Comparación…", 5, 60, ["es decir", "pista", "acepción", "del latín", "del griego"],
        ["Nombro la pista y propongo un significado que funciona al sustituirlo.", "Explico cómo el origen ayuda a precisar el significado.", "Elijo la acepción correcta, con su número.", "Comparo lo que deduje con lo que dice el diccionario."])}
<h3>Rúbrica: así se evaluará su ficha</h3>
{C.tabla("Rúbrica de la ficha de vocabulario: tres criterios en cuatro niveles", ["Criterio", "4 · Excelente", "3 · Bien", "2 · En camino", "1 · Inicial"],
         [["Deduce por el contexto", "Nombra la pista y propone un significado que funciona al sustituir", "Significado razonable, sin nombrar la pista", "Significado vago", "No intenta deducir"],
          ["Usa la etimología", "Explica cómo el origen ayuda a precisar el significado", "Copia el origen sin relacionarlo", "Origen incompleto", "Sin etimología"],
          ["Consulta la referencia adecuada", "Elige la acepción correcta, con su número, y compara", "Acepción correcta sin comparar", "Acepción que no corresponde", "Sin consulta"]])}
<p><strong>Total:</strong> 12 puntos.</p>"""

    secciones = [("s1", "Leer el contexto como un detective", s1), ("s2", "Texto modelo: la vacuna que cruzó el océano", s2), ("s3", "La etimología: de dónde viene la palabra", s3),
                 ("s4", "Los diccionarios especializados", s4), ("s5", "Cómo leer una entrada del diccionario", s5), ("s6", "Taller: la ficha de una palabra", s6)]
    tarea = [("Dos fichas más.", "Haga dos fichas como la del taller, con términos de dos materias distintas (por ejemplo, uno de ciencias y uno de estudios sociales)."),
             ("Palabras de todos los días.", "Busque en el DLE tres palabras que use todos los días y anote su etimología. ¿Alguna le sorprendió?"),
             ("Una duda.", "Consulte el DPD sobre una duda que tenga al escribir (por ejemplo, «¿se dice haiga o haya?») y copie la recomendación con sus palabras.")]
    quiz = [
        ("¿Qué pista de contexto anuncia «es decir»?", ["Una definición o reformulación", "Un contraste", "Una causa"], 0, {1: "El contraste lo anuncian «pero», «en cambio».", 2: "La causa la anuncia «porque»."}, "Una <strong>definición</strong>."),
        ("«A diferencia de su jefe, que era <strong>locuaz</strong>, ella hablaba poco». ¿Qué significa «locuaz»?", ["Que habla mucho", "Que llega tarde", "Que manda mucho"], 0, {1: "Busque el contraste.", 2: "Busque el contraste."}, "Se opone a «hablaba poco»."),
        ("¿Cuál es el tercer paso del método para deducir un significado?", ["Sustituir la palabra por el significado propuesto y releer", "Buscar la palabra en el diccionario", "Copiar la oración en el cuaderno"], 0, {1: "En el examen no hay diccionario.", 2: "No comprueba nada."}, "<strong>Sustituir</strong> y releer."),
        ("¿Qué es la <strong>etimología</strong>?", ["El origen de una palabra", "El significado actual de una palabra", "La forma correcta de escribir una palabra"], 0, {1: "Eso lo da la acepción.", 2: "Eso es la ortografía."}, "El <strong>origen</strong>."),
        ("¿De qué lengua vienen «huracán», «hamaca» y «canoa»?", ["Del taíno", "Del árabe", "Del latín"], 0, {1: "No.", 2: "No."}, "Del <strong>taíno</strong>."),
        ("¿De qué lengua vienen «almohada», «azúcar» y «ojalá»?", ["Del árabe", "Del náhuatl", "Del griego"], 0, {1: "No.", 2: "No."}, "Del <strong>árabe</strong>."),
        ("Si la etimología y el contexto no coinciden, ¿qué manda?", ["El contexto", "La etimología", "Ninguno de los dos"], 0, {1: "Las palabras cambian con el tiempo.", 2: "El contexto sí decide."}, "Manda el <strong>contexto</strong>."),
        ("¿Qué referencia resuelve dudas como «¿haiga o haya?»?", ["El Diccionario panhispánico de dudas", "El Diccionario de americanismos", "Un glosario de ciencias"], 0, {1: "Ese explica palabras de cada país.", 2: "Ese explica términos técnicos."}, "El <strong>DPD</strong>."),
        ("¿Qué referencia explica que «guagua» significa «autobús» en Cuba?", ["El Diccionario de americanismos", "El Diccionario panhispánico de dudas", "Un glosario de economía"], 0, {1: "Ese resuelve dudas de uso.", 2: "No."}, "El <strong>Diccionario de americanismos</strong>."),
        ("En una entrada de diccionario, ¿qué es una <strong>acepción</strong>?", ["Cada uno de los significados numerados", "La lengua de la que viene la palabra", "La forma básica de la palabra"], 0, {1: "Eso es la etimología.", 2: "Eso es el lema."}, "Cada <strong>significado</strong> numerado."),
        ("¿Qué indica la abreviatura <em>f.</em> en una entrada?", ["Sustantivo femenino", "Palabra formal", "Uso figurado"], 0, {1: "No.", 2: "No."}, "<strong>Femenino</strong>."),
        ("Para saber qué significa «vacunaron», ¿qué lema busca?", ["vacunar", "vacunaron", "vacuna"], 0, {1: "Los verbos se buscan en infinitivo.", 2: "Es un sustantivo distinto."}, "<strong>Vacunar</strong>, en infinitivo."),
    ]
    filas = [
        ("Contexto", "Nombro la pista y deduzco el significado.", "Deduzco, pero sin nombrar la pista.", "Me quedo en blanco (<a href=\"#s1\">repase la sección 1</a>)."),
        ("Etimología", "Uso el origen para recordar y precisar, sin dejar que decida.", "Conozco algunos orígenes.", "No sé para qué sirve (<a href=\"#s3\">repase la sección 3</a>)."),
        ("Diccionarios", "Elijo la referencia adecuada y la acepción correcta.", "Uso el DLE, pero me pierdo en las acepciones.", "No los uso (<a href=\"#s4\">repase la sección 4</a>)."),
    ]
    cierre = "<p>Ya deduce el significado por el contexto y sabe usar las referencias de las academias. En la próxima lección verá la <strong>ironía, la sátira, la paradoja y el eufemismo</strong>.</p>"
    glosario = [("Pista de contexto", "Información del texto que ayuda a deducir el significado de una palabra."), ("Etimología", "Origen de una palabra."),
                ("Lema", "Forma básica de una palabra en el diccionario."), ("Acepción", "Cada uno de los significados de una palabra."),
                ("DLE", "Diccionario de la lengua española, de la RAE."), ("DPD", "Diccionario panhispánico de dudas.")]
    conexion = ("<p>En la Lección 2.2 del Nivel 3 trabajó las raíces griegas y latinas. Hoy deduce términos especializados por el contexto, como en el GED, y aprende a usar los diccionarios de las academias.</p>"
                "<p><strong>Lo que necesita:</strong> su cuaderno y acceso a internet para consultar el DLE.</p>")
    estd = LE.estandares(["R.4.1"], base=["R.4.2", "L.1.1"])
    return C.pagina_leccion(N, LE.titulo(N), "Del contexto al diccionario, de la raíz al sentido.", ["Vocabulario", "Etimología"],
                            ["<strong>Deducir</strong> el significado con cinco tipos de pistas de contexto.", "<strong>Usar</strong> la etimología para entender y recordar.",
                             "<strong>Elegir</strong> la referencia adecuada: DLE, DPD o Diccionario de americanismos.", "<strong>Leer</strong> una entrada y elegir la acepción correcta."],
                            estd, conexion, secciones, tarea, quiz, filas, cierre, ("2-2", LE.titulo("2-2")), glosario, P)


CTX = [("El informe era <strong>exhaustivo</strong>: no dejaba fuera ningún detalle.", ["Completo, que trata todo a fondo", "Breve, que resume lo esencial", "Confuso, difícil de entender"], "Pista de definición tras los dos puntos."),
       ("Su hermano es generoso; ella, en cambio, es <strong>mezquina</strong>.", ["Tacaña, que no quiere dar", "Alegre, que siempre sonríe", "Trabajadora, que no descansa"], "Contraste con «generoso»."),
       ("El jarabe <strong>palió</strong> la tos, así que por fin pudo dormir.", ["Alivió, hizo menos intensa", "Empeoró, hizo más fuerte", "Provocó, hizo aparecer"], "Causa y efecto: pudo dormir."),
       ("El testigo fue <strong>reticente</strong>: respondía con monosílabos y repetía «no recuerdo».", ["Que no quiere decir lo que sabe", "Que habla con mucha seguridad", "Que llegó tarde a la audiencia"], "Sentido general de la descripción."),
       ("Es un producto <strong>inocuo</strong>, es decir, que no causa ningún daño.", ["Que no hace daño", "Que es muy caro", "Que cura enfermedades"], "Definición con «es decir»."),
       ("A diferencia de su jefe, que era <strong>locuaz</strong>, ella hablaba poco.", ["Que habla mucho", "Que llega tarde", "Que manda mucho"], "Contraste con «hablaba poco»."),
       ("La investigación quiere <strong>dilucidar</strong> qué causó el apagón, porque hasta ahora nadie lo sabe.", ["Aclarar, explicar algo confuso", "Ocultar, esconder la verdad", "Reparar, arreglar lo dañado"], "Si nadie lo sabe, se busca aclararlo."),
       ("Evite las bebidas <strong>estimulantes</strong>, como el café, el té negro o las de energía.", ["Que activan el cuerpo y quitan el sueño", "Que tienen mucho azúcar y engordan", "Que se sirven siempre muy calientes"], "Pista de ejemplo: café, té, energéticas."),
       ("La fama del cantante fue <strong>efímera</strong>: al año siguiente nadie recordaba su nombre.", ["Que dura poco", "Que es enorme", "Que es merecida"], "Definición: nadie lo recordaba un año después."),
       ("El nuevo reglamento es <strong>ambiguo</strong>; cada supervisor lo interpreta a su manera.", ["Que se puede entender de varias formas", "Que es demasiado largo y aburrido", "Que se aplica de forma muy estricta"], "Causa y efecto: cada uno lo interpreta distinto."),
       ("Tras la inundación, el gobierno envió ayuda para <strong>mitigar</strong> los daños.", ["Reducir, hacer menos graves", "Calcular, medir con exactitud", "Ocultar, impedir que se vean"], "La ayuda sirve para que los daños sean menores."),
       ("Era un hombre <strong>parco</strong>: comía poco, hablaba poco y gastaba aún menos.", ["Moderado, que usa poco de todo", "Valiente, que no tiene miedo", "Distraído, que olvida las cosas"], "Los ejemplos describen moderación."),
       ("Los médicos dicen que la enfermedad es <strong>asintomática</strong> al principio, así que muchos no saben que la tienen.", ["Que no da señales o síntomas", "Que se contagia con mucha rapidez", "Que se cura sin medicamentos"], "Causa y efecto; además, a- (sin) + síntoma."),
       ("El acuerdo fue <strong>unánime</strong>: los doce miembros votaron a favor.", ["Con el apoyo de todos", "Con el apoyo de la mitad", "Con muchas discusiones"], "Definición: todos votaron a favor.")]
ETI = [("«Candidato» viene del latín <em>candidatus</em>, «vestido de blanco». ¿Por qué?", ["En Roma, quien aspiraba a un cargo vestía una toga blanca", "Los candidatos debían ser de piel muy clara", "El blanco era el color del partido ganador"], "La toga blanqueada distinguía al aspirante."),
       ("«Calcular» viene de <em>calculus</em>. ¿Qué significaba?", ["Piedrecita", "Número", "Moneda"], "Se contaba con piedrecitas."),
       ("«Músculo» viene de <em>musculus</em>. ¿Qué significaba?", ["Ratoncito", "Brazo fuerte", "Hueso pequeño"], "Por la forma que hace bajo la piel."),
       ("«Vacuna» viene del latín <em>vacca</em>. ¿Por qué?", ["El primer material se obtuvo de las vacas", "La inventó un granjero dueño de vacas", "Al principio solo se vacunaba al ganado"], "Jenner usó la viruela de las vacas."),
       ("¿De qué lengua vienen «huracán», «hamaca» y «canoa»?", ["Del taíno", "Del árabe", "Del latín"], "Lengua de los pueblos del Caribe."),
       ("¿De qué lengua vienen «tomate», «aguacate» y «tiza»?", ["Del náhuatl", "Del griego", "Del taíno"], "Lengua de los mexicas."),
       ("¿De qué lengua vienen «almohada», «azúcar» y «ojalá»?", ["Del árabe", "Del náhuatl", "Del germánico"], "Muchos arabismos empiezan por «al-»."),
       ("«Teléfono» une <em>tele</em> + <em>phoné</em>. ¿Qué significan?", ["«Lejos» y «voz»", "«Aparato» y «sonido»", "«Rápido» y «hablar»"], "Raíces griegas."),
       ("«Democracia» une <em>demos</em> + <em>kratos</em>. ¿Qué significan?", ["«Pueblo» y «poder»", "«Ley» y «gobierno»", "«Voto» y «mayoría»"], "El poder del pueblo."),
       ("«Trabajo» viene de <em>tripalium</em>, un instrumento de tortura. ¿Qué conclusión es correcta?", ["El significado cambió con el tiempo", "Trabajar todavía significa torturar", "La etimología no tiene relación con la palabra"], "El uso cambia el significado."),
       ("«Biografía» une <em>bios</em> + <em>graphé</em>. ¿Qué es entonces?", ["El escrito sobre una vida", "El estudio de los seres vivos", "El dibujo de un paisaje"], "Bios = vida; graphé = escritura."),
       ("«Ojalá» viene de una expresión árabe que significa…", ["«si Dios quiere»", "«buenos días»", "«mucha suerte»"], "Por eso expresa un deseo."),
       ("Se dice que «salario» viene de que en Roma se pagaba con sal. ¿Qué es lo más preciso?", ["La palabra viene de «sal», pero ese pago es discutido", "Es un hecho comprobado en todos los documentos", "La palabra no tiene ninguna relación con la sal"], "Distinga el origen de la palabra de la historia que se cuenta."),
       ("«Asintomático» se forma con <em>a-</em> + síntoma. ¿Qué aporta <em>a-</em>?", ["Negación: «sin»", "Repetición: «otra vez»", "Lugar: «hacia»"], "Prefijo griego de negación, como en «anormal».")]
ENT = {"banco": ["Asiento largo para varias personas.", "Empresa que guarda el dinero de sus clientes y presta.", "Conjunto numeroso de peces.", "Lugar donde se guardan sangre u órganos para usarlos en medicina."],
       "pieza": ["Parte de un conjunto o de una máquina.", "Obra musical o de teatro.", "Habitación de una casa.", "Figura de un juego de mesa, como el ajedrez."],
       "operación": ["Intervención del cirujano sobre el cuerpo.", "Cálculo matemático, como la suma o la división.", "Negocio de compra o venta.", "Acción organizada de policías o soldados."],
       "derecho": ["<em>adj.</em> Recto, que no se tuerce.", "<em>adj.</em> Del lado opuesto al corazón.", "<em>m.</em> Facultad de hacer o exigir lo que la ley permite.", "<em>m.</em> Ciencia que estudia las leyes."]}
GEN = {"banco": "<em>m.</em>", "pieza": "<em>f.</em>", "operación": "<em>f.</em>", "derecho": ""}
DIC = [("banco", "Donó medio litro al <strong>banco</strong> del hospital.", 4, [2, 1], "Donar sangre en un hospital."), ("banco", "Desde el barco vimos un <strong>banco</strong> plateado bajo el agua.", 3, [1, 2], "Peces bajo el agua."),
       ("banco", "Abrió una cuenta de ahorros en el <strong>banco</strong> del barrio.", 2, [4, 3], "Cuenta de ahorros: empresa financiera."), ("pieza", "Se rompió una <strong>pieza</strong> del motor.", 1, [2, 4], "Parte de una máquina."),
       ("pieza", "La orquesta tocó una <strong>pieza</strong> de Piazzolla.", 2, [3, 1], "Obra musical."), ("pieza", "Perdió la reina y otras dos <strong>piezas</strong> antes de rendirse.", 4, [1, 2], "Figuras del ajedrez."),
       ("pieza", "Alquilan una <strong>pieza</strong> con baño propio. (Uso de varios países de América.)", 3, [1, 4], "Habitación."), ("operación", "La <strong>operación</strong> de rodilla duró dos horas.", 1, [3, 4], "Intervención del cirujano."),
       ("operación", "La policía montó una <strong>operación</strong> contra el contrabando.", 4, [3, 1], "Acción organizada de la policía."), ("operación", "Resuelva primero la <strong>operación</strong> que está entre paréntesis.", 2, [1, 4], "Cálculo matemático."),
       ("derecho", "Todos tienen <strong>derecho</strong> a un abogado.", 3, [4, 1], "Facultad que da la ley."), ("derecho", "Estudia <strong>Derecho</strong> en la universidad.", 4, [3, 2], "Ciencia de las leyes."),
       ("derecho", "Se lastimó el brazo <strong>derecho</strong>.", 2, [1, 3], "Lado opuesto al corazón."), ("derecho", "Ponga el cuadro <strong>derecho</strong>, que está torcido.", 1, [2, 4], "Recto.")]


def mini_entrada(p):
    g = GEN[p]
    return f'<div class="entrada-dicc"><p class="lema">{p}</p><ol>' + "".join(f"<li>{(g + ' ') if g else ''}{a}</li>" for a in ENT[p]) + "</ol></div>"


def practica():
    m1 = [it(f'<div class="texto-breve"><p>{p}</p></div><p><strong>¿Qué significa la palabra en negrita?</strong></p>', o, n, "Busque la pista: ¿definición, ejemplo, contraste, causa y efecto o sentido general?") for p, o, n in CTX]
    m2 = [it(f"<p><strong>{p}</strong></p>", o, n, "Piense en la raíz y en la historia de la palabra; recuerde que el significado actual lo decide el uso.") for p, o, n in ETI]
    m3 = [it(f'<div class="texto-breve"><p>«{o}»</p></div>{mini_entrada(p)}<p><strong>¿Qué acepción corresponde?</strong></p>', [f"Acepción {k}", f"Acepción {d[0]}", f"Acepción {d[1]}"], n,
             "Pruebe cada acepción en la oración: ¿cuál tiene sentido?") for p, o, k, d, n in DIC]
    mods = [("contexto", "El significado por el contexto", C.om("m1", "Deduzca el significado de la palabra en negrita.") + '<p class="fuente">Oraciones creadas para practicar.</p>'),
            ("origen", "El origen de la palabra", C.om("m2", "Elija la respuesta sobre el origen de la palabra.")),
            ("acepcion", "La acepción que corresponde", C.om("m3", "Lea la oración y la entrada, y elija la acepción que corresponde.") + '<p class="fuente">Entradas simplificadas, escritas para la práctica.</p>')]
    js = C.js_datos("M1", m1) + C.js_datos("M2", m2) + C.js_datos("M3", m3) + 'creaBanco("m1", M1);\ncreaBanco("m2", M2);\ncreaBanco("m3", M3);\n'
    return C.pagina_practica(N, LE.titulo(N), "Tres actividades · los ejercicios cambian cada vez · dos intentos en cada uno", mods, js)


if __name__ == "__main__":
    LE.construye(N, leccion, practica, horas="Unas 3 a 4 horas")
