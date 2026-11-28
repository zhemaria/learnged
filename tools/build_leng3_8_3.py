# -*- coding: utf-8 -*-
"""LearnGED · Artes del lenguaje (español) · Nivel 3 · Lección 8.3 · Presentación multimedia, proyecto final y evaluación del nivel.
Fuente: clases_leng3/clase_8-3.html (GEDparaHispanos), adaptada al marco de LearnGED.
El proyecto modelo continúa la investigación de la Lección 8.1. Población de Chicago según el censo: 29 963 (1850), 112 172 (1860), 298 977 (1870),
503 185 (1880), 1 099 850 (1890) y 1 698 575 (1900). Consultado en noviembre de 2026.
La página de práctica es la evaluación final del Nivel 3: 32 preguntas (4 de cada tema), sorteadas en cada intento entre las preguntas
de los cuestionarios de todas las lecciones del nivel (se recogen ejecutando sus builders y se descartan las que remiten a un texto,
una gráfica o una fuente de su lección). Hay que volver a correr este builder cuando cambie un cuestionario.
Uso: python3 tools/build_leng3_8_3.py
"""
import os, sys, importlib, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_es as LE
from leng_es import C
import graf3 as G
from build_leng2_7_1 import taller

LE.nivel(3)
N = "8-3"
NIV = 3
MALO = ["En el cuento", "En el texto", "del texto", "el texto", "los textos", "texto A", "texto B", "Texto A", "Texto B", "En la gráfica", "la gráfica", "En el mapa", "En la tabla", "la tabla",
        "audio", "<svg", "<figure", "class=\"fuente\"", "En «", "Según la", "Según el", "artículo", "lección", "Lección", "sección", "data-", "párrafo", "fragmento", "diálogo",
        "modelo", "la rúbrica", "esta carta", "la carta", "este aviso", "la noticia", "la entrevista", "el poema", "la foto", "el mapa", "el discurso", "pasaje", "maceta", "bitácora",
        "infografía", "el video", "el diagrama", "la presentación", "la discusión", "Pedro", "Carmen", "Rosa", "Luis", "Ana", "Lucía", "Marisol", "don Julio", "evaluación final",
        "Nivel 3", "el autor", "la autora", "julio en Chicago", "máxima y la mínima", "Academia Estadounidense", "el doble", "igualdad de los edificios", "la lectura", "el procedimiento", "el experimento", "la escena", "el boletín", "la mesa"]
DIAP = [("El río que corre al revés", "<p class=\"d-grande\">¿Por qué Chicago invirtió el curso de su río?</p><p>Proyecto final · Artes del lenguaje, Nivel 3</p>"),
        ("Una ciudad que crecía sin parar", None),
        ("Antes y después de 1900", None),
        ("El mito de 1885", "<p class=\"d-grande\">«90&#8239;000 muertos» ✖️</p><p class=\"d-grande\">Registros de la época: no hubo esa epidemia ✔️</p><p class=\"d-pie\">Fuente: Hill (2000).</p>"),
        ("Fuentes", "<div class=\"lista-fuentes\"><p>Hill, L. (2000). <em>The Chicago River: A natural and unnatural history</em>. Lake Claremont Press.</p><p>Oficina del Censo de los Estados Unidos. (s. f.). <em>Censos de población, 1850–1900</em>.</p><p>WTTW. (s. f.). <em>How Chicago reversed its river: An animated history</em>. The Chicago Tour with Geoffrey Baer.</p></div>")]
