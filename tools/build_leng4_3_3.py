# -*- coding: utf-8 -*-
"""LearnGED · Artes del lenguaje (español) · Nivel 4 · Lección 3.3 · Resumen objetivo e incertidumbre del texto.
Fuente: clases_leng4/clase_3-3.html (GEDparaHispanos) y gramatica/n4-l3-3.html, adaptadas al marco de LearnGED.
Datos del texto modelo: Faith y Surovell (2009), PNAS, «Synchronous extinction of North America's Pleistocene mammals» (35 géneros);
Grayson y Meltzer (14 sitios seguros de caza, de mamut y mastodonte); NOVA/PBS, «End of the Big Beasts» (Dryas Reciente, hace unos 12 900 años).
Consultados en noviembre de 2026. Los textos A–D de la práctica son de ejemplo.
Uso: python3 tools/build_leng4_3_3.py
"""
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_es as LE
from leng_es import C
from build_leng2_7_1 import taller
from build_leng3_6_1 import it

LE.nivel(4)
N = "3-3"


def S(x): return f'<span class="sb sb-s" data-t="seguro">{x}</span>'
def AB(x): return f'<span class="sb sb-a" data-t="abierto">{x}</span>'


TEXTO = ["Hace unos 13&nbsp;000 años, al final de la última edad de hielo, " + S("América del Norte perdió a muchos de sus animales más grandes") + ": mamuts, mastodontes, perezosos gigantes, caballos, camellos y lobos de gran tamaño, entre otros. " + S("Los científicos han identificado unos 35 géneros que desaparecieron") + ". " + S("Sobre eso hay acuerdo") + ". " + AB("Sobre la causa, no") + ".",
         AB("Una hipótesis") + " culpa a los primeros cazadores humanos, que llegaron al continente por esas mismas fechas: animales que nunca habían visto a un ser humano " + AB("habrían sido") + " presas fáciles. " + AB("Sin embargo") + ", son pocos los sitios arqueológicos con pruebas claras de caza, y casi todos son de mamuts y mastodontes.",
         AB("Otra hipótesis") + " apunta al clima. " + S("Al final de la edad de hielo hubo cambios bruscos") + ", entre ellos un regreso repentino del frío hace unos 12&nbsp;900 años, que " + AB("pudo") + " transformar la vegetación de la que dependían esos animales. " + AB("Los críticos señalan, sin embargo") + ", que esas mismas especies ya habían sobrevivido a otros cambios climáticos.",
         "También " + AB("se han propuesto") + " una enfermedad traída por los recién llegados y el impacto de un cometa, aunque estas ideas tienen todavía menos pruebas. Muchos investigadores piensan hoy que " + AB("pudo ser una combinación de factores") + ". " + S("Lo cierto es que, por ahora, nadie ha encontrado una prueba decisiva") + ", y " + AB("es posible") + " que la pregunta tarde años —o décadas— en resolverse."]
FUENTE = ("Texto escrito para esta lección con datos de: J. T. Faith y T. A. Surovell, «Synchronous extinction of North America's Pleistocene mammals», <em>PNAS</em>, 2009 (35 géneros); "
          "D. Grayson y D. Meltzer, Universidad de Washington y Southern Methodist University (14 sitios con pruebas seguras de caza, de mamut y mastodonte); "
          "P. Tyson, «End of the Big Beasts», NOVA, PBS (el frío repentino de hace unos 12&nbsp;900 años). Consultados en noviembre de 2026.")

A = "Un estudio de la universidad local siguió durante un año a 200 adultos que empezaron a caminar media hora al día. Al final, la mayoría dormía mejor y decía sentirse con más energía. Los autores advierten, sin embargo, que no hubo un grupo de comparación, así que no pueden asegurar que el cambio se deba solo a caminar."
B = "La ciudad instaló cámaras en diez cruces peligrosos. Un año después, los accidentes en esos cruces bajaron un 30&nbsp;%. El ayuntamiento atribuye la mejora a las cámaras, pero ese mismo año también se repintaron los pasos de cebra y se redujo el límite de velocidad."
Ct = "Los arqueólogos encontraron en la cueva restos de fogatas y huesos de animales con marcas de corte. Están seguros de que allí vivieron personas. No saben si vivían todo el año o solo en invierno: algunos creen que las marcas en las paredes indican estaciones, pero otros dudan de esa interpretación."
D = "El programa de tutorías del centro comunitario empezó en enero con 30 estudiantes adultos. En junio, 22 seguían asistiendo y 15 habían aprobado al menos una prueba del GED. La coordinadora cree que las tutorías ayudaron, aunque reconoce que muchos estudiantes también estudiaban por su cuenta."


