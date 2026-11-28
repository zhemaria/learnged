# -*- coding: utf-8 -*-
"""LearnGED · Artes del lenguaje (español) · Nivel 4 · Lección 7.3 · Escritura disciplinar y revisión independiente.
Fuente: clases_leng4/clase_7-3.html (GEDparaHispanos) y gramatica/n4-l7-3.html, adaptadas al marco de LearnGED.
Datos del argumento modelo: Decimonovena Enmienda (1920); Ley de Ciudadanía Indígena (1924); National Park Service, «Puerto Rico Women's History»
(1929: voto para las mujeres que sabían leer y escribir; 1935: se elimina esa limitación); Smithsonian Magazine sobre Genara Pagán (1920);
Ley de Derecho al Voto (1965). Consultados en noviembre de 2026.
Uso: python3 tools/build_leng4_7_3.py
"""
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_es as LE
from leng_es import C
from build_leng2_7_1 import taller
from build_leng3_6_1 import it

LE.nivel(4)
N = "7-3"
NPS = "https://home.nps.gov/articles/puerto-rico-women-s-history.htm"
SMI = "https://www.smithsonianmag.com/history/puerto-rico-women-won-vote-bittersweet-game-colonial-politics-180976181/"
ENM = "/es/estudios-sociales/fuentes/enmiendas-13-14-15.html"
LEY65 = "/es/estudios-sociales/fuentes/leyes-1964-1965.html"


def AF(x): return f'<span class="sb sb-s" data-t="afirmación">{x}</span>'
def EV(x): return f'<span class="sb sb-v" data-t="evidencia documental">{x}</span>'
def AN(x): return f'<span class="sb sb-d" data-t="análisis">{x}</span>'


ARG = ["En agosto de 1920 entró en vigor la Decimonovena Enmienda, que suele recordarse como el día en que las mujeres de los Estados Unidos ganaron el voto. Sin embargo, " + AF("la enmienda fue un avance decisivo pero insuficiente: no garantizó por sí sola el voto de todas las mujeres, porque solo prohibía una forma de exclusión y dejaba en pie las demás") + ".",
       EV("El propio texto de la enmienda lo muestra: prohíbe negar el voto «por razón de sexo» (Documento 1)") + ". " + AN("Es decir, impedía excluir a una ciudadana por ser mujer, pero no por otras razones. Una mujer que no era considerada ciudadana, o que no podía pasar una prueba de lectura, seguía sin votar") + ".",
       "Así ocurrió con " + EV("muchas mujeres indígenas, que no fueron ciudadanas hasta la Ley de Ciudadanía Indígena de 1924 (Documento 2), y con las puertorriqueñas: en 1920, cuando Genara Pagán intentó inscribirse, se decidió que la enmienda no se aplicaba a la isla, y el sufragio sin la limitación de saber leer no llegó hasta 1935 (Documento 3)") + ". " + AN("En ambos casos, el obstáculo no era el sexo, sino la ciudadanía o el estatus del territorio, algo que la enmienda no tocaba") + ".",
       "Además, " + EV("en varios estados las pruebas de alfabetización se usaron para impedir votar a los ciudadanos afroamericanos hasta que la Ley de Derecho al Voto de 1965 las suspendió (Documento 4)") + ". " + AN("Para muchas mujeres afroamericanas, por lo tanto, el voto efectivo llegó cuarenta y cinco años después de la enmienda") + ".",
       "Nada de esto resta importancia a 1920: la enmienda eliminó la barrera más amplia. Pero " + AN("los documentos muestran que el derecho al voto de las mujeres se conquistó por etapas, y que la última llegó medio siglo después") + "."]
FUENTES = (f'Argumento escrito para esta lección con datos de: National Park Service, «<a href="{NPS}" target="_blank" rel="noopener">Puerto Rico Women\'s History</a>»; '
           f'<em>Smithsonian Magazine</em>, sobre <a href="{SMI}" target="_blank" rel="noopener">Genara Pagán y el voto en Puerto Rico</a>; textos de la Decimonovena Enmienda, la Ley de Ciudadanía Indígena (1924) y la Ley de Derecho al Voto (1965). Consultados en noviembre de 2026.')


