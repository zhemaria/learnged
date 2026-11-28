# -*- coding: utf-8 -*-
"""LearnGED · Artes del lenguaje (español) · Nivel 4 · Lección 1.2 · Estructura paralela y control de las convenciones.
Fuente: clases_leng4/clase_1-2.html (GEDparaHispanos) y gramatica/n4-l1-2.html, adaptadas al marco de LearnGED.
El discurso de graduación es inventado para la lección.
Uso: python3 tools/build_leng4_1_2.py
"""
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_es as LE
from leng_es import C
from build_leng2_7_1 import taller
from build_leng3_6_1 import it

LE.nivel(4)
N = "1-2"
PR = ["Paralela", "Paralelismo roto"]


def se(x): return f'<span class="sb sb-s" data-t="serie paralela">{x}</span>'
def co(x): return f'<span class="sb sb-v" data-t="par correlativo">{x}</span>'


MODELO = ["Hace tres años volví a sentarme frente a un cuaderno. No sabía " + se("cómo organizar un párrafo, cómo resolver una ecuación ni cómo explicar una gráfica") + ". Hoy recibo este diploma junto a ustedes.",
          "Estudiamos " + se("por la mañana, antes del trabajo; por la tarde, en el autobús; y por la noche, cuando los niños dormían") + ". Aprendimos " + se("a leer con atención, a escribir con claridad y a pensar con orden") + ".",
          "Pero aprendimos algo más: " + co("no solo a aprobar un examen, sino también a confiar en nosotros mismos") + ". Nos apoyaron " + co("tanto nuestras familias como nuestros compañeros") + ", y nadie se quedó atrás.",
          se("Llegamos con dudas, trabajamos con constancia y salimos con un diploma") + ". A quienes empiezan hoy les digo: " + se("estudien un poco cada día, pregunten sin miedo y celebren cada avance") + "."]


def mal_bien(mal, bien):
    return f'<div class="dos-textos"><div class="texto-breve"><p>✖️ {mal}</p></div><div class="texto-breve"><p>✔️ {bien}</p></div></div>'