def leccion():
    P = C.Practicas()
    s1 = f"""<p>No todos los textos dan respuestas. Los textos científicos, históricos o periodísticos serios a menudo dicen: «esto se sabe; esto otro, no». Un lector crítico respeta esa diferencia y no convierte una posibilidad en un hecho ni una duda en una certeza. En el GED, varias preguntas ponen a prueba precisamente eso: qué afirma el texto, qué sugiere y qué deja sin resolver.</p>
<p>En el Nivel 3 aprendió que un resumen objetivo recoge las ideas principales sin opiniones del lector. En el Nivel 4 se añaden dos exigencias:</p>
{C.tabla("Condiciones de un resumen objetivo", ["Condición", "Qué significa"],
         [["Sin opinión", "No dice si el texto le gustó ni si está de acuerdo."], ["Sin añadidos", "No incluye datos o ideas que no estén en el texto."],
          ["Proporcional (Nivel 4)", "Da a cada idea el espacio que le da el autor: no infla un detalle ni reduce lo central."],
          ["Fiel a la certeza (Nivel 4)", "Lo que el autor presenta como seguro, sigue siendo seguro; lo que presenta como posible, sigue siendo posible."]])}
{P("Resumen 1", "El texto dice: «Es posible que el edificio fuera un templo». ¿Qué resumen es fiel a la certeza?", ["El edificio era un templo", "El edificio pudo ser un templo", "No se sabe nada del edificio"], 1,
   {0: "Convierte la posibilidad en hecho.", 2: "Exagera la duda: algo sí se propone."}, "«Pudo ser» conserva la <strong>posibilidad</strong>.")}"""

    mod = "".join(f'<p><span class="num-p" aria-hidden="true">{i}</span>{p}</p>' for i, p in enumerate(TEXTO, 1))
    plano = "¿Qué acabó con los gigantes de América? " + " ".join(re.sub("<[^>]+>", "", p).replace("&nbsp;", " ") for p in TEXTO)
    s2 = f"""<p>Lea el texto. Haga dos columnas en su cuaderno: «Lo que se sabe» y «Lo que no se sabe». Después pulse <strong>Mostrar lo seguro y lo abierto</strong> para comparar.</p>
<p>{LE.escuchar(plano, "Escuchar el texto")} <button type="button" class="btn-sec" id="btn-33" aria-pressed="false">Mostrar lo seguro y lo abierto</button></p>
<div class="articulo lectura-sub" id="texto-33"><p><strong>¿Qué acabó con los gigantes de América?</strong></p>{mod}</div>
<p class="leyenda-partes" id="ley-33"><span class="ley-s">Lo que el texto da por seguro (continuo)</span><span class="ley-a">Lo que el texto deja abierto (rayas)</span></p>
<p class="fuente">{FUENTE}</p>
<script>(function(){{var b=document.getElementById("btn-33"),t=document.getElementById("texto-33"),l=document.getElementById("ley-33");b.addEventListener("click",function(){{var on=t.classList.toggle("sub-on");l.classList.toggle("ver",on);b.setAttribute("aria-pressed",on?"true":"false");b.textContent=on?"Ocultar las marcas":"Mostrar lo seguro y lo abierto";}});}})();</script>
{P("Texto 1", "Según el texto, ¿sobre qué hay acuerdo entre los científicos?", ["Sobre la causa de la extinción de los animales", "Sobre que muchos animales grandes desaparecieron", "Sobre que fue una combinación de factores"], 1,
   {0: "El texto dice: «Sobre la causa, no».", 2: "«Muchos investigadores piensan»: es una opinión, no un acuerdo."}, "Hay acuerdo en la <strong>extinción</strong>, no en su causa.")}"""

    s3 = f"""<p>Los autores señalan su grado de certeza con palabras concretas. Aprenda a verlas:</p>
{C.tabla("Marcas de certeza y de incertidumbre en un texto", ["El autor está seguro", "El autor deja el asunto abierto"],
         [["<em>se sabe, está comprobado, hay acuerdo, lo cierto es, los datos muestran</em>", "<em>una hipótesis, se ha propuesto, algunos piensan, según algunos investigadores</em>"],
          ["Verbos en indicativo: <em>desaparecieron, llegaron, hubo</em>", "Condicional: <em>habrían sido, podría deberse</em>"],
          ["Cifras y fechas con su fuente", "<em>pudo, puede que, es posible, quizá, tal vez, probablemente</em>"],
          ["", "Objeciones: <em>sin embargo, los críticos señalan, aunque</em>"]])}
{C.caja("ojo", "«Probablemente» y «es posible» no son lo mismo", "<p>«Probablemente» indica que el autor se inclina por una opción; «es posible» solo dice que no se puede descartar. Un buen resumen respeta esa diferencia.</p>")}
{P("Marcas 1", "«Los primeros pobladores habrían llegado en canoa». ¿Qué indica «habrían llegado»?", ["Que el autor lo da por seguro", "Que el autor lo deja abierto", "Que el autor lo niega"], 1,
   {0: "El condicional no afirma.", 2: "No lo niega: lo propone."}, "El <strong>condicional</strong> deja el asunto abierto.")}"""

    s4 = f"""<p>Compare estos tres resúmenes del texto modelo:</p>
<div class="texto-breve"><p><strong>Resumen A.</strong> Hace unos 13&nbsp;000 años desaparecieron muchos grandes animales de América del Norte. Los científicos discuten la causa: la caza humana, los cambios del clima, una enfermedad o un cometa. Cada hipótesis tiene puntos débiles, muchos piensan que fue una combinación y todavía no hay una prueba decisiva.</p></div>
<div class="texto-breve"><p><strong>Resumen B.</strong> Los primeros cazadores humanos acabaron con los grandes animales de América del Norte hace 13&nbsp;000 años. Algunos científicos culpan también al clima, pero las pruebas de caza demuestran lo que pasó.</p></div>
<div class="texto-breve"><p><strong>Resumen C.</strong> Hace unos 13&nbsp;000 años desaparecieron los mamuts, los mastodontes, los perezosos gigantes, los caballos y los camellos de América del Norte, que eran animales enormes y muy interesantes.</p></div>
<details class="transc"><summary>Ver la evaluación de los tres resúmenes</summary>
{C.tabla("Evaluación de los tres resúmenes", ["Resumen", "Evaluación"],
         [["A", "<strong>Objetivo:</strong> recoge lo seguro (la extinción) y lo abierto (la causa), sin tomar partido."],
          ["B", "<strong>Sesgado:</strong> convierte una hipótesis en hecho («acabaron», «demuestran») y oculta que hay pocas pruebas de caza."],
          ["C", "<strong>Incompleto y con opinión:</strong> se queda con un detalle (la lista de animales), olvida la idea central (el debate sobre la causa) y añade una valoración («muy interesantes»)."]])}
</details>
{P("Resúmenes 1", "¿Qué palabra del resumen B convierte una hipótesis en un hecho?", ["«demuestran»", "«algunos»", "«también»"], 0,
   {1: "«Algunos» marca duda, no certeza.", 2: "«También» solo añade."}, "El texto nunca dice que las pruebas <strong>demuestren</strong> nada.")}"""

    s5 = f"""<p>Una pregunta típica del GED: «¿Qué afirmación <strong>no</strong> está respaldada por el texto?». Las afirmaciones no sostenidas suelen hacer una de estas cosas:</p>
<ul><li><strong>Convierten la duda en certeza:</strong> «Está demostrado que fue el clima».</li><li><strong>Convierten la certeza en duda:</strong> «No se sabe si los mamuts se extinguieron».</li>
<li><strong>Añaden información:</strong> «Los cazadores usaban arcos y flechas».</li><li><strong>Exageran el alcance:</strong> «Ningún científico cree que los humanos influyeran».</li></ul>
{C.caja("tip", "Si tiene con quién practicar: «Lo que no se afirma»", "<p>Lean juntos una noticia científica. Cada uno subraya con un color lo que el periodista da por seguro y con otro lo que deja abierto, y comparan.</p>")}
{P("No dice 1", "¿Qué afirmación <strong>no</strong> respalda el texto de los gigantes?", ["Se han propuesto varias hipótesis", "Hay pocos sitios con pruebas de caza", "Está demostrado que fue el clima"], 2,
   {0: "Lo dice el texto.", 1: "Lo dice el párrafo 2."}, "Convierte la <strong>duda en certeza</strong>.")}"""

    s6 = f"""<p>Elija uno:</p>
<ul><li>El texto modelo de esta lección, con sus propias palabras (no copie el resumen A).</li><li>Una noticia científica o histórica reciente que plantee una pregunta sin resolver.</li></ul>
<p>Escriba un resumen objetivo de 4 a 5 oraciones y, debajo, una oración que identifique un punto que el texto deja abierto, con la palabra que lo señala.</p>
{taller("4-3-3", "Mi resumen objetivo", "Resumen: … Lo que el texto deja abierto: … (lo señala la palabra «…»).", 5, 90,
        ["se sabe", "no se sabe", "según", "es posible", "hipótesis"], ["Recojo las ideas centrales con mis palabras.", "Doy a cada idea su espacio, sin inflar detalles.", "No añado opiniones ni datos.", "Señalo lo abierto y la palabra que lo marca."])}
<h3>Rúbrica: así se evaluará su resumen</h3>
{C.tabla("Rúbrica del resumen objetivo: tres criterios en cuatro niveles", ["Criterio", "4 · Excelente", "3 · Bien", "2 · En camino", "1 · Inicial"],
         [["Elabora un resumen objetivo", "Ideas centrales completas y proporcionales, con sus palabras", "Ideas centrales, algún detalle de más", "Falta una idea central o copia frases", "Lista de detalles"],
          ["Mantiene la objetividad", "Sin opinión ni añadidos; respeta la certeza del original", "Una palabra de valoración aislada", "Convierte alguna duda en certeza", "Toma partido"],
          ["Identifica la incertidumbre", "Señala lo abierto y la palabra que lo marca", "Señala lo abierto sin la palabra", "Lo señala de forma vaga", "No lo identifica"]])}
<p><strong>Total:</strong> 12 puntos.</p>"""

    secciones = [("s1", "El resumen objetivo en el Nivel 4", s1), ("s2", "Texto modelo: los gigantes de América", s2), ("s3", "Lo que se afirma y lo que queda abierto", s3),
                 ("s4", "Objetivo, sesgado o incompleto", s4), ("s5", "Lo que el texto no sostiene", s5), ("s6", "Taller: su resumen objetivo", s6)]
    tarea = [("El taller.", "Termine su resumen y revíselo con la rúbrica."),
             ("Un titular exagerado.", "Busque una noticia cuyo titular presente como seguro algo que el cuerpo de la noticia trata como posible. Copie las dos frases y explique la diferencia."),
             ("Resuma una conversación.", "Después de una discusión en su casa o en su trabajo, escriba un resumen objetivo de tres oraciones de las dos posturas, sin decir cuál prefiere.")]
    quiz = [
        ("¿Qué exige que un resumen sea <strong>proporcional</strong>?", ["Dar a cada idea el espacio que le da el autor", "Que todas las oraciones tengan el mismo largo", "Que tenga la mitad de palabras que el original"], 0, {1: "No se trata del largo de las oraciones.", 2: "No hay una medida fija."}, "No inflar detalles ni reducir lo central."),
        ("¿Qué significa ser <strong>fiel a la certeza</strong>?", ["Lo seguro sigue seguro y lo posible sigue posible", "Presentar todo como seguro para que sea claro", "Presentar todo como dudoso por prudencia"], 0, {1: "Convierte dudas en hechos.", 2: "Convierte hechos en dudas."}, "Respetar el grado de certeza del autor."),
        ("¿Qué expresión indica que el autor está <strong>seguro</strong>?", ["los datos muestran", "según algunos", "es posible que"], 0, {1: "Deja el asunto abierto.", 2: "Deja el asunto abierto."}, "«Los datos muestran»."),
        ("¿Qué expresión indica que el autor deja el asunto <strong>abierto</strong>?", ["una hipótesis sostiene", "está comprobado", "lo cierto es"], 0, {1: "Marca certeza.", 2: "Marca certeza."}, "«Una hipótesis»."),
        ("¿En qué se diferencian «probablemente» y «es posible»?", ["«Probablemente» se inclina por una opción; «es posible» solo no la descarta", "Significan exactamente lo mismo", "«Es posible» es más seguro que «probablemente»"], 0, {1: "No son iguales.", 2: "Va al revés."}, "Distinto grado de certeza."),
        ("En el texto de los gigantes, ¿qué queda sin resolver?", ["La causa de la extinción", "Que desaparecieron muchos animales", "Que fue al final de la edad de hielo"], 0, {1: "Sobre eso hay acuerdo.", 2: "Lo da por seguro."}, "La <strong>causa</strong>."),
        ("¿Qué punto débil señala el texto sobre la hipótesis de la caza?", ["Hay pocos sitios con pruebas claras de caza", "Los humanos llegaron mucho después", "Los animales eran demasiado grandes"], 0, {1: "Llegaron por las mismas fechas.", 2: "El texto no lo dice."}, "Pocas pruebas, casi todas de mamuts y mastodontes."),
        ("Un resumen dice: «Los cazadores acabaron con los gigantes». ¿Qué error comete?", ["Convierte una hipótesis en un hecho", "Añade una opinión personal", "Se queda con un detalle menor"], 0, {1: "No opina: afirma.", 2: "Habla de la idea central."}, "La caza es solo una <strong>hipótesis</strong>."),
        ("«Los mamuts eran animales muy interesantes». ¿Por qué no cabe en un resumen objetivo?", ["Añade una valoración del lector", "Contiene un dato falso", "Es demasiado corta"], 0, {1: "No es un dato.", 2: "La longitud no importa."}, "Es una <strong>opinión</strong>."),
        ("«No se sabe si los mamuts se extinguieron». ¿Qué hace esta afirmación?", ["Convierte una certeza en duda", "Convierte una duda en certeza", "Resume bien el texto"], 0, {1: "Va al revés.", 2: "La extinción es segura."}, "La extinción es un hecho aceptado."),
        ("«Los cazadores usaban arcos y flechas». ¿Por qué el texto no la respalda?", ["Añade información que el texto no da", "Exagera el número de cazadores", "Convierte una duda en certeza"], 0, {1: "No habla de número.", 2: "Más que eso, es información nueva."}, "<strong>Añade</strong> información."),
        ("Un estudio sin grupo de comparación dice que caminar «pudo» mejorar el sueño. ¿Qué resumen es fiel?", ["La mayoría durmió mejor, aunque no se puede asegurar que fuera por caminar", "Caminar mejora el sueño de todos los adultos", "El estudio no sirve para nada"], 0, {1: "Exagera el alcance.", 2: "Es una opinión."}, "Conserva la <strong>advertencia</strong>."),
    ]
    filas = [
        ("Resumen objetivo", "Resumo con proporción, sin opinión ni añadidos.", "Resumo, pero se me escapa algún detalle u opinión.", "Hago una lista de detalles (<a href=\"#s1\">repase la sección 1</a>)."),
        ("Certeza", "Distingo lo seguro de lo abierto por sus palabras.", "Lo distingo en los casos claros.", "Lo leo todo como seguro (<a href=\"#s3\">repase la sección 3</a>)."),
        ("Lo no sostenido", "Reconozco las cuatro formas de afirmación no respaldada.", "Reconozco algunas.", "Me cuesta (<a href=\"#s5\">repase la sección 5</a>)."),
    ]
    cierre = "<p>Ya resume con objetividad y respeta lo que el texto deja abierto. Con esto termina el Tema 3. En el Tema 4 verá la estructura, la retórica y el estilo, empezando por las <strong>tramas paralelas y la retrospección</strong>.</p>"
    glosario = [("Resumen objetivo", "Recoge las ideas centrales sin opinión ni añadidos."), ("Proporcional", "Que da a cada idea el espacio que le da el autor."),
                ("Hipótesis", "Explicación posible que todavía no está comprobada."), ("Condicional", "Forma verbal que expresa posibilidad: habría, podría."),
                ("Sesgo", "Inclinación que deforma lo que dice el texto.")]
    conexion = ("<p>En la Lección 3.1 del Nivel 3 escribió resúmenes objetivos. Hoy suma dos exigencias del GED: la proporción y la fidelidad a la certeza del autor.</p>"
                "<p><strong>Lo que necesita:</strong> su cuaderno con dos columnas: «Lo que se sabe» y «Lo que no se sabe».</p>")
    estd = LE.estandares(["R.2.2", "R.8.4"], base=["R.2.4"])
    return C.pagina_leccion(N, LE.titulo(N), "Lo seguro sigue seguro; lo posible, posible.", ["Comprensión crítica", "Resumen"],
                            ["<strong>Escribir</strong> un resumen objetivo, proporcional y fiel a la certeza.", "<strong>Reconocer</strong> las marcas de certeza e incertidumbre.",
                             "<strong>Distinguir</strong> un resumen objetivo de uno sesgado o incompleto.", "<strong>Identificar</strong> las afirmaciones que el texto no respalda."],
                            estd, conexion, secciones, tarea, quiz, filas, cierre, ("4-1", LE.titulo("4-1")), glosario, P)


