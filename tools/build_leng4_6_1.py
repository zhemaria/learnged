# -*- coding: utf-8 -*-
"""LearnGED · Artes del lenguaje (español) · Nivel 4 · Lección 6.1 · Del texto a la gráfica y de la gráfica al texto.
Fuente: clases_leng4/clase_6-1.html (GEDparaHispanos) y gramatica/n4-l6-1.html, adaptadas al marco de LearnGED.
Datos reales: bitácora del experimento de la luz del prof. José M. Fernández (14 de septiembre al 12 de octubre de 2026),
los mismos de la Lección 6.3 del Nivel 3. Los demás datos son de ejemplo.
Uso: python3 tools/build_leng4_6_1.py
"""
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_es as LE
from leng_es import C
import graf3 as G
from mini4 import mini
from build_leng2_7_1 import taller
from build_leng3_6_1 import it

LE.nivel(4)
N = "6-1"
DIAS = [0, 2, 4, 6, 8, 10, 14, 20, 21]
ALT = {"A": [1.2, 1.8, 2.5, 3.4, 4.5, 5.8, 7.5, 9.5, 10.2], "B": [1.1, 2.1, 3.5, 5.0, 7.2, 9.1, 11.5, 13.8, 14.5], "C": [1.3, 2.8, 5.2, 8.5, 11.0, 13.5, 16.2, 18.1, 18.8]}
F_EXP = "Experimento del prof. José M. Fernández, del 14 de septiembre al 12 de octubre de 2026 (el mismo de la Lección 6.3 del Nivel 3)."
L3 = "/es/artes-del-lenguaje/nivel-3/leccion-6-3.html"


def c(x): return f'<span class="sb sb-s" data-t="cifra">{x}</span>'


INF = [f"Se sembraron {c('nueve semillas')} de frijol en {c('tres macetas')} iguales, con el mismo sustrato y {c('60&nbsp;ml')} de agua cada dos días. El día 0, ya germinadas, las plantas medían en promedio {c('1.2&nbsp;cm')} en la maceta A, {c('1.1&nbsp;cm')} en la B y {c('1.3&nbsp;cm')} en la C. Ese día, la maceta A se colocó junto a una ventana (luz plena), la B en un rincón (poca luz) y la C dentro de una caja cerrada en un clóset (oscuridad).",
       f"Las tres plantas crecieron durante los {c('21 días')}, pero a ritmos muy distintos. Al final, las de la maceta C eran las más altas, con {c('18.8&nbsp;cm')} de promedio; las de la B alcanzaron {c('14.5&nbsp;cm')} y las de la A, {c('10.2&nbsp;cm')}. Es decir, las plantas en oscuridad multiplicaron por diez su altura en solo diez días: de {c('1.3&nbsp;cm')} el día 0 a {c('13.5&nbsp;cm')} el día 10.",
       f"La altura no lo dice todo. Las plantas de la A terminaron con {c('12 a 14 hojas')} grandes, de color verde oscuro y tallos gruesos. Las de la C solo tenían {c('2 hojas')} muy pequeñas, eran de color blanco o amarillo y no podían sostenerse solas."]


