# -*- coding: utf-8 -*-
"""LearnGED · Artes del lenguaje (español) · Nivel 4 · Lección 4.2 · Retórica y estilo del autor.
Fuente: clases_leng4/clase_4-2.html (GEDparaHispanos) y gramatica/n4-l4-2.html, adaptadas al marco de LearnGED.
Texto de dominio público: José Martí, «Nuestra América» (La Revista Ilustrada de Nueva York, 1 de enero de 1891).
Uso: python3 tools/build_leng4_4_2.py
"""
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_es as LE
from leng_es import C
from build_leng2_7_1 import taller
from build_leng3_6_1 import it

LE.nivel(4)
N = "4-2"

MARTI = [("Cree el aldeano vanidoso que el mundo entero es su aldea, y con tal que él quede de alcalde, o le mortifique al rival que le quitó la novia, o le crezcan en la alcancía los ahorros, ya da por bueno el orden universal, sin saber de los gigantes que llevan siete leguas en las botas y le pueden poner la bota encima, ni de la pelea de los cometas en el Cielo, que van por el aire dormidos engullendo mundos", "enumeración · metáfora · hipérbole · ironía"),
         ("Estos tiempos no son para acostarse con el pañuelo a la cabeza, sino con […] las armas del juicio, que vencen a las otras", "antítesis · metáfora"),
         ("Trincheras de ideas valen más que trincheras de piedra", "sentencia · antítesis · metáfora"),
         ("Los pueblos que no se conocen han de darse prisa para conocerse, como quienes van a pelear juntos", "símil"),
         ("Gobernante, en un pueblo nuevo, quiere decir creador", "sentencia · definición"),
         ("La universidad europea ha de ceder a la universidad americana", "antítesis · paralelismo")]