def leccion():
    P = C.Practicas()
    s1 = f"""<p>En la Lección 1.1 aprendió a unir ideas con subordinadas. Ahora va a ordenar las ideas que van en fila: las enumeraciones, las listas y las comparaciones. Cuando los elementos de una serie tienen la misma forma gramatical, el lector avanza sin tropezar; cuando no, la oración suena desordenada aunque cada palabra esté bien escrita. El examen GED incluye preguntas de edición que piden exactamente esto: elegir la versión con la <strong>estructura paralela</strong>.</p>
<p>Hay estructura paralela cuando los elementos que cumplen la misma función en una serie tienen la <strong>misma forma gramatical</strong>: todos infinitivos, todos sustantivos, todos adjetivos o todos oraciones del mismo tipo.</p>
{C.tabla("Ejemplos de estructura paralela según la forma gramatical repetida", ["Forma que se repite", "Ejemplo"],
         [["Infinitivos", "Me gusta <u>leer</u>, <u>nadar</u> y <u>cocinar</u>."], ["Sustantivos", "El puesto exige <u>puntualidad</u>, <u>paciencia</u> y <u>discreción</u>."],
          ["Adjetivos", "Buscamos a una persona <u>responsable</u>, <u>amable</u> y <u>organizada</u>."], ["Preposición + infinitivo", "Vine <u>a aprender</u>, <u>a practicar</u> y <u>a aprobar</u>."],
          ["Oraciones", "<u>Llegué</u>, <u>estudié</u> y <u>aprobé</u>."]])}
{C.caja("tip", "Una prueba rápida", "<p>Lea la parte común de la oración con cada elemento por separado. «Me gusta leer», «me gusta nadar», «me gusta cocinar»: las tres funcionan igual. Si uno de ellos suena distinto, el paralelismo está roto.</p>")}
{P("Paralela 1", "«Para el examen necesitas descansar, comer bien y que llegues temprano».", PR, 1, {0: "Lea cada elemento con «necesitas»: ¿suenan igual?"}, "Dos infinitivos y una oración con «que». Mejor: «descansar, comer bien y <strong>llegar</strong> temprano».")}
{P("Paralela 2", "«La reunión trató de los horarios, los salarios y las vacaciones».", PR, 0, {1: "Los tres son sustantivos con su artículo."}, "Tres sustantivos con su artículo.")}"""

    s2 = f"""<p>Estos son los cuatro errores más frecuentes. En cada uno, la reparación consiste en elegir una forma y mantenerla.</p>
<h3>a) Mezclar infinitivos y sustantivos</h3>
{mal_bien("Me gusta leer, nadar y la cocina.", "Me gusta leer, nadar y cocinar.")}
<h3>b) Mezclar tres formas distintas</h3>
{mal_bien("El puesto exige atender a los clientes, la organización de los archivos y que sepas usar Excel.", "El puesto exige atender a los clientes, organizar los archivos y usar Excel.")}
<h3>c) Listas con viñetas desiguales</h3>
<p>En un currículum, en un informe o en unas instrucciones, cada viñeta empieza con la misma forma:</p>
<div class="dos-textos"><div class="texto-breve"><p>✖️</p><ul><li>Atendí la caja registradora</li><li>Responsable del inventario</li><li>Capacitación de empleados nuevos</li></ul></div>
<div class="texto-breve"><p>✔️</p><ul><li>Atendí la caja registradora</li><li>Controlé el inventario</li><li>Capacité a los empleados nuevos</li></ul></div></div>
<h3>d) Comparar elementos de distinta clase</h3>
{mal_bien("Prefiero caminar que el autobús.", "Prefiero caminar a tomar el autobús.")}
<p>Se compara una acción con otra acción. Además, la norma pide <em>preferir algo a otra cosa</em>, no «preferir que».</p>
{P("Repara 1", "«Mis tareas son atender el teléfono, la recepción de paquetes y archivar facturas». ¿Cuál es la versión paralela?", ["Mis tareas son atender el teléfono, la recepción y que archive facturas.", "Mis tareas son atender el teléfono, recibir paquetes y archivar facturas.", "Mis tareas son el teléfono, recibir paquetes y el archivo de facturas."], 1,
   {0: "Sigue mezclando formas.", 2: "Sigue mezclando formas."}, "Tres infinitivos: <strong>atender, recibir, archivar</strong>.")}
{P("Repara 2", "Viñetas de un currículum: «Organicé eventos · Responsable de las redes · Atención a clientes». ¿Cuál es la versión paralela?", ["Organización de eventos · Manejé las redes · Atender a clientes", "Organicé eventos · Las redes · Atendiendo a clientes", "Organicé eventos · Manejé las redes · Atendí a clientes"], 2,
   {0: "Mezcla sustantivo, verbo e infinitivo.", 1: "Mezcla verbo, sustantivo y gerundio."}, "Las tres viñetas empiezan con un verbo en <strong>pretérito</strong>.")}"""

    s3 = f"""<p>Los <strong>correlativos</strong> son nexos que van en pareja. La regla del paralelismo se aplica a lo que viene después de cada parte: la misma forma detrás de cada mitad.</p>
{C.tabla("Pares correlativos con su uso correcto y el error frecuente", ["Par", "✔️ Correcto", "✖️ Error frecuente"],
         [["<em>no solo… sino (también)</em>", "No solo es puntual, sino también cuidadosa.", "No solo es puntual, pero también cuidadosa. (Calco del inglés <em>but also</em>.)"],
          ["<em>no solo… sino que</em> (con verbo conjugado)", "No solo llegó temprano, sino que ayudó a los demás.", "No solo llegó temprano, sino ayudó a los demás."],
          ["<em>tanto… como</em>", "Practica tanto en casa como en el trabajo.", "Practica tanto en casa como el trabajo. (Falta la segunda preposición.)"],
          ["<em>ni… ni</em>", "No llamó ni escribió. / Ni llamó ni escribió.", "Ni llamó o escribió. (Se mezclan dos pares.)"],
          ["<em>o bien… o bien</em>", "Puedes pagar o bien en efectivo o bien con tarjeta.", "Puedes pagar o bien en efectivo o con la tarjeta que tengas."]])}
{C.caja("ojo", "Concordancia con «tanto… como»", "<p>Une dos sujetos, así que el verbo va en plural: «Tanto mi hermano como mi prima <strong>vienen</strong> el sábado».</p>")}
{P("Correlativo 1", "¿Cuál es correcta?", ["No solo llegó temprano, sino ayudó a los demás.", "No solo llegó temprano, pero ayudó a los demás.", "No solo llegó temprano, sino que ayudó a los demás."], 2,
   {0: "Con verbo conjugado detrás falta «que».", 1: "«Pero» es un calco del inglés."}, "Ante un verbo conjugado se usa <strong>sino que</strong>.")}
{P("Correlativo 2", "¿Cuál es correcta?", ["Tanto mi hermano como mi prima vienen el sábado.", "Tanto mi hermano como mi prima viene el sábado.", "Tanto mi hermano y mi prima vienen el sábado."], 0,
   {1: "Son dos sujetos: plural.", 2: "El par es «tanto… como»."}, "Dos sujetos unidos: verbo en <strong>plural</strong>.")}"""

    mod = "".join(f'<p><span class="num-p" aria-hidden="true">{i}</span>{p}</p>' for i, p in enumerate(MODELO, 1))
    plano = "Lo que aprendí después de los cuarenta. " + " ".join(re.sub("<[^>]+>", "", p) for p in MODELO)
    s4 = f"""<p>Lea el discurso en voz alta o escúchelo. Fíjese en el ritmo que crean las series paralelas. Después pulse <strong>Mostrar las series</strong>.</p>
<p>{LE.escuchar(plano, "Escuchar el discurso")} <button type="button" class="btn-sec" id="btn-par" aria-pressed="false">Mostrar las series</button></p>
<div class="articulo lectura-sub" id="modelo-par"><p><strong>Lo que aprendí después de los cuarenta</strong></p>{mod}</div>
<p class="leyenda-partes" id="ley-par"><span class="ley-s">Serie paralela (subrayado continuo)</span><span class="ley-v">Par correlativo (subrayado de puntos)</span></p>
<p class="fuente">Discurso escrito para esta lección; la graduada es un personaje inventado.</p>
<script>(function(){{var b=document.getElementById("btn-par"),t=document.getElementById("modelo-par"),l=document.getElementById("ley-par");b.addEventListener("click",function(){{var on=t.classList.toggle("sub-on");l.classList.toggle("ver",on);b.setAttribute("aria-pressed",on?"true":"false");b.textContent=on?"Ocultar las series":"Mostrar las series";}});}})();</script>
{C.caja("tip", "El paralelismo como recurso", "<p>Fíjese en el párrafo 4. «Llegamos con dudas, trabajamos con constancia y salimos con un diploma» repite la misma estructura tres veces (verbo + <em>con</em> + sustantivo). Esa repetición crea ritmo, resume un camino y deja la frase en la memoria. Es el mismo recurso de la frase atribuida a Julio César: «Llegué, vi, vencí». En la Lección 4.2 lo verá como figura retórica.</p>")}
{P("Modelo 1", "«No sabía cómo organizar un párrafo, cómo resolver una ecuación ni cómo explicar una gráfica». ¿Qué forma se repite?", ["Un sustantivo seguido de un adjetivo", "«cómo» + infinitivo + complemento", "Un verbo conjugado en tiempo pasado"], 1,
   {0: "Mire la palabra que se repite al principio.", 2: "«Organizar», «resolver», «explicar» no están conjugados."}, "Tres veces la misma estructura.")}
{P("Modelo 2", "¿Qué efecto busca la serie «Llegamos…, trabajamos… y salimos…»?", ["Dar datos exactos sobre los resultados del examen", "Presentar una objeción y responderla enseguida", "Resumir un camino con ritmo para que se recuerde"], 2,
   {0: "No da datos.", 1: "No hay objeción."}, "El paralelismo deliberado crea <strong>ritmo</strong> y <strong>énfasis</strong>.")}"""

    s5 = f"""<p>Revisar con control experto significa buscar a propósito los errores que el corrector del navegador no ve, porque cada palabra está bien escrita y lo que falla es la relación entre ellas. Estos son los que más aparecen en el GED:</p>
{C.tabla("Errores de convenciones frecuentes con su corrección y la regla", ["Regla", "✖️ Incorrecto", "✔️ Correcto"],
         [["<em>Haber</em> impersonal va siempre en singular", "Hubieron problemas.<br>Habían muchas personas.", "Hubo problemas.<br>Había muchas personas."],
          ["<em>Se</em> + verbo concuerda con lo que se vende, se busca…", "Se vende apartamentos.<br>Se necesita voluntarios.", "Se venden apartamentos.<br>Se necesitan voluntarios."],
          ["Sujeto lejano: el verbo concuerda con el núcleo, no con la palabra más cercana", "La lista de los documentos están en la página.", "La lista de los documentos está en la página."],
          ["Tiempos coherentes dentro de un mismo relato", "Ayer llego al trabajo y me dijeron que había junta.", "Ayer llegué al trabajo y me dijeron que había junta."],
          ["Género con el ante <em>a</em> tónica: el artículo cambia, el adjetivo no", "El agua está frío.<br>Un área muy amplio.", "El agua está fría.<br>Un área muy amplia."]])}
{P("Convención 1", "¿Cuál es correcta?", ["Hubieron muchos problemas en la mudanza.", "Hubo muchos problemas en la mudanza.", "Habían muchos problemas en la mudanza."], 1,
   {0: "«Haber» impersonal no tiene plural.", 2: "«Haber» impersonal no tiene plural."}, "«Haber» impersonal va en <strong>singular</strong>.")}
{P("Convención 2", "¿Cuál es correcta?", ["El agua del lago está fría.", "El agua del lago está frío.", "La agua del lago está fría."], 0,
   {1: "«Agua» es femenino.", 2: "Ante «a» tónica, el artículo es «el»."}, "«El» por la «a» tónica, pero el adjetivo en <strong>femenino</strong>.")}
{C.caja("tip", "Si tiene con quién practicar", "<p>«Equilibren la oración». Cada uno escribe tres enumeraciones con un elemento roto a propósito. El otro encuentra el elemento y lo repara en voz alta.</p>")}"""

    s6 = f"""<p>Elija una situación (o proponga una suya): un discurso breve para la graduación de un familiar · una presentación de usted mismo para una entrevista de trabajo · una carta de bienvenida para los nuevos vecinos del edificio · un mensaje para animar a alguien que empieza a estudiar.</p>
<p>Escriba un párrafo de 4 a 6 oraciones con al menos <strong>dos series paralelas</strong> y <strong>un par correlativo</strong> (<em>no solo… sino también, tanto… como</em> o <em>ni… ni</em>). Después revíselo con la lista: busque también los errores de la sección 5.</p>
{taller("4-1-2", "Mi párrafo con paralelismo (4 a 6 oraciones)", "… , … y … · No solo…, sino también… · Tanto… como…", 4, 60,
        ["no solo", "sino también", "sino que", "tanto", "como", "ni"],
        ["Tengo al menos dos series y cada una mantiene la misma forma.", "Uso un par correlativo completo y con la misma forma detrás de cada mitad.", "No hay «hubieron», «habían» ni «se vende» con plural.", "El verbo concuerda con el núcleo del sujeto.", "Los tiempos son coherentes en todo el párrafo."])}
<h3>Rúbrica: así se evaluará su párrafo</h3>
{C.tabla("Rúbrica de la estructura paralela: tres criterios en cuatro niveles", ["Criterio", "4 · Excelente", "3 · Bien", "2 · En camino", "1 · Inicial"],
         [["Reconoce la estructura paralela", "Todas sus series mantienen la misma forma", "Una serie con un elemento desigual", "Varias series rotas", "No usa series o están todas rotas"],
          ["Corrige el paralelismo y las convenciones", "Sin errores de paralelismo, concordancia ni tiempos", "Un error aislado", "Dos o tres errores", "Errores frecuentes"],
          ["Aplica el paralelismo con intención", "Las series crean ritmo y énfasis y el correlativo está bien usado", "Series correctas, efecto poco notable", "Series correctas pero forzadas", "Sin intención estilística"]])}
<p><strong>Total:</strong> 12 puntos.</p>"""

    secciones = [("s1", "¿Qué es la estructura paralela?", s1), ("s2", "Cómo se rompe el paralelismo", s2), ("s3", "Los pares correlativos", s3),
                 ("s4", "Texto modelo: el discurso de graduación", s4), ("s5", "Control de las convenciones al revisar", s5), ("s6", "Taller: escriba con paralelismo deliberado", s6)]
    tarea = [("Su párrafo.", "Termine su párrafo del taller y revíselo con la lista y la rúbrica."),
             ("Un currículum.", "Revise un currículum (el suyo o un modelo de internet): compruebe que todas las viñetas de cada puesto empiecen con la misma forma. Reescriba las que no."),
             ("Caza de errores.", "Busque en anuncios, carteles o mensajes dos casos de «se vende apartamentos» o «hubieron». Cópielos en su cuaderno y corríjalos.")]
    quiz = [
        ("¿Qué es la <strong>estructura paralela</strong>?", ["Elementos de una serie con la misma forma gramatical", "Oraciones que tienen exactamente la misma longitud", "Dos oraciones unidas con una conjunción subordinante"], 0, {1: "No se trata del largo.", 2: "Eso es subordinar."}, "La <strong>misma forma</strong> gramatical."),
        ("¿Cuál de estas oraciones tiene el paralelismo <strong>roto</strong>?", ["Me gusta leer, nadar y la cocina.", "Me gusta leer, nadar y cocinar.", "Me gustan la lectura, la natación y la cocina."], 0, {1: "Tres infinitivos.", 2: "Tres sustantivos."}, "Dos infinitivos y un sustantivo."),
        ("¿Cuál repara «El trabajo exige atender clientes, la limpieza y que seas puntual»?", ["El trabajo exige atender clientes, limpiar y ser puntual.", "El trabajo exige atender clientes, la limpieza y ser puntual.", "El trabajo exige clientes, limpiar y que seas puntual."], 0, {1: "Sigue mezclando.", 2: "Sigue mezclando."}, "Tres <strong>infinitivos</strong>."),
        ("En una lista con viñetas, cada elemento debe…", ["empezar con la misma forma gramatical", "tener el mismo número de palabras", "terminar siempre con un punto y coma"], 0, {1: "No hace falta.", 2: "No hace falta."}, "La <strong>misma forma</strong>."),
        ("¿Cuál es la comparación correcta?", ["Prefiero leer a ver la televisión.", "Prefiero leer que la televisión.", "Prefiero la lectura que ver televisión."], 0, {1: "Compara una acción con una cosa.", 2: "Mezcla formas y usa «que»."}, "<strong>Preferir… a</strong>, acción con acción."),
        ("¿Qué va después de «no solo…» en la norma española?", ["sino también", "pero también", "y además de"], 0, {1: "Calco del inglés.", 2: "No forma el par."}, "<strong>Sino también</strong>."),
        ("¿Cuál es correcta?", ["Ayuda tanto en la cocina como en el jardín.", "Ayuda tanto en la cocina como el jardín.", "Ayuda tanto la cocina como en el jardín."], 0, {1: "Falta la segunda preposición.", 2: "Falta la primera preposición."}, "La misma preposición en cada mitad."),
        ("En el discurso modelo, ¿qué estructura se repite en «a leer con atención, a escribir con claridad y a pensar con orden»?", ["a + infinitivo + con + sustantivo", "sustantivo + adjetivo + adverbio", "verbo conjugado + subordinada adjetiva"], 0, {1: "No.", 2: "No."}, "<strong>a + infinitivo + con + sustantivo</strong>."),
        ("¿Cuál es correcta?", ["Había muchas personas en la fila.", "Habían muchas personas en la fila.", "Hubieron muchas personas en la fila."], 0, {1: "«Haber» impersonal no tiene plural.", 2: "«Haber» impersonal no tiene plural."}, "<strong>Había</strong>, en singular."),
        ("¿Cuál es correcta?", ["Se venden apartamentos amueblados.", "Se vende apartamentos amueblados.", "Se venden apartamento amueblados."], 0, {1: "El verbo concuerda con «apartamentos».", 2: "Falta la concordancia."}, "<strong>Se venden</strong> apartamentos."),
        ("«La lista de los documentos ___ en la página». ¿Qué verbo va?", ["está", "están", "estamos"], 0, {1: "El núcleo es «la lista».", 2: "No."}, "El núcleo es <strong>la lista</strong>: singular."),
        ("¿Cuál es correcta?", ["Los niños tenían mucha hambre.", "Los niños tenían mucho hambre.", "Los niños tenían muchos hambre."], 0, {1: "«Hambre» es femenino.", 2: "No."}, "<strong>Mucha hambre</strong>: «hambre» es femenino."),
    ]
    filas = [
        ("Estructura paralela", "Reconozco y reparo las series con formas distintas.", "A veces no veo el elemento roto.", "No noto la diferencia (<a href=\"#s2\">repase la sección 2</a>)."),
        ("Correlativos", "Uso bien «no solo… sino», «tanto… como» y «ni… ni».", "Dudo con «sino que».", "Digo «pero también» (<a href=\"#s3\">repase la sección 3</a>)."),
        ("Convenciones", "Evito «hubieron», «se vende» con plural y los errores de concordancia.", "Se me escapa alguno.", "No los reconozco (<a href=\"#s5\">repase la sección 5</a>)."),
    ]
    cierre = "<p>Ya escribe series paralelas y controla las convenciones que el corrector no ve. En la próxima lección verá la <strong>raya, los paréntesis, el punto y coma</strong> y la ortografía académica.</p>"
    glosario = [("Estructura paralela", "Serie cuyos elementos tienen la misma forma gramatical."), ("Correlativos", "Nexos que van en pareja: no solo… sino, tanto… como, ni… ni."),
                ("Haber impersonal", "«Hay, había, hubo»: siempre en singular."), ("Núcleo del sujeto", "La palabra principal del sujeto, con la que concuerda el verbo.")]
    conexion = ("<p>En la Lección 1.1 unió ideas con subordinadas; en el Nivel 3 practicó la concordancia. Hoy ordena las ideas en serie y revisa como un editor.</p>"
                "<p><strong>Lo que necesita:</strong> su cuaderno y, si quiere, un currículum para revisar.</p>")
    estd = LE.estandares(["L.1.6", "L.1.7", "L.1.2"], base=["W.3"])
    return C.pagina_leccion(N, LE.titulo(N), "Series en equilibrio, convenciones bajo control.", ["Gramática", "Revisión"],
                            ["<strong>Reconocer</strong> la estructura paralela y repararla.", "<strong>Usar</strong> bien los pares correlativos.",
                             "<strong>Aplicar</strong> el paralelismo como recurso de estilo.", "<strong>Corregir</strong> los errores de convenciones que el corrector no ve."],
                            estd, conexion, secciones, tarea, quiz, filas, cierre, ("1-3", LE.titulo("1-3")), glosario, P)


