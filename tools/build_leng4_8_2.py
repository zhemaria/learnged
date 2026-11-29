# -*- coding: utf-8 -*-
"""LearnGED · Artes del lenguaje (español) · Nivel 4 · Lección 8.2 · Estrategias y formatos de preguntas del GED.
Fuente: clases_leng4/clase_8-2.html (GEDparaHispanos) y gramatica/n4-l8-2.html, adaptadas al marco de LearnGED.
Datos del examen: GED Testing Service, ged.com (150 minutos, 3 secciones, descanso de 10 minutos entre las partes 2 y 3, 45 minutos para la
respuesta extendida; 145 para aprobar, 165-174 College Ready, 175-200 College Ready + Credit). Consultado en noviembre de 2026.
El aviso de los huertos y los textos del examen de prueba (tools/datos_sim_n4.py) son inventados para la lección.
Uso: python3 tools/build_leng4_8_2.py
"""
import os, sys, re, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_es as LE
from leng_es import C
from build_leng3_6_1 import it
from datos_sim_n4 import TEXTOS, SIM

LE.nivel(4)
N = "8-2"
GED = "https://ged.com/about_test/test_subjects/"
SIMULADOR = "https://zhemaria.github.io/examen/lenguaje_lectura"


def NO(x, t): return f'{x} <span class="sb sb-v nota-margen" data-t="{t}"></span>'


AVISO = [("El Distrito de Parques abrirá en marzo 40 parcelas de huerto en el Parque Ríos. Cada parcela mide 10 por 10 pies y se asigna por un año.", "Qué ofrecen"),
         ("Pueden solicitar una parcela las personas mayores de 18 años que vivan en el barrio. La cuota es de $25 al año; las familias que reciben ayuda alimentaria pagan $10.", "Quién y cuánto"),
         ("Las solicitudes se reciben del 1 al 31 de enero. Si hay más solicitudes que parcelas, se hará un sorteo público el 10 de febrero.", "Cuándo y cómo se reparte"),
         ("Quienes reciban una parcela deberán asistir a un taller de dos horas sobre cultivo sin pesticidas. Además, se comprometen a cuidarla: una parcela abandonada durante más de tres semanas se asignará a la siguiente persona de la lista de espera.", "Obligaciones"),
         ("El año pasado, en el programa del Parque Norte, 9 de cada 10 participantes dijeron en una encuesta que comían más verduras. «El huerto me devolvió el contacto con la tierra de mi pueblo», contó una participante.", "Resultados")]

JS_FORMATOS = r"""<script>(function(){
function marca(el,ok){el.classList.remove('bien','mal');el.classList.add(ok?'bien':'mal');}
var d=document.getElementById('fmt-desp');
if(d){d.querySelector('.fmt-comprobar').addEventListener('click',function(){var n=0,s=d.querySelectorAll('select');
 s.forEach(function(x){var ok=x.value===x.getAttribute('data-ok');marca(x,ok);if(ok)n++;});
 d.querySelector('.fmt-res').textContent=n+' de '+s.length+' correctas. '+(n===s.length?'¡Muy bien!':'Revise las marcadas en rojo: lea la oración completa con cada opción.');});}
var c=document.getElementById('fmt-clas');
if(c){c.querySelector('.fmt-comprobar').addEventListener('click',function(){var n=0,s=c.querySelectorAll('select');
 s.forEach(function(x){var ok=x.value===x.getAttribute('data-ok');marca(x,ok);if(ok)n++;});
 c.querySelector('.fmt-res').textContent=n+' de '+s.length+' tarjetas bien clasificadas.'+(n===s.length?' ¡Muy bien!':' Vuelva al aviso y busque la oración que lo dice.');});}
var a=document.getElementById('fmt-area');
if(a){a.addEventListener('click',function(e){var b=e.target.closest('.area-or');if(!b)return;
 a.querySelectorAll('.area-or').forEach(function(z){z.classList.remove('bien','mal');z.setAttribute('aria-pressed','false');});
 var ok=b.hasAttribute('data-ok');marca(b,ok);b.setAttribute('aria-pressed','true');
 a.querySelector('.fmt-res').textContent=ok?'¡Correcto! Esa oración dice exactamente qué pasa con una parcela abandonada.':'No es esa. La pregunta pide qué pasa si alguien no cuida su parcela.';});}
var l=document.getElementById('lista-estr');
if(l){var cnt=function(){var n=l.querySelectorAll('input:checked').length;l.querySelector('.estr-n').textContent='Estrategias marcadas: '+n+' de 4.';};
 l.addEventListener('change',cnt);cnt();}
})();</script>"""


def sel(opts, ok):
    o = "".join(f'<option value="{i}">{x}</option>' for i, x in enumerate(opts))
    return f'<select data-ok="{ok}" aria-label="Elija una opción"><option value="">— elija —</option>{o}</select>'