def leccion():
    P = C.Practicas()
    s1 = f"""<p>Dos personas pueden decir lo mismo y convencer de forma muy distinta. La <strong>retórica</strong> es el arte de usar el lenguaje para conmover, convencer y hacer recordar. En la Lección 1.2 vio el paralelismo; en la 2.2, la ironía y la paradoja. Ahora va a reunirlos para estudiar el estilo de un gran autor. En el GED, varias preguntas piden explicar por qué el autor eligió una palabra, una imagen o una estructura, y qué efecto tiene en el lector.</p>
<p>El <strong>estilo</strong> es la manera personal en que un autor escribe: la suma de sus elecciones. Para analizarlo, fíjese en cuatro cosas:</p>
{C.tabla("Cuatro aspectos para analizar el estilo de un autor", ["Aspecto", "Pregunta", "Posibles respuestas"],
         [["Las palabras", "¿Qué tipo de vocabulario usa?", "Sencillo o culto, concreto o abstracto, neutro o cargado"],
          ["Las oraciones", "¿Cómo son de largas y de complejas?", "Breves y contundentes, o largas y llenas de subordinadas"],
          ["Las imágenes", "¿Explica con datos o con imágenes?", "Metáforas, comparaciones, ejemplos de la vida diaria"],
          ["El ritmo", "¿Cómo suena en voz alta?", "Repeticiones, pausas, series, frases que parecen refranes"]])}
{P("Estilo 1", "«Llovía. Hacía frío. Nadie vino». ¿Qué aspecto del estilo destaca?", ["Las oraciones breves y secas", "El vocabulario culto y abstracto", "Las metáforas y comparaciones"], 0,
   {1: "Las palabras son sencillas.", 2: "No hay imágenes."}, "Oraciones <strong>breves</strong> que golpean.")}"""

    s2 = f"""{C.tabla("Recursos retóricos con su definición, un ejemplo y su efecto habitual", ["Recurso", "Qué es", "Ejemplo", "Efecto habitual"],
         [["Anáfora", "Repetir una palabra al comienzo de varias frases.", "Queremos escuelas. Queremos trabajo. Queremos respeto.", "Insistencia, ritmo, emoción."],
          ["Enumeración", "Acumular elementos en una serie.", "Trajo el pan, el café, las tortillas y la esperanza.", "Abundancia; a veces, sorpresa en el último elemento."],
          ["Gradación", "Ordenar elementos de menor a mayor intensidad.", "Lo dudó, lo temió, lo supo.", "Tensión creciente."],
          ["Antítesis", "Oponer dos ideas contrarias.", "Es fácil prometer; es difícil cumplir.", "Contraste nítido que se recuerda."],
          ["Pregunta retórica", "Preguntar sin esperar respuesta, porque la respuesta es obvia.", "¿Hasta cuándo vamos a esperar?", "Involucra al lector; reclama."],
          ["Hipérbole", "Exagerar mucho.", "Te lo he dicho mil veces.", "Énfasis, humor o dramatismo."],
          ["Metáfora", "Identificar una cosa con otra.", "Las ideas son trincheras.", "Imagen que se graba."],
          ["Símil", "Comparar con <em>como</em> o <em>cual</em>.", "Unidos como una familia.", "Aclara con algo conocido."],
          ["Sentencia (aforismo)", "Frase breve que encierra una enseñanza general.", "Quien no conoce su historia, la repite.", "Autoridad; parece una verdad de siempre."]])}
{P("Recursos 1", "«Primero fue un rumor, luego una queja, después una protesta y al final una huelga». ¿Qué recurso es?", ["Antítesis", "Símil", "Gradación"], 2,
   {0: "No opone dos ideas.", 1: "No compara con «como»."}, "La intensidad <strong>aumenta</strong>.")}
{P("Recursos 2", "«Nadie nos regaló nada. Nadie nos abrió la puerta. Nadie creyó en nosotros». ¿Qué recurso es?", ["Anáfora", "Metáfora", "Hipérbole"], 0,
   {1: "No identifica una cosa con otra.", 2: "No exagera."}, "«Nadie» se repite al <strong>comienzo</strong>.")}"""

    fr = "".join(f'<p><span class="num-p" aria-hidden="true">{i}</span>«<span class="sb sb-s" data-t="{r}">{t}</span>».</p>' for i, (t, r) in enumerate(MARTI, 1))
    plano = " ".join(t.replace("[…]", "") + "." for t, _ in MARTI)
    s3 = f"""{C.caja("tip", "El autor y la obra", "<p><strong>José Martí</strong> (La Habana, 1853 – Dos Ríos, Cuba, 1895), poeta, periodista y líder de la independencia de Cuba, vivió muchos años en Nueva York. Publicó el ensayo «Nuestra América» en enero de 1891. En él pide a los países latinoamericanos que se conozcan, que se unan y que se gobiernen desde su propia realidad, y no copiando modelos ajenos.</p>")}
<p>Estos son seis fragmentos del ensayo. Léalos en voz alta o escúchelos. Para cada uno, piense: ¿qué recurso usa?, ¿qué quiere lograr? Después pulse <strong>Mostrar los recursos</strong>.</p>
<p>{LE.escuchar(plano, "Escuchar los fragmentos")} <button type="button" class="btn-sec" id="btn-42" aria-pressed="false">Mostrar los recursos</button></p>
<div class="articulo lectura-sub" id="marti"><p><strong>Nuestra América</strong> (fragmentos)</p>{fr}</div>
<p class="leyenda-partes" id="ley-42"><span class="ley-s">Fragmento con los recursos que usa, entre corchetes</span></p>
<p class="fuente">José Martí, «Nuestra América», <em>La Revista Ilustrada de Nueva York</em>, 1 de enero de 1891. Dominio público. El signo […] indica palabras omitidas.</p>
<script>(function(){{var b=document.getElementById("btn-42"),t=document.getElementById("marti"),l=document.getElementById("ley-42");b.addEventListener("click",function(){{var on=t.classList.toggle("sub-on");l.classList.toggle("ver",on);b.setAttribute("aria-pressed",on?"true":"false");b.textContent=on?"Ocultar las marcas":"Mostrar los recursos";}});}})();</script>
{C.caja("tip", "Cómo funciona el fragmento 1", "<p>Martí no dice «hay países que solo piensan en sí mismos y no ven el peligro». Lo cuenta como una pequeña historia: un <strong>aldeano vanidoso</strong> (ironía) que solo se preocupa de ser alcalde, de su rival y de sus ahorros (<strong>enumeración</strong> de cosas pequeñas), mientras afuera hay <strong>gigantes con botas de siete leguas</strong> (metáfora de las grandes potencias, tomada de los cuentos infantiles) y <strong>cometas que devoran mundos</strong> (hipérbole). El contraste entre lo pequeño y lo enorme es el mensaje.</p>")}
{P("Martí 1", "«Trincheras de ideas valen más que trincheras de piedra». ¿Qué quiere decir Martí?", ["Que hay que construir más trincheras", "Que el pensamiento defiende mejor a un pueblo que las armas", "Que la piedra es mejor material que las ideas"], 1,
   {0: "No lo lea al pie de la letra.", 2: "Dice lo contrario."}, "<strong>Antítesis</strong> y <strong>metáfora</strong> en una sentencia.")}"""

    s4 = f"""<p>El <strong>tono</strong> es la actitud que transmite el texto: urgente, solemne, irónico, esperanzado, combativo, nostálgico… Los recursos lo construyen. Y el tono sirve al <strong>propósito</strong>: lo que el autor quiere lograr en el lector.</p>
{C.tabla("Cadena de análisis: recurso, efecto, tono y propósito en el ensayo de Martí", ["Recurso", "Efecto en el lector", "Tono", "Propósito"],
         [["Ironía del «aldeano vanidoso»", "Se reconoce y se avergüenza un poco", "Crítico", "Que los pueblos latinoamericanos despierten, se conozcan y se unan"],
          ["Sentencias breves («Trincheras de ideas…»)", "Las recuerda y las repite", "Solemne, seguro", "El mismo"],
          ["Símil de «quienes van a pelear juntos»", "Siente urgencia y hermandad", "Urgente, fraterno", "El mismo"]])}
<div class="texto-breve"><p>El autor usa <strong>[recurso]</strong> en «<strong>[cita]</strong>». Esto hace que el lector <strong>[efecto]</strong>, lo que crea un tono <strong>[tono]</strong> y sirve a su propósito de <strong>[propósito]</strong>.</p></div>
{P("Tono 1", "«¡Basta ya de promesas! Llevamos diez años esperando el parque que nos prometieron. Diez años. ¿Cuántos más?» ¿Qué tono tiene?", ["Nostálgico", "Neutro", "Indignado"], 2,
   {0: "No recuerda con cariño: reclama.", 1: "Hay exclamaciones y preguntas."}, "Exclamación, repetición y pregunta retórica.")}"""

    s5 = f"""<p>Compare el fragmento 4 de Martí con una versión informativa, escrita para esta lección, que dice lo mismo sin recursos:</p>
<div class="dos-versiones"><div class="texto-breve"><p><strong>Martí (1891)</strong></p><p>«Los pueblos que no se conocen han de darse prisa para conocerse, como quienes van a pelear juntos».</p></div>
<div class="texto-breve"><p><strong>Versión informativa</strong></p><p>Es conveniente que los países de América Latina mejoren el conocimiento mutuo, ya que podrían enfrentar desafíos comunes en el futuro.</p></div></div>
{C.tabla("Comparación del estilo de Martí con la versión informativa", ["Aspecto", "Martí", "Versión informativa"],
         [["Palabras", "<em>pueblos, prisa, pelear juntos</em>: concretas y cargadas de emoción", "<em>países, conveniente, desafíos</em>: abstractas y neutras"],
          ["Certeza", "<em>han de</em>: obligación", "<em>es conveniente, podrían</em>: recomendación prudente"],
          ["Imagen", "Símil de soldados antes de la batalla", "Ninguna"], ["Tono", "Urgente y fraterno", "Neutro y distante"]])}
<p>Ninguno de los dos estilos es «mejor» en general: el informativo sirve para un informe; el de Martí, para mover a la acción. Lo importante es que <strong>la forma cambia el efecto</strong>.</p>
{C.caja("tip", "Si tiene con quién practicar: «El sello del autor»", "<p>Lean en voz alta el fragmento 1 de Martí y la versión informativa del fragmento 4. Cada uno dice qué frase recordará mañana y por qué.</p>")}
{P("Comparar 1", "A: «La empresa redujo su plantilla». B: «La empresa dejó a doscientas familias sin sueldo». ¿Qué hace B?", ["Usa un eufemismo para suavizar", "Da un dato menos preciso que A", "Usa palabras concretas que conmueven"], 2,
   {0: "El eufemismo está en A.", 1: "B es más concreta."}, "B <strong>concreta</strong> y humaniza; A suaviza.")}"""

    s6 = f"""<p>Elija un texto: uno de los fragmentos de Martí, un discurso que conozca, una canción o un anuncio. Escriba un párrafo de 5 a 7 oraciones que identifique dos recursos con su cita, explique su efecto y relacione el estilo con el propósito del autor. Use la fórmula de la sección 4.</p>
{taller("4-4-2", "Mi análisis de estilo", "El autor usa… en «…». Esto hace que el lector…, lo que crea un tono… y sirve a su propósito de…", 5, 90,
        ["el autor usa", "esto hace que", "tono", "propósito"], ["Nombro dos recursos, cada uno con su cita.", "Explico el efecto en el lector.", "Nombro el tono que crean.", "Relaciono el estilo con el propósito."])}
<h3>Rúbrica: así se evaluará su análisis</h3>
{C.tabla("Rúbrica del análisis de retórica y estilo: tres criterios en cuatro niveles", ["Criterio", "4 · Excelente", "3 · Bien", "2 · En camino", "1 · Inicial"],
         [["Identifica recursos retóricos y estilísticos", "Dos recursos bien nombrados, con su cita exacta", "Dos recursos, uno sin cita", "Un solo recurso o mal nombrado", "Ninguno"],
          ["Analiza su efecto en el texto", "Explica el efecto en el lector y el tono que crea", "Nombra el efecto sin explicarlo", "Efecto vago («queda bonito»)", "Sin efecto"],
          ["Relaciona el estilo con el propósito", "Muestra cómo el estilo sirve a lo que el autor quiere lograr", "Nombra el propósito sin relacionarlo", "Propósito poco claro", "Sin propósito"]])}
<p><strong>Total:</strong> 12 puntos.</p>"""

    secciones = [("s1", "¿Qué es el estilo?", s1), ("s2", "Los recursos retóricos", s2), ("s3", "Texto modelo: «Nuestra América», de José Martí", s3),
                 ("s4", "Del recurso al tono y al propósito", s4), ("s5", "Dos estilos, una misma idea", s5), ("s6", "Taller: analice el estilo de un autor", s6)]
    tarea = [("El taller.", "Termine su análisis y revíselo con la rúbrica."),
             ("Más Martí.", "Lea el ensayo completo (está en dominio público, por ejemplo en la Biblioteca Virtual Miguel de Cervantes). Copie otra sentencia y diga qué recurso usa."),
             ("Escriba con estilo.", "Tome una idea sencilla («hay que estudiar para progresar») y escríbala de dos maneras: una informativa y otra con dos recursos retóricos.")]
    quiz = [
        ("¿Qué es el <strong>estilo</strong> de un autor?", ["La suma de sus elecciones al escribir", "El tema principal de su obra", "El número de libros que publicó"], 0, {1: "El tema es otra cosa.", 2: "No."}, "Su manera <strong>personal</strong> de escribir."),
        ("«Queremos escuelas. Queremos trabajo. Queremos respeto». ¿Qué recurso es?", ["Anáfora", "Hipérbole", "Símil"], 0, {1: "No exagera.", 2: "No compara."}, "Repite al <strong>comienzo</strong>."),
        ("«Es fácil prometer; es difícil cumplir». ¿Qué recurso es?", ["Antítesis", "Enumeración", "Gradación"], 0, {1: "No acumula una serie.", 2: "No sube de intensidad."}, "Opone ideas <strong>contrarias</strong>."),
        ("¿Qué es una <strong>pregunta retórica</strong>?", ["Una pregunta que no espera respuesta", "Una pregunta que pide un dato", "Una pregunta de un examen"], 0, {1: "No.", 2: "No."}, "La respuesta es obvia."),
        ("«Sus manos eran ásperas como la corteza de un árbol». ¿Qué recurso es?", ["Símil", "Metáfora", "Sentencia"], 0, {1: "Hay «como».", 2: "No es una enseñanza."}, "Comparación con <strong>como</strong>."),
        ("En el fragmento 1 de Martí, ¿qué representan los «gigantes que llevan siete leguas en las botas»?", ["Las grandes potencias", "Los alcaldes de los pueblos", "Los cometas del cielo"], 0, {1: "El alcalde es el aldeano.", 2: "Los cometas son otra imagen."}, "Una <strong>metáfora</strong> de los poderosos."),
        ("¿Qué efecto tienen las sentencias breves de Martí?", ["Se recuerdan y se repiten", "Confunden al lector", "Dan datos con su fuente"], 0, {1: "Al contrario.", 2: "No son datos."}, "Tono <strong>solemne</strong> y seguro."),
        ("¿Qué es el <strong>tono</strong> de un texto?", ["La actitud que transmite", "El volumen de la voz al leerlo", "El número de párrafos"], 0, {1: "No.", 2: "No."}, "Urgente, solemne, irónico…"),
        ("«Todavía huele a canela la cocina de mi abuela, aunque la casa se vendió hace veinte años». ¿Qué tono tiene?", ["Nostálgico", "Indignado", "Técnico"], 0, {1: "No reclama.", 2: "Hay emoción."}, "Recuerda lo perdido."),
        ("Comparado con la versión informativa, el fragmento 4 de Martí usa…", ["palabras concretas y una imagen de batalla", "palabras abstractas y neutras", "datos con su fuente"], 0, {1: "Eso es la versión informativa.", 2: "No hay datos."}, "<strong>Pueblos, prisa, pelear juntos</strong>."),
        ("¿Qué estilo es mejor?", ["Depende del propósito y del público", "Siempre el que tiene más recursos", "Siempre el más breve"], 0, {1: "Un informe no necesita metáforas.", 2: "No."}, "La forma debe servir al <strong>propósito</strong>."),
        ("¿Qué propósito tiene «Nuestra América»?", ["Que los pueblos latinoamericanos se conozcan y se unan", "Describir la geografía de América", "Contar la vida de Martí en Nueva York"], 0, {1: "No es un texto geográfico.", 2: "No es una autobiografía."}, "Mover a la <strong>acción</strong>."),
    ]
    filas = [
        ("Recursos", "Nombro los recursos y los encuentro en un texto.", "Reconozco los más comunes.", "Los confundo (<a href=\"#s2\">repase la sección 2</a>)."),
        ("Tono y propósito", "Relaciono el recurso con el tono y el propósito.", "Nombro el tono.", "No sé qué tono tiene (<a href=\"#s4\">repase la sección 4</a>)."),
        ("Comparar estilos", "Explico cómo la forma cambia el efecto.", "Veo la diferencia sin explicarla.", "Me parecen iguales (<a href=\"#s5\">repase la sección 5</a>)."),
    ]
    cierre = "<p>Ya analiza el estilo y lo relaciona con el propósito. En la próxima lección verá el <strong>punto de vista</strong> y las técnicas de persuasión.</p>"
    glosario = [("Retórica", "Arte de usar el lenguaje para conmover, convencer y hacer recordar."), ("Estilo", "Manera personal de escribir de un autor."),
                ("Anáfora", "Repetición al comienzo de varias frases."), ("Antítesis", "Oposición de dos ideas contrarias."), ("Gradación", "Serie de menor a mayor intensidad."),
                ("Hipérbole", "Exageración."), ("Sentencia", "Frase breve con una enseñanza general."), ("Tono", "Actitud que transmite un texto.")]
    conexion = ("<p>En las Lecciones 1.2 y 2.2 vio el paralelismo, la ironía y la paradoja. Hoy los reúne para estudiar el estilo de José Martí.</p>"
                "<p><strong>Lo que necesita:</strong> leer en voz alta: el ritmo es parte del estilo.</p>")
    estd = LE.estandares(["R.4.3", "R.6.4"], base=["R.6.1"])
    return C.pagina_leccion(N, LE.titulo(N), "La forma cambia el efecto.", ["Retórica", "Estilo"],
                            ["<strong>Analizar</strong> el estilo: palabras, oraciones, imágenes y ritmo.", "<strong>Reconocer</strong> nueve recursos retóricos.",
                             "<strong>Relacionar</strong> el recurso con el tono y el propósito.", "<strong>Comparar</strong> dos estilos que expresan la misma idea."],
                            estd, conexion, secciones, tarea, quiz, filas, cierre, ("4-3", LE.titulo("4-3")), glosario, P)


