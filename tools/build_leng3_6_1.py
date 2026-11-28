# -*- coding: utf-8 -*-
"""LearnGED · Artes del lenguaje (español) · Nivel 3 · Lección 6.1 · Gráficas complejas y tablas de varias columnas.
Fuente: clases_leng3/clase_6-1.html (GEDparaHispanos) y gramatica/n3-l6-1.html, adaptadas al marco de LearnGED.
Datos reales: Oficina del Censo de los EE. UU., censos de 2010 y 2020 (población de las cinco ciudades más grandes);
NOAA / Servicio Meteorológico Nacional de Chicago, normales 1991–2020 de la estación oficial de Chicago (O'Hare):
máximas 31.6, 35.7, 47.0, 59.0, 70.5, 80.4, 84.5, 82.5, 75.5, 62.7, 48.4, 36.6; mínimas 18.8, 21.8, 31.0, 40.3, 50.6, 60.8,
66.4, 65.1, 57.1, 45.4, 34.1, 24.4 (redondeadas a grados enteros). Consultados en noviembre de 2026.
Los datos de la práctica son de ejemplo.
Uso: python3 tools/build_leng3_6_1.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_es as LE
from leng_es import C
import graf3 as G

LE.nivel(3)
N = "6-1"
CIUD = ["Nueva York", "Los Ángeles", "Chicago", "Houston", "Phoenix"]
P2010 = [8175133, 3792621, 2695598, 2099451, 1445632]
P2020 = [8804190, 3898747, 2746388, 2304580, 1608139]
MES = ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"]
MESES = ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio", "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"]
MAX = [32, 36, 47, 59, 71, 80, 85, 83, 76, 63, 48, 37]
MIN = [19, 22, 31, 40, 51, 61, 66, 65, 57, 45, 34, 24]
F_CENSO = "Fuente: Oficina del Censo de los Estados Unidos, censos de 2010 y 2020. Consultado en noviembre de 2026."
F_NOAA = ("Fuente: Administración Nacional Oceánica y Atmosférica (NOAA), Servicio Meteorológico Nacional de Chicago: normales climáticas 1991–2020 "
          "de la estación oficial de Chicago, en el aeropuerto O'Hare. Cifras redondeadas a grados enteros. Consultado en noviembre de 2026.")


def miles(n):
    return f"{n:,}".replace(",", "&#8239;")


def g_censo():
    return G.barras_dobles("Población de las cinco ciudades más grandes de los Estados Unidos, 2010 y 2020 (en millones)", CIUD,
                           [("2010", [round(p / 1e6, 1) for p in P2010]), ("2020", [round(p / 1e6, 1) for p in P2020])],
                           9, 1, "Millones de personas", dec=1, nc="Ciudad", unidad="millones de personas",
                           fuente=F_CENSO + " Cifras redondeadas a una décima de millón.")


def g_temp(tabla=True):
    return G.lineas("Temperatura promedio en Chicago por mes, en grados Fahrenheit (°F)", MES, [("Máxima", MAX), ("Mínima", MIN)],
                    10, 90, 10, "Grados Fahrenheit", nc="Mes", unidad="°F", fuente=F_NOAA, tabla=tabla)


def t_censo():
    filas = []
    for c, a, b in zip(CIUD, P2010, P2020):
        filas.append([c, miles(a), miles(b), "+" + miles(b - a), f"+{(b - a) / a * 100:.1f}&nbsp;%"])
    return C.tabla("Población de las cinco ciudades más grandes de los Estados Unidos, 2010 y 2020",
                   ["Ciudad", "Población 2010", "Población 2020", "Cambio en personas", "Cambio en %"], filas)


def leccion():
    P = C.Practicas()
    s1 = f"""<p>En el Nivel 2 leyó gráficas con una sola serie de datos: una barra por ciudad, una línea por año. Pero las gráficas de los periódicos, de los libros de ciencias y del GED casi siempre ponen <strong>dos o más series juntas</strong> para que usted las compare: este año frente al anterior, hombres frente a mujeres, la temperatura máxima frente a la mínima. En esta lección va a aprender a leerlas sin confundir una serie con otra, y a sacar solo las conclusiones que los datos permiten.</p>
