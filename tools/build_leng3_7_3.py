# -*- coding: utf-8 -*-
"""LearnGED · Artes del lenguaje (español) · Nivel 3 · Lección 7.3 · Escribir en las materias: evidencia y tono objetivo.
Fuente: clases_leng3/clase_7-3.html (GEDparaHispanos) y gramatica/n3-l7-3.html, adaptadas al marco de LearnGED.
Fuentes citadas (traducciones del Archivo de fuentes de Estudios Sociales de LearnGED): Brown contra el Consejo de Educación (17 de mayo de 1954);
Orden Ejecutiva 8802 (25 de junio de 1941); carta de Sanford, Florida (27 de abril de 1917); datos de la BLS de 2024 (Lección 6.2).
Uso: python3 tools/build_leng3_7_3.py
"""
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_es as LE
from leng_es import C
from build_leng2_7_1 import taller
from build_leng3_6_1 import it

LE.nivel(3)
N = "7-3"
ARCH = "/es/estudios-sociales/fuentes/"
PAS = ["Llegamos entonces a la cuestión planteada: la segregación de los niños en las escuelas públicas únicamente por razón de la raza, aun cuando las instalaciones físicas y otros factores “tangibles” sean iguales, ¿priva a los niños del grupo minoritario de una igualdad de oportunidades educativas? Creemos que sí.",
       "Separarlos de otros de edad y aptitudes semejantes únicamente por su raza genera un sentimiento de inferioridad respecto de su posición en la comunidad, que puede afectar a su corazón y a su entendimiento de un modo que difícilmente se deshaga nunca.",
       "Concluimos que, en el campo de la educación pública, la doctrina de “separados pero iguales” no tiene cabida. Las instalaciones educativas separadas son intrínsecamente desiguales."]


def af(x): return f'<span class="a-af">{x}</span>'
def ev(x): return f'<span class="a-ev">{x}</span>'
def rz(x): return f'<span class="a-rz">{x}</span>'


MODELO = (af("En Brown contra el Consejo de Educación (1954), el Tribunal Supremo rechazó la doctrina de «separados pero iguales» porque concluyó que la segregación escolar perjudicaba a los niños aunque las escuelas fueran materialmente iguales.") + " "
          + ev("El tribunal planteó si la segregación priva a los niños de igualdad de oportunidades «aun cuando las instalaciones físicas y otros factores “tangibles” sean iguales», y respondió: «Creemos que sí» (pasaje 1).") + " "
          + ev("Según la decisión, separar a los niños por su raza «genera un sentimiento de inferioridad respecto de su posición en la comunidad» (pasaje 2).") + " "
          + rz("Este razonamiento cambió el centro del debate: ya no importaba solo si los edificios o los libros eran iguales, sino el efecto de la separación misma.") + " "
          + rz("Por esa razón, el tribunal pudo concluir que las escuelas separadas «son intrínsecamente desiguales» (pasaje 3), es decir, desiguales por su propia naturaleza."))
SUBJ = "Yo creo que la decisión de Brown fue increíble y que los jueces por fin hicieron lo correcto. ¡Obviamente la segregación era terrible y cualquiera se daba cuenta! Los jueces dijeron que separar a los niños estaba mal y punto. Fue el mejor día de la historia del país."