REC = [("Queremos escuelas. Queremos trabajo. Queremos respeto.", ["Anáfora", "Hipérbole", "Símil"], "Repite «Queremos» al comienzo."),
       ("Es fácil prometer; es difícil cumplir.", ["Antítesis", "Enumeración", "Pregunta retórica"], "Opone ideas contrarias."),
       ("¿Hasta cuándo vamos a esperar?", ["Pregunta retórica", "Sentencia", "Gradación"], "No espera respuesta."),
       ("Lo dudó, lo temió, lo supo.", ["Gradación", "Antítesis", "Metáfora"], "De menor a mayor certeza."),
       ("He esperado una eternidad en esta fila.", ["Hipérbole", "Símil", "Anáfora"], "Exageración."),
       ("Trincheras de ideas valen más que trincheras de piedra (Martí)", ["Sentencia", "Pregunta retórica", "Enumeración"], "Enseñanza breve que parece verdad de siempre (con antítesis y metáfora)."),
       ("Los pueblos que no se conocen han de darse prisa para conocerse, como quienes van a pelear juntos (Martí)", ["Símil", "Anáfora", "Hipérbole"], "Comparación con «como»."),
       ("En la maleta llevaba dos camisas, una foto, la dirección de un primo y todo su futuro.", ["Enumeración", "Pregunta retórica", "Antítesis"], "Serie que termina con un elemento inesperado."),
       ("La ciudad es una selva de cemento.", ["Metáfora", "Símil", "Gradación"], "Identifica una cosa con otra, sin «como»."),
       ("Quien madruga, Dios lo ayuda.", ["Sentencia", "Hipérbole", "Anáfora"], "Refrán con enseñanza general."),
       ("Nadie nos regaló nada. Nadie nos abrió la puerta. Nadie creyó en nosotros.", ["Anáfora", "Símil", "Metáfora"], "«Nadie» al comienzo de cada frase."),
       ("Llegaron pobres y se fueron ricos; llegaron solos y se fueron con una familia.", ["Antítesis", "Gradación", "Hipérbole"], "Opone pobres y ricos, solos y familia."),
       ("Primero fue un rumor, luego una queja, después una protesta y al final una huelga.", ["Gradación", "Antítesis", "Símil"], "Aumenta la intensidad."),
       ("Sus manos eran ásperas como la corteza de un árbol.", ["Símil", "Metáfora", "Sentencia"], "Comparación con «como».")]