GUION = [("Diapositiva 1", "Buenas tardes. Me llamo Daniel y mi pregunta de investigación fue esta: ¿por qué Chicago invirtió el curso de su río? Les voy a contar el problema, la solución y un mito que encontré mientras investigaba."),
         ("Diapositiva 2", "Empecemos por el problema. Miren esta gráfica, con datos del censo: en 1850, Chicago tenía unos 30&#8239;000 habitantes; en 1900, casi 1.7 millones. En cincuenta años la ciudad se multiplicó por más de cincuenta. Y todos esos habitantes producían desechos."),
         ("Diapositiva 3", "En este diagrama ven el problema y la solución. Antes, el río llevaba los desechos al lago Michigan, que era justamente de donde la ciudad sacaba el agua para beber. La solución fue construir un canal y hacer que el río corriera al revés, lejos del lago. Según la televisión pública WTTW, el 2 de enero de 1900 se abrió la última presa, y desde entonces el río corre hacia el sistema del Misisipi."),
         ("Diapositiva 4", "Ahora, el mito. Si buscan en internet, van a leer que en 1885 murieron 90&#8239;000 personas en una epidemia. Yo también lo leí. Pero la investigadora Libby Hill revisó los registros y los periódicos de la época, y esa epidemia no aparece. El peligro para el agua era real; la catástrofe de 1885, no. Esto me enseñó a comprobar siempre un dato, por muy repetido que esté."),
         ("Diapositiva 5", "En resumen: Chicago creció tan rápido que contaminaba su propia agua, y por eso invirtió su río. Estas son mis fuentes. ¿Tienen alguna pregunta?")]
RUBRICA = [["Un tema organizado, con hechos", "Pregunta clara; respuesta en orden lógico; cada idea con un hecho y su fuente", "Organizado, con algún hecho sin fuente", "Ideas sueltas o pocos hechos", "Sin tema claro"],
           ["Apoyo visual o multimedia", "De 3 a 5 diapositivas con pocas palabras, una gráfica o diagrama y pies de imagen", "Diapositivas útiles, con demasiado texto", "Una sola imagen o diapositivas que no se comentan", "Sin apoyo visual"],
           ["Fuentes con notas y paráfrasis", "Una impresa y una digital, parafraseadas y en la lista final", "Dos fuentes; alguna paráfrasis muy cerca del original", "Una fuente o lista incompleta", "Sin fuentes"],
           ["Habla clara y adaptada", "Registro formal, ritmo tranquilo, mira al público y no lee todo el tiempo", "Clara, pero lee bastante", "Rápida, baja o con muchas muletillas", "Difícil de seguir"],
           ["Publicación y colaboración", "Publica el proyecto y comenta el de dos compañeros con algo concreto", "Publica y comenta el de uno", "Publica sin comentar", "No publica"]]
CIUDAD = [("1850", 0.03), ("1860", 0.11), ("1870", 0.30), ("1880", 0.50), ("1890", 1.10), ("1900", 1.70)]


def diagrama():
    return """<svg viewBox="0 0 560 240" role="img" aria-label="Diagrama: antes de 1900, el río Chicago corría hacia el lago Michigan y llevaba los desechos al agua que bebía la ciudad. Después de 1900, el río corre en sentido contrario, lejos del lago, hacia el sistema del río Misisipi." style="width:100%;max-width:560px;height:auto;display:block;margin:6px auto;">
<rect x="0" y="0" width="560" height="240" fill="#fff"/>
<text x="140" y="24" text-anchor="middle" font-size="16" font-weight="800" fill="#1a2330">Antes</text>
<text x="420" y="24" text-anchor="middle" font-size="16" font-weight="800" fill="#1a2330">Después</text>
<line x1="280" y1="10" x2="280" y2="230" stroke="#d1d5db" stroke-width="2" stroke-dasharray="6 5"/>
<rect x="190" y="40" width="80" height="150" rx="10" fill="#bfdbfe"/><text x="230" y="110" text-anchor="middle" font-size="13" font-weight="700" fill="#1e3a8a">Lago</text><text x="230" y="126" text-anchor="middle" font-size="13" font-weight="700" fill="#1e3a8a">Michigan</text>
<rect x="470" y="40" width="80" height="150" rx="10" fill="#bfdbfe"/><text x="510" y="110" text-anchor="middle" font-size="13" font-weight="700" fill="#1e3a8a">Lago</text><text x="510" y="126" text-anchor="middle" font-size="13" font-weight="700" fill="#1e3a8a">Michigan</text>
<path d="M20 118 H180" stroke="#92400e" stroke-width="10" fill="none"/><path d="M168 106 L188 118 L168 130 Z" fill="#92400e"/>
<text x="95" y="148" text-anchor="middle" font-size="13" font-weight="700" fill="#1a2330">río → lago</text>
<text x="95" y="168" text-anchor="middle" font-size="12" fill="#374151">los desechos llegan</text><text x="95" y="184" text-anchor="middle" font-size="12" fill="#374151">al agua que se bebe</text>
<path d="M460 118 H310" stroke="#0e7490" stroke-width="10" fill="none" stroke-dasharray="16 6"/><path d="M318 106 L298 118 L318 130 Z" fill="#0e7490"/>
<text x="380" y="148" text-anchor="middle" font-size="13" font-weight="700" fill="#1a2330">el río se aleja del lago</text>
<text x="380" y="168" text-anchor="middle" font-size="12" fill="#374151">por el canal, hacia</text><text x="380" y="184" text-anchor="middle" font-size="12" fill="#374151">el río Misisipi</text>
</svg>"""


