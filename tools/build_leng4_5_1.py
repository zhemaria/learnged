# -*- coding: utf-8 -*-
"""LearnGED · Artes del lenguaje (español) · Nivel 4 · Lección 5.1 · Validez, relevancia y suficiencia de un argumento.
Fuente: clases_leng4/clase_5-1.html (GEDparaHispanos) y gramatica/n4-l5-1.html, adaptadas al marco de LearnGED.
El artículo «Los celulares, fuera del aula», el informe y los datos son inventados para la lección.
Uso: python3 tools/build_leng4_5_1.py
"""
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_es as LE
from leng_es import C
from build_leng2_7_1 import taller
from build_leng3_6_1 import it

LE.nivel(4)
N = "5-1"


def OK(x, t): return f'<span class="sb sb-v" data-t="sólido: {t}">{x}</span>'
def FA(x, t): return f'<span class="sb sb-a" data-t="{t}">{x}</span>'


ART = ["Los teléfonos celulares deberían guardarse durante las clases en las escuelas secundarias.",
       OK("Según un informe del distrito escolar, las escuelas que guardaron los teléfonos durante las clases redujeron a la mitad los reportes de acoso en línea en horario escolar", "dato relevante con fuente") + ".",
       FA("Mi sobrino tiene teléfono y saca malas notas; está claro que los teléfonos arruinan el rendimiento de todos los estudiantes", "generalización apresurada") + ".",
       FA("Quienes defienden los teléfonos en clase son las empresas que quieren vender aparatos, así que sus argumentos no valen nada", "ataque a la persona") + ".",
       FA("O prohibimos los teléfonos, o aceptamos que nuestros hijos no aprendan nada", "falso dilema") + ". " + FA("Si hoy permitimos el teléfono en clase, mañana nadie podrá concentrarse ni para leer una página", "pendiente resbaladiza") + ".",
       OK("Algunos padres temen no poder localizar a sus hijos en una emergencia. Es una preocupación razonable, pero la escuela tiene teléfono en la oficina y los alumnos podrían usar el suyo en el recreo", "reconoce y responde la objeción") + "."]


