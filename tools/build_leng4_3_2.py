# -*- coding: utf-8 -*-
"""LearnGED · Artes del lenguaje (español) · Nivel 4 · Lección 3.2 · Evidencia sólida e inferencias complejas.
Fuente: clases_leng4/clase_3-2.html (GEDparaHispanos) y gramatica/n4-l3-2.html, adaptadas al marco de LearnGED.
El relato «La entrevista» y los fragmentos de la práctica son inventados para la lección.
Uso: python3 tools/build_leng4_3_2.py
"""
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_es as LE
from leng_es import C
from build_leng2_7_1 import taller
from build_leng3_6_1 import it

LE.nivel(4)
N = "3-2"


def D(x): return f'<span class="sb sb-s" data-t="dinero">{x}</span>'
def E(x): return f'<span class="sb sb-v" data-t="edificio">{x}</span>'
def AN(x): return f'<span class="sb sb-a" data-t="ánimo">{x}</span>'


RELATO = ["Ernesto puso el despertador a las cinco, aunque la entrevista era a las diez. " + AN("A las cuatro y media ya estaba despierto") + ". " + AN("Planchó la camisa blanca dos veces") + " y se probó el traje gris, el único que tenía; le quedaba un poco ancho de la cintura, así que lo ajustó con el cinturón en el último agujero.",
          "Sobre la mesa de la cocina seguía " + D("la carta del banco, sin abrir") + ", debajo del frutero. Ernesto la miró un momento y " + D("la empujó un poco más adentro") + ". Revisó la cartera: un billete de veinte dólares y " + D("la tarjeta del tren, recargada con lo justo para ir y volver") + ".",
          "Antes de salir encontró en la puerta un dibujo de su hija: un hombre con corbata y un sol enorme. Debajo, con letras torcidas, decía: «Suerte, papá. " + D("Esta vez sí") + "». Ernesto lo dobló con cuidado y se lo guardó en el bolsillo de dentro del saco.",
          "El edificio de la avenida Michigan " + E("no había cambiado") + ". En la entrada, el guardia levantó la vista del periódico. —" + E("¡Ernesto! Cuánto tiempo") + " —dijo, y le dio la mano. Ernesto sonrió, se dirigió sin dudar hacia el ascensor de la derecha —" + E("el de la izquierda siempre tardaba") + "— y marcó el piso doce.",
          "Frente a la puerta de Recursos Humanos sacó el teléfono. " + D("Había sonado tres veces esa mañana, siempre el mismo número, y no había contestado") + ". Lo apagó, " + AN("respiró hondo, tocó el bolsillo donde llevaba el dibujo") + " y entró."]

T1 = "Doña Elvira abrió la tienda a las seis, como siempre. Pasó un trapo por el mostrador que ya brillaba, ordenó tres veces las latas de sardinas y miró el reloj. A las diez solo había entrado un cliente, que preguntó por una dirección. Al otro lado de la calle, el supermercado nuevo tenía el estacionamiento lleno."
T2 = "Joaquín revisó el informe por cuarta vez. Cambió una coma, la volvió a poner y apagó la computadora a la una de la madrugada. A la mañana siguiente llegó media hora antes que nadie y dejó el informe sobre el escritorio de la directora con una nota: «Por si quiere revisarlo antes de la junta»."
T3 = "En la clínica, la doctora habló despacio y dibujó el corazón en una hoja. Le pidió a Inés que repitiera las instrucciones con sus palabras. Cuando Inés se equivocó en la dosis, la doctora no la corrigió enseguida: le preguntó qué haría si se olvidaba de una pastilla."


