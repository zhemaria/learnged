# -*- coding: utf-8 -*-
"""LearnGED · Artes del lenguaje (español) · Nivel 4 · Lección 2.2 · Ironía, sátira, paradoja y eufemismo.
Fuente: clases_leng4/clase_2-2.html (GEDparaHispanos) y gramatica/n4-l2-2.html, adaptadas al marco de LearnGED.
Textos de dominio público: Mariano José de Larra, «Vuelva usted mañana» (El Pobrecito Hablador, 1833);
Francisco de Quevedo, soneto «Definición del amor» (siglo XVII).
Uso: python3 tools/build_leng4_2_2.py
"""
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_es as LE
from leng_es import C
from build_leng2_7_1 import taller
from build_leng3_6_1 import it

LE.nivel(4)
N = "2-2"


def sb(x, c, t): return f'<span class="sb sb-{c}" data-t="{t}">{x}</span>'


LARRA = [("cita", sb("Gran persona", "s", "ironía") + " debió de ser el primero que llamó pecado mortal a la pereza. Nosotros, que ya en uno de nuestros artículos anteriores estuvimos más serios de lo que nunca nos habíamos propuesto, no entraremos ahora en largas y profundas investigaciones acerca de la historia de este pecado, por más que conozcamos que hay pecados que pican en historia, y que la historia de los pecados sería un tanto cuanto divertida. Convengamos solamente en que esta " + sb("institución", "s", "ironía") + " ha cerrado y cerrará las puertas del cielo a más de un cristiano."),
         ("res", "Un francés llega a Madrid para arreglar asuntos de familia y hacer negocios. Se llama " + sb("monsieur Sans-délai", "d", "nombre parlante") + ", que en francés quiere decir «sin demora». Le explica al narrador que lo tiene todo calculado. ¿Cuánto tiempo cree que necesita?"),
         ("cita", "—Ciertamente —me contestó—. " + sb("Quince días", "a", "exageración") + ", y es mucho."),
         ("cita", "Al llegar aquí monsieur Sans-délai, traté de reprimir una carcajada…"),
         ("cita", "—Permitidme, monsieur Sans-délai —le dije entre socarrón y formal—, permitidme que os convide a comer para el día en que llevéis " + sb("quince meses", "a", "exageración") + " de estancia en Madrid."),
         ("res", "Al día siguiente salen los dos a buscar a un genealogista, el especialista que debe investigar los antecedentes de la familia del francés."),
         ("cita", "—" + sb("Vuelva usted mañana", "v", "repetición") + " —nos respondió la criada—, porque el señor no se ha levantado todavía."),
         ("cita", "—" + sb("Vuelva usted mañana", "v", "repetición") + " —nos dijo al siguiente día—, porque el amo acaba de salir."),
         ("res", "La escena se repite con otros oficios y con las oficinas del gobierno. Pasan los meses y no se resuelve nada. Al final, " + sb("el propio narrador confiesa que también él ha ido dejando para mañana… escribir este artículo", "s", "ironía final") + ".")]

SONETO = [["Es " + sb("hielo abrasador", "s", "") + ", es " + sb("fuego helado", "s", "") + ",", "es " + sb("herida que duele y no se siente", "s", "") + ",", "es un " + sb("soñado bien, un mal presente", "s", "") + ",", "es un " + sb("breve descanso muy cansado", "s", "") + "."],
          ["Es un " + sb("descuido que nos da cuidado", "s", "") + ",", "un " + sb("cobarde con nombre de valiente", "s", "") + ",", "un " + sb("andar solitario entre la gente", "s", "") + ",", "un amar solamente ser amado."],
          ["Es una " + sb("libertad encarcelada", "s", "") + ",", "que dura hasta el postrero paroxismo;", sb("enfermedad que crece si es curada", "s", "") + "."],
          ["Éste es el niño Amor, éste es su abismo.", "¡Mirad cuál amistad tendrá con nada", "el que en todo es " + sb("contrario de sí mismo", "s", "") + "!"]]


def boton(id_b, id_t, id_l, on, off, extra=""):
    return (f'<script>(function(){{var b=document.getElementById("{id_b}"),t=document.getElementById("{id_t}"),l=document.getElementById("{id_l}");'
            f'b.addEventListener("click",function(){{var on=t.classList.toggle("sub-on");{extra}l.classList.toggle("ver",on);b.setAttribute("aria-pressed",on?"true":"false");b.textContent=on?"{off}":"{on}";}});}})();</script>')