def leccion():
    P = C.Practicas()
    s1 = f"""<p>En los exámenes de Estudios Sociales y de Ciencias del GED hay preguntas de respuesta escrita: le dan una fuente y le piden una afirmación apoyada en ella. No basta con saber del tema: hay que mostrar <strong>en la fuente</strong> de dónde sale lo que dice, y decirlo con la voz neutral de un historiador o de un científico. Esta lección une todo el Tema 7: la tesis y las razones de la 7.1, la precisión de la 7.2 y, ahora, la evidencia citada y el tono.</p>
<p>En las materias, un argumento breve tiene tres piezas:</p>
{C.tabla("Las tres piezas de un argumento en las materias, con ejemplos de historia y de ciencias", ["Pieza", "Qué es", "En historia", "En ciencias"],
         [["Afirmación", "Lo que usted sostiene, sobre la materia.", "«La Orden 8802 fue el resultado de la presión de la marcha anunciada»", "«La luz es necesaria para que la planta se mantenga sana»"],
          ["Evidencia", "Lo que dice la fuente, citado o parafraseado.", "Las fechas del documento y lo que dice la orden.", "Los datos del experimento: altura, color de las hojas."],
          ["Razonamiento", "Por qué esa evidencia prueba la afirmación.", "Explica la relación entre la amenaza y la firma.", "Explica el dato con la fotosíntesis."]])}
{C.caja("tip", "La diferencia con la Lección 7.1", "<p>Allí podía buscar hechos donde quisiera. Aquí la evidencia sale de una <strong>fuente dada</strong>, y el lector tiene que poder encontrarla en ella.</p>")}"""

    pas = "".join(f'<p><span class="num-p" aria-hidden="true">{i}</span>{p}</p>' for i, p in enumerate(PAS, 1))
    s2 = f"""<p>En 1896, en <em>Plessy contra Ferguson</em>, el Tribunal Supremo había aceptado que se separara a las personas por su raza si las instalaciones eran «iguales». En 1954, el tribunal revisó esa doctrina en el caso <em>Brown contra el Consejo de Educación de Topeka</em>. Estos son tres pasajes de su decisión unánime, escrita por el presidente del tribunal, Earl Warren:</p>
<p>{LE.escuchar(" ".join(PAS).replace("“", "").replace("”", ""), "Escuchar los pasajes")}</p>
<div class="articulo"><p><strong>Brown contra el Consejo de Educación (17 de mayo de 1954) · Pasajes</strong></p>{pas}</div>
<p class="fuente">Traducción del Archivo de fuentes de Estudios Sociales de LearnGED. <a href="{ARCH}brown-v-board-1954.html">Leer la fuente completa con su contexto</a>.</p>
{C.caja("tip", "Comillas dentro de comillas", "<p>En esta lección, el texto de la fuente usa comillas inglesas (“ ”) para sus propias citas, porque cuando usted lo cite irá dentro de comillas latinas (« »). En español, el orden es « “ ‘ ’ ” ».</p>")}"""

    s3 = f"""<p>Lea el argumento modelo. Después pulse <strong>Mostrar las partes</strong>.</p>
<p>{LE.escuchar(re.sub("<[^>]+>", "", MODELO).replace("“", "").replace("”", ""), "Escuchar el modelo")} <button type="button" class="btn-sec" id="btn-73" aria-pressed="false">Mostrar las partes</button></p>
<div class="articulo lectura-arg" id="modelo-73"><p><strong>Argumento modelo · tono objetivo</strong></p><p>{MODELO}</p></div>
<p class="leyenda-partes" id="ley-73"><span style="background:#dbeafe">Afirmación</span><span style="background:#fef3c7">Evidencia citada</span><span style="background:#dcfce7">Razonamiento</span></p>
<script>(function(){{var b=document.getElementById("btn-73"),t=document.getElementById("modelo-73"),l=document.getElementById("ley-73");b.addEventListener("click",function(){{var on=t.classList.toggle("arg-on");l.classList.toggle("ver",on);b.setAttribute("aria-pressed",on?"true":"false");b.textContent=on?"Ocultar las partes":"Mostrar las partes";}});}})();</script>
<p>Ahora compárelo con esta versión del mismo tema:</p>
<div class="texto-breve"><p>{SUBJ}</p></div>
{P("Modelo 1", "¿Cuál es la afirmación del argumento modelo?", ["El Tribunal Supremo decidió el caso Brown el 17 de mayo de 1954, por unanimidad.", "El tribunal rechazó «separados pero iguales» porque la segregación perjudicaba a los niños.", "La segregación en las escuelas fue, sin duda, lo peor de toda la historia del país."], 1,
   {0: "Es un hecho, no una afirmación que se defiende.", 2: "Es una opinión emocional."}, "Es la primera oración.")}
{P("Modelo 2", "¿De qué pasaje sale la cita «genera un sentimiento de inferioridad»?", ["Del pasaje 1", "Del pasaje 3", "Del pasaje 2"], 2,
   {0: "El pasaje 1 plantea la pregunta.", 1: "El pasaje 3 da la conclusión."}, "El modelo lo indica entre paréntesis: <strong>(pasaje 2)</strong>.")}
{P("Modelo 3", "¿Por qué la segunda versión no tiene tono objetivo?", ["Usa «yo creo», exclamaciones y adjetivos emocionales en lugar de evidencia", "Habla de un tema de historia que todavía se discute en las escuelas", "Es más corta que el modelo y tiene menos datos sobre la fecha"], 0,
   {1: "El tema no es el problema.", 2: "El largo no es el problema."}, "Además, no cita la fuente: «estaba mal y punto» no es lo que dijo el tribunal.")}"""

    s4 = f"""<p>Hay dos maneras de usar la evidencia de una fuente:</p>
<ul><li><strong>Cita directa:</strong> copia las palabras exactas, entre comillas latinas (« »). Úsela cuando las palabras mismas son importantes: «son intrínsecamente desiguales».</li>
<li><strong>Paráfrasis:</strong> dice la idea con sus palabras, sin comillas, pero sigue diciendo de dónde sale: <em>Según el tribunal, la separación hacía sentir inferiores a los niños.</em></li></ul>
<h3>Cuatro reglas para citar bien</h3>
{C.tabla("Reglas para citar, con ejemplos correctos e incorrectos", ["Regla", "✔️ Así", "✖️ No así"],
         [["<strong>Presente la cita:</strong> diga quién lo dice.", "Según el tribunal, la segregación «genera un sentimiento de inferioridad».", "«Genera un sentimiento de inferioridad». (¿Quién lo dice?)"],
          ["<strong>Cite lo que necesita:</strong> la parte que prueba su afirmación.", "Las escuelas separadas «son intrínsecamente desiguales».", "Copiar el párrafo entero."],
          ["<strong>Respete las palabras exactas.</strong> Si quita algo, ponga […].", "«La segregación […] priva a los niños…»", "Cambiar palabras dentro de las comillas."],
          ["<strong>Puntúe como en español:</strong> el punto va después de cerrar las comillas.", "…«Creemos que sí».", "…«Creemos que sí.»"]])}
{C.caja("tip", "Repaso", "<p>La regla del punto después de las comillas la vio en la Lección 2.1.</p>")}
<h3>¿Qué evidencia sirve?</h3>
{P("Evidencia 1", "Afirmación: <em>El tribunal se fijó en el daño que la segregación causaba a los niños.</em> ¿Qué cita la apoya mejor?", ["«la doctrina de “separados pero iguales” no tiene cabida»", "«genera un sentimiento de inferioridad respecto de su posición en la comunidad»", "«Llegamos entonces a la cuestión planteada»"], 1,
   {0: "Es la conclusión legal, no el daño.", 2: "Solo introduce la pregunta."}, "Habla del <strong>efecto en los niños</strong>.")}
{P("Evidencia 2", "Afirmación: <em>Para el tribunal, no bastaba con que los edificios fueran iguales.</em> ¿Qué cita la apoya mejor?", ["«aun cuando las instalaciones físicas y otros factores “tangibles” sean iguales»", "«puede afectar a su corazón y a su entendimiento»", "«Concluimos que, en el campo de la educación pública»"], 0,
   {1: "Habla del daño, no de los edificios.", 2: "Solo introduce la conclusión."}, "Dice que, aunque lo material fuera igual, había privación de oportunidades.")}
<h3>¿Qué cita está bien hecha?</h3>
{P("Cita 1", "¿Qué cita está bien hecha?", ["Las escuelas separadas «son intrínsecamente desiguales.» Según el tribunal", "«Son intrínsecamente desiguales» y por eso cambió todo, dijo alguien.", "Según el tribunal, las escuelas separadas «son intrínsecamente desiguales»."], 2,
   {0: "El punto va después de las comillas y la fuente se presenta antes.", 1: "«Alguien» no es una fuente."}, "Presenta la fuente y el punto va después de las comillas.")}
{P("Cita 2", "¿Qué <strong>paráfrasis</strong> del pasaje 2 es correcta?", ["El tribunal dijo «que la separación hacía sentir inferiores a los niños».", "El tribunal explicó que la separación hacía sentir inferiores a los niños.", "La separación hacía sentir inferiores a los niños, y punto, como todos sabían."], 1,
   {0: "Si son sus palabras, van sin comillas.", 2: "No dice de dónde sale y no es objetiva."}, "La paráfrasis va <strong>sin comillas</strong> y dice de dónde sale la idea.")}
{C.caja("tip", "Si tiene con quién practicar", "<p>«Argumenten con evidencia». Uno escribe una afirmación sobre la fuente de Brown. El otro busca en los pasajes la cita que mejor la apoya y la lee en voz alta, presentándola con «Según…».</p>")}"""

    s5 = f"""<p>El <strong>tono objetivo</strong> es la voz de quien informa o argumenta con pruebas, no con emociones. No significa no tener postura: el argumento modelo defiende una afirmación, pero lo hace con evidencia y con palabras neutrales.</p>
{C.tabla("Cómo pasar de un tono subjetivo a uno objetivo", ["✖️ Subjetivo", "✔️ Objetivo", "Qué cambió"],
         [["Yo creo que la decisión fue increíble.", "La decisión rechazó, en la educación pública, una doctrina vigente desde 1896.", "Sin «yo creo»; un hecho en lugar de un adjetivo emocional."],
          ["¡Obviamente la segregación era terrible!", "El tribunal concluyó que la segregación perjudicaba a los niños.", "Sin exclamación, sin «obviamente»; se atribuye a la fuente."],
          ["Los jueces dijeron que estaba mal y punto.", "Los jueces sostuvieron que las escuelas separadas eran desiguales.", "Verbo preciso (<em>sostuvieron</em>) y la idea exacta."]], fila_th=False)}
<p><strong>Verbos útiles para presentar lo que dice una fuente:</strong> <em>afirma, sostiene, concluye, explica, señala, plantea, muestra, indica.</em></p>
{P("Tono 1", "«¡Qué vergüenza que hubiera escuelas separadas!» ¿Qué tono tiene?", ["Objetivo", "Subjetivo"], 1, {0: "Exclamación y emoción: no informa nada comprobable."}, "<strong>Subjetivo</strong>.")}
{P("Tono 2", "«Los datos del experimento indican que la luz influyó en el color de las hojas.» ¿Qué tono tiene?", ["Objetivo", "Subjetivo"], 0, {1: "Usa un verbo preciso y una relación comprobable."}, "<strong>Objetivo</strong>: verbo preciso (<em>indican</em>) y una relación que se puede comprobar.")}
{P("Tono 3", "«Obviamente, cualquiera sabe que las plantas necesitan luz.» ¿Qué tono tiene?", ["Objetivo", "Subjetivo"], 1, {0: "«Obviamente» y «cualquiera sabe» sustituyen a la evidencia."}, "<strong>Subjetivo</strong>.")}"""

    s6 = f"""<p>Revisar no es «pasarle el corrector». Cada herramienta encuentra un tipo distinto de problema:</p>
{C.tabla("Herramientas digitales de revisión y para qué sirve cada una", ["Herramienta", "Encuentra…", "Ojo con…"],
         [["Corrector ortográfico en español (las palabras subrayadas en rojo)", "Palabras mal escritas y algunas tildes.", "No detecta palabras bien escritas pero mal usadas: <em>haber / a ver, esta / está</em>. Compruebe que esté en español."],
          ["Escuchar el texto (el botón 🔊 del taller)", "Oraciones demasiado largas, palabras repetidas, ideas que no se entienden.", "Escuche con el texto delante y marque dónde se pierde. Recuerde que la voz lee exactamente lo que escribió."],
          ["Buscar (Ctrl + F o «Buscar en la página»)", "Palabras que repite demasiado: <em>muy, cosa, también</em>.", "Busque también sus comillas: ¿cada cita tiene su fuente?"],
          ["Comentarios de un compañero (en un foro o en un documento compartido)", "Lo que no se entiende desde fuera.", "Pídale que responda tres preguntas concretas (vea la tarea)."]])}
{P("Herramienta 1", "Usó la palabra «muy» ocho veces en un párrafo. ¿Qué herramienta lo encuentra más rápido?", ["El corrector ortográfico", "Buscar (Ctrl + F)", "Escuchar el texto"], 1,
   {0: "«Muy» está bien escrito: el corrector no lo marca.", 2: "Podría notarlo, pero buscar es más rápido y exacto."}, "<strong>Buscar</strong> «muy» le dice cuántas veces aparece.")}
{P("Herramienta 2", "Una oración suya ocupa cinco líneas y cuesta seguirla. ¿Qué herramienta lo muestra?", ["Escuchar el texto", "El corrector ortográfico", "Buscar (Ctrl + F)"], 0,
   {1: "Las palabras pueden estar bien escritas.", 2: "No hay una palabra que buscar."}, "Al <strong>escucharla</strong>, se queda sin aire: hay que dividirla.")}"""

    s7 = f"""<p>Elija una fuente y escriba un argumento breve (<strong>un párrafo de 5 a 8 oraciones</strong>) con una afirmación, al menos dos citas presentadas y un razonamiento:</p>
<ul><li><strong>Historia:</strong> los pasajes de Brown de la sección 2, o la <a href="{ARCH}orden-8802-1941.html">Orden Ejecutiva 8802 (1941)</a> del Archivo de fuentes.</li>
<li><strong>Ciencias:</strong> el texto «¿Por qué las plantas necesitan luz?» de la <a href="leccion-7-2.html#s2">Lección 7.2</a>.</li></ul>
<div class="texto-breve"><p><strong>Afirmación:</strong> En ______, ______ porque ______.</p>
<p><strong>Evidencia 1:</strong> Según ______, «______» (pasaje ___).</p>
<p><strong>Evidencia 2:</strong> Además, la fuente ______ que «______».</p>
<p><strong>Razonamiento:</strong> Esto muestra que ______. Por esa razón, ______.</p></div>
{taller("3-7-3", "Su argumento con evidencia (5 a 8 oraciones)", "En…, … porque… Según…, «…» (pasaje …). Además, la fuente señala que «…». Esto muestra que… Por esa razón, …", 5, 100,
        ["según", "de acuerdo con", "afirma", "sostiene", "concluye", "explica", "señala", "plantea", "muestra", "indica", "además", "esto muestra que", "por esa razón", "es decir"],
        ["Mi afirmación es precisa y se puede defender con la fuente.", "Tengo al menos dos citas presentadas con «Según…» u otro verbo.", "Las palabras entre comillas son exactas, y el punto va después de cerrarlas.", "Explico por qué la evidencia prueba la afirmación.", "No uso «yo creo», exclamaciones ni adjetivos emocionales.", "Pasé el corrector, escuché el texto y busqué las palabras que repito."])}
<h3>Rúbrica: así se evaluará su texto</h3>
{C.tabla("Rúbrica de la escritura en las materias: cuatro criterios en cuatro niveles", ["Criterio", "4 · Excelente", "3 · Bien", "2 · En camino", "1 · Inicial"],
         [["Afirmación disciplinar clara", "Precisa, sobre la materia y defendible con la fuente", "Clara pero general", "Vaga o solo resume la fuente", "No hay afirmación"],
          ["Evidencia relevante de la fuente", "Dos o más citas presentadas, exactas y pertinentes", "Dos citas; una poco pertinente o sin presentar", "Una cita, o citas sin fuente", "Sin evidencia de la fuente"],
          ["Tono objetivo", "Neutral en todo el texto, con verbos precisos", "Neutral con algún adjetivo emocional", "Mezcla de opinión personal y evidencia", "Tono personal y emocional"],
          ["Revisión con tecnología", "Usó corrector, escucha y comentarios; el texto final lo muestra", "Usó dos herramientas", "Usó solo el corrector", "No hay revisión visible"]])}
<p><strong>Total:</strong> 16 puntos.</p>"""

    secciones = [("s1", "Argumentar en historia y en ciencias", s1), ("s2", "La fuente: Brown contra el Consejo de Educación", s2), ("s3", "El argumento modelo", s3),
                 ("s4", "Citar la evidencia", s4), ("s5", "El tono objetivo", s5), ("s6", "Revisar con tecnología", s6), ("s7", "Taller: su argumento con evidencia", s7)]
    tarea = [("Su argumento.", "Termine su argumento del taller y entréguelo a su maestro o compártalo en el foro del curso."),
             ("Revisión de un compañero.", "Revise el de un compañero con un comentario que responda: 1) ¿Cuál es su afirmación? 2) ¿Qué cita la apoya mejor? 3) ¿Hay alguna palabra que no suene objetiva?"),
             ("Versión final.", "Corrija su texto con los comentarios que reciba y escriba la versión final, diciendo qué cambió.")]
    quiz = [
        ("¿Cuáles son las tres piezas de un argumento en las materias?", ["Afirmación, evidencia y razonamiento", "Título, resumen y opinión personal", "Pregunta, materiales y procedimiento"], 0, {1: "No.", 2: "Esas son partes de un procedimiento."}, "<strong>Afirmación, evidencia y razonamiento</strong>."),
        ("¿Qué doctrina rechazó el tribunal en Brown?", ["«Separados pero iguales»", "La separación de poderes", "El voto del Colegio Electoral"], 0, {1: "No tiene que ver.", 2: "No tiene que ver."}, "<strong>«Separados pero iguales»</strong>."),
        ("Según el pasaje 2, ¿qué genera separar a los niños por su raza?", ["Un sentimiento de inferioridad", "Escuelas con más recursos", "Una mejor educación para todos"], 0, {1: "No.", 2: "Es lo contrario."}, "Un <strong>sentimiento de inferioridad</strong>."),
        ("Afirmación: «El tribunal consideró que la igualdad de los edificios no bastaba». ¿Qué cita es la evidencia más relevante?", ["«aun cuando las instalaciones físicas y otros factores “tangibles” sean iguales»", "«Llegamos entonces a la cuestión planteada»", "«Concluimos que, en el campo de la educación pública»"], 0, {1: "Solo introduce.", 2: "Solo introduce la conclusión."}, "Habla de las instalaciones <strong>iguales</strong>."),
        ("¿Qué cita está bien puntuada?", ["El tribunal respondió: «Creemos que sí».", "El tribunal respondió: «Creemos que sí.»", "El tribunal respondió: Creemos que sí»."], 0, {1: "El punto va después.", 2: "Faltan las comillas de apertura."}, "El punto va <strong>después</strong> de cerrar las comillas."),
        ("¿En qué se diferencia una paráfrasis de una cita directa?", ["La paráfrasis usa sus propias palabras y va sin comillas", "La paráfrasis copia las palabras exactas entre comillas", "La paráfrasis no necesita decir de qué fuente sale"], 0, {1: "Eso es la cita directa.", 2: "Siempre se dice la fuente."}, "Sus palabras, <strong>sin comillas</strong>, y con la fuente."),
        ("Si quita palabras en medio de una cita, ¿qué pone?", ["[…]", "(¿?)", "***"], 0, {1: "No.", 2: "No."}, "<strong>[…]</strong>"),
        ("¿Qué oración tiene tono <strong>objetivo</strong>?", ["La decisión rechazó, en la educación pública, una doctrina vigente desde 1896.", "¡La decisión fue lo mejor que le pasó al país en su historia!", "Yo creo que los jueces de ese tribunal fueron muy valientes."], 0, {1: "Exclamación y exageración.", 2: "«Yo creo»."}, "Da un <strong>hecho</strong> comprobable."),
        ("¿Qué palabra es una señal de tono subjetivo?", ["Obviamente", "Sostiene", "Indica"], 0, {1: "Es un verbo para citar.", 2: "Es un verbo para citar."}, "<strong>Obviamente</strong>."),
        ("¿Qué verbo presenta mejor lo que dice una fuente?", ["Sostiene", "Opina por ahí", "Se le ocurre"], 0, {1: "Es vago.", 2: "Es informal."}, "<strong>Sostiene</strong>."),
        ("¿Qué problema NO encuentra el corrector ortográfico?", ["Usar «haber» donde va «a ver»", "Escribir «desicion» sin tilde y con s", "Escribir «tribunal» con dos l"], 0, {1: "Esa sí la subraya.", 2: "Esa sí la subraya."}, "Las palabras bien escritas pero <strong>mal usadas</strong>."),
        ("¿Para qué sirve el razonamiento en un argumento?", ["Para explicar por qué la evidencia prueba la afirmación", "Para copiar otra cita de la misma fuente", "Para dar la opinión personal del autor"], 0, {1: "Eso es más evidencia.", 2: "No."}, "Une la <strong>evidencia</strong> con la <strong>afirmación</strong>."),
    ]
    filas = [
        ("Evidencia", "Elijo la cita que prueba exactamente mi afirmación.", "Elijo citas ciertas, pero no siempre las más pertinentes.", "No sé qué citar (<a href=\"#s4\">repase la sección 4</a>)."),
        ("Citar bien", "Presento la cita, respeto las palabras y pongo el punto después.", "Se me olvida a veces presentar la fuente.", "Copio sin comillas o cambio palabras (<a href=\"#s4\">repase la sección 4</a>)."),
        ("Tono objetivo", "Escribo sin «yo creo» ni exclamaciones, con verbos precisos.", "Se me escapa algún adjetivo emocional.", "Mi texto suena a opinión personal (<a href=\"#s5\">repase la sección 5</a>)."),
        ("Revisión", "Reviso con corrector, escucha, búsqueda y comentarios.", "Uso una o dos herramientas.", "No reviso (<a href=\"#s6\">repase la sección 6</a>)."),
    ]
    cierre = "<p>Ya escribe en las materias con evidencia citada y tono objetivo. Con esto termina el Tema 7. En el Tema 8 hará un <strong>proyecto de investigación corto</strong>: buscar fuentes, tomar notas y parafrasear.</p>"
    glosario = [("Afirmación", "Lo que se sostiene sobre la materia y se defiende con la fuente."), ("Cita directa", "Las palabras exactas de la fuente, entre comillas."),
                ("Paráfrasis", "La idea de la fuente dicha con otras palabras, sin comillas y con la fuente."), ("Razonamiento", "La explicación de por qué la evidencia prueba la afirmación."),
                ("Tono objetivo", "Voz neutral que argumenta con pruebas y no con emociones."), ("Doctrina", "Principio que un tribunal aplica en muchos casos.")]
    conexion = ("<p>En la 5.3 de este nivel leyó fuentes primarias del Archivo de fuentes, y en la 7.1 y la 7.2 escribió argumentos y explicaciones. Hoy junta todo: un argumento sobre una fuente, con citas y tono objetivo.</p>"
                "<p><strong>Lo que necesita:</strong> su cuaderno y, para el taller, unos 40 minutos.</p>")
    estd = LE.estandares(["W.1", "W.2", "W.3"], base=["R.8.2", "L.2.4"])
    return C.pagina_leccion(N, LE.titulo(N), "La fuente habla; usted la cita.", ["Escritura", "Evidencia", "Estudios Sociales"],
                            ["<strong>Construir</strong> un argumento con afirmación, evidencia y razonamiento.", "<strong>Elegir</strong> la evidencia que prueba la afirmación.",
                             "<strong>Citar</strong> y parafrasear bien una fuente.", "<strong>Escribir</strong> con tono objetivo y revisar con herramientas digitales."],
                            estd, conexion, secciones, tarea, quiz, filas, cierre, ("8-1", LE.titulo("8-1")), glosario, P)


