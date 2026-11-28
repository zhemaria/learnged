# -*- coding: utf-8 -*-
"""LearnGED · Artes del lenguaje (español) · Nivel 4 · Lección 5.2 · Documentos fundacionales y análisis crítico de fuentes.
Fuente: clases_leng4/clase_5-2.html (GEDparaHispanos) y gramatica/n4-l5-2.html, adaptadas al marco de LearnGED.
Textos de dominio público (traducciones de la lección): Declaración de Independencia (1776); Preámbulo de la Constitución (1787);
Primera Enmienda (1791); Decimonovena Enmienda (1920); Frederick Douglass, «What to the Slave Is the Fourth of July?» (Rochester, 5 de julio de 1852);
Abraham Lincoln, Discurso de Gettysburg (19 de noviembre de 1863).
Uso: python3 tools/build_leng4_5_2.py
"""
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_es as LE
from leng_es import C
from build_leng2_7_1 import taller
from build_leng3_6_1 import it

LE.nivel(4)
N = "5-2"
DEC_URL = "/es/estudios-sociales/fuentes/declaracion-independencia-1776.html"


def doc(cab, citas, orig="", nota=""):
    cs = "".join(f"<p>«{c}».</p>" for c in citas)
    o = f'<p class="fuente">Original en inglés: <span lang="en">«{orig.rstrip('.')}»</span>.</p>' if orig else ""
    n = f"<p>{nota}</p>" if nota else ""
    return f'<div class="texto-breve"><p><strong>{cab}</strong></p>{n}{cs}{o}</div>'