def leccion():
    P = C.Practicas()
    s1 = f"""<p>En el Nivel 3 estudió el símil, la metáfora, los modismos y los refranes: el lenguaje figurado que adorna o compara. Ahora verá un lenguaje más difícil, el que <strong>dice una cosa para dar a entender otra</strong>. Quien lo toma todo al pie de la letra se pierde la crítica de un periódico, la burla de un cuento o lo que oculta un comunicado oficial. En el GED, varias preguntas piden justamente eso: qué quiere decir el autor y con qué propósito lo dice así.</p>
<p>El <strong>sentido literal</strong> es lo que dicen las palabras. El <strong>sentido intencionado</strong> es lo que el autor quiere que usted entienda. A veces coinciden; en los recursos de esta lección, no.</p>
{C.tabla("Cinco recursos con un ejemplo y lo que se quiere decir", ["Recurso", "Ejemplo", "Lo que se quiere decir"],
         [["<strong>Ironía:</strong> decir lo contrario de lo que se piensa", "«¡Qué puntual!», a alguien que llega una hora tarde.", "Que fue muy impuntual."],
          ["<strong>Sátira:</strong> criticar una costumbre o una institución burlándose de ella", "Un artículo que exagera la lentitud de una oficina pública.", "Que esa lentitud es un problema que hay que corregir."],
          ["<strong>Paradoja:</strong> unir ideas que parecen contradictorias pero encierran una verdad", "«Cuanto más aprendo, más me doy cuenta de lo que no sé».", "Que saber más muestra lo mucho que falta por saber."],
          ["<strong>Eufemismo:</strong> palabra suave en lugar de una dura", "«La empresa hizo un ajuste de personal».", "Que despidió a trabajadores."],
          ["<strong>Analogía:</strong> explicar algo por su parecido con otra cosa conocida", "«El corazón funciona como una bomba que empuja el agua por las tuberías».", "Cómo se mueve la sangre, con una imagen fácil de entender."]])}"""

    s2 = f"""<p>En la <strong>ironía verbal</strong> el hablante dice lo contrario de lo que piensa y confía en que el oyente lo entienda. Al hablar, el tono la delata; al escribir, la delata el contexto: lo que se dice no encaja con la situación.</p>
<ul><li>Llueve a cántaros y alguien dice: «¡Qué día tan bonito para ir a la playa!».</li><li>El técnico tarda tres semanas en arreglar la lavadora y el cliente comenta: «Gracias por la rapidez».</li></ul>
<p>Existe también la <strong>ironía de situación</strong>: ocurre lo contrario de lo que se esperaba. Por ejemplo, que se queme la casa del jefe de bomberos, o que el libro sobre cómo ahorrar sea carísimo.</p>
{C.caja("tip", "Cómo reconocerla al leer", "<p>Pregúntese si lo que dice el texto es razonable en esa situación. Si un elogio no encaja con los hechos que se cuentan, probablemente es ironía. Otras señales: comillas alrededor de una palabra («su “ayuda” llegó tarde»), exageraciones y elogios excesivos.</p>")}
{P("Ironía 1", "Un estudiante saca 40 de 100 y su hermano le dice: «¡Felicidades, genio!». ¿Qué quiere decir?", ["Que lo felicita de verdad por la nota", "Que la nota fue mala", "Que es más inteligente que él"], 1,
   {0: "¿Un 40 merece felicitación?", 2: "Lea el contexto: la nota es baja."}, "<strong>Ironía verbal</strong>: el elogio no encaja con la nota.")}
{P("Ironía 2", "El libro <em>Cómo ahorrar dinero</em> cuesta 90 dólares. ¿Qué tipo de ironía es?", ["Ironía verbal", "No es ironía", "Ironía de situación"], 2,
   {0: "Nadie está hablando.", 1: "Ocurre lo contrario de lo esperable."}, "<strong>Ironía de situación</strong>: lo esperable sería que fuera barato.")}"""

    parr = "".join(f'<p>{("«" + t[:-1] + "»." if t.endswith(".") else "«" + t + "»") if k == "cita" else "<em>" + t + "</em>"}</p>' for k, t in LARRA)
    plano_l = " ".join(re.sub("<[^>]+>", "", t) for _, t in LARRA)
    s3 = f"""<p>La <strong>sátira</strong> critica una costumbre, una institución o un tipo de persona por medio del humor. Sus herramientas son la ironía, la exageración y la caricatura. Su propósito no es solo hacer reír: es que el lector vea un defecto y quiera corregirlo.</p>
{C.caja("tip", "El autor y la obra", "<p><strong>Mariano José de Larra</strong> (Madrid, 1809-1837) fue el gran periodista satírico del romanticismo español. Publicó «Vuelva usted mañana» en 1833 en su periódico <em>El Pobrecito Hablador</em>. Critica la pereza y la burocracia de la España de su época, donde nada se hacía hoy si se podía dejar para mañana.</p>")}
<p>Lea los fragmentos. Las partes en cursiva son un resumen escrito para la lección; las citas entre comillas son de Larra. Pregúntese en cada una: ¿qué dice?, ¿qué quiere decir? Después pulse <strong>Mostrar las herramientas de Larra</strong>.</p>
<p>{LE.escuchar(plano_l, "Escuchar los fragmentos")} <button type="button" class="btn-sec" id="btn-22a" aria-pressed="false">Mostrar las herramientas de Larra</button></p>
<div class="articulo lectura-sub" id="larra"><p><strong>Vuelva usted mañana</strong> (fragmentos)</p>{parr}</div>
<p class="leyenda-partes" id="ley-22a"><span class="ley-s">Ironía (continuo)</span><span class="ley-a">Exageración (rayas)</span><span class="ley-v">Repetición (puntos)</span><span class="ley-d">Nombre parlante (doble)</span></p>
<p class="fuente">Mariano José de Larra, «Vuelva usted mañana», <em>El Pobrecito Hablador</em>, 1833. Dominio público. Ortografía actualizada.</p>
{boton("btn-22a", "larra", "ley-22a", "Mostrar las herramientas de Larra", "Ocultar las marcas")}
{C.caja("tip", "Las herramientas de Larra", "<p>La <strong>ironía</strong> de la primera línea (llama «gran persona» a quien condenó la pereza, y luego llama «institución» al pecado, como si fuera un organismo oficial); el <strong>nombre parlante</strong> del francés, que anuncia su carácter; la <strong>exageración</strong> (de quince días a quince meses); y la <strong>repetición</strong> del «vuelva usted mañana», que convierte la frase en el símbolo de todo un país.</p>")}
{P("Sátira 1", "¿Qué critica Larra en «Vuelva usted mañana»?", ["La llegada de extranjeros a Madrid", "Las costumbres de los franceses", "La pereza y la lentitud de la burocracia"], 2,
   {0: "El francés solo sirve para que el contraste se vea.", 1: "El francés es el que tiene prisa."}, "El blanco de la sátira es la <strong>pereza</strong> española.")}
{P("Sátira 2", "Al final, el narrador confiesa que también dejó el artículo para mañana. ¿Qué logra con eso?", ["Pedir disculpas al lector por el retraso", "Mostrar que el defecto alcanza a todos, incluso a él", "Anunciar que escribirá una segunda parte"], 1,
   {0: "Es una ironía, no una disculpa.", 2: "No anuncia nada."}, "Una última ironía: nadie se salva del «vuelva usted mañana».")}"""

    n = 0
    estr = ""
    for e in SONETO:
        vs = ""
        for v in e:
            n += 1
            vs += f'<span class="v"><span class="v-n" aria-hidden="true">{n}</span>{v}</span>'
        estr += f'<p class="estrofa">{vs}</p>'
    plano_q = " ".join(re.sub("<[^>]+>", "", v) for e in SONETO for v in e)
    s4 = f"""<p>La <strong>paradoja</strong> une dos ideas que parecen contradecirse, pero que juntas expresan una verdad difícil de decir de otro modo. Cuando la contradicción está en dos palabras pegadas («hielo abrasador», «silencio ensordecedor») se llama <strong>oxímoron</strong>.</p>
{C.caja("tip", "El autor y la obra", "<p><strong>Francisco de Quevedo</strong> (Madrid, 1580-1645) es uno de los grandes poetas del Siglo de Oro español. Este soneto, conocido como «Definición del amor», intenta definir el amor con una cadena de paradojas.</p>")}
<p>{LE.escuchar(plano_q, "Escuchar el soneto")} <button type="button" class="btn-sec" id="btn-22b" aria-pressed="false">Marcar las paradojas y numerar los versos</button></p>
<div class="poema lectura-sub" id="soneto"><p class="poema-tit">Definición del amor</p>{estr}</div>
<p class="leyenda-partes" id="ley-22b"><span class="ley-s">Paradoja u oxímoron (subrayado continuo)</span></p>
<p class="fuente">Francisco de Quevedo, siglo XVII. Dominio público. <em>Éste</em> conserva la tilde que se usaba en la época. <em>Postrero paroxismo</em>: el último momento de la vida.</p>
{boton("btn-22b", "soneto", "ley-22b", "Marcar las paradojas y numerar los versos", "Ocultar las marcas", 't.classList.toggle("ver-num",on);')}
{C.caja("tip", "Por qué funcionan", "<p>El amor es una experiencia que contradice la lógica: hace sufrir y hace feliz, encierra y libera. Quevedo no podía definirlo con palabras normales, así que lo define con contradicciones. Al final lo dice abiertamente: el amor es «contrario de sí mismo». La paradoja sirve para expresar lo que es contradictorio en la realidad.</p>")}
{P("Paradoja 1", "«Es una libertad encarcelada». ¿Qué quiere decir Quevedo del amor?", ["Que los enamorados terminan en la cárcel", "Que el amor es un delito que se castiga", "Que se elige con libertad algo que encierra"], 2,
   {0: "No lo diga al pie de la letra.", 1: "No lo diga al pie de la letra."}, "La paradoja expresa una experiencia <strong>contradictoria</strong>.")}
{P("Paradoja 2", "«Un silencio ensordecedor» es un ejemplo de…", ["eufemismo", "oxímoron", "analogía"], 1,
   {0: "No suaviza nada.", 2: "No compara un funcionamiento."}, "Dos palabras contradictorias juntas: <strong>oxímoron</strong>.")}"""

    s5 = f"""<p>Un <strong>eufemismo</strong> es una expresión suave que sustituye a otra que resultaría dura, triste o molesta. Su contrario es el <strong>disfemismo</strong>, la expresión deliberadamente dura o despectiva («el viejo» por «mi padre»).</p>
{C.tabla("Eufemismos frecuentes, lo que significan y su propósito", ["Eufemismo", "Lo que significa", "Propósito"],
         [["Pasó a mejor vida · Nos dejó", "Murió.", "Respeto y consuelo ante el dolor."], ["Persona de la tercera edad", "Persona mayor, anciana.", "Cortesía."],
          ["Ajuste de personal · Reestructuración", "Despidos.", "Suavizar una mala noticia… y a veces ocultarla."],
          ["Daños colaterales", "Víctimas civiles o destrucción no buscada en una acción militar.", "Hacer menos visible una tragedia."],
          ["Desaceleración económica", "La economía está empeorando.", "Evitar la alarma."]])}
{C.caja("ojo", "Lectura crítica", "<p>El eufemismo puede ser una forma de <strong>respeto</strong> (en un pésame) o una forma de <strong>esconder</strong> la verdad (en un comunicado de una empresa o de un gobierno). Cuando lo encuentre en un texto informativo o argumentativo, pregúntese: ¿qué hecho concreto está suavizando y a quién le conviene que suene suave?</p>")}
{P("Eufemismo 1", "«La empresa anunció un ajuste de personal de 200 puestos». ¿Qué significa?", ["Que contratará a 200 personas", "Que despedirá a 200 personas", "Que cambiará el horario de 200 personas"], 1,
   {0: "«Ajuste» suaviza una mala noticia.", 2: "«Ajuste de personal» no habla de horarios."}, "Eufemismo de los <strong>despidos</strong>.")}
{P("Eufemismo 2", "«El gobierno habla de desaceleración; los vecinos, de que no llegan a fin de mes». ¿Qué hace el autor?", ["Contrasta el eufemismo oficial con la realidad", "Explica una analogía entre gobierno y vecinos", "Usa una paradoja para definir la economía"], 0,
   {1: "No compara funcionamientos.", 2: "No hay ideas contradictorias que encierren una verdad."}, "Hace una <strong>lectura crítica</strong> del eufemismo.")}"""

    s6 = f"""<p>La <strong>analogía</strong> explica algo desconocido por su parecido con algo conocido, y desarrolla ese parecido punto por punto. El símil («rápido como un rayo») compara una cualidad; la analogía compara un <strong>funcionamiento</strong>.</p>
<div class="texto-breve"><p>«El sistema inmunitario es como el ejército de un país: tiene vigilantes que detectan al invasor, soldados que lo atacan y una memoria que le permite reconocerlo si vuelve. La vacuna es como un ensayo general: le enseña al ejército a reconocer al enemigo sin que haya una guerra de verdad».</p></div>
{C.caja("ojo", "En los argumentos, la analogía puede fallar", "<p>Que dos cosas se parezcan en algo no significa que se parezcan en todo. «Un país es como una familia: si una familia no gasta más de lo que gana, el país tampoco debería endeudarse» compara dos cosas que funcionan de forma muy distinta. En la Lección 5.1 estudiará la <strong>falsa analogía</strong> como falacia.</p>")}
{P("Analogía 1", "¿En qué se distingue la analogía del símil?", ["La analogía siempre usa la palabra «como»", "La analogía solo aparece en los poemas", "La analogía compara un funcionamiento punto por punto"], 2,
   {0: "El símil también usa «como».", 1: "Es frecuente en ciencias."}, "La analogía compara un <strong>funcionamiento</strong>.")}"""

    s7 = f"""<p>Elija un ejemplo de esta lección o, mejor, uno que encuentre usted: un titular, un comentario en las redes, un anuncio, un comunicado de una empresa, un chiste o un fragmento de una novela. Escriba un párrafo de 4 a 6 oraciones que responda:</p>
<ol class="pasos"><li>¿Qué recurso es? (ironía, sátira, paradoja, eufemismo o analogía)</li><li>¿Qué dice literalmente y qué quiere decir?</li><li>¿Qué efecto tiene en el tono? (burla, crítica, consuelo, alivio, claridad…)</li><li>¿Cuál es el propósito del autor?</li></ol>
{taller("4-2-2", "Mi análisis de un recurso", "El ejemplo «…» es un caso de… porque… Literalmente dice…, pero quiere decir… El efecto en el tono es… El propósito del autor es…", 4, 60,
        ["literalmente", "quiere decir", "el efecto", "el propósito"], ["Nombro el recurso y explico por qué es ese.", "Distingo lo literal de lo intencionado.", "Explico el efecto en el tono.", "Relaciono el recurso con el propósito del autor."])}
<h3>Rúbrica: así se evaluará su análisis</h3>
{C.tabla("Rúbrica del análisis de recursos: cuatro criterios en cuatro niveles", ["Criterio", "4 · Excelente", "3 · Bien", "2 · En camino", "1 · Inicial"],
         [["Identifica el recurso", "Lo nombra y explica por qué es ese y no otro", "Lo nombra bien", "Lo confunde con uno parecido", "No lo identifica"],
          ["Interpreta su efecto en el tono", "Explica el efecto con precisión", "Nombra el efecto sin explicarlo", "Efecto vago", "Sin efecto"],
          ["Literal frente a intencionado", "Distingue con claridad los dos sentidos", "Los distingue con alguna imprecisión", "Solo da uno de los dos", "Lo toma al pie de la letra"],
          ["Propósito del autor", "Relaciona el recurso con el propósito", "Nombra el propósito", "Propósito poco claro", "Sin propósito"]])}
<p><strong>Total:</strong> 16 puntos.</p>"""

    secciones = [("s1", "Lo que se dice y lo que se quiere decir", s1), ("s2", "La ironía", s2), ("s3", "La sátira: «Vuelva usted mañana», de Larra", s3),
                 ("s4", "La paradoja: el soneto de Quevedo", s4), ("s5", "El eufemismo", s5), ("s6", "La analogía", s6), ("s7", "Taller: analice un recurso", s7)]
    tarea = [("Larra completo.", "Lea el artículo completo de Larra (está en dominio público y se encuentra en la Biblioteca Virtual Miguel de Cervantes). Copie otra frase irónica y explique qué quiere decir."),
             ("Caza de eufemismos.", "Busque tres en noticias, anuncios o avisos de su trabajo. Escriba al lado qué significan y si sirven para respetar o para ocultar."),
             ("Su propio «Vuelva usted mañana».", "Escriba un párrafo satírico breve sobre un trámite que le haya hecho perder el tiempo, con al menos una ironía y una exageración.")]
    quiz = [
        ("¿Qué es la <strong>ironía verbal</strong>?", ["Decir lo contrario de lo que se piensa", "Unir dos ideas que se contradicen", "Usar una palabra suave por una dura"], 0, {1: "Eso es la paradoja.", 2: "Eso es el eufemismo."}, "Decir lo <strong>contrario</strong>."),
        ("Se quema la casa del jefe de bomberos. Es…", ["ironía de situación", "ironía verbal", "un eufemismo"], 0, {1: "Nadie dice nada.", 2: "No suaviza nada."}, "Ocurre lo contrario de lo esperable."),
        ("¿Cuál es el propósito principal de la <strong>sátira</strong>?", ["Criticar un defecto para que se corrija", "Contar una historia triste para emocionar", "Explicar un proceso con una comparación"], 0, {1: "La sátira usa el humor.", 2: "Eso es la analogía."}, "<strong>Criticar</strong> para corregir."),
        ("En el artículo de Larra, ¿qué simboliza la frase «vuelva usted mañana»?", ["La costumbre de dejarlo todo para después", "La amabilidad de los empleados públicos", "El deseo de que el francés vuelva de visita"], 0, {1: "Es una burla.", 2: "Nadie quiere que vuelva."}, "La <strong>pereza</strong> de todo un país."),
        ("Larra llama «institución» a la pereza. ¿Qué efecto tiene?", ["Se burla tratándola como un organismo oficial", "Explica que la pereza era una ley de España", "Elogia sinceramente a los perezosos"], 0, {1: "No lo diga al pie de la letra.", 2: "Es ironía."}, "Es <strong>ironía</strong>."),
        ("¿Por qué el francés se llama Sans-délai?", ["Es un nombre parlante que anuncia su carácter", "Era un apellido común en el Madrid de 1833", "Larra quería ocultar el nombre de un amigo"], 0, {1: "No.", 2: "No."}, "«Sin demora»: su prisa choca con la pereza."),
        ("¿Qué es una <strong>paradoja</strong>?", ["Ideas que parecen contradictorias pero encierran una verdad", "Una comparación con «como» entre dos cosas", "Una burla dirigida a una persona concreta"], 0, {1: "Eso es el símil.", 2: "Eso se parece a la sátira."}, "Contradicción aparente que dice una <strong>verdad</strong>."),
        ("En el soneto, «enfermedad que crece si es curada» significa que el amor…", ["aumenta cuando se intenta remediar", "es una enfermedad que se contagia", "se cura con medicinas fuertes"], 0, {1: "No lo lea al pie de la letra.", 2: "No lo lea al pie de la letra."}, "Paradoja: crece cuando se intenta curar."),
        ("¿Qué es un <strong>eufemismo</strong>?", ["Una expresión suave en lugar de una dura", "Una expresión dura en lugar de una suave", "Una expresión antigua que ya no se usa"], 0, {1: "Eso es el disfemismo.", 2: "Eso es un arcaísmo."}, "Una expresión <strong>suave</strong>."),
        ("«Daños colaterales» es un eufemismo de…", ["víctimas civiles o destrucción no buscada", "gastos de la reparación de un edificio", "efectos secundarios de un medicamento"], 0, {1: "No.", 2: "No."}, "Hace menos visible una tragedia."),
        ("¿Qué pregunta conviene hacerse ante un eufemismo en un comunicado?", ["Qué hecho suaviza y a quién le conviene", "Si las palabras están bien escritas", "Cuántas veces aparece en el texto"], 0, {1: "No es una cuestión de ortografía.", 2: "No importa cuántas veces."}, "Lectura <strong>crítica</strong>."),
        ("¿Cuándo es débil una analogía en un argumento?", ["Cuando las dos cosas se parecen en algo, pero no en lo importante", "Cuando la comparación es muy fácil de entender", "Cuando se usa en un texto de ciencias"], 0, {1: "Ser clara no es un defecto.", 2: "En ciencias es muy útil."}, "Es una <strong>falsa analogía</strong>."),
    ]
    filas = [
        ("Ironía y sátira", "Reconozco la ironía y explico qué critica la sátira.", "Reconozco la ironía, pero no siempre el propósito.", "Leo todo al pie de la letra (<a href=\"#s2\">repase la sección 2</a>)."),
        ("Paradoja", "Explico la verdad que encierra una paradoja.", "La reconozco, pero me cuesta explicarla.", "Me parece un error (<a href=\"#s4\">repase la sección 4</a>)."),
        ("Eufemismo y analogía", "Digo qué suaviza un eufemismo y si una analogía es válida.", "Los reconozco.", "Los confundo (<a href=\"#s5\">repase las secciones 5 y 6</a>)."),
    ]
    cierre = "<p>Ya lee lo que un texto quiere decir, además de lo que dice. En la próxima lección verá la <strong>connotación</strong> y cómo elegir la palabra precisa.</p>"
    glosario = [("Ironía", "Decir lo contrario de lo que se piensa; o que ocurra lo contrario de lo esperado."), ("Sátira", "Crítica de un defecto por medio del humor."),
                ("Paradoja", "Unión de ideas que parecen contradictorias pero encierran una verdad."), ("Oxímoron", "Dos palabras contradictorias juntas: «fuego helado»."),
                ("Eufemismo", "Expresión suave en lugar de una dura."), ("Disfemismo", "Expresión dura o despectiva en lugar de una neutra."),
                ("Analogía", "Explicación de algo por su parecido de funcionamiento con otra cosa."), ("Nombre parlante", "Nombre de un personaje que anuncia su carácter.")]
    conexion = ("<p>En la Lección 2.3 del Nivel 3 estudió el símil, la metáfora y los modismos. Hoy pasa al lenguaje que dice una cosa para dar a entender otra, con textos de Larra y de Quevedo.</p>"
                "<p><strong>Lo que necesita:</strong> su cuaderno y, si puede, audífonos para escuchar el soneto.</p>")
    estd = LE.estandares(["R.4.3", "R.6.1"], base=["R.4.1"])
    return C.pagina_leccion(N, LE.titulo(N), "Lo que se dice y lo que se quiere decir.", ["Lenguaje figurado", "Lectura crítica"],
                            ["<strong>Distinguir</strong> el sentido literal del intencionado.", "<strong>Reconocer</strong> la ironía, la sátira, la paradoja, el eufemismo y la analogía.",
                             "<strong>Explicar</strong> el efecto de cada recurso en el tono.", "<strong>Relacionar</strong> el recurso con el propósito del autor."],
                            estd, conexion, secciones, tarea, quiz, filas, cierre, ("2-3", LE.titulo("2-3")), glosario, P)


