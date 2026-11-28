# -*- coding: utf-8 -*-
"""LearnGED · Artes del lenguaje (español) · Nivel 4 · Lección 1.3 · Raya, paréntesis, punto y coma y ortografía académica.
Fuente: clases_leng4/clase_1-3.html (GEDparaHispanos) y gramatica/n4-l1-3.html, adaptadas al marco de LearnGED.
Normas: Real Academia Española y Asociación de Academias, Ortografía de la lengua española (2010). El informe del programa es inventado.
Uso: python3 tools/build_leng4_1_3.py
"""
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_es as LE
from leng_es import C
from build_leng2_7_1 import taller
from build_leng3_6_1 import it

LE.nivel(4)
N = "1-3"
GR = ["Guion (-)", "Raya (—)"]
H = '<span class="hueco-sig" aria-label="espacio para el signo">?</span>'


def ra(x, t="raya: inciso"): return f'<span class="sb sb-s" data-t="{t}">{x}</span>'
def pa(x, t): return f'<span class="sb sb-a" data-t="{t}">{x}</span>'
def se(x, t="serie con punto y coma"): return f'<span class="sb sb-v" data-t="{t}">{x}</span>'
def oa(x, t): return f'<span class="sb sb-d" data-t="{t}">{x}</span>'


MODELO = ["El Programa de Lectura para Adultos " + pa("(PLA)", "paréntesis: sigla") + " atendió este otoño a 120 participantes " + ra("—la cifra más alta desde su fundación—") + " en tres sedes: " + se("la biblioteca central, en el centro; la escuela Benito Juárez, en el sur; y la parroquia de San José, en el oeste") + ".",
          se("El 65&nbsp;% de los participantes eran madres y padres de familia; el 20&nbsp;%, trabajadores de turno nocturno; y el 15&nbsp;%, jubilados", "serie con punto y coma; la coma sustituye a «eran»") + ". Las clases " + pa("(dos por semana, de 90 min cada una)", "paréntesis: dato aclaratorio") + " se dieron en español y en inglés.",
          "Tres " + oa("exalumnos", "prefijo unido") + " del programa " + ra("—hoy voluntarios—") + " ayudaron a preparar el material. Según la coordinadora, la " + oa("Dra.", "abreviatura") + " Elena Ruiz, el próximo semestre se abrirá un taller de lectura en voz alta para niños de 6 a 10 años " + pa("(págs. 4-6 del anexo)", "paréntesis: remisión; guion de intervalo") + ".",
          "Los resultados se presentarán ante las " + oa("ONG", "plural de sigla") + " que financian el programa; sin embargo, el informe completo " + oa("solo", "sin tilde") + " estará disponible en línea."]
ERRADO = "La Asociación de Inquilinos, AI, se reunió el martes, asistieron María, la presidenta, Jorge, el tesorero, y dos vecinos nuevos. El ex-presidente - que no pudo ir - envió una carta. Se habló de las reparaciones del edificio, el 40% de los apartamentos tiene goteras, y de las cuotas de las ONGs que nos apoyan. Sólo se aprobó una propuesta."
CORREGIDO = "La Asociación de Inquilinos (AI) se reunió el martes; asistieron María, la presidenta; Jorge, el tesorero; y dos vecinos nuevos. El expresidente —que no pudo ir— envió una carta. Se habló de las reparaciones del edificio (el 40&nbsp;% de los apartamentos tiene goteras) y de las cuotas de las ONG que nos apoyan. Solo se aprobó una propuesta."


