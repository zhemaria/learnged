# -*- coding: utf-8 -*-
"""LearnGED · Artes del lenguaje (español) · Nivel 4 · Lección 2.3 · Connotación, matices y la palabra precisa.
Fuente: clases_leng4/clase_2-3.html (GEDparaHispanos) y gramatica/n4-l2-3.html, adaptadas al marco de LearnGED.
Las noticias y los periódicos del texto modelo son inventados para la lección.
Uso: python3 tools/build_leng4_2_3.py
"""
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_es as LE
from leng_es import C
from build_leng2_7_1 import taller
from build_leng3_6_1 import it

LE.nivel(4)
N = "2-3"


def fv(x): return f'<span class="sb sb-v" data-t="favorable">{x}</span>'
def de(x): return f'<span class="sb sb-a" data-t="desfavorable">{x}</span>'


VA = f"Unos 300 vecinos se {fv('reunieron')} el sábado frente al ayuntamiento para {fv('reclamar')} que se congelen los alquileres. Los {fv('organizadores')} {fv('explicaron')} que muchas familias destinan más de la mitad de su sueldo a la renta. La {fv('concentración')} terminó a las dos de la tarde."
VB = f"Unos 300 inquilinos {de('invadieron')} el sábado la plaza del ayuntamiento para {de('exigir')} que se congelen los alquileres. Los {de('cabecillas')} {de('alegaron')} que muchas familias destinan más de la mitad de su sueldo a la renta. El {de('alboroto')} terminó a las dos de la tarde."
ESCALAS = [["molesto", "enojado", "furioso", "fuera de sí"], ["inquieto", "preocupado", "angustiado", "desesperado"],
           ["aceptar", "gustar", "encantar", "adorar"], ["frugal", "ahorrativo", "tacaño", "avaro"]]


def escala(ws): return '<ol class="escala" aria-label="De menor a mayor intensidad">' + "".join(f"<li>{w}</li>" for w in ws) + "</ol>"