def leccion():
    P = C.Practicas()
    s1 = f"""<p>Durante cuatro niveles ha aprendido a leer con atención, a analizar argumentos y a escribir con evidencia. Esta lección no añade contenido nuevo: le enseña a usar lo que ya sabe <strong>en las condiciones del examen</strong>, con el reloj en marcha y con preguntas en la pantalla que no siempre son de opción múltiple. Saber cómo funciona el examen quita nervios y ahorra minutos.</p>
{C.tabla("Cómo es el examen de Artes del lenguaje del GED", ["Aspecto", "Lo que debe saber"],
         [["Duración", "150 minutos en total, en tres secciones, con un descanso de 10 minutos entre las partes 2 y 3. Se hace en computadora."],
          ["Respuesta extendida", "Un ensayo a partir de dos textos, con 45 minutos para escribirlo (Lección 8.3)."],
          ["Tipos de pregunta", "Opción múltiple, menú desplegable, arrastrar y soltar, y seleccionar un área (sección 5)."],
          ["Nota", "Para aprobar hace falta al menos 145 en cada materia. De 165 a 174, el resultado indica que está preparado para el <em>college</em>; con 175 o más, además puede recibir créditos universitarios."],
          ["Respuestas incorrectas", "No restan puntos. Por eso nunca debe dejar una pregunta en blanco."]])}
<p class="fuente">Datos de GED Testing Service, <a href="{GED}" target="_blank" rel="noopener">ged.com</a>. Consultados en noviembre de 2026.</p>
{C.caja("tip", "Lo importante", "<p>El examen no pregunta datos de memoria. Toda la información está en los textos. Lo que se evalúa es cómo lee, razona y escribe: justo lo que ha practicado en este nivel. La mayoría de los textos son informativos (artículos, documentos de trabajo, textos de ciencias y de estudios sociales, discursos históricos); una parte menor son literarios.</p>")}
{P("Examen 1", "En el GED, ¿qué conviene hacer con una pregunta que no sabe responder?", ["Dejarla en blanco para no perder puntos", "Elegir la mejor opción: las incorrectas no restan", "Volver a empezar la sección"], 1,
   {0: "Una pregunta en blanco es un punto perdido seguro.", 2: "No se puede."}, "Las respuestas incorrectas <strong>no restan</strong>.")}"""

    av = "".join(f'<p><span class="num-p" aria-hidden="true">{i}</span>{NO(t, n)}</p>' for i, (t, n) in enumerate(AVISO, 1))
    plano = "Aviso a los vecinos: huertos comunitarios en el Parque Ríos. " + " ".join(t for t, _ in AVISO)
    s2 = f"""<p>Leer de forma <strong>activa</strong> es leer con un propósito y dejando huella. En el examen no puede subrayar el texto, pero sí puede usar la hoja o la pizarra borrable que le den para anotar.</p>
{C.tabla("Qué hacer antes, durante y después de leer un texto del examen", ["Momento", "Qué hace"],
         [["Antes", "Lea el título y la fuente: ¿qué tipo de texto es? Eche un vistazo a las preguntas para saber qué buscar."],
          ["Durante", "Al terminar cada párrafo, resuma su idea en tres o cuatro palabras. Fíjese en cifras, fechas, causas y cambios de dirección («sin embargo», «además»)."],
          ["Después", "Antes de responder, vuelva al texto y busque la oración que lo prueba. La respuesta correcta siempre se apoya en el texto, no en lo que usted opina."]])}
<p>Lea el aviso y escriba en su cuaderno un resumen de tres o cuatro palabras para cada párrafo. Después pulse <strong>Ver las notas al margen</strong> y compare. Este texto se usa en toda la lección.</p>
<p>{LE.escuchar(plano, "Escuchar el aviso")} <button type="button" class="btn-sec" id="btn-82" aria-pressed="false">Ver las notas al margen</button></p>
<div class="articulo lectura-sub" id="aviso-82"><p><strong>Aviso a los vecinos: huertos comunitarios en el Parque Ríos</strong></p><p class="fuente">Distrito de Parques · texto inventado para esta lección</p>{av}</div>
<p class="leyenda-partes" id="ley-82"><span>Nota al margen: resumen del párrafo, entre corchetes</span></p>
<script>(function(){{var b=document.getElementById("btn-82"),t=document.getElementById("aviso-82"),l=document.getElementById("ley-82");b.addEventListener("click",function(){{var on=t.classList.toggle("sub-on");l.classList.toggle("ver",on);b.setAttribute("aria-pressed",on?"true":"false");b.textContent=on?"Ocultar las notas":"Ver las notas al margen";}});}})();</script>
{P("Activa 1", "¿Cuándo se hará el sorteo de las parcelas?", ["El 31 de enero", "El 10 de febrero", "En marzo"], 1,
   {0: "Es el último día para presentar la solicitud.", 2: "Es cuando se abren las parcelas."}, "Párrafo 3.")}"""

    s3 = f"""<p>Las opciones incorrectas no son al azar: están pensadas para parecer correctas. Si reconoce las trampas, puede descartarlas aunque dude de la respuesta.</p>
{C.tabla("Cuatro tipos de opciones trampa y cómo reconocerlas", ["Trampa", "Cómo reconocerla"],
         [["Extremo", "Usa «siempre», «nunca», «todos», «ninguno» o exagera lo que dice el texto."], ["Dato mal usado", "Toma palabras o cifras del texto, pero las junta con otra idea."],
          ["No está en el texto", "Suena razonable, pero el texto no lo dice: viene de lo que «sabemos» o suponemos."], ["Cierto, pero no responde", "Es verdad según el texto, pero no contesta la pregunta que se hace."]])}
<div class="texto-breve"><p><strong>Ejemplo resuelto.</strong> Según el aviso, ¿qué ocurre si una persona no cuida su parcela?</p>
<ul><li>A. Debe pagar una multa de $25. → <strong>Dato mal usado:</strong> $25 es la cuota, no una multa.</li>
<li>B. El distrito cerrará todos los huertos del parque. → <strong>Extremo:</strong> el texto no dice nada parecido.</li>
<li>C. La parcela pasa a otra persona de la lista de espera. → <strong>Correcta:</strong> párrafo 4.</li>
<li>D. Los vecinos la cuidan entre todos. → <strong>No está en el texto.</strong></li></ul></div>
{C.caja("tip", "Si duda entre dos opciones", "<p>Vuelva a la pregunta, fíjese en su palabra clave («qué ocurre», «por qué», «qué propósito») y busque en el texto la oración que la responde. La opción que se puede señalar con el dedo en el texto es la buena.</p>")}
{C.caja("tip", "Si tiene con quién practicar: «Explique su descarte»", "<p>Respondan juntos una pregunta del examen de prueba, pero en voz alta: por qué descartaron cada opción. Decir el porqué en voz alta fija la estrategia.</p>")}
{P("Trampa 1", "Pregunta: ¿cuánto paga una familia que recibe ayuda alimentaria? Opción: «Nada: la parcela es gratis para todas las familias». ¿Qué trampa es?", ["Cierto, pero no responde", "Extremo y no está en el texto", "Es la respuesta correcta"], 1,
   {0: "No es cierto: pagan $10.", 2: "El aviso dice $10."}, "Exagera («todas») y contradice el aviso.")}"""

    s4 = f"""<p>Haga la cuenta: si hay unos 2 minutos por pregunta, incluido el tiempo de lectura, una sección de 60 minutos da para unas 27 o 30 preguntas. En la respuesta extendida, reparta los 45 minutos así: de 5 a 10 para planificar, de 25 a 30 para escribir y de 5 a 10 para revisar (Lección 7.1).</p>
{C.tabla("Reglas para manejar el tiempo durante el examen", ["Regla", "Por qué"],
         [["No se quede atascado más de 3 minutos en una pregunta.", "Cada pregunta vale lo mismo; las fáciles del final también cuentan."],
          ["Si duda, elija la mejor opción, anótela en su hoja y siga.", "Si le sobra tiempo, vuelve a ella antes de terminar la sección."],
          ["Mire el reloj de la pantalla cada cinco o seis preguntas.", "A mitad del tiempo debería ir por la mitad de las preguntas."],
          ["En los últimos minutos, responda todo lo que falte.", "Las respuestas incorrectas no restan: una pregunta en blanco es un punto perdido seguro."]])}
{P("Tiempo 1", "Lleva 4 minutos en una pregunta difícil. ¿Qué hace?", ["Sigo hasta resolverla, cueste lo que cueste", "Elijo la mejor opción, la anoto y sigo", "La dejo en blanco y no vuelvo"], 1,
   {0: "Pierde tiempo para las demás.", 2: "Una pregunta en blanco no suma."}, "No se atasque más de <strong>3 minutos</strong>.")}"""

    desp = (f'<div class="fmt" id="fmt-desp"><p><strong>a) Menú desplegable.</strong> Una vecina escribe al Distrito de Parques. Elija la opción correcta en cada espacio y pulse «Comprobar».</p>'
            f'<div class="texto-breve"><p>Estimados señores: Me gustaría solicitar una parcela, {sel(["pero", "porque", "aunque"], 0)} no sé si puedo, ya que {sel(["vivo", "vivía", "viviría"], 0)} en el barrio desde hace solo dos meses. '
            f'También quiero saber si {sel(["hay", "ahí", "ay"], 0)} descuento para las familias que reciben ayuda alimentaria. Muchas gracias por {sel(["su", "sus", "suyo"], 0)} atención.</p></div>'
            '<p><button type="button" class="btn-sec fmt-comprobar">Comprobar</button> <span class="fmt-res" role="status" aria-live="polite"></span></p></div>')
    cats = ["Lo dice el aviso", "No lo dice el aviso"]
    tarjetas = [("Las parcelas miden 10 por 10 pies.", 0), ("El taller dura dos horas.", 0), ("Se pueden cultivar flores y verduras.", 1),
                ("El sorteo es público.", 0), ("El agua para regar es gratis.", 1), ("Hay 40 parcelas en el Parque Ríos.", 0)]
    clas = ('<div class="fmt" id="fmt-clas"><p><strong>b) Arrastrar y soltar.</strong> En el examen llevaría cada tarjeta a su caja con el ratón. Aquí, elija la caja de cada tarjeta en el menú y pulse «Comprobar».</p><ul class="fmt-tarjetas">'
            + "".join(f'<li><span>{t}</span> {sel(cats, k)}</li>' for t, k in tarjetas)
            + '</ul><p><button type="button" class="btn-sec fmt-comprobar">Comprobar</button> <span class="fmt-res" role="status" aria-live="polite"></span></p></div>')
    ors = ["Quienes reciban una parcela deberán asistir a un taller de dos horas sobre cultivo sin pesticidas.", "Además, se comprometen a cuidarla:",
           "una parcela abandonada durante más de tres semanas se asignará a la siguiente persona de la lista de espera."]
    area = ('<div class="fmt" id="fmt-area"><p><strong>c) Seleccionar un área.</strong> Haga clic en la parte del párrafo 4 que dice qué pasa si alguien no cuida su parcela.</p><div class="texto-breve"><p>'
            + " ".join(f'<button type="button" class="area-or" aria-pressed="false"{" data-ok" if i == 2 else ""}>{o}</button>' for i, o in enumerate(ors))
            + '</p></div><p><span class="fmt-res" role="status" aria-live="polite"></span></p></div>')
    s5 = f"""{C.tabla("Los formatos de preguntas del examen y qué hacer en cada uno", ["Formato", "Cómo es", "Consejo"],
         [["Opción múltiple", "Cuatro opciones; una es correcta.", "Descarte las trampas y busque la prueba en el texto."],
          ["Menú desplegable", "Un texto con espacios; en cada uno elige la palabra o la frase correcta. Se usa sobre todo para las convenciones del idioma.", "Lea la oración completa con cada opción, en voz baja."],
          ["Arrastrar y soltar", "Lleva tarjetas a cajas o a un orden: clasificar datos, ordenar hechos, completar un esquema.", "Empiece por las tarjetas que tiene claras; las dudosas, al final."],
          ["Seleccionar un área", "Hace clic en una parte del texto o de una imagen.", "Lea la pregunta dos veces: suele pedir una parte muy concreta."]])}
<h3>Pruébelos con el aviso de los huertos</h3>
{desp}{clas}{area}{JS_FORMATOS}"""

    s6 = f"""<p>Use esta lista cada vez que practique con el examen de prueba. Marque lo que hizo. Las marcas se borran al recargar la página.</p>
<div id="lista-estr"><ul class="lista-estr">
<li><label><input type="checkbox"> Aplico la lectura activa: resumo cada párrafo y vuelvo al texto antes de responder.</label></li>
<li><label><input type="checkbox"> Manejo el tiempo: unos 2 minutos por pregunta; no me atasco ni dejo preguntas en blanco.</label></li>
<li><label><input type="checkbox"> Descarto distractores con criterio: sé decir por qué una opción es una trampa.</label></li>
<li><label><input type="checkbox"> Reconozco el formato de cada pregunta y sé cómo responderlo.</label></li></ul>
<p class="estr-n" role="status" aria-live="polite">Estrategias marcadas: 0 de 4.</p></div>"""

    s7 = f"""<p>Cuando haya practicado los formatos, haga el <strong>examen de prueba de 15 preguntas</strong> de la práctica de esta lección, con un texto informativo y uno literario, en 30 minutos.</p>
<p>Después, si quiere un examen completo, use el <a href="{SIMULADOR}" target="_blank" rel="noopener">simulador de Artes del lenguaje de GEDparaHispanos</a>: tiene 45 preguntas en dos partes cronometradas, con el descanso entre ellas, y al final da un informe por temas. Le pedirá su nombre y un código de grupo de 4 caracteres: si está en una clase, use el que le dé su profesor; si estudia por su cuenta, escriba 9999. GED Testing Service ofrece además un examen de práctica oficial, <em>GED Ready</em>, en <a href="https://ged.com" target="_blank" rel="noopener">ged.com</a>.</p>
{C.caja("tip", "Prepárese como el día del examen", "<p>Busque un lugar sin ruido, apague el teléfono, tenga a mano una hoja para anotar y respete el descanso. Después, revise los resultados: ¿en qué áreas falló más? Vuelva a esas lecciones antes de repetir.</p>")}"""

    secciones = [("s1", "Cómo es el examen", s1), ("s2", "Estrategia 1: la lectura activa", s2), ("s3", "Estrategia 2: descartar opciones", s3),
                 ("s4", "Estrategia 3: manejar el tiempo", s4), ("s5", "Los formatos de preguntas", s5), ("s6", "Su lista de estrategias", s6), ("s7", "Practique con el examen de prueba", s7)]
    tarea = [("El examen de prueba.", "Haga el examen de prueba de 15 preguntas de la práctica en 30 minutos."),
             ("Sus trampas.", "Escriba en su cuaderno tres preguntas que falló y, para cada una, qué tipo de trampa era la opción que eligió."),
             ("El examen completo.", "Cuando se sienta listo, haga un examen de práctica completo y guarde el resultado para compararlo con el próximo intento.")]
    quiz = [
        ("¿Cuánto dura el examen de Artes del lenguaje del GED?", ["150 minutos, con un descanso de 10", "45 minutos sin descanso", "3 horas y media"], 0, {1: "Eso es la respuesta extendida.", 2: "No."}, "Según ged.com."),
        ("¿Cuánto tiempo hay para la respuesta extendida?", ["45 minutos", "15 minutos", "90 minutos"], 0, {1: "No.", 2: "No."}, "45 minutos."),
        ("¿Qué nota hace falta para aprobar cada materia?", ["145", "100", "200"], 0, {1: "Es el mínimo de la escala.", 2: "Es el máximo."}, "<strong>145</strong>."),
        ("¿Por qué no hay que dejar preguntas en blanco?", ["Porque las incorrectas no restan puntos", "Porque el examen no termina", "Porque se repite la pregunta"], 0, {1: "No.", 2: "No."}, "Una pregunta en blanco es un punto perdido."),
        ("¿Qué hace en la lectura activa <strong>después</strong> de leer?", ["Vuelvo al texto y busco la oración que prueba la respuesta", "Respondo según lo que yo opino", "Leo solo las opciones"], 0, {1: "La respuesta se apoya en el texto.", 2: "No."}, "Buscar la <strong>prueba</strong>."),
        ("Una opción usa «todos» y «nunca». ¿Qué trampa puede ser?", ["Extremo", "Cierto, pero no responde", "Dato mal usado"], 0, {1: "No.", 2: "No."}, "<strong>Extremo</strong>."),
        ("En el aviso, «$25» como multa por abandonar la parcela es…", ["un dato mal usado: $25 es la cuota", "la respuesta correcta", "un extremo"], 0, {1: "No hay multa.", 2: "No."}, "La cifra está, pero con otra idea."),
        ("¿Cuántos minutos, más o menos, hay por pregunta?", ["Unos 2", "Unos 10", "Unos 30 segundos"], 0, {1: "No.", 2: "No."}, "Incluido el tiempo de lectura."),
        ("¿Cuánto tiempo máximo conviene dedicar a una pregunta difícil?", ["Unos 3 minutos", "Todo el que haga falta", "Ninguno: se salta siempre"], 0, {1: "No.", 2: "No."}, "Después, elija y siga."),
        ("¿Para qué se usa sobre todo el menú desplegable?", ["Para las convenciones del idioma", "Para el ensayo", "Para las gráficas"], 0, {1: "No.", 2: "No."}, "Gramática, puntuación, ortografía."),
        ("En arrastrar y soltar, ¿por dónde conviene empezar?", ["Por las tarjetas que tiene claras", "Por las más difíciles", "Por el final"], 0, {1: "No.", 2: "No."}, "Las dudosas, al final."),
        ("Según el aviso, ¿quién puede solicitar una parcela?", ["Las personas mayores de 18 años que vivan en el barrio", "Cualquier persona de la ciudad", "Solo las familias con ayuda alimentaria"], 0, {1: "Es un extremo.", 2: "Ellas pagan menos, pero no son las únicas."}, "Párrafo 2."),
    ]
    filas = [
        ("Lectura activa", "Resumo cada párrafo y busco la prueba antes de responder.", "Lo hago a veces.", "Respondo de memoria (<a href=\"#s2\">repase la sección 2</a>)."),
        ("Descartar", "Nombro el tipo de trampa de cada opción.", "Descarto, sin saber por qué.", "Caigo en las trampas (<a href=\"#s3\">repase la sección 3</a>)."),
        ("Tiempo y formatos", "Reparto el tiempo y conozco los cuatro formatos.", "Conozco los formatos.", "Me quedo sin tiempo (<a href=\"#s4\">repase las secciones 4 y 5</a>)."),
    ]
    cierre = "<p>Ya conoce el examen y sus estrategias. En la última lección del nivel escribirá una <strong>respuesta extendida</strong> completa, hará el proyecto final y la evaluación del Nivel 4.</p>"
    glosario = [("Lectura activa", "Leer con un propósito, resumiendo y buscando la prueba en el texto."), ("Distractor", "Opción incorrecta pensada para parecer correcta."),
                ("Menú desplegable", "Formato en el que se elige una palabra o frase para completar un espacio."), ("Arrastrar y soltar", "Formato en el que se llevan tarjetas a cajas o a un orden."),
                ("Seleccionar un área", "Formato en el que se hace clic en una parte del texto o de una imagen."), ("Respuesta extendida", "Ensayo de 45 minutos a partir de dos textos.")]
    conexion = ("<p>Esta lección no añade contenido: reúne las destrezas de los cuatro niveles y las pone en las condiciones del examen.</p>"
                "<p><strong>Lo que necesita:</strong> una hoja para anotar y, para el examen de prueba, 30 minutos sin interrupciones.</p>")
    estd = LE.estandares(["R.2.1", "R.8.2"], base=["L.1.1"])
    return C.pagina_leccion(N, LE.titulo(N), "Saber cómo es el examen quita nervios y ahorra minutos.", ["Examen GED", "Estrategias"],
                            ["<strong>Conocer</strong> la estructura, el tiempo y la nota del examen.", "<strong>Aplicar</strong> la lectura activa y el descarte de trampas.",
                             "<strong>Manejar</strong> el tiempo: unos 2 minutos por pregunta.", "<strong>Responder</strong> los cuatro formatos de pregunta."],
                            estd, conexion, secciones, tarea, quiz, filas, cierre, ("8-3", LE.titulo("8-3")), glosario, P)


