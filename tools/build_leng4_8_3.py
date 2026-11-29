# -*- coding: utf-8 -*-
"""LearnGED · Artes del lenguaje (español) · Nivel 4 · Lección 8.3 · Respuesta extendida, proyecto final y evaluación del nivel.
Fuente: clases_leng4/clase_8-3.html (GEDparaHispanos), adaptada al marco de LearnGED.
Datos del Texto 1: CDC, comunicado «Most US middle and high schools start the school day too early» (6 de agosto de 2015), con la recomendación
de la Academia Estadounidense de Pediatría (2014); ley SB 328 de California (firmada el 13 de octubre de 2019, vigente desde el 1 de julio de 2022).
Rúbrica: GED Testing Service (resumida y traducida). Los autores de los textos son inventados.
La página de práctica es la evaluación final del Nivel 4: 32 preguntas (4 de cada tema), sorteadas en cada intento entre las preguntas
de los cuestionarios de todas las lecciones del nivel (se recogen ejecutando sus builders y se descartan las que remiten a un texto,
una gráfica o una fuente de su lección). Hay que volver a correr este builder cuando cambie un cuestionario.
Uso: python3 tools/build_leng4_8_3.py
"""
import os, sys, importlib, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_es as LE
from leng_es import C
from build_leng2_7_1 import taller

LE.nivel(4)
N = "8-3"
NIV = 4
MALO = ["En el cuento", "En el texto", "del texto", "el texto", "los textos", "texto A", "texto B", "Texto A", "Texto B", "Texto 1", "Texto 2", "En la gráfica", "la gráfica", "En el mapa", "En la tabla", "la tabla",
        "audio", "<svg", "<figure", "class=\"fuente\"", "En «", "Según la", "Según el", "artículo", "lección", "Lección", "sección", "data-", "párrafo", "fragmento", "diálogo",
        "modelo", "la rúbrica", "esta carta", "la carta", "este aviso", "el aviso", "la noticia", "el poema", "la foto", "el mapa", "el discurso", "pasaje", "maceta", "bitácora",
        "el informe", "el relato", "el soneto", "el ensayo", "el argumento", "Fuente", "la réplica", "Ernesto", "Rosario", "Mateo", "Elvira", "Joaquín", "Villanueva", "Ortiz", "Méndez",
        "Larra", "Quevedo", "Martí", "Douglass", "Lincoln", "Telli", "Jenner", "Balmis", "planta", "frijol", "tifoidea", "canal", "túnel", "gigantes", "Sans-délai", "huert", "parcela",
        "evaluación final", "Nivel 4", "el autor", "la autora", "Academia Estadounidense", "el experimento", "la escena", "Chicago", "Puerto Rico", "puertorriqueñas", "Cartagena", "Park Service", "máquina", "¿En qué difieren?", "tren", "comparar las fuentes", "En el taller", "hipótesis «", "buscando el sol", "oscuridad", "4 de julio", "Su hijo"]
CDC = "https://www.cdc.gov/media/releases/2015/p0806-school-sleep.html"


def mk(x, c, t): return f'<span class="sb sb-{c}" data-t="{t}">{x}</span>'


T1 = [("Cada mañana veo en mi consulta a adolescentes agotados. No es pereza: durante la adolescencia, el reloj biológico se retrasa, y a muchos jóvenes les cuesta dormirse temprano. Si las clases empiezan a las 7:30, es casi imposible que duerman lo que necesitan."),
      ("Según los Centros para el Control y la Prevención de Enfermedades (CDC), los adolescentes necesitan entre 8.5 y 9.5 horas de sueño en las noches de escuela, y dos de cada tres estudiantes de secundaria no las duermen. Los CDC relacionan la falta de sueño con el sobrepeso, el consumo de alcohol y tabaco, y un peor rendimiento escolar."),
      ("Por eso, la Academia Estadounidense de Pediatría recomendó en 2014 que las escuelas intermedias y secundarias no empiecen antes de las 8:30 de la mañana. Sin embargo, en el curso 2011-2012, menos de una de cada cinco empezaba a esa hora o más tarde."),
      ("Cambiar es posible. En 2019, California aprobó una ley que, desde 2022, impide que sus secundarias empiecen antes de las 8:30. Si un estado de 39 millones de habitantes puede hacerlo, nuestro distrito también puede."),
      ("Retrasar la entrada una hora no es un capricho: es una medida de salud pública.")]
T2 = ["Llevo veinte años organizando los autobuses del distrito y les aseguro que el horario actual funciona. Las secundarias empiezan a las 7:30, y así ha sido siempre.",
      "Mi propio hijo se levantaba a las seis todos los días y sacaba buenas notas. Si él pudo, cualquier estudiante puede. Lo que hace falta es disciplina, no más horas en la cama.",
      "Además, cambiar el horario saldría caro. Los mismos autobuses que llevan a los alumnos de secundaria hacen después la ruta de primaria; si la secundaria empieza más tarde, habría que comprar más autobuses o contratar más conductores.",
      "Y no olvidemos lo que vendría después: si hoy retrasamos la entrada a las 8:30, mañana los estudiantes pedirán empezar a las diez, y pronto querrán empezar a mediodía.",
      "Los padres que trabajan temprano también necesitan que sus hijos salgan de casa a su hora. No arreglemos lo que no está roto."]