def leccion():
    P = C.Practicas()
    s1 = f"""<p>El examen de Artes del lenguaje del GED incluye pasajes de los documentos fundacionales de los Estados Unidos y de los textos que, a lo largo de la historia, han discutido con ellos. No se trata de saber historia de memoria, sino de leerlos como cualquier argumento: ¿de qué premisas parten?, ¿qué evidencia ofrecen?, ¿desde qué punto de vista se interpretan? En esta lección leerá tres textos que forman una conversación de casi noventa años sobre una sola frase: «todos los hombres son creados iguales».</p>
{C.tabla("Los tres documentos fundacionales de los Estados Unidos", ["Documento", "Año", "Qué hace"],
         [["Declaración de Independencia", "1776", "Explica por qué las trece colonias se separan de Gran Bretaña y en qué principios se basa el nuevo país."],
          ["Constitución", "1787", "Organiza el gobierno: los tres poderes y sus límites."],
          ["Carta de Derechos (primeras diez enmiendas)", "1791", "Protege libertades como la de expresión, de prensa y de religión."]])}
<p>A estos documentos les respondieron después muchas voces: abolicionistas, sufragistas, líderes de los derechos civiles, presidentes. Ese diálogo a través de los siglos se llama a veces <strong>la gran conversación estadounidense</strong>, y el GED la trata como un solo gran tema: ¿cumple el país lo que prometió?</p>
{P("Documentos 1", "¿Qué documento organiza el gobierno en tres poderes?", ["La Declaración de Independencia", "La Constitución", "La Carta de Derechos"], 1,
   {0: "Explica la separación de Gran Bretaña.", 2: "Protege libertades."}, "La <strong>Constitución</strong> (1787).")}"""

    s2 = f"""<p>Una <strong>premisa</strong> es una idea que el autor acepta como punto de partida para razonar. Todo argumento descansa en premisas; algunas se dicen y otras quedan implícitas.</p>
{C.tabla("Premisas explícitas e implícitas con ejemplos", ["Tipo", "Ejemplo de argumento", "Premisa"],
         [["Explícita", "«Todos los niños tienen derecho a la educación; por eso la escuela debe ser gratuita».", "«Todos los niños tienen derecho a la educación»."],
          ["Implícita", "«La escuela debe ser gratuita, porque si cuesta, los pobres no podrán ir».", "(No dicha) Que todos, también los pobres, deben poder estudiar."]])}
<p>Para evaluar una premisa, pregúntese: ¿es aceptable?, ¿la comparte el lector?, ¿se aplica a todos los casos que el autor dice?, ¿la contradice algún hecho?</p>
{P("Premisa 1", "«La escuela debe ser gratuita, porque si cuesta, los pobres no podrán ir». ¿Cuál es la premisa implícita?", ["Que los pobres no quieren estudiar", "Que la escuela privada es mejor", "Que todos deben poder estudiar"], 2,
   {0: "El argumento supone lo contrario.", 1: "No habla de escuelas privadas."}, "Sin esa idea, el argumento no funciona.")}"""

    s3 = f"""{doc("Declaración de Independencia · 4 de julio de 1776 · fragmento del segundo párrafo",
               ["Sostenemos como evidentes estas verdades: que todos los hombres son creados iguales; que son dotados por su Creador de ciertos derechos inalienables; que entre estos están la vida, la libertad y la búsqueda de la felicidad. Que para garantizar estos derechos se instituyen entre los hombres los gobiernos, que derivan sus poderes legítimos del consentimiento de los gobernados. Que cuando quiera que una forma de gobierno se haga destructora de estos fines, el pueblo tiene el derecho a reformarla o abolirla…"],
               "We hold these truths to be self-evident, that all men are created equal…")}
<p class="fuente">Traducción de la lección. Dominio público. El documento completo está en el <a href="{DEC_URL}">Archivo de fuentes de Estudios Sociales</a>.</p>
{C.tabla("Análisis del argumento del fragmento de la Declaración", ["Paso del argumento", "Qué dice"],
         [["Premisa 1", "Todos los hombres son creados iguales y tienen derechos que nadie les puede quitar."],
          ["Premisa 2", "Los gobiernos existen para proteger esos derechos, y su poder viene del consentimiento del pueblo."],
          ["Conclusión", "Si un gobierno destruye esos derechos, el pueblo puede cambiarlo o abolirlo (y por eso las colonias se separan)."]])}
{C.caja("tip", "«Evidentes»", "<p>Los autores no ofrecen evidencia para la premisa 1: la declaran <strong>evidente</strong>, es decir, tan clara que no necesita demostración. Es una decisión retórica poderosa, y también un punto que otros podrán discutir: ¿a quiénes incluía, en la práctica, ese «todos»? En 1776 la esclavitud era legal en las trece colonias.</p>")}
{P("Declaración 1", "En el argumento de la Declaración, ¿qué es «el pueblo tiene el derecho a reformarla o abolirla»?", ["Una premisa", "La conclusión", "Una evidencia con datos"], 1,
   {0: "Es lo que se deduce de las premisas.", 2: "No hay datos en el fragmento."}, "Se sigue de las dos premisas.")}"""

    s4 = f"""{doc("Frederick Douglass · «¿Qué es para el esclavo el 4 de julio?» · Rochester, Nueva York, 5 de julio de 1852 · fragmentos",
               ["Este 4 de julio es de ustedes, no mío. Ustedes pueden alegrarse; yo debo estar de luto",
                "¿Qué es para el esclavo estadounidense su 4 de julio? Respondo: un día que le revela, más que todos los demás días del año, la enorme injusticia y la crueldad de las que es víctima constante"],
               "This Fourth July is yours, not mine. You may rejoice, I must mourn.",
               "Douglass había escapado de la esclavitud en 1838 y era el abolicionista más conocido del país. Una sociedad antiesclavista de Rochester lo invitó a dar el discurso de la fiesta nacional.")}
{doc("Abraham Lincoln · Discurso de Gettysburg · Pensilvania, 19 de noviembre de 1863 · fragmentos",
     ["Hace ochenta y siete años, nuestros padres hicieron nacer en este continente una nueva nación, concebida en la libertad y consagrada a la proposición de que todos los hombres son creados iguales",
      "…que esta nación, bajo Dios, tenga un nuevo nacimiento de la libertad, y que el gobierno del pueblo, por el pueblo y para el pueblo no desaparezca de la Tierra"],
     "…dedicated to the proposition that all men are created equal.",
     "En plena Guerra Civil, el presidente habló en la inauguración de un cementerio para los soldados muertos en la batalla de Gettysburg.")}
<p class="fuente">Traducciones de la lección. Ambos textos son de dominio público.</p>
{C.caja("tip", "Ochenta y siete años", "<p>Lincoln cuenta desde 1776: habla de la Declaración, no de la Constitución. Y la llama <strong>proposición</strong>: una idea que hay que demostrar, no algo ya cumplido.</p>")}
{P("Fuentes 1", "¿Por qué Lincoln dice «hace ochenta y siete años»?", ["Porque cuenta desde la Constitución de 1787", "Porque cuenta desde la Declaración de 1776", "Porque era su edad cuando habló"], 1,
   {0: "1863 − 1787 = 76.", 2: "No."}, "1863 − 87 = <strong>1776</strong>.")}"""

    s5 = f"""{C.tabla("Comparación de las interpretaciones de Douglass y de Lincoln sobre la Declaración", ["Pregunta", "Douglass (1852)", "Lincoln (1863)"],
         [["¿Acepta la premisa de la igualdad?", "Sí: la usa para juzgar al país.", "Sí: la llama el propósito de la nación."],
          ["¿Se ha cumplido?", "No: la esclavitud la contradice cada día.", "Todavía no del todo: la guerra la pone a prueba."],
          ["Perspectiva", "Hombre que fue esclavizado, ante un público libre.", "Presidente, ante las tumbas de soldados."],
          ["Tono", "Acusador, doloroso.", "Solemne, esperanzado."],
          ["Propósito", "Que los oyentes vean la hipocresía de celebrar la libertad con esclavitud.", "Que el sacrificio de los soldados sirva para «un nuevo nacimiento de la libertad»."]])}
{C.caja("tip", "Coinciden en la premisa, difieren en el juicio", "<p>Los dos creen en la frase de 1776. Douglass mide la distancia entre la promesa y la realidad; Lincoln propone cerrar esa distancia. Ninguno rechaza la Declaración: los dos la reclaman. Por eso se habla de una «conversación».</p>")}
{P("Interpretación 1", "¿Qué premisa comparten Douglass y Lincoln?", ["La igualdad que afirma la Declaración", "Que la Declaración debe abolirse", "Que el 4 de julio no debe celebrarse"], 0,
   {1: "Los dos la reclaman.", 2: "Lincoln no dice eso."}, "Los dos reclaman la frase de <strong>1776</strong>.")}"""

    s6 = f"""<p>Para analizar críticamente una fuente histórica, aplique estas cuatro preguntas:</p>
{C.tabla("Cuatro preguntas para el análisis crítico de una fuente histórica, aplicadas a Douglass", ["Pregunta", "Aplicada a Douglass"],
         [["¿Quién habla, cuándo y para quién?", "Un abolicionista que escapó de la esclavitud, en 1852, ante un público que celebraba la independencia."],
          ["¿De qué premisa parte?", "De la de la Declaración: todos son creados iguales."],
          ["¿Qué evidencia ofrece?", "La existencia de la esclavitud: un hecho que nadie podía negar en 1852."],
          ["¿Se sostiene la conclusión?", "Sí: si la premisa es la igualdad y la realidad es la esclavitud, celebrar la libertad sin incluir a todos es contradictorio."]])}
{C.caja("ojo", "El contexto sirve para entender", "<p>No es una excusa ni una acusación. Saber que Lincoln habló en plena guerra explica su tono de esperanza y sacrificio; saber que Douglass habló un día después de la fiesta nacional explica su elección: no quiso celebrar el 4 de julio.</p>")}
{C.caja("tip", "Si tiene con quién practicar: «Dos interpretaciones»", "<p>Lean en voz alta la frase de la Declaración. Una persona la defiende como lo haría Lincoln; la otra la cuestiona como lo haría Douglass. Después, cambien los papeles.</p>")}
{P("Crítica 1", "Interpretación: «Para Lincoln, la igualdad era una meta todavía no alcanzada». ¿Qué evidencia la sostiene mejor?", ["Habló en noviembre de 1863", "La llama «proposición» y pide «un nuevo nacimiento de la libertad»", "Contó «ochenta y siete años» desde 1776"], 1,
   {0: "La fecha no dice nada de la meta.", 2: "Es un cálculo de tiempo, no una valoración."}, "Una proposición se pone a prueba; un nuevo nacimiento supone que falta algo.")}"""

    s7 = f"""<p>Escriba un párrafo de 5 a 7 oraciones que responda: ¿cómo interpretan Douglass y Lincoln la frase «todos los hombres son creados iguales», y qué evidencia sostiene cada interpretación? Incluya la perspectiva de cada uno, una cita de cada fuente y su evaluación de la premisa.</p>
{taller("4-5-2", "Dos interpretaciones de una promesa", "Douglass y Lincoln parten de la misma premisa:… Douglass, que…, sostiene que… («…»). Lincoln, en cambio,… («…»). La premisa…", 5, 90,
        ["premisa", "perspectiva", "en cambio", "coinciden", "difieren"], ["Digo quién habla, cuándo y para quién.", "Incluyo una cita de cada fuente.", "Señalo en qué coinciden y en qué difieren.", "Evalúo la premisa y la evidencia."])}
<h3>Rúbrica: así se evaluará su análisis</h3>
{C.tabla("Rúbrica del análisis crítico de fuentes: tres criterios en cuatro niveles", ["Criterio", "4 · Excelente", "3 · Bien", "2 · En camino", "1 · Inicial"],
         [["Analiza críticamente la fuente", "Considera quién habla, cuándo, para quién y con qué propósito", "Considera dos de esos aspectos", "Solo resume la fuente", "No la analiza"],
          ["Compara puntos de vista", "Señala en qué coinciden y en qué difieren, con una cita de cada uno", "Compara con una sola cita", "Describe cada fuente por separado", "No compara"],
          ["Evalúa premisas y evidencias", "Identifica la premisa y juzga si la evidencia la sostiene", "Identifica la premisa sin juzgarla", "Confunde premisa y conclusión", "No las evalúa"]])}
<p><strong>Total:</strong> 12 puntos.</p>"""

    secciones = [("s1", "Los documentos fundacionales y la gran conversación", s1), ("s2", "Premisas: el punto de partida", s2), ("s3", "Fuente 1: la Declaración de Independencia (1776)", s3),
                 ("s4", "Fuentes 2 y 3: Douglass (1852) y Lincoln (1863)", s4), ("s5", "Dos interpretaciones de una misma promesa", s5), ("s6", "Evaluar premisas, evidencias y contexto", s6),
                 ("s7", "Taller: analice una interpretación", s7)]
    tarea = [("El taller.", "Termine su análisis y revíselo con la rúbrica."),
             ("Archivo de fuentes.", "Elija un documento del <a href=\"/es/estudios-sociales/fuentes/\">Archivo de fuentes de Estudios Sociales</a> y anote su premisa principal y quién la podría discutir."),
             ("Continúe la conversación.", "Escriba tres o cuatro oraciones sobre cómo leería hoy la frase de 1776 una persona de su comunidad.")]
    quiz = [
        ("¿Qué es una <strong>premisa</strong>?", ["La idea que el autor acepta como punto de partida", "La conclusión a la que llega el autor", "El título de un documento"], 0, {1: "La conclusión sale de las premisas.", 2: "No."}, "El <strong>punto de partida</strong>."),
        ("¿Qué es una premisa <strong>implícita</strong>?", ["Una idea que el argumento supone sin decirla", "Una idea escrita al principio del texto", "Una cita de otro autor"], 0, {1: "Esa sería explícita.", 2: "No."}, "No está dicha, pero el argumento la necesita."),
        ("¿Qué hace la Carta de Derechos?", ["Protege libertades como la de expresión y la de prensa", "Declara la separación de Gran Bretaña", "Crea los tres poderes del gobierno"], 0, {1: "Eso es la Declaración.", 2: "Eso es la Constitución."}, "Las primeras diez <strong>enmiendas</strong> (1791)."),
        ("¿Por qué la Declaración llama «evidentes» a sus verdades?", ["Para presentarlas como claras sin necesidad de demostrarlas", "Porque las había demostrado un científico", "Porque eran leyes de Gran Bretaña"], 0, {1: "No ofrece pruebas.", 2: "No."}, "Una decisión <strong>retórica</strong>."),
        ("¿Qué hecho de 1776 permite cuestionar el «todos» de la Declaración?", ["La esclavitud era legal en las trece colonias", "Las colonias tenían rey propio", "No existía la imprenta"], 0, {1: "No.", 2: "No."}, "La práctica contradecía la premisa."),
        ("¿Desde qué perspectiva habla Douglass?", ["La de un hombre que escapó de la esclavitud", "La de un presidente en guerra", "La de un rey británico"], 0, {1: "Ese es Lincoln.", 2: "No."}, "Escapó en <strong>1838</strong>."),
        ("«Este 4 de julio es de ustedes, no mío». ¿Qué tono tiene?", ["Acusador y doloroso", "Solemne y esperanzado", "Neutro e informativo"], 0, {1: "Ese es el de Lincoln.", 2: "Hay mucha emoción."}, "Mide la distancia entre la promesa y la realidad."),
        ("Lincoln llama a la igualdad «proposición». ¿Qué sugiere?", ["Que es una idea que todavía hay que demostrar", "Que es una ley ya cumplida", "Que es una idea falsa"], 0, {1: "No.", 2: "La defiende."}, "Una meta <strong>por cumplir</strong>."),
        ("¿En qué coinciden Douglass y Lincoln?", ["En la premisa de la igualdad", "En el tono de sus discursos", "En la fecha de sus discursos"], 0, {1: "Sus tonos difieren.", 2: "1852 y 1863."}, "Los dos reclaman la frase de 1776."),
        ("¿En qué difieren?", ["En su juicio: Douglass acusa; Lincoln propone cumplirla", "En que uno rechaza la Declaración", "En que uno habla de la Constitución"], 0, {1: "Ninguno la rechaza.", 2: "Los dos hablan de la Declaración."}, "Mismo punto de partida, distinto <strong>juicio</strong>."),
        ("¿Para qué sirve conocer el contexto de una fuente?", ["Para entender sus elecciones de tono y propósito", "Para excusar lo que dice el autor", "Para no tener que leer la fuente"], 0, {1: "No es una excusa.", 2: "No."}, "El contexto sirve para <strong>entender</strong>."),
        ("¿Qué pregunta NO forma parte del análisis crítico de una fuente?", ["¿Cuántas palabras tiene el documento?", "¿Quién habla, cuándo y para quién?", "¿Qué evidencia ofrece?"], 0, {1: "Sí forma parte.", 2: "Sí forma parte."}, "La longitud no importa."),
    ]
    filas = [
        ("Premisas", "Identifico premisas explícitas e implícitas y las evalúo.", "Identifico las explícitas.", "Las confundo con la conclusión (<a href=\"#s2\">repase la sección 2</a>)."),
        ("Interpretaciones", "Comparo en qué coinciden y en qué difieren dos fuentes.", "Describo cada fuente.", "No veo la relación (<a href=\"#s5\">repase la sección 5</a>)."),
        ("Contexto", "Uso el contexto para entender el tono y el propósito.", "Conozco el contexto.", "Lo ignoro (<a href=\"#s6\">repase la sección 6</a>)."),
    ]
    cierre = "<p>Ya lee los documentos fundacionales como argumentos y compara interpretaciones. En la próxima lección aprenderá a <strong>integrar fuentes de varios formatos</strong>: textos, tablas y gráficas.</p>"
    glosario = [("Documentos fundacionales", "Textos que crearon el país y sus reglas: la Declaración, la Constitución y la Carta de Derechos."),
                ("Premisa", "Idea que se acepta como punto de partida."), ("Premisa implícita", "La que el argumento supone sin decirla."),
                ("Inalienable", "Que no se puede quitar ni ceder."), ("Proposición", "Idea que se presenta para ser demostrada."), ("Abolicionista", "Persona que luchaba por acabar con la esclavitud.")]
    conexion = ("<p>En la Lección 5.3 del Nivel 3 trabajó con fuentes primarias y secundarias. Hoy lee tres fuentes primarias que conversan entre sí durante casi noventa años.</p>"
                "<p><strong>Lo que necesita:</strong> su cuaderno; si quiere, la Declaración completa en el Archivo de fuentes.</p>")
    estd = LE.estandares(["R.8.6", "R.9.3"], base=["R.6.1"])
    return C.pagina_leccion(N, LE.titulo(N), "Una sola frase, casi noventa años de conversación.", ["Fuentes", "Historia"],
                            ["<strong>Identificar</strong> la premisa y la conclusión de un documento fundacional.", "<strong>Distinguir</strong> premisas explícitas e implícitas.",
                             "<strong>Comparar</strong> dos interpretaciones de una misma promesa.", "<strong>Analizar</strong> una fuente según quién habla, cuándo, para quién y con qué propósito."],
                            estd, conexion, secciones, tarea, quiz, filas, cierre, ("5-3", LE.titulo("5-3")), glosario, P)