TONO = [("¡Basta ya de promesas! Llevamos diez años esperando el parque que nos prometieron. Diez años. ¿Cuántos más?", ["Indignado", "Nostálgico", "Neutro"], "Exclamación, repetición y pregunta retórica."),
        ("Todavía huele a canela la cocina de mi abuela, aunque la casa se vendió hace veinte años.", ["Nostálgico", "Indignado", "Técnico"], "Recuerdo de lo que se perdió."),
        ("Gobernante, en un pueblo nuevo, quiere decir creador (Martí)", ["Solemne", "Burlón", "Triste"], "Sentencia breve y segura."),
        ("El paciente debe tomar una pastilla cada ocho horas durante diez días.", ["Neutro e informativo", "Esperanzado y alegre", "Irónico y burlón"], "Instrucción sin emoción."),
        ("Qué maravilla de servicio: solo tardaron tres semanas en contestar mi correo.", ["Irónico", "Agradecido", "Solemne"], "Elogio que esconde una queja."),
        ("Mañana será distinto. Mañana abriremos la escuela, y cada niño tendrá un pupitre y un libro.", ["Esperanzado", "Resignado", "Burlón"], "Anáfora de «mañana» y visión positiva."),
        ("Estos tiempos no son para acostarse con el pañuelo a la cabeza… (Martí)", ["Urgente", "Relajado", "Nostálgico"], "No es momento de dormir."),
        ("Ya da igual. Que hagan lo que quieran; nadie nos escucha nunca.", ["Resignado", "Entusiasta", "Solemne"], "Se rinde ante la situación."),
        ("Hermanos, hoy no venimos a pedir: venimos a recordar que esta tierra también es nuestra.", ["Combativo y fraterno", "Burlón y ligero", "Neutro y técnico"], "Llamado colectivo y firme."),
        ("El comité se reunió el martes y aprobó el presupuesto por siete votos a dos.", ["Neutro", "Indignado", "Nostálgico"], "Información sin valoración.")]