def leccion():
    P = C.Practicas()
    s1 = f"""<p>Dos palabras pueden nombrar lo mismo y, sin embargo, decir cosas distintas. No es igual llamar a alguien <em>ahorrativo</em> que <em>tacaño</em>, ni hablar de <em>manifestantes</em> que de una <em>turba</em>. En la lección anterior vio cómo el eufemismo suaviza; en esta verá que cada palabra lleva una carga y que los autores la eligen a propósito. Saber verla le protege de los textos que quieren convencerle sin que lo note; saber usarla hace su escritura más precisa.</p>
<p>La <strong>denotación</strong> es el significado básico de una palabra, el que da el diccionario. La <strong>connotación</strong> es lo que la palabra sugiere además: emociones, valoraciones, recuerdos.</p>
{C.tabla("Cuatro palabras con la misma denotación y distinta connotación", ["Palabra", "Lo que sugiere"],
         [["hogar", "Calor, familia, afecto."], ["vivienda", "Neutro, técnico: se usa en leyes y estadísticas."], ["casa", "Neutro, de uso diario."], ["casucha", "Pobreza, descuido, desprecio."]])}
<p>Las cuatro denotan lo mismo: <em>lugar donde vive alguien</em>.</p>
{C.caja("tip", "De dónde sale la connotación", "<p>De los <strong>sufijos</strong> (<em>casucha, librito, gentuza</em>), del <strong>registro</strong> (<em>vivienda</em> suena oficial; <em>cuchitril</em>, despectivo), de la <strong>experiencia compartida</strong> (<em>hogar</em> evoca familia) y del <strong>contexto</strong>: la misma palabra puede cambiar de carga según la frase.</p>")}
{P("Connotación 1", "«Alquilaron una <strong>casucha</strong> a las afueras». ¿Qué connotación tiene la palabra?", ["Positiva", "Neutra", "Negativa"], 2,
   {0: "Fíjese en el sufijo.", 1: "Fíjese en el sufijo."}, "El sufijo <strong>-ucha</strong> desprecia.")}"""

    s2 = f"""<p>Muchas ideas tienen tres versiones: una que elogia, una que describe y una que critica. Quien escribe elige cuál usar, y con esa elección ya está opinando.</p>
{C.tabla("La misma cualidad con connotación positiva, neutra y negativa", ["Positiva", "Neutra", "Negativa"],
         [["ahorrativo", "que gasta poco", "tacaño"], ["firme · decidido", "que no cambia de opinión", "terco · cabezón"], ["curioso", "que pregunta mucho", "entrometido"],
          ["esbelto", "delgado", "flacucho"], ["aroma", "olor", "peste · hedor"], ["defensor", "partidario", "fanático"]])}
{P("Carga 1", "Quiere describir de forma <strong>neutra</strong> a alguien que apoya a un partido. ¿Qué palabra elige?", ["fanático", "partidario", "defensor"], 1,
   {0: "Sugiere exceso: es negativa.", 2: "Elogia: es positiva."}, "<strong>Partidario</strong> describe sin valorar.")}
{P("Carga 2", "«Mi vecino es un <strong>entrometido</strong>». ¿Qué opina quien habla?", ["Que el vecino pregunta demasiado", "Que el vecino es muy inteligente", "Que el vecino ayuda a todos"], 0,
   {1: "La palabra critica.", 2: "La palabra critica."}, "<strong>Entrometido</strong> es la versión negativa de <em>curioso</em>.")}"""

    s3 = f"""<p>Otras palabras se diferencian por su <strong>intensidad</strong>: dicen lo mismo con más o menos fuerza. Elegir mal el grado exagera o quita importancia. Cada escala va de menor a mayor:</p>
{"".join(escala(e) for e in ESCALAS)}
<p>La última escala combina las dos cosas: de izquierda a derecha aumenta la intensidad y la valoración pasa de positiva a negativa.</p>
{C.caja("tip", "En el GED", "<p>Hay preguntas que piden la palabra que mejor expresa la actitud del autor o de un personaje. Si el texto dice que el personaje «estaba algo inquieto», no elija «desesperado»: el texto no da para tanto. La intensidad también es evidencia.</p>")}
{P("Escala 1", "Un informe dice que las ventas «bajaron ligeramente». ¿Qué titular <strong>exagera</strong>?", ["«Leve descenso de las ventas»", "«Las ventas bajan un poco»", "«Las ventas se desploman»"], 2,
   {0: "«Leve» es fiel al informe.", 1: "«Un poco» es fiel al informe."}, "<strong>Desplomarse</strong> es una caída brusca.")}"""

    plano = "Versión A, La Voz del Barrio. " + re.sub("<[^>]+>", "", VA) + " Versión B, El Diario Puntual. " + re.sub("<[^>]+>", "", VB)
    s4 = f"""<p>Dos periódicos inventados cuentan el mismo hecho, también inventado. Los datos son idénticos; las palabras, no. Léalas y decida cuál favorece a los vecinos y cuál los desacredita. Después pulse <strong>Mostrar las palabras con carga</strong>.</p>
<p>{LE.escuchar(plano, "Escuchar las dos versiones")} <button type="button" class="btn-sec" id="btn-23" aria-pressed="false">Mostrar las palabras con carga</button></p>
<div class="articulo lectura-sub dos-versiones" id="versiones"><div><p><strong>Versión A · <em>La Voz del Barrio</em></strong></p><p>{VA}</p></div><div><p><strong>Versión B · <em>El Diario Puntual</em></strong></p><p>{VB}</p></div></div>
<p class="leyenda-partes" id="ley-23"><span class="ley-v">Connotación favorable (subrayado de puntos)</span><span class="ley-a">Connotación desfavorable (subrayado de rayas)</span></p>
<p class="fuente">Noticias, periódicos y datos de ejemplo, creados para esta lección.</p>
<script>(function(){{var b=document.getElementById("btn-23"),t=document.getElementById("versiones"),l=document.getElementById("ley-23");b.addEventListener("click",function(){{var on=t.classList.toggle("sub-on");l.classList.toggle("ver",on);b.setAttribute("aria-pressed",on?"true":"false");b.textContent=on?"Ocultar las marcas":"Mostrar las palabras con carga";}});}})();</script>
{C.caja("tip", "Lo que cambia y lo que no", "<p>Las cifras, la fecha, el lugar y la petición son iguales. Cambian los verbos (<em>reunirse</em> frente a <em>invadir</em>; <em>explicar</em> frente a <em>alegar</em>) y los sustantivos (<em>organizadores</em> frente a <em>cabecillas</em>, que se usa para los jefes de una banda). Ninguna versión miente en los datos, pero cada una inclina al lector. Por eso, al leer, <strong>separe los hechos de las palabras que los juzgan</strong>.</p>")}
{P("Versiones 1", "¿Qué versión desacredita a los vecinos?", ["La A, porque dice que se reunieron frente al ayuntamiento", "Las dos por igual, porque dan los mismos datos", "La B, porque usa «invadieron», «cabecillas» y «alboroto»"], 2,
   {0: "«Reunirse» es neutro o favorable.", 1: "Los datos son iguales, pero las palabras no."}, "Las palabras de la B los presentan como un grupo desordenado.")}
{P("Versiones 2", "¿Qué es igual en las dos versiones?", ["Los verbos que describen lo que hicieron", "Las cifras, la fecha, el lugar y la petición", "La forma de llamar a los que hablaron"], 1,
   {0: "Los verbos cambian: «se reunieron» frente a «invadieron».", 2: "«Organizadores» frente a «cabecillas»."}, "Los <strong>hechos</strong> son iguales; la carga, no.")}"""

    s5 = f"""<p>Escribir con precisión es elegir la palabra que dice exactamente lo que quiere, ni más ni menos. Dos hábitos ayudan.</p>
<h3>a) Cambiar las palabras comodín</h3>
<p>Las palabras comodín (<em>cosa, tema, hacer, poner, decir, tener</em>) sirven para todo y por eso no dicen casi nada:</p>
{C.tabla("Palabras comodín y alternativas precisas", ["En lugar de…", "Escriba…"],
         [["hacer un informe", "redactar un informe"], ["poner una queja", "presentar una queja"], ["decir una opinión", "expresar una opinión"],
          ["el tema del dinero", "la falta de dinero · el costo · el presupuesto"], ["una cosa importante", "un requisito · un problema · una ventaja (según lo que sea)"]])}
<h3>b) Elegir bien el verbo para citar a un autor</h3>
<p>En el ensayo del GED tendrá que contar lo que dice cada texto. «El autor dice» es correcto, pero cada uno de estos verbos añade un matiz distinto, y elegir uno es ya una interpretación:</p>
{C.tabla("Verbos para atribuir ideas a un autor y su matiz", ["Verbo", "Matiz"],
         [["afirma · sostiene", "Lo presenta como verdad, con firmeza."], ["sugiere · insinúa", "Lo da a entender sin decirlo del todo."],
          ["reconoce · admite", "Acepta algo que no favorece su postura."], ["refuta", "Demuestra que una idea contraria es falsa."],
          ["alega", "Lo presenta como argumento; a veces deja ver que quien escribe duda de él."], ["advierte", "Avisa de un peligro o de un problema."]])}
{C.caja("tip", "Si tiene con quién practicar: «La palabra justa»", "<p>Una persona elige a alguien o un lugar que los dos conozcan y lo describe en una oración con palabras positivas; la otra repite la misma oración cambiando solo las palabras con carga para que suene negativa.</p>")}
{P("Precisión 1", "El autor acepta que su propuesta es cara, aunque la defiende. «El autor ___ que es cara».", ["sostiene", "reconoce", "refuta"], 1,
   {0: "Sostener es afirmar con firmeza su postura.", 2: "Refutar es demostrar que algo es falso."}, "<strong>Reconocer</strong>: admitir algo que no le favorece.")}
{P("Precisión 2", "«Tengo que ___ una queja en la oficina de vivienda».", ["hacer", "tener", "presentar"], 2,
   {0: "Es un comodín.", 1: "Es un comodín."}, "Una queja se <strong>presenta</strong>.")}"""

    s6 = f"""<p>Lea esta descripción neutra, escrita para la lección:</p>
<div class="texto-breve"><p>El nuevo gerente llegó en marzo. Cambió los horarios de todos los turnos, revisa cada informe antes de aprobarlo y habla poco con los empleados. Este mes, la tienda vendió un 10&nbsp;% más que el año pasado.</p></div>
<p>Escriba dos versiones con los mismos hechos: una en la que el gerente quede bien y otra en la que quede mal. <strong>Cambie solo las palabras con carga; no cambie los datos.</strong> Al final, en una oración, explique qué palabras cambió y por qué.</p>
{taller("4-2-3", "Dos versiones del gerente", "Versión favorable: El nuevo gerente… Versión desfavorable: El nuevo gerente… Cambié… porque…", 6, 90,
        ["meticuloso", "reservado", "reorganizó", "desconfiado", "porque"], ["Mantengo todos los datos (marzo, los turnos, los informes, el 10 %).", "Cada palabra con carga tiene la valoración que busco.", "Las dos versiones suenan claramente distintas.", "Explico qué cambié y por qué."])}
<h3>Rúbrica: así se evaluará su trabajo</h3>
{C.tabla("Rúbrica de la connotación: tres criterios en cuatro niveles", ["Criterio", "4 · Excelente", "3 · Bien", "2 · En camino", "1 · Inicial"],
         [["Respeta los hechos", "Mantiene todos los datos y cambia solo la carga", "Cambia algún dato sin querer", "Mezcla datos y valoraciones", "Cambia los hechos"],
          ["Elige la palabra precisa", "Cada palabra elegida tiene la carga y la intensidad buscadas", "Alguna palabra queda neutra", "Las versiones se parecen mucho", "Sin diferencia de tono"],
          ["Reflexiona", "Explica con claridad qué cambió y por qué", "Explica sin detalle", "Explicación vaga", "Sin explicación"]])}
<p><strong>Total:</strong> 12 puntos.</p>"""

    secciones = [("s1", "Lo que la palabra dice y lo que sugiere", s1), ("s2", "Positiva, neutra o negativa", s2), ("s3", "Escalas de intensidad", s3),
                 ("s4", "Texto modelo: una noticia, dos versiones", s4), ("s5", "La palabra precisa", s5), ("s6", "Taller: cambie el tono de un texto", s6)]
    tarea = [("El taller.", "Termine sus dos versiones y revíselas con la rúbrica."),
             ("Dos medios.", "Busque la misma noticia en dos periódicos o canales distintos. Anote tres palabras que uno usa y el otro no, y diga qué connotación tiene cada una."),
             ("Escalas propias.", "Escriba tres escalas de cuatro palabras (por ejemplo, de <em>contento</em> a <em>eufórico</em>, o de <em>frío</em> a <em>helado</em>).")]
    quiz = [
        ("¿Qué es la <strong>connotación</strong>?", ["Lo que una palabra sugiere además de su significado básico", "El significado básico que da cualquier diccionario", "El origen de la palabra en otra lengua"], 0, {1: "Eso es la denotación.", 2: "Eso es la etimología."}, "Lo que la palabra <strong>sugiere</strong>."),
        ("¿Qué palabra tiene connotación positiva?", ["hogar", "vivienda", "casucha"], 0, {1: "Es neutra, técnica.", 2: "Es despectiva."}, "<strong>Hogar</strong> evoca familia."),
        ("«Del basurero salía una <strong>peste</strong> insoportable». La palabra es…", ["negativa", "neutra", "positiva"], 0, {1: "Lo neutro sería «olor».", 2: "Lo positivo sería «aroma»."}, "<strong>Negativa</strong>."),
        ("¿Cuál es la versión neutra de <em>terco</em> y <em>decidido</em>?", ["que no cambia de opinión", "cabezón", "firme"], 0, {1: "Es negativa.", 2: "Es positiva."}, "Describe sin valorar."),
        ("¿Cuál es la palabra más intensa?", ["fuera de sí", "enojado", "molesto"], 0, {1: "Es un grado intermedio.", 2: "Es el grado más bajo."}, "molesto → enojado → furioso → fuera de sí."),
        ("El texto dice que el personaje «estaba algo inquieto». ¿Qué lo describe mejor?", ["Un poco preocupado", "Totalmente desesperado", "Fuera de sí por el miedo"], 0, {1: "Exagera.", 2: "Exagera."}, "«Algo inquieto» marca poca intensidad."),
        ("En la escala <em>frugal → ahorrativo → tacaño → avaro</em>, ¿qué cambia además de la intensidad?", ["La valoración, de positiva a negativa", "El número de sílabas de las palabras", "Nada: todas significan lo mismo"], 0, {1: "No importa.", 2: "Cambian la fuerza y la valoración."}, "Se vuelve <strong>negativa</strong>."),
        ("En el texto modelo, ¿qué palabra de la versión B sugiere que los que hablaron eran jefes de una banda?", ["cabecillas", "inquilinos", "plaza"], 0, {1: "Es neutra.", 2: "Es un lugar."}, "<strong>Cabecillas</strong>."),
        ("Al leer dos versiones de una noticia, ¿qué conviene hacer?", ["Separar los hechos de las palabras que los juzgan", "Creer la versión que use palabras más fuertes", "Quedarse con la que se publicó primero"], 0, {1: "La fuerza no es evidencia.", 2: "La fecha no decide."}, "Separar <strong>hechos</strong> y <strong>valoraciones</strong>."),
        ("¿Cuál es una palabra comodín?", ["cosa", "requisito", "presupuesto"], 0, {1: "Es precisa.", 2: "Es precisa."}, "<strong>Cosa</strong> sirve para todo y no dice casi nada."),
        ("El autor da a entender, sin decirlo, que el alcalde mintió. «El autor ___ que el alcalde mintió».", ["insinúa", "sostiene", "refuta"], 0, {1: "Sostener es afirmar con firmeza.", 2: "Refutar es demostrar que algo es falso."}, "Lo <strong>insinúa</strong>."),
        ("¿Qué verbo puede dejar ver que quien escribe duda del argumento?", ["alega", "advierte", "reconoce"], 0, {1: "Avisa de un peligro.", 2: "Admite algo en contra."}, "<strong>Alega</strong>."),
    ]
    filas = [
        ("Connotación", "Distingo la carga positiva, neutra y negativa.", "La distingo en palabras conocidas.", "Solo veo el significado básico (<a href=\"#s1\">repase las secciones 1 y 2</a>)."),
        ("Intensidad", "Elijo el grado que el texto justifica.", "A veces exagero o me quedo corto.", "No veo diferencias (<a href=\"#s3\">repase la sección 3</a>)."),
        ("Precisión", "Cambio los comodines y elijo el verbo para citar.", "Lo hago con ayuda.", "Uso «cosa» y «dice» para todo (<a href=\"#s5\">repase la sección 5</a>)."),
    ]
    cierre = "<p>Ya ve la carga de cada palabra y elige la precisa. Con esto termina el Tema 2. En el Tema 3 verá cómo interactúan <strong>dos o más temas</strong> en un mismo texto.</p>"
    glosario = [("Denotación", "Significado básico de una palabra."), ("Connotación", "Lo que una palabra sugiere además: emociones y valoraciones."),
                ("Intensidad", "Fuerza con la que una palabra expresa una idea."), ("Palabra comodín", "Palabra general que sirve para todo y dice poco: cosa, tema, hacer."),
                ("Verbo de atribución", "Verbo que presenta lo que dice otro autor: afirma, sugiere, reconoce, refuta.")]
    conexion = ("<p>En la Lección 2.2 vio cómo el eufemismo suaviza. Hoy verá que todas las palabras llevan una carga y aprenderá a elegir la precisa, una destreza clave para la respuesta extendida del GED.</p>"
                "<p><strong>Lo que necesita:</strong> su cuaderno y, para la tarea, dos noticias sobre el mismo hecho.</p>")
    estd = LE.estandares(["R.4.2", "R.4.3"], base=["R.4.1", "L.1.1"])
    return C.pagina_leccion(N, LE.titulo(N), "Cada palabra lleva una carga: elíjala a propósito.", ["Vocabulario", "Tono"],
                            ["<strong>Distinguir</strong> la denotación de la connotación.", "<strong>Clasificar</strong> palabras por su carga y su intensidad.",
                             "<strong>Separar</strong> los hechos de las palabras que los juzgan.", "<strong>Elegir</strong> la palabra precisa y el verbo adecuado para citar."],
                            estd, conexion, secciones, tarea, quiz, filas, cierre, ("3-1", LE.titulo("3-1")), glosario, P)