ENS = [mk("Aunque Ortiz plantea un problema real, el argumento de Méndez está mucho mejor fundamentado, porque se apoya en datos oficiales, en una recomendación médica y en un ejemplo real, mientras que Ortiz se basa en anécdotas y en razonamientos débiles", "s", "afirmación"),
       ]
ENSAYO = ["¿A qué hora deberían empezar las clases en la secundaria? Los dos textos responden de forma opuesta: la doctora Méndez defiende retrasar la entrada a las 8:30 o más tarde, y el señor Ortiz prefiere mantenerla a las 7:30. " + ENS[0] + ".",
          "En primer lugar, Méndez respalda cada afirmación con fuentes reconocidas. " + mk("Cita a los CDC, según los cuales los adolescentes necesitan «entre 8.5 y 9.5 horas de sueño», y a la Academia Estadounidense de Pediatría, que en 2014 recomendó no empezar antes de las 8:30", "v", "evidencia") + ". Además, explica por qué importa: la falta de sueño se relaciona con un peor rendimiento escolar. " + mk("Son pruebas específicas que cualquier lector puede comprobar", "a", "evaluación") + ".",
          "En segundo lugar, Méndez demuestra que su propuesta se puede aplicar. " + mk("California aprobó en 2019 una ley que, desde 2022, impide que sus secundarias empiecen antes de las 8:30", "v", "evidencia") + ". " + mk("Este ejemplo responde por adelantado a quien piense que el cambio es imposible", "a", "evaluación") + ".",
          "Por el contrario, Ortiz no ofrece datos. " + mk("Su principal prueba es que su hijo «se levantaba a las seis todos los días y sacaba buenas notas»", "v", "evidencia") + ", pero " + mk("un solo caso no demuestra lo que conviene a todos los estudiantes", "a", "evaluación") + ". También afirma que, si se retrasa la entrada, los estudiantes «pronto querrán empezar a mediodía», " + mk("una pendiente resbaladiza sin ninguna prueba", "a", "evaluación") + ". Y defiende el horario porque «así ha sido siempre», " + mk("lo cual describe una costumbre, pero no da una razón", "a", "evaluación") + ".",
          mk("Es cierto que Ortiz señala un problema práctico: reorganizar las rutas de autobús puede costar dinero. Sin embargo, no da ninguna cifra, y el caso de California muestra que los distritos pueden adaptarse", "d", "concesión y refutación") + ". En conclusión, el texto de Méndez es más convincente porque presenta evidencia sólida y verificable y anticipa las objeciones, mientras que el de Ortiz depende de anécdotas y falacias. Su preocupación por los costos merece atención, pero no basta para rebatir los datos sobre la salud de los adolescentes."]

JS_83 = r"""<script>(function(){
var a=document.getElementById('autoev'); if(a){var f=function(){var t=0,n=0;a.querySelectorAll('fieldset').forEach(function(fs){var c=fs.querySelector('input:checked');if(c){t+=+c.value;n++;}});
 a.querySelector('.autoev-res').textContent=n<3?'Elija un nivel en cada rasgo para ver su puntuación.':'Su puntuación: '+t+' de 6. '+(t>=5?'¡Muy bien! Está cerca del máximo.':t>=3?'Va por buen camino: revise el rasgo con menos puntos.':'Vuelva a las secciones 3 y 4 y reescriba el ensayo.');};a.addEventListener('change',f);f();}
var l=document.getElementById('lista-pres'); if(l){var g=function(){l.querySelector('.pres-n').textContent='Criterios cumplidos: '+l.querySelectorAll('input:checked').length+' de 8.';};l.addEventListener('change',g);g();}
var cr=document.getElementById('re-crono'),cb=document.getElementById('re-crono-btn'); if(cr){var t=null,r=2700;function p(){var m=Math.floor(r/60),s=r%60;cr.textContent=m+':'+(s<10?'0':'')+s;}
 cb.addEventListener('click',function(){if(t){clearInterval(t);t=null;cb.textContent='Seguir';return;}cb.textContent='Pausa';t=setInterval(function(){r--;p();if(r<=0){clearInterval(t);t=null;cb.disabled=true;cr.textContent='Se acabó el tiempo.';}},1000);});p();}
})();</script>"""


def rasgo(n, tit, niveles):
    ops = "".join(f'<label><input type="radio" name="r{n}" value="{v}"> <strong>{v}</strong> · {d}</label><br>' for v, d in niveles)
    return f'<fieldset class="autoev-r"><legend>Rasgo {n} · {tit}</legend>{ops}</fieldset>'