<p>Antes de mirar las barras o las líneas, lea siempre el <strong>marco</strong> de la gráfica. Así sabe qué se mide, en qué unidad y de dónde salen los datos.</p>
{C.tabla("Partes de una gráfica y la pregunta que responde cada una", ["Parte", "Pregunta que responde"],
         [["Título", "¿De qué trata la gráfica?"], ["Eje horizontal", "¿Qué se compara? (ciudades, meses, años)"],
          ["Eje vertical y escala", "¿Cuánto? ¿En qué unidad? ¿De cuánto en cuánto sube la escala?"],
          ["Leyenda", "¿Qué representa cada barra, color, trama o tipo de línea?"], ["Fuente", "¿Quién reunió los datos? ¿Es confiable?"]])}
{C.caja("tip", "La leyenda es la llave", "<p>La parte nueva en este nivel es la <strong>leyenda</strong>. Cuando hay varias series, sin leerla no se sabe cuál barra es cuál. Una <strong>serie</strong> es un grupo de datos que se mide igual: por ejemplo, la población de 2010 de todas las ciudades.</p><p>En esta lección, las series se distinguen por el color <em>y también</em> por la trama o el trazo (lisa o rayada; continua o discontinua). Así se pueden leer aunque se impriman en blanco y negro.</p>")}"""

    s2 = f"""<p>Una <strong>gráfica de doble barra</strong> pone dos barras juntas para cada categoría. Sirve para comparar dos momentos o dos grupos. En esta gráfica, la barra lisa es 2010 y la barra rayada es 2020.</p>
{g_censo()}
<h3>Cómo leerla, paso a paso</h3>
<ol class="pasos"><li><strong>Lea la leyenda:</strong> lisa = 2010, rayada = 2020.</li>
<li><strong>Compare dentro de cada ciudad:</strong> ¿creció o bajó? (las dos barras de Houston).</li>
<li><strong>Compare entre ciudades:</strong> ¿cuál es la más grande en cada año? (todas las barras del mismo tipo).</li>
<li><strong>Busque lo que llama la atención:</strong> en Chicago las dos barras se ven iguales, porque creció muy poco.</li></ol>
{C.caja("ojo", "Ojo con el redondeo", "<p>La gráfica dice 2.7 millones para Chicago en los dos años, pero eso no quiere decir que no creciera nada. Con cifras redondeadas, los cambios pequeños desaparecen. Para el dato exacto hay que ir a la tabla (sección 4).</p>")}
{P("Doble barra 1", "¿Qué representa la barra <strong>rayada</strong>?", ["La población de cada ciudad en 2010", "La población de cada ciudad en 2020", "El cambio de población entre los dos censos"], 1,
   {0: "Esa es la barra lisa. Mire la leyenda.", 2: "La gráfica no tiene una barra para el cambio: hay que calcularlo."}, "Lo dice la leyenda: <strong>rayada = 2020</strong>.")}
{P("Doble barra 2", "¿Cuántos habitantes tenía Houston en 2020, según la gráfica?", ["Unos 2.1 millones", "Unos 3.9 millones", "Unos 2.3 millones"], 2,
   {0: "Esa es la barra lisa de Houston: 2010.", 1: "Ese es Los Ángeles en 2020."}, "Barra rayada de Houston: <strong>2.3 millones</strong>.")}
{P("Doble barra 3", "¿Qué ciudad sumó más habitantes según las barras?", ["Nueva York: de 8.2 a 8.8 millones", "Phoenix: de 1.4 a 1.6 millones", "Chicago: se quedó en 2.7 millones"], 0,
   {1: "Phoenix sumó dos décimas de millón; Nueva York, seis.", 2: "Chicago es la que menos cambió."}, "<strong>Nueva York</strong>: seis décimas de millón, la mayor diferencia entre dos barras. En porcentaje es otra historia, como verá en la sección 4.")}"""

    s3 = f"""<p>Una <strong>gráfica de líneas múltiples</strong> muestra cómo cambian dos o más series a lo largo del tiempo. Además de leer cada línea, se puede leer la <strong>distancia entre ellas</strong>. Aquí, la línea continua con círculos es la temperatura máxima y la línea discontinua con cuadrados es la mínima.</p>
{g_temp()}
<h3>Tres cosas que se leen en dos líneas</h3>
{C.tabla("Tres lecturas de una gráfica de líneas múltiples", ["Qué se lee", "Ejemplo"],
         [["Un valor", "En julio, la máxima promedio es de 85&nbsp;°F."],
          ["La tendencia", "Las dos líneas suben de enero a julio y bajan de julio a diciembre."],
          ["La diferencia entre las series", "En julio, entre la máxima y la mínima hay 85 − 66 = 19 grados."]])}
{P("Líneas 1", "¿Cuál es la temperatura <strong>mínima</strong> promedio de enero?", ["32&nbsp;°F", "19&nbsp;°F", "24&nbsp;°F"], 1,
   {0: "Esa es la máxima de enero (línea continua).", 2: "Esa es la mínima de diciembre."}, "Línea discontinua (cuadrados), enero: <strong>19&nbsp;°F</strong>.")}
{P("Líneas 2", "En enero, ¿cuántos grados hay entre la máxima y la mínima?", ["19 grados", "32 grados", "13 grados"], 2,
   {0: "19 es la mínima, no la diferencia.", 1: "32 es la máxima, no la diferencia."}, "32 − 19 = <strong>13 grados</strong>. Se resta el valor de una serie menos el de la otra, en el mismo mes.")}
{P("Líneas 3", "¿Qué describe mejor la relación entre las dos series a lo largo del año?", ["La máxima sube mientras la mínima baja en verano", "Suben y bajan juntas, y la máxima va siempre por encima", "Las dos líneas se cruzan en los meses de primavera"], 1,
   {0: "En verano las dos llegan a su punto más alto.", 2: "Las líneas nunca se cruzan."}, "Las dos tienen la misma forma y <strong>nunca se cruzan</strong>.")}"""

    s4 = f"""<p>Una tabla da los <strong>números exactos</strong> que la gráfica redondea. Para leerla, primero lea los encabezados de las columnas: dicen qué hay debajo. Después cruce una fila (una ciudad) con una columna (un dato).</p>
{t_censo()}
<p class="fuente">{F_CENSO} El porcentaje está redondeado a una décima.</p>
<h3>Dos maneras de medir un cambio</h3>
<p>Fíjese en las dos últimas columnas. No dicen lo mismo:</p>
<ul><li>El <strong>cambio en números</strong> (o cambio absoluto) dice cuántas personas se sumaron. Nueva York sumó más que nadie: más de 600&#8239;000.</li>
<li>El <strong>cambio en porcentaje</strong> (o cambio relativo) dice cuánto creció comparado con lo que tenía. Phoenix creció más que nadie: 11.2&nbsp;%.</li></ul>
{C.caja("tip", "¿En números o en porcentaje?", "<p>Houston sumó más personas que Phoenix (205&#8239;129 frente a 162&#8239;507), pero Phoenix creció más en porcentaje (11.2&nbsp;% frente a 9.8&nbsp;%), porque partía de una población más pequeña. Antes de decir «creció más», pregúntese: ¿en números o en porcentaje?</p>")}
{P("Tabla 1", "¿Cuántas personas sumó Los Ángeles entre 2010 y 2020?", ["3&#8239;898&#8239;747", "106&#8239;126", "2.8&nbsp;%"], 1,
   {0: "Esa es su población total en 2020.", 2: "Ese es el cambio en porcentaje, no en personas."}, "Fila de Los Ángeles, columna «Cambio en personas»: <strong>106&#8239;126</strong>.")}
{P("Tabla 2", "¿Qué ciudad creció más <strong>en porcentaje</strong>?", ["Nueva York", "Houston", "Phoenix"], 2,
   {0: "Nueva York sumó más personas, pero su porcentaje es 7.7&nbsp;%.", 1: "Houston creció 9.8&nbsp;%: alto, pero no el más alto."}, "<strong>Phoenix</strong>: 11.2&nbsp;%, el porcentaje más alto de la columna.")}
{P("Tabla 3", "Houston sumó más personas que Phoenix, pero Phoenix creció más en porcentaje. ¿Por qué?", ["Phoenix partía de una población más pequeña", "La tabla de datos tiene un error en esa fila", "Houston perdió habitantes en esos diez años"], 0,
   {1: "Las dos cifras son correctas: miden cosas distintas.", 2: "Houston sumó más de 200&#8239;000 personas."}, "El porcentaje compara el cambio con lo que había al principio: 162&#8239;507 es mucho para 1.4 millones.")}"""

    s5 = f"""<p>En el GED, muchas preguntas de gráficas terminan igual: «¿Qué conclusión apoyan los datos?». Las opciones incorrectas suelen caer en una de estas trampas:</p>
{C.tabla("Trampas comunes al sacar conclusiones de una gráfica", ["Trampa", "Ejemplo con los datos del censo"],
         [["Va más allá de los datos", "«Chicago seguirá creciendo hasta 2030». Los datos llegan a 2020; no dicen nada del futuro."],
          ["Inventa una causa", "«Phoenix creció porque tiene mejor clima». La tabla dice cuánto creció, no por qué."],
          ["Confunde números y porcentaje", "«Houston creció más que Phoenix». En personas, sí; en porcentaje, no."],
          ["Generaliza de más", "«Todas las ciudades de los Estados Unidos crecieron». La tabla solo tiene cinco ciudades."]])}