CARGA = ["Positiva", "Neutra", "Negativa"]
M1 = [("Es una mujer muy <strong>decidida</strong>.", 0, "Elogia su firmeza."), ("Es un hombre muy <strong>terco</strong>.", 2, "Critica que no cambie de opinión."),
      ("Viven en una <strong>vivienda</strong> de dos habitaciones.", 1, "Término técnico, sin valoración."), ("Mi vecino es un <strong>entrometido</strong>.", 2, "Critica su curiosidad."),
      ("Desde la cocina llegaba un <strong>aroma</strong> a café.", 0, "Olor agradable."), ("Del basurero salía una <strong>peste</strong> insoportable.", 2, "Olor muy desagradable."),
      ("Alquilaron una <strong>casucha</strong> a las afueras.", 2, "El sufijo -ucha desprecia."), ("Pidieron la <strong>opinión</strong> de los empleados.", 1, "Describe sin valorar."),
      ("Es un <strong>defensor</strong> de los derechos de los inquilinos.", 0, "Elogia su compromiso."), ("Es un <strong>fanático</strong> del equipo local.", 2, "Sugiere exceso e irracionalidad."),
      ("Mi abuela es muy <strong>ahorrativa</strong>.", 0, "Elogia que gaste con cuidado."), ("El jefe es un <strong>tacaño</strong>: no aprueba ni un café.", 2, "Critica que no gaste."),
      ("La reunión empezó a las <strong>nueve</strong>.", 1, "Un dato, sin carga."), ("Llegó con su <strong>gentuza</strong> de siempre.", 2, "El sufijo -uza desprecia a las personas."),
      ("Volvimos a nuestro <strong>hogar</strong> después de las vacaciones.", 0, "Connota calor y familia."), ("Es una niña muy <strong>curiosa</strong>: quiere saberlo todo.", 0, "Aquí la curiosidad se valora bien."),
      ("Es un hombre <strong>delgado</strong> y alto.", 1, "Describe sin valorar."), ("Siempre fue un <strong>flacucho</strong>.", 2, "El sufijo -ucho desprecia.")]