def leccion():
    P = C.Practicas()
    s1 = f"""<p>En el Nivel 3 aprendió los dos puntos, el punto y coma, las comillas y la cursiva. En esta lección llega a la puntuación de los textos académicos y técnicos: la que se usa en informes, en artículos y en el ensayo del GED. Son detalles pequeños, pero un lector atento los nota enseguida, y dan a su escritura un aspecto profesional.</p>
<p>Un <strong>inciso</strong> es una información que se mete en medio de la oración para aclarar o comentar algo. Si lo quita, la oración sigue completa. Hay tres signos para encerrarlo, según cuánto quiera separarlo del resto:</p>
{C.tabla("Comas, rayas y paréntesis para los incisos, de menor a mayor separación", ["Signo", "Grado de separación", "Ejemplo"],
         [["Comas", "Poca: el inciso está muy unido a la oración.", "Mi abuela, que nació en Ponce, vive con nosotros."],
          ["Rayas —", "Más: el inciso destaca, como si hiciera una pausa para comentarlo.", "Mi abuela —que nació en Ponce— vive con nosotros."],
          ["Paréntesis ( )", "Mucha: un dato aparte, una aclaración que casi no pertenece a la oración.", "Mi abuela (nacida en Ponce en 1940) vive con nosotros."]])}
{C.caja("tip", "Las tres son correctas", "<p>La elección es de estilo. Lo que no se puede hacer es mezclarlas: si abre con raya, cierra con raya; si abre con paréntesis, cierra con paréntesis.</p>")}"""

    s2 = f"""<p>Son signos distintos. La <strong>raya</strong> (—) es larga; el <strong>guion</strong> (-) es corto. En inglés a la raya la llaman <em>em dash</em>, pero en español se llama raya.</p>
{C.tabla("Usos de la raya y del guion con ejemplos", ["Signo", "Para qué sirve", "Ejemplo"],
         [["Raya —", "Encerrar un inciso. Se abre y se cierra, también al final de la oración.", "El tren llegó tarde —como siempre—."],
          ["Raya —", "Marcar quién habla en un diálogo (en español no se usan comillas para el diálogo).", "—¿Vienes mañana? —preguntó Ana.<br>—Sí, a las ocho."],
          ["Guion -", "Unir palabras compuestas.", "franco-mexicano · teórico-práctico"],
          ["Guion -", "Indicar un intervalo de números.", "la Primera Guerra Mundial (1914-1918) · págs. 20-25"],
          ["Guion -", "Cortar una palabra al final de la línea, por sílabas.", "compu-tadora"]])}
{C.caja("ojo", "Dónde van los otros signos", "<p>La coma, el punto o el punto y coma van <strong>después</strong> de la raya de cierre, nunca antes: «Llegó tarde —como siempre—, así que perdió el turno». La raya de apertura va pegada a la primera palabra del inciso, y la de cierre, a la última.</p>")}
{C.caja("tip", "Cómo escribir la raya", "<p>En Windows, mantenga pulsada la tecla Alt y escriba 0151 en el teclado numérico. En Mac, Opción + Mayúsculas + guion. En el celular, deje pulsado el guion y elija la raya. Muchos procesadores de texto la ponen solos al escribir dos guiones seguidos.</p>")}
{P("Signo 1", f"La guerra duró cuatro años (1914{H}1918). ¿Qué signo va?", GR, 0, {1: "Es un intervalo de números."}, "Intervalo de números: <strong>guion</strong>.")}
{P("Signo 2", f"Mi tío {H}que es mecánico{H} me arregló el carro. ¿Qué signo va?", GR, 1, {0: "Es un inciso, no una palabra compuesta."}, "Inciso: <strong>rayas</strong> de apertura y de cierre.")}
{P("Signo 3", "¿Cuál está bien puntuada?", ["Llegó tarde —como siempre,— así que perdió el turno.", "Llegó tarde —como siempre—, así que perdió el turno.", "Llegó tarde —como siempre así que perdió el turno."], 1,
   {0: "La coma va después de la raya de cierre.", 2: "La raya no se cierra."}, "La coma va <strong>después</strong> de la raya de cierre.")}"""

    s3 = f"""<p>Los paréntesis encierran datos que el lector puede saltar sin perder el hilo:</p>
{C.tabla("Usos de los paréntesis", ["Uso", "Ejemplo"],
         [["Siglas la primera vez que aparecen", "la Organización Mundial de la Salud (OMS)"], ["Fechas, lugares o cifras aclaratorias", "Benito Juárez (1806-1872) fue presidente de México."],
          ["Traducciones o equivalencias", "el Departamento de Trabajo (<em>Department of Labor</em>)"], ["Remisiones dentro de un texto", "(ver la tabla 2)"]])}
{C.caja("ojo", "El punto, ¿dentro o fuera?", "<p>Si el paréntesis está dentro de una oración, el punto va fuera: «El programa empezó en 2019 (en plena primavera)». Si todo lo que está entre paréntesis es una oración independiente, el punto va dentro: «(Los datos son del último censo.)»</p>")}
{P("Paréntesis 1", "¿Cuál está bien puntuada?", ["La reunión será en la biblioteca (segundo piso.)", "La reunión será en la biblioteca. (segundo piso)", "La reunión será en la biblioteca (segundo piso)."], 2,
   {0: "El paréntesis está dentro de la oración.", 1: "El dato pertenece a la oración."}, "El paréntesis está dentro de la oración: el punto va <strong>fuera</strong>.")}
{P("Paréntesis 2", "¿Cuál está bien escrita?", ["El Servicio de Impuestos Internos (IRS) envió la carta.", "El Servicio de Impuestos Internos, (IRS), envió la carta.", "El Servicio de Impuestos Internos —IRS) envió la carta."], 0,
   {1: "No hacen falta comas.", 2: "Se abre y se cierra con el mismo signo."}, "Sigla entre paréntesis, sin comas.")}"""

    s4 = f"""<p>En una enumeración simple, los elementos se separan con comas. Pero si cada elemento ya lleva comas dentro, las comas no alcanzan para separarlos: se usa el <strong>punto y coma</strong> entre un elemento y otro.</p>
<div class="dos-textos"><div class="texto-breve"><p>✖️ En la reunión estaban Ana, la directora, Luis, el contador, y Carmen, la secretaria.</p><p><em>¿Son tres personas o seis? Con tantas comas no se sabe.</em></p></div>
<div class="texto-breve"><p>✔️ En la reunión estaban Ana, la directora; Luis, el contador; y Carmen, la secretaria.</p></div></div>
<p>Ante el último elemento, la RAE admite coma o punto y coma antes de la <em>y</em>: «Luis, el contador, y Carmen…» o «Luis, el contador; y Carmen…». Elija una y úsela en todo el texto.</p>
{C.caja("tip", "La coma que sustituye a un verbo", "<p>En las series con punto y coma es frecuente no repetir el verbo y poner una coma en su lugar: «El 65&nbsp;% eran padres de familia; el 20&nbsp;%, trabajadores de noche; y el 15&nbsp;%, jubilados». La coma ocupa el lugar de «eran».</p>")}
{P("Serie 1", "¿Cuál está bien puntuada?", ["Ana trae el pan, Luis, las bebidas, y Rosa, el postre.", "Ana trae el pan; Luis, las bebidas; y Rosa, el postre.", "Ana trae el pan; Luis las bebidas; y Rosa el postre."], 1,
   {0: "Con tantas comas no se distinguen los elementos.", 2: "Falta la coma que sustituye a «trae»."}, "Punto y coma entre elementos; coma en lugar del verbo «trae».")}
{P("Serie 2", "¿En cuál basta con comas?", ["Compré arroz; frijoles; cebolla; y ajo.", "Compré arroz, del bueno; frijoles; y ajo, el morado.", "Compré arroz, frijoles, cebolla y ajo."], 2,
   {0: "Los elementos no llevan comas dentro.", 1: "Aquí sí hay comas internas."}, "Si los elementos no llevan comas dentro, basta la <strong>coma</strong>.")}"""

    s5 = f"""<p>Estas normas vienen de la <em>Ortografía de la lengua española</em> de la Real Academia Española (RAE, 2010) y son las que se aplican hoy en los textos académicos.</p>
{C.tabla("Normas de ortografía académica con ejemplos correctos e incorrectos", ["Norma", "✔️ Así", "✖️ No así"],
         [["Prefijos unidos a la palabra", "exministro · posguerra · antivirus · supermercado", "ex-ministro · ex ministro · anti virus"],
          ["Prefijo separado si afecta a varias palabras", "ex primer ministro · pro derechos humanos", "exprimer ministro"],
          ["Prefijo con guion ante mayúscula o número", "anti-OTAN · sub-21", "antiOTAN · sub21"],
          ["Monosílabos sin tilde", "fue · fui · dio · vio · guion", "fué · dió · vió · guión"],
          ["Tilde diacrítica para distinguir palabras iguales", "tú (pronombre) / tu (posesivo) · él / el · sí / si · más / mas · sé / se", "«Tu sabes que si» → «Tú sabes que sí»"],
          ["<em>Solo</em> y los demostrativos (<em>este, ese, aquel</em>)", "Solo vino uno. · Este es el mío.", "Sólo vino uno. · Éste es el mío."],
          ["Siglas: en mayúsculas, sin puntos y sin <em>s</em> en plural", "las ONG · los DVD · la OMS", "las ONGs · los D.V.D."],
          ["Abreviaturas: con punto; el plural se marca en la abreviatura", "Sr. · Dra. · pág. / págs. · etc.", "Dra · pags"],
          ["Símbolos: sin punto, sin plural y separados del número", "10 km · 5 kg · 90 min · 25&nbsp;%", "10 kms. · 5kg · 25%"],
          ["Extranjerismos y latinismos sin adaptar: en cursiva", "<em>software</em> · <em>marketing</em> · <em>grosso modo</em> · <em>curriculum vitae</em>", "«software» entre comillas · grosso modo en redonda"]])}
{C.caja("ojo", "Sobre «solo»", "<p>La norma es escribirlo sin tilde, igual que <em>este, ese</em> y <em>aquel</em>. La RAE solo admite la tilde cuando quien escribe ve un riesgo real de confusión, y casi siempre basta con reordenar la oración.</p>")}
{C.caja("tip", "Los números", "<p>En los Estados Unidos y en México verá la coma para los millares y el punto para los decimales (17,000 · 3.5). La RAE recomienda el punto decimal y separar los millares con un espacio (17&#8239;000), sin punto ni coma. En estas lecciones usamos el espacio de la RAE; en sus documentos de trabajo verá a menudo la coma. Lo importante es usar un solo sistema de principio a fin.</p>")}
{P("Ortografía 1", "¿Cuál es correcta?", ["ex-ministro", "exministro", "ex ministro"], 1, {0: "El prefijo no lleva guion.", 2: "El prefijo afecta a una sola palabra."}, "El prefijo se une a una sola palabra: <strong>exministro</strong>.")}
{P("Ortografía 2", "¿Cuál es correcta?", ["Le dió el guión de la obra.", "Le dio el guión de la obra.", "Le dio el guion de la obra."], 2, {0: "Son monosílabos.", 1: "«Guion» también es monosílabo."}, "«Dio» y «guion» son monosílabos: <strong>sin tilde</strong>.")}
{P("Ortografía 3", "¿Cuál es correcta?", ["las ONG", "las ONGs", "las O.N.G."], 0, {1: "Las siglas no llevan s de plural.", 2: "Las siglas no llevan puntos."}, "Las siglas no llevan puntos ni <em>s</em> de plural.")}"""

    mod = "".join(f'<p><span class="num-p" aria-hidden="true">{i}</span>{p}</p>' for i, p in enumerate(MODELO, 1))
    plano = "Informe del Programa de Lectura para Adultos, otoño de 2026. " + " ".join(re.sub("<[^>]+>", "", p).replace("&nbsp;", " ") for p in MODELO)
    s6 = f"""<p>Lea el informe. Por cada signo o forma especial, pregúntese por qué está ahí. Después pulse <strong>Mostrar las marcas</strong> y compare sus razones.</p>
<p>{LE.escuchar(plano, "Escuchar el informe")} <button type="button" class="btn-sec" id="btn-inf13" aria-pressed="false">Mostrar las marcas</button></p>
<div class="articulo lectura-sub" id="modelo-13"><p><strong>Informe del Programa de Lectura para Adultos, otoño de 2026</strong></p>{mod}</div>
<p class="leyenda-partes" id="ley-13"><span class="ley-s">Raya (subrayado continuo)</span><span class="ley-a">Paréntesis (rayas)</span><span class="ley-v">Serie con punto y coma (puntos)</span><span class="ley-d">Ortografía académica (doble)</span></p>
<p class="fuente">Informe escrito para esta lección; el programa, las personas y las cifras son inventados.</p>
<script>(function(){{var b=document.getElementById("btn-inf13"),t=document.getElementById("modelo-13"),l=document.getElementById("ley-13");b.addEventListener("click",function(){{var on=t.classList.toggle("sub-on");l.classList.toggle("ver",on);b.setAttribute("aria-pressed",on?"true":"false");b.textContent=on?"Ocultar las marcas":"Mostrar las marcas";}});}})();</script>
{P("Informe 1", "¿Por qué hay punto y coma en la lista de las tres sedes?", ["Porque la lista tiene exactamente tres elementos", "Cada sede lleva una coma dentro («…, en el sur»)", "Para separar dos oraciones completas distintas"], 1,
   {0: "El número no importa.", 2: "Son elementos de una misma serie."}, "Sin punto y coma no se sabría dónde termina cada sede.")}
{P("Informe 2", "En «el 20&nbsp;%, trabajadores de turno nocturno», ¿qué hace la coma?", ["Abre un inciso que se cierra más adelante", "Separa una sigla de su significado", "Sustituye al verbo «eran»"], 2,
   {0: "No se cierra.", 1: "No hay sigla."}, "Es la coma que ocupa el lugar del verbo que no se repite.")}"""

    s7 = f"""<p><strong>Parte A · Corrija.</strong> Copie este párrafo en el cuadro y corríjalo. Tiene <strong>nueve errores</strong> de puntuación y de ortografía académica.</p>
<div class="texto-breve"><p>{ERRADO}</p></div>
<p><strong>Parte B · Escriba.</strong> Añada un párrafo propio de 3 a 4 oraciones sobre una reunión de su trabajo, su escuela o su comunidad, con una raya o un paréntesis, una serie con punto y coma y al menos una sigla o un símbolo.</p>
{taller("4-1-3", "Mi corrección y mi párrafo", "Parte A: copie y corrija el párrafo. Parte B: escriba su párrafo debajo.", 6, 90, ["—", "(", ";", "%"],
        ["Abro y cierro con el mismo signo y pongo la coma o el punto después del cierre.", "Separo con punto y coma los elementos que ya llevan comas dentro.", "Prefijos, siglas, abreviaturas, símbolos y tildes siguen la norma.", "Corregí los nueve errores de la Parte A."])}
<details class="caja caja-tip"><summary><strong>Para comprobar la Parte A (ábrala cuando termine)</strong></summary>
<p>{CORREGIDO}</p>
<p><strong>Los nueve cambios:</strong> (1) sigla entre paréntesis · (2) punto y coma para separar las dos oraciones · (3) punto y coma en la serie · (4) <em>expresidente</em> unido · (5) rayas en lugar de guiones · (6) paréntesis para el dato aclaratorio · (7) espacio ante % · (8) <em>las ONG</em> sin <em>s</em> · (9) <em>solo</em> sin tilde.</p></details>
<h3>Lista de cotejo: así se evaluará su trabajo</h3>
{C.tabla("Lista de cotejo de la puntuación y la ortografía académica", ["Criterio", "Lo cumple si…"],
         [["✓ Raya y paréntesis", "Abre y cierra con el mismo signo y pone la coma o el punto después del cierre."], ["✓ Punto y coma en series", "Separa con punto y coma los elementos que ya llevan comas dentro."],
          ["✓ Ortografía avanzada", "Prefijos, siglas, abreviaturas, símbolos y tildes siguen la norma."], ["✓ Precisión en un texto académico", "Corrigió los nueve errores de la Parte A."]])}"""

    secciones = [("s1", "Tres maneras de abrir un inciso", s1), ("s2", "La raya y el guion", s2), ("s3", "Los paréntesis", s3), ("s4", "El punto y coma en las series complejas", s4),
                 ("s5", "Ortografía académica", s5), ("s6", "Texto modelo: el informe del programa", s6), ("s7", "Taller: puntúe con precisión", s7)]
    tarea = [("El taller.", "Termine el taller y revíselo con la lista de cotejo."),
             ("La prensa.", "Busque un artículo de periódico en español. Copie una oración con rayas o paréntesis y una con punto y coma, y explique por qué el autor usó cada signo."),
             ("La raya.", "Practique la raya en su computadora o en su celular hasta que pueda escribirla sin buscar las instrucciones.")]
    quiz = [
        ("¿Qué es un <strong>inciso</strong>?", ["Una información intercalada que se puede quitar sin romper la oración", "La primera palabra de cada párrafo de un texto", "Una cita textual que va siempre entre comillas"], 0, {1: "No.", 2: "No."}, "Información <strong>intercalada</strong>."),
        ("¿Qué signo separa <strong>más</strong> un inciso del resto de la oración?", ["Los paréntesis", "Las comas", "Los dos puntos"], 0, {1: "Las comas separan poco.", 2: "Los dos puntos no encierran incisos."}, "Los <strong>paréntesis</strong>."),
        ("¿Qué signo se usa en «1914-1918»?", ["El guion", "La raya", "El paréntesis"], 0, {1: "La raya no indica intervalos.", 2: "No."}, "El <strong>guion</strong> de intervalo."),
        ("¿Cuál está bien puntuada?", ["Llegó tarde —como siempre—, así que perdió el turno.", "Llegó tarde —como siempre,— así que perdió el turno.", "Llegó tarde, —como siempre— así que perdió el turno."], 0, {1: "La coma va después de la raya.", 2: "La coma está fuera de lugar."}, "La coma, <strong>después</strong> de la raya de cierre."),
        ("¿Cómo se marca quién habla en un diálogo en español?", ["Con raya", "Con comillas", "Con guion corto"], 0, {1: "En la narración se usa raya.", 2: "El guion es otro signo."}, "Con <strong>raya</strong>."),
        ("¿Cuándo se usa punto y coma en una serie?", ["Cuando los elementos ya llevan comas dentro", "Siempre que la serie tenga tres elementos", "Nunca: en una serie solo se usan comas"], 0, {1: "No depende del número.", 2: "Sí se usa."}, "Cuando hay <strong>comas internas</strong>."),
        ("¿Cuál es correcta?", ["exministro", "ex-ministro", "ex ministro"], 0, {1: "Sin guion.", 2: "Unido."}, "<strong>Exministro</strong>."),
        ("¿Cuál es correcta?", ["las ONG", "las ONGs", "las O.N.G."], 0, {1: "Sin s.", 2: "Sin puntos."}, "<strong>Las ONG</strong>."),
        ("¿Cuál es correcta?", ["25&nbsp;%", "25%", "25 %."], 0, {1: "Va con espacio.", 2: "Sin punto."}, "Símbolo separado y sin punto."),
        ("¿Cuál es correcta?", ["Solo quedan dos boletos.", "Sólo quedan dos boletos.", "Sòlo quedan dos boletos."], 0, {1: "La norma es sin tilde.", 2: "No."}, "<strong>Solo</strong>, sin tilde."),
        ("¿Cuál es correcta?", ["Quiero más café, mas no tengo dinero.", "Quiero mas café, más no tengo dinero.", "Quiero más café, más no tengo dinero."], 0, {1: "Están cambiadas.", 2: "«Mas» = «pero» va sin tilde."}, "<strong>Más</strong> (cantidad) y <strong>mas</strong> (pero)."),
        ("¿Cómo se escribe una palabra extranjera sin adaptar, como <em>software</em>?", ["En cursiva", "Entre comillas", "En mayúsculas"], 0, {1: "No.", 2: "No."}, "En <strong>cursiva</strong>."),
    ]
    filas = [
        ("Raya, guion y paréntesis", "Distingo la raya del guion y cierro bien los incisos.", "A veces uso el guion como raya.", "No los distingo (<a href=\"#s2\">repase la sección 2</a>)."),
        ("Punto y coma", "Separo bien las series con comas internas.", "Dudo cuándo usarlo.", "Solo uso comas (<a href=\"#s4\">repase la sección 4</a>)."),
        ("Ortografía académica", "Escribo bien prefijos, siglas, abreviaturas, símbolos y tildes.", "Me equivoco en algunas normas.", "No las conozco (<a href=\"#s5\">repase la sección 5</a>)."),
    ]
    cierre = "<p>Ya puntúa como en un texto académico. Con esto termina el Tema 1. En el Tema 2 verá el <strong>vocabulario avanzado</strong>: contexto, etimología y diccionarios especializados.</p>"
    glosario = [("Inciso", "Información intercalada que se puede quitar sin romper la oración."), ("Raya", "Signo largo (—) para incisos y diálogos."), ("Guion", "Signo corto (-) para compuestos e intervalos."),
                ("Sigla", "Palabra formada con iniciales: ONG, OMS."), ("Abreviatura", "Palabra acortada con punto: Dra., pág."), ("Símbolo", "Signo fijo sin punto ni plural: km, kg, %.")]
    conexion = ("<p>En la Lección 2.1 del Nivel 3 vio los dos puntos, el punto y coma, las comillas y la cursiva. Hoy llega a la puntuación de los informes y del ensayo del GED.</p>"
                "<p><strong>Lo que necesita:</strong> su cuaderno y, si puede, una computadora para practicar la raya.</p>")
    estd = LE.estandares(["L.2.4", "L.2.1"], base=["W.3"])
    return C.pagina_leccion(N, LE.titulo(N), "Signos precisos, escritura profesional.", ["Puntuación", "Ortografía"],
                            ["<strong>Elegir</strong> entre comas, rayas y paréntesis para un inciso.", "<strong>Distinguir</strong> la raya del guion.",
                             "<strong>Usar</strong> el punto y coma en las series complejas.", "<strong>Aplicar</strong> la ortografía académica de la RAE."],
                            estd, conexion, secciones, tarea, quiz, filas, cierre, ("2-1", LE.titulo("2-1")), glosario, P)