def leccion():
    P = C.Practicas()
    s1 = f"""<p>En la Lección 4.3 estudió cómo convence un texto. Ahora se preguntará algo más exigente: <strong>¿debería convencerle?</strong> Un argumento puede ser emocionante y estar mal razonado, o ser aburrido y estar muy bien construido. En la respuesta extendida del GED tendrá que decidir cuál de dos textos tiene mejor apoyo, y la forma de demostrarlo es justamente esta: evaluar la validez, la relevancia y la suficiencia de sus argumentos, y señalar sus falacias.</p>
{C.tabla("Tres preguntas para evaluar un argumento", ["Criterio", "Pregunta"],
         [["¿Es válido?", "¿La conclusión se sigue de las razones, o hay un salto?"], ["¿Es relevante?", "¿La evidencia tiene que ver con lo que se afirma?"],
          ["¿Es suficiente?", "¿Hay bastante evidencia, y es representativa?"]])}
<p>Un argumento sólido pasa las tres pruebas. Si falla en una, está debilitado; si el fallo es un error de razonamiento típico, se llama <strong>falacia</strong>.</p>
{P("Criterios 1", "Afirmación: «El puente necesita reparación». Evidencia: «El puente se inauguró un martes». ¿Qué criterio falla?", ["La validez", "La relevancia", "La suficiencia"], 1,
   {0: "El problema no es el salto, sino que el dato no tiene que ver.", 2: "No es poca evidencia: es evidencia que no viene al caso."}, "El día de la inauguración no dice nada del estado del puente.")}"""

    s2 = f"""<p>Un razonamiento es <strong>válido</strong> cuando, si las razones son verdaderas, la conclusión tiene que serlo también. Es <strong>inválido</strong> cuando hay un salto: la conclusión dice más de lo que las razones permiten.</p>
{C.tabla("Ejemplos de razonamiento válido e inválido", ["Razones", "Conclusión", "¿Válido?"],
         [["Para entrar en la piscina del club hay que mostrar la tarjeta de socio. Ana no tiene la tarjeta.", "Ana no puede entrar en la piscina.", "Sí: se sigue."],
          ["Los que estudian mucho suelen aprobar. Luis aprobó.", "Luis estudió mucho.", "No: pudo aprobar por otras razones."],
          ["Desde que abrió la tienda nueva, llueve más en el barrio.", "La tienda causa la lluvia.", "No: que algo ocurra después no significa que lo cause."]])}
{C.caja("tip", "La prueba del contraejemplo", "<p>Imagine un caso en que las razones sean ciertas y la conclusión falsa. Si puede imaginarlo («Luis aprobó porque el examen era fácil»), el razonamiento no es válido.</p>")}
{P("Validez 1", "«Algunos políticos mienten. Pérez es político. Por lo tanto, Pérez miente». ¿Es válido?", ["Sí: la conclusión se sigue de las razones", "No: «algunos» no son «todos»", "Sí, porque Pérez es político"], 1,
   {0: "Imagine un contraejemplo: Pérez puede ser de los que no mienten.", 2: "Ser político no basta."}, "Pérez puede ser de los que <strong>no</strong> mienten.")}"""

    s3 = f"""<p>Afirmación de ejemplo: «El nuevo horario de la clínica perjudica a los trabajadores».</p>
{C.tabla("Evidencia relevante, irrelevante, insuficiente y suficiente para una afirmación", ["Evidencia", "Evaluación"],
         [["«La clínica pintó de nuevo la sala de espera».", "<strong>Irrelevante:</strong> no tiene que ver con el horario."],
          ["«Mi vecino no pudo ir porque trabaja de nueve a cinco».", "<strong>Relevante pero insuficiente:</strong> un solo caso."],
          ["«La clínica cerraba a las 8 p.&nbsp;m. y ahora cierra a las 5 p.&nbsp;m.; según su propio registro, el 40&nbsp;% de sus citas eran después de las 5».", "<strong>Relevante y suficiente:</strong> datos que alcanzan para la afirmación."]])}
<p>Para juzgar la suficiencia, pregúntese:</p>
<ul><li><strong>¿Cuántos casos?</strong> Uno o dos ejemplos no permiten hablar de «todos».</li>
<li><strong>¿Son representativos?</strong> Una encuesta solo a los clientes de la mañana no dice nada de los de la tarde.</li>
<li><strong>¿Hay evidencia en contra que se ignora?</strong> Un argumento suficiente no esconde los datos que no le convienen.</li></ul>
{P("Suficiencia 1", "Afirmación: «A los clientes les gusta el nuevo menú». Evidencia: «Encuestamos solo a los empleados del restaurante». ¿Qué falla?", ["Es irrelevante: no habla del menú", "Es suficiente: es una encuesta", "No es representativa de los clientes"], 2,
   {0: "Sí habla del menú.", 1: "Una encuesta no basta si pregunta a quien no corresponde."}, "Los empleados no son los <strong>clientes</strong>.")}"""

    s4 = f"""<p>Una <strong>falacia</strong> es un razonamiento que parece convincente pero está mal construido. Conocer sus nombres le ayuda a señalarlas con precisión en el ensayo del GED.</p>
{C.tabla("Nueve falacias frecuentes con su definición y un ejemplo", ["Falacia", "Qué hace", "Ejemplo"],
         [["Generalización apresurada", "Saca una regla general de pocos casos.", "Dos médicos me atendieron mal: los médicos de este país son malos."],
          ["Falsa causa", "Supone que lo que ocurre después es efecto de lo anterior.", "Me puse la camisa roja y ganó mi equipo: la camisa trae suerte."],
          ["Ataque a la persona", "Critica a quien argumenta en lugar de su argumento.", "No le hagan caso: ni siquiera terminó la secundaria."],
          ["Falso dilema", "Presenta solo dos opciones cuando hay más.", "O estás conmigo o estás contra mí."],
          ["Pendiente resbaladiza", "Afirma que un paso llevará a una cadena de desastres, sin probarlo.", "Si dejamos que salgan una hora antes, pronto no vendrá nadie a trabajar."],
          ["Apelación a la mayoría", "Dice que algo es verdad porque mucha gente lo cree.", "Millones lo usan: tiene que ser bueno."],
          ["Falsa analogía", "Compara dos cosas que no se parecen en lo importante (Lección 2.2).", "Un país es como una familia: no debe endeudarse nunca."],
          ["Hombre de paja", "Deforma la postura del otro para atacarla más fácil.", "«Quiero más parques». «Así que quieres gastar todo el dinero en columpios»."],
          ["Autoridad irrelevante", "Cita a un «experto» que no lo es en ese tema.", "Un famoso futbolista recomienda este seguro de vida."]])}
{P("Falacia 1", "«No le hagan caso al doctor Pérez: se divorció dos veces». ¿Qué falacia es?", ["Falsa causa", "Ataque a la persona", "Pendiente resbaladiza"], 1,
   {0: "No habla de causas.", 2: "No hay cadena de desastres."}, "Critica a la <strong>persona</strong>, no su argumento.")}
{P("Falacia 2", "«—Deberíamos revisar el gasto en seguridad. —O sea que quieres dejar la ciudad sin policía». ¿Qué falacia es?", ["Falso dilema", "Generalización apresurada", "Hombre de paja"], 2,
   {0: "No presenta dos opciones.", 1: "No saca una regla de pocos casos."}, "<strong>Deforma</strong> la propuesta para atacarla.")}"""

    mod = "".join(f'<p><span class="num-p" aria-hidden="true">{i}</span>{p}</p>' for i, p in enumerate(ART, 1))
    plano = "Los celulares, fuera del aula. " + " ".join(re.sub("<[^>]+>", "", p) for p in ART)
    s5 = f"""<p>Este artículo de opinión mezcla razones sólidas y razonamientos falaces. Para cada párrafo, decida: ¿es válido, relevante y suficiente? Después pulse <strong>Mostrar la evaluación</strong>.</p>
<p>{LE.escuchar(plano, "Escuchar el artículo")} <button type="button" class="btn-sec" id="btn-51" aria-pressed="false">Mostrar la evaluación</button></p>
<div class="articulo lectura-sub" id="art-51"><p><strong>Los celulares, fuera del aula</strong></p>{mod}</div>
<p class="leyenda-partes" id="ley-51"><span class="ley-v">Razonamiento sólido (puntos)</span><span class="ley-a">Falacia o evidencia débil (rayas)</span></p>
<p class="fuente">Artículo escrito para esta lección; el informe y los datos son de ejemplo.</p>
<script>(function(){{var b=document.getElementById("btn-51"),t=document.getElementById("art-51"),l=document.getElementById("ley-51");b.addEventListener("click",function(){{var on=t.classList.toggle("sub-on");l.classList.toggle("ver",on);b.setAttribute("aria-pressed",on?"true":"false");b.textContent=on?"Ocultar las marcas":"Mostrar la evaluación";}});}})();</script>
{C.caja("tip", "Separe la postura de la calidad del argumento", "<p>Una conclusión puede ser razonable aunque algunos argumentos sean falaces. Guardar los teléfonos en clase puede ser una buena idea; lo que el autor hace mal es defenderla con razonamientos tramposos. Lo que el GED le pide evaluar es la calidad del argumento, no si usted está de acuerdo.</p>")}
{C.caja("tip", "Si tiene con quién practicar: «¿Se sostiene?»", "<p>Vean juntos un debate o un anuncio político de cualquier partido. Cada vez que uno detecte una falacia, la nombra y explica por qué lo es.</p>")}
{P("Artículo 1", "¿Qué falacia comete el párrafo 3?", ["Generalización apresurada", "Falsa analogía", "Apelación a la mayoría"], 0,
   {1: "No compara dos cosas.", 2: "No dice que mucha gente lo crea."}, "De un sobrino pasa a «<strong>todos</strong> los estudiantes».")}"""

    s6 = f"""<p>Elija el artículo de la sección 5 o un texto de opinión real (una carta al editor, una columna, una publicación). Escriba un párrafo de 5 a 7 oraciones que:</p>
<ul><li>evalúe una razón sólida con los tres criterios;</li><li>señale y nombre una falacia, con su cita, y explique por qué falla;</li><li>valore si la evidencia del texto es suficiente para su conclusión.</li></ul>
{taller("4-5-1", "Mi evaluación de un argumento", "La razón más sólida es «…», porque es relevante… y suficiente… En cambio, en «…» el autor comete una… porque… En conjunto, la evidencia (no) basta para…", 5, 90,
        ["válido", "relevante", "suficiente", "falacia", "en cambio"], ["Evalúo una razón con los tres criterios.", "Nombro una falacia con su cita.", "Explico por qué falla.", "Valoro si la evidencia es suficiente."])}
<h3>Rúbrica: así se evaluará su trabajo</h3>
{C.tabla("Rúbrica de la evaluación de argumentos: cuatro criterios en cuatro niveles", ["Criterio", "4 · Excelente", "3 · Bien", "2 · En camino", "1 · Inicial"],
         [["Evalúa la validez del razonamiento", "Explica si la conclusión se sigue, con un contraejemplo si falla", "Juzga la validez sin explicarla", "Confunde validez con acuerdo", "No la evalúa"],
          ["Juzga la relevancia de la evidencia", "Distingue con precisión la evidencia relevante de la irrelevante", "Juzga bien una sola evidencia", "Juicio vago", "No lo juzga"],
          ["Valora su suficiencia", "Considera cantidad, representatividad y lo que falta", "Considera solo la cantidad", "Afirma sin razones", "No la valora"],
          ["Identifica razonamientos falaces", "Nombra la falacia, la cita y explica el error", "La nombra y la cita", "La confunde con otra", "No la identifica"]])}
<p><strong>Total:</strong> 16 puntos.</p>"""

    secciones = [("s1", "Tres preguntas para evaluar un argumento", s1), ("s2", "La validez del razonamiento", s2), ("s3", "Relevancia y suficiencia de la evidencia", s3),
                 ("s4", "Las falacias más frecuentes", s4), ("s5", "Texto modelo: ¿celulares fuera del aula?", s5), ("s6", "Taller: evalúe un argumento", s6)]
    tarea = [("El taller.", "Termine su evaluación y revísela con la rúbrica."),
             ("Repare el artículo.", "Reescriba los párrafos 3 y 5 del texto modelo para que defiendan la misma idea sin falacias."),
             ("Cazador de falacias.", "Durante la semana, anote tres falacias que escuche en anuncios, en las redes o en conversaciones. Escriba su nombre y por qué lo son.")]
    quiz = [
        ("¿Cuándo es <strong>válido</strong> un razonamiento?", ["Cuando, si las razones son ciertas, la conclusión también lo es", "Cuando el lector está de acuerdo con la conclusión", "Cuando usa muchos datos y cifras"], 0, {1: "Validez no es acuerdo.", 2: "Los datos no garantizan la validez."}, "La conclusión <strong>se sigue</strong>."),
        ("¿Para qué sirve la prueba del contraejemplo?", ["Para ver si las razones pueden ser ciertas y la conclusión falsa", "Para encontrar la fuente de un dato", "Para contar cuántos ejemplos hay"], 0, {1: "No.", 2: "No."}, "Si existe el contraejemplo, no es válido."),
        ("«Desde que contrataron al gerente, bajaron las ventas. El gerente es el culpable». ¿Qué falla?", ["Falsa causa: después no es por causa de", "Ataque a la persona", "Apelación a la mayoría"], 0, {1: "No ataca su carácter.", 2: "No."}, "<strong>Falsa causa</strong>."),
        ("¿Cuándo es <strong>irrelevante</strong> una evidencia?", ["Cuando no tiene que ver con lo que se afirma", "Cuando es un solo caso", "Cuando no tiene fuente"], 0, {1: "Eso es insuficiente.", 2: "Eso es otro problema."}, "No viene al <strong>caso</strong>."),
        ("«Le pregunté a mi sobrino y a su amigo: los jóvenes de la ciudad no leen». La evidencia es…", ["relevante pero insuficiente", "irrelevante", "relevante y suficiente"], 0, {1: "Sí habla de lectura.", 2: "Dos casos no bastan."}, "Dos casos no hablan por toda la ciudad."),
        ("¿Qué falacia presenta solo dos opciones cuando hay más?", ["Falso dilema", "Hombre de paja", "Falsa analogía"], 0, {1: "Esa deforma la postura.", 2: "Esa compara mal."}, "<strong>Falso dilema</strong>."),
        ("«Si dejamos que trabajen un día desde casa, pronto nadie vendrá y la empresa quebrará». Es…", ["pendiente resbaladiza", "generalización apresurada", "autoridad irrelevante"], 0, {1: "No.", 2: "No."}, "Cadena de desastres sin prueba."),
        ("«Millones de personas usan esta crema: tiene que funcionar». Es…", ["apelación a la mayoría", "ataque a la persona", "falsa causa"], 0, {1: "No.", 2: "No."}, "Muchos no es prueba."),
        ("«Un famoso futbolista recomienda este seguro de vida». Es…", ["autoridad irrelevante", "falso dilema", "hombre de paja"], 0, {1: "No.", 2: "No."}, "No es experto en seguros."),
        ("En el artículo modelo, ¿qué hace bien el párrafo 6?", ["Reconoce y responde la objeción de los padres", "Ataca a las empresas de teléfonos", "Generaliza a partir de un caso"], 0, {1: "Eso es el párrafo 4.", 2: "Eso es el párrafo 3."}, "Una razón <strong>sólida</strong>."),
        ("Si un argumento tiene falacias, ¿su conclusión es falsa?", ["No necesariamente: puede ser razonable pero estar mal defendida", "Sí, siempre", "Sí, si tiene más de una falacia"], 0, {1: "La conclusión puede ser cierta por otras razones.", 2: "No."}, "Separe la postura de la <strong>calidad</strong> del argumento."),
        ("En la respuesta extendida del GED, ¿qué debe evaluar?", ["Cuál argumento está mejor apoyado", "Con cuál está usted de acuerdo", "Cuál texto es más emocionante"], 0, {1: "No se pide la opinión personal.", 2: "La emoción no es apoyo."}, "El <strong>apoyo</strong>."),
    ]
    filas = [
        ("Validez", "Veo si la conclusión se sigue y busco un contraejemplo.", "Lo veo en casos claros.", "Confundo validez con acuerdo (<a href=\"#s2\">repase la sección 2</a>)."),
        ("Relevancia y suficiencia", "Juzgo si la evidencia viene al caso y si alcanza.", "Juzgo la relevancia.", "Acepto cualquier evidencia (<a href=\"#s3\">repase la sección 3</a>)."),
        ("Falacias", "Nombro la falacia y explico el error.", "Reconozco algunas.", "Las confundo (<a href=\"#s4\">repase la sección 4</a>)."),
    ]
    cierre = "<p>Ya evalúa argumentos con tres criterios y nombra sus falacias. En la próxima lección leerá <strong>documentos fundacionales</strong> de los Estados Unidos y analizará fuentes con espíritu crítico.</p>"
    glosario = [("Validez", "Cuando la conclusión se sigue de las razones."), ("Relevancia", "Cuando la evidencia tiene que ver con lo que se afirma."),
                ("Suficiencia", "Cuando hay bastante evidencia, y es representativa."), ("Falacia", "Razonamiento que parece convincente pero está mal construido."),
                ("Contraejemplo", "Caso en que las razones son ciertas y la conclusión falsa."), ("Hombre de paja", "Deformar la postura del otro para atacarla.")]
    conexion = ("<p>En la Lección 4.3 vio cómo convence un texto. Hoy evalúa si <strong>debería</strong> convencerle, como pide la respuesta extendida del GED.</p>"
                "<p><strong>Lo que necesita:</strong> un texto de opinión real para el taller, si lo tiene.</p>")
    estd = LE.estandares(["R.8.3", "R.8.5"], base=["R.8.1", "R.8.2"])
    return C.pagina_leccion(N, LE.titulo(N), "¿Debería convencerme?", ["Argumentación", "Evaluación"],
                            ["<strong>Evaluar</strong> la validez de un razonamiento con la prueba del contraejemplo.", "<strong>Juzgar</strong> si la evidencia es relevante y suficiente.",
                             "<strong>Nombrar</strong> nueve falacias frecuentes y explicar su error.", "<strong>Separar</strong> la postura de la calidad del argumento."],
                            estd, conexion, secciones, tarea, quiz, filas, cierre, ("5-2", LE.titulo("5-2")), glosario, P)


