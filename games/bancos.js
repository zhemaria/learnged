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
  }
};