GUI = [(f"La guerra duró cuatro años (1914{H}1918).", 0, "Intervalo de números: guion."), (f"Mi tío {H}que es mecánico{H} me arregló el carro.", 1, "Inciso: rayas."),
       (f"Es un curso teórico{H}práctico.", 0, "Palabra compuesta: guion."), (f"{H}¿A qué hora sales? {H}preguntó mi hermana.", 1, "Diálogo: rayas."),
       (f"Lee las páginas 12{H}15 para mañana.", 0, "Intervalo: guion."), (f"El resultado fue el esperado {H}o casi{H}.", 1, "Inciso final: la raya se cierra antes del punto."),
       (f"Juegan en la categoría sub{H}21.", 0, "Prefijo ante número: guion."), (f"Es una empresa franco{H}mexicana.", 0, "Compuesto de dos gentilicios: guion."),
       (f"La directora {H}ya lo sabíamos{H} no vino a la reunión.", 1, "Comentario intercalado: rayas."), (f"{H}Ya terminé {H}dijo Luis{H}. ¿Me puedo ir?", 1, "Raya de diálogo y rayas para el comentario del narrador."),
       (f"El horario de atención es de 9{H}17 h.", 0, "Intervalo: guion."), (f"Una relación calidad{H}precio excelente.", 0, "Dos sustantivos relacionados: guion.")]