def tb(t, q): return f'<div class="texto-breve"><p>{t}</p></div><p><strong>{q}</strong></p>'


OM = [("«La biblioteca ampliará su horario a partir de mayo. Los sábados abrirá hasta las 8 de la noche, y los domingos, de 12 a 5. La medida responde a una encuesta en la que el 62&nbsp;% de los usuarios pidió más horas en fin de semana».", "¿Por qué se amplía el horario?", ["Porque la mayoría de los usuarios lo pidió en una encuesta", "Porque todos los vecinos trabajan de lunes a viernes", "Porque la biblioteca cerraba los sábados a las 8"], "62&nbsp;% es la mayoría. La segunda es un extremo; la tercera, un dato mal usado."),
      ("«Aunque la fábrica creó 200 empleos, los vecinos se quejan del ruido nocturno. El ayuntamiento estudia limitar el horario de carga y descarga».", "¿Cuál es la idea principal?", ["La fábrica trae empleo, pero también un problema que se busca resolver", "La fábrica debería cerrar porque molesta a todo el barrio", "El ayuntamiento ya prohibió la carga y la descarga de noche"], "Recoge las dos partes. La tercera exagera: solo lo «estudia»."),
      ("«María guardó la carta sin abrirla. Durante tres días la miró sobre la mesa, como quien mira una puerta que no se atreve a cruzar».", "¿Qué sugiere la comparación?", ["Que María teme lo que la carta puede cambiar en su vida", "Que la carta estaba cerrada con llave dentro de un cajón", "Que María no sabe leer y necesita que alguien la ayude"], "La puerta es un paso hacia algo desconocido."),
      ("«El informe recomienda plantar árboles en las calles más calurosas. Según sus autores, una calle arbolada puede estar varios grados más fresca en verano».", "¿Qué función cumple la segunda oración?", ["Da la razón que apoya la recomendación", "Presenta un contrargumento a la recomendación", "Cuenta una anécdota personal de los autores"], "Es la evidencia."),
      ("«Los críticos dicen que el nuevo carril para bicicletas causará atascos. Sin embargo, en las tres ciudades que lo probaron, el tiempo de viaje en carro apenas cambió».", "¿Qué hace el autor en la segunda oración?", ["Refuta la objeción con evidencia", "Ataca a los críticos personalmente", "Cambia de tema para no responder"], "«Sin embargo» y datos."),
      ("«La nueva política de la empresa es, sin duda, un desastre total que solo un incompetente podría haber aprobado».", "¿Qué problema tiene el razonamiento?", ["Usa palabras cargadas y ataca a la persona sin dar pruebas", "Usa demasiados datos con su fuente para un texto breve", "Es demasiado objetivo y no deja clara la postura del autor"], "Lenguaje cargado y ataque a la persona."),
      ("«El sendero era tan empinado que, al llegar arriba, Tomás tuvo que sentarse en una piedra. Desde allí, el pueblo parecía un juguete».", "¿Qué se puede inferir?", ["Tomás está cansado y el pueblo queda muy lejos y abajo", "Tomás vive en un pueblo donde fabrican juguetes", "El sendero era fácil y Tomás subió sin esfuerzo"], "Se sienta (cansancio); el pueblo se ve pequeño (lejos)."),
      ("«Recuerde: la renovación del permiso debe hacerse en persona. No se aceptarán solicitudes por correo ni por teléfono».", "¿Qué debe hacer quien quiere renovar su permiso?", ["Ir a hacer el trámite en persona", "Enviar la solicitud por correo", "Llamar por teléfono a la oficina"], "Las otras dos están prohibidas en el texto."),
      ("Texto 1: «La jornada de cuatro días aumenta la productividad». Texto 2: «En algunos sectores, como la salud, la jornada de cuatro días es difícil de aplicar».", "¿Cómo se relacionan los textos?", ["El texto 2 matiza la idea del texto 1", "El texto 2 repite la idea del texto 1", "El texto 2 no tiene relación con el texto 1"], "Añade un límite."),
      ("«El nuevo puente, inaugurado en 2019, redujo a la mitad el tiempo de viaje entre los dos barrios».", "En el contexto, ¿qué significa «inaugurado»?", ["Abierto al público por primera vez", "Reparado después de una avería", "Diseñado por un equipo de ingenieros"], "Inaugurar es abrir o estrenar.")]