PAR = [("Me gusta leer, nadar y la cocina.", 1, "Mejor: «leer, nadar y cocinar»."), ("Buscamos a una persona responsable, amable y organizada.", 0, "Tres adjetivos."),
       ("Para el examen necesitas descansar, comer bien y que llegues temprano.", 1, "Mejor: «descansar, comer bien y llegar temprano»."), ("Vine a aprender, a practicar y a aprobar.", 0, "Tres veces «a + infinitivo»."),
       ("El curso es corto, gratuito y se puede tomar en línea.", 1, "Mejor: «corto, gratuito y en línea»."), ("La reunión trató de los horarios, los salarios y las vacaciones.", 0, "Tres sustantivos con su artículo."),
       ("Mi hermano trabaja de día, estudia de noche y descansa los domingos.", 0, "Tres verbos en presente con un complemento de tiempo."), ("La receta pide cortar la cebolla, freír el ajo y después la sal.", 1, "Mejor: «cortar la cebolla, freír el ajo y añadir la sal»."),
       ("El apartamento es amplio, luminoso y tiene buena ubicación.", 1, "Mejor: «amplio, luminoso y bien ubicado»."), ("Revisa el informe con calma, con atención y con espíritu crítico.", 0, "Tres veces «con + sustantivo»."),
       ("Sus metas son aprobar el GED, conseguir un mejor empleo y la universidad.", 1, "Mejor: «… y entrar en la universidad»."), ("Ni el frío, ni la lluvia, ni el cansancio lo detuvieron.", 0, "Tres sustantivos con su artículo, cada uno con «ni»."),
       ("La nueva gerente es exigente, justa y le gusta escuchar.", 1, "Mejor: «exigente, justa y dispuesta a escuchar»."), ("Antes de salir, apaga las luces, cierra las ventanas y revisa la estufa.", 0, "Tres imperativos con su complemento.")]