REC = ["Ironía", "Sátira", "Paradoja", "Eufemismo", "Analogía"]
M1 = [("Llueve a cántaros y alguien dice: «¡Qué día tan bonito para la playa!».", 0, "Dice lo contrario de lo que piensa."),
      ("Un artículo describe con burla una oficina donde cada trámite exige diez sellos y nadie sabe para qué sirve ninguno.", 1, "Critica una institución exagerando sus defectos."),
      ("«Cuanto más aprendo, más me doy cuenta de lo que no sé».", 2, "Parece contradictorio, pero es verdad."),
      ("«La empresa realizó una reestructuración de su plantilla».", 3, "Suaviza «despidió a trabajadores»."),
      ("«El corazón es como una bomba: empuja la sangre por las arterias igual que la bomba empuja el agua por las tuberías».", 4, "Explica un funcionamiento punto por punto."),
      ("«Mi abuelo pasó a mejor vida el invierno pasado».", 3, "Forma suave de decir «murió»."),
      ("«Es hielo abrasador, es fuego helado». (Quevedo)", 2, "Contradicción que expresa la naturaleza del amor."),
      ("«Gracias por la rapidez», al técnico que tardó tres semanas.", 0, "El elogio no encaja con los hechos."),
      ("Una caricatura muestra a un político prometiendo un puente en una ciudad sin río.", 1, "Burla de las promesas vacías."),
      ("«La memoria es como una biblioteca: lo que no se ordena, después no se encuentra».", 4, "Compara el funcionamiento de la memoria con el de una biblioteca."),
      ("«Para ganar la paz, hay que prepararse para la guerra».", 2, "Dos ideas contrarias que, juntas, expresan una postura."),
      ("«Personas en situación de calle» en lugar de «indigentes».", 3, "Expresión más suave y respetuosa."),
      ("«¡Qué suerte la mía!», dice quien pierde el autobús, se moja y llega tarde.", 0, "Llama suerte a la mala suerte."),
      ("«Explicar la economía a un niño es como explicarle una alcancía: si saca más de lo que mete, se vacía».", 4, "Compara dos funcionamientos para explicar uno."),
      ("«Lo más difícil de la libertad es tener que elegir».", 2, "La libertad, que debería aliviar, también pesa.")]