M2 = [("¿Cuál es la palabra <strong>más intensa</strong>?", ["furioso", "molesto", "enojado"], "molesto → enojado → furioso."),
      ("¿Cuál es la palabra <strong>menos intensa</strong>?", ["inquieto", "angustiado", "desesperado"], "inquieto es el grado más bajo."),
      ("¿Cuál expresa <strong>más</strong> agrado?", ["adorar", "gustar", "aceptar"], "aceptar → gustar → encantar → adorar."),
      ("El texto dice que el personaje «estaba algo inquieto». ¿Qué lo describe mejor?", ["Un poco preocupado", "Totalmente desesperado", "Fuera de sí por el miedo"], "«Algo inquieto» marca poca intensidad."),
      ("¿Qué palabra es positiva y moderada?", ["frugal", "tacaño", "avaro"], "Frugal: sin excesos."),
      ("Ordene de menor a mayor: <em>tibio, hirviendo, caliente</em>.", ["tibio, caliente, hirviendo", "caliente, tibio, hirviendo", "hirviendo, caliente, tibio"], "tibio → caliente → hirviendo."),
      ("Ordene de menor a mayor: <em>aguacero, llovizna, lluvia</em>.", ["llovizna, lluvia, aguacero", "lluvia, llovizna, aguacero", "aguacero, lluvia, llovizna"], "llovizna → lluvia → aguacero."),
      ("Ordene de menor a mayor: <em>vendaval, brisa, viento</em>.", ["brisa, viento, vendaval", "viento, brisa, vendaval", "vendaval, viento, brisa"], "brisa → viento → vendaval."),
      ("Una reseña dice que la película «no estuvo mal». ¿Qué conclusión es la más fiel?", ["Le pareció aceptable", "Le pareció una obra maestra", "Le pareció pésima"], "Expresión de baja intensidad."),
      ("¿Cuál de estas palabras exagera más un problema?", ["catástrofe", "inconveniente", "dificultad"], "inconveniente → dificultad → catástrofe."),
      ("¿Cuál es la palabra <strong>menos intensa</strong>?", ["susurrar", "hablar", "gritar"], "susurrar → hablar → gritar."),
      ("Un informe dice que las ventas «bajaron ligeramente». ¿Qué titular exagera?", ["«Las ventas se desploman»", "«Las ventas bajan un poco»", "«Leve descenso de las ventas»"], "«Desplomarse» es una caída brusca.")]