INC = [["Llegó tarde —como siempre—, así que perdió el turno.", "Llegó tarde —como siempre,— así que perdió el turno.", "Llegó tarde —como siempre así que perdió el turno.", "La coma va después de la raya de cierre."],
       ["La reunión será en la biblioteca (segundo piso).", "La reunión será en la biblioteca (segundo piso.)", "La reunión será en la biblioteca. (segundo piso)", "El paréntesis está dentro de la oración: punto fuera."],
       ["El Servicio de Impuestos Internos (IRS) envió la carta.", "El Servicio de Impuestos Internos, (IRS), envió la carta.", "El Servicio de Impuestos Internos —IRS) envió la carta.", "Sigla entre paréntesis, sin comas."],
       ["—Ya terminé —dijo Luis.", "\"Ya terminé\" —dijo Luis.", "—Ya terminé— dijo Luis.", "Raya antes de la intervención y antes del narrador."],
       ["Benito Juárez (1806-1872) fue presidente de México.", "Benito Juárez, (1806-1872) fue presidente de México.", "Benito Juárez (1806—1872) fue presidente de México.", "Fechas aclaratorias entre paréntesis; el intervalo, con guion."],
       ["Mi vecina —la del tercer piso— me ayudó con la mudanza.", "Mi vecina —la del tercer piso, me ayudó con la mudanza.", "Mi vecina - la del tercer piso - me ayudó con la mudanza.", "Rayas, y se cierran."],
       ["Firmó el contrato. (Nadie sabía que lo haría.)", "Firmó el contrato (Nadie sabía que lo haría.)", "Firmó el contrato. (Nadie sabía que lo haría).", "Si el paréntesis es una oración independiente, el punto va dentro."],
       ["El informe —que nadie leyó— tenía errores graves.", "El informe —que nadie leyó—, tenía errores graves.", "El informe, —que nadie leyó— tenía errores graves.", "Entre el sujeto y el verbo no va coma, tampoco después de la raya."],
       ["Trabaja en el Departamento de Trabajo (<em>Department of Labor</em>).", "Trabaja en el Departamento de Trabajo «Department of Labor».", "Trabaja en el Departamento de Trabajo, Department of Labor.", "La equivalencia en otro idioma va entre paréntesis."]]