OBJ = [(A, ["Tras un año caminando, la mayoría durmió mejor, aunque sin grupo de comparación no se puede asegurar que la causa sea caminar.", "Un estudio de un año demostró que caminar media hora al día mejora el sueño y la energía de cualquier adulto, sin excepción.", "Un estudio muy interesante muestra que todos deberíamos caminar más cada día para dormir mejor y tener más energía."], "Respeta la advertencia de los autores, sin opinión."),
       (B, ["Los accidentes bajaron un 30&nbsp;% tras instalar cámaras, pero ese año hubo otros cambios que también pudieron influir.", "Las cámaras redujeron un 30&nbsp;% los accidentes en los diez cruces, como demostró el ayuntamiento con sus datos.", "Las cámaras no sirvieron para nada, porque la mejora se debió a la pintura nueva de los pasos de cebra."], "Recoge la mejora y la duda sobre su causa."),
       (Ct, ["Es seguro que en la cueva vivieron personas, pero no se sabe si vivían todo el año o solo en invierno.", "En la cueva vivieron personas solo durante el invierno, como prueban las marcas que dejaron en las paredes.", "Los arqueólogos todavía no saben si en la cueva vivieron personas o solo animales de la zona."], "Mantiene lo seguro y lo dudoso."),
       (D, ["De 30 estudiantes, 22 seguían en junio y 15 aprobaron alguna prueba; la coordinadora cree que las tutorías ayudaron.", "Las tutorías lograron que la mitad de los estudiantes aprobara el GED completo en solo seis meses de trabajo.", "El programa de tutorías es un gran éxito y debería copiarse cuanto antes en todos los centros de la ciudad."], "Datos fieles y la opinión atribuida a la coordinadora.")]
