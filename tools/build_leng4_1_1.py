# -*- coding: utf-8 -*-
"""LearnGED · Artes del lenguaje (español) · Nivel 4 · Lección 1.1 · Sintaxis compleja: las proposiciones subordinadas.
Fuente: clases_leng4/clase_1-1.html (GEDparaHispanos) y gramatica/n4-l1-1.html, adaptadas al marco de LearnGED.
Datos del texto modelo: incendio de Chicago del 8 al 10 de octubre de 1871: unas 300 muertes, más de 17 000 edificios destruidos en unas
3.3 millas cuadradas (unos 9 km²), cerca de 100 000 personas sin casa (Chicago History Museum; Encyclopedia of Chicago).
El Concejo Municipal exoneró a Catherine O'Leary en 1997. Louis Sullivan llegó a Chicago en 1873, atraído por la reconstrucción;
William Le Baron Jenney, que ya vivía en la ciudad desde 1867, diseñó el Home Insurance Building (1885). Consultados en noviembre de 2026.
Uso: python3 tools/build_leng4_1_1.py
"""
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_es as LE
from leng_es import C
from build_leng2_7_1 import taller
from build_leng3_6_1 import it

LE.nivel(4)
N = "1-1"
TIPOS = ["Sustantiva", "Adjetiva", "Adverbial"]
REL = ["Tiempo", "Causa", "Condición", "Concesión", "Finalidad", "Consecuencia"]
DQ = ["Está bien", "Sobra «de»", "Falta «de»"]


def s_(x, t): return f'<span class="sb sb-s" data-t="{t}">{x}</span>'
def a_(x, t="adjetiva"): return f'<span class="sb sb-a" data-t="{t}">{x}</span>'
def v_(x, t): return f'<span class="sb sb-v" data-t="{t}">{x}</span>'


MODELO = [
    "La noche del 8 de octubre de 1871 empezó en Chicago un incendio " + a_("que no se apagó hasta la madrugada del día 10") + ". Las llamas salieron de un establo " + a_("que pertenecía a la familia O’Leary") + ", en la calle De Koven, en el oeste de la ciudad. Todavía hoy nadie sabe " + s_("qué ocurrió allí exactamente", "sustantiva") + ".",
    "La ciudad estaba lista para arder. " + v_("Como llevaba meses sin llover", "adverbial de causa") + ", la madera de las casas, de las aceras y de muchas calles estaba seca. Además, un viento constante del suroeste llevaba las brasas de una manzana a otra, " + v_("de modo que los bomberos no lograban detener el avance", "adverbial de consecuencia") + ".",
    v_("Cuando por fin se extinguió el fuego", "adverbial de tiempo") + ", el balance era terrible: habían muerto unas 300 personas, más de 17&#8239;000 edificios habían ardido en unos 9 kilómetros cuadrados y cerca de 100&#8239;000 habitantes, un tercio de la población, se habían quedado sin casa. Durante más de un siglo se repitió " + s_("que una vaca había volcado una lámpara", "sustantiva") + "; sin embargo, en 1997 el Concejo Municipal declaró oficialmente a Catherine O’Leary libre de toda culpa.",
    "La reconstrucción cambió la ciudad. Arquitectos " + a_("que llegaron atraídos por las obras") + ", como Louis Sullivan, se quedaron en Chicago y, junto a otros como William Le Baron Jenney, diseñaron en la década de 1880 edificios cada vez más altos. " + v_("Aunque el incendio fue una tragedia", "adverbial de concesión") + ", también abrió el camino a la ciudad moderna " + a_("que hoy conocemos") + "."]
FUENTES = ("Texto escrito para esta lección. Datos: Chicago History Museum y Encyclopedia of Chicago (fechas, víctimas, edificios, superficie y personas sin casa); "
           "resolución del Concejo Municipal de Chicago de 1997 sobre Catherine O’Leary. Consultados en noviembre de 2026.")


