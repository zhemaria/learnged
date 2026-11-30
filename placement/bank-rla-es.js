/* LearnGED · Prueba de ubicación de Lectura y escritura (español) · banco de preguntas
   Traído tal cual de GEDparaHispanos (examen/placement_leng), alineado con los Niveles 1–4 de Artes del lenguaje.
   En cada pregunta, la PRIMERA opción es la correcta; el motor las baraja. José M. Fernández · CC BY-NC-SA 4.0 */
var TEXTOS = {
  1: [
    { titulo: "Aviso de la clínica del barrio",
      html: '<div class="aviso-texto"><p><strong>CLÍNICA DEL BARRIO</strong></p><p><strong>Vacunas gratis contra la gripe</strong></p>' +
            '<p>Sábado 12 de octubre, de 9:00 a. m. a 1:00 p. m.</p><p>Lugar: Centro Comunitario, calle Main 450</p>' +
            '<p>Traiga su identificación. No necesita cita.</p><p>Los niños mayores de 6 meses deben venir con un adulto.</p></div>',
      preguntas: [
        { p: "¿Qué ofrece la clínica?", o: ["Vacunas gratis contra la gripe", "Clases de cocina", "Exámenes de la vista", "Ropa para niños"] },
        { p: "¿Qué día es la actividad?", o: ["El sábado 12 de octubre", "El domingo 12 de octubre", "El sábado 1 de octubre", "Todos los sábados"] },
        { p: "¿Dónde es la actividad?", o: ["En el Centro Comunitario de la calle Main 450", "En el hospital de la ciudad", "En la escuela del barrio", "En la clínica del centro"] },
        { p: "¿Qué debe llevar la persona?", o: ["Su identificación", "Una cita", "Dinero en efectivo", "Una foto"] },
        { p: "¿Hace falta pedir cita?", o: ["No, no necesita cita.", "Sí, hay que llamar antes.", "Solo para los niños.", "El aviso no lo dice."] },
        { p: "¿Con quién deben ir los niños?", o: ["Con un adulto", "Con su maestro", "Con otro niño", "Pueden ir solos"] }
      ] },
    { titulo: "Carlos en la ciudad",
      html: '<p>Carlos llegó a Chicago en marzo. Al principio no conocía a nadie y pasaba las tardes solo en su cuarto.</p>' +
            '<p>Un día fue a la biblioteca del barrio y vio un cartel: «Clases de inglés gratis». Se inscribió esa misma tarde.</p>' +
            '<p>Ahora va a clase los martes y los jueves por la noche. Allí conoció a Rosa y a Miguel, que también son nuevos en la ciudad. Después de clase, los tres toman un café juntos. Carlos ya no se siente solo.</p>',
      preguntas: [
        { p: "¿Cuándo llegó Carlos a Chicago?", o: ["En marzo", "En mayo", "En diciembre", "El texto no lo dice"] },
        { p: "¿Dónde vio Carlos el cartel?", o: ["En la biblioteca del barrio", "En la escuela", "En su trabajo", "En el periódico"] },
        { p: "¿Qué días va Carlos a clase?", o: ["Los martes y los jueves", "Los lunes y los miércoles", "Solo los sábados", "Todos los días"] },
        { p: "¿Qué pasó primero?", o: ["Carlos vio el cartel.", "Carlos se inscribió.", "Carlos conoció a Rosa y a Miguel.", "Carlos tomó un café con sus amigos."] },
        { p: "¿Cómo se sentía Carlos al principio?", o: ["Solo", "Alegre", "Enojado", "Cansado de estudiar"] },
        { p: "¿Cuál es la idea principal del texto?", o: ["Las clases ayudaron a Carlos a no sentirse solo.", "La biblioteca tiene muchos carteles.", "Rosa y Miguel son nuevos en la ciudad.", "El café es bueno después de clase."] }
      ] }
  ],
  2: [
    { titulo: "Treinta minutos que cuidan su salud",
      html: '<p>Muchos adultos pasan casi todo el día sentados: en el carro, en el trabajo y frente al televisor. Los médicos llaman a esta forma de vida <em>sedentaria</em>, y advierten que aumenta el riesgo de enfermedades del corazón y de diabetes.</p>' +
            '<p>La buena noticia es que no hace falta ir a un gimnasio para cuidarse. Caminar a paso rápido unos treinta minutos al día fortalece el corazón, ayuda a dormir mejor y mejora el estado de ánimo. Si no tiene media hora seguida, puede dividirla en tres caminatas de diez minutos: bajarse del autobús una parada antes, usar las escaleras o salir a caminar después de comer.</p>',
      preguntas: [
        { p: "¿Cuál es la idea principal del texto?", o: ["Caminar un rato cada día es una forma sencilla de cuidar la salud.", "Los gimnasios son demasiado caros.", "La diabetes es una enfermedad del corazón.", "Hay que dejar de ver televisión."] },
        { p: "Según el texto, ¿qué significa una forma de vida «sedentaria»?", o: ["Con muy poco movimiento físico", "Con mucho trabajo", "Con buena alimentación", "Con muchos viajes"] },
        { p: "Según el texto, ¿cuál es un beneficio de caminar?", o: ["Ayuda a dormir mejor.", "Cura la diabetes.", "Reemplaza a los medicamentos.", "Hace bajar de peso en una semana."] },
        { p: "¿Qué recomienda el texto a quien no tiene media hora seguida?", o: ["Dividirla en tres caminatas de diez minutos", "Caminar solo los fines de semana", "Ir al gimnasio por la noche", "Correr cinco minutos"] },
        { p: "¿Con qué propósito se escribió el texto?", o: ["Para informar y animar a los lectores a caminar", "Para vender zapatos deportivos", "Para contar la historia de un médico", "Para criticar a los gimnasios"] },
        { p: "¿Qué relación hay entre los dos párrafos?", o: ["El primero presenta un problema y el segundo propone una solución.", "Los dos cuentan la misma historia.", "El segundo contradice al primero.", "El primero es un ejemplo del segundo."] }
      ] },
    { titulo: "El huerto de la esquina",
      html: '<p>Hace tres años, el terreno de la esquina de Ashland y la calle 18 era un lote vacío lleno de basura. Un grupo de vecinos pidió permiso a la ciudad para limpiarlo y convertirlo en un huerto comunitario.</p>' +
            '<p>Hoy, treinta familias cultivan allí tomates, chiles, cilantro y calabazas. Cada familia cuida una parcela pequeña, y todos comparten las herramientas y el agua. Los sábados, los voluntarios enseñan a los niños a sembrar. Además de verduras frescas, el huerto les dio algo que no esperaban: los vecinos, que antes apenas se saludaban, ahora se conocen por su nombre.</p>',
      preguntas: [
        { p: "¿De qué trata principalmente el texto?", o: ["De cómo un lote vacío se convirtió en un huerto que unió a los vecinos", "De cómo sembrar tomates y chiles", "De los problemas de basura en Chicago", "De las leyes de la ciudad sobre terrenos"] },
        { p: "¿Qué había en la esquina hace tres años?", o: ["Un lote vacío lleno de basura", "Un huerto pequeño", "Una tienda de verduras", "Un parque para niños"] },
        { p: "¿Qué hicieron los vecinos antes de limpiar el terreno?", o: ["Pidieron permiso a la ciudad.", "Sembraron tomates.", "Compraron herramientas.", "Enseñaron a los niños a sembrar."] },
        { p: "En el texto, ¿qué es una «parcela»?", o: ["Un pedazo pequeño de terreno", "Una herramienta para sembrar", "Un tipo de verdura", "Una reunión de vecinos"] },
        { p: "¿Qué comparten todas las familias?", o: ["Las herramientas y el agua", "Las verduras que cosechan", "Una misma parcela", "El dinero de la venta"] },
        { p: "¿Qué beneficio del huerto «no esperaban» los vecinos?", o: ["Que los vecinos llegaran a conocerse", "Que hubiera verduras frescas", "Que la ciudad les diera permiso", "Que el terreno quedara limpio"] }
      ] }
  ],
  3: [
    { titulo: "¿Cuatro días de trabajo a la semana?",
      html: '<p>Cada vez más empresas prueban la semana laboral de cuatro días. En un programa piloto realizado en el Reino Unido en 2022, unas 60 empresas redujeron la jornada sin bajar los sueldos. Al terminar los seis meses, la mayoría decidió mantener el nuevo horario, y muchas informaron que sus empleados faltaban menos por enfermedad.</p>' +
            '<p>Los defensores de la idea sostienen que un trabajador descansado rinde más. Sin embargo, el modelo no sirve igual para todos los oficios: un hospital o una tienda que abre siete días no puede cerrar un día más sin contratar personal. Por eso, más que una solución universal, la semana de cuatro días parece una opción que cada sector tendrá que adaptar a su realidad.</p>',
      preguntas: [
        { p: "¿Cuál es la postura del autor?", o: ["La semana de cuatro días puede funcionar, pero cada sector debe adaptarla.", "Todas las empresas deberían adoptar ya la semana de cuatro días.", "La semana de cuatro días es un fracaso.", "Los hospitales deberían cerrar un día a la semana."] },
        { p: "¿Qué evidencia usa el autor para mostrar resultados positivos?", o: ["El programa piloto del Reino Unido, en el que la mayoría mantuvo el horario", "La opinión de un trabajador descansado", "Una encuesta a hospitales y tiendas", "Su propia experiencia en una empresa"] },
        { p: "¿Qué función cumple «Sin embargo» en el segundo párrafo?", o: ["Introduce una limitación a la idea anterior.", "Da un ejemplo de la idea anterior.", "Resume todo el texto.", "Indica el orden en que ocurrieron los hechos."] },
        { p: "¿Cuál de estas afirmaciones es un hecho que se puede comprobar?", o: ["En 2022, unas 60 empresas del Reino Unido participaron en un programa piloto.", "Un trabajador descansado rinde más.", "La semana de cuatro días es una opción que cada sector adaptará.", "Trabajar cuatro días es mejor para todos."] },
        { p: "En el texto, ¿qué significa «sostienen»?", o: ["Afirman y defienden", "Cargan con las manos", "Dudan", "Rechazan"] },
        { p: "¿Qué se puede inferir sobre una tienda que abre los siete días?", o: ["Tendría más gastos si adoptara la semana de cuatro días.", "Ya tiene una semana de cuatro días.", "No tiene empleados.", "Participó en el programa del Reino Unido."] }
      ] },
    { titulo: "La carta",
      html: '<p>Doña Elena guardó la carta en el bolsillo del delantal sin abrirla. Durante toda la mañana atendió la fonda como siempre: sirvió cafés, cobró y limpió las mesas. Pero dos veces se le cayó la cuchara, y una vez le dio mal el cambio a un cliente que venía todos los días.</p>' +
            '<p>Al mediodía, cuando el local se vació, se sentó junto a la ventana, sacó el sobre y miró el sello: venía de su pueblo. Respiró hondo, lo abrió con cuidado y empezó a leer. Poco a poco, sus hombros se relajaron y una sonrisa le llenó la cara.</p>',
      preguntas: [
        { p: "¿Qué se puede inferir sobre cómo se sentía doña Elena durante la mañana?", o: ["Estaba nerviosa por la carta.", "Estaba aburrida del trabajo.", "Estaba enojada con un cliente.", "Estaba contenta y tranquila."] },
        { p: "¿Qué detalle del texto apoya mejor esa inferencia?", o: ["Se le cayó la cuchara y se equivocó con el cambio.", "Sirvió cafés y limpió las mesas.", "El cliente venía todos los días.", "Se sentó junto a la ventana."] },
        { p: "¿Qué se puede inferir sobre el contenido de la carta?", o: ["Traía buenas noticias.", "Traía malas noticias.", "Era una factura.", "Estaba vacía."] },
        { p: "¿Por qué esperó doña Elena al mediodía para abrir la carta?", o: ["Quería leerla con calma, cuando no hubiera clientes.", "La carta llegó al mediodía.", "No sabía leer.", "El cliente se la pidió."] },
        { p: "Por el contexto, ¿qué es una «fonda»?", o: ["Un restaurante pequeño y sencillo", "Una oficina de correos", "Una casa en el pueblo", "Una tienda de ropa"] },
        { p: "¿Cómo está organizado el relato?", o: ["En orden cronológico, de la mañana al mediodía", "Como una comparación entre dos personajes", "Como un problema y su solución técnica", "Como una lista de instrucciones"] }
      ] }
  ],
  4: [
    { titulo: "Dos opiniones sobre el trabajo desde casa",
      html: '<h3>Texto A</h3><p>El trabajo remoto aumenta la productividad. Un estudio de la Universidad de Stanford con empleados de una agencia de viajes encontró que quienes trabajaban desde casa rendían un 13 % más, en parte porque tomaban menos pausas y pedían menos días por enfermedad. Además, eliminar el traslado devuelve a cada trabajador horas de su vida que puede dedicar a su familia o a descansar.</p>' +
            '<h3>Texto B</h3><p>El trabajo remoto debilita a los equipos. Las mejores ideas suelen nacer de conversaciones espontáneas en un pasillo o durante el almuerzo, algo que una videollamada programada no puede reemplazar. Los empleados nuevos son los más perjudicados: sin compañeros cerca, aprenden más despacio y se sienten aislados. Una empresa que solo mide cuántas tareas se terminan puede no ver lo que está perdiendo.</p>',
      preguntas: [
        { p: "¿En qué se diferencian principalmente las dos posturas?", o: ["A se centra en el rendimiento de cada trabajador y B en la colaboración del equipo.", "A habla de viajes y B de comida.", "A está en contra del trabajo remoto y B a favor.", "Los dos textos dicen lo mismo con otras palabras."] },
        { p: "¿Qué tipo de evidencia usa el Texto A que no usa el Texto B?", o: ["Un estudio con un dato numérico", "Una experiencia personal del autor", "La opinión de un empleado nuevo", "Una comparación con otros países"] },
        { p: "¿Cuál es una debilidad del argumento del Texto A?", o: ["Generaliza a partir de un estudio hecho en un solo tipo de empresa.", "No da ninguna razón.", "Ataca a quienes piensan distinto.", "Usa demasiadas preguntas."] },
        { p: "¿Cómo respondería el autor del Texto B al dato del 13 % del Texto A?", o: ["Diría que medir tareas terminadas no muestra lo que se pierde en colaboración.", "Diría que el 13 % es un número demasiado bajo.", "Estaría de acuerdo en que el trabajo remoto es mejor.", "Diría que las agencias de viajes no existen."] },
        { p: "En el Texto B, ¿qué significa «perjudicados»?", o: ["Afectados de forma negativa", "Premiados", "Juzgados en un tribunal", "Distraídos"] },
        { p: "¿Qué afirmación del Texto B se presenta sin evidencia que la respalde?", o: ["Las mejores ideas suelen nacer de conversaciones espontáneas.", "Existen las videollamadas programadas.", "Algunas empresas miden cuántas tareas se terminan.", "Hay empleados nuevos en las empresas."] }
      ] },
    { titulo: "El voto de las mujeres",
      html: '<p>(1) En 1920 se ratificó la Decimonovena Enmienda a la Constitución de los Estados Unidos, que prohibió negar el derecho al voto por razón de sexo. (2) Fue, sin duda, el momento más inspirador de toda la historia del país. (3) La enmienda transformó la participación democrática: al eliminar la exclusión electoral de las mujeres, abrió el camino a leyes posteriores sobre igualdad. (4) Sin embargo, algunos historiadores señalan que el cambio fue incompleto, porque muchas mujeres afroamericanas, latinas e indígenas siguieron enfrentando barreras para votar durante décadas.</p>',
      preguntas: [
        { p: "¿Qué tipo de enunciado es la oración (1)?", o: ["Un hecho: se puede comprobar con documentos y fechas.", "Una opinión personal del autor.", "Un juicio razonado.", "Una pregunta retórica."] },
        { p: "¿Qué tipo de enunciado es la oración (2)?", o: ["Una opinión: expresa una valoración sin ofrecer evidencia.", "Un hecho comprobable.", "Un juicio razonado apoyado en datos.", "Una cita de un historiador."] },
        { p: "¿Por qué la oración (3) es un juicio razonado?", o: ["Porque hace una evaluación y la justifica con una razón y una consecuencia.", "Porque da una fecha exacta.", "Porque expresa solo un sentimiento.", "Porque repite la oración (1)."] },
        { p: "¿Qué función cumple la oración (4)?", o: ["Presenta un contrapunto que matiza las ideas anteriores.", "Resume la oración (2).", "Da un ejemplo de lo inspirador de la enmienda.", "Explica cómo se ratificó la enmienda."] },
        { p: "En la oración (1), ¿qué significa «se ratificó»?", o: ["Se aprobó oficialmente.", "Se rechazó.", "Se escribió por primera vez.", "Se discutió en secreto."] },
        { p: "¿Qué conclusión apoya mejor el texto completo?", o: ["La enmienda fue un gran avance, aunque no eliminó todas las barreras para votar.", "La enmienda no cambió nada.", "Después de 1920 ya no hubo ninguna barrera para votar.", "Solo los historiadores entienden la enmienda."] }
      ] }
  ]
};