<p>Una <strong>conclusión válida</strong> dice solo lo que se puede comprobar en la gráfica o en la tabla, y muchas veces compara dos series:</p>
<div class="texto-breve"><p>«Las cinco ciudades crecieron entre 2010 y 2020, pero Chicago fue la que menos creció, tanto en personas como en porcentaje».</p></div>
{P("Conclusión 1", "¿Qué conclusión respaldan los datos del censo?", ["Chicago creció poco porque mucha gente se mudó a Phoenix.", "Las cinco ciudades seguirán creciendo igual hasta el año 2030.", "Las cinco ciudades crecieron, y Chicago fue la que menos creció."], 2,
   {0: "Inventa una causa: la tabla no dice por qué.", 1: "Va más allá de los datos: habla del futuro."}, "Se comprueba en la tabla.")}
{P("Conclusión 2", "¿Qué conclusión respaldan los datos de temperatura?", ["En Chicago, el mes más caluroso del año es julio.", "En Chicago hace más calor cada año que pasa.", "Los veranos de Chicago son más calurosos que los de Phoenix."], 0,
   {1: "La gráfica muestra promedios por mes, no años distintos.", 2: "La gráfica no tiene datos de Phoenix."}, "La gráfica muestra <strong>julio</strong> como el mes más alto en las dos series.")}
{P("Conclusión 3", "«Todas las grandes ciudades de los Estados Unidos crecieron más de un 1&nbsp;%». ¿Qué trampa tiene?", ["Inventa una causa que la tabla no da", "Generaliza de más: la tabla solo tiene cinco ciudades", "Confunde el cambio en números con el porcentaje"], 1,
   {0: "No habla de causas.", 2: "Usa el porcentaje correctamente."}, "Para las cinco ciudades de la tabla es cierto, pero no se sabe nada de las demás: <strong>generaliza de más</strong>.")}