def leccion():
    P = C.Practicas()
    s1 = f"""<p>Cada materia argumenta a su manera. El historiador se apoya en documentos de la época; el científico, en datos de experimentos; el economista, en estadísticas. En esta lección escribirá un argumento <strong>disciplinar</strong>, es decir, propio de una materia, con la precisión que esa materia exige. Y aprenderá algo que le servirá toda la vida: <strong>revisar su propio texto</strong> sin que nadie se lo corrija. Quien estudia solo no siempre tiene un profesor al lado; por eso necesita una lista de revisión y el hábito de usarla.</p>
{C.tabla("Cómo argumenta cada materia: tipo de evidencia y exigencias de precisión", ["Materia", "Evidencia típica", "Precisión que exige"],
         [["Historia y estudios sociales", "Leyes, cartas, discursos, periódicos de la época", "Fechas exactas, nombres completos, el contexto de cada documento"],
          ["Ciencias", "Datos de experimentos, observaciones, estudios", "Cifras con unidades, condiciones del experimento, límites"],
          ["Economía y salud pública", "Estadísticas, encuestas, informes oficiales", "Quién midió, cuándo y a cuántas personas"]])}
{C.caja("tip", "Precisión disciplinar", "<p>No se escribe «hace mucho tiempo» sino «en 1920»; no «unas leyes» sino «la Decimonovena Enmienda»; no «la planta creció mucho» sino «la planta C llegó a 18.8&nbsp;cm el día 21». Cada término y cada cifra deben poder comprobarse.</p>")}
{P("Disciplina 1", "¿Qué oración tiene la precisión que exige la historia?", ["Hace mucho tiempo, unas leyes cambiaron el voto.", "La Ley de Derecho al Voto de 1965 suspendió las pruebas de alfabetización.", "En el pasado hubo muchos problemas con el voto."], 1,
   {0: "«Hace mucho tiempo» y «unas leyes» no se pueden comprobar.", 2: "No dice cuándo ni qué ley."}, "Nombre completo de la ley y <strong>fecha</strong> exacta.")}"""

    docs = [("Documento 1 · Decimonovena Enmienda (1920)", "«El derecho de los ciudadanos de los Estados Unidos al voto no será negado ni limitado por los Estados Unidos ni por ningún estado por razón de sexo» (traducción de la lección)."),
            ("Documento 2 · Ley de Ciudadanía Indígena (1924)", "Declaró ciudadanos de los Estados Unidos a los indígenas nacidos en el país. Hasta entonces, muchos no lo eran."),
            ("Documento 3 · Puerto Rico (1920-1935)", "En 1920, Genara Pagán intentó inscribirse para votar en Puerto Rico y se decidió que la enmienda no se aplicaba a la isla. Una ley de 1929 dio el voto a las mujeres que sabían leer y escribir; en 1935 se eliminó esa limitación."),
            ("Documento 4 · Ley de Derecho al Voto (1965)", "Suspendió las pruebas de alfabetización en los estados donde se habían usado para impedir que los ciudadanos afroamericanos, hombres y mujeres, votaran.")]
    dd = "".join(f'<div class="texto-breve"><p><strong>{t}</strong></p><p>{x}</p></div>' for t, x in docs)
    mod = "".join(f'<p><span class="num-p" aria-hidden="true">{i}</span>{p}</p>' for i, p in enumerate(ARG, 1))
    plano = "Una puerta que no se abrió para todas. " + " ".join(re.sub("<[^>]+>", "", p) for p in ARG)
    s2 = f"""<p>El argumento se apoya en cuatro documentos. Léalos primero. Encontrará la Ley de Derecho al Voto y otras enmiendas en el <a href="/es/estudios-sociales/fuentes/">Archivo de fuentes de Estudios Sociales</a>.</p>
{dd}
<p>Ahora lea el argumento. Fíjese en cómo se presenta cada documento y en lo que el autor dice después de citarlo. Pulse <strong>Mostrar las partes</strong>.</p>
<p>{LE.escuchar(plano, "Escuchar el argumento")} <button type="button" class="btn-sec" id="btn-73" aria-pressed="false">Mostrar las partes</button></p>
<div class="articulo lectura-sub" id="arg-73"><p><strong>Una puerta que no se abrió para todas</strong></p>{mod}</div>
<p class="leyenda-partes" id="ley-73"><span class="ley-s">Afirmación (continuo)</span><span class="ley-v">Evidencia documental citada (puntos)</span><span class="ley-d">Análisis (doble)</span></p>
<p class="fuente">{FUENTES}</p>
<script>(function(){{var b=document.getElementById("btn-73"),t=document.getElementById("arg-73"),l=document.getElementById("ley-73");b.addEventListener("click",function(){{var on=t.classList.toggle("sub-on");l.classList.toggle("ver",on);b.setAttribute("aria-pressed",on?"true":"false");b.textContent=on?"Ocultar las marcas":"Mostrar las partes";}});}})();</script>
{P("Argumento 1", "Según el argumento, ¿por qué la enmienda no protegía a las mujeres indígenas antes de 1924?", ["Porque no eran consideradas ciudadanas", "Porque la enmienda prohibía votar a las indígenas", "Porque no sabían leer"], 0,
   {1: "La enmienda no menciona a los indígenas.", 2: "El obstáculo era la ciudadanía."}, "La enmienda protegía a las <strong>ciudadanas</strong>.")}"""

    s3 = f"""<p>La evidencia documental no se «pega» en el texto: se presenta, se cita y se explica. Es la técnica del <strong>sándwich</strong>:</p>
{C.tabla("Tres pasos para integrar una evidencia documental, con ejemplos del argumento modelo", ["Paso", "Qué hace", "En el modelo"],
         [["1 · Presentar", "Dice qué documento es y de cuándo.", "«El propio texto de la enmienda lo muestra…»"],
          ["2 · Citar o parafrasear", "Cita breve entre comillas o la idea con sus palabras, y la referencia.", "«…prohíbe negar el voto “por razón de sexo” (Documento 1)»."],
          ["3 · Explicar", "Dice qué prueba el documento para su afirmación.", "«Es decir, impedía excluir a una ciudadana por ser mujer, pero no por otras razones»."]])}
{C.caja("ojo", "Elija la evidencia que prueba exactamente lo que afirma", "<p>Para decir que la enmienda «no tocaba» la ciudadanía, la mejor evidencia es su propio texto («por razón de sexo»), no una opinión sobre ella. Y cite solo lo necesario: una frase precisa vale más que un párrafo copiado.</p>")}
{P("Sándwich 1", "¿Qué le falta a: «La enmienda dice “por razón de sexo” (Documento 1)»?", ["Copiar el resto de la enmienda", "Explicar qué prueba esa cita", "Ponerla en letras mayúsculas"], 1,
   {0: "Cite solo lo necesario.", 2: "No aporta nada."}, "Falta el tercer paso: <strong>explicar</strong>.")}"""

    s4 = f"""<p>Nadie escribe un buen texto de una sola vez. Los escritores con experiencia siguen un proceso:</p>
<ol class="pasos"><li><strong>Planificar:</strong> ¿cuál es mi afirmación? ¿Qué documentos la prueban? ¿En qué orden los presento?</li>
<li><strong>Escribir el borrador:</strong> poner las ideas en párrafos, sin detenerse en cada coma.</li>
<li><strong>Revisar:</strong> mejorar el contenido y la organización. ¿Se entiende la afirmación? ¿Cada evidencia está explicada? ¿Sobra algo?</li>
<li><strong>Editar:</strong> corregir las convenciones: ortografía, puntuación, concordancia (Tema 1).</li>
<li><strong>Reescribir:</strong> pasar a limpio con todos los cambios.</li><li><strong>Publicar:</strong> compartir el texto terminado (sección 6).</li></ol>
{C.caja("tip", "Revisar no es editar", "<p>Revisar cambia lo que dice y cómo lo ordena; editar corrige cómo está escrito. Primero se revisa, después se edita: no tiene sentido corregir las comas de un párrafo que va a borrar.</p>")}
{P("Proceso 1", "Luis mueve un párrafo al final porque así la conclusión se entiende mejor. ¿Qué paso del proceso es?", ["Editar", "Revisar", "Publicar"], 1,
   {0: "Editar es corregir ortografía y puntuación.", 2: "Todavía no lo comparte."}, "Mejora la <strong>organización</strong>.")}"""

    s5 = f"""<p>Para revisar sin ayuda, aléjese un rato del texto, léalo en voz alta y pásele esta lista:</p>
{C.tabla("Lista de verificación para la revisión independiente", ["Aspecto", "Pregúntese"],
         [["Afirmación", "¿Se entiende en una oración? ¿Es precisa y discutible?"], ["Evidencia", "¿Cada razón tiene un documento? ¿Está presentado, citado y explicado?"],
          ["Precisión", "¿Hay fechas, nombres y cifras exactas? ¿Algún «muchos» o «hace tiempo» que pueda precisar?"], ["Organización", "¿Cada párrafo tiene una idea? ¿Las transiciones muestran la relación?"],
          ["Tono", "¿Es objetivo? ¿Hay opiniones sin apoyo o palabras cargadas?"], ["Convenciones", "Al final: ortografía, puntuación, concordancia, mayúsculas de los nombres de leyes."]])}
<h3>Un ejemplo de revisión</h3>
<div class="dos-versiones"><div class="texto-breve"><p><strong>Borrador</strong></p><p>Hace mucho tiempo las mujeres ganaron el voto, pero no todas porque había muchos problemas. Era muy injusto. Las puertorriqueñas tardaron bastante.</p></div>
<div class="texto-breve"><p><strong>Versión revisada</strong></p><p>La Decimonovena Enmienda (1920) no garantizó el voto de todas las mujeres. En Puerto Rico, por ejemplo, se decidió que la enmienda no se aplicaba a la isla, y el voto sin la limitación de saber leer no llegó hasta 1935 (Documento 3).</p></div></div>
<p><strong>Qué cambió:</strong> «hace mucho tiempo» → «1920»; «muchos problemas» → una causa concreta; «era muy injusto» (opinión sin apoyo) → eliminado; «tardaron bastante» → «hasta 1935», con su documento.</p>
{C.caja("tip", "Si tiene con quién practicar: «Reviso mi propio texto»", "<p>Intercambien sus borradores y apliquen la lista de esta sección al texto de la otra persona. Después, cada uno decide qué sugerencias acepta y por qué.</p>")}
{P("Revisión 1", "Borrador: «La planta C creció mucho». ¿Qué mejora es la más pertinente?", ["Cambiar «mucho» por «muchísimo»", "Añadir «en mi opinión» al principio", "Precisar: «La planta C llegó a 18.8&nbsp;cm el día 21»"], 2,
   {0: "Sigue sin dato.", 1: "Convierte un dato en opinión."}, "Dato con cifra y <strong>unidad</strong>.")}"""

    s6 = f"""<p>Publicar es dar el texto por terminado y compartirlo. No necesita cuentas especiales:</p>
<ul><li><strong>El corrector del navegador:</strong> el cuadro del taller subraya en rojo las palabras que no reconoce. Revise cada una; el corrector no entiende el sentido, así que no confíe en él a ciegas (no distingue «hay» de «ahí» ni «halla» de «haya»).</li>
<li><strong>Escuchar su texto:</strong> el botón de voz del taller lo lee en voz alta. Al oírlo, notará las oraciones demasiado largas y las palabras que faltan.</li>
<li><strong>Copiar su texto:</strong> el botón de copiar lo deja listo para pegarlo en un correo a usted mismo, en un documento (Google Docs, Word u otro editor) o en un foro.</li>
<li><strong>Compartirlo (opcional):</strong> en un grupo de estudio, en un foro o en un blog. Si lo publica en internet, no incluya su dirección, su teléfono ni otros datos personales.</li></ul>
{P("Publicar 1", "¿Por qué no hay que confiar a ciegas en el corrector?", ["Porque no entiende el sentido de las palabras", "Porque solo funciona en inglés", "Porque borra el texto"], 0,
   {1: "Funciona en español.", 2: "No borra nada."}, "No distingue «hay» de «ahí».")}"""

    s7 = f"""<p>Elija un argumento disciplinar y escríbalo en 2 o 3 párrafos, con al menos dos evidencias documentales presentadas, citadas y explicadas:</p>
<ul><li><strong>Historia:</strong> «La Decimonovena Enmienda fue un avance decisivo pero insuficiente». Use los documentos de la sección 2 con sus palabras y su propio orden.</li>
<li><strong>Ciencias:</strong> «La altura no es un buen indicador de la salud de una planta». Use los datos del experimento de la luz (Lección 6.2).</li>
<li><strong>Historia de América:</strong> una afirmación sobre «Nuestra América» de Martí (Lección 4.2) o sobre los documentos de la Lección 5.2.</li></ul>
<p><strong>Paso 1.</strong> Escriba el borrador. <strong>Paso 2.</strong> Revíselo con la lista de la sección 5 y reescríbalo en el mismo cuadro. <strong>Paso 3.</strong> En el segundo cuadro, describa en 2 o 3 oraciones los cambios que hizo y por qué.</p>
{taller("4-7-3", "Mi argumento disciplinar", "Afirmación… El Documento… muestra que «…». Es decir,… Además, según el Documento…, … Por lo tanto,…", 8, 200,
        ["según el documento", "es decir", "además", "por lo tanto"], ["Mi afirmación tiene fechas, nombres y términos exactos.", "Presento, cito y explico al menos dos documentos.", "Revisé contenido y organización antes de editar.", "Escuché el texto y lo copié para guardarlo."])}
{taller("4-7-3-cambios", "Los cambios que hice", "Cambié… porque… También… Al final corregí…", 3, 50, ["cambié", "porque", "corregí"], ["Describo cambios de contenido y de convenciones.", "Explico por qué hice cada cambio."])}
<h3>Rúbrica: así se evaluará su trabajo</h3>
{C.tabla("Rúbrica de la escritura disciplinar: cuatro criterios en cuatro niveles", ["Criterio", "4 · Excelente", "3 · Bien", "2 · En camino", "1 · Inicial"],
         [["Argumento disciplinar preciso", "Afirmación precisa con fechas, nombres y términos exactos", "Afirmación clara, alguna imprecisión", "Afirmación vaga", "Sin afirmación"],
          ["Evidencia de fuentes documentales", "Dos o más documentos presentados, citados y explicados", "Dos documentos, uno sin explicar", "Un documento o citas sin referencia", "Sin evidencia documental"],
          ["Proceso independiente de revisión", "Describe cambios de contenido y de convenciones, y por qué", "Describe cambios sin explicar por qué", "Solo corrigió la ortografía", "No revisó"],
          ["Publicación con tecnología", "Usó el corrector, escuchó el texto y lo compartió o guardó", "Usó dos de las tres herramientas", "Usó una", "No lo publicó ni lo guardó"]])}
<p><strong>Total:</strong> 16 puntos.</p>"""

    secciones = [("s1", "Escribir como en cada materia", s1), ("s2", "Argumento modelo: la Decimonovena Enmienda", s2), ("s3", "Integrar la evidencia documental", s3),
                 ("s4", "El proceso de escritura independiente", s4), ("s5", "Revisar su propio texto", s5), ("s6", "Publicar con tecnología", s6), ("s7", "Taller: escriba, revise y reescriba", s7)]
    tarea = [("Su argumento.", "Termínelo, revíselo con la lista y guárdelo con el botón de copiar."),
             ("Un texto viejo.", "Busque un párrafo que haya escrito en otro tema de este nivel y aplíquele la lista de revisión. Anote tres cambios."),
             ("Archivo de fuentes.", "Explore el <a href=\"/es/estudios-sociales/fuentes/\">Archivo de fuentes de Estudios Sociales</a> y elija un documento que podría usar como evidencia en un argumento de historia.")]
    quiz = [
        ("¿Qué evidencia es típica de la historia?", ["Leyes, cartas y discursos de la época", "Datos de experimentos de laboratorio", "Encuestas de opinión de hoy"], 0, {1: "Eso es de ciencias.", 2: "Eso es de economía o salud."}, "Documentos de la <strong>época</strong>."),
        ("¿Qué exige la precisión disciplinar?", ["Fechas, nombres y cifras que se puedan comprobar", "Palabras difíciles y oraciones largas", "Muchas opiniones personales"], 0, {1: "No.", 2: "No."}, "Todo debe poder <strong>comprobarse</strong>."),
        ("¿Qué prohíbe la Decimonovena Enmienda?", ["Negar el voto por razón de sexo", "Las pruebas de alfabetización", "Negar la ciudadanía a los indígenas"], 0, {1: "Eso lo hizo la ley de 1965.", 2: "Eso lo resolvió la ley de 1924."}, "Su texto: «por razón de sexo»."),
        ("¿Cuándo se eliminó en Puerto Rico la limitación de saber leer para votar?", ["En 1935", "En 1920", "En 1965"], 0, {1: "En 1920 se negó la inscripción a Genara Pagán.", 2: "No."}, "Documento 3."),
        ("¿Qué ley suspendió las pruebas de alfabetización?", ["La Ley de Derecho al Voto de 1965", "La Ley de Ciudadanía Indígena de 1924", "La Decimonovena Enmienda"], 0, {1: "No.", 2: "No."}, "Documento 4."),
        ("¿Cuáles son los tres pasos del sándwich?", ["Presentar, citar y explicar", "Leer, copiar y pegar", "Planificar, escribir y publicar"], 0, {1: "No se «pega».", 2: "Eso es el proceso de escritura."}, "Presentar, <strong>citar</strong>, explicar."),
        ("¿Qué paso del proceso corrige ortografía y puntuación?", ["Editar", "Revisar", "Planificar"], 0, {1: "Revisar cambia el contenido y el orden.", 2: "No."}, "<strong>Editar</strong>."),
        ("¿Por qué se revisa antes de editar?", ["No vale la pena corregir comas de un párrafo que se va a borrar", "Porque editar es más difícil", "Porque así lo dice el corrector"], 0, {1: "No.", 2: "No."}, "Primero el contenido."),
        ("«Era muy injusto y todo el mundo lo sabía». ¿Qué mejora conviene?", ["Sustituir la opinión por un hecho documentado", "Repetirla en el párrafo siguiente", "Escribirla en mayúsculas"], 0, {1: "No.", 2: "No."}, "Tono <strong>objetivo</strong>."),
        ("¿Qué debe hacerse al leer el texto en voz alta?", ["Notar las oraciones largas y las palabras que faltan", "Memorizarlo", "Cambiar todas las palabras"], 0, {1: "No.", 2: "No."}, "Escuchar ayuda a revisar."),
        ("Si publica su texto en internet, ¿qué no debe incluir?", ["Su dirección y su teléfono", "Su afirmación", "Las fechas de los documentos"], 0, {1: "No.", 2: "No."}, "Datos <strong>personales</strong>."),
        ("Según el argumento modelo, ¿cómo se conquistó el voto de las mujeres?", ["Por etapas, y la última medio siglo después", "De una sola vez en 1920", "Solo en Puerto Rico"], 0, {1: "La enmienda no bastó.", 2: "No."}, "<strong>Por etapas</strong>."),
    ]
    filas = [
        ("Precisión", "Uso fechas, nombres y cifras exactas.", "Alguna imprecisión.", "Escribo «hace tiempo» y «muchos» (<a href=\"#s1\">repase la sección 1</a>)."),
        ("Evidencia documental", "Presento, cito y explico cada documento.", "Cito sin explicar.", "Pego citas sueltas (<a href=\"#s3\">repase la sección 3</a>)."),
        ("Revisión", "Reviso solo con la lista y reescribo.", "Reviso con ayuda.", "Solo corrijo la ortografía (<a href=\"#s5\">repase la sección 5</a>)."),
    ]
    cierre = "<p>Ya escribe argumentos disciplinares y revisa su propio texto. Con esto termina el Tema 7. En el Tema 8 hará una <strong>investigación extensa</strong> y se preparará para el GED.</p>"
    glosario = [("Escritura disciplinar", "La propia de una materia, con su evidencia y su precisión."), ("Evidencia documental", "Leyes, cartas, discursos y otros documentos usados como prueba."),
                ("Técnica del sándwich", "Presentar, citar y explicar cada evidencia."), ("Revisar", "Mejorar el contenido y la organización."),
                ("Editar", "Corregir ortografía, puntuación y concordancia."), ("Alfabetización", "Saber leer y escribir.")]
    conexion = ("<p>En la Lección 7.3 del Nivel 3 escribió en las materias con evidencia citada. Hoy añade la precisión disciplinar y el proceso de revisión independiente.</p>"
                "<p><strong>Lo que necesita:</strong> unos 40 minutos para escribir, revisar y reescribir.</p>")
    estd = LE.estandares(["W.1", "W.3"], base=["L.1.1"])
    return C.pagina_leccion(N, LE.titulo(N), "Cada materia argumenta a su manera.", ["Escritura", "Revisión"],
                            ["<strong>Escribir</strong> un argumento con la precisión de una materia.", "<strong>Integrar</strong> evidencia documental: presentar, citar y explicar.",
                             "<strong>Seguir</strong> el proceso de escritura y revisar sin ayuda.", "<strong>Publicar</strong> el texto con herramientas sencillas."],
                            estd, conexion, secciones, tarea, quiz, filas, cierre, ("8-1", LE.titulo("8-1")), glosario, P)