REP = [("«Mis tareas son atender el teléfono, la recepción de paquetes y archivar facturas».", ["Mis tareas son atender el teléfono, recibir paquetes y archivar facturas.", "Mis tareas son atender el teléfono, la recepción y que archive facturas.", "Mis tareas son el teléfono, recibir paquetes y el archivo de facturas."], "Tres infinitivos."),
       ("«Prefiero cocinar en casa que los restaurantes».", ["Prefiero cocinar en casa a comer en restaurantes.", "Prefiero cocinar en casa que comer en los restaurantes.", "Prefiero la cocina en casa que comer en restaurantes."], "Acción frente a acción, con «preferir… a»."),
       ("Viñetas: «Organicé eventos · Responsable de las redes · Atención a clientes».", ["Organicé eventos · Manejé las redes · Atendí a clientes", "Organicé eventos · Las redes · Atendiendo a clientes", "Organización de eventos · Manejé las redes · Atender a clientes"], "Las tres viñetas empiezan con un verbo en pretérito."),
       ("«La clínica ofrece vacunas, consultas y además puedes hacerte análisis».", ["La clínica ofrece vacunas, consultas y análisis.", "La clínica ofrece vacunar, consultas y análisis.", "La clínica ofrece vacunas, consultar y además análisis."], "Tres sustantivos."),
       ("«Para inscribirte necesitas una identificación, comprobante de domicilio y pagar la cuota».", ["Para inscribirte necesitas una identificación, un comprobante de domicilio y el pago de la cuota.", "Para inscribirte necesitas identificarte, un comprobante y el pago de la cuota.", "Para inscribirte necesitas una identificación, comprobar el domicilio y la cuota pagada."], "Tres sustantivos con su artículo."),
       ("«El taller enseña a planificar, la redacción y cómo revisar».", ["El taller enseña a planificar, a redactar y a revisar.", "El taller enseña a planificar, redacción y a revisar.", "El taller enseña la planificación, a redactar y cómo revisar."], "Tres veces «a + infinitivo»."),
       ("«Es mejor hablar claro que las indirectas».", ["Es mejor hablar claro que lanzar indirectas.", "Es mejor hablar claro que con las indirectas.", "Es mejor la claridad que lanzar indirectas."], "Se comparan dos acciones."),
       ("«La empresa busca empleados puntuales, con experiencia y que hablen inglés».", ["La empresa busca empleados puntuales, experimentados y bilingües.", "La empresa busca empleados puntuales, experiencia y que hablen inglés.", "La empresa busca puntualidad, con experiencia y bilingües."], "Tres adjetivos."),
       ("«Sus aficiones son la pesca, cocinar y los crucigramas».", ["Sus aficiones son la pesca, la cocina y los crucigramas.", "Sus aficiones son pescar, la cocina y hacer los crucigramas.", "Sus aficiones son la pesca, cocinar y hacer crucigramas."], "Tres sustantivos con su artículo."),
       ("Instrucciones: «1. Lave las manos · 2. Se secan con toalla · 3. Ponerse los guantes».", ["1. Lávese las manos · 2. Séqueselas con una toalla · 3. Póngase los guantes", "1. Lave las manos · 2. Secado con toalla · 3. Ponerse los guantes", "1. Lavarse las manos · 2. Se secan con toalla · 3. Póngase los guantes"], "Los tres pasos en imperativo de «usted».")]