OBJ2 = [(A, "¿Qué le falta al resumen «La mayoría de los participantes durmió mejor después de caminar un año»?", ["La advertencia de que no hubo grupo de comparación", "El número exacto de horas que dormían", "El nombre de la universidad que hizo el estudio"], "Sin la advertencia, el resumen parece más seguro que el original."),
        (B, "¿Por qué es sesgado el resumen «Gracias a las cámaras, los cruces ya son seguros»?", ["Atribuye toda la mejora a las cámaras y exagera el resultado", "Incluye la cifra exacta del 30&nbsp;% de reducción", "Menciona que había diez cruces peligrosos"], "Toma la versión del ayuntamiento como un hecho.")]
INC = ["El autor lo da por seguro", "El autor lo deja abierto"]
M2 = [("Los arqueólogos están seguros de que allí vivieron personas.", 0, "«Están seguros»."), ("Algunos creen que las marcas indican estaciones.", 1, "«Algunos creen»."),
      ("Los accidentes en esos cruces bajaron un 30&nbsp;%.", 0, "Dato en indicativo."), ("El cambio podría deberse a otros factores.", 1, "Condicional «podría»."),
      ("La mayoría de los participantes dormía mejor al final del año.", 0, "Resultado observado."), ("Quizá las tutorías influyeron en los resultados.", 1, "«Quizá»."),
      ("Una hipótesis sostiene que el lago se formó por un meteorito.", 1, "«Una hipótesis»."), ("Los datos muestran que el río creció dos metros en una semana.", 0, "«Los datos muestran»."),
      ("Es posible que el edificio fuera un templo.", 1, "«Es posible»."), ("Lo cierto es que nadie ha encontrado los planos originales.", 0, "«Lo cierto es»."),
      ("Según algunos historiadores, la carta nunca llegó a enviarse.", 1, "«Según algunos»."), ("El puente se inauguró en 1932.", 0, "Fecha en indicativo."),
      ("Los primeros pobladores habrían llegado en canoa.", 1, "Condicional «habrían»."), ("Está comprobado que la vacuna reduce los casos graves.", 0, "«Está comprobado».")]