def diapos():
    g = G.barras("Población de Chicago, 1850–1900 (millones)", [a for a, _ in CIUDAD], [v for _, v in CIUDAD], 2, 0.5, "Millones", fmt=lambda v: f"{v:.2f}", nc="Censo", unidad="millones", tabla=False,
                 fuente="Fuente: Oficina del Censo de los Estados Unidos.", alto=300)
    cuerpos = [DIAP[0][1], g, diagrama() + '<p class="d-pie">Diagrama hecho para el proyecto.</p>', DIAP[3][1], DIAP[4][1]]
    return '<div class="diapos">' + "".join(f'<section class="diapo" aria-label="Diapositiva {i}"><p class="d-num">Diapositiva {i}</p><h4>{DIAP[i - 1][0]}</h4>{c}</section>' for i, c in enumerate(cuerpos, 1)) + "</div>"


def leccion():
    P = C.Practicas()
    s1 = f"""<p>Llegó a la última lección del Nivel 3. Aquí se junta todo: la investigación de la 8.1, la claridad de la discusión de la 8.2, la escritura del Tema 7 y la lectura de datos del Tema 6. Va a preparar y presentar su proyecto final, va a practicar con cinco preguntas tipo examen y, al final, hará la evaluación del nivel, con un resumen para imprimir que le dice qué repasar.</p>
<p>Su proyecto final es una <strong>presentación de 4 a 5 minutos</strong> sobre el tema que investigó en la <a href="leccion-8-1.html">Lección 8.1</a>. Tiene cinco partes, las mismas cinco de la rúbrica:</p>
{C.tabla("Las cinco partes del proyecto final", ["Parte", "Qué incluye", "Lo aprendió en"],
         [["1. Un tema organizado, con hechos", "Pregunta, respuesta en orden lógico, datos con su fuente.", "<a href=\"leccion-7-1.html\">Lecciones 7.1</a> y <a href=\"leccion-7-2.html\">7.2</a>"],
          ["2. Apoyo visual o multimedia", "De tres a cinco diapositivas o carteles: una gráfica, un diagrama, una foto con su pie.", "<a href=\"leccion-6-1.html\">Lecciones 6.1</a> y <a href=\"leccion-6-3.html\">6.3</a>"],
          ["3. Fuentes con notas y paráfrasis", "Al menos una fuente impresa y una digital, parafraseadas y en la lista final.", "<a href=\"leccion-8-1.html\">Lección 8.1</a>"],
          ["4. Habla clara y adaptada", "Registro formal, ritmo tranquilo, sin leer todo el tiempo.", "<a href=\"leccion-8-2.html\">Lección 8.2</a> y esta lección"],
          ["5. Publicación y colaboración", "Entregar o publicar el proyecto y comentar el de dos compañeros.", "<a href=\"leccion-7-3.html\">Lección 7.3</a>"]])}"""

    plano = " ".join(t for _, t in GUION).replace("&#8239;", " ")
    guion = "".join(f'<p><strong>[{d}]</strong> {t}</p>' for d, t in GUION)
    s2 = f"""<p>Este es el proyecto que empezó como investigación en la Lección 8.1, convertido en presentación. Daniel es un estudiante creado para esta lección. Mire las diapositivas y lea (o escuche) el guion. Fíjese en cómo el guion se refiere a cada diapositiva.</p>
{diapos()}
<h3>Guion de la presentación (unos 4 minutos)</h3>
<p>{LE.escuchar(plano, "Escuchar el guion")}</p>
<div class="texto-lectura">{guion}</div>
{C.caja("tip", "Fíjese", "<p>El guion <strong>no lee</strong> las diapositivas: las comenta («Miren esta gráfica…», «En este diagrama ven…»). Las diapositivas tienen pocas palabras y mucha información visual. Y Daniel cierra invitando a hacer preguntas.</p>")}
<p class="fuente">Población de Chicago: Oficina del Censo de los Estados Unidos, censos de 1850 a 1900 (29&#8239;963 en 1850 y 1&#8239;698&#8239;575 en 1900). Las demás fuentes son las de la Lección 8.1. Consultados en noviembre de 2026.</p>"""

    s3 = f"""<p>No hablamos igual con los amigos que en una entrevista de trabajo. En una presentación académica se usa un <strong>registro formal, pero cercano</strong>:</p>
{C.tabla("Cómo adaptar el habla en una presentación", ["Aspecto", "✖️ Evite", "✔️ Prefiera"],
         [["Saludo", "«¿Qué onda, gente?»", "«Buenas tardes. Me llamo…»"], ["Vocabulario", "«La cosa esa del río estaba bien fea.»", "«El río llevaba los desechos al lago.»"],
          ["Muletillas", "«Este… o sea… tipo… ¿me explico?»", "Una pausa breve en silencio."], ["Ritmo y volumen", "Hablar muy rápido o muy bajo.", "Despacio, con pausas, a un volumen que se oiga al fondo."],
          ["Mirada", "Leer todo el tiempo del papel.", "Mirar al público (o a la cámara) y usar notas breves."]])}
{C.caja("tip", "El contexto manda", "<p>Si presenta a niños, use ejemplos más sencillos; si presenta por Zoom, mire a la cámara y compruebe antes el sonido; si el público no conoce el tema, defina los términos de dominio, como en la Lección 7.2.</p>")}
{P("Habla 1", "¿Cuál es el mejor comienzo para una presentación en clase?", ["«¿Qué onda, gente? Este… les voy a hablar del río»", "«Buenas tardes. Me llamo Daniel y mi pregunta fue esta…»", "«Bueno, o sea, tipo que yo investigué una cosa del río»"], 1,
   {0: "Registro demasiado informal y con muletilla.", 2: "Muletillas y una palabra vaga: «una cosa»."}, "Saludo formal, nombre y pregunta.")}
{P("Habla 2", "Va a presentar por Zoom. ¿Qué conviene hacer antes?", ["Comprobar el sonido y mirar a la cámara al hablar", "Apagar la cámara para estar más tranquilo", "Leer todo el guion de la pantalla, sin levantar la vista"], 0,
   {1: "El público necesita verlo.", 2: "Leer todo el tiempo aleja al público."}, "Comprobar el <strong>sonido</strong> y mirar a la <strong>cámara</strong>.")}"""

    s4 = f"""<p>El GED combina textos con gráficas. Estas cinco preguntas usan el guion y la gráfica de la diapositiva 2 de la <a href="#s2">sección 2</a>. Después de responder, lea la estrategia de cada una: le servirá en la evaluación final y en el examen.</p>
{P("Examen 1", "Según la gráfica de la diapositiva 2, ¿en qué década la población de Chicago pasó por primera vez del millón?", ["Entre 1870 y 1880", "Entre 1880 y 1890", "Entre 1890 y 1900"], 1,
   {0: "En 1880 tenía medio millón.", 2: "En 1890 ya tenía 1.1 millones."}, "En 1880, 0.50; en 1890, 1.10. <strong>Estrategia:</strong> lea la pregunta primero y busque en la gráfica solo los dos valores que necesita.")}
{P("Examen 2", "¿Qué afirmación del guion se puede comprobar en la gráfica?", ["El río corre hacia el Misisipi desde 1900.", "Chicago se multiplicó por más de cincuenta entre 1850 y 1900.", "En 1885 no hubo una epidemia en Chicago."], 1,
   {0: "Eso viene de WTTW, no de la gráfica.", 2: "Eso viene de Hill, no de la gráfica."}, "0.03 millones → 1.70 millones. <strong>Estrategia:</strong> distinga qué sale de cada fuente.")}
{P("Examen 3", "¿Cuál es la idea principal de la presentación?", ["Chicago creció tan rápido que contaminaba su agua, y por eso invirtió el río.", "En 1885 murieron 90&#8239;000 personas por una epidemia de cólera.", "Daniel aprendió a usar diapositivas para su clase."], 0,
   {1: "Es el mito que la presentación desmiente.", 2: "Es un detalle, no la idea principal."}, "Está en la diapositiva 5. <strong>Estrategia:</strong> busque la idea que reúne a todas las demás; descarte los detalles y lo que contradice al texto.")}
{P("Examen 4", "¿Por qué Daniel dice «Yo también lo leí» al hablar del mito?", ["Para mostrar que el dato repetido en internet puede engañar a cualquiera", "Para demostrar que la epidemia de 1885 sí ocurrió", "Para cambiar de tema y hablar de sus lecturas"], 0,
   {1: "Dice lo contrario.", 2: "Sigue con el mismo tema."}, "Conecta con el público y refuerza su lección: comprobar los datos. <strong>Estrategia:</strong> en las preguntas de propósito, piense qué logra el autor con esa frase.")}
{P("Examen 5", "¿Qué fuente usaría Daniel para responder a alguien que dude del mito?", ["Una página sin autor que repite la historia", "El libro de Libby Hill, que revisó registros de la época", "Un mensaje de redes sociales con miles de «me gusta»"], 1,
   {0: "Sin autor y sin pruebas.", 2: "Ser popular no es ser confiable."}, "Una autora con nombre que dice cómo lo sabe. <strong>Estrategia:</strong> elimine las opciones que no cumplen las cuatro preguntas de la confianza.")}"""

    s5 = f"""{C.tabla("Su proyecto, paso a paso", ["Paso", "Qué hacer"],
         [["1 · Revise su investigación", "Pregunta, notas, paráfrasis y lista de fuentes de la <a href=\"leccion-8-1.html#s7\">Lección 8.1</a>."],
          ["2 · Ordene su respuesta", "Tres partes: el problema o el contexto, lo principal (con hechos) y el cierre."],
          ["3 · Prepare las diapositivas", "De 3 a 5 (en Google Slides, PowerPoint o carteles en papel): título, una gráfica o diagrama, una imagen con su pie y las fuentes. Pocas palabras por diapositiva."],
          ["4 · Escriba su guion", "En el taller de abajo, marcando [Diapositiva 1], [Diapositiva 2]…"],
          ["5 · Ensaye y grábese", "Con la grabadora de abajo: escúchese y corrija el ritmo y las muletillas. La meta es de 4 a 5 minutos."],
          ["6 · Presente", "En la clase en vivo, y responda las preguntas del grupo."],
          ["7 · Publique y comente", "Entregue o publique su proyecto (el guion, las diapositivas o su grabación) y comente el de dos compañeros con algo concreto: qué aprendió y una sugerencia."]])}
{taller("3-8-3", "El guion de mi presentación", "[Diapositiva 1] Buenas tardes. Me llamo… y mi pregunta fue… [Diapositiva 2] Miren esta gráfica… [Diapositiva 3] … [Diapositiva 4] … [Diapositiva 5] En resumen, … ¿Tienen alguna pregunta?", 10, 300,
        ["buenas tardes", "mi pregunta", "miren", "en este diagrama", "según", "de acuerdo con", "en resumen", "por eso", "sin embargo", "es decir", "¿tienen alguna pregunta?"],
        ["Mi guion responde a mi pregunta en orden: contexto, lo principal y cierre.", "Cada dato tiene su fuente.", "Comento las diapositivas; no las leo.", "Uso un registro formal y defino los términos difíciles.", "Cierro con un resumen y una invitación a preguntar."])}
<h3>Ensaye con la grabadora</h3>
<p>El navegador le pedirá permiso para usar el micrófono. La grabación no se envía a ningún lugar: se queda en su equipo hasta que la descargue.</p>
<div class="grabadora" data-nombre="mi-proyecto-final-n3"><p>La grabadora necesita JavaScript.</p></div>
<p>Si prefiere, use la grabadora de voz de su celular.</p>
<h3>Autoevaluación con la rúbrica</h3>
<p>Antes de presentar, evalúe su proyecto con la misma rúbrica que usará su maestro (5 criterios × 4 niveles = 20 puntos). Sea honesto: sirve para mejorar antes de entregar.</p>
{C.tabla("Rúbrica del proyecto final", ["Criterio", "4 · Excelente", "3 · Bien", "2 · En camino", "1 · Inicial"], RUBRICA)}
<p>Total: 20 puntos. Con <strong>16 o más</strong>, su proyecto está sólido. Si algún criterio quedó en 2 o menos, mejórelo antes de entregar.</p>"""

    temas = "".join(f"<li><strong>Tema {k}</strong> · {v}</li>" for k, v in LE.NIVELES[NIV][1].items())
    s6 = f"""<p>Antes de la evaluación, mire el camino recorrido:</p>
<ol class="sin-num">{temas}</ol>
<p>La <a href="practica-8-3.html"><strong>evaluación final del Nivel 3</strong></a> está en la página de práctica de esta lección:</p>
<ul><li>Tiene <strong>32 preguntas</strong>, cuatro de cada tema, sin límite de tiempo (calcule unos 60 minutos). Las preguntas cambian en cada intento.</li>
<li>Al corregir verá su puntaje <strong>por tema</strong>: sabrá qué domina y qué necesita repasar.</li>
<li>Cada pregunta que falle trae un enlace a la lección que la explica.</li>
<li>Puede imprimir el resumen, con su nombre y la fecha (o guardarlo en PDF), y usarlo como guía de estudio. Si su programa pide una evaluación oficial, estará en Brightspace.</li></ul>
{C.caja("tip", "La meta es el 80 %", "<p>Si acierta <strong>26 preguntas o más</strong>, domina el Nivel 3. Si no, no pasa nada: el resumen le dice exactamente qué repasar.</p>")}
<h3>🎓 Lo que aprendió en el Nivel 3</h3>
<ul><li>Escribir oraciones complejas con relativos, tiempos compuestos y una puntuación cuidada.</li>
<li>Usar raíces griegas y latinas, vocabulario académico y lenguaje figurado.</li>
<li>Inferir con evidencia, resumir con objetividad y reconocer la estructura de un texto.</li>
<li>Evaluar argumentos, integrar dos textos y trabajar con fuentes primarias y secundarias.</li>
<li>Leer gráficas complejas, distinguir hechos, juicios y especulaciones, y seguir procedimientos.</li>
<li>Escribir textos argumentados e informativos con evidencia y tono objetivo.</li>
<li>Investigar, discutir con normas y presentar su trabajo.</li></ul>
{C.caja("ojo", "Antes de irse, revísese", "<ul><li>¿Presentó y entregó su proyecto con sus cinco partes?</li><li>¿Imprimió o guardó el resumen de su evaluación final?</li><li>¿Qué tres lecciones va a repasar antes de empezar el Nivel 4?</li></ul>")}"""

    secciones = [("s1", "El proyecto final", s1), ("s2", "Proyecto modelo: el río que corre al revés", s2), ("s3", "Adaptar el habla al contexto", s3),
                 ("s4", "Estrategias de examen: cinco preguntas modelo", s4), ("s5", "Su proyecto, paso a paso", s5), ("s6", "La evaluación final y el cierre del nivel", s6)]
    tarea = [("Mi proyecto.", "Termine las cinco partes de su proyecto, califíquelo con la rúbrica, preséntelo y entréguelo."),
             ("Mi evaluación.", "Haga la evaluación final del Nivel 3 e imprima o guarde su resumen."),
             ("Mi plan de repaso.", "Para cada tema por debajo del 75 %, escriba qué lección va a repasar y cuándo. Después, repita la evaluación.")]
    quiz = [
        ("¿Cuánto debe durar la presentación del proyecto final?", ["De 4 a 5 minutos", "Unos 30 segundos", "Más de 20 minutos"], 0, {1: "Es muy poco.", 2: "Es demasiado."}, "<strong>De 4 a 5 minutos.</strong>"),
        ("¿Cuántas diapositivas conviene preparar?", ["De 3 a 5, con pocas palabras", "Una sola, con todo el texto", "Más de veinte, una por oración"], 0, {1: "Sería ilegible.", 2: "Demasiadas."}, "<strong>De 3 a 5.</strong>"),
        ("¿Qué fuentes debe tener el proyecto, como mínimo?", ["Una impresa y una digital", "Dos páginas web cualesquiera", "Ninguna, si el tema se conoce bien"], 0, {1: "Tienen que ser confiables y de los dos tipos.", 2: "Siempre hacen falta fuentes."}, "Una <strong>impresa</strong> y una <strong>digital</strong>."),
        ("¿Qué hace un buen guion con las diapositivas?", ["Las comenta: «Miren esta gráfica…»", "Las lee palabra por palabra", "No las menciona nunca"], 0, {1: "Leerlas aburre al público.", 2: "Hay que conectarlas."}, "Las <strong>comenta</strong>."),
        ("¿Cuál es un saludo adecuado para una presentación académica?", ["«Buenas tardes. Me llamo…»", "«¿Qué onda, gente?»", "«Bueno, este… pues…»"], 0, {1: "Demasiado informal.", 2: "Muletillas."}, "Registro <strong>formal</strong>."),
        ("¿Qué conviene hacer en lugar de usar muletillas como «este» u «o sea»?", ["Hacer una pausa breve en silencio", "Hablar más rápido para no pensar", "Repetir la última palabra varias veces"], 0, {1: "Se entiende peor.", 2: "Es otra muletilla."}, "Una <strong>pausa</strong>."),
        ("Si el público no conoce el tema, ¿qué conviene hacer?", ["Definir los términos de dominio", "Usar más palabras técnicas", "Saltar las partes difíciles"], 0, {1: "Lo confundiría.", 2: "Quedaría incompleto."}, "<strong>Definir</strong> los términos."),
        ("En una pregunta de examen con texto y gráfica, ¿qué conviene hacer primero?", ["Leer la pregunta", "Leer todo tres veces", "Elegir la opción más larga"], 0, {1: "Gasta tiempo.", 2: "La longitud no dice nada."}, "<strong>Leer la pregunta</strong> primero."),
        ("¿Cuántas preguntas tiene la evaluación final del Nivel 3?", ["32, cuatro de cada tema", "10, todas del Tema 8", "100, sin orden"], 0, {1: "No.", 2: "No."}, "<strong>32.</strong>"),
        ("¿Qué porcentaje indica que domina el Nivel 3?", ["80 % (26 preguntas o más)", "50 % (16 preguntas o más)", "100 % (las 32 preguntas)"], 0, {1: "Es poco.", 2: "No hace falta la perfección."}, "<strong>80 %.</strong>"),
    ]
    filas = [
        ("Mi proyecto", "Tiene las cinco partes de la rúbrica.", "Me falta una parte.", "Todavía no lo empiezo (<a href=\"#s5\">vea la sección 5</a>)."),
        ("Mi presentación", "Hablo con registro formal, despacio y comentando las diapositivas.", "Leo bastante del papel.", "Me pongo nervioso y me pierdo (<a href=\"#s3\">repase la sección 3</a>)."),
        ("Evaluación", "Llegué al 80 % o hice mi plan de repaso.", "Hice la evaluación, pero sin plan.", "No la he hecho (<a href=\"#s6\">vea la sección 6</a>)."),
    ]
    cierre = "<p>¡Terminó el Nivel 3 de Artes del lenguaje! En el <a href=\"/es/artes-del-lenguaje/nivel-4/\">Nivel 4</a> se preparará directamente para el examen GED: el análisis crítico de los argumentos, la síntesis de varias fuentes, la ironía y la sátira, y la respuesta extendida.</p>"
    glosario = [("Presentación multimedia", "Exposición oral apoyada en imágenes, gráficas, diagramas o sonido."), ("Guion", "Lo que se va a decir, ordenado por diapositivas."),
                ("Registro formal", "Forma de hablar cuidada, propia de la escuela o el trabajo."), ("Muletilla", "Palabra que se repite sin necesidad: «este», «o sea», «tipo»."),
                ("Autoevaluación", "Calificar el propio trabajo con criterios claros.")]
    conexion = ("<p>Este proyecto reúne todo el nivel: la investigación de la 8.1, la discusión de la 8.2, la escritura del Tema 7 y los datos del Tema 6.</p>"
                "<p><strong>Lo que necesita:</strong> su investigación de la 8.1, un programa de diapositivas o cartulinas, un micrófono para ensayar y unos 60 minutos tranquilos para la evaluación.</p>")
    estd = LE.estandares(["W.2", "R.7.4"], base=["W.1", "W.3"], fund=["SL.4", "SL.6"])
    return C.pagina_leccion(N, LE.titulo(N), "Investigar, presentar y medir el camino recorrido.", ["Proyecto final", "Presentación", "Evaluación del nivel"],
                            ["<strong>Organizar</strong> una investigación en una presentación con apoyo visual.", "<strong>Adaptar</strong> el habla al público y al contexto.",
                             "<strong>Aplicar</strong> estrategias de examen con textos y gráficas.", "<strong>Medir</strong> lo aprendido en los ocho temas con la evaluación final."],
                            estd, conexion, secciones, tarea, quiz, filas, cierre, (None, 'Siguiente: <a href="/es/artes-del-lenguaje/nivel-4/">Nivel 4 de Artes del lenguaje · Dominio del GED y escritura argumentativa</a>'), glosario, P)