def leccion():
    P = C.Practicas()
    s1 = f"""<p>Bienvenido al último nivel de Artes del lenguaje. En el Nivel 3 aprendió a unir ideas con pronombres relativos (<em>que, quien, cuyo</em>) y con conjunciones (<em>porque, aunque, cuando, si</em>). Ahora va a ver el sistema completo que hay detrás: cada una de esas uniones forma una <strong>proposición subordinada</strong>, y cada subordinada cumple una función dentro de la oración. Dominarlas le permite escribir con precisión y, en el examen GED, reconocer qué opción expresa mejor una idea y cuál está mal construida.</p>
<p>Una oración <strong>simple</strong> tiene un solo verbo conjugado. Una oración <strong>compleja</strong> tiene una proposición principal y, dentro de ella, una o más proposiciones subordinadas, que no se sostienen solas.</p>
{C.tabla("Comparación entre oración simple, compuesta y compleja", ["Tipo", "Ejemplo", "Qué la caracteriza"],
         [["Simple", "El tren llegó tarde.", "Un solo verbo conjugado."],
          ["Compuesta", "El tren llegó tarde y perdí la cita.", "Dos oraciones del mismo rango, unidas por <em>y, pero, o</em>. Cada una se sostiene sola."],
          ["Compleja", "Perdí la cita <u>porque el tren llegó tarde</u>.", "La subordinada (subrayada) depende de la principal: «porque el tren llegó tarde» no se sostiene sola."]])}
{P("Compleja 1", "¿Qué es una <strong>proposición subordinada</strong>?", ["Una oración completa que se sostiene sola", "Una parte con verbo que depende de la principal", "Una palabra que une dos oraciones simples"], 1,
   {0: "Eso es una oración simple o una de las partes de una compuesta.", 2: "Eso es un nexo."}, "Tiene verbo, pero <strong>depende</strong> de la principal.")}"""

    s2 = f"""<p>Una subordinada funciona dentro de la oración como si fuera una sola palabra: un sustantivo, un adjetivo o un adverbio. De ahí sus nombres. Para reconocerla, haga la <strong>prueba de sustitución</strong>: cámbiela por esa palabra y mire si la oración sigue teniendo sentido.</p>
{C.tabla("Las tres clases de proposiciones subordinadas", ["Clase", "Ejemplo", "Prueba de sustitución", "Nexos frecuentes"],
         [["<strong>Sustantiva</strong><br>funciona como un sustantivo", "Es importante <u>que leas cada día</u>.<br>No sé <u>si vendrá</u>.", "Se cambia por <em>eso</em>: «Es importante eso», «No sé eso».", "<em>que, si</em>, y los interrogativos <em>qué, quién, cómo, cuándo, dónde</em>"],
          ["<strong>Adjetiva</strong> o de relativo<br>funciona como un adjetivo", "El libro <u>que me prestaste</u> es útil.<br>La ciudad <u>donde nací</u> es pequeña.", "Se cambia por un adjetivo: «el libro prestado», «la ciudad natal». Siempre tiene delante un sustantivo: el <strong>antecedente</strong>.", "<em>que, quien, el cual, cuyo</em>, y <em>donde, cuando, como</em> con antecedente"],
          ["<strong>Adverbial</strong><br>funciona como un adverbio", "<u>Cuando llegues</u>, llámame.<br>Estudia <u>donde haya silencio</u>.", "Se cambia por un adverbio (<em>entonces, allí, así</em>) o responde a ¿cuándo?, ¿por qué?, ¿para qué?, ¿con qué condición?", "<em>cuando, porque, si, aunque, para que, de modo que, mientras…</em>"]])}
{C.caja("ojo", "La misma palabra, dos clases", "<p><em>Donde</em> forma una subordinada adjetiva si tiene antecedente («la ciudad donde nací») y una adverbial si no lo tiene («estudia donde haya silencio»). Mire siempre qué hay delante del nexo.</p>")}
<h3>Clasifique la parte en negrita</h3>
{P("Clase 1", "Es necesario <strong>que llegues temprano</strong>.", TIPOS, 0, {1: "No hay antecedente: ¿qué sustantivo describiría?", 2: "No responde a ¿cuándo?, ¿por qué?…"}, "«Es necesario <strong>eso</strong>»: funciona como sujeto.")}
{P("Clase 2", "La ciudad <strong>donde nací</strong> está en la costa.", TIPOS, 1, {0: "No se cambia por «eso».", 2: "Aquí «donde» tiene antecedente."}, "«Donde» tiene antecedente («la ciudad»): <strong>adjetiva</strong>.")}
{P("Clase 3", "Estudia <strong>donde haya silencio</strong>.", TIPOS, 2, {0: "No se cambia por «eso».", 1: "Aquí «donde» no tiene antecedente."}, "Sin antecedente: se cambia por «allí». <strong>Adverbial</strong>.")}
{P("Clase 4", "Me preguntó <strong>cómo había resuelto el problema</strong>.", TIPOS, 0, {1: "No describe a un sustantivo.", 2: "No dice cuándo ni por qué."}, "Es lo que me preguntó: «me preguntó <strong>eso</strong>».")}"""

    s3 = f"""<p>Las subordinadas adverbiales son las que más se usan para <strong>razonar</strong>: dicen por qué pasa algo, con qué condición, a pesar de qué o para qué. Elegir el nexo equivocado cambia la lógica de lo que dice.</p>
{C.tabla("Seis clases de subordinadas adverbiales", ["Relación", "Pregunta que responde", "Nexos", "Ejemplo"],
         [["Tiempo", "¿Cuándo?", "<em>cuando, mientras, en cuanto, antes de que, después de que</em>", "<u>Mientras tú cocinas</u>, yo pongo la mesa."],
          ["Causa", "¿Por qué?", "<em>porque, ya que, puesto que, como</em> (al principio)", "Llegó tarde <u>porque perdió el autobús</u>."],
          ["Condición", "¿Con qué condición?", "<em>si, siempre que, a menos que, en caso de que</em>", "<u>Si estudias cada día</u>, aprobarás."],
          ["Concesión", "¿A pesar de qué?", "<em>aunque, a pesar de que, si bien</em>", "<u>Aunque estaba cansada</u>, terminó la tarea."],
          ["Finalidad", "¿Para qué?", "<em>para que, a fin de que</em>", "Te lo explico <u>para que no te equivoques</u>."],
          ["Consecuencia", "¿Qué resultó?", "<em>así que, de modo que, tan… que, tanto… que</em>", "Estudió <u>tanto que aprobó con buena nota</u>."]])}
{C.caja("tip", "Causa o consecuencia", "<p>Son la misma relación vista desde los dos lados. «No fui <u>porque llovía</u>» (la subordinada es la causa). «Llovía, <u>así que no fui</u>» (la subordinada es la consecuencia). Pregúntese qué parte lleva el nexo.</p>")}
{P("Relación 1", "«<u>Aunque estaba cansada</u>, terminó la tarea». ¿Qué relación expresa?", ["Causa", "Condición", "Concesión"], 2, {0: "No terminó por estar cansada.", 1: "No depende de una condición."}, "Terminó <strong>a pesar del</strong> cansancio.")}
{P("Relación 2", "«<u>Si bien el sueldo es bajo</u>, el horario le conviene». ¿Qué relación expresa?", ["Concesión", "Condición", "Tiempo"], 0, {1: "«Si bien» no es «si».", 2: "No dice cuándo."}, "«Si bien» = «aunque»: <strong>concesión</strong>, no condición.")}
{P("Relación 3", "¿Qué nexo expresa <strong>finalidad</strong>?", ["ya que", "para que", "así que"], 1, {0: "Expresa causa.", 2: "Expresa consecuencia."}, "<strong>Para que</strong> responde a «¿para qué?».")}"""

    mod = "".join(f'<p><span class="num-p" aria-hidden="true">{i}</span>{p}</p>' for i, p in enumerate(MODELO, 1))
    plano = "El fuego que transformó Chicago. " + " ".join(re.sub("<[^>]+>", "", p).replace("&#8239;", " ") for p in MODELO)
    s4 = f"""<p>Lea el texto. Cada vez que encuentre una subordinada, decida de qué clase es. Después pulse <strong>Mostrar las subordinadas</strong> y compare.</p>
<p>{LE.escuchar(plano, "Escuchar el texto")} <button type="button" class="btn-sec" id="btn-sub" aria-pressed="false">Mostrar las subordinadas</button></p>
<div class="articulo lectura-sub" id="modelo-sub"><p><strong>El fuego que transformó Chicago</strong></p>{mod}</div>
<p class="leyenda-partes" id="ley-sub"><span class="ley-s">Sustantiva (subrayado continuo)</span><span class="ley-a">Adjetiva (subrayado de rayas)</span><span class="ley-v">Adverbial (subrayado de puntos)</span></p>
<p class="fuente">{FUENTES}</p>
<script>(function(){{var b=document.getElementById("btn-sub"),t=document.getElementById("modelo-sub"),l=document.getElementById("ley-sub");b.addEventListener("click",function(){{var on=t.classList.toggle("sub-on");l.classList.toggle("ver",on);b.setAttribute("aria-pressed",on?"true":"false");b.textContent=on?"Ocultar las subordinadas":"Mostrar las subordinadas";}});}})();</script>
{P("Modelo 1", "«…un establo <u>que pertenecía a la familia O’Leary</u>». ¿Por qué es adjetiva?", ["Explica por qué empezó el incendio aquella noche", "Describe al sustantivo «establo», su antecedente", "Es lo que nadie sabe de lo que ocurrió allí"], 1,
   {0: "No expresa causa.", 2: "Eso es otra subordinada, la sustantiva."}, "Se podría cambiar por un adjetivo: «el establo <strong>familiar</strong>».")}
{P("Modelo 2", "«<u>Como llevaba meses sin llover</u>, la madera estaba seca». ¿Qué relación expresa?", ["Concesión", "Finalidad", "Causa"], 2,
   {0: "No es «a pesar de».", 1: "No es «para qué»."}, "«Como» al principio de la oración expresa <strong>causa</strong>.")}
{P("Modelo 3", "¿Cuál de estas partes del texto es una adverbial de <strong>consecuencia</strong>?", ["cuando por fin se extinguió el fuego", "que llegaron atraídos por las obras", "de modo que los bomberos no lograban detener el avance"], 2,
   {0: "Es de tiempo.", 1: "Es adjetiva."}, "«De modo que» presenta el <strong>resultado</strong> del viento.")}"""

    s5 = f"""<p>Escribir bien no es escribir oraciones largas: es unir las ideas con la relación que de verdad tienen. Antes de combinar dos oraciones, pregúntese: ¿una es la causa de la otra?, ¿una ocurre a pesar de la otra?, ¿una explica a un sustantivo de la otra?</p>
{C.tabla("Dos combinaciones con su relación", ["Ideas sueltas", "Combinadas", "Relación"],
         [["El comité revisó el informe. El informe tenía errores.", "El comité revisó el informe, <u>que tenía errores</u>.", "Adjetiva: la segunda idea describe al informe."],
          ["Llovió toda la noche. El partido se jugó.", "<u>Aunque llovió toda la noche</u>, el partido se jugó.", "Concesión: se jugó a pesar de la lluvia."]], fila_th=False)}
{P("Combina 1", "«La empresa bajó los precios». + «Las ventas aumentaron». ¿Qué combinación conserva la relación?", ["Aunque la empresa bajó los precios, las ventas aumentaron.", "Como la empresa bajó los precios, las ventas aumentaron.", "Para que la empresa bajara los precios, las ventas aumentaron."], 1,
   {0: "No es «a pesar de»: bajar los precios ayudó.", 2: "Invierte la lógica."}, "Bajar los precios es la <strong>causa</strong> del aumento.")}
{P("Combina 2", "«Conocí a una enfermera». + «Su hermano trabaja conmigo».", ["Conocí a una enfermera que su hermano trabaja conmigo.", "Conocí a una enfermera, porque su hermano trabaja conmigo.", "Conocí a una enfermera cuyo hermano trabaja conmigo."], 2,
   {0: "«Que su» es un error que vio en el Nivel 3.", 1: "No es una causa."}, "<strong>Cuyo</strong> expresa posesión.")}
{C.caja("tip", "Si tiene con quién practicar", "<p>«Combinen con precisión». Escriban seis oraciones simples sobre su día. Cada uno toma dos y las une con un nexo distinto; el otro dice qué relación expresa la unión y si es la que corresponde.</p>")}"""

    s6 = f"""<p>Son los errores de subordinación más frecuentes del español, tanto al hablar como al escribir, y el GED los pone en las preguntas de edición.</p>
{C.tabla("Dequeísmo y queísmo: qué son, ejemplos incorrectos y su corrección", ["Error", "✖️ Incorrecto", "✔️ Correcto"],
         [["<strong>Dequeísmo:</strong> poner <em>de</em> donde no va", "Pienso de que tienes razón.<br>Nos dijeron de que esperáramos.", "Pienso que tienes razón.<br>Nos dijeron que esperáramos."],
          ["<strong>Queísmo:</strong> quitar <em>de</em> donde sí va", "Me di cuenta que había olvidado las llaves.<br>Estoy seguro que vendrá.", "Me di cuenta de que había olvidado las llaves.<br>Estoy seguro de que vendrá."]])}
{C.caja("tip", "El truco de la pregunta", "<p>Convierta la oración en pregunta con <em>qué</em>. Si la pregunta lleva <em>de</em>, la oración también. «¿Qué piensas?» → sin <em>de</em>: <em>pienso que</em>. «¿De qué te diste cuenta?» → con <em>de</em>: <em>me di cuenta de que</em>. También sirve cambiar la subordinada por <em>eso</em>: «pienso eso» (sin <em>de</em>), «me di cuenta de eso» (con <em>de</em>).</p>")}
{P("De que 1", "Pienso de que tienes razón.", DQ, 1, {0: "¿Qué piensas? No «¿de qué piensas?».", 2: "No falta: sobra."}, "¿Qué piensas? → «pienso <strong>que</strong>».")}
{P("De que 2", "Estoy seguro que vendrá.", DQ, 2, {0: "¿De qué estás seguro?", 1: "No sobra: falta."}, "¿De qué estás seguro? → «estoy seguro <strong>de que</strong>».")}
{P("De que 3", "Insistió en que lo revisáramos.", DQ, 0, {1: "No hay «de».", 2: "La preposición es «en», y está."}, "¿En qué insistió? → «insistió <strong>en que</strong>».")}
<h3>La ambigüedad del relativo</h3>
<p>Una subordinada adjetiva se refiere al sustantivo que tiene delante. Si delante hay dos sustantivos, el lector no sabe a cuál se refiere:</p>
{C.tabla("Relativo ambiguo y dos formas de aclararlo", ["Versión", "Ejemplo"],
         [["✖️ Ambigua", "«Saludé a la hija del vecino que trabaja en el hospital». ¿Quién trabaja en el hospital: la hija o el vecino?"],
          ["✔️ Clara", "«Saludé a la hija del vecino, la que trabaja en el hospital». / «Saludé a la hija del vecino; ella trabaja en el hospital»."]])}
<p>Otro problema es la <strong>oración interminable</strong>: una subordinada dentro de otra, dentro de otra… Si para entender una oración hay que leerla dos veces, divídala.</p>
{P("Ambigua 1", "«Llamé al abogado de mi tía que vive en Texas». ¿Cuál es la versión sin ambigüedad?", ["Llamé que vive en Texas al abogado de mi tía.", "Llamé al abogado de mi tía, el que vive en Texas.", "Llamé al abogado que de mi tía vive en Texas."], 1,
   {0: "El orden no tiene sentido.", 2: "El orden no tiene sentido."}, "«El que» deja claro que quien vive en Texas es el abogado.")}"""

    s7 = f"""<p>Elija un tema (o proponga uno suyo): un cambio importante en su barrio · un acontecimiento que transformó su país o su ciudad · una decisión que cambió su vida laboral · una tradición de su familia y por qué se mantiene.</p>
<p>Escriba un párrafo de 5 a 7 oraciones que incluya al menos una subordinada de cada clase (sustantiva, adjetiva y adverbial) y dos adverbiales con relaciones distintas (por ejemplo, causa y concesión). Después revíselo con la lista.</p>
{taller("4-1-1", "Mi párrafo con oraciones complejas (5 a 7 oraciones)", "Cuando… · … que… · Aunque… · Es importante que… · … porque…", 5, 80,
        ["que", "cuyo", "donde", "cuando", "mientras", "porque", "ya que", "como", "si", "aunque", "a pesar de que", "para que", "de modo que", "así que"],
        ["Tengo al menos una subordinada sustantiva, una adjetiva y una adverbial.", "Uso dos adverbiales con relaciones distintas.", "Cada nexo expresa la relación exacta entre las ideas.", "Revisé el dequeísmo y el queísmo con el truco de la pregunta.", "Ningún relativo es ambiguo y ninguna oración es interminable."])}
<h3>Rúbrica: así se evaluará su párrafo</h3>
{C.tabla("Rúbrica de las oraciones complejas: cuatro criterios en cuatro niveles", ["Criterio", "4 · Excelente", "3 · Bien", "2 · En camino", "1 · Inicial"],
         [["Identifica los tipos de subordinada", "Clasifica bien todas las subordinadas de su párrafo", "Clasifica bien casi todas", "Confunde con frecuencia adjetivas y adverbiales", "No distingue los tipos"],
          ["Relación lógica clara", "Cada nexo expresa la relación exacta entre las ideas", "Un nexo poco preciso", "Varios nexos que no corresponden", "Las ideas se unen sin lógica"],
          ["Variedad sintáctica", "Las tres clases y dos o más relaciones adverbiales", "Las tres clases, una sola relación adverbial", "Solo dos clases de subordinada", "Casi todo son oraciones simples"],
          ["Sin ambigüedad ni errores", "Sin dequeísmo, queísmo ni relativos ambiguos", "Un error aislado", "Dos o tres errores", "Errores frecuentes que dificultan la lectura"]])}
<p><strong>Total:</strong> 16 puntos.</p>"""

    secciones = [("s1", "De la oración simple a la compleja", s1), ("s2", "Tres clases de subordinadas", s2), ("s3", "Las adverbiales y su relación lógica", s3),
                 ("s4", "Texto modelo: el fuego que transformó Chicago", s4), ("s5", "Combine con precisión", s5), ("s6", "Dequeísmo, queísmo y ambigüedad", s6),
                 ("s7", "Taller: escriba con oraciones complejas", s7)]
    tarea = [("Su párrafo.", "Termine su párrafo del taller y revíselo con la lista y la rúbrica. Si tiene un foro o un grupo de estudio, compártalo."),
             ("Oraciones de la prensa.", "Busque tres oraciones complejas en una noticia o un artículo. Cópielas, subraye cada subordinada y escriba de qué clase es; si es adverbial, diga qué relación expresa."),
             ("Su propio texto.", "Revise un texto suyo (un correo, una tarea anterior) buscando dequeísmo y queísmo con el truco de la pregunta. Anote lo que corrigió.")]
    quiz = [
        ("¿Qué es una <strong>proposición subordinada</strong>?", ["Una parte con verbo que depende de la principal", "Una oración completa que se sostiene sola", "Una palabra que une dos oraciones simples"], 0, {1: "Esa es independiente.", 2: "Eso es un nexo."}, "Tiene verbo y <strong>depende</strong> de la principal."),
        ("En «Es importante <u>que leas cada día</u>», la subordinada es…", ["sustantiva", "adjetiva", "adverbial de causa"], 0, {1: "No hay antecedente.", 2: "No expresa causa."}, "«Es importante <strong>eso</strong>»."),
        ("En «La casa <u>donde vivo</u> es antigua», la subordinada es adjetiva porque…", ["tiene un antecedente: «la casa»", "empieza con la palabra «donde»", "responde a la pregunta «¿cuándo?»"], 0, {1: "«Donde» también forma adverbiales.", 2: "No responde a «¿cuándo?»."}, "Tiene <strong>antecedente</strong>."),
        ("¿Qué prueba sirve para reconocer una subordinada <strong>sustantiva</strong>?", ["Cambiarla por «eso»", "Cambiarla por un adjetivo", "Cambiarla por «entonces»"], 0, {1: "Esa es la de la adjetiva.", 2: "Esa es la de la adverbial."}, "Cambiarla por <strong>eso</strong>."),
        ("«<u>Aunque llovía</u>, salimos a correr». ¿Qué relación expresa?", ["Concesión", "Condición", "Finalidad"], 0, {1: "No es «si».", 2: "No es «para qué»."}, "<strong>Concesión</strong>: a pesar de la lluvia."),
        ("¿Qué nexo expresa <strong>finalidad</strong>?", ["para que", "ya que", "así que"], 0, {1: "Causa.", 2: "Consecuencia."}, "<strong>Para que</strong>."),
        ("«Se fue la luz, <u>así que cenamos con velas</u>». La subordinada expresa…", ["consecuencia", "causa", "condición"], 0, {1: "La causa es el apagón.", 2: "No es «si»."}, "<strong>Consecuencia</strong>."),
        ("En «Recuerdo la tarde <u>en que nos conocimos</u>», la subordinada es…", ["adjetiva", "sustantiva", "adverbial de tiempo"], 0, {1: "No se cambia por «eso».", 2: "Tiene antecedente: «la tarde»."}, "<strong>Adjetiva</strong>: describe a «la tarde»."),
        ("¿Cuál combina bien «No tenía auto» y «Tomaba el tren»?", ["Como no tenía auto, tomaba el tren.", "Aunque no tenía auto, tomaba el tren.", "Para que no tenía auto, tomaba el tren."], 0, {1: "No es «a pesar de».", 2: "No tiene sentido."}, "La falta de auto es la <strong>causa</strong>."),
        ("¿Cuál de estas oraciones es correcta?", ["Me alegro de que hayas venido.", "Pienso de que hayas venido tarde.", "Estoy seguro que has venido hoy."], 0, {1: "Dequeísmo.", 2: "Queísmo."}, "¿De qué me alegro? → <strong>de que</strong>."),
        ("«Estoy convencido que tienes razón». Según el truco de la pregunta, esta oración…", ["es queísmo: ¿de qué estás convencido?", "es dequeísmo: le sobra una preposición", "es correcta tal como está escrita"], 0, {1: "No sobra: falta.", 2: "Le falta «de»."}, "<strong>Queísmo</strong>."),
        ("¿Por qué es ambigua «Vi al hijo de la vecina que canta en el coro»?", ["No se sabe quién canta en el coro", "Tiene dos verbos en la misma oración", "Le falta una coma antes de «que»"], 0, {1: "Eso no la hace ambigua.", 2: "La coma sola no aclara quién canta."}, "No se sabe <strong>a quién</strong> se refiere el relativo."),
    ]
    filas = [
        ("Clases de subordinada", "Distingo sustantivas, adjetivas y adverbiales con la prueba de sustitución.", "A veces confundo adjetivas y adverbiales.", "No las distingo (<a href=\"#s2\">repase la sección 2</a>)."),
        ("Relaciones adverbiales", "Elijo el nexo que expresa la relación exacta.", "Dudo entre causa y consecuencia.", "Uso cualquier nexo (<a href=\"#s3\">repase la sección 3</a>)."),
        ("Errores de subordinación", "Evito el dequeísmo, el queísmo y los relativos ambiguos.", "Se me escapa alguno.", "No los reconozco (<a href=\"#s6\">repase la sección 6</a>)."),
    ]
    cierre = "<p>Ya domina las subordinadas y sus errores más comunes. En la próxima lección verá la <strong>estructura paralela</strong> y el control de las convenciones.</p>"
    glosario = [("Proposición subordinada", "Parte de la oración con verbo que depende de la principal."), ("Antecedente", "Sustantivo al que se refiere un relativo."),
                ("Nexo", "Palabra que une la subordinada con la principal: que, porque, aunque…"), ("Dequeísmo", "Poner «de» antes de «que» donde no va."),
                ("Queísmo", "Quitar «de» antes de «que» donde sí va."), ("Concesión", "Relación de «a pesar de»: aunque, si bien.")]
    conexion = ("<p>En las Lecciones 1.1 a 1.3 del Nivel 3 usó relativos y conjunciones, y corrigió fragmentos y oraciones corridas. Hoy ve el sistema completo de la subordinación, como en las preguntas de edición del GED.</p>"
                "<p><strong>Lo que necesita:</strong> su cuaderno y unos 25 minutos para el taller.</p>")
    estd = LE.estandares(["L.1.6", "L.1.9", "L.1.5"], base=["W.3"])
    return C.pagina_leccion(N, LE.titulo(N), "Cada idea en su lugar, cada nexo con su lógica.", ["Gramática", "Sintaxis"],
                            ["<strong>Distinguir</strong> subordinadas sustantivas, adjetivas y adverbiales.", "<strong>Elegir</strong> el nexo que expresa la relación lógica exacta.",
                             "<strong>Combinar</strong> oraciones con precisión.", "<strong>Corregir</strong> el dequeísmo, el queísmo y los relativos ambiguos."],
                            estd, conexion, secciones, tarea, quiz, filas, cierre, ("1-2", LE.titulo("1-2")), glosario, P)