NODICE = [(A, ["Está demostrado que caminar mejora el sueño.", "El estudio duró un año y siguió a 200 adultos.", "No hubo un grupo de comparación."], "Convierte la duda en certeza."),
          (A, ["Los participantes también cambiaron su dieta.", "La mayoría decía sentirse con más energía.", "Caminaban media hora al día."], "Añade información."),
          (B, ["Las cámaras son la única causa de la mejora.", "Ese año se redujo el límite de velocidad.", "Los accidentes bajaron un 30&nbsp;% en esos cruces."], "Exagera el alcance."),
          (B, ["No se sabe si los accidentes bajaron.", "El ayuntamiento atribuye la mejora a las cámaras.", "También se repintaron los pasos de cebra."], "Convierte un dato seguro en duda."),
          (Ct, ["Las personas de la cueva vivían solo en invierno.", "Había huesos de animales con marcas de corte.", "Algunos dudan de la interpretación de las marcas."], "Convierte una hipótesis en hecho."),
          (Ct, ["Las personas de la cueva pintaban animales.", "Se encontraron restos de fogatas en la cueva.", "Los arqueólogos discuten si vivían allí todo el año."], "Añade información: el texto habla de «marcas», no de pinturas de animales."),
          (D, ["Las tutorías fueron la razón de que 15 aprobaran.", "22 estudiantes seguían asistiendo en junio.", "La coordinadora reconoce que muchos estudiaban solos."], "Convierte la opinión de la coordinadora en hecho."),
          (D, ["Todos los que siguieron aprobaron el GED completo.", "El programa empezó en enero con 30 estudiantes.", "15 estudiantes aprobaron al menos una prueba."], "Exagera: «al menos una prueba» no es el GED completo, y 22 no son 15.")]