M3 = [("«Tengo que ___ una queja en la oficina de vivienda».", ["presentar", "hacer", "tener"], "Una queja se presenta."),
      ("«Necesito ___ un informe para el lunes».", ["redactar", "hacer", "poner"], "Un informe se redacta."),
      ("«Quiero ___ mi opinión en la reunión».", ["expresar", "decir", "poner"], "Una opinión se expresa."),
      ("El autor acepta que su propuesta es cara, aunque la defiende. «El autor ___ que es cara».", ["reconoce", "sostiene", "refuta"], "Admite algo que no le favorece."),
      ("El autor demuestra con datos que una idea contraria es falsa. «El autor ___ esa idea».", ["refuta", "sugiere", "admite"], "Refutar: demostrar que es falso."),
      ("El autor da a entender, sin decirlo, que el alcalde mintió. «El autor ___ que el alcalde mintió».", ["sugiere", "sostiene", "refuta"], "Lo insinúa."),
      ("El autor afirma con firmeza su postura en cada párrafo. «El autor ___ que hay que subir el salario».", ["sostiene", "insinúa", "admite"], "Afirma con firmeza."),
      ("El autor avisa del peligro de no revisar los frenos. «El autor ___ del peligro».", ["advierte", "reconoce", "refuta"], "Avisa de un peligro."),
      ("«El problema es el <em>tema</em> del dinero». ¿Qué versión es más precisa?", ["El problema es la falta de presupuesto.", "El problema es la cosa del dinero.", "El problema es el asunto de lo económico."], "Nombra exactamente el problema."),
      ("«Hay una <em>cosa</em> importante para inscribirse: la identificación». ¿Qué palabra la sustituye mejor?", ["requisito", "detalle", "tema"], "«Requisito» dice exactamente qué es."),
      ("Quiere describir con respeto a una persona que habla poco. ¿Qué palabra elige?", ["reservada", "muda", "antipática"], "Neutra o positiva, sin juzgar."),
      ("Quiere decir de forma neutra que alguien no cambia de idea. ¿Qué expresión elige?", ["mantiene su postura", "es un cabezota", "es inflexible"], "Describe sin valorar.")]