EST = [("A: «Los pueblos que no se conocen han de darse prisa para conocerse, como quienes van a pelear juntos» (Martí).<br>B: «Es conveniente que los países de la región mejoren el conocimiento mutuo».", "¿Qué tiene A que no tiene B?", ["Una imagen que provoca emoción", "Una información más exacta", "Más palabras técnicas"], "El símil de la batalla."),
       ("A: «Llovía. Hacía frío. Nadie vino».<br>B: «Aquella tarde, mientras la lluvia caía sin descanso sobre los tejados y el frío se metía por las rendijas, comprendió que nadie iba a venir».", "¿Cómo se diferencian?", ["A usa oraciones breves; B, una larga y descriptiva", "A es mucho más alegre que B", "B tiene menos información que A"], "El ritmo cambia el efecto: A golpea; B envuelve."),
       ("A: «La empresa redujo su plantilla».<br>B: «La empresa dejó a doscientas familias sin sueldo».", "¿Qué hace B?", ["Usa palabras concretas que despiertan emoción", "Usa un eufemismo para suavizar la noticia", "Da un dato menos preciso que A"], "B concreta y humaniza; A suaviza."),
       ("A: «Se recomienda hacer ejercicio con regularidad».<br>B: «Muévete. Tu corazón te lo agradecerá».", "¿Para qué público parece escrito B?", ["Para un lector común al que se quiere motivar", "Para una revista científica especializada", "Para un informe técnico del gobierno"], "Tú, imperativo y tono cercano."),
       ("A: «¿Cuántos niños más tienen que quedarse atrás?».<br>B: «Muchos niños no tienen acceso a una computadora».", "¿Qué recurso usa A que no usa B?", ["Pregunta retórica", "Dato con su fuente", "Enumeración"], "A involucra al lector."),
       ("A: «El amor duele».<br>B: «Es hielo abrasador, es fuego helado» (Quevedo).", "¿Qué logra B que no logra A?", ["Expresa la contradicción del amor con imágenes", "Da una definición científica del amor", "Es más fácil de entender a primera vista"], "Las paradojas hacen sentir lo contradictorio."),
       ("A: «El tren llegó con retraso».<br>B: «El tren llegó, como siempre, con su elegante media hora de retraso».", "¿Qué tono añade B?", ["Irónico", "Solemne", "Nostálgico"], "«Elegante» y «como siempre» se burlan."),
       ("Un mismo mensaje se escribe para un discurso de graduación y para el acta de una reunión.", "¿Qué conclusión es correcta?", ["El estilo debe ajustarse al propósito y al público", "El estilo del discurso es siempre el mejor", "El acta debe usar muchas metáforas"], "Ningún estilo es mejor en general.")]