F = {"brown": "<strong>Brown contra el Consejo de Educación (1954).</strong> «Separarlos de otros de edad y aptitudes semejantes únicamente por su raza genera un sentimiento de inferioridad respecto de su posición en la comunidad […]. Concluimos que, en el campo de la educación pública, la doctrina de “separados pero iguales” no tiene cabida».",
     "orden": "<strong>Orden Ejecutiva 8802 (25 de junio de 1941).</strong> «CONSIDERANDO que hay pruebas de que se ha impedido el acceso al empleo, en industrias dedicadas a la producción de defensa, a trabajadores disponibles y necesarios, únicamente por consideraciones de raza, credo, color u origen nacional […] reafirmo la política de los Estados Unidos de que no habrá discriminación en el empleo de trabajadores en las industrias de defensa ni en el gobierno […]. Se establece […] un Comité de Prácticas Justas de Empleo».",
     "planta": "<strong>«¿Por qué las plantas necesitan luz?» (Lección 7.2).</strong> «La clorofila absorbe sobre todo la luz roja y la azul y refleja la verde. […] En la oscuridad, […] su tallo se alarga muy deprisa y queda delgado y débil, y sus hojas salen pálidas o amarillentas porque sin luz no fabrica clorofila».",
     "carta": "<strong>Carta de Sanford, Florida (1917).</strong> «Aquí hay algunas familias que están pensando en mudarse, y desean saber qué esperar antes de salir. Sírvase informar sobre el trato, el trabajo, el alquiler y las escuelas».",
     "bls": "<strong>Oficina de Estadísticas Laborales (2024).</strong> Ingreso semanal mediano: sin diploma, 738 dólares; con diploma de secundaria o GED, 930 dólares. Tasa de desempleo: sin diploma, 6.2&nbsp;%; con diploma, 4.2&nbsp;%."}