EVD = [("Afirmación: «La Decimonovena Enmienda solo prohibía excluir a alguien por ser mujer».", ["Su texto: prohíbe negar el voto «por razón de sexo»", "La fecha en que entró en vigor: agosto de 1920", "Un discurso de una sufragista de Nueva York"], "Prueba exactamente lo que se afirma."),
       ("Afirmación: «En Puerto Rico, la enmienda no se aplicó en 1920».", ["En 1920 se decidió que no se aplicaba a la isla", "La enmienda prohíbe negar el voto por razón de sexo", "En 1965 se suspendieron las pruebas de alfabetización"], "Documento sobre Puerto Rico."),
       ("Afirmación: «El sufragio de las puertorriqueñas llegó por etapas».", ["La ley de 1929 para las que sabían leer y el cambio de 1935", "El texto completo de la Decimonovena Enmienda de 1920", "La Ley de Ciudadanía Indígena aprobada en 1924"], "Dos etapas documentadas."),
       ("Afirmación: «La altura no indica la salud de una planta».", ["La planta en oscuridad fue la más alta, pero tenía 2 hojas", "Las tres macetas recibieron la misma agua cada dos días", "La planta de luz plena estaba junto a una ventana"], "Contradicción entre altura y salud."),
       ("Afirmación: «Las multas no hacían volver los libros».", ["Al eliminarlas, las devoluciones aumentaron un 240&nbsp;%", "Chicago anunció la medida en septiembre de 2019", "La alcaldía quería quitar barreras a los jóvenes"], "El dato que prueba la afirmación."),
       ("Afirmación: «La baja de la tifoidea tuvo varias causas».", ["El canal (1900), la pasteurización (1909) y la cloración (1912)", "El río Chicago desembocaba en el lago Míchigan", "Desde la década de 1860 un túnel tomaba el agua del lago"], "Varias medidas."),
       ("Una estudiante quiere integrar el Documento 2.", ["Según el Documento 2, la ley de 1924 hizo ciudadanos a los indígenas; antes, la enmienda no los protegía", "Documento 2. Ley de 1924. Indígenas ciudadanos. Muy importante para el tema que estamos tratando aquí.", "Hay un documento de 1924 que es muy interesante y que todos deberían leer con mucha atención y cuidado."], "Presenta, resume y explica."),
       ("Un estudiante escribe: «La enmienda dice “por razón de sexo” (Documento 1)».", ["Explicar qué prueba esa cita", "Copiar el resto de la enmienda", "Ponerla en letras mayúsculas"], "Falta el tercer paso.")]