M2 = [("Su compañero llega una hora tarde y el jefe dice: «Qué puntual vienes hoy».", ["Que llegó muy tarde", "Que llegó a la hora exacta", "Que mañana puede llegar más tarde"], "Ironía: lo contrario."),
      ("«La empresa anunció un ajuste de personal de 200 puestos».", ["Que despedirá a 200 personas", "Que contratará a 200 personas", "Que cambiará de horario a 200 personas"], "Eufemismo de despidos."),
      ("Después de esperar tres horas en la oficina, una señora comenta: «Aquí da gusto lo rápido que atienden».", ["Que la atención es muy lenta", "Que la atención es excelente", "Que va a volver con gusto"], "Ironía de queja."),
      ("«Mi tío está entre trabajos desde hace un año».", ["Que está desempleado", "Que tiene dos empleos", "Que cambia mucho de empleo"], "Eufemismo de desempleo."),
      ("Un comentarista escribe: «Nuestros políticos trabajan tanto que este año solo se tomaron cuatro meses de vacaciones».", ["Que los políticos trabajan poco", "Que los políticos trabajan demasiado", "Que cuatro meses es lo normal"], "Ironía satírica."),
      ("«Vendemos un producto con una pequeña imperfección estética: la pantalla está rota».", ["Que el producto está dañado", "Que el producto es más bonito", "Que el producto es nuevo"], "Eufemismo: los hechos lo contradicen."),
      ("Un vecino que nunca saluda recibe este comentario: «Qué simpático es tu vecino».", ["Que el vecino es antipático", "Que el vecino es muy agradable", "Que el vecino es nuevo en el barrio"], "Ironía."),
      ("El aviso del supermercado dice: «Precios en evolución».", ["Que los precios suben", "Que los precios bajan", "Que los precios no cambian"], "Eufemismo comercial de la subida."),
      ("«Ese restaurante es tan bueno que siempre está vacío», comenta un cliente.", ["Que el restaurante es malo", "Que el restaurante es muy exclusivo", "Que el restaurante es barato"], "Ironía: si fuera bueno, estaría lleno."),
      ("«Las fuerzas del orden procedieron a neutralizar al sospechoso».", ["Que lo detuvieron o lo redujeron por la fuerza", "Que hablaron con él con calma", "Que lo dejaron ir sin cargos"], "Eufemismo del lenguaje oficial.")]