EV = [("brown", "El tribunal tuvo en cuenta el efecto de la segregación en los niños.", "«genera un sentimiento de inferioridad respecto de su posición en la comunidad»", "«en el campo de la educación pública, la doctrina de “separados pero iguales”»", "«Concluimos que, en el campo de la educación pública»", "Es la única cita que habla de un efecto en los niños."),
      ("brown", "La decisión de Brown se limitó al campo de la educación.", "«en el campo de la educación pública, la doctrina […] no tiene cabida»", "«Separarlos de otros de edad y aptitudes semejantes únicamente por su raza»", "«genera un sentimiento de inferioridad respecto de su posición»", "La cita dice expresamente en qué campo se aplica la conclusión."),
      ("orden", "La Orden 8802 reconoce que había discriminación en las fábricas de defensa.", "«hay pruebas de que se ha impedido el acceso al empleo, en industrias dedicadas a la producción de defensa»", "«Se establece […] un Comité de Prácticas Justas de Empleo»", "«reafirmo la política de los Estados Unidos de que no habrá discriminación en el empleo»", "El considerando admite que había «pruebas» de esa discriminación."),
      ("orden", "La orden creó un organismo para vigilar que se cumpliera.", "«Se establece […] un Comité de Prácticas Justas de Empleo»", "«a trabajadores disponibles y necesarios, únicamente por consideraciones de raza»", "«por consideraciones de raza, credo, color u origen nacional»", "Crear un comité es crear un organismo."),
      ("planta", "El color de las hojas indica si la planta recibe suficiente luz.", "«sus hojas salen pálidas o amarillentas porque sin luz no fabrica clorofila»", "«En la oscuridad, […] su tallo se alarga muy deprisa y queda delgado»", "«La clorofila absorbe sobre todo la luz roja y la azul y refleja la verde»", "Relaciona directamente la falta de luz con el color de las hojas."),
      ("planta", "Una planta más alta no siempre es una planta más fuerte.", "«su tallo se alarga muy deprisa y queda delgado y débil»", "«La clorofila absorbe sobre todo la luz roja y la azul y refleja la verde»", "«porque sin luz no fabrica clorofila»", "Más largo, pero «delgado y débil»."),
      ("carta", "Las familias del sur querían informarse antes de migrar.", "«desean saber qué esperar antes de salir»", "«Aquí hay algunas familias que están pensando en mudarse»", "«Sírvase informar sobre el trato, el trabajo, el alquiler»", "Dice exactamente lo que querían: saber antes de salir."),
      ("bls", "Tener el diploma se asocia con menos desempleo.", "la tasa de desempleo: 6.2&nbsp;% sin diploma y 4.2&nbsp;% con diploma", "el ingreso semanal mediano: 738 dólares sin diploma y 930 con diploma", "que los datos son promedios del año 2024, de la BLS", "La afirmación habla de desempleo: la evidencia tiene que ser la del desempleo.")]