def leccion():
    P = C.Practicas()
    s1 = f"""<p>En el Nivel 3 aprendió a leer gráficas de doble barra y de líneas múltiples. En este nivel da el paso siguiente: <strong>pasar de un formato a otro</strong>. Un informe dice los datos con palabras; usted los convierte en una gráfica. Una gráfica muestra una tendencia; usted la describe con precisión. En las pruebas de Ciencias y de Estudios Sociales del GED, y también en Artes del lenguaje, hay preguntas que piden exactamente eso. En este tema trabajará con un experimento real: el de las plantas de frijol de la <a href="{L3}">Lección 6.3 del Nivel 3</a>.</p>
<p>Antes de dibujar una gráfica, pregúntese qué quiere que se vea. Cada tipo responde a una pregunta distinta:</p>
{C.tabla("Qué representación elegir según la pregunta que se quiere responder", ["Si quiere mostrar…", "Use…", "Ejemplo"],
         [["Cómo cambia algo a lo largo del tiempo", "Gráfica de líneas", "La altura de una planta día a día."],
          ["Una comparación entre categorías", "Gráfica de barras", "La altura final de tres plantas."],
          ["Las partes de un todo (que suman 100&nbsp;%)", "Gráfica circular", "Cómo se reparte un presupuesto."],
          ["Cifras exactas para consultar", "Tabla", "Las mediciones de cada día."]])}
{P("Tipo 1", "El presupuesto de una familia se reparte así: renta 40&nbsp;%, comida 25&nbsp;%, transporte 15&nbsp;%, otros 20&nbsp;%. ¿Qué gráfica elige?", ["Gráfica de líneas", "Gráfica circular", "Gráfica de barras con eje desde 15"], 1,
   {0: "No hay cambio en el tiempo.", 2: "El eje debe empezar en cero; y son partes de un todo."}, "Partes de un todo que suman <strong>100&nbsp;%</strong>.")}"""

    mod = "".join(f'<p><span class="num-p" aria-hidden="true">{i}</span>{p}</p>' for i, p in enumerate(INF, 1))
    plano = "Informe: la luz y el crecimiento del frijol. " + " ".join(re.sub("<[^>]+>", "", p).replace("&nbsp;", " ") for p in INF)
    s2 = f"""<p>Lea el informe. En su cuaderno, haga una tabla con las cifras que encuentre antes de mirar la sección 3. Después pulse <strong>Marcar las cifras</strong> para comprobar que no se le escapó ninguna.</p>
<p>{LE.escuchar(plano, "Escuchar el informe")} <button type="button" class="btn-sec" id="btn-61" aria-pressed="false">Marcar las cifras</button></p>
<div class="articulo lectura-sub" id="inf-61"><p><strong>Informe: la luz y el crecimiento del frijol</strong></p>{mod}</div>
<p class="leyenda-partes" id="ley-61"><span class="ley-s">Cifra (subrayado continuo)</span></p>
<p class="fuente">Informe escrito para esta lección con los datos de la bitácora. {F_EXP}</p>
<script>(function(){{var b=document.getElementById("btn-61"),t=document.getElementById("inf-61"),l=document.getElementById("ley-61");b.addEventListener("click",function(){{var on=t.classList.toggle("sub-on");l.classList.toggle("ver",on);b.setAttribute("aria-pressed",on?"true":"false");b.textContent=on?"Ocultar las marcas":"Marcar las cifras";}});}})();</script>
{P("Informe 1", "Según el informe, ¿cuánto medían en promedio las plantas de la maceta B al final?", ["10.2&nbsp;cm", "14.5&nbsp;cm", "18.8&nbsp;cm"], 1,
   {0: "Es la maceta A.", 2: "Es la maceta C."}, "La B quedó en medio: <strong>14.5&nbsp;cm</strong>.")}"""

    g = G.lineas("Altura promedio de las plantas de cada maceta, en centímetros", [f"{d}" for d in DIAS],
                 [("A · luz plena", ALT["A"]), ("B · poca luz", ALT["B"]), ("C · oscuridad", ALT["C"])], 0, 20, 4, "Centímetros", ejeX="Día del experimento",
                 dec=1, nc="Día", unidad="altura promedio en cm", fuente=F_EXP, valores=False, xs=DIAS, alto=380)
    s3 = f"""<p>El informe da solo algunas cifras. La bitácora del experimento tiene todas las mediciones. Así se ven en una gráfica de líneas, la forma adecuada para mostrar un cambio a lo largo del tiempo. Las líneas se distinguen también por el trazo y por la forma del marcador, y debajo está la tabla con los mismos datos.</p>
{g}
{C.caja("tip", "Los pasos para traducir un texto a una gráfica", "<p>(1) Identifique qué se mide (la altura) y respecto a qué (los días); (2) haga la tabla con todas las cifras; (3) elija el tipo de gráfica según la pregunta; (4) ponga título, ejes con unidades y una leyenda; (5) empiece el eje en cero para no exagerar las diferencias.</p>")}
{P("Gráfica 1", "¿Por qué una gráfica de <strong>líneas</strong> es la adecuada para estos datos?", ["Porque muestra un cambio a lo largo del tiempo", "Porque los datos suman 100&nbsp;%", "Porque compara categorías sin orden"], 0,
   {1: "No son partes de un todo.", 2: "Los días tienen un orden: es tiempo."}, "La altura cambia <strong>día a día</strong>.")}"""

    s4 = f"""<p>Describir una gráfica no es repetir todos los números: es decir qué muestra, con los datos justos para probarlo. Una buena descripción tiene tres partes:</p>
<ol class="pasos"><li><strong>Qué se mide:</strong> «La gráfica muestra la altura promedio de tres grupos de plantas durante 21 días».</li>
<li><strong>La tendencia general:</strong> «Las tres crecen, pero a ritmos distintos».</li>
<li><strong>Las comparaciones clave, con cifras:</strong> «Las plantas en oscuridad terminan con 18.8&nbsp;cm, casi el doble que las de luz plena (10.2&nbsp;cm)».</li></ol>
{C.tabla("Verbos y expresiones precisos para describir datos", ["Para decir…", "Expresiones precisas"],
         [["Que algo sube", "<em>aumenta, crece, se duplica, se triplica, sube de… a…</em>"], ["Que algo baja", "<em>disminuye, cae, se reduce a la mitad, baja de… a…</em>"],
          ["Que no cambia", "<em>se mantiene, se estabiliza</em>"], ["Una comparación", "<em>supera a, es casi el doble de, la diferencia es de…</em>"],
          ["El ritmo", "<em>crece rápidamente al principio y después más despacio</em>"]])}
{C.caja("ojo", "No describa más de lo que muestra", "<p>La gráfica dice que las plantas en oscuridad crecieron más; no dice que estén más sanas. Para eso hacen falta otros datos (las hojas y el color, que están en la bitácora y en el informe).</p>")}
{P("Describir 1", "¿Qué descripción de la maceta C es la más precisa?", ["Crece siempre al mismo ritmo durante los 21 días", "Crece muy deprisa los primeros 10 días y después más despacio", "Deja de crecer por completo después del día 10"], 1,
   {0: "12.2&nbsp;cm en 10 días y 5.3&nbsp;cm en los 11 siguientes no es el mismo ritmo.", 2: "Sigue creciendo hasta 18.8&nbsp;cm."}, "De 1.3 a 13.5&nbsp;cm en diez días; después, más despacio.")}"""

    s5 = f"""<p>Una gráfica puede tener todos los datos correctos y, aun así, dar una impresión falsa. Estos son los trucos más comunes:</p>
{C.tabla("Errores frecuentes en las gráficas y cómo detectarlos", ["Error", "Qué provoca", "Cómo detectarlo"],
         [["Eje que no empieza en cero", "Exagera las diferencias: 10 frente a 11 parece el doble.", "Mire el primer número del eje vertical."],
          ["Intervalos desiguales", "Deforma la tendencia (por ejemplo, días 0, 2, 4 y 20 a la misma distancia).", "Revise que el eje horizontal avance de forma regular."],
          ["Tipo de gráfica equivocado", "Una circular para datos que no suman 100&nbsp;%, o líneas para categorías.", "Pregúntese qué relación muestran los datos."],
          ["Faltan el título, las unidades o la leyenda", "No se sabe qué se mide.", "Busque qué mide cada eje y qué es cada línea."],
          ["Datos seleccionados", "Se muestran solo los años que convienen.", "Compare con la tabla completa."]])}
<div class="dos-versiones">{mini("Altura final", ["A", "B"], [10, 11], "cm", ymin=9, ymax=11.5)}{mini("Altura final", ["A", "B"], [10, 11], "cm", ymax=12)}</div>
<p class="fuente">Los mismos datos (A 10&nbsp;cm, B 11&nbsp;cm): a la izquierda, con el eje desde 9; a la derecha, desde 0. Datos de ejemplo.</p>
{C.caja("tip", "En nuestra gráfica", "<p>El eje vertical empieza en cero, y los días se colocan a su distancia real (por eso hay un hueco entre el día 14 y el 20). Si los días 14, 20 y 21 estuvieran a la misma distancia que los primeros, parecería que el crecimiento final fue más rápido de lo que fue.</p>")}
{C.caja("tip", "Si tiene con quién practicar: «Del texto a la gráfica»", "<p>Una persona lee en voz alta el párrafo 2 del informe; la otra dibuja en papel una gráfica de barras con las alturas finales. Después revisen juntas el título, los ejes y el cero.</p>")}
{P("Engaño 1", "En la gráfica de la izquierda, la barra B parece el doble que la A. ¿Qué error hay?", ["Intervalos desiguales", "El eje no empieza en cero", "Tipo de gráfica equivocado"], 1,
   {0: "El eje horizontal solo tiene dos categorías.", 2: "Las barras son adecuadas para comparar."}, "Con el eje desde 9, una diferencia de 1&nbsp;cm parece enorme.")}"""

    s6 = f"""<p><strong>Parte A · Del texto a la tabla.</strong> Lea este texto, escrito para la lección con datos de ejemplo, y escriba en el cuadro una tabla (puede usar guiones y espacios) con sus cifras:</p>
<div class="texto-breve"><p>En la biblioteca del barrio se prestaron 120 libros en enero, 150 en febrero y 90 en marzo, mes en que la biblioteca cerró dos semanas por reparaciones. En abril, ya reabierta, se prestaron 180.</p></div>
<p><strong>Parte B · De la gráfica al texto.</strong> Debajo de su tabla, describa la gráfica del experimento de la sección 3 en 4 o 5 oraciones, con las tres partes de la sección 4 y al menos tres cifras.</p>
{taller("4-6-1", "Del texto a la tabla y de la gráfica al texto", "Mes - Libros prestados / enero - 120 / … La gráfica muestra… Las tres… La maceta C…", 6, 90,
        ["muestra", "aumenta", "casi el doble", "la diferencia"], ["La tabla tiene todos los meses y sus cifras.", "Explico el dato raro de marzo con el texto.", "Mi descripción dice qué se mide, la tendencia y las comparaciones.", "Uso al menos tres cifras exactas."])}
<h3>Rúbrica: así se evaluará su trabajo</h3>
{C.tabla("Rúbrica de la traducción entre texto y representación visual: tres criterios en cuatro niveles", ["Criterio", "4 · Excelente", "3 · Bien", "2 · En camino", "1 · Inicial"],
         [["Traduce datos de texto a representación visual", "Tabla completa, ordenada y con unidades; elige bien el tipo de gráfica", "Tabla completa sin unidades", "Faltan datos", "No traduce"],
          ["Traduce de lo visual al texto", "Qué se mide, tendencia y comparaciones con cifras exactas", "Falta una de las tres partes", "Solo repite números", "Descripción incorrecta"],
          ["Integra los datos con la prosa", "Explica el dato raro (marzo) con la información del texto", "Lo menciona sin explicarlo", "No lo ve", "Contradice el texto"]])}
<p><strong>Total:</strong> 12 puntos.</p>"""

    secciones = [("s1", "La misma información, tres formas", s1), ("s2", "Texto modelo: el informe del experimento", s2), ("s3", "Del texto a la tabla y a la gráfica", s3),
                 ("s4", "De la gráfica al texto", s4), ("s5", "Gráficas que engañan", s5), ("s6", "Taller: traduzca en los dos sentidos", s6)]
    tarea = [("El taller.", "Termínelo y revíselo con la rúbrica."),
             ("Una gráfica en papel.", "Dibuje una gráfica de barras con las alturas finales de las tres macetas. Póngale título, ejes con unidades y empiece en cero."),
             ("Una gráfica de su vida.", "Busque una gráfica en una noticia o un recibo (de la luz, del agua). Escriba en tres oraciones qué muestra y compruebe si tiene alguno de los errores de la sección 5.")]
    quiz = [
        ("¿Qué gráfica muestra mejor cómo cambia algo a lo largo del tiempo?", ["De líneas", "Circular", "De barras sin orden"], 0, {1: "Esa muestra partes de un todo.", 2: "Las barras comparan categorías."}, "La de <strong>líneas</strong>."),
        ("¿Cuándo se usa una gráfica circular?", ["Para partes de un todo que suman 100&nbsp;%", "Para mostrar un cambio en el tiempo", "Para datos de cualquier tipo"], 0, {1: "Eso es la de líneas.", 2: "No."}, "Partes de un <strong>todo</strong>."),
        ("Según el informe, ¿cuánto medían las plantas de la maceta C el día 10?", ["13.5&nbsp;cm", "18.8&nbsp;cm", "1.3&nbsp;cm"], 0, {1: "Es el día 21.", 2: "Es el día 0."}, "Párrafo 2."),
        ("¿Cuál es el primer paso para traducir un texto a una gráfica?", ["Identificar qué se mide y respecto a qué", "Elegir los colores de las líneas", "Escribir el título al final"], 0, {1: "No.", 2: "No."}, "Qué se mide y respecto a qué."),
        ("¿Por qué hay un hueco entre el día 14 y el 20 en la gráfica?", ["Porque los días se colocan a su distancia real", "Porque faltan datos de esos días por error", "Porque la gráfica está mal hecha"], 0, {1: "Simplemente no se midió en esos días.", 2: "Es lo correcto."}, "Intervalos <strong>reales</strong>."),
        ("¿Qué tres partes tiene una buena descripción de una gráfica?", ["Qué se mide, la tendencia y las comparaciones con cifras", "El título, el color y el tamaño", "Todos los números, uno por uno"], 0, {1: "No.", 2: "No se trata de repetir todo."}, "Qué, tendencia y comparaciones."),
        ("La gráfica muestra que las plantas en oscuridad crecieron más. ¿Qué NO se puede afirmar solo con la gráfica?", ["Que estén más sanas", "Que sean las más altas", "Que crecieron más rápido al principio"], 0, {1: "Eso sí lo muestra.", 2: "Eso sí lo muestra."}, "La salud necesita <strong>otros</strong> datos."),
        ("«Las ventas se duplicaron de enero (50) a febrero». ¿Qué valor tiene febrero?", ["100", "52", "150"], 0, {1: "No.", 2: "Eso es triplicar."}, "Duplicar: × 2."),
        ("¿Qué efecto tiene un eje vertical que no empieza en cero?", ["Exagera las diferencias", "Reduce las diferencias", "No tiene ningún efecto"], 0, {1: "Al contrario.", 2: "Sí lo tiene."}, "10 frente a 11 parece el doble."),
        ("Una gráfica circular muestra A 40&nbsp;%, B 35&nbsp;% y C 45&nbsp;%. ¿Qué error hay?", ["Suman 120&nbsp;%: la circular no sirve", "El eje no empieza en cero", "Intervalos desiguales"], 0, {1: "Una circular no tiene eje.", 2: "No hay eje horizontal."}, "No son partes de un mismo todo."),
        ("¿Qué expresión describe «de 7 a 4 horas en cuatro días»?", ["Disminuye una hora cada día", "Se mantiene estable", "Aumenta poco a poco"], 0, {1: "Cambia.", 2: "Baja."}, "<strong>Disminuye</strong>."),
        ("En el taller, ¿qué explica el dato bajo de marzo en la biblioteca?", ["Cerró dos semanas por reparaciones", "Nadie quería leer en marzo", "Se perdieron los registros"], 0, {1: "El texto no lo dice.", 2: "El texto no lo dice."}, "Lo dice el texto."),
    ]
    filas = [
        ("Elegir la gráfica", "Elijo la representación según la pregunta.", "Elijo bien en casos claros.", "Uso cualquier gráfica (<a href=\"#s1\">repase la sección 1</a>)."),
        ("Describir datos", "Describo qué se mide, la tendencia y las comparaciones con cifras.", "Describo con algún número.", "Repito todos los números (<a href=\"#s4\">repase la sección 4</a>)."),
        ("Detectar engaños", "Reviso el eje, los intervalos y el tipo de gráfica.", "Reviso el eje.", "No me fijo (<a href=\"#s5\">repase la sección 5</a>)."),
    ]
    cierre = "<p>Ya traduce datos del texto a la gráfica y de la gráfica al texto. En la próxima lección verá cómo se relacionan la <strong>hipótesis, los datos y las conclusiones</strong>.</p>"
    glosario = [("Gráfica de líneas", "La que muestra un cambio a lo largo del tiempo."), ("Gráfica de barras", "La que compara categorías."),
                ("Gráfica circular", "La que muestra partes de un todo que suman 100&nbsp;%."), ("Tendencia", "Dirección general de los datos: sube, baja o se mantiene."),
                ("Intervalo", "Distancia entre dos valores del eje."), ("Bitácora", "Registro ordenado de las observaciones de un experimento.")]
    conexion = (f"<p>En la Lección 6.1 del Nivel 3 leyó gráficas de doble barra y de líneas múltiples, y en la <a href=\"{L3}\">6.3</a> conoció el experimento de la luz. Hoy convierte esos datos de un formato a otro.</p>"
                "<p><strong>Lo que necesita:</strong> su cuaderno, una regla y un lápiz para la tarea.</p>")
    estd = LE.estandares(["R.7.2", "R.7.3"], base=["R.7.4"])
    return C.pagina_leccion(N, LE.titulo(N), "Del texto a la gráfica, de la gráfica al texto.", ["Datos", "Ciencias"],
                            ["<strong>Elegir</strong> la representación adecuada según la pregunta.", "<strong>Traducir</strong> las cifras de un texto a una tabla y una gráfica.",
                             "<strong>Describir</strong> una gráfica con precisión y sin decir más de lo que muestra.", "<strong>Detectar</strong> las gráficas que engañan."],
                            estd, conexion, secciones, tarea, quiz, filas, cierre, ("6-2", LE.titulo("6-2")), glosario, P)