/* =====================================================================
   2. PREGUNTAS DE LENGUAJE POR NIVEL (se eligen 4 al azar)
   c = oración de apoyo que se muestra encima de la pregunta.
   ===================================================================== */
var LENGUAJE = {
  1: [
    { p: "¿Qué palabra va primero en orden alfabético?", o: ["casa", "mesa", "perro", "tren"] },
    { p: "¿Qué oración está bien escrita?", o: ["María vive en Chicago.", "maría vive en chicago.", "María vive en chicago.", "maría vive en Chicago."] },
    { p: "¿Cuál es una pregunta bien escrita?", o: ["¿Dónde está la parada del autobús?", "Dónde está la parada del autobús?", "¿Dónde está la parada del autobús.", "¿dónde está la parada del autobús?"] },
    { p: "¿Cuántas sílabas tiene la palabra «mariposa»?", o: ["Cuatro: ma-ri-po-sa", "Tres: mari-po-sa", "Dos: mari-posa", "Cinco: m-a-ri-po-sa"] },
    { p: "Complete la oración: «Las flores ___ están en la mesa.»", o: ["rojas", "rojo", "roja", "rojos"] },
    { p: "Complete la oración: «Ayer yo ___ al mercado con mi hermana.»", o: ["fui", "voy", "iré", "vaya"] },
    { p: "¿Cuál de estas palabras es un sustantivo (el nombre de una cosa)?", o: ["ventana", "rápido", "correr", "azul"] }
  ],
  2: [
    { p: "¿En cuál de estas palabras hay un diptongo (dos vocales en la misma sílaba)?", o: ["puerta", "país", "leer", "mar"] },
    { p: "En la palabra «deshacer», ¿qué significa el prefijo «des-»?", o: ["Lo contrario de la acción", "Hacer algo antes", "Hacer algo otra vez", "Hacer algo mucho"] },
    { p: "En la palabra «panadería», ¿qué indica la terminación «-ería»?", o: ["Un lugar donde se hace o se vende algo", "Una persona que trabaja", "Algo pequeño", "Algo que pasó antes"] },
    { c: "El señor habló lentamente para que todos lo entendieran.", p: "¿Cuál es el adverbio de esta oración?", o: ["lentamente", "señor", "habló", "todos"] },
    { p: "Complete la oración: «Todas las mañanas, Luis ___ lava la cara con agua fría.»", o: ["se", "le", "lo", "les"] },
    { p: "¿Cuál de estas es una oración compuesta (dos ideas unidas por un conector)?", o: ["Quería ir al cine, pero tenía que trabajar.", "Mi hermana trabaja en un hospital.", "El perro de mi vecino ladra mucho.", "Mañana por la tarde."] },
    { p: "¿Qué oración tiene la coma bien puesta?", o: ["Carmen, ven a comer.", "Carmen ven, a comer.", "Carmen ven a, comer.", "Carmen ven a comer,"] },
    { p: "¿Qué palabra está bien escrita?", o: ["camión", "arbol", "facil", "lapiz"] },
    { p: "Usted le escribe a su jefe para pedir un día libre. ¿Qué forma es la más adecuada?",
      o: ["Estimado señor Pérez: le escribo para solicitar el viernes libre por una cita médica.", "Oye, jefe, el viernes no voy, tengo cita.", "¡Hola! El viernes no cuentes conmigo, ¿ok?", "Jefe: viernes libre. Gracias."] },
    { c: "Durante la reunión, Rosa no escuchó nada de lo que dijeron. Estaba en las nubes.", p: "¿Qué quiere decir que Rosa «estaba en las nubes»?", o: ["Estaba distraída, pensando en otras cosas.", "Estaba viajando en avión.", "Estaba muy enojada.", "Estaba en un lugar muy alto."] }
  ],
  3: [
    { p: "Complete la oración: «El libro ___ me prestaste es muy interesante.»", o: ["que", "quien", "cuyo", "donde"] },
    { p: "Complete la oración: «Fue a trabajar ___ se sentía un poco enfermo.»", o: ["aunque", "porque", "si", "para que"] },
    { p: "Complete la oración: «Cuando llegamos a la estación, el tren ya ___.»", o: ["había salido", "sale", "saldrá", "salga"] },
    { p: "¿Cuál de estas es un fragmento, es decir, una oración incompleta?", o: ["Porque el autobús llegó tarde.", "El autobús llegó tarde.", "Llegué tarde porque el autobús se retrasó.", "¿Por qué llegó tarde el autobús?"] },
    { p: "¿Qué signo falta en la oración? «Para la receta necesita tres ingredientes___ harina, huevos y leche.»", o: ["Dos puntos ( : )", "Punto y coma ( ; )", "Coma ( , )", "Comillas ( « » )"] },
    { p: "Las palabras «biología» y «biografía» tienen la raíz griega «bio-». ¿Qué significa?", o: ["vida", "escritura", "tierra", "estudio"] },
    { c: "Antes de publicar el estudio, la científica quiso verificar los resultados.", p: "¿Qué palabra puede reemplazar a «verificar» sin cambiar el sentido?", o: ["comprobar", "ocultar", "olvidar", "celebrar"] },
    { p: "¿Cuál de estas oraciones contiene un símil (una comparación con «como»)?", o: ["El niño corrió rápido como el viento.", "Sus ojos eran dos luceros.", "La ciudad nunca duerme.", "El tiempo es oro."] },
    { p: "Elija la oración con la concordancia correcta.", o: ["El grupo de estudiantes presentó sus proyectos.", "El grupo de estudiantes presentaron sus proyectos.", "Los grupo de estudiantes presentó sus proyectos.", "El grupo de estudiantes presentarán ayer sus proyectos."] }
  ],
  4: [
    { p: "¿Qué oración tiene una estructura paralela correcta?",
      o: ["El programa ayuda a leer mejor, escribir con claridad y pensar de forma crítica.", "El programa ayuda a leer mejor, la escritura clara y que piensen de forma crítica.", "El programa ayuda a la lectura, escribir con claridad y pensando críticamente.", "El programa ayuda leyendo mejor, a escribir con claridad y el pensamiento crítico."] },
    { c: "Después de perder el autobús, mojarse con la lluvia y olvidar las llaves, Julio suspiró: «¡Qué día tan maravilloso!».", p: "¿Qué recurso usa Julio al hablar?", o: ["Ironía", "Símil", "Hipérbole", "Onomatopeya"] },
    { c: "«Nuestra empresa está realizando un ajuste de personal», anunció el gerente.", p: "La expresión «ajuste de personal» es un eufemismo. ¿Qué suaviza?", o: ["Que van a despedir a empleados", "Que van a subir los sueldos", "Que van a cambiar los uniformes", "Que van a contratar a más gente"] },
    { p: "¿Qué palabra describe con una connotación positiva a una persona que gasta poco dinero?", o: ["ahorrativa", "tacaña", "avara", "mezquina"] },
    { c: "«Mi vecino fumó toda su vida y vivió hasta los 95 años. Por lo tanto, fumar no hace daño.»", p: "¿Cuál es la principal debilidad de este argumento?", o: ["Saca una conclusión general a partir de un solo caso.", "Usa demasiados datos científicos.", "No dice la edad del vecino.", "Ataca a los médicos."] },
    { p: "¿Qué oración usa correctamente la puntuación con un conector?", o: ["Aunque el experimento falló dos veces, el equipo siguió investigando; por lo tanto, logró el resultado esperado.", "El candidato preparó su discurso; sin embargo no convenció al público.", "La ley fue aprobada, pero, la comunidad no estuvo de acuerdo.", "Si estudia con dedicación. Aprobará el examen."] },
    { c: "«Nueve de cada diez dentistas recomiendan la pasta dental Sonrisa Blanca.»", p: "¿Qué técnica de persuasión usa este anuncio?", o: ["Apelar a la autoridad de expertos", "Apelar al miedo", "Atacar a la competencia", "Contar una historia personal"] },
    { c: "«¿Quién no quiere un futuro mejor para sus hijos? Por eso debemos invertir en nuestras escuelas.»", p: "¿Con qué propósito usa el orador la pregunta del principio?", o: ["Para que el público se sienta de acuerdo sin necesidad de responder", "Para pedir datos al público", "Para cambiar de tema", "Para mostrar que no sabe la respuesta"] },
    { c: "El discurso del senador fue tan prolijo que, a la media hora, el público empezó a bostezar.", p: "Por el contexto, ¿qué significa «prolijo»?", o: ["Largo y con demasiados detalles", "Breve y claro", "Muy emocionante", "Dicho en voz muy baja"] }
  ]
};

/* Bloque de cada nivel: un texto al azar con 6 preguntas + 4 preguntas de lenguaje al azar */
var BLOQUES_LECTURA = (function(){
  function baraja(l){ var c = l.slice(); for (var i = c.length - 1; i > 0; i--){ var j = Math.floor(Math.random() * (i + 1)), x = c[i]; c[i] = c[j]; c[j] = x; } return c; }
  var b = {};
  [1, 2, 3, 4].forEach(function(n){
    b[n] = function(){
      var t = baraja(TEXTOS[n])[0];
      var l = t.preguntas.slice(0, 6).map(function(q){ return { p: q.p, o: q.o, c: q.c, texto: t }; });
      return l.concat(baraja(LENGUAJE[n]).slice(0, 4));
    };
  });
  return b;
})();