def leccion():
    P = C.Practicas()
    s1 = f"""<p>En el Nivel 3 aprendió que una inferencia se apoya en pistas del texto. En el GED, las preguntas más difíciles piden algo más: <strong>juntar varias pistas</strong> que están separadas y llegar a una conclusión que ninguna dice por sí sola. Y después, elegir entre cuatro citas la que mejor la demuestra. Esta lección le enseña a hacer las dos cosas, como un buen investigador: reuniendo toda la evidencia antes de concluir.</p>
{C.tabla("Diferencia entre una inferencia simple y una inferencia compleja", ["", "Inferencia simple (Nivel 3)", "Inferencia compleja (Nivel 4)"],
         [["Base", "Se apoya en una pista.", "Integra varias pistas, a menudo de párrafos distintos."],
          ["Ejemplo", "«Llevaba paraguas» → probablemente llovía.", "«Carta del banco sin abrir» + «dinero justo para el tren» + «Esta vez sí» → lleva tiempo sin trabajo y con problemas de dinero."],
          ["Distancia", "La conclusión está cerca de la pista.", "Ninguna pista sola basta: la conclusión sale de su combinación."]])}
{P("Compleja 1", "¿Qué distingue a una inferencia compleja?", ["Que usa palabras más difíciles que la simple", "Que combina pistas que ninguna dice sola", "Que siempre está en el último párrafo"], 1,
   {0: "No se trata del vocabulario.", 2: "Las pistas pueden estar en cualquier parte."}, "La conclusión sale de la <strong>combinación</strong> de pistas.")}"""

    mod = "".join(f'<p><span class="num-p" aria-hidden="true">{i}</span>{p}</p>' for i, p in enumerate(RELATO, 1))
    plano = "La entrevista. " + " ".join(re.sub("<[^>]+>", "", p) for p in RELATO)
    s2 = f"""<p>El relato nunca dice directamente qué le pasa a Ernesto. Léalo y anote tres cosas que puede inferir. Para cada una, apunte las pistas y el párrafo. Después pulse <strong>Mostrar las pistas</strong> y compare.</p>
<p>{LE.escuchar(plano, "Escuchar el relato")} <button type="button" class="btn-sec" id="btn-32" aria-pressed="false">Mostrar las pistas</button></p>
<div class="articulo lectura-sub" id="relato-32"><p><strong>La entrevista</strong></p>{mod}</div>
<p class="leyenda-partes" id="ley-32"><span class="ley-s">Situación económica (continuo)</span><span class="ley-v">El edificio (puntos)</span><span class="ley-a">Estado de ánimo (rayas)</span></p>
<p class="fuente">Relato escrito para esta lección; los personajes son inventados.</p>
<script>(function(){{var b=document.getElementById("btn-32"),t=document.getElementById("relato-32"),l=document.getElementById("ley-32");b.addEventListener("click",function(){{var on=t.classList.toggle("sub-on");l.classList.toggle("ver",on);b.setAttribute("aria-pressed",on?"true":"false");b.textContent=on?"Ocultar las marcas":"Mostrar las pistas";}});}})();</script>
<details class="transc"><summary>Ver las tres inferencias y sus pistas</summary>
{C.tabla("Tres inferencias complejas sobre el relato con las pistas que las sostienen", ["Inferencia", "Pistas que se combinan (párrafo)"],
         [["Lleva tiempo sin trabajo y tiene problemas de dinero.", "Carta del banco sin abrir que esconde (2) · dinero justo para el tren (2) · «Esta vez sí»: hubo otras entrevistas que fallaron (3) · las llamadas del mismo número que no contesta (5)."],
          ["Conoce bien el edificio: probablemente trabajó allí.", "«No había cambiado» (4) · el guardia lo saluda por su nombre: «Cuánto tiempo» (4) · sabe qué ascensor tarda (4)."],
          ["Está muy nervioso, pero decidido.", "Despierto antes del despertador (1) · plancha la camisa dos veces (1) · respira hondo y toca el dibujo antes de entrar (5)."]])}
</details>
{P("Relato 1", "¿Qué pista del párrafo 3 sugiere que Ernesto ya fue a otras entrevistas sin éxito?", ["«Esta vez sí»", "«un sol enorme»", "«lo dobló con cuidado»"], 0,
   {1: "Es parte del dibujo, no habla de intentos anteriores.", 2: "Muestra cariño, no intentos anteriores."}, "«Esta <strong>vez</strong> sí» supone que otras veces no.")}"""

    s3 = f"""<p>No toda cita sirve igual. Una evidencia es <strong>sólida</strong> cuando cumple tres condiciones; y un análisis es <strong>exhaustivo</strong> cuando tiene en cuenta toda la evidencia, también la que podría ir en contra.</p>
{C.tabla("Condiciones de la evidencia sólida con ejemplos del relato", ["Condición", "Pregunta", "Sólida", "Débil"],
         [["Pertinente", "¿Habla de lo que afirmo?", "«La carta del banco, sin abrir» → para los problemas de dinero.", "«Planchó la camisa blanca» → para los problemas de dinero."],
          ["Específica", "¿Es un detalle concreto del texto?", "«Recargada con lo justo para ir y volver».", "«En el relato se nota que está mal»."],
          ["Suficiente", "¿Alcanza para la conclusión?", "Tres pistas que apuntan a lo mismo.", "Una sola pista ambigua: «el traje le quedaba ancho»."]])}
{C.caja("tip", "Mire también lo que va en contra", "<p>¿Podría Ernesto conocer el edificio porque fue cliente, no empleado? Es posible. Pero que sepa qué ascensor tarda sugiere que lo usó a diario. Un análisis exhaustivo nombra la otra posibilidad y explica por qué la evidencia favorece una de las dos.</p>")}
{P("Sólida 1", "Afirmación: «Ernesto tiene problemas de dinero». ¿Qué evidencia es más sólida?", ["«Se probó el traje gris, el único que tenía»", "«La tarjeta del tren, recargada con lo justo para ir y volver»", "«Planchó la camisa blanca dos veces»"], 1,
   {0: "Sugiere algo, pero es una sola pista menos clara.", 2: "Habla de nervios, no de dinero."}, "Es <strong>pertinente</strong> y <strong>específica</strong>.")}"""

    s4 = f"""<p>Para escribir una inferencia compleja, siga estos pasos:</p>
<ol class="pasos"><li><strong>Reúna</strong> todas las pistas sobre una misma pregunta, aunque estén en párrafos distintos.</li>
<li><strong>Busque</strong> qué tienen en común: ¿a qué conclusión apuntan juntas?</li>
<li><strong>Pruebe</strong> la conclusión: ¿la contradice alguna parte del texto? ¿Hay otra explicación igual de probable?</li>
<li><strong>Escríbala</strong> con su evidencia:</li></ol>
<div class="texto-breve"><p>Se puede inferir que <strong>[conclusión]</strong>. El texto dice que <strong>[pista 1]</strong> (párrafo __) y que <strong>[pista 2]</strong> (párrafo __). Juntas, estas pistas muestran que <strong>[explicación]</strong>.</p></div>
{P("Integrar 1", "«Doña Elvira ordenó tres veces las latas y miró el reloj. A las diez solo había entrado un cliente. Al otro lado de la calle, el supermercado nuevo tenía el estacionamiento lleno». ¿Qué inferencia integra todas las pistas?",
   ["A Elvira le gusta mucho limpiar y ordenar", "Elvira quiere abrir un supermercado propio", "La tienda pierde clientes y Elvira está preocupada"], 2,
   {0: "Deja fuera el cliente único y el supermercado.", 1: "Nada lo indica: va demasiado lejos."}, "Une la tienda vacía, el supermercado lleno y la inquietud.")}"""

    s5 = f"""<p>En el GED, las opciones equivocadas suelen ser de cuatro tipos. Reconocerlas le ahorra tiempo:</p>
{C.tabla("Tipos de opciones incorrectas en preguntas de inferencia", ["Trampa", "Qué hace", "Ejemplo con el relato"],
         [["Va demasiado lejos", "Afirma más de lo que el texto permite.", "«Lo despidieron por ser mal trabajador» (nada lo indica)."],
          ["Es irrelevante", "Es verdad en el texto, pero no responde a la pregunta.", "«Marcó el piso doce» (es cierto, pero no prueba nada sobre su situación)."],
          ["Lo contradice el texto", "Choca con algún detalle.", "«Ernesto no está interesado en el puesto» (se levanta antes de las cinco y plancha dos veces la camisa)."],
          ["Se basa en una sola pista ambigua", "Una pista que admite varias explicaciones.", "«Está enfermo, porque el traje le queda ancho»."]])}
{C.caja("tip", "Si tiene con quién practicar: «Toda la evidencia»", "<p>Una persona lee el relato en voz alta; la otra propone una inferencia. La primera tiene que encontrar en el texto una pista a favor y, si la hay, una en contra.</p>")}
{P("Trampa 1", "Pregunta: ¿qué siente Ernesto antes de entrar? Opción: «Ernesto odia a su antiguo jefe». ¿Qué tipo de trampa es?", ["Es irrelevante", "Va demasiado lejos", "Lo contradice el texto"], 1,
   {0: "No es verdad en el texto: no se habla del jefe.", 2: "Nada lo contradice, pero tampoco lo apoya."}, "Afirma más de lo que el texto permite.")}"""

    s6 = f"""<p>Responda con un párrafo de 5 a 7 oraciones a esta pregunta sobre el relato:</p>
<div class="texto-breve"><p><strong>¿Por qué Ernesto apaga el teléfono antes de entrar, y qué relación tiene eso con la carta del banco?</strong></p></div>
<p>Use la fórmula de la sección 4, apoye su inferencia con al menos dos pistas de párrafos distintos y, para que su análisis sea exhaustivo, mencione otra explicación posible y diga por qué la evidencia favorece la suya.</p>
{taller("4-3-2", "Mi inferencia con toda la evidencia", "Se puede inferir que… El texto dice que… (párrafo …) y que… (párrafo …). Juntas, estas pistas muestran que… Otra explicación sería…, pero…", 5, 90,
        ["se puede inferir", "el texto dice", "juntas", "otra explicación"], ["Uso dos pistas de párrafos distintos.", "Explico cómo las pistas juntas llevan a la conclusión.", "Menciono otra explicación posible.", "Digo por qué la evidencia favorece la mía."])}
<h3>Rúbrica: así se evaluará su párrafo</h3>
{C.tabla("Rúbrica de la inferencia compleja: tres criterios en cuatro niveles", ["Criterio", "4 · Excelente", "3 · Bien", "2 · En camino", "1 · Inicial"],
         [["Evidencia sólida y exhaustiva", "Dos o más citas pertinentes y específicas; considera otra explicación", "Dos citas pertinentes, sin otra explicación", "Una sola cita o citas poco pertinentes", "Sin citas"],
          ["Inferencia compleja", "La conclusión combina pistas de párrafos distintos", "Combina pistas del mismo párrafo", "Se apoya en una sola pista", "Repite lo que dice el texto"],
          ["Integra las pistas en una interpretación", "Explica cómo las pistas juntas llevan a la conclusión", "Enumera las pistas sin explicarlas", "Las pistas no apoyan del todo la conclusión", "Conclusión sin relación con las pistas"]])}
<p><strong>Total:</strong> 12 puntos.</p>"""

    secciones = [("s1", "De una pista a varias", s1), ("s2", "Texto modelo: la entrevista", s2), ("s3", "Qué hace sólida una evidencia", s3),
                 ("s4", "Integrar las pistas", s4), ("s5", "Descartar lo que no sirve", s5), ("s6", "Taller: su inferencia con toda la evidencia", s6)]
    tarea = [("El taller.", "Termine su párrafo y revíselo con la rúbrica."),
             ("Un final coherente.", "Escriba un final de tres o cuatro oraciones para «La entrevista» que sea coherente con todas las pistas del relato."),
             ("Detective de lectura.", "Elija un cuento corto o un capítulo de una novela. Escriba una inferencia sobre un personaje que el texto no diga, con dos pistas de partes distintas.")]
    quiz = [
        ("¿Qué es una <strong>inferencia compleja</strong>?", ["Una conclusión que combina varias pistas del texto", "Una conclusión que repite lo que dice el texto", "Una opinión personal sobre los personajes"], 0, {1: "Eso no es inferir.", 2: "Debe apoyarse en el texto."}, "Integra <strong>varias pistas</strong>."),
        ("¿Qué tres condiciones hacen sólida una evidencia?", ["Pertinente, específica y suficiente", "Larga, conocida y emocionante", "Breve, reciente y fácil de leer"], 0, {1: "No.", 2: "No."}, "Pertinente, específica y suficiente."),
        ("Afirmación: «Ernesto conoce el edificio». ¿Qué evidencia es más sólida?", ["Sabe que el ascensor de la izquierda tarda", "Marcó el piso doce del edificio", "El edificio está en la avenida Michigan"], 0, {1: "Cualquiera puede marcar un piso.", 2: "Es un dato del lugar, no de él."}, "Solo quien lo usó a diario lo sabría."),
        ("«En el relato se nota que está mal». ¿Por qué es una evidencia débil?", ["No es un detalle concreto del texto", "Es demasiado larga", "Está escrita entre comillas"], 0, {1: "La longitud no importa.", 2: "Las comillas no importan."}, "No es <strong>específica</strong>."),
        ("¿Qué hace un análisis <strong>exhaustivo</strong>?", ["Tiene en cuenta también la evidencia en contra", "Copia todas las oraciones del texto", "Usa una sola pista muy clara"], 0, {1: "Copiar no es analizar.", 2: "Una pista no basta."}, "Considera toda la evidencia."),
        ("«Está enfermo, porque el traje le queda ancho». ¿Qué trampa es?", ["Se basa en una sola pista ambigua", "Es irrelevante", "La contradice el texto"], 0, {1: "Sí habla de Ernesto.", 2: "Nada la contradice directamente."}, "Una pista que admite varias explicaciones."),
        ("Pregunta sobre la situación de Ernesto. Opción: «Marcó el piso doce». ¿Qué trampa es?", ["Es irrelevante", "Va demasiado lejos", "Se basa en una pista ambigua"], 0, {1: "No afirma nada exagerado.", 2: "No es una conclusión."}, "Es cierto, pero no responde."),
        ("«Ernesto no está interesado en el puesto». ¿Qué trampa es?", ["La contradice el texto", "Es irrelevante", "Va demasiado lejos"], 0, {1: "Sí responde a algo.", 2: "Más que exagerar, choca con los detalles."}, "Se levanta temprano y plancha dos veces la camisa."),
        ("¿Cuál es el primer paso para escribir una inferencia compleja?", ["Reunir todas las pistas sobre una misma pregunta", "Escribir la conclusión sin mirar el texto", "Buscar la palabra más difícil del texto"], 0, {1: "Primero van las pistas.", 2: "No."}, "<strong>Reunir</strong> las pistas."),
        ("«Joaquín revisó el informe por cuarta vez y llegó media hora antes con una nota para la directora». ¿Qué inferencia integra las pistas?", ["Quiere causar buena impresión con el informe", "No sabe usar la computadora", "Quiere que la directora lo haga por él"], 0, {1: "Nada lo indica.", 2: "Lo contradice la nota."}, "Revisiones, madrugón y nota apuntan a lo mismo."),
        ("En una buena inferencia, ¿dónde suelen estar las pistas?", ["En párrafos distintos del texto", "Siempre en la misma oración", "Solo en el título del texto"], 0, {1: "Eso sería una inferencia simple.", 2: "No."}, "A menudo en <strong>párrafos distintos</strong>."),
        ("¿Por qué conviene nombrar otra explicación posible en el ensayo?", ["Muestra que se consideró toda la evidencia", "Hace el párrafo más largo", "Demuestra que el texto está mal escrito"], 0, {1: "La longitud no es el objetivo.", 2: "No."}, "Hace el análisis <strong>exhaustivo</strong>."),
    ]
    filas = [
        ("Inferencia compleja", "Combino pistas de párrafos distintos.", "Combino pistas cercanas.", "Me apoyo en una sola pista (<a href=\"#s1\">repase la sección 1</a>)."),
        ("Evidencia sólida", "Elijo la cita pertinente, específica y suficiente.", "Elijo una cita pertinente, pero vaga.", "Elijo citas que no prueban la idea (<a href=\"#s3\">repase la sección 3</a>)."),
        ("Descartar trampas", "Nombro el tipo de cada opción errada.", "Descarto, pero no sé por qué.", "Caigo en las trampas (<a href=\"#s5\">repase la sección 5</a>)."),
    ]
    cierre = "<p>Ya integra varias pistas y elige la evidencia más sólida. En la próxima lección verá el <strong>resumen objetivo</strong> y qué hacer cuando el texto deja algo sin resolver.</p>"
    glosario = [("Inferencia compleja", "Conclusión que combina varias pistas que ninguna dice sola."), ("Evidencia pertinente", "La que habla de lo que se afirma."),
                ("Evidencia específica", "Un detalle concreto del texto."), ("Evidencia suficiente", "La que alcanza para la conclusión."),
                ("Análisis exhaustivo", "El que tiene en cuenta toda la evidencia, también la que va en contra.")]
    conexion = ("<p>En la Lección 3.3 del Nivel 3 hizo inferencias con evidencia. Hoy junta pistas de párrafos distintos y aprende a reconocer las trampas de las preguntas de inferencia del GED.</p>"
                "<p><strong>Lo que necesita:</strong> su cuaderno y un lápiz para anotar las pistas.</p>")
    estd = LE.estandares(["R.2.8", "R.8.3"], base=["R.2.3", "R.8.2"])
    return C.pagina_leccion(N, LE.titulo(N), "Toda la evidencia antes de concluir.", ["Comprensión crítica", "Inferencia"],
                            ["<strong>Integrar</strong> pistas de partes distintas en una inferencia compleja.", "<strong>Elegir</strong> la evidencia más sólida: pertinente, específica y suficiente.",
                             "<strong>Considerar</strong> otras explicaciones posibles.", "<strong>Reconocer</strong> las cuatro trampas de las preguntas de inferencia."],
                            estd, conexion, secciones, tarea, quiz, filas, cierre, ("3-3", LE.titulo("3-3")), glosario, P)