EVQ = ["¿Qué evidencia la sostiene mejor?"] * 6 + ["¿Cuál integra mejor la evidencia?", "¿Qué le falta?"]
PASOS = ["Planificar", "Borrador", "Revisar", "Editar", "Publicar"]
RV = [("Rosa hace una lista de los documentos que usará y decide en qué orden presentarlos.", 0, "Planificar."), ("Carmen escribe sus ideas en párrafos sin detenerse en las comas.", 1, "Borrador."),
      ("Luis mueve un párrafo al final porque así la conclusión se entiende mejor.", 2, "Revisar: organización."), ("Ana corrige «hubieron» por «hubo» y añade una tilde.", 3, "Editar."),
      ("Pedro borra una oración que repetía la misma idea.", 2, "Revisar: contenido."), ("Marta copia su texto terminado y lo envía al foro del grupo.", 4, "Publicar."),
      ("Jorge escribe su afirmación en una oración y anota debajo dos razones.", 0, "Planificar."), ("Elena añade una explicación después de una cita que estaba sola.", 2, "Revisar: contenido."),
      ("Tomás cambia «la decimonovena enmienda» por «la Decimonovena Enmienda».", 3, "Editar: mayúsculas."), ("Sofía guarda su texto en un documento y lo comparte con su grupo de estudio.", 4, "Publicar.")]