CLA = [("Es necesario <strong>que llegues temprano</strong>.", 0, "«Es necesario eso»: funciona como sujeto."), ("El libro <strong>que me prestaste</strong> es muy útil.", 1, "Describe a «libro», su antecedente."),
       ("<strong>Cuando termines el turno</strong>, llámame.", 2, "Responde a «¿cuándo?»; se cambia por «entonces»."), ("No sé <strong>si podré ir al examen</strong>.", 0, "«No sé eso»: es lo que no sé."),
       ("La ciudad <strong>donde nací</strong> está en la costa.", 1, "«Donde» tiene antecedente («la ciudad»): adjetiva."), ("Estudia <strong>donde haya silencio</strong>.", 2, "«Donde» sin antecedente: se cambia por «allí»."),
       ("La maestra, <strong>cuyo hijo estudia conmigo</strong>, vive cerca.", 1, "«Cuyo» introduce una adjetiva que describe a «la maestra»."), ("Me preguntó <strong>cómo había resuelto el problema</strong>.", 0, "Es lo que me preguntó: «me preguntó eso»."),
       ("Me molesta <strong>que no avisen los cambios de horario</strong>.", 0, "«Me molesta eso»: es el sujeto de «molesta»."), ("Los empleados <strong>que trabajaron el sábado</strong> descansarán el lunes.", 1, "Indica qué empleados: describe a su antecedente."),
       ("Te llamaré <strong>en cuanto salga de la oficina</strong>.", 2, "Responde a «¿cuándo?»: adverbial de tiempo."), ("Nadie sabe <strong>quién dejó la puerta abierta</strong>.", 0, "«Nadie sabe eso»: interrogativa indirecta, sustantiva."),
       ("Recuerdo la tarde <strong>en que nos conocimos</strong>.", 1, "«En que» se refiere a «la tarde», su antecedente: adjetiva."), ("No salimos <strong>porque estaba nevando</strong>.", 2, "Responde a «¿por qué?»: adverbial de causa."),
       ("El vecino <strong>a quien ayudaste</strong> vino a darte las gracias.", 1, "«A quien» se refiere a «el vecino»."), ("Prometió <strong>que entregaría el informe el viernes</strong>.", 0, "«Prometió eso»: es lo prometido."),
       ("Hazlo <strong>como te explicó la supervisora</strong>.", 2, "Sin antecedente: se cambia por «así» (modo)."), ("Es una costumbre <strong>que viene de mis abuelos</strong>.", 1, "Describe a «costumbre»: «una costumbre familiar».")]