SOL = [(T1, "Afirmación: «A la tienda le va mal». ¿Qué evidencia es más sólida?", ["«A las diez solo había entrado un cliente, que preguntó por una dirección»", "«Abrió la tienda a las seis, como siempre, y pasó un trapo por el mostrador»", "«Pasó un trapo por el mostrador que ya brillaba y ordenó las latas»"], "Pertinente y específica: casi no hay clientes."),
       (T1, "Afirmación: «Elvira está inquieta». ¿Qué evidencia es más sólida?", ["«Ordenó tres veces las latas de sardinas y miró el reloj»", "«Abrió la tienda a las seis de la mañana, como siempre»", "«El supermercado nuevo tenía el estacionamiento lleno»"], "Repetir tareas sin necesidad muestra inquietud."),
       (T1, "Afirmación: «El supermercado le quita clientes a la tienda». ¿Qué evidencia es más sólida?", ["El contraste entre el único cliente y el estacionamiento lleno", "«Ordenó tres veces las latas de sardinas y miró el reloj»", "«Un cliente entró a la tienda a preguntar por una dirección»"], "Dos pistas que, juntas, sostienen la afirmación."),
       (T2, "Afirmación: «Joaquín es muy exigente consigo mismo». ¿Qué evidencia es más sólida?", ["«Revisó el informe por cuarta vez. Cambió una coma, la volvió a poner»", "«Apagó la computadora a la una de la madrugada»", "«Dejó el informe sobre el escritorio de la directora»"], "Revisar cuatro veces y dudar de una coma."),
       (T2, "Afirmación: «A Joaquín le importa la opinión de la directora». ¿Qué evidencia es más sólida?", ["La nota «Por si quiere revisarlo antes de la junta»", "«Cambió una coma y apagó la computadora»", "«Apagó la computadora a la una de la madrugada»"], "Escribe pensando en lo que ella necesita antes de la junta."),
       (T3, "Afirmación: «La doctora quiere asegurarse de que Inés entienda». ¿Qué evidencia es más sólida?", ["«Le pidió a Inés que repitiera las instrucciones con sus palabras»", "«En la clínica, la doctora habló despacio con Inés»", "«Dibujó el corazón en una hoja para explicarlo»"], "Pedir que repita con sus palabras comprueba la comprensión. El dibujo ayuda, pero no lo comprueba."),
       (T3, "Afirmación: «La doctora enseña sin humillar». ¿Qué evidencia es más sólida?", ["«La doctora no la corrigió enseguida: le preguntó qué haría…»", "«La doctora habló despacio y dibujó el corazón en una hoja»", "«Inés se equivocó en la dosis de las pastillas»"], "Ante el error, pregunta en lugar de corregir."),
       ("Los registros del refugio muestran que en enero llegaron 40 personas por noche; en marzo, 25; en mayo, 12. La directora explicó que el refugio solo abre los meses de frío.", "Afirmación: «El refugio cierra en los meses cálidos». ¿Qué evidencia es más sólida?", ["«La directora explicó que el refugio solo abre los meses de frío»", "«En mayo llegaron 12 personas por noche»", "«En enero llegaron 40 personas por noche»"], "La cifra de mayo sugiere, pero la declaración lo dice directamente.")]