DEC = "Declaración de Independencia (1776): «Sostenemos como evidentes estas verdades: que todos los hombres son creados iguales; que son dotados por su Creador de ciertos derechos inalienables; que entre estos están la vida, la libertad y la búsqueda de la felicidad»."
PRE = "Preámbulo de la Constitución (1787): «Nosotros, el pueblo de los Estados Unidos, a fin de formar una unión más perfecta, establecer la justicia, asegurar la tranquilidad interior, proveer a la defensa común, promover el bienestar general y asegurar para nosotros y para nuestra posteridad los beneficios de la libertad, ordenamos y establecemos esta Constitución para los Estados Unidos de América»."
EN1 = "Primera Enmienda (1791): «El Congreso no hará ninguna ley que establezca una religión oficial o que prohíba su libre ejercicio; ni que limite la libertad de expresión o de prensa, ni el derecho del pueblo a reunirse pacíficamente y a pedir al gobierno que repare sus agravios»."
EN19 = "Decimonovena Enmienda (1920): «El derecho de los ciudadanos de los Estados Unidos al voto no será negado ni limitado por los Estados Unidos ni por ningún estado por razón de sexo»."
PREM = [(DEC, "¿Cuál es la premisa central?", ["Todos son creados iguales y tienen derechos inalienables", "Las colonias deben separarse de Gran Bretaña", "El gobierno debe tener tres poderes"], "Es el punto de partida; la separación es la conclusión."),
        (PRE, "¿De quién dice el Preámbulo que procede la Constitución?", ["Del pueblo de los Estados Unidos", "Del rey de Gran Bretaña", "De los gobernadores de cada estado"], "«Nosotros, el pueblo…»."),
        (PRE, "¿Qué premisa implícita hay en «Nosotros, el pueblo… ordenamos y establecemos esta Constitución»?", ["Que la autoridad del gobierno viene del pueblo", "Que el pueblo no necesita ningún gobierno", "Que la Constitución no se puede cambiar"], "Por eso es el pueblo quien la establece."),
        (EN1, "¿Qué premisa implícita sostiene la Primera Enmienda?", ["Que el gobierno no debe controlar lo que la gente cree, dice o publica", "Que todos los ciudadanos deben tener la misma religión", "Que la prensa debe ser propiedad del gobierno del país"], "Por eso limita al Congreso."),
        (EN19, "¿Qué hecho anterior supone esta enmienda?", ["Que antes de 1920 a muchas mujeres se les negaba el voto", "Que antes de 1920 nadie podía votar en el país", "Que en 1920 se creó el Congreso de la nación"], "Una enmienda corrige algo que ocurría."),
        ("«Todos los niños tienen derecho a la educación; por eso la escuela pública debe ser gratuita».", "¿Qué tipo de premisa es «todos los niños tienen derecho a la educación»?", ["Explícita", "Implícita", "No es una premisa"], "Está dicha en el argumento."),
        ("«La escuela debe ser gratuita, porque si cuesta, los pobres no podrán ir».", "¿Cuál es la premisa implícita?", ["Que todos, también los pobres, deben poder estudiar", "Que los pobres no quieren estudiar", "Que la escuela privada es mejor"], "Sin esa idea, el argumento no funciona."),
        (DEC, "¿Qué pregunta permite evaluar críticamente la premisa en el contexto de 1776?", ["¿A quiénes incluía, en la práctica, ese «todos»?", "¿Cuántas páginas tenía la Declaración?", "¿En qué ciudad se firmó la Declaración?"], "La esclavitud era legal: la práctica contradecía la premisa.")]