ADV = [("<strong>Aunque estaba cansada</strong>, terminó la tarea.", 3, "Terminó a pesar del cansancio."), ("Te lo explico <strong>para que no te equivoques</strong>.", 4, "Responde a «¿para qué?»."),
       ("Llegó tarde <strong>porque perdió el autobús</strong>.", 1, "Responde a «¿por qué?»."), ("<strong>Si estudias cada día</strong>, aprobarás.", 2, "El resultado depende de la condición."),
       ("Estudió <strong>tanto que aprobó con buena nota</strong>.", 5, "«Tanto… que» presenta el resultado."), ("<strong>Mientras tú cocinas</strong>, yo pongo la mesa.", 0, "Las dos acciones ocurren a la vez."),
       ("<strong>Ya que estás aquí</strong>, ayúdame con esto.", 1, "«Ya que» presenta la causa."), ("No firmes nada <strong>a menos que lo hayas leído</strong>.", 2, "«A menos que» = «si no»: condición."),
       ("<strong>A pesar de que tenía fiebre</strong>, fue a trabajar.", 3, "Fue a trabajar a pesar de la fiebre."), ("Habló despacio <strong>a fin de que todos lo entendieran</strong>.", 4, "«A fin de que» = «para que»."),
       ("Se fue la luz, <strong>así que cenamos con velas</strong>.", 5, "Cenar con velas es el resultado del apagón."), ("<strong>Antes de que cierren la tienda</strong>, compra el pan.", 0, "Responde a «¿cuándo?»."),
       ("<strong>Como no contestaban</strong>, dejé un mensaje.", 1, "«Como» al principio de la oración expresa causa."), ("<strong>Siempre que llegues a tiempo</strong>, podrás entrar.", 2, "«Siempre que» aquí significa «con tal de que»."),
       ("<strong>Si bien el sueldo es bajo</strong>, el horario le conviene.", 3, "«Si bien» = «aunque»: concesión, no condición."), ("Hacía tanto frío <strong>que se congeló el agua de la fuente</strong>.", 5, "«Tanto… que»: el congelamiento es la consecuencia.")]