TO = [("¡La decisión de Brown fue increíble!", "La decisión de Brown rechazó una doctrina vigente desde 1896.", "La decisión de Brown fue una maravilla para todo el país, sin duda.", "Yo pienso que la decisión de Brown fue muy buena y muy justa."),
      ("Obviamente, Roosevelt tuvo que ceder.", "Roosevelt firmó la orden siete días después de reunirse con Randolph.", "Roosevelt, como era de esperar, no tuvo ninguna otra opción que firmar.", "Todo el mundo sabe que Roosevelt cedió a la presión de la marcha."),
      ("La planta C se veía horrible.", "La planta C tenía el tallo delgado y las hojas amarillentas.", "La planta C era, por mucho, la más fea de las tres macetas.", "La pobre planta C daba muchísima pena al verla tan flaca."),
      ("Es una vergüenza que haya gente sin diploma.", "En 2024, el desempleo sin diploma fue de 6.2&nbsp;%, según la BLS.", "Es tristísimo que tanta gente en este país no tenga su diploma.", "Yo creo que todos deberían tener ya su diploma, sin excusas."),
      ("El experimento salió súper bien.", "El experimento mostró diferencias claras de altura y de color.", "El experimento salió perfecto, tal como era de esperar.", "Me encantó muchísimo cómo salió el experimento al final."),
      ("Las cartas de 1917 son lo más emocionante que he leído.", "Las cartas de 1917 muestran qué preguntaban las familias antes de migrar.", "Las cartas de 1917 son preciosas, muy tristes y muy bonitas.", "Cualquiera se emociona muchísimo al leer las cartas de 1917."),
      ("Los jueces dijeron que la segregación estaba mal y punto.", "Los jueces sostuvieron que las escuelas separadas eran desiguales.", "Los jueces, por fin, dijeron lo que todos pensaban desde hace años.", "Los jueces se dieron cuenta de lo obvio, por fin, después de tanto."),
      ("Sin duda, la fotosíntesis es lo más importante del mundo.", "La fotosíntesis permite a la planta fabricar su alimento con la luz.", "La fotosíntesis es algo genial y maravilloso que tienen las plantas.", "La fotosíntesis es, de lejos, el mejor proceso de toda la naturaleza.")]