AB = "Analista A: «La Declaración fue una promesa que el país tardó siglos en cumplir». Analista B: «La Declaración fue una hipocresía, porque la firmaron dueños de esclavos»."
INT = [(AB, "¿En qué coinciden?", ["En que la práctica no estaba a la altura de la frase", "En que la Declaración no tiene ningún valor", "En que la igualdad ya se cumplió en 1776"], "Los dos ven la distancia entre promesa y realidad."),
       (AB, "¿En qué difieren?", ["A ve una promesa por cumplir; B, una contradicción de origen", "A habla de la Constitución y B, de la Declaración", "A está en contra de la igualdad y B, a favor de ella"], "Mismo hecho, distinto juicio."),
       ("Douglass (1852): «Este 4 de julio es de ustedes, no mío». Lincoln (1863): la nación está «consagrada a la proposición de que todos los hombres son creados iguales».", "¿Qué premisa comparten?", ["La igualdad que afirma la Declaración", "Que la Declaración debe abolirse", "Que el 4 de julio no debe celebrarse"], "Los dos reclaman la frase de 1776."),
       (PRE + "<br>Analista A: «El Preámbulo describe el gobierno ideal». Analista B: «El Preámbulo dice para qué sirve el gobierno; si no lo cumple, el pueblo puede exigirlo».", "¿Qué interpretación se apoya más en el texto?", ["La de B, porque el Preámbulo enumera fines concretos", "La de A, porque el Preámbulo describe un país perfecto", "Ninguna: el Preámbulo no tiene sentido político"], "«A fin de…» enumera propósitos."),
       (EN1 + "<br>Analista A: «La enmienda permite decir cualquier cosa sin consecuencias». Analista B: «La enmienda limita lo que el Congreso puede hacer contra la libertad de expresión».", "¿Qué interpretación es más fiel al texto?", ["La de B: el texto habla de lo que el Congreso no hará", "La de A: el texto dice que no hay consecuencias", "Las dos dicen exactamente lo mismo"], "A va demasiado lejos: el texto limita al gobierno."),
       (EN19 + "<br>Analista A: «Fue una conquista de décadas de lucha de las sufragistas». Analista B: «Fue una ley que el Congreso decidió aprobar un día».", "¿Qué distingue la perspectiva de A?", ["Pone el foco en quienes lucharon por el cambio", "Pone el foco en el procedimiento legal", "No toma ninguna perspectiva"], "Las dos pueden ser ciertas; difieren en lo que destacan."),
       ("Un historiador escribe sobre la Declaración en 1876, en el centenario. Otro escribe en 1963, durante el movimiento por los derechos civiles.", "¿Por qué podrían interpretarla de forma distinta?", ["Su contexto influye en lo que ven en el documento", "Leyeron dos textos distintos de la Declaración", "Uno de los dos no sabía leer el inglés antiguo"], "El contexto de quien interpreta importa."),
       ("Lincoln llama a la igualdad «proposición»; Douglass dice que el 4 de julio revela la injusticia que sufre el esclavo.", "¿Qué tono distingue a cada uno?", ["Lincoln, solemne y esperanzado; Douglass, acusador", "Lincoln, irónico y burlón; Douglass, alegre", "Los dos, neutros e informativos"], "Perspectiva y propósito distintos.")]