SER = [["Viajaron a Monterrey, en México; a Ponce, en Puerto Rico; y a Cali, en Colombia.", "Viajaron a Monterrey, en México, a Ponce, en Puerto Rico, y a Cali, en Colombia.", "Viajaron a Monterrey; en México, a Ponce; en Puerto Rico y a Cali; en Colombia.", "Cada elemento lleva una coma dentro."],
       ["Ana trae el pan; Luis, las bebidas; y Rosa, el postre.", "Ana trae el pan, Luis, las bebidas, y Rosa, el postre.", "Ana trae el pan; Luis las bebidas; y Rosa el postre.", "Punto y coma entre elementos; coma en lugar del verbo."],
       ["En la reunión estaban Ana, la directora; Luis, el contador; y Carmen, la secretaria.", "En la reunión estaban Ana, la directora, Luis, el contador, y Carmen, la secretaria.", "En la reunión estaban Ana; la directora, Luis; el contador, y Carmen; la secretaria.", "Tres personas, cada una con su cargo."],
       ["El 60&nbsp;% prefiere el turno de mañana; el 30&nbsp;%, el de tarde; y el 10&nbsp;%, el de noche.", "El 60&nbsp;% prefiere el turno de mañana, el 30&nbsp;%, el de tarde, y el 10&nbsp;%, el de noche.", "El 60&nbsp;% prefiere el turno de mañana; el 30&nbsp;% el de tarde; y el 10&nbsp;% el de noche.", "Punto y coma entre elementos y coma en lugar de «prefiere»."],
       ["La clínica abre los lunes, de 8 a 12; los miércoles, de 2 a 6; y los sábados, de 9 a 1.", "La clínica abre los lunes, de 8 a 12, los miércoles, de 2 a 6, y los sábados, de 9 a 1.", "La clínica abre los lunes; de 8 a 12, los miércoles; de 2 a 6 y los sábados; de 9 a 1.", "Cada día lleva su horario separado por coma."],
       ["Presentaron Elena, de Cuba; Marco, de Venezuela; y Rosa, de Guatemala.", "Presentaron Elena, de Cuba, Marco, de Venezuela, y Rosa, de Guatemala.", "Presentaron Elena de Cuba; Marco de Venezuela, y Rosa; de Guatemala.", "Cada persona con su país, separadas por punto y coma."]]