CI = [("Según el tribunal, la segregación «genera un sentimiento de inferioridad».", "La segregación «genera un sentimiento de inferioridad.» Según el tribunal", "«Genera un sentimiento de inferioridad», dijo alguien una vez.", "Presenta la fuente y pone el punto después de las comillas."),
      ("La Orden 8802 afirma que «no habrá discriminación en el empleo de trabajadores en las industrias de defensa».", "La Orden 8802 afirma que «no va a haber nada de discriminación en ninguna de las fábricas del país».", "La Orden 8802 afirma que no habrá discriminación en el empleo de trabajadores en las industrias de defensa.»", "Las palabras entre comillas son exactas, y las comillas se abren y se cierran."),
      ("El texto explica que, sin luz, la planta «no fabrica clorofila».", "El texto explica que, sin luz, la planta «no puede fabricar nada de clorofila».", "El texto explica que, sin luz, la planta no fabrica «clorofila.»", "La cita es exacta y el punto va fuera de las comillas."),
      ("La familia de Sanford pedía información sobre «el trato, el trabajo, el alquiler y las escuelas».", "La familia de Sanford pedía información sobre «el trato, el trabajo, el alquiler y las escuelas.»", "La familia de Sanford pedía información sobre \"el trato, el trabajo, el alquiler y las escuelas\".", "En español se usan las comillas latinas « » y el punto va después."),
      ("El tribunal concluyó que la doctrina «no tiene cabida» en la educación pública.", "El tribunal concluyó que la doctrina «no cabe para nada» en la educación pública.", "«No tiene cabida» en la educación pública, concluyó.", "Cita solo las palabras exactas y presenta quién lo dice."),
      ("Según la orden, se había impedido el empleo «únicamente por consideraciones de raza, credo, color u origen nacional».", "Se había impedido el empleo, como se sabe, «únicamente por consideraciones de raza, credo, color u origen nacional».", "Según la orden, se había impedido el empleo únicamente por consideraciones de raza, credo, color u origen nacional.»", "La primera presenta la fuente; la segunda no dice quién lo dice; la tercera solo cierra las comillas."),
      ("El tribunal planteó si la segregación «[…] priva a los niños del grupo minoritario de una igualdad de oportunidades educativas».", "El tribunal planteó si la segregación «priva a los niños de las oportunidades que merecen».", "El tribunal planteó si la segregación «priva a los niños del grupo minoritario de una igualdad de oportunidades educativas.»", "Marca con […] lo que se quitó, respeta las palabras y pone el punto fuera."),
      ("Con diploma, el ingreso semanal mediano era de 930 dólares, según la Oficina de Estadísticas Laborales.", "Con diploma, el ingreso semanal mediano era «de unos mil dólares», según la Oficina de Estadísticas Laborales.", "Con diploma, el ingreso era de 930 dólares, según dicen por ahí.", "Una paráfrasis de un dato no lleva comillas, pero sí la fuente exacta.")]