DESP = [("Correo de trabajo", "Estimado señor López: Le escribo para informarle de que el pedido [[0]] el martes. Los documentos que me pidió [[1]] en el archivo adjunto. Si tiene alguna pregunta, no dude en [[2]].",
         [(["llegará", "llegara", "llegó"], "Hecho futuro anunciado: futuro de indicativo, con tilde."), (["están", "está", "estás"], "El sujeto es «los documentos» (plural)."), (["contactarme", "contactarnos a mí", "contactándome"], "«No dude en» más infinitivo.")]),
        ("Aviso del edificio", "A partir del lunes, el ascensor estará en reparación. [[0]], los vecinos deberán usar las escaleras. Pedimos disculpas a [[1]] tengan dificultades para subir y les ofrecemos ayuda en la portería.",
         [(["Por lo tanto", "Sin embargo", "Por ejemplo"], "Es una consecuencia de la reparación."), (["quienes", "quién", "cuales"], "Relativo de persona, plural y sin tilde.")]),
        ("Informe escolar", "Los estudiantes [[0]] participaron en el proyecto mejoraron sus notas. [[1]] embargo, el informe advierte que el grupo era pequeño, [[2]] los resultados deben tomarse con cautela.",
         [(["que", "quien", "cuyos"], "Relativo que introduce la subordinada."), (["Sin", "Con", "Por"], "La locución es «sin embargo»."), (["así que", "aunque", "porque"], "Consecuencia: el grupo era pequeño, así que hay que ser cauteloso.")]),
        ("Ensayo argumentativo", "Algunos opinan que el transporte gratuito es demasiado caro. [[0]], los datos de otras ciudades muestran que el aumento de pasajeros reduce el tráfico. Si la ciudad [[1]] este programa, ahorraría en el mantenimiento de las calles.",
         [(["No obstante", "Además", "En primer lugar"], "Introduce una refutación: contraste."), (["adoptara", "adoptaría", "adopta"], "Condicional hipotético: «si» más imperfecto de subjuntivo… condicional.")]),
        ("Solicitud de empleo", "Me dirijo a ustedes para solicitar el puesto de recepcionista [[0]] publicaron en su página web. Tengo cinco años de experiencia en atención al público, y [[1]] hablo inglés y español con fluidez.",
         [(["que", "el cual que", "cual"], "Relativo simple: «el puesto que publicaron»."), (["asimismo", "no obstante", "por lo tanto"], "Suma otro mérito: adición («asimismo» significa «además»).")])]