M3 = [("Larra repite «vuelva usted mañana» una y otra vez en su artículo. ¿Qué efecto busca?", ["Que la frase se vuelva símbolo de la pereza que critica", "Dar instrucciones claras a quienes hacen trámites", "Mostrar la cortesía de los empleados de Madrid"], "La repetición convierte la frase en crítica."),
      ("En un pésame se escribe «nos dejó» en lugar de «murió». ¿Qué efecto tiene?", ["Suaviza el dolor con respeto", "Oculta un hecho a la familia", "Hace un chiste sobre la muerte"], "Eufemismo de cortesía."),
      ("Un comunicado dice «daños colaterales» al hablar de civiles heridos. ¿Qué efecto tiene?", ["Hace menos visible una tragedia", "Hace la noticia más emotiva", "Explica con datos lo ocurrido"], "Eufemismo que oculta."),
      ("Un libro de ciencias compara el sistema inmunitario con un ejército. ¿Para qué?", ["Para explicar algo complejo con una imagen conocida", "Para burlarse de los médicos y los científicos", "Para criticar el gasto militar del país"], "La analogía aclara."),
      ("Quevedo define el amor como «una libertad encarcelada». ¿Qué efecto busca?", ["Hacer pensar en lo contradictorio del amor", "Advertir de que el amor es un delito", "Explicar con exactitud qué es el amor"], "La paradoja invita a reflexionar."),
      ("Un cliente escribe una reseña: «Excelente servicio: solo me hicieron esperar dos horas por un café». ¿Qué tono tiene?", ["De queja burlona", "De agradecimiento sincero", "De información neutral"], "La ironía expresa la queja."),
      ("Un artículo satírico exagera la cantidad de formularios que pide una oficina. ¿Cuál es el propósito?", ["Criticar la burocracia para que mejore", "Enseñar a llenar los formularios", "Alabar el orden de la oficina"], "La sátira busca corregir."),
      ("Una empresa dice «reestructuración» en vez de «despidos». ¿Qué efecto busca?", ["Que la noticia suene menos grave", "Que la noticia suene más alegre", "Que la noticia se entienda mejor"], "Suavizar una mala noticia."),
      ("«Cuanto más aprendo, más me doy cuenta de lo que no sé». ¿Qué tono tiene?", ["Reflexivo y humilde", "Burlón y crítico", "Triste y desesperado"], "La paradoja expresa humildad.")]