def tb(x):
    return f'<div class="texto-breve"><p>{x}</p></div>'


def practica():
    m1 = [it(tb(F[f]) + f'<p class="rel"><strong>Afirmación:</strong> {a}</p><p><strong>¿Qué evidencia la apoya mejor?</strong></p>', [c, d1, d2], n,
             "Esa parte está en la fuente, pero ¿prueba esta afirmación? Busque la que habla exactamente de lo mismo.") for f, a, c, d1, d2, n in EV]
    m2 = [it(tb(f"<strong>Versión subjetiva:</strong> «{s}»") + "<p><strong>¿Qué versión tiene tono objetivo?</strong></p>", [o, d1, d2],
             "Da un hecho comprobable o atribuye la idea a la fuente, sin emociones ni «yo creo».",
             "Busque la versión sin «yo creo», sin exclamaciones y sin adjetivos emocionales: la que da un hecho que se puede comprobar.") for s, o, d1, d2 in TO]
    m3 = [it("<p><strong>¿Qué cita está bien hecha?</strong></p>", [a, b, c], n,
             "Revise: ¿dice quién lo dice? ¿Son las palabras exactas? ¿Están las comillas « » completas y el punto después de cerrarlas?") for a, b, c, n in CI]
    mods = [("evidencia", "La evidencia relevante", C.om("m1", "Lea la fuente y la afirmación. Elija la evidencia que la prueba.") + f'<p class="fuente">Fuentes del <a href="{ARCH}">Archivo de fuentes</a> y de las Lecciones 6.2 y 7.2.</p>'),
            ("tono", "El tono objetivo", C.om("m2", "Elija la versión con tono objetivo.")),
            ("cita", "La cita bien hecha", C.om("m3", "Elija la cita presentada, exacta y bien puntuada."))]
    js = C.js_datos("M1", m1) + C.js_datos("M2", m2) + C.js_datos("M3", m3) + 'creaBanco("m1", M1);\ncreaBanco("m2", M2);\ncreaBanco("m3", M3);\n'
    return C.pagina_practica(N, LE.titulo(N), "Tres actividades · los ejercicios cambian cada vez · dos intentos en cada uno", mods, js)


if __name__ == "__main__":
    LE.construye(N, leccion, practica, horas="Unas 3 a 4 horas")