V = ["Válido: la conclusión se sigue", "Inválido: hay un salto"]
VAL = [("Todos los empleados deben fichar al entrar. Rosa es empleada. Por lo tanto, Rosa debe fichar.", 0, "Si las razones son ciertas, la conclusión también."),
       ("Los que hacen ejercicio suelen dormir bien. Marta duerme bien. Por lo tanto, Marta hace ejercicio.", 1, "Marta puede dormir bien por otras razones."),
       ("Desde que contrataron al gerente, bajaron las ventas. El gerente es el culpable.", 1, "Que ocurra después no prueba que lo cause."),
       ("Si llueve, se suspende el partido. Llovió. Por lo tanto, se suspendió el partido.", 0, "La regla y el hecho llevan a la conclusión."),
       ("Para entrar en la piscina hay que mostrar la tarjeta de socio. Ana no tiene tarjeta. Ana no puede entrar en la piscina.", 0, "Se sigue de la regla."),
       ("Algunos políticos mienten. Pérez es político. Por lo tanto, Pérez miente.", 1, "«Algunos» no son «todos»: Pérez puede no mentir."),
       ("Todos los mamíferos respiran aire. La ballena es un mamífero. La ballena respira aire.", 0, "Razonamiento válido."),
       ("El restaurante está lleno. Por lo tanto, su comida es la mejor de la ciudad.", 1, "Puede estar lleno por el precio, la ubicación o la moda."),
       ("Si estudias, aprobarás. No aprobaste. Por lo tanto, no estudiaste.", 0, "Si la regla fuera cierta, la conclusión se seguiría (otra cosa es que la regla sea demasiado absoluta)."),
       ("Mi abuelo fumó toda la vida y vivió 95 años. El tabaco no hace daño.", 1, "Un caso no anula la regla general."),
       ("Ningún menor de 16 años puede conducir en este estado. Tomás tiene 14. Tomás no puede conducir en este estado.", 0, "Se sigue de la regla."),
       ("Las personas inteligentes leen mucho. Yo leo mucho. Soy inteligente.", 1, "Leer mucho no basta para concluirlo.")]