INF = [(T1, ["La tienda pierde clientes por el supermercado y Elvira está preocupada", "Elvira está pensando en abrir un supermercado propio", "A Elvira le gusta mucho limpiar y ordenar su tienda"], "Une la tienda vacía, el supermercado lleno y la inquietud."),
       (T2, ["Joaquín está ansioso por causar buena impresión con el informe", "Joaquín es nuevo en la empresa y no sabe usar la computadora", "Joaquín quiere que la directora haga el informe por él"], "Revisiones, madrugón y nota apuntan a lo mismo."),
       (T3, ["La doctora quiere que Inés aprenda a cuidarse sola en casa", "La doctora no sabe explicar bien los tratamientos", "Inés no quiere seguir las indicaciones de la doctora"], "Explicar, comprobar y preguntar qué haría sola."),
       ("Carmen guardó en una caja las cartas, las fotos y la bufanda de lana. La puso en lo alto del armario, donde no la viera. Pero no la tiró.", ["Quiere dejar atrás una pérdida, pero no olvidarla del todo", "Está ordenando el armario para mudarse de casa", "Quiere regalar esas cosas a otra persona pronto"], "Guardar lejos, pero no tirar."),
       ("El niño dejó de pedir que lo llevaran al parque. Ya no invitaba amigos. Cuando sonaba el teléfono de su madre, se tapaba los oídos. La maestra dice que en clase se sienta solo.", ["Algo lo hace sentir mal y se está aislando", "Prefiere los videojuegos a jugar en el parque", "Tiene una enfermedad en los oídos"], "Varias conductas apuntan al aislamiento; ninguna sola basta."),
       ("Las ventas de paraguas subieron en abril. Ese mes, la estación meteorológica registró lluvia en 22 días, el doble que el año anterior.", ["La lluvia probablemente aumentó la venta de paraguas", "Los paraguas vendidos causaron que lloviera más", "Las tiendas bajaron el precio de los paraguas"], "Relación probable entre los dos datos; el texto no da precios."),
       ("La señora Ruiz saluda a todos en el ascensor por su nombre, sabe qué vecino trabaja de noche y le guarda los paquetes al del quinto cuando no está.", ["Conoce bien a sus vecinos y se preocupa por ellos", "Es la administradora oficial del edificio", "No tiene nada que hacer durante el día"], "Las tres pistas apuntan a cercanía y cuidado; la segunda opción va demasiado lejos."),
       ("El abuelo pidió que pusieran en su cuarto la foto del barco en que llegó. Se pasaba las tardes mirando el mapa de su isla. Una noche le preguntó a su nieta si «allá» seguirían los mangos.", ["Extraña su tierra natal", "Quiere comprar un barco", "Le encantan los mangos"], "Foto del barco, mapa y pregunta: nostalgia.")]