ARR = [("¿Hecho u opinión?", ["Hecho (se puede comprobar)", "Opinión (es un juicio)"], [("La biblioteca abre los domingos de 12 a 5.", 0), ("El 62&nbsp;% de los usuarios pidió más horas.", 0), ("El nuevo horario es el mejor de la ciudad.", 1), ("Abrir los domingos es una idea genial.", 1), ("La biblioteca tiene 40 computadoras.", 0)]),
       ("Afirmación: «La ciudad debería plantar más árboles en las calles»", ["Apoya la afirmación", "Contradice la afirmación", "No tiene relación"], [("Las calles arboladas son más frescas en verano.", 0), ("Los árboles reducen la contaminación del aire.", 0), ("Las raíces pueden romper las aceras si no se cuidan.", 1), ("El mantenimiento de los árboles cuesta dinero cada año.", 1), ("La ciudad tiene tres equipos de fútbol.", 2)]),
       ("Recursos literarios", ["Símil", "Metáfora", "Personificación"], [("Sus ojos brillaban como dos linternas.", 0), ("Su voz era un río tranquilo.", 1), ("La ciudad es una selva de cemento.", 1), ("El viento susurraba entre las hojas.", 2), ("La casa vieja dormía al final de la calle.", 2)]),
       ("Partes del ensayo argumentativo", ["Introducción", "Desarrollo", "Conclusión"], [("Este ensayo defiende que las bibliotecas deberían abrir los domingos.", 0), ("En primer lugar, según una encuesta, el 62&nbsp;% lo pide.", 1), ("Es cierto que cuesta dinero; sin embargo, podría abrir solo cinco horas.", 1), ("En resumen, abrir los domingos acerca la biblioteca a quien más la necesita.", 2)]),
       ("¿Qué tipo de texto es?", ["Informativo", "Literario", "Argumentativo"], [("Un memorando sobre el nuevo horario de trabajo", 0), ("Las instrucciones para renovar un permiso", 0), ("Un cuento sobre un hombre que espera en una estación", 1), ("Un poema sobre el mar", 1), ("Una carta al periódico que pide cerrar una calle", 2)])]