MES = ["ene", "feb", "mar", "abr"]
SEM = ["lun", "mar", "mié", "jue"]


def tb(t, q): return f'<div class="texto-breve"><p>{t}</p></div><p><strong>{q}</strong></p>'


def practica():
    TG = [("En la biblioteca se prestaron 120 libros en enero, 150 en febrero, 90 en marzo y 180 en abril.", "¿Qué gráfica representa bien estos datos?",
           [mini("Libros prestados", MES, [120, 150, 90, 180]), mini("Libros prestados", MES, [120, 150, 180, 90]), mini("Libros prestados", MES, [120, 90, 150, 180])], "Marzo es el más bajo (90) y abril el más alto (180)."),
          ("La temperatura máxima subió de 18&nbsp;°C el lunes a 22&nbsp;°C el martes y 25&nbsp;°C el miércoles, y bajó a 20&nbsp;°C el jueves.", "¿Qué gráfica la representa bien?",
           [mini("Temperatura máxima", SEM, [18, 22, 25, 20], "°C", "lineas"), mini("Temperatura máxima", SEM, [18, 25, 22, 20], "°C", "lineas"), mini("Temperatura máxima", SEM, [18, 22, 25, 28], "°C", "lineas")], "Sube hasta el miércoles y baja el jueves."),
          ("En el experimento de la luz, las alturas finales fueron: A, 10.2&nbsp;cm; B, 14.5&nbsp;cm; C, 18.8&nbsp;cm.", "¿Qué gráfica las representa bien?",
           [mini("Altura final", ["A", "B", "C"], [10.2, 14.5, 18.8], "cm"), mini("Altura final", ["A", "B", "C"], [18.8, 14.5, 10.2], "cm"), mini("Altura final", ["A", "B", "C"], [10.2, 18.8, 14.5], "cm")], "A es la más baja y C la más alta."),
          ("Quiere mostrar cómo cambió el precio de la renta cada año entre 2015 y 2025.", "¿Qué tipo de gráfica elige?", ["Gráfica de líneas", "Gráfica circular", "Una tabla de una sola fila"], "Cambio a lo largo del tiempo."),
          ("Quiere comparar cuántos alumnos hay en cinco programas del centro comunitario.", "¿Qué tipo de gráfica elige?", ["Gráfica de barras", "Gráfica de líneas", "Gráfica circular de dos partes"], "Comparación entre categorías."),
          ("El presupuesto de una familia se reparte así: renta 40&nbsp;%, comida 25&nbsp;%, transporte 15&nbsp;%, otros 20&nbsp;%.", "¿Qué tipo de gráfica elige?", ["Gráfica circular", "Gráfica de líneas", "Gráfica de barras con eje desde 15"], "Partes de un todo que suman 100&nbsp;%."),
          ("El texto dice: «Las ventas se duplicaron de enero (50) a febrero».", "¿Qué valor debe tener febrero en la gráfica?", ["100", "52", "150"], "Duplicar es multiplicar por dos."),
          ("El texto dice: «La asistencia bajó a la mitad entre el lunes (80 personas) y el viernes».", "¿Qué valor debe tener el viernes en la tabla?", ["40", "160", "78"], "La mitad de 80.")]
    GT = [(mini("Altura final de las plantas", ["A", "B", "C"], [10.2, 14.5, 18.8], "cm"), "¿Qué descripción es la más precisa?", ["La C es la más alta (18.8&nbsp;cm), casi el doble que la A (10.2&nbsp;cm); la B queda en medio.", "Las plantas crecieron mucho en esos días y la gráfica es muy interesante.", "La A es la mejor maceta de las tres porque sus plantas son las más sanas."], "Comparación con cifras; la salud no aparece en la gráfica."),
          (mini("Visitantes del parque", MES, [300, 300, 310, 305]), "¿Qué descripción es la más precisa?", ["Los visitantes se mantienen estables, alrededor de 300 al mes.", "Los visitantes aumentan mucho cada mes, de enero a abril.", "Los visitantes bajan a la mitad en abril respecto a enero."], "Las barras casi no cambian."),
          (mini("Pasajeros del tren (miles)", ["2021", "2022", "2023", "2024"], [8, 10, 12, 14], tipo="lineas"), "¿Qué descripción es la más precisa?", ["Los pasajeros aumentan de forma constante: 2000 más cada año.", "Los pasajeros se duplican cada año desde 2021 hasta 2024.", "Los pasajeros bajan poco a poco desde 2021 hasta 2024."], "De 8 a 14 mil, de dos en dos."),
          (mini("Alumnos inscritos", ["2022", "2023", "2024", "2025"], [40, 55, 80, 120]), "¿Qué afirmación muestra la gráfica?", ["Los inscritos se triplicaron entre 2022 y 2025.", "Los alumnos aprenden más cada año que pasa.", "La mayoría de los alumnos inscritos son mujeres."], "40 × 3 = 120. Las otras dos no salen de la gráfica."),
          (mini("Ventas de paraguas", MES, [20, 25, 90, 30]), "¿Qué descripción es la más precisa?", ["Las ventas suben mucho en marzo (90) y vuelven a bajar en abril (30).", "Las ventas suben sin parar, mes tras mes, de enero a abril.", "En marzo llovió más que en ningún otro mes del año."], "Lo de la lluvia es una explicación posible, no un dato de la gráfica."),
          (mini("Horas de sueño (promedio)", SEM, [7, 6, 5, 4], tipo="lineas"), "¿Qué expresión describe la tendencia?", ["Disminuye una hora cada día.", "Se mantiene estable toda la semana.", "Aumenta poco a poco hasta el jueves."], "De 7 a 4."),
          (mini("Altura de la maceta C", ["día 0", "día 10", "día 21"], [1.3, 13.5, 18.8], "cm", "lineas"), "¿Qué descripción es la más precisa?", ["Crece muy deprisa los primeros 10 días y después más despacio.", "Crece siempre al mismo ritmo durante los 21 días.", "Deja de crecer por completo después del día 10."], "12.2&nbsp;cm en 10 días; 5.3&nbsp;cm en los 11 siguientes.")]
    ERR = ["El eje no empieza en cero", "Intervalos desiguales", "Tipo de gráfica equivocado", "Los datos no coinciden con el texto"]
    ER = [(mini("Altura final", ["A", "B"], [10, 11], "cm", ymin=9, ymax=11.5), "La barra B parece el doble que la A. ¿Qué error hay?", 0, "Con el eje desde 9, una diferencia de 1&nbsp;cm parece enorme."),
          (mini("Pasajeros (miles)", ["2010", "2011", "2012", "2020"], [8, 9, 10, 15], tipo="lineas"), "Los años están a la misma distancia. ¿Qué error hay?", 1, "Entre 2012 y 2020 hay ocho años, no uno: parece un salto brusco."),
          ('<div class="texto-breve"><p>Una gráfica de líneas une con una línea las ventas de cinco tiendas distintas: Norte, Sur, Este, Oeste y Centro.</p></div>', "¿Qué error hay?", 2, "Las tiendas son categorías: corresponde una gráfica de barras."),
          (mini("Libros prestados", MES, [120, 150, 90, 180]), "El texto dice: «En marzo se prestaron 190 libros, el mejor mes». ¿Qué error hay?", 3, "La gráfica muestra 90 en marzo, y el mejor mes es abril."),
          ('<div class="texto-breve"><p>Una gráfica circular muestra: A 40&nbsp;%, B 35&nbsp;%, C 45&nbsp;%.</p></div>', "¿Qué error hay?", 2, "Suman 120&nbsp;%: los datos no son partes de un mismo todo, así que la circular no sirve."),
          (mini("Visitas a la clínica", ["ene", "feb"], [500, 520], ymin=480, ymax=525), "Un titular dice: «¡Las visitas se disparan!». ¿Qué error tiene la gráfica?", 0, "Un aumento del 4&nbsp;% parece enorme con el eje desde 480."),
          ('<div class="texto-breve"><p>En una gráfica del crecimiento de una planta, los días 0, 2, 4, 6, 8, 10, 14, 20 y 21 aparecen a la misma distancia.</p></div>', "¿Qué error hay?", 1, "Entre el 14 y el 20 hay seis días, no dos."),
          (mini("Altura final", ["A", "B", "C"], [10.2, 14.5, 18.8], "cm"), "El texto dice: «La maceta A fue la más alta». ¿Qué error hay?", 3, "La gráfica muestra que A es la más baja.")]
    m1 = [it(tb(t, q), o, e, "Compruebe cada valor del texto en la gráfica, o piense qué relación muestran los datos.") for t, q, o, e in TG]
    m2 = [it(g + f"<p><strong>{q}</strong></p>", o, e, "Busque la que dice qué se ve, con cifras, sin añadir lo que la gráfica no muestra.") for g, q, o, e in GT]
    m3 = [{"enun": g + f"<p><strong>{q}</strong></p>", "ops": ERR, "ok": k, "enOrden": True, "pista": "Revise el primer número del eje, la distancia entre las marcas, el tipo de gráfica y si coincide con el texto.", "exp": e} for g, q, k, e in ER]
    mods = [("tg", "Del texto a la gráfica", C.om("m1", "Lea el texto y elija la gráfica o el valor correcto.") + '<p class="fuente">Datos de ejemplo, salvo las alturas del experimento de la luz.</p>'),
            ("gt", "De la gráfica al texto", C.om("m2", "Elija la descripción más precisa.")),
            ("err", "Detecte la representación incorrecta", C.om("m3", "Diga qué error tiene la gráfica o la representación."))]
    js = C.js_datos("M1", m1) + C.js_datos("M2", m2) + C.js_datos("M3", m3) + 'creaBanco("m1", M1);\ncreaBanco("m2", M2);\ncreaBanco("m3", M3);\n'
    return C.pagina_practica(N, LE.titulo(N), "Tres actividades · los ejercicios cambian cada vez · dos intentos en cada uno", mods, js)


if __name__ == "__main__":
    LE.construye(N, leccion, practica, horas="Unas 3 a 4 horas")