def practica():
    m1 = [{"enun": f'<div class="texto-breve"><p>{p}</p></div><p><strong>¿Qué recurso es?</strong></p>', "ops": REC, "ok": k, "enOrden": True,
           "pista": "Pregúntese: ¿dice lo contrario?, ¿critica con humor?, ¿une contrarios?, ¿suaviza?, ¿compara un funcionamiento?", "exp": e} for p, k, e in M1]
    m2 = [it(f'<div class="texto-breve"><p>{p}</p></div><p><strong>¿Qué se quiere decir?</strong></p>', o, e, "¿Lo que se dice encaja con la situación? Si no encaja, busque el sentido intencionado.") for p, o, e in M2]
    m3 = [it(f"<p><strong>{p}</strong></p>", o, e, "Piense en el recurso y en lo que el autor quiere lograr en el lector.") for p, o, e in M3]
    mods = [("recurso", "¿Qué recurso es?", C.om("m1", "Lea el ejemplo y elija el recurso.") + '<p class="fuente">Ejemplos creados para practicar, salvo los de Larra y Quevedo.</p>'),
            ("literal", "Lo literal y lo intencionado", C.om("m2", "Elija lo que el hablante quiere decir de verdad.")),
            ("efecto", "El efecto en el tono", C.om("m3", "Elija el efecto o el propósito del recurso."))]
    js = C.js_datos("M1", m1) + C.js_datos("M2", m2) + C.js_datos("M3", m3) + 'creaBanco("m1", M1);\ncreaBanco("m2", M2);\ncreaBanco("m3", M3);\n'
    return C.pagina_practica(N, LE.titulo(N), "Tres actividades · los ejercicios cambian cada vez · dos intentos en cada uno", mods, js)


if __name__ == "__main__":
    LE.construye(N, leccion, practica, horas="Unas 3 a 4 horas")