EV = [("Interpretación: «La Constitución se presenta como obra del pueblo y no de un rey».", ["«Nosotros, el pueblo de los Estados Unidos… ordenamos y establecemos»", "«proveer a la defensa común»", "«para los Estados Unidos de América»"], "El sujeto que establece es el pueblo."),
      ("Interpretación: «Douglass usa la propia premisa del país para acusarlo».", ["Habla de la libertad que se celebra el 4 de julio mientras existe la esclavitud", "Habló en el Corinthian Hall de Rochester, en el estado de Nueva York", "Había escapado de la esclavitud en 1838, catorce años antes"], "El contraste entre la fiesta de la libertad y la esclavitud."),
      ("Interpretación: «Para Lincoln, la igualdad era una meta todavía no alcanzada».", ["La llama «proposición» y pide «un nuevo nacimiento de la libertad»", "Habló en noviembre de 1863, en plena Guerra Civil", "Contó «ochenta y siete años» desde 1776"], "Una proposición se pone a prueba; un nuevo nacimiento supone que falta algo."),
      ("Interpretación: «La Primera Enmienda protege también la protesta pacífica».", ["«el derecho del pueblo a reunirse pacíficamente y a pedir al gobierno que repare sus agravios»", "«El Congreso no hará ninguna ley que establezca una religión oficial»", "«la libertad de expresión o de prensa»"], "Reunirse y reclamar al gobierno."),
      ("Interpretación: «Antes de 1920, el sexo de una persona podía impedirle votar».", ["Que la enmienda prohíba negar el voto «por razón de sexo»", "Que la enmienda se refiera a los «ciudadanos»", "Que la enmienda se aprobara en el siglo XX"], "Se prohíbe lo que estaba ocurriendo."),
      ("Interpretación: «La Declaración no ofrece pruebas de su premisa principal».", ["Llama a esas verdades «evidentes»", "Habla de la «búsqueda de la felicidad»", "Menciona al «Creador» de los hombres"], "Evidente: no necesita demostración."),
      ("Interpretación: «Según la Declaración, un gobierno que no protege los derechos pierde su legitimidad».", ["«cuando una forma de gobierno se haga destructora de estos fines, el pueblo tiene el derecho a reformarla o abolirla»", "«todos los hombres son creados iguales»", "«entre estos están la vida, la libertad»"], "La conclusión del argumento."),
      ("Interpretación: «El Preámbulo piensa también en las generaciones futuras».", ["«para nosotros y para nuestra posteridad»", "«formar una unión más perfecta»", "«establecer la justicia»"], "Posteridad: los que vendrán.")]