def leccion():
    P = C.Practicas()
    s1 = f"""<p>Esta es la última lección del nivel. En ella reúne todo lo que ha practicado: leer con espíritu crítico (Temas 3 y 5), escribir un argumento con evidencia (Tema 7), investigar y citar (Lección 8.1) y manejar el tiempo del examen (Lección 8.2). Al final, la evaluación del nivel le dirá qué domina y qué conviene repasar antes del GED.</p>
<p>En la <strong>respuesta extendida</strong> lee dos textos con posturas opuestas sobre un mismo tema y escribe un ensayo en 45 minutos. La clave está en lo que se pide:</p>
{C.caja("ojo", "No se pide su opinión sobre el tema", "<p>Se pide que analice los argumentos de los dos autores y explique <strong>cuál está mejor apoyado</strong>, con evidencia de los textos. Puede estar de acuerdo con el autor peor argumentado; en el ensayo debe defender al que argumenta mejor.</p>")}
<p>El ensayo se puntúa con tres rasgos, de 0 a 2 puntos cada uno (6 en total):</p>
{C.tabla("Rúbrica de la respuesta extendida del GED: tres rasgos y lo que se pide para 2, 1 y 0 puntos", ["Rasgo", "2 puntos", "1 punto", "0 puntos"],
         [["1 · Creación de argumentos y uso de la evidencia", "Afirmación clara basada en los textos; evidencia específica y pertinente de ambos; evalúa la validez de los argumentos", "Afirmación presente pero general; evidencia escasa o poco explicada; evaluación superficial", "Sin afirmación, sin evidencia o sin relación con la consigna"],
          ["2 · Desarrollo de las ideas y estructura", "Ideas desarrolladas con lógica; introducción, párrafos de desarrollo y conclusión; transiciones; tono formal", "Desarrollo desigual; estructura reconocible pero con saltos", "Ideas sueltas o sin organización"],
          ["3 · Claridad y dominio de las convenciones", "Oraciones variadas y claras; pocos errores, que no dificultan la lectura", "Errores frecuentes que a veces dificultan la lectura", "Errores graves que impiden entender el texto"]])}
<p class="fuente">Rúbrica resumida y traducida a partir de la rúbrica oficial de GED Testing Service. Una extensión de 4 a 7 párrafos suele dar buenos resultados.</p>
{P("Consigna 1", "En la respuesta extendida, ¿qué debe defender?", ["Su opinión personal sobre el tema", "El texto que está mejor apoyado con evidencia", "El texto que más le gusta"], 1,
   {0: "No se pide su opinión.", 2: "El gusto no cuenta: cuenta el apoyo."}, "Se analiza cuál argumento está <strong>mejor apoyado</strong>.")}"""

    t1 = "".join(f'<p><span class="num-p" aria-hidden="true">{i}</span>{p}</p>' for i, p in enumerate(T1, 1))
    t2 = "".join(f'<p><span class="num-p" aria-hidden="true">{i}</span>{p}</p>' for i, p in enumerate(T2, 1))
    s2 = f"""<div class="texto-breve"><p><strong>Consigna</strong></p><p>Los textos siguientes presentan dos posturas sobre la hora de entrada en las escuelas secundarias.</p>
<p>En su respuesta, analice ambos textos para determinar cuál de las dos posturas está mejor fundamentada. Use evidencia pertinente y específica de los dos textos para apoyar su respuesta.</p><p>Escriba su respuesta en unos 45 minutos.</p></div>
<p class="fuente">Los dos autores y sus textos son inventados para esta lección. Los datos y las fuentes que cita el Texto 1 son reales (vea las fuentes al final de la lección).</p>
<div class="dos-versiones"><div class="articulo"><p><strong>Texto 1 · «La campana suena demasiado temprano»</strong></p><p><em>Dra. Laura Méndez, pediatra</em></p>{t1}</div>
<div class="articulo"><p><strong>Texto 2 · «Dejemos el horario como está»</strong></p><p><em>Ramón Ortiz, director de transporte escolar del distrito</em></p>{t2}</div></div>
<p>{LE.escuchar("Texto 1. La campana suena demasiado temprano. " + " ".join(T1), "Escuchar el Texto 1")} {LE.escuchar("Texto 2. Dejemos el horario como está. " + " ".join(T2), "Escuchar el Texto 2")}</p>
{P("Textos 1", "¿Qué tipo de evidencia usa sobre todo Ortiz?", ["Datos de organismos oficiales", "Su experiencia y la de su hijo", "Un estudio universitario"], 1,
   {0: "Eso lo hace Méndez.", 2: "No cita ningún estudio."}, "Anécdotas personales.")}"""

    s3 = f"""<p>Antes de escribir, haga una tabla en su hoja con lo que ofrece cada texto. Es la aplicación directa de la Lección 5.1: validez, relevancia y suficiencia.</p>
{C.tabla("Comparación de la evidencia y el razonamiento de los dos textos", ["Aspecto", "Texto 1 · Méndez", "Texto 2 · Ortiz"],
         [["Afirmación", "Las secundarias deberían empezar a las 8:30 o más tarde", "Hay que mantener la entrada a las 7:30"],
          ["Tipo de evidencia", "Datos de los CDC, recomendación de la Academia de Pediatría, ley de California", "Su experiencia y la de su hijo"],
          ["Razonamiento", "Válido: cada conclusión se apoya en datos", "Generalización (un caso), pendiente resbaladiza, apelación a la tradición"],
          ["Objeciones", "Anticipa que «no se puede»: responde con California", "Plantea un problema real (el costo de los autobuses), pero sin cifras"]])}
{C.caja("tip", "Sea justo con el texto más débil", "<p>Reconocer lo que tiene de razonable (el costo del transporte) y explicar por qué no basta demuestra que evalúa, no que repite. Los correctores lo valoran en el Rasgo 1.</p>")}
{P("Análisis 1", "«Si hoy retrasamos la entrada a las 8:30, mañana pedirán empezar a las diez, y pronto a mediodía». ¿Qué falacia es?", ["Generalización apresurada", "Pendiente resbaladiza", "Ataque a la persona"], 1,
   {0: "No parte de un caso.", 2: "No ataca a nadie."}, "Cadena de consecuencias <strong>sin prueba</strong>.")}"""

    s4 = f"""{C.tabla("Esquema de cinco párrafos para la respuesta extendida", ["Párrafo", "Qué va", "En el ejemplo"],
         [["1 · Introducción", "Presenta el tema y las dos posturas; afirmación: qué texto está mejor apoyado y por qué", "Méndez está mejor fundamentada: datos, fuentes, ejemplo real; Ortiz, anécdotas"],
          ["2 · Desarrollo", "Primera fortaleza del texto mejor apoyado, con cita y explicación", "CDC y Academia de Pediatría"],
          ["3 · Desarrollo", "Segunda fortaleza", "El ejemplo de California"],
          ["4 · Desarrollo", "Debilidades del otro texto, con cita", "Un solo caso, pendiente resbaladiza, «así ha sido siempre»"],
          ["5 · Concesión y conclusión", "Lo que tiene de razonable el texto débil y por qué no basta; cierre", "El costo de los autobuses, sin cifras"]])}
<p>Recuerde el reparto de la Lección 7.1: de 5 a 10 minutos para planificar, de 25 a 30 para escribir y de 5 a 10 para revisar.</p>
{P("Plan 1", "¿Dónde va la afirmación sobre qué texto está mejor apoyado?", ["En la introducción", "Solo en la conclusión", "En el párrafo 4"], 0,
   {1: "El lector debe saberla desde el principio.", 2: "Ahí van las debilidades del otro texto."}, "En la <strong>introducción</strong>.")}"""

    mod = "".join(f'<p><span class="num-p" aria-hidden="true">{i}</span>{p}</p>' for i, p in enumerate(ENSAYO, 1))
    plano = " ".join(re.sub("<[^>]+>", "", p) for p in ENSAYO)
    s5 = f"""<p>Pulse <strong>Marcar las partes</strong> para ver la afirmación, la evidencia, la evaluación de los argumentos y la concesión.</p>
<p>{LE.escuchar(plano, "Escuchar el ensayo")} <button type="button" class="btn-sec" id="btn-83" aria-pressed="false">Marcar las partes</button></p>
<div class="articulo lectura-sub" id="ens-83">{mod}</div>
<p class="leyenda-partes" id="ley-83"><span class="ley-s">Afirmación (continuo)</span><span class="ley-v">Evidencia de los textos (puntos)</span><span class="ley-a">Evaluación de un argumento (rayas)</span><span class="ley-d">Concesión y refutación (doble)</span></p>
<script>(function(){{var b=document.getElementById("btn-83"),t=document.getElementById("ens-83"),l=document.getElementById("ley-83");b.addEventListener("click",function(){{var on=t.classList.toggle("sub-on");l.classList.toggle("ver",on);b.setAttribute("aria-pressed",on?"true":"false");b.textContent=on?"Ocultar las marcas":"Marcar las partes";}});}})();</script>
<h3>Puntuación del ensayo modelo: 6 de 6</h3>
{C.tabla("Puntuación del ensayo modelo en cada rasgo y su justificación", ["Rasgo", "Puntos", "Por qué"],
         [["1 · Argumentos y evidencia", "2", "Afirmación clara desde el primer párrafo; cita los dos textos con datos y frases exactas; evalúa la validez (generalización, pendiente resbaladiza, tradición)."],
          ["2 · Desarrollo y estructura", "2", "Introducción, tres párrafos de desarrollo y concesión con conclusión; transiciones («En primer lugar», «Por el contrario», «Sin embargo», «En conclusión»); tono formal."],
          ["3 · Claridad y convenciones", "2", "Oraciones variadas, con subordinadas y punto y coma bien usado; sin errores que dificulten la lectura."]])}"""

    s6 = f"""<p>Ahora le toca a usted. Use la misma consigna y los mismos textos (sección 2) y escriba con sus propias palabras; no copie el ensayo modelo. Si quiere un reto mayor, defienda la misma conclusión con otras evidencias y otro orden.</p>
<p><strong>Cronómetro de 45 minutos:</strong> <span id="re-crono" role="timer" aria-live="off">45:00</span> <button type="button" class="btn-sec" id="re-crono-btn">Empezar</button></p>
{taller("4-8-3", "Mi respuesta extendida", "Párrafo 1: tema, dos posturas y mi afirmación… Párrafo 2: En primer lugar,… Párrafo 3: En segundo lugar,… Párrafo 4: Por el contrario,… Párrafo 5: Es cierto que…; sin embargo,… En conclusión,…", 15, 350,
        ["en primer lugar", "por el contrario", "es cierto que", "sin embargo", "en conclusión"],
        ["Mi afirmación dice qué texto está mejor apoyado y por qué.", "Cito evidencia de los dos textos.", "Evalúo la validez de los argumentos (nombro las falacias).", "Reconozco lo razonable del texto débil y explico por qué no basta.", "Reviso la ortografía y la puntuación al final."])}
<h3>Autoevaluación con la rúbrica</h3>
<p>Cuando termine, relea su ensayo y puntúelo con honestidad en cada rasgo.</p>
<div id="autoev" class="autoev">
{rasgo(1, "Argumentos y evidencia", [(2, "Afirmación clara; evidencia específica de los dos textos; evalúo la validez de los argumentos."), (1, "Hay afirmación, pero la evidencia es escasa o no la explico."), (0, "No hay afirmación o no uso los textos.")])}
{rasgo(2, "Desarrollo y estructura", [(2, "Introducción, desarrollo y conclusión; transiciones; tono formal."), (1, "La estructura se reconoce, pero hay saltos o ideas sin desarrollar."), (0, "Ideas sueltas, sin orden.")])}
{rasgo(3, "Claridad y convenciones", [(2, "Oraciones claras y variadas; pocos errores."), (1, "Errores frecuentes que a veces dificultan la lectura."), (0, "Los errores impiden entender el texto.")])}
<p class="autoev-res" role="status" aria-live="polite"></p></div>"""

    lista = ["Afirmación clara al principio, en una oración.", "Evidencia con su fuente para cada razón.", "Orden lógico: inicio, desarrollo y cierre, con transiciones.",
             "Registro adecuado al público y al propósito.", "Voz clara, a buen ritmo, con pausas; miro al público, no al papel.", "Explico los apoyos visuales (gráfica, imagen o datos) si los uso.",
             "Me ajusto al tiempo: unos 3 minutos.", "Puedo responder preguntas sobre mis fuentes y mi razonamiento."]
    s7 = f"""<p>El proyecto final integra el nivel: tome su mini investigación de la Lección 8.1 o su respuesta extendida y conviértala en una <strong>presentación oral de 3 minutos</strong>. Hablar en público es una destreza que el <em>college</em> y el trabajo le van a pedir, y explicar en voz alta también le ayuda a descubrir los huecos de su razonamiento.</p>
<ol class="pasos"><li><strong>Inicio (30 segundos):</strong> una pregunta o un dato que despierte interés, y su afirmación en una oración.</li>
<li><strong>Desarrollo (2 minutos):</strong> dos o tres razones, cada una con su evidencia y su fuente («según los CDC…»).</li>
<li><strong>Cierre (30 segundos):</strong> resuma y deje una idea final.</li>
<li><strong>Apoyos:</strong> una tarjeta con palabras clave, no el texto completo. Si usa una gráfica o una imagen, explíquela en voz alta.</li>
<li><strong>Registro:</strong> adapte el lenguaje al público: formal ante un jurado o en una entrevista; claro y cercano ante su familia.</li></ol>
<h3>Grábese y escúchese</h3>
<p>La grabación se queda en su equipo: no se envía a ningún sitio. Al pulsar «Grabar», el navegador le pedirá permiso para usar el micrófono.</p>
<div class="grabadora" data-nombre="mi-presentacion-n4"><p>La grabadora necesita JavaScript.</p></div>
<h3>Lista de cotejo de la presentación</h3>
<div id="lista-pres"><ul class="lista-estr">{"".join(f'<li><label><input type="checkbox"> {x}</label></li>' for x in lista)}</ul><p class="pres-n" role="status" aria-live="polite">Criterios cumplidos: 0 de 8.</p></div>
{C.caja("tip", "Si tiene con quién practicar", "<p>Presente ante alguien de su familia o de su grupo de estudio. Pídale que le haga una pregunta al final y que le diga qué criterio de la lista cumplió mejor y cuál puede mejorar.</p>")}"""

    s8 = f"""<p>La <strong>evaluación final del Nivel 4</strong> está en la página de práctica de esta lección: 32 preguntas, 4 de cada tema, sorteadas en cada intento entre las de los cuestionarios de todo el nivel. Al terminar verá su resultado por tema, las lecciones que conviene repasar y un resumen para imprimir o guardar en PDF. Puede repetirla; la meta es el 80&nbsp;%.</p>
<p><a class="btn" href="practica-8-3.html">Ir a la evaluación final del Nivel 4</a></p>
<h3>Próximos pasos hacia el examen</h3>
<ul><li>Repase las lecciones que le señale la evaluación final.</li>
<li>Haga el examen de prueba de la Lección 8.2 y, cuando se sienta listo, un examen de práctica completo.</li>
<li>Escriba al menos dos respuestas extendidas más con el cronómetro de 45 minutos.</li>
<li>Haga el examen de práctica oficial <em>GED Ready</em> y, cuando el resultado le indique que está listo, programe su examen en <a href="https://ged.com" target="_blank" rel="noopener">ged.com</a>.</li></ul>
{JS_83}"""

    secciones = [("s1", "Qué pide la respuesta extendida", s1), ("s2", "La consigna y los dos textos", s2), ("s3", "Analizar los textos", s3), ("s4", "Planificar en 10 minutos", s4),
                 ("s5", "Ensayo modelo puntuado", s5), ("s6", "Taller: su respuesta extendida en 45 minutos", s6), ("s7", "Proyecto final: preséntelo en voz alta", s7), ("s8", "Evaluación final y próximos pasos", s8)]
    tarea = [("Su respuesta extendida.", "Termínela y puntúela con la autoevaluación."),
             ("Su presentación.", "Grábela, escúchela y repítala hasta cumplir los ocho criterios de la lista."),
             ("La evaluación final.", "Hágala y repase las lecciones que le señale.")]
    quiz = [
        ("¿Cuánto tiempo hay para la respuesta extendida?", ["45 minutos", "20 minutos", "90 minutos"], 0, {1: "No.", 2: "No."}, "45 minutos."),
        ("¿Qué pide la consigna de la respuesta extendida?", ["Analizar cuál de los dos argumentos está mejor apoyado", "Dar su opinión sobre el tema", "Resumir los dos textos por separado"], 0, {1: "No se pide la opinión.", 2: "Resumir no es analizar."}, "El <strong>análisis</strong> del apoyo."),
        ("¿Cuántos rasgos tiene la rúbrica y cuántos puntos vale cada uno?", ["Tres rasgos, de 0 a 2 puntos", "Cinco rasgos, de 0 a 4 puntos", "Un rasgo, de 0 a 10 puntos"], 0, {1: "No.", 2: "No."}, "6 puntos en total."),
        ("¿Qué evalúa el Rasgo 1?", ["La creación de argumentos y el uso de la evidencia", "La ortografía y la puntuación", "La longitud del ensayo"], 0, {1: "Eso es el Rasgo 3.", 2: "No."}, "Afirmación, evidencia y validez."),
        ("Su hijo «se levantaba a las seis y sacaba buenas notas». ¿Qué falla en esa prueba?", ["Un solo caso no demuestra lo que conviene a todos", "Es un dato oficial con fuente", "Es una pendiente resbaladiza"], 0, {1: "No es oficial.", 2: "Es otra falacia."}, "Generalización apresurada."),
        ("«Así ha sido siempre». ¿Por qué no es una razón?", ["Describe una costumbre, pero no justifica mantenerla", "Porque es una cifra sin fuente", "Porque es una pregunta retórica"], 0, {1: "No es una cifra.", 2: "No es una pregunta."}, "Apelación a la <strong>tradición</strong>."),
        ("¿Qué tiene de razonable el texto de Ortiz?", ["El costo de reorganizar los autobuses", "La anécdota de su hijo", "Lo que pasará a mediodía"], 0, {1: "Es un solo caso.", 2: "Es una pendiente resbaladiza."}, "Un problema real, pero <strong>sin cifras</strong>."),
        ("¿Para qué sirve el ejemplo de California en el Texto 1?", ["Para mostrar que el cambio es posible", "Para hablar del clima", "Para atacar a Ortiz"], 0, {1: "No.", 2: "No."}, "Anticipa la objeción «no se puede»."),
        ("¿Cuánto tiempo conviene dedicar a planificar la respuesta extendida?", ["De 5 a 10 minutos", "Ninguno", "30 minutos"], 0, {1: "Planificar ahorra tiempo.", 2: "No quedaría tiempo para escribir."}, "Lección 7.1."),
        ("¿Qué va en el último párrafo del esquema?", ["La concesión y la conclusión", "La afirmación por primera vez", "Una nueva fuente"], 0, {1: "La afirmación va al principio.", 2: "No."}, "Lo razonable del texto débil y el cierre."),
        ("¿Cuánto debe durar la presentación del proyecto final?", ["Unos 3 minutos", "Unos 30 minutos", "Unos 30 segundos"], 0, {1: "No.", 2: "Eso es solo el inicio."}, "Inicio, desarrollo y cierre."),
        ("¿Qué apoyo conviene usar al presentar?", ["Una tarjeta con palabras clave", "El texto completo para leerlo", "Ningún apoyo"], 0, {1: "Leer todo aleja del público.", 2: "Un apoyo ayuda."}, "Palabras <strong>clave</strong>."),
    ]
    filas = [
        ("Respuesta extendida", "Analizo cuál argumento está mejor apoyado, con evidencia de los dos textos.", "Lo analizo, con poca evidencia.", "Doy mi opinión (<a href=\"#s1\">repase la sección 1</a>)."),
        ("Planificación y tiempo", "Planifico en 10 minutos y escribo en 45.", "Me falta tiempo para revisar.", "Escribo sin plan (<a href=\"#s4\">repase la sección 4</a>)."),
        ("Presentación oral", "Presento en 3 minutos con evidencia y fuentes.", "Presento, pero leo mucho.", "Me cuesta hablar en público (<a href=\"#s7\">repase la sección 7</a>)."),
    ]
    cierre = f"""<p>🎓 <strong>¡Terminó el Nivel 4!</strong> En este nivel aprendió a manejar la sintaxis compleja y las convenciones con precisión, a leer el lenguaje figurado y la retórica, a evaluar argumentos y documentos, a interpretar datos científicos, a escribir ensayos argumentativos y explicativos, a investigar con fuentes confiables y a presentar sus ideas en voz alta. Son exactamente las destrezas que mide el examen de Artes del lenguaje del GED.</p>
<p class="fuente">Fuentes de los datos del Texto 1: CDC, comunicado «<a href="{CDC}" target="_blank" rel="noopener">Most US middle and high schools start the school day too early</a>» (6 de agosto de 2015), que recoge la recomendación de la Academia Estadounidense de Pediatría (2014); ley SB 328 de California (firmada el 13 de octubre de 2019, vigente desde el 1 de julio de 2022). Rúbrica: GED Testing Service. Consultadas en noviembre de 2026.</p>"""
    glosario = [("Respuesta extendida", "Ensayo de 45 minutos que analiza cuál de dos argumentos está mejor apoyado."), ("Consigna", "La instrucción de la tarea de escritura (en inglés, <em>prompt</em>)."),
                ("Rasgo", "Cada aspecto que se puntúa en la rúbrica."), ("Concesión", "Reconocer lo que tiene de razonable el argumento contrario."),
                ("Apelación a la tradición", "Defender algo solo porque «siempre se ha hecho así».")]
    conexion = ("<p>Esta lección reúne todo el nivel: lectura crítica (Temas 3 y 5), escritura argumentativa (Tema 7), investigación (Lección 8.1) y estrategias del examen (Lección 8.2).</p>"
                "<p><strong>Lo que necesita:</strong> 45 minutos sin interrupciones para el taller y, para el proyecto final, un micrófono o la grabadora de su celular.</p>")
    estd = LE.estandares(["W.1", "W.2", "W.3"], base=["R.8.3"], fund=["SL.4"])
    return C.pagina_leccion(N, LE.titulo(N), "Todo el nivel en un ensayo, una presentación y una evaluación.", ["Respuesta extendida", "Proyecto final", "Evaluación del nivel"],
                            ["<strong>Analizar</strong> dos textos opuestos y decidir cuál está mejor apoyado.", "<strong>Escribir</strong> una respuesta extendida en 45 minutos con la rúbrica del GED.",
                             "<strong>Presentar</strong> en voz alta una investigación o un argumento.", "<strong>Medir</strong> lo aprendido en los ocho temas con la evaluación final."],
                            estd, conexion, secciones, tarea, quiz, filas, cierre, (None, 'Siguiente: <a href="/es/artes-del-lenguaje/">Artes del lenguaje · todos los niveles</a>'), glosario, P)