COR = [["No solo es puntual, sino también cuidadosa.", "No solo es puntual, pero también cuidadosa.", "No solo es puntual, también pero cuidadosa.", "«Pero también» es un calco del inglés."],
       ["No solo llegó temprano, sino que ayudó a los demás.", "No solo llegó temprano, sino ayudó a los demás.", "No solo llegó temprano, pero ayudó a los demás.", "Ante verbo conjugado: «sino que»."],
       ["Practica tanto en casa como en el trabajo.", "Practica tanto en casa como el trabajo.", "Practica tanto en casa y en el trabajo.", "La misma preposición en cada mitad."],
       ["Tanto mi hermano como mi prima vienen el sábado.", "Tanto mi hermano como mi prima viene el sábado.", "Tanto mi hermano y mi prima vienen el sábado.", "Dos sujetos unidos: plural."],
       ["No llamó ni escribió en toda la semana.", "Ni llamó o escribió en toda la semana.", "No llamó ni tampoco que escribiera en la semana.", "«Ni» une dos verbos en la misma forma."],
       ["Puedes pagar o bien en efectivo o bien con tarjeta.", "Puedes pagar o bien en efectivo o con la tarjeta.", "Puedes pagar o bien en efectivo, bien que con tarjeta.", "El par completo, con la misma forma detrás."],
       ["El programa ayuda no solo a los alumnos, sino también a sus familias.", "El programa ayuda no solo a los alumnos, sino también sus familias.", "El programa ayuda no solo a los alumnos, pero también a sus familias.", "«a los alumnos… a sus familias»: la misma preposición."],
       ["La biblioteca abre tanto los sábados como los domingos.", "La biblioteca abre tanto los sábados como en domingo.", "La biblioteca abre tanto los sábados que los domingos.", "«tanto… como» con la misma forma."],
       ["No solo estudia, sino que también trabaja de noche.", "No solo estudia, sino también trabaja de noche.", "No solo estudia, pero también trabaja de noche.", "Verbo conjugado detrás: «sino que también»."]]