def practica():
    m1 = [{"enun": f'<div class="texto-breve"><p>{p}</p></div><p><strong>¿Qué connotación tiene la palabra en negrita?</strong></p>', "ops": CARGA, "ok": k, "enOrden": True,
           "pista": "Pregúntese: ¿la palabra elogia, describe o critica?", "exp": e} for p, k, e in M1]
    m2 = [it(f"<p><strong>{p}</strong></p>", o, e, "Ordene mentalmente las palabras de menos a más fuerza.") for p, o, e in M2]
    m3 = [it(f"<p><strong>{p}</strong></p>", o, e, "Busque la palabra que dice exactamente lo que se quiere, ni más ni menos.") for p, o, e in M3]
    mods = [("carga", "La carga de la palabra", C.om("m1", "Decida si la palabra en negrita es positiva, neutra o negativa.") + '<p class="fuente">Oraciones creadas para practicar.</p>'),
            ("escala", "Escalas de intensidad", C.om("m2", "Elija según la intensidad de las palabras.")),
            ("justa", "La palabra justa", C.om("m3", "Elija la palabra más precisa."))]
    js = C.js_datos("M1", m1) + C.js_datos("M2", m2) + C.js_datos("M3", m3) + 'creaBanco("m1", M1);\ncreaBanco("m2", M2);\ncreaBanco("m3", M3);\n'
    return C.pagina_practica(N, LE.titulo(N), "Tres actividades · los ejercicios cambian cada vez · dos intentos en cada uno", mods, js)


if __name__ == "__main__":
    LE.construye(N, leccion, practica, horas="Unas 3 a 4 horas")