JS_SIM = r"""
(function(){
var TEXTOS=__T__, SIM=__S__;
function bar(a){a=a.slice();for(var k=a.length-1;k>0;k--){var r=Math.floor(Math.random()*(k+1)),t=a[k];a[k]=a[r];a[r]=t;}return a;}
var caja=document.getElementById('sim'); if(!caja)return;
var el={}, res=document.getElementById('sim-res'), h='', x=-1;
SIM.forEach(function(q,i){
  if(q.x!==x){x=q.x; h+=TEXTOS[x]+'<p><button type="button" class="btn-sec sim-oir" data-x="'+x+'">Escuchar el texto '+(x+1)+'</button></p>';}
  var orden=bar(q.o.map(function(_,j){return j;}));
  h+='<div class="sim-preg" role="group" aria-labelledby="sim-e'+i+'"><p class="sim-enun" id="sim-e'+i+'"><strong>'+(i+1)+'.</strong> '+q.t+'</p><div class="sim-ops">'+
    orden.map(function(j){return '<button type="button" class="sim-op" data-i="'+i+'" data-j="'+j+'" aria-pressed="false">'+q.o[j]+'</button>';}).join('')+'</div></div>';
});
caja.innerHTML=h;
caja.addEventListener('click',function(ev){
  var o=ev.target.closest('.sim-oir'); if(o){var c=document.getElementById(o.getAttribute('data-x')==='0'?'sim-a':'sim-b').cloneNode(true); c.querySelectorAll('.np').forEach(function(n){n.remove();});
    if('speechSynthesis' in window){speechSynthesis.cancel();var u=new SpeechSynthesisUtterance(c.textContent);u.lang='es-US';u.rate=0.9;speechSynthesis.speak(u);} return;}
  var b=ev.target.closest('.sim-op'); if(!b||b.disabled)return; var i=b.getAttribute('data-i');
  caja.querySelectorAll('.sim-op[data-i="'+i+'"]').forEach(function(z){z.classList.remove('elegida');z.setAttribute('aria-pressed','false');});
  b.classList.add('elegida'); b.setAttribute('aria-pressed','true'); el[i]=+b.getAttribute('data-j');
});
var cal=document.getElementById('sim-calificar'), rei=document.getElementById('sim-reintentar'), aviso=false;
cal.addEventListener('click',function(){
  var faltan=SIM.length-Object.keys(el).length;
  if(faltan&&!aviso){aviso=true; res.textContent='Le faltan '+faltan+' pregunta(s). En el examen, una pregunta en blanco es un punto perdido: respóndalas o pulse otra vez «Ver mi resultado».'; res.className='sim-res aviso'; return;}
  var bien=0, a=[0,0];
  SIM.forEach(function(q,i){
    caja.querySelectorAll('.sim-op[data-i="'+i+'"]').forEach(function(z){var j=+z.getAttribute('data-j'); z.disabled=true; z.classList.remove('elegida');
      if(j===0)z.classList.add('correcta'); else if(el[i]===j)z.classList.add('incorrecta');});
    if(el[i]===0){bien++; a[q.x]++;}
    var p=document.createElement('p'); p.className='sim-exp'; p.textContent=(el[i]===0?'✓ ':'✗ ')+q.e; caja.querySelectorAll('.sim-preg')[i].appendChild(p);
  });
  var ok=bien>=12;
  res.textContent=(ok?'¡Muy bien! ':'Resultado: ')+bien+' de 15 (texto informativo: '+a[0]+' de 8; texto literario: '+a[1]+' de 7). '+(ok?'Está listo para probar un examen completo.':'Lea las explicaciones de las preguntas marcadas con ✗, piense qué trampa le engañó y vuelva a intentarlo.');
  res.className='sim-res '+(ok?'bien':'aviso'); cal.style.display='none'; rei.style.display='inline-block'; res.scrollIntoView({behavior:'smooth',block:'center'});
});
rei.addEventListener('click',function(){
  caja.querySelectorAll('.sim-op').forEach(function(z){z.disabled=false; z.classList.remove('correcta','incorrecta','elegida'); z.setAttribute('aria-pressed','false');});
  caja.querySelectorAll('.sim-exp').forEach(function(n){n.remove();}); el={}; aviso=false; res.className='sim-res'; res.textContent=''; rei.style.display='none'; cal.style.display='inline-block';
  document.getElementById('simulacro').scrollIntoView({block:'start'});
});
var crono=document.getElementById('sim-crono'), cb=document.getElementById('sim-crono-btn'), t=null, resta=1800;
function pinta(){var m=Math.floor(resta/60), s=resta%60; crono.textContent=m+':'+(s<10?'0':'')+s;}
cb.addEventListener('click',function(){if(t){clearInterval(t);t=null;cb.textContent='Seguir';return;} cb.textContent='Pausa';
  t=setInterval(function(){resta--; pinta(); if(resta===900)crono.setAttribute('title','Quedan 15 minutos: debería ir por la pregunta 8.'); if(resta<=0){clearInterval(t);t=null;cb.disabled=true;crono.textContent='Se acabó el tiempo. Pulse «Ver mi resultado».';}},1000);});
pinta();
})();
"""