CON = [["Hubo muchos problemas en la mudanza.", "Hubieron muchos problemas en la mudanza.", "Habían muchos problemas en la mudanza.", "«Haber» impersonal en singular."],
       ["Se necesitan voluntarios para el sábado.", "Se necesita voluntarios para el sábado.", "Se necesitan voluntario para el sábado.", "Se necesitan / voluntarios: plural."],
       ["La lista de los documentos está en la página.", "La lista de los documentos están en la página.", "Las lista de los documentos está en la página.", "El núcleo es «la lista»."],
       ["El agua del lago está fría.", "El agua del lago está frío.", "La agua del lago está fría.", "«El» por la «a» tónica; el adjetivo, en femenino."],
       ["Ayer llegué al trabajo y me dijeron que había junta.", "Ayer llego al trabajo y me dijeron que había junta.", "Ayer llegué al trabajo y me dicen que había junta.", "Todo el relato en pasado."],
       ["Había muchas personas en la fila.", "Habían muchas personas en la fila.", "Hubieron muchas personas en la fila.", "«Había», siempre en singular."],
       ["Se venden apartamentos amueblados.", "Se vende apartamentos amueblados.", "Se venden apartamento amueblados.", "Lo vendido es plural."],
       ["Va a haber cambios en el horario.", "Van a haber cambios en el horario.", "Va haber cambios en el horario.", "«Haber» impersonal en singular, también con «va a»."],
       ["Los niños tenían mucha hambre.", "Los niños tenían mucho hambre.", "Los niños tenían muchos hambre.", "«Hambre» es femenino: lleva «el» por la «a» tónica, pero «mucha hambre»."],
       ["La caja de herramientas está en el garaje.", "La caja de herramientas están en el garaje.", "La caja de herramienta están en el garaje.", "El núcleo es «la caja»."],
       ["Cuando terminé, guardé el archivo y apagué la computadora.", "Cuando termino, guardé el archivo y apago la computadora.", "Cuando terminé, guardo el archivo y apagué la computadora.", "Los tres verbos en pretérito."],
       ["Se buscan cocineros con experiencia.", "Se busca cocineros con experiencia.", "Se buscan cocinero con experiencia.", "Se buscan / cocineros."]]