RS = ["Relevante y suficiente", "Irrelevante", "Relevante pero insuficiente"]
REL = [("Afirmación: «El nuevo horario perjudica a los trabajadores». Evidencia: «La clínica pintó la sala de espera».", 1, "No tiene que ver con el horario."),
       ("Afirmación: «El nuevo horario perjudica a los trabajadores». Evidencia: «Mi vecino no pudo ir porque trabaja de nueve a cinco».", 2, "Relevante, pero un solo caso."),
       ("Afirmación: «El nuevo horario perjudica a los trabajadores». Evidencia: «Según el registro de la clínica, el 40&nbsp;% de las citas eran después de las 5 p.&nbsp;m., la nueva hora de cierre».", 0, "Relevante y con datos que alcanzan."),
       ("Afirmación: «El programa de lectura funciona». Evidencia: «Tres padres dicen que les gusta».", 2, "Pocos casos; gustar no es funcionar."),
       ("Afirmación: «El programa de lectura funciona». Evidencia: «El 70&nbsp;% de los 400 niños inscritos mejoró en el examen del distrito».", 0, "Muestra grande y medida concreta."),
       ("Afirmación: «El parque es peligroso de noche». Evidencia: «El parque tiene un lago muy bonito».", 1, "No dice nada sobre el peligro."),
       ("Afirmación: «El parque es peligroso de noche». Evidencia: «La policía registró 30 robos allí entre las 10 p.&nbsp;m. y las 5 a.&nbsp;m. el último año».", 0, "Relevante y con datos concretos."),
       ("Afirmación: «A los clientes les gusta el nuevo menú». Evidencia: «Encuestamos solo a los empleados del restaurante».", 2, "No es representativa: los empleados no son los clientes."),
       ("Afirmación: «El puente necesita reparación». Evidencia: «El puente se inauguró un martes».", 1, "El día de la inauguración no dice nada del estado del puente."),
       ("Afirmación: «El puente necesita reparación». Evidencia: «La inspección estatal de 2025 encontró grietas en cuatro de sus seis pilares».", 0, "Relevante, reciente y de una fuente experta."),
       ("Afirmación: «Los jóvenes de la ciudad no leen». Evidencia: «Le pregunté a mi sobrino y a su amigo».", 2, "Dos casos no hablan por toda la ciudad."),
       ("Afirmación: «La medicina es segura». Evidencia: «El laboratorio que la vende dice que es segura».", 2, "Relevante, pero la fuente tiene interés; hace falta una evaluación independiente.")]