ME = [("Borrador: «Hace mucho tiempo, las mujeres ganaron el voto».", ["Precisar la fecha y el documento: «En 1920, la Decimonovena Enmienda…»", "Cambiar «mujeres» por «señoras» para que suene más formal", "Añadir un signo de exclamación al final de la oración"], "Precisión disciplinar."),
      ("Borrador: «Era muy injusto y todo el mundo lo sabía».", ["Sustituir la opinión por un hecho documentado", "Repetir la oración en el párrafo siguiente", "Escribir «injusto» en letras mayúsculas"], "Tono objetivo."),
      ("Borrador: un párrafo con una cita de la enmienda y nada más.", ["Añadir una oración que explique qué prueba la cita", "Añadir otra cita más de la misma enmienda", "Quitar la cita para que el párrafo sea más corto"], "Falta el análisis."),
      ("Borrador: buen contenido, pero tres faltas de ortografía.", ["Editar las faltas", "Volver a planificar todo", "Escribir otro borrador"], "Convenciones."),
      ("Borrador: «Las puertorriqueñas tardaron bastante en poder votar».", ["Precisar: «en 1929, las que sabían leer; desde 1935, sin esa limitación»", "Cambiar «bastante» por «muchísimo» para darle más fuerza", "Quitar «puertorriqueñas» para que la oración sea más corta"], "Fechas exactas y comprobables."),
      ("Borrador: la afirmación aparece en el último párrafo.", ["Moverla al final de la introducción", "Repetirla en todos los párrafos", "Eliminarla porque ya se entiende"], "El lector debe saber pronto qué se defiende."),
      ("Borrador: tres párrafos que empiezan con «Y también».", ["Variar las transiciones según la relación entre las ideas", "Quitar todas las transiciones del texto", "Escribir «Y también» en negrita"], "Transiciones variadas (Lección 7.2)."),
      ("Borrador: «La planta C creció mucho».", ["Precisar: «La planta C llegó a 18.8&nbsp;cm el día 21»", "Cambiar «mucho» por «muchísimo» para dar más fuerza", "Añadir «en mi opinión» al principio de la oración"], "Dato con cifra y unidad.")]