def tb(t, q): return f'<div class="texto-breve"><p>{t}</p></div><p><strong>{q}</strong></p>'


def cita(t):
    if t.endswith(")"):
        i = t.rfind(" (")
        return f"«{t[:i]}»{t[i:]}."
    if t.endswith("."):
        return f"«{t[:-1]}»."
    return f"«{t}»."


def practica():
    m1 = [it(tb(cita(t), "¿Qué recurso usa?"), o, e, "¿Repite al comienzo, opone ideas, sube de intensidad, exagera, compara con «como» o enseña algo general?") for t, o, e in REC]
    m2 = [it(tb(cita(t), "¿Qué tono tiene?"), o, e, "Fíjese en los signos, las repeticiones y las palabras cargadas.") for t, o, e in TONO]
    m3 = [it(tb(t, q), o, e, "Compare palabras, oraciones, imágenes y ritmo.") for t, q, o, e in EST]
    mods = [("recursos", "Los recursos retóricos", C.om("m1", "Elija el recurso que usa la frase.") + '<p class="fuente">Frases creadas para practicar, salvo las de Martí y Quevedo.</p>'),
            ("tono", "El tono del texto", C.om("m2", "Elija el tono.")),
            ("estilo", "Compare dos estilos", C.om("m3", "Compare las dos versiones."))]
    js = C.js_datos("M1", m1) + C.js_datos("M2", m2) + C.js_datos("M3", m3) + 'creaBanco("m1", M1);\ncreaBanco("m2", M2);\ncreaBanco("m3", M3);\n'
    return C.pagina_practica(N, LE.titulo(N), "Tres actividades · los ejercicios cambian cada vez · dos intentos en cada uno", mods, js)


if __name__ == "__main__":
    LE.construye(N, leccion, practica, horas="Unas 3 a 4 horas")