def practica():
    m1 = [{"enun": f'<div class="texto-breve"><p>«{p}»</p></div><p><strong>¿Es paralela la serie?</strong></p>', "ops": PR, "ok": k, "enOrden": True,
           "pista": "Lea la parte común con cada elemento por separado: ¿suenan igual?", "exp": f"<strong>{PR[k]}.</strong> {n}"} for p, k, n in PAR]
    m2 = [it(f'<div class="texto-breve"><p>{p}</p></div><p><strong>¿Cuál es la versión paralela?</strong></p>', o, n, "Elija una forma (infinitivo, sustantivo, adjetivo…) y búsquela en los tres elementos.") for p, o, n in REP]
    m3 = [it("<p><strong>Elija la oración correcta.</strong></p>", [a, b, c], n, "¿El par está completo? ¿Hay la misma forma detrás de cada mitad?") for a, b, c, n in COR]
    m4 = [it("<p><strong>Elija la oración correcta.</strong></p>", [a, b, c], n, "Revise «haber» impersonal, «se» + verbo, el núcleo del sujeto, los tiempos y el género.") for a, b, c, n in CON]
    mods = [("paralela", "¿Paralela o rota?", C.om("m1", "Decida si la serie mantiene la misma forma gramatical.") + '<p class="fuente">Oraciones creadas para practicar.</p>'),
            ("repare", "Repare el paralelismo", C.om("m2", "Elija la versión que mantiene la misma forma en toda la serie.")),
            ("correlativos", "Los pares correlativos", C.om("m3", "Elija la oración con el par correlativo bien usado.")),
            ("convenciones", "Control de las convenciones", C.om("m4", "Elija la oración sin errores de concordancia, tiempo o género."))]
    js = (C.js_datos("M1", m1) + C.js_datos("M2", m2) + C.js_datos("M3", m3) + C.js_datos("M4", m4)
          + 'creaBanco("m1", M1);\ncreaBanco("m2", M2);\ncreaBanco("m3", M3);\ncreaBanco("m4", M4);\n')
    return C.pagina_practica(N, LE.titulo(N), "Cuatro actividades · los ejercicios cambian cada vez · dos intentos en cada uno", mods, js)


if __name__ == "__main__":
    LE.construye(N, leccion, practica, horas="Unas 3 a 4 horas")