def tb(t, q): return f'<div class="texto-breve"><p>{t}</p></div><p><strong>{q}</strong></p>'


def practica():
    m1 = [it(tb(t, q), o, e, "Elija la evidencia que prueba exactamente lo que se afirma, presentada, citada y explicada.") for (t, o, e), q in zip(EVD, EVQ)]
    m2 = [{"enun": tb(t, "¿Qué paso del proceso es?"), "ops": PASOS, "ok": k, "enOrden": True, "pista": "Revisar cambia el contenido o el orden; editar corrige la forma; publicar es compartir.", "exp": e} for t, k, e in RV]
    m3 = [it(tb(t, "¿Qué mejora es la más pertinente?"), o, e, "Busque la mejora que gana precisión, evidencia u objetividad.") for t, o, e in ME]
    mods = [("evidencia", "La evidencia documental adecuada", C.om("m1", "Elija la evidencia o la integración más adecuada.")),
            ("proceso", "El paso del proceso", C.om("m2", "Diga qué paso del proceso de escritura es.") + '<p class="fuente">Personajes creados para esta lección.</p>'),
            ("mejora", "La mejora más pertinente", C.om("m3", "Elija la mejora más pertinente para el borrador."))]
    js = C.js_datos("M1", m1) + C.js_datos("M2", m2) + C.js_datos("M3", m3) + 'creaBanco("m1", M1);\ncreaBanco("m2", M2);\ncreaBanco("m3", M3);\n'
    return C.pagina_practica(N, LE.titulo(N), "Tres actividades · los ejercicios cambian cada vez · dos intentos en cada uno", mods, js)


if __name__ == "__main__":
    LE.construye(N, leccion, practica, horas="Unas 3 a 4 horas")