COMB = [("«La empresa bajó los precios». + «Las ventas aumentaron».", ["Como la empresa bajó los precios, las ventas aumentaron.", "Aunque la empresa bajó los precios, las ventas aumentaron.", "Para que la empresa bajara los precios, las ventas aumentaron."], "Bajar los precios es la causa del aumento."),
        ("«Ahorró durante dos años». + «Quería comprar una casa».", ["Ahorró durante dos años para comprar una casa.", "Ahorró dos años, así que quería comprar una casa.", "Aunque quería comprar una casa, ahorró dos años."], "Comprar la casa es la finalidad."),
        ("«Conocí a una enfermera». + «Su hermano trabaja conmigo».", ["Conocí a una enfermera cuyo hermano trabaja conmigo.", "Conocí a una enfermera que su hermano trabaja conmigo.", "Conocí a una enfermera, porque su hermano trabaja conmigo."], "«Cuyo» expresa posesión; «que su» es un error."),
        ("«El examen era difícil». + «Lo aprobó».", ["A pesar de que el examen era difícil, lo aprobó.", "Como el examen era difícil, lo aprobó sin más.", "Si el examen era difícil, entonces lo aprobó."], "Lo aprobó a pesar de la dificultad: concesión."),
        ("«Revisé el contrato». + «El abogado me lo envió ayer».", ["Revisé el contrato que el abogado me envió ayer.", "Revisé el contrato para que el abogado lo envió ayer.", "Aunque el abogado me lo envió ayer, revisé el contrato."], "La segunda idea describe al contrato: adjetiva."),
        ("«Llueve mucho». + «Suspenderán el partido».", ["Si llueve mucho, suspenderán el partido.", "Aunque llueva mucho, suspenderán el partido.", "Para que llueva mucho, suspenderán el partido."], "La suspensión depende de la lluvia: condición."),
        ("«El tren se retrasó». + «Llegué tarde a la entrevista».", ["El tren se retrasó, de modo que llegué tarde a la entrevista.", "El tren se retrasó, aunque llegué tarde a la entrevista.", "El tren se retrasó para que llegara tarde a la entrevista."], "Llegar tarde es la consecuencia del retraso."),
        ("«Terminó el turno». + «Recogió a sus hijos».", ["Cuando terminó el turno, recogió a sus hijos.", "Aunque terminó el turno, recogió a sus hijos.", "Si terminó el turno, por eso recogió a sus hijos."], "Una acción sigue a la otra: tiempo."),
        ("«Escribe con letra clara». + «El cartero entenderá la dirección».", ["Escribe con letra clara para que el cartero entienda la dirección.", "Escribe con letra clara aunque el cartero entienda la dirección.", "Escribe con letra clara, cuyo cartero entiende la dirección."], "Que el cartero entienda es la finalidad."),
        ("«Mi prima vive en Texas». + «Viene a vernos cada verano».", ["Mi prima, que vive en Texas, viene a vernos cada verano.", "Mi prima vive en Texas para que venga a vernos cada verano.", "Mi prima, aunque viene cada verano, que vive en Texas."], "Una adjetiva explicativa, entre comas, añade un dato sobre la prima.")]