FAL = [("Dos taxistas me cobraron de más: todos los taxistas son unos ladrones.", ["Generalización apresurada", "Falso dilema", "Hombre de paja"], "De dos casos a «todos»."),
       ("No le hagan caso al doctor Pérez: se divorció dos veces.", ["Ataque a la persona", "Falsa causa", "Pendiente resbaladiza"], "Critica a la persona."),
       ("O aprobamos este presupuesto, o la ciudad se queda sin servicios.", ["Falso dilema", "Apelación a la mayoría", "Falsa analogía"], "Hay más opciones."),
       ("Si dejamos que los empleados trabajen un día desde casa, pronto nadie vendrá y la empresa quebrará.", ["Pendiente resbaladiza", "Generalización apresurada", "Autoridad irrelevante"], "Cadena de desastres sin prueba."),
       ("Millones de personas usan esta crema: tiene que funcionar.", ["Apelación a la mayoría", "Ataque a la persona", "Falsa causa"], "Muchos no es prueba."),
       ("—Deberíamos revisar el gasto en seguridad. —O sea que quieres dejar la ciudad sin policía.", ["Hombre de paja", "Falso dilema", "Generalización apresurada"], "Deforma la postura."),
       ("Me puse la camisa roja y ganó mi equipo: la camisa trae suerte.", ["Falsa causa", "Falsa analogía", "Hombre de paja"], "Después no es por causa de."),
       ("Un famoso futbolista recomienda este seguro de vida.", ["Autoridad irrelevante", "Apelación a la mayoría", "Pendiente resbaladiza"], "No es experto en seguros."),
       ("Un país es como una familia: si una familia no debe endeudarse, el país tampoco.", ["Falsa analogía", "Falso dilema", "Ataque a la persona"], "Funcionan de forma muy distinta."),
       ("¿Por qué vamos a escuchar a la vecina sobre la basura, si ni siquiera es dueña de su apartamento?", ["Ataque a la persona", "Falsa causa", "Generalización apresurada"], "Su situación no invalida su argumento."),
       ("Desde que pusieron la antena de telefonía, mis plantas crecen peor.", ["Falsa causa", "Hombre de paja", "Apelación a la mayoría"], "Puede haber otras causas: el clima, el riego…"),
       ("O estás con nosotros, o estás contra el barrio.", ["Falso dilema", "Falsa analogía", "Autoridad irrelevante"], "Se puede tener otra postura."),
       ("Todo el mundo deja propina del 20&nbsp;%, así que es lo correcto.", ["Apelación a la mayoría", "Pendiente resbaladiza", "Ataque a la persona"], "Que muchos lo hagan no lo justifica por sí solo."),
       ("—Propongo que el gimnasio cierre una hora más tarde. —¿Quieres que la gente viva en el gimnasio?", ["Hombre de paja", "Falso dilema", "Falsa causa"], "Exagera y deforma la propuesta.")]