def banco():
    """Recoge las preguntas de los cuestionarios de todas las lecciones del Nivel 4."""
    cap, orig = [], LE._quiz_original

    def captura(items):
        cap.extend(items)
        return orig(items)
    salida = []
    for t in range(1, 9):
        for n in range(1, 7):
            try:
                m = sys.modules[__name__] if (t, n) == (8, 3) else importlib.import_module(f"build_leng4_{t}_{n}")
            except ModuleNotFoundError:
                continue
            LE.nivel(NIV)
            cap.clear()
            antes = C.quiz_html
            C.quiz_html = captura
            try:
                m.leccion()
            finally:
                C.quiz_html = antes
            for preg, ops, ok, pistas, sol in cap:
                if any(x in preg for x in MALO) or any(x in o for o in ops for x in ("modelo", "maceta", "pasaje")):
                    continue
                salida.append({"t": t, "l": f"{t}-{n}", "q": preg, "o": list(ops), "c": ok, "s": sol})
    LE.nivel(NIV)
    return salida


def practica():
    B = banco()
    temas = {str(k): v for k, v in LE.NIVELES[NIV][1].items()}
    titulos = {f"{t}-{n}": LE.titulo(f"{t}-{n}") for t in range(1, 9) for n in range(1, 7) if f"{t}-{n}" in LE.LECCIONES[NIV]}
    cont = """<div id="evf" class="evaluacion">
<p>Responda las 32 preguntas y pulse <strong>Corregir</strong> al final. Las preguntas cambian en cada intento.</p>
<p><label for="evf-nombre"><strong>Su nombre</strong> (aparecerá en el resumen):</label> <input type="text" id="evf-nombre" autocomplete="name" class="evf-nombre"></p>
<ol id="evf-lista" class="evf-lista"></ol>
<p><button type="button" class="btn" id="evf-corregir">✅ Corregir</button> <button type="button" class="btn-sec" id="evf-otra">🔄 Otra evaluación</button> <button type="button" class="btn-sec" id="evf-imp" hidden>🖨️ Imprimir o guardar en PDF</button></p>
<div id="evf-res" aria-live="polite"></div></div>"""
    js = (f"var EVB = {json.dumps(B, ensure_ascii=False)};\nvar EVT = {json.dumps(temas, ensure_ascii=False)};\nvar EVL = {json.dumps(titulos, ensure_ascii=False)};\n" + r"""
(function () {
  var lista = document.getElementById("evf-lista"), res = document.getElementById("evf-res"), sel = [], cor = false;
  function baraja(a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), x = a[i]; a[i] = a[j]; a[j] = x; } return a; }
  function limpio(s) { return s.replace(/[<>&"]/g, ""); }
  function nueva() {
    sel = []; cor = false;
    for (var t = 1; t <= 8; t++) { var p = baraja(EVB.filter(function (q) { return q.t === t; })).slice(0, 4); sel = sel.concat(p); }
    lista.innerHTML = "";
    sel.forEach(function (q, i) {
      var orden = baraja(q.o.map(function (o, k) { return k; }));
      q._elegida = null;
      var li = document.createElement("li"); li.className = "evf-p";
      li.innerHTML = '<p class="evf-tema">Tema ' + q.t + '</p><p class="evf-q" id="evf-q' + i + '">' + q.q + '</p><div class="opciones" role="radiogroup" aria-labelledby="evf-q' + i + '">' +
        orden.map(function (k) { return '<button type="button" class="opcion" role="radio" aria-checked="false" data-k="' + k + '">' + q.o[k] + '</button>'; }).join("") + '</div><div class="evf-fb"></div>';
      li.querySelectorAll(".opcion").forEach(function (b) {
        b.addEventListener("click", function () { if (cor) return; li.querySelectorAll(".opcion").forEach(function (x) { x.classList.remove("elegida"); x.setAttribute("aria-checked", "false"); });
          b.classList.add("elegida"); b.setAttribute("aria-checked", "true"); q._elegida = +b.getAttribute("data-k"); li.classList.remove("evf-falta"); });
      });
      lista.appendChild(li);
    });
    res.innerHTML = ""; document.getElementById("evf-imp").hidden = true; document.getElementById("evf-corregir").disabled = false;
  }
  function corregir() {
    var faltan = sel.filter(function (q) { return q._elegida === null; }).length;
    if (faltan && !cor) {
      lista.querySelectorAll(".evf-p").forEach(function (li, i) { li.classList.toggle("evf-falta", sel[i]._elegida === null); });
      res.innerHTML = '<p class="fb pista">Faltan ' + faltan + ' pregunta' + (faltan > 1 ? 's' : '') + ' por responder (marcadas en amarillo).</p>'; return;
    }
    cor = true; document.getElementById("evf-corregir").disabled = true;
    var porTema = {}, total = 0, malas = [];
    sel.forEach(function (q, i) {
      var li = lista.children[i], bien = q._elegida === q.c;
      porTema[q.t] = porTema[q.t] || [0, 0]; porTema[q.t][1]++; if (bien) { porTema[q.t][0]++; total++; } else malas.push(q);
      li.classList.add(bien ? "evf-bien" : "evf-mal");
      li.querySelectorAll(".opcion").forEach(function (b) { var k = +b.getAttribute("data-k"); if (k === q.c) b.classList.add("correcta"); else if (k === q._elegida) b.classList.add("incorrecta"); b.disabled = true; });
      li.querySelector(".evf-fb").innerHTML = (bien ? "✅ " : "❌ ") + q.s + (bien ? "" : ' <a href="leccion-' + q.l + '.html">Repase la Lección ' + q.l.replace("-", ".") + '</a>');
    });
    var pct = Math.round(total / sel.length * 100), filas = "";
    for (var t = 1; t <= 8; t++) { var p = porTema[t] || [0, 0], v = p[1] ? Math.round(p[0] / p[1] * 100) : 0;
      filas += '<tr><th scope="row">Tema ' + t + ' · ' + EVT[t] + '</th><td>' + p[0] + ' de ' + p[1] + '</td><td>' + (v >= 75 ? "✅ Lo domina" : "📚 Repasar") + '</td></tr>'; }
    var rep = {}; malas.forEach(function (q) { rep[q.l] = 1; });
    var links = Object.keys(rep).sort(function (a, b) { var x = a.split("-"), y = b.split("-"); return x[0] - y[0] || x[1] - y[1]; })
      .map(function (l) { return '<li><a href="leccion-' + l + '.html">Lección ' + l.replace("-", ".") + ' · ' + (EVL[l] || "") + '</a></li>'; }).join("");
    var nom = limpio(document.getElementById("evf-nombre").value.trim()) || "(sin nombre)";
    var hoy = new Date().toLocaleDateString("es-US", { year: "numeric", month: "long", day: "numeric" });
    res.innerHTML = '<div class="evf-resumen"><h3>📋 Resumen de mi evaluación final · Nivel 4</h3><p><strong>Estudiante:</strong> ' + nom + ' · <strong>Fecha:</strong> ' + hoy + '</p><p class="evf-total">' + total + ' de ' + sel.length + ' (' + pct + ' %)</p><p>' +
      (pct >= 80 ? "🎉 <strong>¡Domina el Nivel 4!</strong> Está listo para el examen GED de Artes del lenguaje." : "Va por buen camino. Repase los temas marcados y repita la evaluación: la meta es el 80 % (26 preguntas).") +
      '</p><table class="tabla-ej"><caption>Resultado por tema</caption><thead><tr><th scope="col">Tema</th><th scope="col">Aciertos</th><th scope="col">Estado</th></tr></thead><tbody>' + filas + '</tbody></table>' +
      (links ? '<p><strong>Lecciones para repasar:</strong></p><ul>' + links + '</ul>' : '') + '</div>';
    document.getElementById("evf-imp").hidden = false; res.scrollIntoView({ behavior: "smooth", block: "start" });
  }
  document.getElementById("evf-corregir").addEventListener("click", corregir);
  document.getElementById("evf-otra").addEventListener("click", function () { nueva(); window.scrollTo({ top: lista.getBoundingClientRect().top + window.scrollY - 90 }); });
  document.getElementById("evf-imp").addEventListener("click", function () { window.print(); });
  nueva();
})();
""")
    mods = [("evaluacion", "Evaluación final del Nivel 4", cont)]
    return C.pagina_practica(N, "Evaluación final del Nivel 4", f"32 preguntas · 4 de cada tema · sorteadas entre {len(B)} · meta: 80 %", mods, js)



if __name__ == "__main__":
    LE.construye(N, leccion, practica, horas="Unas 4 a 5 horas")