TR = ["Va demasiado lejos", "Es irrelevante", "La contradice el texto", "Se basa en una sola pista ambigua"]
DES = [(T1, "Pregunta: ¿qué siente Elvira? Opción: <strong>«Elvira odia al dueño del supermercado»</strong>.", 0, "Nada en el texto habla de odio ni del dueño."),
       (T1, "Pregunta: ¿cómo le va a la tienda? Opción: <strong>«Las latas eran de sardinas»</strong>.", 1, "Es cierto, pero no responde a la pregunta."),
       (T1, "Pregunta: ¿cómo le va a la tienda? Opción: <strong>«La tienda de Elvira estaba llena de clientes»</strong>.", 2, "Solo había entrado un cliente."),
       (T2, "Pregunta: ¿cómo está Joaquín? Opción: <strong>«Joaquín está enfermo, porque se acostó tarde»</strong>.", 3, "Acostarse tarde admite muchas explicaciones."),
       (T2, "Pregunta: ¿qué quiere Joaquín? Opción: <strong>«Joaquín quiere quitarle el puesto a la directora»</strong>.", 0, "El texto no da pie a esa conclusión."),
       (T2, "Pregunta: ¿qué actitud tiene Joaquín? Opción: <strong>«A Joaquín no le importa el informe»</strong>.", 2, "Lo revisó cuatro veces."),
       (T3, "Pregunta: ¿cómo enseña la doctora? Opción: <strong>«Inés fue a la clínica»</strong>.", 1, "Es cierto, pero no dice nada sobre cómo enseña."),
       (T3, "Pregunta: ¿cómo es la doctora? Opción: <strong>«La doctora es la mejor del país»</strong>.", 0, "Exagera: el texto solo muestra cómo trata a Inés."),
       (T3, "Pregunta: ¿cómo reacciona la doctora al error? Opción: <strong>«La doctora corrigió a Inés con dureza»</strong>.", 2, "No la corrigió enseguida: le hizo una pregunta."),
       ("Marcos llegó con los zapatos mojados.", "Pregunta: ¿por dónde vino Marcos? Opción: <strong>«Marcos cruzó un río para llegar»</strong>.", 3, "Una sola pista que admite muchas explicaciones (lluvia, un charco…).")]