def q(t):
    if t.endswith("."):
        return f"«{t[:-1]}»."
    return f"«{t}»."


def tb(t, p): return f'<div class="texto-breve"><p>{t}</p></div><p><strong>{p}</strong></p>'


def practica():
    m1 = [{"enun": tb(q(t), "¿La conclusión se sigue de las razones?"), "ops": V, "ok": k, "enOrden": True,
           "pista": "Busque un contraejemplo: ¿pueden ser ciertas las razones y falsa la conclusión?", "exp": e} for t, k, e in VAL]
    m2 = [{"enun": tb(t, "¿Cómo es la evidencia?"), "ops": RS, "ok": k, "enOrden": True,
           "pista": "¿Tiene que ver con la afirmación? Si sí, ¿alcanza y es representativa?", "exp": e} for t, k, e in REL]
    m3 = [it(tb(q(t), "¿Qué falacia es?"), o, e, "Repase la tabla de las nueve falacias: ¿qué hace exactamente el razonamiento?") for t, o, e in FAL]
    mods = [("validez", "¿Se sigue la conclusión?", C.om("m1", "Decida si el razonamiento es válido.") + '<p class="fuente">Razonamientos y personajes creados para practicar.</p>'),
            ("relevancia", "Relevante, irrelevante o insuficiente", C.om("m2", "Evalúe la evidencia para la afirmación.")),
            ("falacia", "Identifique la falacia", C.om("m3", "Elija el nombre de la falacia."))]
    js = C.js_datos("M1", m1) + C.js_datos("M2", m2) + C.js_datos("M3", m3) + 'creaBanco("m1", M1);\ncreaBanco("m2", M2);\ncreaBanco("m3", M3);\n'
    return C.pagina_practica(N, LE.titulo(N), "Tres actividades · los ejercicios cambian cada vez · dos intentos en cada uno", mods, js)


if __name__ == "__main__":
    LE.construye(N, leccion, practica, horas="Unas 3 a 4 horas")