SOLO_COMA = [["Compré arroz, frijoles, cebolla y ajo.", "Compré arroz; frijoles; cebolla; y ajo.", "Compré arroz, del bueno; frijoles; y ajo, el morado.", "Sin comas internas, basta la coma."],
             ["Necesitas paciencia, constancia y buen humor.", "Necesitas paciencia; constancia; y buen humor.", "Necesitas paciencia, mucha; constancia; y humor, del bueno.", "Elementos simples: basta la coma."]]
ORT = [["exministro", "ex-ministro", "ex ministro", "Prefijo unido a una sola palabra."], ["ex primer ministro", "exprimer ministro", "ex-primer ministro", "Afecta a dos palabras: separado."],
       ["las ONG", "las ONGs", "las O.N.G.", "Sigla sin puntos ni s."], ["25&nbsp;%", "25%", "25 %.", "Símbolo separado del número."],
       ["Le dio el guion de la obra.", "Le dió el guión de la obra.", "Le dio el guión de la obra.", "Monosílabos sin tilde."], ["Tú sabes que sí.", "Tu sabes que si.", "Tú sabes que si.", "Tilde diacrítica en tú y sí."],
       ["posguerra", "post-guerra", "pos guerra", "Prefijo unido."], ["Caminé 5 km.", "Caminé 5 kms.", "Caminé 5km.", "Símbolo sin plural y separado."],
       ["Solo quedan dos boletos.", "Sólo quedan dos boletos.", "Sòlo quedan dos boletos.", "«Solo» se escribe sin tilde."], ["Este es el mío.", "Éste es el mío.", "Esté es el mío.", "Demostrativos sin tilde."],
       ["la Dra. Ruiz", "la Dra Ruiz", "la D.ra Ruiz", "Abreviatura con punto."], ["págs. 20-25", "pags 20—25", "pág 20-25", "Abreviatura con punto y tilde, plural marcado; guion de intervalo."],
       ["Juega en el equipo sub-21.", "Juega en el equipo sub21.", "Juega en el equipo sub 21.", "Prefijo ante número: guion."], ["El nuevo <em>software</em> es gratuito.", "El nuevo «software» es gratuito.", "El nuevo SOFTWARE es gratuito.", "Extranjerismo sin adaptar: cursiva."],
       ["Me lo explicó <em>grosso modo</em>.", "Me lo explicó «grosso modo».", "Me lo explicó gróso modo.", "Latinismo sin adaptar: cursiva y sin tilde."], ["Quiero más café, mas no tengo dinero.", "Quiero mas café, más no tengo dinero.", "Quiero más café, más no tengo dinero.", "«Más» (cantidad) con tilde; «mas» (= pero) sin tilde."]]