def practica():
    m1 = [it(tb(t, q), o, e, "Busque en el texto la oración que lo prueba y descarte las trampas: extremo, dato mal usado, no está en el texto.") for t, q, o, e in OM]
    m2 = []
    for tit, txt, huecos in DESP:
        for k, (ops, exp) in enumerate(huecos):
            t = txt
            for j in range(len(huecos)):
                t = t.replace(f"[[{j}]]", "<strong>____</strong>" if j == k else ("<em>" + huecos[j][0][0] + "</em>"))
            m2.append(it(f'<div class="texto-breve"><p><strong>{tit}.</strong> {t}</p></div><p><strong>¿Qué va en el espacio?</strong></p>', ops, exp, "Lea la oración completa con cada opción, en voz baja."))
    m3 = []
    for tit, cajas, fichas in ARR:
        for t, k in fichas:
            m3.append({"enun": f'<div class="texto-breve"><p><strong>{tit}</strong></p><p>Tarjeta: «{t[:-1] if t.endswith(".") else t}».</p></div><p><strong>¿A qué caja va la tarjeta?</strong></p>',
                       "ops": cajas, "ok": k, "enOrden": True, "pista": "Empiece por lo que tiene claro y compruebe con la definición de cada caja.", "exp": cajas[k] + "."})
    sim_html = ('<p>15 preguntas sobre dos textos, uno informativo y uno literario, inventados para esta lección. En el examen tendría unos 30 minutos para algo así. '
                'Responda todas y pulse «Ver mi resultado»; para aprobar el examen de prueba hacen falta 12.</p>'
                '<p><strong>Cronómetro:</strong> <span id="sim-crono" role="timer" aria-live="off">30:00</span> <button type="button" class="btn-sec" id="sim-crono-btn">Empezar</button></p>'
                '<div id="sim"></div><p><button type="button" class="btn" id="sim-calificar">Ver mi resultado</button> <button type="button" class="btn" id="sim-reintentar" style="display:none">Volver a intentarlo</button></p>'
                '<p id="sim-res" class="sim-res" role="status" aria-live="polite"></p>')
    mods = [("om", "Opción múltiple", C.om("m1", "Responda como en el examen: busque la prueba y descarte las trampas.") + '<p class="fuente">Textos breves creados para practicar.</p>'),
            ("desplegable", "Menú desplegable", C.om("m2", "Elija la palabra o la frase que va en el espacio. Las demás ya están completas, en cursiva.")),
            ("arrastrar", "Arrastrar y soltar", C.om("m3", "En el examen llevaría la tarjeta a su caja con el ratón; aquí, elija la caja.")),
            ("simulacro", "Examen de prueba de 15 preguntas", sim_html)]
    js = (C.js_datos("M1", m1) + C.js_datos("M2", m2) + C.js_datos("M3", m3) + 'creaBanco("m1", M1);\ncreaBanco("m2", M2);\ncreaBanco("m3", M3);\n'
          + JS_SIM.replace("__T__", json.dumps(TEXTOS, ensure_ascii=False)).replace("__S__", json.dumps(SIM, ensure_ascii=False)))
    return C.pagina_practica(N, LE.titulo(N), "Cuatro actividades · los ejercicios cambian cada vez · un examen de prueba de 15 preguntas", mods, js)


if __name__ == "__main__":
    LE.construye(N, leccion, practica, horas="Unas 3 a 4 horas")