def tb(t, q): return f'<div class="texto-breve"><p>{t}</p></div><p><strong>{q}</strong></p>'


def practica():
    m1 = [it(tb(t, "¿Qué resumen es el más fiel?"), o, e, "Busque el que no opina, no añade y conserva lo seguro y lo dudoso.") for t, o, e in OBJ]
    m1 += [it(tb(t, q), o, e, "Compare el grado de certeza del resumen con el del texto.") for t, q, o, e in OBJ2]
    m2 = [{"enun": f'<div class="texto-breve"><p>«{p[:-1]}».</p></div><p><strong>¿El autor lo da por seguro o lo deja abierto?</strong></p>', "ops": INC, "ok": k, "enOrden": True,
           "pista": "Busque la marca: ¿«está comprobado», «los datos muestran», un verbo en indicativo… o «quizá», «es posible», un condicional?", "exp": e} for p, k, e in M2]
    m3 = [it(tb(t, "¿Qué afirmación <strong>no</strong> respalda el texto?"), o, e, "¿Convierte la duda en certeza, la certeza en duda, añade información o exagera el alcance?") for t, o, e in NODICE]
    mods = [("objetivo", "¿Objetivo o sesgado?", C.om("m1", "Lea el texto y elija el resumen o la respuesta más fiel.") + '<p class="fuente">Textos de ejemplo, creados para esta lección.</p>'),
            ("certeza", "Lo seguro y lo incierto", C.om("m2", "Decida si el autor lo da por seguro o lo deja abierto.")),
            ("nodice", "Lo que el texto no dice", C.om("m3", "Elija la afirmación que el texto no respalda."))]
    js = C.js_datos("M1", m1) + C.js_datos("M2", m2) + C.js_datos("M3", m3) + 'creaBanco("m1", M1);\ncreaBanco("m2", M2);\ncreaBanco("m3", M3);\n'
    return C.pagina_practica(N, LE.titulo(N), "Tres actividades · los ejercicios cambian cada vez · dos intentos en cada uno", mods, js)


if __name__ == "__main__":
    LE.construye(N, leccion, practica, horas="Unas 3 a 4 horas")