DEQ = [("Pienso de que tienes razón.", 1, "¿Qué piensas? → «pienso que»."), ("Me di cuenta que había olvidado las llaves.", 2, "¿De qué te diste cuenta? → «me di cuenta de que»."),
       ("Me acuerdo de que llovía.", 0, "¿De qué te acuerdas? → «me acuerdo de que»."), ("Es seguro de que vendrá.", 1, "¿Qué es seguro? → «es seguro que»."),
       ("Estoy seguro que vendrá.", 2, "¿De qué estás seguro? → «estoy seguro de que»."), ("Nos dijeron de que esperáramos.", 1, "¿Qué nos dijeron? → «nos dijeron que»."),
       ("Me alegro de que hayas venido.", 0, "¿De qué te alegras? → «me alegro de que»."), ("Creo de que el examen será el lunes.", 1, "¿Qué crees? → «creo que»."),
       ("Tengo la impresión que no me escuchaste.", 2, "¿De qué tienes la impresión? → «tengo la impresión de que»."), ("Es posible que llueva mañana.", 0, "¿Qué es posible? → «es posible que»."),
       ("Estoy convencido que tienes razón.", 2, "¿De qué estás convencido? → «estoy convencido de que»."), ("Me parece de que es tarde.", 1, "¿Qué te parece? → «me parece que»."),
       ("No cabe duda de que es la mejor opción.", 0, "¿De qué no cabe duda? → «no cabe duda de que»."), ("Se olvidó que tenía cita con el médico.", 2, "«Olvidarse» lleva «de»: «se olvidó de que». (Sin «se» sería «olvidó que».)"),
       ("Resulta de que no había nadie.", 1, "¿Qué resulta? → «resulta que»."), ("Ten en cuenta de que el banco cierra a las cinco.", 1, "¿Qué tienes en cuenta? → «ten en cuenta que».")]