def tb(t, q): return f'<div class="texto-breve"><p>{t}</p></div><p><strong>{q}</strong></p>'


def practica():
    m1 = [it(tb(t, q), o, e, "La premisa es el punto de partida; la conclusión, lo que se deduce.") for t, q, o, e in PREM]
    m2 = [it(tb(t, q), o, e, "Separe en qué coinciden (la premisa) y en qué difieren (el juicio, el tono, la perspectiva).") for t, q, o, e in INT]
    m3 = [it(tb(t, "¿Qué evidencia sostiene mejor esta interpretación?"), o, e, "Elija la cita que dice justo lo que afirma la interpretación, no solo un dato cercano.") for t, o, e in EV]
    mods = [("premisas", "Identifique y evalúe premisas", C.om("m1", "Lea el fragmento y responda sobre su premisa.") + '<p class="fuente">Documentos de dominio público, en traducción de la lección. Analistas y argumentos de ejemplo.</p>'),
            ("interpretaciones", "Dos interpretaciones", C.om("m2", "Compare las interpretaciones.")),
            ("evidencia", "La evidencia que sostiene una interpretación", C.om("m3", "Elija la mejor evidencia."))]
    js = C.js_datos("M1", m1) + C.js_datos("M2", m2) + C.js_datos("M3", m3) + 'creaBanco("m1", M1);\ncreaBanco("m2", M2);\ncreaBanco("m3", M3);\n'
    return C.pagina_practica(N, LE.titulo(N), "Tres actividades · los ejercicios cambian cada vez · dos intentos en cada uno", mods, js)


if __name__ == "__main__":
    LE.construye(N, leccion, practica, horas="Unas 3 a 4 horas")
