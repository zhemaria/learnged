/* LearnGED · Bancos de palabras de los juegos (rosco y sopa de letras), por materia y por idioma.
   Para añadir una materia: copie el bloque «ciencias» con otro nombre (matematicas, sociales, lenguaje) y cambie las palabras.
   ROSCO: una entrada por letra. tipo "empieza" (la respuesta empieza por esa letra) o "contiene" (la lleva dentro).
          r = respuestas aceptadas (sin importar tildes ni mayúsculas); la primera es la que se muestra.
   SOPA:  rondas de hasta 10 palabras (en mayúsculas, sin tildes ni espacios; máximo 14 letras), cada una con su definición.
   José M. Fernández · CC BY-NC-SA 4.0 */
window.LEARNGED_BANCOS = {
  ciencias: {
    nombre: { es: "Ciencias", en: "Science" },
    curso: { es: "/es/ciencias/", en: "/science/" },
    rosco: {
      es: [
        ["A", "empieza", "La partícula más pequeña de un elemento que conserva sus propiedades químicas.", ["Átomo"]],
        ["B", "empieza", "Ciencia que estudia los seres vivos.", ["Biología"]],
        ["C", "empieza", "Unidad básica de todos los seres vivos.", ["Célula"]],
        ["D", "empieza", "Masa de un cuerpo por unidad de volumen.", ["Densidad"]],
        ["E", "empieza", "Conjunto formado por los seres vivos de un lugar y el medio en que viven.", ["Ecosistema"]],
        ["F", "empieza", "Proceso con el que las plantas usan la luz del sol para fabricar su alimento.", ["Fotosíntesis"]],
        ["G", "empieza", "Fuerza de atracción entre los cuerpos por su masa; la que nos mantiene sobre la Tierra.", ["Gravedad", "Gravitación"]],
        ["H", "empieza", "Elemento químico de número atómico 1; el más ligero de todos.", ["Hidrógeno"]],
        ["I", "empieza", "Tendencia de un cuerpo a seguir en reposo o en movimiento si ninguna fuerza lo cambia.", ["Inercia"]],
        ["J", "empieza", "Período de la era de los dinosaurios en que aparecieron las primeras aves.", ["Jurásico"]],
        ["K", "empieza", "Unidad de masa equivalente a mil gramos.", ["Kilogramo"]],
        ["L", "empieza", "Forma de energía que hace visibles los objetos.", ["Luz"]],
        ["M", "empieza", "Grupo de dos o más átomos unidos, como el agua (H₂O).", ["Molécula"]],
        ["N", "empieza", "Partícula sin carga eléctrica que está en el núcleo del átomo.", ["Neutrón"]],
        ["Ñ", "contiene", "Tiempo que tarda la Tierra en dar una vuelta completa alrededor del Sol.", ["Año"]],
        ["O", "empieza", "Gas que respiramos y que las plantas liberan en la fotosíntesis.", ["Oxígeno"]],
        ["P", "empieza", "Cuarto estado de la materia: gas tan caliente que sus átomos pierden electrones, como en el Sol.", ["Plasma"]],
        ["Q", "empieza", "Ciencia que estudia la composición de la materia y cómo se transforma.", ["Química"]],
        ["R", "empieza", "Proceso en el que unas sustancias se transforman en otras nuevas.", ["Reacción", "Reacción química"]],
        ["S", "empieza", "Mezcla en la que una sustancia se disuelve por completo en otra, como la sal en el agua.", ["Solución", "Disolución"]],
        ["T", "empieza", "Explicación de la naturaleza muy comprobada y apoyada por muchas pruebas, como la de la evolución.", ["Teoría"]],
        ["U", "empieza", "Todo lo que existe: el espacio, el tiempo, la materia y la energía.", ["Universo"]],
        ["V", "empieza", "Distancia que recorre un cuerpo en una dirección por unidad de tiempo.", ["Velocidad"]],
        ["W", "empieza", "Unidad de potencia del Sistema Internacional, también llamada vatio.", ["Watt", "Vatio"]],
        ["X", "empieza", "Gas noble de número atómico 54 que se usa en algunas lámparas.", ["Xenón"]],
        ["Y", "contiene", "Descarga eléctrica entre las nubes y la tierra durante una tormenta.", ["Rayo"]],
        ["Z", "empieza", "Metal de número atómico 30 con el que se cubre el acero para que no se oxide.", ["Zinc", "Cinc"]]
      ],
      en: [
        ["A", "starts", "The smallest particle of an element that keeps its chemical properties.", ["Atom"]],
        ["B", "starts", "The science that studies living things.", ["Biology"]],
        ["C", "starts", "The basic unit of all living things.", ["Cell"]],
        ["D", "starts", "The mass of an object per unit of volume.", ["Density"]],
        ["E", "starts", "All the living things in an area together with their surroundings.", ["Ecosystem"]],
        ["F", "starts", "The remains or traces of an ancient living thing preserved in rock.", ["Fossil"]],
        ["G", "starts", "The force of attraction between objects because of their mass; it keeps us on Earth.", ["Gravity", "Gravitation"]],
        ["H", "starts", "The chemical element with atomic number 1; the lightest of all.", ["Hydrogen"]],
        ["I", "starts", "The tendency of an object to stay at rest or keep moving unless a force changes it.", ["Inertia"]],
        ["J", "starts", "The period of the age of dinosaurs when the first birds appeared.", ["Jurassic"]],
        ["K", "starts", "A unit of mass equal to 1,000 grams (about 2.2 pounds).", ["Kilogram"]],
        ["L", "starts", "The form of energy that makes objects visible.", ["Light"]],
        ["M", "starts", "A group of two or more atoms joined together, like water (H₂O).", ["Molecule"]],
        ["N", "starts", "The particle with no electric charge in the nucleus of an atom.", ["Neutron"]],
        ["O", "starts", "The gas we breathe in, which plants release during photosynthesis.", ["Oxygen"]],
        ["P", "starts", "The process plants use to make food from sunlight, water, and carbon dioxide.", ["Photosynthesis"]],
        ["Q", "starts", "A hard mineral made of silicon and oxygen; it is the main part of most sand.", ["Quartz"]],
        ["R", "starts", "A process in which substances change into new substances.", ["Reaction", "Chemical reaction"]],
        ["S", "starts", "A mixture in which one substance dissolves completely in another, like salt in water.", ["Solution"]],
        ["T", "starts", "A well-tested explanation of nature supported by a lot of evidence, like evolution.", ["Theory"]],
        ["U", "starts", "Everything that exists: space, time, matter, and energy.", ["Universe"]],
        ["V", "starts", "The distance an object travels in one direction per unit of time.", ["Velocity"]],
        ["W", "starts", "The unit of power in the metric system; a 60-___ light bulb.", ["Watt"]],
        ["X", "contains", "Carbon di___: the gas that animals breathe out and plants take in.", ["Dioxide"]],
        ["Y", "contains", "The ability to do work; it can be kinetic or potential.", ["Energy"]],
        ["Z", "starts", "The cell formed when an egg cell and a sperm cell join.", ["Zygote"]]
      ]
    },
    sopa: {
      es: [
        { titulo: "La vida", palabras: [
          ["CELULA", "Unidad básica de todos los seres vivos."],
          ["CITOPLASMA", "Sustancia gelatinosa que llena la célula, entre la membrana y el núcleo."],
          ["NUCLEO", "Parte de la célula que guarda el ADN y dirige su actividad."],
          ["MOLECULA", "Grupo de átomos unidos, como el agua."],
          ["ATOMO", "Partícula más pequeña de un elemento."],
          ["ECOSISTEMA", "Seres vivos de un lugar junto con su medio."],
          ["PULMON", "Órgano donde la sangre recibe oxígeno."],
          ["CORAZON", "Órgano que bombea la sangre por el cuerpo."],
          ["GENETICA", "Ciencia que estudia la herencia."],
          ["EVOLUCION", "Cambio de las especies a lo largo de muchas generaciones."]] },
        { titulo: "La física, la Tierra y el espacio", palabras: [
          ["FUERZA", "Empuje o tirón que puede cambiar el movimiento de un cuerpo."],
          ["TRABAJO", "Fuerza aplicada a lo largo de una distancia."],
          ["SONIDO", "Vibración que viaja por el aire y otros medios."],
          ["TERMODINAMICA", "Parte de la física que estudia el calor y la energía."],
          ["OPTICA", "Parte de la física que estudia la luz."],
          ["POLEA", "Máquina simple: una rueda con una cuerda para levantar cargas."],
          ["ELEMENTO", "Sustancia formada por una sola clase de átomos."],
          ["TECTONICA", "Teoría de las placas que forman la corteza terrestre y se mueven."],
          ["SOLAR", "Del Sol, como la energía o el sistema ___."],
          ["GALAXIA", "Enorme grupo de estrellas, como la Vía Láctea."]] }
      ],
      en: [
        { titulo: "Life", palabras: [
          ["CELL", "The basic unit of all living things."],
          ["CYTOPLASM", "The jelly-like substance that fills a cell, between the membrane and the nucleus."],
          ["NUCLEUS", "The part of a cell that holds the DNA and controls the cell."],
          ["MOLECULE", "A group of atoms joined together, like water."],
          ["ATOM", "The smallest particle of an element."],
          ["ECOSYSTEM", "The living things of an area together with their surroundings."],
          ["LUNG", "The organ where the blood picks up oxygen."],
          ["HEART", "The organ that pumps blood through the body."],
          ["GENETICS", "The science that studies heredity."],
          ["EVOLUTION", "The change of species over many generations."]] },
        { titulo: "Physics, Earth, and space", palabras: [
          ["FORCE", "A push or a pull that can change how an object moves."],
          ["WORK", "A force applied over a distance."],
          ["SOUND", "A vibration that travels through air and other materials."],
          ["THERMODYNAMICS", "The part of physics that studies heat and energy."],
          ["OPTICS", "The part of physics that studies light."],
          ["PULLEY", "A simple machine: a wheel with a rope to lift loads."],
          ["ELEMENT", "A substance made of only one kind of atom."],
          ["TECTONIC", "Describes the plates of Earth's crust that move: plate ___."],
          ["SOLAR", "Of the Sun, as in ___ energy or the ___ system."],
          ["GALAXY", "A huge group of stars, like the Milky Way."]] }
      ]
    }
  },
  matematicas: {
    nombre: { es: "Matemáticas", en: "Math" },
    curso: { es: "/es/#bases", en: "/#foundation" },   // Matemáticas no tiene índice propio: los niveles están en la portada
    rosco: {
      es: [
        ["A", "empieza", "Medida de la superficie de una figura; se da en unidades cuadradas.", ["Área"]],
        ["B", "empieza", "En la potencia 2³, el número 2, que se multiplica por sí mismo.", ["Base"]],
        ["C", "empieza", "Resultado de una división.", ["Cociente"]],
        ["D", "empieza", "Número de abajo de una fracción; dice en cuántas partes iguales se divide el entero.", ["Denominador"]],
        ["E", "empieza", "Igualdad con una incógnita que hay que encontrar, como x + 3 = 10.", ["Ecuación"]],
        ["F", "empieza", "Parte de un entero, escrita como a/b.", ["Fracción"]],
        ["G", "empieza", "Unidad para medir ángulos; una vuelta completa tiene 360.", ["Grado", "Grados"]],
        ["H", "empieza", "Lado más largo de un triángulo rectángulo, opuesto al ángulo recto.", ["Hipotenusa"]],
        ["I", "empieza", "Valor desconocido de una ecuación; suele escribirse con una letra.", ["Incógnita"]],
        ["J", "contiene", "Cada una de las dos rectas numéricas del plano cartesiano: el ___ x y el ___ y.", ["Eje"]],
        ["K", "empieza", "Unidad de longitud igual a mil metros.", ["Kilómetro"]],
        ["L", "empieza", "Medida de la distancia de un extremo a otro.", ["Longitud"]],
        ["M", "empieza", "Promedio: la suma de los datos dividida entre cuántos datos hay.", ["Media", "Media aritmética"]],
        ["N", "empieza", "Número de arriba de una fracción.", ["Numerador"]],
        ["Ñ", "contiene", "Lo contrario de grande: de dos números, el menor es el más ___.", ["Pequeño"]],
        ["O", "empieza", "Punto (0, 0), donde se cruzan los dos ejes del plano.", ["Origen"]],
        ["P", "empieza", "Suma de las longitudes de todos los lados de una figura.", ["Perímetro"]],
        ["Q", "empieza", "Otro nombre de la fracción: 3/4 es un número ___.", ["Quebrado"]],
        ["R", "empieza", "Distancia del centro de un círculo a cualquier punto de la circunferencia.", ["Radio"]],
        ["S", "empieza", "Reducir una fracción dividiendo el numerador y el denominador por el mismo número.", ["Simplificar"]],
        ["T", "empieza", "Polígono de tres lados.", ["Triángulo"]],
        ["U", "empieza", "Cantidad que se toma como medida, como el pie, la libra o el metro.", ["Unidad"]],
        ["V", "empieza", "Espacio que ocupa un cuerpo; se mide en unidades cúbicas.", ["Volumen"]],
        ["W", "contiene", "Apellido del matemático y físico inglés que, junto con Leibniz, creó el cálculo; también es la unidad de fuerza.", ["Newton"]],
        ["X", "contiene", "Número pequeño, arriba a la derecha de la base, que dice cuántas veces se multiplica.", ["Exponente"]],
        ["Y", "contiene", "El signo > se lee «es ___ que».", ["Mayor"]],
        ["Z", "contiene", "La ___ cuadrada de 49 es 7.", ["Raíz"]]
      ],
      en: [
        ["A", "starts", "The measure of the surface of a shape, in square units.", ["Area"]],
        ["B", "starts", "In the power 2³, the number 2, which is multiplied by itself.", ["Base"]],
        ["C", "starts", "The distance around a circle.", ["Circumference"]],
        ["D", "starts", "The bottom number of a fraction; it tells into how many equal parts the whole is divided.", ["Denominator"]],
        ["E", "starts", "A statement that two expressions are equal, like x + 3 = 10.", ["Equation"]],
        ["F", "starts", "A part of a whole, written as a/b.", ["Fraction"]],
        ["G", "starts", "The symbol > is read “is ___ than”.", ["Greater"]],
        ["H", "starts", "The longest side of a right triangle, across from the right angle.", ["Hypotenuse"]],
        ["I", "starts", "A whole number, its opposite, or zero, like −4, 0, or 7.", ["Integer"]],
        ["J", "contains", "___ angles share a side and a vertex.", ["Adjacent"]],
        ["K", "starts", "A metric unit of length equal to 1,000 meters.", ["Kilometer"]],
        ["L", "starts", "A straight path that goes on forever in both directions.", ["Line"]],
        ["M", "starts", "The average: the sum of the data divided by how many data there are.", ["Mean"]],
        ["N", "starts", "The top number of a fraction.", ["Numerator"]],
        ["O", "starts", "The point (0, 0), where the two axes cross.", ["Origin"]],
        ["P", "starts", "The sum of the lengths of all the sides of a shape.", ["Perimeter"]],
        ["Q", "starts", "The answer to a division problem.", ["Quotient"]],
        ["R", "starts", "The distance from the center of a circle to any point on the circle.", ["Radius"]],
        ["S", "starts", "The steepness of a line: rise over run.", ["Slope"]],
        ["T", "starts", "A polygon with three sides.", ["Triangle"]],
        ["U", "starts", "A quantity used as a measure, like a foot, a pound, or a meter.", ["Unit"]],
        ["V", "starts", "The space an object takes up, measured in cubic units.", ["Volume"]],
        ["W", "starts", "The shorter side of a rectangle: area = length × ___.", ["Width"]],
        ["X", "contains", "The small raised number that tells how many times the base is multiplied.", ["Exponent"]],
        ["Y", "starts", "The point where a line crosses the y-axis: the ___.", ["Y-intercept", "Y intercept", "Yintercept"]],
        ["Z", "starts", "The number that is neither positive nor negative.", ["Zero"]]
      ]
    },
    sopa: {
      es: [
        { titulo: "Números y operaciones", palabras: [
          ["FRACCION", "Parte de un entero, escrita como a/b."], ["DECIMAL", "Número con punto decimal, como 2.75."],
          ["PORCENTAJE", "Parte de cada cien: 25 % es 25 de cada 100."], ["ENTERO", "Número sin parte decimal, positivo, negativo o cero."],
          ["COCIENTE", "Resultado de una división."], ["PRODUCTO", "Resultado de una multiplicación."],
          ["EXPONENTE", "Dice cuántas veces se multiplica la base."], ["RAIZ", "La ___ cuadrada de 25 es 5."],
          ["RAZON", "Comparación de dos cantidades por división, como 3 a 4."], ["PROPORCION", "Igualdad de dos razones."]] },
        { titulo: "Álgebra, geometría y datos", palabras: [
          ["ECUACION", "Igualdad con una incógnita."], ["VARIABLE", "Letra que representa un número que puede cambiar."],
          ["PENDIENTE", "Inclinación de una recta: cambio vertical entre cambio horizontal."], ["AREA", "Medida de una superficie."],
          ["PERIMETRO", "Suma de los lados de una figura."], ["VOLUMEN", "Espacio que ocupa un cuerpo."],
          ["RADIO", "Distancia del centro del círculo a la circunferencia."], ["MEDIA", "Promedio de los datos."],
          ["MEDIANA", "Dato del centro cuando los datos están ordenados."], ["MODA", "Dato que más se repite."]] }
      ],
      en: [
        { titulo: "Numbers and operations", palabras: [
          ["FRACTION", "A part of a whole, written as a/b."], ["DECIMAL", "A number with a decimal point, like 2.75."],
          ["PERCENT", "Parts per hundred: 25% is 25 out of 100."], ["INTEGER", "A whole number, its opposite, or zero."],
          ["QUOTIENT", "The answer to a division problem."], ["PRODUCT", "The answer to a multiplication problem."],
          ["EXPONENT", "It tells how many times the base is multiplied."], ["ROOT", "The square ___ of 25 is 5."],
          ["RATIO", "A comparison of two quantities by division, like 3 to 4."], ["PROPORTION", "An equation that says two ratios are equal."]] },
        { titulo: "Algebra, geometry, and data", palabras: [
          ["EQUATION", "A statement that two expressions are equal."], ["VARIABLE", "A letter that stands for a number that can change."],
          ["SLOPE", "The steepness of a line: rise over run."], ["AREA", "The measure of a surface."],
          ["PERIMETER", "The sum of the sides of a shape."], ["VOLUME", "The space an object takes up."],
          ["RADIUS", "The distance from the center of a circle to the circle."], ["MEAN", "The average of the data."],
          ["MEDIAN", "The middle value when the data are in order."], ["MODE", "The value that appears most often."]] }
      ]
    }
  },
  sociales: {
    nombre: { es: "Estudios Sociales", en: "Social Studies" },
    curso: { es: "/es/estudios-sociales/", en: "/social-studies/" },
    rosco: {
      es: [
        ["A", "empieza", "Fin legal de la esclavitud en los Estados Unidos, con la Enmienda 13 (1865).", ["Abolición"]],
        ["B", "empieza", "Se dice del Congreso porque tiene dos cámaras: el Senado y la Cámara de Representantes.", ["Bicameral"]],
        ["C", "empieza", "La ley suprema de los Estados Unidos, escrita en 1787.", ["Constitución"]],
        ["D", "empieza", "Gobierno en el que el poder viene del pueblo.", ["Democracia"]],
        ["E", "empieza", "Cambio o adición a la Constitución.", ["Enmienda"]],
        ["F", "empieza", "Reparto del poder entre el gobierno nacional y los gobiernos de los estados.", ["Federalismo"]],
        ["G", "empieza", "Jefes de los departamentos ejecutivos que aconsejan al presidente.", ["Gabinete"]],
        ["H", "empieza", "Paro de los trabajadores para exigir mejores condiciones.", ["Huelga"]],
        ["I", "empieza", "Aumento general y sostenido de los precios.", ["Inflación"]],
        ["J", "empieza", "Poder del gobierno que interpreta las leyes; lo encabeza la Corte Suprema.", ["Judicial", "Poder judicial"]],
        ["K", "empieza", "Recinto fortificado de Moscú, sede del gobierno soviético durante la Guerra Fría y hoy del gobierno de Rusia.", ["Kremlin"]],
        ["L", "empieza", "Poder del gobierno que hace las leyes: el Congreso.", ["Legislativo", "Poder legislativo"]],
        ["M", "empieza", "Empresa que controla sola un mercado, sin competencia.", ["Monopolio"]],
        ["N", "empieza", "Programa de Franklin D. Roosevelt para salir de la Gran Depresión.", ["Nuevo Trato", "New Deal"]],
        ["Ñ", "contiene", "País europeo que colonizó gran parte de América Latina y del suroeste de los Estados Unidos.", ["España"]],
        ["O", "empieza", "Cantidad de un bien que los productores están dispuestos a vender a cada precio.", ["Oferta"]],
        ["P", "empieza", "Introducción de la Constitución, que empieza «Nosotros, el pueblo».", ["Preámbulo"]],
        ["Q", "contiene", "Forma de gobierno encabezada por un rey o una reina.", ["Monarquía"]],
        ["R", "empieza", "Aprobar formalmente un tratado o una enmienda.", ["Ratificar"]],
        ["S", "empieza", "Derecho al voto.", ["Sufragio"]],
        ["T", "empieza", "Acuerdo formal entre países.", ["Tratado"]],
        ["U", "empieza", "Crecimiento de las ciudades cuando la gente deja el campo.", ["Urbanización"]],
        ["V", "empieza", "Rechazo de una ley por parte del presidente.", ["Veto"]],
        ["W", "empieza", "Primer presidente de los Estados Unidos.", ["Washington", "George Washington"]],
        ["X", "contiene", "Venta de bienes o servicios a otro país.", ["Exportación"]],
        ["Y", "contiene", "Norma aprobada por el Congreso y firmada por el presidente.", ["Ley"]],
        ["Z", "contiene", "Proceso por el que un inmigrante se hace ciudadano.", ["Naturalización"]]
      ],
      en: [
        ["A", "starts", "A change or addition to the Constitution.", ["Amendment"]],
        ["B", "starts", "The first ten amendments to the Constitution: the ___.", ["Bill of Rights"]],
        ["C", "starts", "The supreme law of the United States, written in 1787.", ["Constitution"]],
        ["D", "starts", "Government in which power comes from the people.", ["Democracy"]],
        ["E", "starts", "The branch of government that carries out the laws, led by the president.", ["Executive", "Executive branch"]],
        ["F", "starts", "The sharing of power between the national government and the states.", ["Federalism"]],
        ["G", "starts", "The economic crisis that began with the stock market crash of 1929: the ___.", ["Great Depression"]],
        ["H", "starts", "The chamber of Congress where each state's number of seats depends on its population.", ["House", "House of Representatives"]],
        ["I", "starts", "A general rise in prices over time.", ["Inflation"]],
        ["J", "starts", "The branch of government that interprets the laws, led by the Supreme Court.", ["Judicial", "Judicial branch"]],
        ["K", "contains", "The system that lets each branch limit the others: ___ and balances.", ["Checks"]],
        ["L", "starts", "The branch of government that makes the laws: Congress.", ["Legislative", "Legislative branch"]],
        ["M", "starts", "A company that alone controls a market, with no competition.", ["Monopoly"]],
        ["N", "starts", "Franklin D. Roosevelt's programs to end the Great Depression: the ___.", ["New Deal"]],
        ["O", "starts", "The value of the next best choice you give up: ___ cost.", ["Opportunity"]],
        ["P", "starts", "The introduction to the Constitution, which begins “We the People”.", ["Preamble"]],
        ["Q", "contains", "The idea that all people have the same rights.", ["Equality"]],
        ["R", "starts", "To approve a treaty or an amendment formally.", ["Ratify"]],
        ["S", "starts", "The right to vote.", ["Suffrage"]],
        ["T", "starts", "A formal agreement between countries.", ["Treaty"]],
        ["U", "starts", "The growth of cities as people leave farms.", ["Urbanization"]],
        ["V", "starts", "The president's rejection of a bill.", ["Veto"]],
        ["W", "starts", "The first president of the United States.", ["Washington", "George Washington"]],
        ["X", "contains", "Money people and businesses pay to the government.", ["Tax", "Taxes"]],
        ["Y", "contains", "The amount of a good that producers are willing to sell at each price.", ["Supply"]],
        ["Z", "contains", "A legal member of a country.", ["Citizen"]]
      ]
    },
    sopa: {
      es: [
        { titulo: "Civismo y gobierno", palabras: [
          ["CONSTITUCION", "Ley suprema de los Estados Unidos."], ["ENMIENDA", "Cambio o adición a la Constitución."],
          ["CONGRESO", "Poder legislativo: el Senado y la Cámara de Representantes."], ["SENADO", "Cámara del Congreso con dos miembros por estado."],
          ["VETO", "Rechazo de una ley por el presidente."], ["SUFRAGIO", "Derecho al voto."],
          ["FEDERALISMO", "Reparto del poder entre la nación y los estados."], ["DEMOCRACIA", "Gobierno en que el poder viene del pueblo."],
          ["PREAMBULO", "Introducción de la Constitución."], ["CIUDADANO", "Miembro legal de un país, con derechos y deberes."]] },
        { titulo: "Historia y economía", palabras: [
          ["REVOLUCION", "Cambio profundo; la de 1775 a 1783 dio la independencia a las colonias."], ["COLONIA", "Territorio gobernado por otro país."],
          ["ESCLAVITUD", "Sistema en que una persona es propiedad de otra; terminó en 1865."], ["DEPRESION", "Gran caída de la economía, como la de 1929."],
          ["INFLACION", "Aumento general de los precios."], ["OFERTA", "Lo que los productores quieren vender."],
          ["DEMANDA", "Lo que los consumidores quieren y pueden comprar."], ["MONOPOLIO", "Una sola empresa controla el mercado."],
          ["IMPUESTO", "Dinero que se paga al gobierno."], ["TRATADO", "Acuerdo formal entre países."]] }
      ],
      en: [
        { titulo: "Civics and government", palabras: [
          ["CONSTITUTION", "The supreme law of the United States."], ["AMENDMENT", "A change or addition to the Constitution."],
          ["CONGRESS", "The legislative branch: the Senate and the House."], ["SENATE", "The chamber of Congress with two members per state."],
          ["VETO", "The president's rejection of a bill."], ["SUFFRAGE", "The right to vote."],
          ["FEDERALISM", "The sharing of power between the nation and the states."], ["DEMOCRACY", "Government in which power comes from the people."],
          ["PREAMBLE", "The introduction to the Constitution."], ["CITIZEN", "A legal member of a country, with rights and duties."]] },
        { titulo: "History and economics", palabras: [
          ["REVOLUTION", "A deep change; the one from 1775 to 1783 made the colonies independent."], ["COLONY", "A territory ruled by another country."],
          ["SLAVERY", "A system in which a person is owned by another; it ended in 1865."], ["DEPRESSION", "A severe fall of the economy, like the one in 1929."],
          ["INFLATION", "A general rise in prices."], ["SUPPLY", "What producers want to sell."],
          ["DEMAND", "What consumers want and are able to buy."], ["MONOPOLY", "One company controls the market."],
          ["TAX", "Money paid to the government."], ["TREATY", "A formal agreement between countries."]] }
      ]
    }
  },
  lenguaje: {
    nombre: { es: "Artes del Lenguaje", en: "Language Arts" },
    curso: { es: "/es/artes-del-lenguaje/", en: "/rla/" },
    rosco: {
      es: [
        ["A", "empieza", "Razones que el autor da para apoyar su postura.", ["Argumento"]],
        ["B", "empieza", "Relato de la vida de una persona escrito por otra.", ["Biografía"]],
        ["C", "empieza", "Párrafo final que resume y cierra un texto.", ["Conclusión"]],
        ["D", "empieza", "Conversación entre personajes.", ["Diálogo"]],
        ["E", "empieza", "Datos, hechos o citas que apoyan una afirmación.", ["Evidencia"]],
        ["F", "empieza", "Razonamiento que parece válido pero no lo es.", ["Falacia"]],
        ["G", "empieza", "Tipo de obra literaria: narrativo, lírico o dramático.", ["Género"]],
        ["H", "empieza", "Exageración intencional, como «te lo he dicho un millón de veces».", ["Hipérbole"]],
        ["I", "empieza", "Conclusión que el lector saca a partir de las pistas del texto.", ["Inferencia"]],
        ["J", "contiene", "Cada ser que actúa en una historia.", ["Personaje"]],
        ["K", "contiene", "Poema breve de origen japonés, de tres versos de 5, 7 y 5 sílabas.", ["Haiku", "Haikú"]],
        ["L", "empieza", "Relato tradicional que mezcla hechos reales y fantásticos.", ["Leyenda"]],
        ["M", "empieza", "Comparación sin la palabra «como»: «el tiempo es oro».", ["Metáfora"]],
        ["N", "empieza", "Voz que cuenta la historia.", ["Narrador"]],
        ["Ñ", "contiene", "Texto breve que resume y valora una obra, como un libro o una película.", ["Reseña"]],
        ["O", "empieza", "Conjunto de palabras con sentido completo, con sujeto y predicado.", ["Oración"]],
        ["P", "empieza", "Grupo de oraciones sobre una misma idea.", ["Párrafo"]],
        ["Q", "contiene", "Resumen gráfico de las ideas principales de un texto.", ["Esquema"]],
        ["R", "empieza", "Repetición de sonidos al final de los versos.", ["Rima"]],
        ["S", "empieza", "Comparación que usa la palabra «como»: «fuerte como un roble».", ["Símil"]],
        ["T", "empieza", "Mensaje central de una obra.", ["Tema"]],
        ["U", "contiene", "Personas a las que va dirigido un texto.", ["Público"]],
        ["V", "empieza", "Cada línea de un poema.", ["Verso"]],
        ["W", "empieza", "Apellido del poeta estadounidense autor de «Hojas de hierba».", ["Whitman", "Walt Whitman"]],
        ["X", "contiene", "Situación o información que rodea a un texto y ayuda a entenderlo.", ["Contexto"]],
        ["Y", "contiene", "Texto en prosa en el que el autor expone y defiende su opinión.", ["Ensayo"]],
        ["Z", "contiene", "Proceso de pensar con lógica para llegar a una conclusión.", ["Razonamiento"]]
      ],
      en: [
        ["A", "starts", "The reasons a writer gives to support a position.", ["Argument"]],
        ["B", "starts", "The story of a person's life written by someone else.", ["Biography"]],
        ["C", "starts", "A statement the writer wants the reader to accept as true.", ["Claim"]],
        ["D", "starts", "A conversation between characters.", ["Dialogue", "Dialog"]],
        ["E", "starts", "Facts, data, or quotations that support a claim.", ["Evidence"]],
        ["F", "starts", "Reasoning that seems valid but is not.", ["Fallacy"]],
        ["G", "starts", "A type of writing, such as poetry, drama, or fiction.", ["Genre"]],
        ["H", "starts", "Exaggeration on purpose: “I've told you a million times.”", ["Hyperbole"]],
        ["I", "starts", "A conclusion the reader draws from clues in the text.", ["Inference"]],
        ["J", "contains", "A word that describes a noun, like tall or blue.", ["Adjective"]],
        ["K", "contains", "In a poem, the voice that is talking.", ["Speaker"]],
        ["L", "starts", "Meaning exactly what the words say, not figurative.", ["Literal"]],
        ["M", "starts", "A comparison without like or as: “time is money.”", ["Metaphor"]],
        ["N", "starts", "The voice that tells the story.", ["Narrator"]],
        ["O", "starts", "A belief that cannot be proven true or false.", ["Opinion"]],
        ["P", "starts", "A group of sentences about one main idea.", ["Paragraph"]],
        ["Q", "starts", "A person's exact words, set in quotation marks.", ["Quotation", "Quote"]],
        ["R", "starts", "The repetition of sounds at the end of lines of poetry.", ["Rhyme"]],
        ["S", "starts", "A comparison with like or as: “strong as an oak.”", ["Simile"]],
        ["T", "starts", "The central message of a work.", ["Theme"]],
        ["U", "contains", "The people a text is written for.", ["Audience"]],
        ["V", "starts", "A word that shows action or a state of being.", ["Verb"]],
        ["W", "starts", "The specific words an author picks to create meaning and tone.", ["Word choice"]],
        ["X", "contains", "The situation or information around a text that helps you understand it.", ["Context"]],
        ["Y", "contains", "A short piece of writing that explains or argues a point.", ["Essay"]],
        ["Z", "contains", "To restate the main ideas briefly in your own words.", ["Summarize"]]
      ]
    },
    sopa: {
      es: [
        { titulo: "Leer textos", palabras: [
          ["TEMA", "Mensaje central de una obra."], ["NARRADOR", "Voz que cuenta la historia."],
          ["PERSONAJE", "Cada ser que actúa en una historia."], ["METAFORA", "Comparación sin la palabra «como»."],
          ["SIMIL", "Comparación con la palabra «como»."], ["INFERENCIA", "Conclusión a partir de las pistas del texto."],
          ["CONTEXTO", "Lo que rodea a un texto y ayuda a entenderlo."], ["TONO", "Actitud del autor hacia el tema."],
          ["ARGUMENTO", "Razones que apoyan una postura."], ["EVIDENCIA", "Datos o citas que apoyan una afirmación."]] },
        { titulo: "Escribir bien", palabras: [
          ["PARRAFO", "Grupo de oraciones sobre una idea."], ["ORACION", "Palabras con sentido completo."],
          ["SUJETO", "De quién o de qué se habla en la oración."], ["VERBO", "Palabra que expresa una acción o un estado."],
          ["ADJETIVO", "Palabra que describe al sustantivo."], ["COMA", "Signo que marca una pausa breve."],
          ["TILDE", "Acento escrito sobre una vocal."], ["TRANSICION", "Palabra que une ideas: además, sin embargo, por eso."],
          ["TESIS", "Idea principal que defiende un ensayo."], ["CONCLUSION", "Cierre que resume el texto."]] }
      ],
      en: [
        { titulo: "Reading texts", palabras: [
          ["THEME", "The central message of a work."], ["NARRATOR", "The voice that tells the story."],
          ["CHARACTER", "A person or being who acts in a story."], ["METAPHOR", "A comparison without like or as."],
          ["SIMILE", "A comparison with like or as."], ["INFERENCE", "A conclusion based on clues in the text."],
          ["CONTEXT", "What surrounds a text and helps you understand it."], ["TONE", "The author's attitude toward the topic."],
          ["ARGUMENT", "Reasons that support a position."], ["EVIDENCE", "Facts or quotations that support a claim."]] },
        { titulo: "Writing well", palabras: [
          ["PARAGRAPH", "A group of sentences about one idea."], ["SENTENCE", "Words that express a complete thought."],
          ["SUBJECT", "Who or what the sentence is about."], ["VERB", "A word that shows action or a state of being."],
          ["ADJECTIVE", "A word that describes a noun."], ["COMMA", "A mark that shows a short pause."],
          ["APOSTROPHE", "A mark that shows possession or a missing letter: it's."], ["TRANSITION", "A word that links ideas: also, however, therefore."],
          ["THESIS", "The main idea an essay defends."], ["CONCLUSION", "The closing that sums up the text."]] }
      ]
    }
  }
};