def practica():
    m1 = [{"enun": f'<div class="texto-breve"><p>{p}</p></div><p><strong>¿De qué clase es la subordinada en negrita?</strong></p>', "ops": TIPOS, "ok": k, "enOrden": True,
           "pista": "Haga la prueba: ¿se cambia por «eso», por un adjetivo o por un adverbio? ¿Tiene antecedente?", "exp": f"<strong>{TIPOS[k]}.</strong> {n}"} for p, k, n in CLA]
    m2 = [{"enun": f'<div class="texto-breve"><p>{p}</p></div><p><strong>¿Qué relación expresa la subordinada en negrita?</strong></p>', "ops": REL, "ok": k, "enOrden": True,
           "pista": "¿Responde a ¿cuándo?, ¿por qué?, ¿con qué condición?, ¿a pesar de qué?, ¿para qué? o ¿qué resultó?", "exp": f"<strong>{REL[k]}.</strong> {n}"} for p, k, n in ADV]
    m3 = [it(f'<div class="texto-breve"><p>{p}</p></div><p><strong>¿Qué combinación conserva la relación entre las ideas?</strong></p>', o, n, "¿Una es la causa, la condición o la finalidad de la otra? ¿Ocurre a pesar de la otra? ¿Describe a un sustantivo?") for p, o, n in COMB]
    m4 = [{"enun": f'<div class="texto-breve"><p>«{p}»</p></div><p><strong>¿Está bien la oración?</strong></p>', "ops": DQ, "ok": k, "enOrden": True,
           "pista": "Haga la pregunta con «qué»: ¿lleva «de» la pregunta?", "exp": f"<strong>{DQ[k]}.</strong> {n}"} for p, k, n in DEQ]
    mods = [("clasifique", "Clasifique la subordinada", C.om("m1", "Decida si la parte en negrita es sustantiva, adjetiva o adverbial.") + '<p class="fuente">Oraciones creadas para practicar.</p>'),
            ("relacion", "La relación de la adverbial", C.om("m2", "Decida qué relación lógica expresa la subordinada adverbial.")),
            ("combine", "Combine con precisión", C.om("m3", "Elija la combinación que conserva la relación entre las dos ideas.")),
            ("de-que", "¿«Que» o «de que»?", C.om("m4", "Decida si la oración está bien, si le sobra «de» o si le falta."))]
    js = (C.js_datos("M1", m1) + C.js_datos("M2", m2) + C.js_datos("M3", m3) + C.js_datos("M4", m4)
          + 'creaBanco("m1", M1);\ncreaBanco("m2", M2);\ncreaBanco("m3", M3);\ncreaBanco("m4", M4);\n')
    return C.pagina_practica(N, LE.titulo(N), "Cuatro actividades · los ejercicios cambian cada vez · dos intentos en cada uno", mods, js)


if __name__ == "__main__":
    LE.construye(N, leccion, practica, horas="Unas 3 a 4 horas")