def practica():
    m1 = [{"enun": f'<div class="texto-breve"><p>{p}</p></div><p><strong>¿Qué signo va en el recuadro?</strong></p>', "ops": GR, "ok": k, "enOrden": True,
           "pista": "¿Es un inciso o un diálogo (raya), o une palabras o números (guion)?", "exp": f"<strong>{GR[k]}.</strong> {n}"} for p, k, n in GUI]
    m2 = [it("<p><strong>Elija la versión bien puntuada.</strong></p>", [a, b, c], n, "¿Se abre y se cierra con el mismo signo? ¿Dónde va la coma o el punto?") for a, b, c, n in INC]
    m3 = ([it("<p><strong>Elija la versión bien puntuada.</strong></p>", [a, b, c], n, "¿Los elementos llevan comas dentro? Entonces se separan con punto y coma.") for a, b, c, n in SER]
          + [it("<p><strong>¿En cuál basta con comas?</strong></p>", [a, b, c], n, "Si los elementos no llevan comas dentro, basta la coma.") for a, b, c, n in SOLO_COMA])
    m4 = [it("<p><strong>Elija la forma correcta.</strong></p>", [a, b, c], n, "Revise prefijos, siglas, abreviaturas, símbolos y tildes.") for a, b, c, n in ORT]
    mods = [("guion-raya", "¿Guion o raya?", C.om("m1", "Decida qué signo va en el recuadro con el signo de interrogación.") + '<p class="fuente">Oraciones creadas para practicar.</p>'),
            ("incisos", "Rayas y paréntesis bien puestos", C.om("m2", "Elija la versión bien puntuada.")),
            ("series", "Series con punto y coma", C.om("m3", "Elija la versión bien puntuada o la que solo necesita comas.")),
            ("ortografia", "Ortografía académica", C.om("m4", "Elija la forma que sigue la norma de la RAE."))]
    js = (C.js_datos("M1", m1) + C.js_datos("M2", m2) + C.js_datos("M3", m3) + C.js_datos("M4", m4)
          + 'creaBanco("m1", M1);\ncreaBanco("m2", M2);\ncreaBanco("m3", M3);\ncreaBanco("m4", M4);\n')
    return C.pagina_practica(N, LE.titulo(N), "Cuatro actividades · los ejercicios cambian cada vez · dos intentos en cada uno", mods, js)


if __name__ == "__main__":
    LE.construye(N, leccion, practica, horas="Unas 3 a 4 horas")