<h3>Una nota sobre los mapas temáticos</h3>
<p>Un <strong>mapa temático</strong> pinta cada estado o condado según un dato; por ejemplo, de claro a oscuro según su población. Se lee igual que una gráfica: primero el título y la leyenda (qué valor corresponde a cada tono), y después el mapa. Las mismas trampas valen: un mapa dice <em>dónde</em>, no <em>por qué</em>.</p>
{C.caja("tip", "Si tiene con quién practicar", "<p>«Compare las series». Cada uno elige una ciudad de la tabla y le cuenta al otro cómo cambió, en personas y en porcentaje. Después escriban juntos una conclusión que compare las dos ciudades sin caer en ninguna trampa.</p>")}"""

    secciones = [("s1", "Repaso: las partes de una gráfica", s1), ("s2", "La gráfica de doble barra", s2), ("s3", "La gráfica de líneas múltiples", s3),
                 ("s4", "La tabla de varias columnas", s4), ("s5", "Conclusiones que los datos respaldan", s5)]
    tarea = [("Su comparación.", "Elija dos ciudades de la tabla y escriba un párrafo que compare su cambio en personas y en porcentaje."),
             ("Su gráfica.", "Con la temperatura máxima y mínima de Chicago, escriba tres oraciones: un valor, una tendencia y una diferencia entre las dos series."),
             ("Una gráfica real.", "Busque en un periódico o en internet una gráfica con dos o más series (por ejemplo, «gráfica» más un tema que le interese). Escriba qué representa cada serie y una conclusión que los datos respalden.")]
    quiz = [
        ("En una gráfica con varias series, ¿qué parte dice qué representa cada barra o línea?", ["La leyenda", "El título", "La fuente"], 0, {1: "El título dice de qué trata toda la gráfica.", 2: "La fuente dice quién reunió los datos."}, "La <strong>leyenda</strong>."),
        ("Según la gráfica de doble barra, ¿cuántos habitantes tenía Phoenix en 2010?", ["Unos 1.4 millones", "Unos 1.6 millones", "Unos 2.1 millones"], 0, {1: "Esa es la barra rayada: 2020.", 2: "Ese es Houston en 2010."}, "Barra lisa de Phoenix: <strong>1.4 millones</strong>."),
        ("¿Para qué sirve una gráfica de doble barra?", ["Para comparar dos momentos o dos grupos en cada categoría", "Para mostrar las partes de un total que suman el cien por ciento", "Para mostrar una sola serie de datos a lo largo del tiempo"], 0, {1: "Eso lo hace una gráfica circular.", 2: "Eso lo hace una gráfica de una sola línea."}, "Compara <strong>dos momentos o dos grupos</strong>."),
        ("En la gráfica, las dos barras de Chicago se ven iguales (2.7). ¿Qué muestra la tabla?", ["Que creció un poco: 50&#8239;790 personas", "Que no cambió nada en esos diez años", "Que perdió unas 50&#8239;000 personas"], 0, {1: "El redondeo esconde el cambio.", 2: "El cambio es positivo."}, "Creció <strong>50&#8239;790 personas</strong>: el redondeo lo esconde."),
        ("¿Cuál es la temperatura máxima promedio de julio en Chicago?", ["85&nbsp;°F", "66&nbsp;°F", "83&nbsp;°F"], 0, {1: "Esa es la mínima de julio.", 2: "Esa es la máxima de agosto."}, "<strong>85&nbsp;°F</strong>."),
        ("¿En qué mes es <strong>mayor</strong> la diferencia entre la máxima y la mínima?", ["Mayo (20 grados)", "Julio (19 grados)", "Enero (13 grados)"], 0, {1: "Reste mes por mes: mayo da 71 − 51.", 2: "Enero tiene la diferencia más pequeña."}, "<strong>Mayo</strong>: 71 − 51 = 20 grados."),
        ("¿Qué muestra el cambio <strong>en porcentaje</strong>?", ["Cuánto creció algo comparado con lo que tenía", "Cuántas personas exactas se sumaron en total", "La población total que había al final del periodo"], 0, {1: "Eso es el cambio en números.", 2: "Eso es la población de 2020."}, "Cuánto creció <strong>comparado con lo que tenía</strong>."),
        ("Según la tabla, ¿qué ciudad creció menos en porcentaje?", ["Chicago", "Los Ángeles", "Phoenix"], 0, {1: "Los Ángeles creció 2.8&nbsp;%.", 2: "Phoenix creció más que todas."}, "<strong>Chicago</strong>: 1.9&nbsp;%."),
        ("¿Cuál es el primer paso para leer una tabla de varias columnas?", ["Leer los encabezados de las columnas", "Sumar todos los números de la tabla", "Buscar el número más grande de todos"], 0, {1: "No hace falta sumar.", 2: "Primero hay que saber qué mide cada columna."}, "Leer los <strong>encabezados</strong>."),
        ("«Phoenix creció porque tiene mucho sol». ¿Por qué no es una conclusión válida?", ["Los datos dicen cuánto creció, no por qué", "Phoenix no creció entre 2010 y 2020", "La tabla dice que Phoenix tiene poco sol"], 0, {1: "Phoenix sí creció.", 2: "La tabla no habla del sol."}, "Inventa una <strong>causa</strong>."),
        ("¿Qué conclusión respalda la tabla del censo?", ["Houston sumó más personas que Phoenix, pero creció menos en porcentaje.", "Houston creció más que Phoenix en personas y también en porcentaje.", "Houston y Phoenix serán más grandes que Chicago en el año 2030."], 0, {1: "En porcentaje creció más Phoenix.", 2: "Habla del futuro."}, "Distingue <strong>números y porcentaje</strong>."),
        ("En un mapa temático que pinta los estados de claro a oscuro, ¿qué se lee primero?", ["El título y la leyenda de los tonos", "El estado que tiene el color más oscuro", "El nombre de la capital de cada estado"], 0, {1: "Sin la leyenda no se sabe qué significa el tono.", 2: "No es lo que mide el mapa."}, "El <strong>título y la leyenda</strong>."),
    ]
    filas = [
        ("Leyenda y series", "Leo la leyenda y no confundo las series.", "A veces confundo la lisa y la rayada.", "No sé cuál es cuál (<a href=\"#s2\">repase la sección 2</a>)."),
        ("Líneas múltiples", "Leo un valor, una tendencia y una diferencia.", "Leo valores, pero no diferencias.", "Me pierdo entre las líneas (<a href=\"#s3\">repase la sección 3</a>)."),
        ("Números y porcentaje", "Distingo el cambio en números del cambio en porcentaje.", "A veces los confundo.", "No veo la diferencia (<a href=\"#s4\">repase la sección 4</a>)."),
        ("Conclusiones", "Elijo la conclusión que los datos respaldan y reconozco las trampas.", "Reconozco algunas trampas.", "Elijo la que suena mejor (<a href=\"#s5\">repase la sección 5</a>)."),
    ]
    cierre = "<p>Ya lee gráficas con varias series y tablas de varias columnas, y elige las conclusiones que los datos respaldan. En la próxima lección leerá un <strong>texto con datos</strong> y distinguirá hechos, juicios y especulaciones.</p>"
    glosario = [("Serie", "Grupo de datos que se mide igual y se representa con el mismo tipo de barra o de línea."),
                ("Leyenda", "Cuadro que dice qué representa cada color, trama o tipo de línea."),
                ("Cambio absoluto", "Cuánto cambió algo, en números: «sumó 50&#8239;790 personas»."),
                ("Cambio relativo", "Cuánto cambió algo comparado con lo que tenía, en porcentaje: «creció un 1.9&nbsp;%»."),
                ("Mapa temático", "Mapa que pinta cada zona según un dato, con una leyenda de tonos.")]
    conexion = ("<p>En el Tema 6 del Nivel 2 leyó gráficas sencillas y textos con datos. Hoy las gráficas tienen dos series, y las tablas, varias columnas.</p>"
                "<p><strong>Lo que necesita:</strong> su cuaderno y, si quiere, una calculadora para las restas.</p>")
    estd = LE.estandares(["R.9.1/R.7.1", "R.7.4", "R.2.8"], base=["R.8.4"])
    return C.pagina_leccion(N, LE.titulo(N), "Dos series, una conclusión.", ["Gráficas", "Tablas", "Datos"],
                            ["<strong>Leer</strong> la leyenda y no confundir las series.", "<strong>Leer</strong> un valor, una tendencia y una diferencia en una gráfica de líneas.",
                             "<strong>Distinguir</strong> el cambio en números del cambio en porcentaje.", "<strong>Elegir</strong> la conclusión que los datos respaldan."],
                            estd, conexion, secciones, tarea, quiz, filas, cierre, ("6-2", LE.titulo("6-2")), glosario, P)


# ---------- Práctica (datos de ejemplo) ----------
DB = [("Docenas de pan vendidas por la mañana y por la tarde", ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"], "día", ("Mañana", "Tarde"), [[12, 15, 10, 14, 18], [8, 9, 13, 11, 16]], 20, 5, "Docenas"),
      ("Estudiantes inscritos en clases de GED y de inglés", ["Otoño", "Invierno", "Primavera", "Verano"], "trimestre", ("GED", "Inglés"), [[45, 38, 50, 20], [60, 55, 48, 30]], 70, 10, "Estudiantes"),
      ("Horas de estudio planeadas y reales de Ana, por semana", ["Semana 1", "Semana 2", "Semana 3", "Semana 4", "Semana 5"], "semana", ("Planeadas", "Reales"), [[6, 6, 8, 8, 10], [5, 7, 6, 8, 7]], 12, 2, "Horas")]
LI = [("Precio de un galón de leche y de un galón de gasolina, en dólares", ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio"], ("Leche", "Gasolina"), [[3.8, 3.9, 4.0, 4.0, 4.1, 4.2], [3.2, 3.5, 3.9, 4.3, 4.0, 3.7]], 3, 4.5, 0.5, "Dólares", 1, "",
       [("¿Cuánto costaba la gasolina en abril?", ["4.3 dólares", "4.0 dólares", "3.9 dólares"], "Línea discontinua (cuadrados), abril: 4.3. El 4.0 es la leche ese mes."),
        ("¿En qué mes costó más la gasolina que la leche?", ["Solo en abril", "De marzo a junio", "En ningún mes"], "Solo en abril la línea discontinua pasa por encima de la continua."),
        ("¿Qué serie cambió más de un mes a otro?", ["La gasolina: subió y luego bajó", "La leche: subió y luego bajó", "Las dos cambiaron por igual"], "La leche sube poco a poco; la gasolina sube rápido y después baja.")]),
      ("Visitantes a dos bibliotecas del barrio, en cientos", ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio"], ("Biblioteca Norte", "Biblioteca Sur"), [[12, 14, 15, 15, 18, 20], [16, 15, 14, 13, 13, 12]], 10, 22, 2, "Cientos de visitantes", None, "",
       [("¿En qué mes recibió la Biblioteca Norte más visitantes que la Sur por primera vez?", ["Marzo", "Febrero", "Abril"], "En marzo la línea continua (15) pasa por encima de la discontinua (14)."),
        ("¿Cómo cambiaron las dos series de enero a junio?", ["La Norte subió y la Sur bajó", "Las dos subieron cada mes", "La Norte bajó y la Sur subió"], "La línea continua sube; la discontinua baja."),
        ("En junio, ¿cuántos cientos de visitantes más tuvo la Norte que la Sur?", ["8 cientos", "20 cientos", "4 cientos"], "20 − 12 = 8. Se restan las dos series en el mismo mes.")]),
      ("Temperatura del agua en dos vasos que se enfrían, en °F", ["0", "5", "10", "15", "20", "25"], ("Vaso con tapa", "Vaso sin tapa"), [[180, 170, 161, 153, 146, 140], [180, 160, 144, 131, 121, 113]], 100, 190, 10, "Grados Fahrenheit", None, "Minutos",
       [("¿A qué temperatura estaba el vaso sin tapa a los 10 minutos?", ["144&nbsp;°F", "161&nbsp;°F", "131&nbsp;°F"], "Línea discontinua (cuadrados), 10 minutos: 144. El 161 es el vaso con tapa."),
        ("¿Qué vaso se enfrió más rápido?", ["El vaso sin tapa", "El vaso con tapa", "Los dos por igual"], "Su línea baja más empinada: perdió 67 grados frente a 40."),
        ("¿Cuántos grados de diferencia hay entre los dos vasos a los 25 minutos?", ["27 grados", "40 grados", "67 grados"], "140 − 113 = 27."),
        ("¿En qué momento tenían los dos vasos la misma temperatura?", ["Al principio, en el minuto 0", "A los 25 minutos, al final", "En ningún momento del experimento"], "Las dos líneas salen del mismo punto: 180&nbsp;°F.")])]
EJ = '<p class="fuente">Datos de ejemplo.</p>'


def g_db(d):
    t, cats, nc, s, v, mx, paso, ej = d
    return G.barras_dobles(t, cats, [(s[0], v[0]), (s[1], v[1])], mx, paso, ej, tabla=False, fuente="Datos de ejemplo.")


def g_li(d):
    t, cats, s, v, mn, mx, paso, ej, dec, ex = d[:10]
    return G.lineas(t, cats, [(s[0], v[0]), (s[1], v[1])], mn, mx, paso, ej, ejeX=ex, dec=dec, tabla=False, fuente="Datos de ejemplo.")


def tabla_mini(cap, cols, filas):
    th = "".join(f'<th scope="col">{c}</th>' for c in cols)
    tr = "".join(f'<tr><th scope="row">{f[0]}</th>' + "".join(f"<td>{x}</td>" for x in f[1:]) + "</tr>" for f in filas)
    return f'<table class="tabla"><caption>{cap}</caption><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>' + EJ


TA1 = tabla_mini("Inscripciones en clases para adultos en cuatro centros", ["Centro", "2023", "2024", "Cambio", "Cambio (%)"],
                 [["Norte", 400, 460, "+60", "+15&nbsp;%"], ["Sur", 1200, 1290, "+90", "+7.5&nbsp;%"], ["Este", 250, 300, "+50", "+20&nbsp;%"], ["Oeste", 800, 760, "−40", "−5&nbsp;%"]])
TA2 = tabla_mini("Precio en dólares de tres productos en tres tiendas", ["Producto", "Tienda A", "Tienda B", "Tienda C"],
                 [["Arroz (5 lb)", "4.50", "3.99", "4.25"], ["Frijoles (2 lb)", "2.79", "3.10", "2.49"], ["Leche (1 galón)", "4.20", "3.85", "3.95"], ["Total", "11.49", "10.94", "10.69"]])


def it(enun, ops, exp, pista):
    return {"enun": enun, "ops": ops, "ok": 0, "pista": pista, "exp": exp}


def practica():
    pdb = "Revise la leyenda: ¿cuál es la barra lisa y cuál la rayada? Después busque la categoría."
    m1 = []
    for d in DB:
        t, cats, nc, s, v, mx, paso, ej = d
        g = g_db(d)
        for k, i in ((0, 1), (1, len(cats) - 1)):
            ok = v[k][i]
            cand = [ok, v[1 - k][i], v[k][i - 1], ok + paso, ok - paso]
            ops = []
            for c in cand:
                if c not in ops and c >= 0:
                    ops.append(c)
            m1.append(it(g + f"<p><strong>En «{cats[i]}», ¿cuánto vale la barra «{s[k]}»?</strong></p>", [str(x) for x in ops[:3]],
                         f"Barra {'rayada' if k else 'lisa'} de «{cats[i]}»: <strong>{ok}</strong>. Primero la leyenda, después la categoría.", pdb))
        sup = [c for i, c in enumerate(cats) if v[1][i] > v[0][i]]
        if len(sup) == 1:
            otras = [c for c in cats if c != sup[0]][:2]
            m1.append(it(g + f"<p><strong>¿En qué {nc} fue mayor «{s[1]}» que «{s[0]}»?</strong></p>", [sup[0]] + otras,
                         f"En {sup[0]} la barra rayada es más alta que la lisa. En los demás es al revés o son iguales.", pdb))
        df = [abs(a - b) for a, b in zip(v[0], v[1])]
        m = max(df)
        if df.count(m) == 1:
            im = df.index(m)
            resto = sorted([i for i in range(len(cats)) if i != im], key=lambda i: -df[i])
            m1.append(it(g + f"<p><strong>¿En qué {nc} es mayor la diferencia entre las dos series?</strong></p>", [cats[im], cats[resto[0]], cats[resto[1]]],
                         f"En {cats[im]} hay {m} de diferencia; en {cats[resto[0]]}, {df[resto[0]]}. Reste las dos barras de cada {nc}.", pdb))
    pli = "¿Cuál es la línea continua y cuál la discontinua? Lea la leyenda y después el punto que le piden."
    m2 = [it(g_li(d) + f"<p><strong>{q}</strong></p>", ops, exp, pli) for d in LI for q, ops, exp in d[10]]
    pta = "Busque primero la fila y después la columna; lea bien el encabezado."
    m3 = [it(TA1 + f"<p><strong>{q}</strong></p>", ops, exp, pta) for q, ops, exp in [
        ("¿Cuántos estudiantes tenía el centro Sur en 2024?", ["1290", "1200", "90"], "Fila Sur, columna 2024. 1200 es 2023 y 90 es el cambio."),
        ("¿Qué centro sumó más estudiantes?", ["Sur, con 90 más", "Este, con un 20&nbsp;% más", "Norte, con 60 más"], "Columna «Cambio» en números: +90 es la más alta."),
        ("¿Qué centro creció más en porcentaje?", ["Este, con un 20&nbsp;%", "Sur, con 90 estudiantes", "Norte, con un 15&nbsp;%"], "Columna «Cambio (%)»: +20&nbsp;% es la más alta."),
        ("¿Qué centro perdió estudiantes?", ["Oeste", "Este", "Norte"], "Su cambio es negativo: −40, un 5&nbsp;% menos."),
        ("Sur sumó 90 estudiantes y Este solo 50, pero Este creció más en porcentaje. ¿Por qué?", ["Este empezó con muchos menos estudiantes", "Sur perdió estudiantes durante el año 2024", "La columna del porcentaje tiene un error"], "50 es mucho para 250 (un 20&nbsp;%); 90 es poco para 1200 (un 7.5&nbsp;%).")]]
    m3 += [it(TA2 + f"<p><strong>{q}</strong></p>", ops, exp, pta) for q, ops, exp in [
        ("¿En qué tienda es más barata la leche?", ["Tienda B", "Tienda C", "Tienda A"], "Fila «Leche»: 3.85 es el precio más bajo."),
        ("¿En qué tienda sale más barata la compra completa?", ["Tienda C", "Tienda B", "Tienda A"], "Fila «Total»: 10.69. Aunque la B tiene la leche y el arroz más baratos, la C gana en el total."),
        ("¿Cuánto cuestan los frijoles en la Tienda A?", ["2.79 dólares", "2.49 dólares", "4.50 dólares"], "Fila «Frijoles», columna «Tienda A». 2.49 es la Tienda C y 4.50 es el arroz."),
        ("¿Qué producto es más barato en la Tienda C que en las otras dos?", ["Los frijoles", "La leche", "El arroz"], "Frijoles: 2.49 en C, frente a 2.79 y 3.10.")]]
    gdb, gli = g_db(DB[1]), g_li(LI[2])
    pco = "¿Se puede comprobar en los datos? ¿O inventa una causa, generaliza de más o habla del futuro?"
    Q = "<p><strong>¿Qué conclusión respaldan los datos?</strong></p>"
    m4 = [it(e + Q, ops, exp, pco) for e, ops, exp in [
        (TA1, ["El centro Oeste fue el único que perdió estudiantes en 2024.", "El centro Oeste perdió estudiantes porque subió el precio.", "Todos los centros de la ciudad crecieron en 2024.", "El centro Este será el más grande en el año 2030."], "Se comprueba en la tabla. Las otras inventan una causa, contradicen los datos o predicen el futuro."),
        (TA2, ["La Tienda C tiene el total más bajo de los tres productos.", "La Tienda C es la más barata en todos los productos.", "La Tienda B tiene los productos de mejor calidad.", "Los precios de la Tienda A subirán el mes próximo."], "La C gana en el total, pero no en todos los productos: el arroz y la leche están más baratos en la B."),
        (gdb, ["En casi todos los trimestres hubo más estudiantes de inglés que de GED.", "Hay más estudiantes de inglés porque las clases son más fáciles.", "En verano todos los programas para adultos tienen menos estudiantes.", "El próximo otoño habrá 60 estudiantes de inglés otra vez."], "Solo en primavera hubo más de GED. Las otras opciones inventan una causa, generalizan o adivinan el futuro."),
        (gli, ["La tapa hizo que el agua se enfriara más despacio en este experimento.", "Las tapas de todos los vasos mantienen el agua caliente durante horas.", "Después de una hora el agua de los dos vasos tendrá la misma temperatura.", "El vaso sin tapa se enfrió más porque era de un material diferente."], "Es lo que muestran las dos líneas. Las otras opciones generalizan, predicen o inventan una causa que la gráfica no muestra."),
        (gli, ["A los 25 minutos, el vaso con tapa estaba 27 grados más caliente.", "El vaso con tapa se enfrió más rápido que el vaso sin tapa.", "A los 25 minutos, los dos vasos tenían ya la misma temperatura.", "El vaso sin tapa estaba más caliente al principio del experimento."], "140 − 113 = 27. Las otras opciones contradicen la gráfica."),
        (TA1, ["Sur sumó más estudiantes, pero Este creció más en porcentaje.", "Sur creció más que Este en número y también en porcentaje.", "Este sumó más estudiantes que ningún otro de los centros.", "Norte y Este crecieron exactamente el mismo número de estudiantes."], "Distingue el cambio en números (Sur: +90) del cambio en porcentaje (Este: +20&nbsp;%).")]]
    mods = [("doble-barra", "Gráficas de doble barra", C.om("m1", "Lea la leyenda y responda sobre la gráfica.")),
            ("lineas", "Líneas múltiples", C.om("m2", "¿Cuál es la línea continua y cuál la discontinua? Responda sobre la gráfica.")),
            ("tablas", "Tablas de varias columnas", C.om("m3", "Cruce la fila con la columna para encontrar el dato.")),
            ("conclusion", "La conclusión válida", C.om("m4", "Elija la conclusión que se puede comprobar en los datos."))]
    js = (C.js_datos("M1", m1) + C.js_datos("M2", m2) + C.js_datos("M3", m3) + C.js_datos("M4", m4)
          + 'creaBanco("m1", M1);\ncreaBanco("m2", M2);\ncreaBanco("m3", M3);\ncreaBanco("m4", M4);\n')
    return C.pagina_practica(N, LE.titulo(N), "Cuatro actividades · los ejercicios cambian cada vez · dos intentos en cada uno", mods, js)


if __name__ == "__main__":
    LE.construye(N, leccion, practica, horas="Unas 3 horas")