def tb(t, q): return f'<div class="texto-breve"><p>{t}</p></div><p><strong>{q}</strong></p>'


def practica():
    m1 = [it(tb(t, q), o, e, "¿Habla de lo que se afirma? ¿Es un detalle concreto? ¿Alcanza para la conclusión?") for t, q, o, e in SOL]
    m2 = [it(tb(t, "¿Qué inferencia está mejor apoyada?"), o, e, "Elija la que use todas las pistas, sin ir más lejos de lo que permite el texto.") for t, o, e in INF]
    m3 = [{"enun": tb(t, q) + "<p><strong>¿Por qué es incorrecta la opción?</strong></p>", "ops": TR, "ok": k, "enOrden": True,
           "pista": "¿Exagera?, ¿es cierta pero no responde?, ¿choca con un detalle?, ¿depende de una sola pista?", "exp": e} for t, q, k, e in DES]
    mods = [("solida", "La evidencia más sólida", C.om("m1", "Lea el fragmento y elija la evidencia más sólida para la afirmación.") + '<p class="fuente">Fragmentos y personajes creados para esta lección.</p>'),
            ("inferencia", "La inferencia mejor apoyada", C.om("m2", "Elija la inferencia que integra mejor las pistas.")),
            ("descarta", "Descarte lo que no sirve", C.om("m3", "Diga qué tipo de trampa es la opción en negrita."))]
    js = C.js_datos("M1", m1) + C.js_datos("M2", m2) + C.js_datos("M3", m3) + 'creaBanco("m1", M1);\ncreaBanco("m2", M2);\ncreaBanco("m3", M3);\n'
    return C.pagina_practica(N, LE.titulo(N), "Tres actividades · los ejercicios cambian cada vez · dos intentos en cada uno", mods, js)


if __name__ == "__main__":
    LE.construye(N, leccion, practica, horas="Unas 3 a 4 horas")