def banco():
    """Recoge las preguntas de los cuestionarios de todas las lecciones del Nivel 3."""
    cap, orig = [], LE._quiz_original

    def captura(items):
        cap.extend(items)
        return orig(items)
    salida = []
    for t in range(1, 9):
        for n in range(1, 7):
            try:
                m = sys.modules[__name__] if (t, n) == (8, 3) else importlib.import_module(f"build_leng3_{t}_{n}")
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
    res.innerHTML = '<div class="evf-resumen"><h3>📋 Resumen de mi evaluación final · Nivel 3</h3><p><strong>Estudiante:</strong> ' + nom + ' · <strong>Fecha:</strong> ' + hoy + '</p><p class="evf-total">' + total + ' de ' + sel.length + ' (' + pct + ' %)</p><p>' +
      (pct >= 80 ? "🎉 <strong>¡Domina el Nivel 3!</strong> Está listo para el Nivel 4." : "Va por buen camino. Repase los temas marcados y repita la evaluación: la meta es el 80 % (26 preguntas).") +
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
    mods = [("evaluacion", "Evaluación final del Nivel 3", cont)]
    return C.pagina_practica(N, "Evaluación final del Nivel 3", f"32 preguntas · 4 de cada tema · sorteadas entre {len(B)} · meta: 80 %", mods, js)


if __name__ == "__main__":
    LE.construye(N, leccion, practica, horas="Unas 4 a 5 horas")
