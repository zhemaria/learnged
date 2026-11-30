/* LearnGED · Reading and writing placement test (English path) · question bank
   Written for the four levels of the English reading and writing course (CCR levels A–B, C, D, E).
   Same design as the Spanish test from GEDparaHispanos: one block per level, 6 questions about a text
   and 4 language questions. In every question the FIRST option is the right one; the engine shuffles them.
   José M. Fernández · CC BY-NC-SA 4.0 */
var TEXTOS = {
  1: [
    { titulo: "Notice at the laundromat",
      html: '<div class="aviso-texto"><p><strong>SUDS LAUNDROMAT</strong></p><p><strong>New hours starting May 1</strong></p>' +
            '<p>Monday to Friday: 7 a.m. to 10 p.m.</p><p>Saturday and Sunday: 8 a.m. to 8 p.m.</p>' +
            '<p>Washers take quarters or a card. Do not leave clothes in the dryers after the cycle ends.</p><p>Questions? Call 773-555-0148.</p></div>',
      preguntas: [
        { p: "What is this notice about?", o: ["New hours at the laundromat", "A sale on soap", "A new dryer", "A job opening"] },
        { p: "When do the new hours start?", o: ["May 1", "Monday", "March 1", "Saturday"] },
        { p: "What time does the laundromat close on Saturday?", o: ["8 p.m.", "10 p.m.", "7 a.m.", "8 a.m."] },
        { p: "How can you pay for a washer?", o: ["With quarters or a card", "Only with a card", "Only with dollar bills", "The notice does not say"] },
        { p: "What should you NOT do?", o: ["Leave clothes in the dryers after the cycle", "Call with questions", "Come on Sunday", "Use quarters"] },
        { p: "Why would someone call 773-555-0148?", o: ["To ask a question", "To buy a washer", "To get a job", "To pay a bill"] }
      ] },
    { titulo: "Ana’s first job",
      html: '<p>Ana got a job at a bakery in June. On her first day, she was nervous. She did not know how to use the big oven.</p>' +
            '<p>Her boss, Mr. Lee, showed her what to do. He was patient and kind. By noon, Ana could bake bread on her own.</p>' +
            '<p>Now Ana works five days a week. She gets up at 5 a.m., but she does not mind. She likes the smell of fresh bread.</p>',
      preguntas: [
        { p: "Where does Ana work?", o: ["At a bakery", "At a school", "At a store", "At a bank"] },
        { p: "How did Ana feel on her first day?", o: ["Nervous", "Angry", "Sleepy", "Bored"] },
        { p: "Who helped Ana?", o: ["Mr. Lee", "Her friend", "Her mother", "Another worker"] },
        { p: "What happened first?", o: ["Ana got the job.", "Ana baked bread on her own.", "Mr. Lee showed her the oven.", "Ana started to work five days a week."] },
        { p: "What does “patient” mean in the text?", o: ["Calm and willing to wait", "Very fast", "Sick in a hospital", "Strict and angry"] },
        { p: "What is the main idea?", o: ["Ana learned her new job and likes it.", "Bread smells good.", "Ovens are big and hot.", "Mr. Lee owns a store."] }
      ] }
  ],
  2: [
    { titulo: "Save money on groceries",
      html: '<p>Food prices keep going up, but a few simple habits can lower your grocery bill. First, make a list before you go to the store, and stick to it. Shoppers who buy without a plan often spend more than they expected.</p>' +
            '<p>Second, compare the unit price, not just the price on the tag. The unit price tells you how much you pay for each ounce or each pound. A big box is not always the better deal.</p>' +
            '<p>Finally, buy fruits and vegetables that are in season. They are usually cheaper and fresher. With these habits, many families save twenty or thirty dollars a week.</p>',
      preguntas: [
        { p: "What is the main idea of the text?", o: ["Simple habits can lower your grocery bill.", "Food prices go up every year.", "Big boxes are always the best deal.", "Families should eat more vegetables."] },
        { p: "Why should you make a list?", o: ["Shoppers without a plan often spend more.", "Stores ask you to bring one.", "It helps you find the bakery.", "Lists show the unit price."] },
        { p: "What does the unit price tell you?", o: ["How much you pay for each ounce or pound", "The price of the whole cart", "How many items are in the box", "Which food is in season"] },
        { p: "How is the text organized?", o: ["A list of tips in order: first, second, finally", "A story told in the past", "A problem with no solution", "A comparison of two stores"] },
        { p: "Which word in the text means “a good price for what you get”?", o: ["deal", "bill", "habit", "season"] },
        { p: "According to the text, why buy food that is in season?", o: ["It is usually cheaper and fresher.", "It lasts for many months.", "It has a lower unit price than meat.", "Stores give a free bag."] }
      ] },
    { titulo: "A park for everyone",
      html: '<p>For years, the empty lot on Pine Street was full of trash. Neighbors complained, but nothing changed. Then, in 2023, a group of parents decided to act.</p>' +
            '<p>They wrote letters to the city council and collected 600 signatures. They also held a cleanup day; more than 80 people came. The council agreed to pay for benches, trees, and a small playground.</p>' +
            '<p>Today the lot is a park where children play and older neighbors read in the shade. “We learned that our voices matter,” said Rosa Díaz, one of the parents.</p>',
      preguntas: [
        { p: "What problem did the neighbors have?", o: ["The empty lot was full of trash.", "The park was too small.", "The city council closed the park.", "There were no parents on the street."] },
        { p: "What did the parents do first?", o: ["They decided to act.", "They built a playground.", "They planted trees.", "They read in the shade."] },
        { p: "Which detail shows that many people supported the plan?", o: ["They collected 600 signatures.", "The lot is on Pine Street.", "Children play in the park.", "Rosa Díaz is a parent."] },
        { p: "What was the result of the parents’ work?", o: ["The council paid for benches, trees, and a playground.", "The neighbors moved away.", "The lot was sold to a store.", "The trash came back."] },
        { p: "What does Rosa mean by “our voices matter”?", o: ["People can change things when they speak up.", "Everyone should sing in the park.", "Neighbors should talk less.", "The council listens only to children."] },
        { p: "Which is the best title for the text?", o: ["Neighbors Turn a Trash Lot into a Park", "How to Write a Letter", "The History of Pine Street", "Why Children Like Playgrounds"] }
      ] }
  ],
  3: [
    { titulo: "Should cities ban cars downtown?",
      html: '<p>Several cities have closed downtown streets to cars. Supporters say the results are clear. In one European city, air pollution downtown fell by about a quarter in the first two years, and stores reported more customers walking by.</p>' +
            '<p>Critics are not convinced. Delivery companies say their costs rose because trucks must take longer routes. People with disabilities point out that buses do not always stop close enough to where they need to go. Some store owners also worry that shoppers from the suburbs will stop coming.</p>' +
            '<p>Most experts agree on one thing: a ban works best when a city first improves buses and trains. Without good public transit, closing streets simply moves the traffic somewhere else.</p>',
      preguntas: [
        { p: "What is the author’s main purpose?", o: ["To present both sides of a debate", "To convince readers to sell their cars", "To tell a personal story", "To explain how buses work"] },
        { p: "Which evidence supports banning cars?", o: ["Air pollution downtown fell by about a quarter.", "Delivery costs rose.", "Some buses stop far away.", "Suburban shoppers may stop coming."] },
        { p: "Why do some people with disabilities object to the ban?", o: ["Buses do not always stop close enough to where they need to go.", "They want to drive trucks downtown.", "They do not like walking in parks.", "Stores downtown are too expensive."] },
        { p: "What can you infer about a ban in a city with poor public transit?", o: ["Traffic would likely move to other streets.", "Pollution would disappear everywhere.", "Stores would close at once.", "Experts would all support it."] },
        { p: "In paragraph 2, “convinced” means:", o: ["persuaded that something is true", "confused by the facts", "tired of waiting", "paid to agree"] },
        { p: "Which sentence states the conclusion most experts share?", o: ["A ban works best when a city first improves buses and trains.", "Several cities have closed downtown streets.", "Delivery companies say their costs rose.", "Stores reported more customers walking by."] }
      ] },
    { titulo: "The night shift",
      html: '<p>Marcus clocked in at 11 p.m., the hospital hallway already quiet. He checked the list his supervisor had left on the desk: two rooms to clean before midnight, the supply closet after that.</p>' +
            '<p>In room 214, an elderly woman was awake, staring at the window. Marcus hesitated. Cleaning crews were told not to bother patients. But her water cup was empty, and she kept glancing at it.</p>' +
            '<p>He filled the cup and set it within her reach. “Thank you,” she whispered. “Everyone is always in such a hurry.” Marcus finished the room slowly, and for the rest of the night the list on the desk seemed a little less important.</p>',
      preguntas: [
        { p: "Where does the story take place?", o: ["In a hospital at night", "In a school during the day", "At a store in the morning", "At Marcus’s home"] },
        { p: "Why did Marcus hesitate in room 214?", o: ["Cleaning crews were told not to bother patients.", "The room was already clean.", "He was afraid of the woman.", "His shift had ended."] },
        { p: "Which detail suggests the woman needed water?", o: ["She kept glancing at her empty cup.", "She was staring at the window.", "She was elderly.", "The hallway was quiet."] },
        { p: "What does the woman’s comment suggest about her stay?", o: ["She feels that people rarely take time for her.", "She wants to go home right away.", "She is angry at Marcus.", "She does not like the hospital food."] },
        { p: "How does Marcus change by the end?", o: ["He values the small kindness more than his list.", "He decides to quit his job.", "He forgets to clean the supply closet.", "He becomes a nurse."] },
        { p: "Which is the best theme for the story?", o: ["Small acts of kindness can matter a great deal.", "Rules must always be followed.", "Night shifts are dangerous.", "Hospitals need more cleaners."] }
      ] }
  ],
  4: [
    { titulo: "Two views on the four-day workweek",
      html: '<p><strong>Text A.</strong> A four-day workweek is good for workers and for business. In a trial with dozens of companies, most chose to keep the shorter week after six months. Employees reported less stress and fewer sick days, and company revenue stayed about the same. When people have time to rest, they return to work focused and loyal.</p>' +
            '<p><strong>Text B.</strong> The four-day week sounds attractive, but it does not fit every job. A hospital cannot close on Fridays, and a restaurant earns most of its money on weekends. Many of the companies in the famous trials were office businesses that volunteered because they already expected success. Before we celebrate, we need results from factories, clinics, and stores, where the work cannot simply be squeezed into fewer days.</p>',
      preguntas: [
        { p: "What is the central claim of Text A?", o: ["A four-day week benefits workers and businesses.", "Hospitals should close on Fridays.", "Workers should get more sick days.", "Revenue always increases with fewer hours."] },
        { p: "How does Text B respond to the trial results?", o: ["It questions whether the companies in the trials represent all jobs.", "It agrees that the results apply to every business.", "It says the trials never took place.", "It argues that stress is not a real problem."] },
        { p: "Which evidence in Text A is the strongest support for its claim?", o: ["Most companies chose to keep the shorter week, and revenue stayed about the same.", "When people rest, they are loyal.", "Employees prefer long weekends.", "Dozens of companies exist."] },
        { p: "Which word best describes the tone of Text B?", o: ["cautious", "angry", "joyful", "indifferent"] },
        { p: "What assumption does Text A make that Text B challenges?", o: ["That results from some companies apply to all workplaces", "That workers like to rest", "That revenue matters to companies", "That stress causes sick days"] },
        { p: "Which position is better supported, and why?", o: ["Text B, because it identifies a real limit in the evidence Text A relies on.", "Text A, because it uses more exciting language.", "Text B, because it is longer.", "Text A, because it does not mention any jobs."] }
      ] },
    { titulo: "Public libraries in a digital age",
      html: '<p>Some people predicted that the internet would make public libraries unnecessary. The opposite has happened. In many cities, library visits fell during the early 2000s but then rose again as libraries changed what they offer.</p>' +
            '<p>Today a library card can unlock free computer classes, job-search help, tax assistance, and quiet space for students who lack it at home. For the millions of Americans without reliable internet, the library is often the only free place to apply for a job online.</p>' +
            '<p>These services cost money, however. When budgets shrink, cities often cut library hours first, because the effects are less visible than closing a fire station. The people who lose the most are those with the fewest alternatives.</p>',
      preguntas: [
        { p: "What is the author’s main argument?", o: ["Libraries remain essential, especially for people with few alternatives.", "The internet has replaced libraries.", "Cities should close fire stations.", "Library visits fall every year."] },
        { p: "How does the first paragraph introduce the topic?", o: ["It states a prediction and then says the opposite happened.", "It tells the history of one library.", "It lists the cost of each service.", "It quotes a famous librarian."] },
        { p: "Which detail best supports the claim that libraries serve people without internet?", o: ["The library is often the only free place to apply for a job online.", "Library visits fell in the early 2000s.", "Budgets shrink in some years.", "Fire stations are visible."] },
        { p: "Why, according to the author, are library hours cut first?", o: ["The effects are less visible than other cuts.", "Libraries are the most expensive service.", "Few people use libraries at all.", "Libraries ask to close early."] },
        { p: "In paragraph 2, “unlock” is used to mean:", o: ["give access to", "repair", "close", "pay for"] },
        { p: "Which statement is an opinion, not a fact?", o: ["The people who lose the most are those with the fewest alternatives.", "Library visits fell during the early 2000s.", "Libraries offer computer classes.", "Some people predicted the internet would replace libraries."] }
      ] }
  ]
};

var LENGUAJE = {
  1: [
    { p: "Which word comes first in ABC order?", o: ["apple", "bread", "milk", "water"] },
    { p: "Which sentence is written correctly?", o: ["My name is Luis.", "my name is luis.", "My name is luis", "my Name is Luis."] },
    { p: "Which is a question written correctly?", o: ["Where is the bus stop?", "Where is the bus stop.", "where is the bus stop?", "Where is the bus stop"] },
    { p: "Complete the sentence: “She ___ my sister.”", o: ["is", "are", "am", "be"] },
    { p: "Complete the sentence: “Yesterday I ___ to the store.”", o: ["went", "go", "goes", "going"] },
    { p: "Which word names a thing (a noun)?", o: ["window", "quickly", "run", "blue"] },
    { p: "Which word rhymes with “cat”?", o: ["hat", "car", "cut", "cap"] }
  ],
  2: [
    { p: "Which sentence uses the correct verb?", o: ["My brother and I work on Saturdays.", "My brother and I works on Saturdays.", "My brother and I is working on Saturdays.", "My brother and I has work on Saturdays."] },
    { p: "Which word is spelled correctly?", o: ["because", "becuase", "becose", "beacause"] },
    { p: "Choose the correct word: “They left ___ coats in the car.”", o: ["their", "there", "they’re", "thier"] },
    { p: "Which is a complete sentence?", o: ["The clinic opens at nine.", "Because the clinic opens at nine.", "Opens at nine.", "The clinic at nine."] },
    { p: "The prefix “re-” in “rewrite” means:", o: ["again", "not", "before", "under"] },
    { c: "The manager was furious when the order arrived late for the third time.", p: "What does “furious” mean?", o: ["very angry", "very happy", "a little tired", "surprised and pleased"] },
    { p: "Which sentence uses commas correctly?", o: ["We bought rice, beans, and chicken.", "We bought, rice beans and chicken.", "We bought rice beans, and, chicken.", "We, bought rice, beans and chicken."] },
    { p: "Which word best joins the ideas? “I wanted to go, ___ I had to work.”", o: ["but", "because", "so", "or"] }
  ],
  3: [
    { p: "Which sentence avoids a run-on?", o: ["The rain stopped; we went outside.", "The rain stopped we went outside.", "The rain stopped, we went outside.", "The rain stopped and, we went outside."] },
    { p: "Choose the correct word: “The company changed ___ policy last year.”", o: ["its", "it’s", "its’", "it"] },
    { c: "The new policy had a detrimental effect on small businesses, many of which closed within a year.", p: "What does “detrimental” mean?", o: ["harmful", "helpful", "unclear", "temporary"] },
    { p: "Which transition shows a contrast?", o: ["however", "for example", "in addition", "as a result"] },
    { p: "Which sentence has a misplaced modifier?", o: ["Covered in mud, my mother washed the dog.", "My mother washed the dog, which was covered in mud.", "The dog was covered in mud, so my mother washed it.", "My mother washed the muddy dog."] },
    { p: "Which sentence is written in a formal register?", o: ["I am writing to request information about the program.", "Hey, what’s up with that program?", "Gimme the info on the program.", "So, like, I want to know stuff."] },
    { p: "Which is the best evidence for the claim “Exercise improves mood”?", o: ["A study found that people who walked daily reported less anxiety.", "My neighbor likes to run.", "Gyms are open late.", "Exercise clothes are expensive."] },
    { p: "Which choice uses the apostrophe correctly?", o: ["The workers’ union met on Friday.", "The worker’s union’s met on Friday.", "The workers union’s met on Friday.", "The workers’s union met on Friday."] }
  ],
  4: [
    { p: "Which sentence has correct parallel structure?", o: ["The course teaches students to read closely, write clearly, and think critically.", "The course teaches students to read closely, writing clearly, and critical thinking.", "The course teaches reading closely, to write clearly, and thinking critically.", "The course teaches students reading, to write, and they think critically."] },
    { p: "Which sentence uses the semicolon and transition correctly?", o: ["The data were incomplete; therefore, the report was delayed.", "The data were incomplete, therefore; the report was delayed.", "The data were incomplete; therefore the report, was delayed.", "The data were incomplete therefore, the report was delayed."] },
    { c: "“If we allow one food truck downtown, soon there will be hundreds, and no one will eat in restaurants again.”", p: "What weakness does this argument show?", o: ["It predicts an extreme chain of events without evidence.", "It cites too many experts.", "It uses statistics from a reliable study.", "It presents both sides fairly."] },
    { c: "“Ninety percent of dentists recommend Brite toothpaste.”", p: "What persuasive technique does this ad use?", o: ["An appeal to the authority of experts", "An appeal to fear", "An attack on the competition", "A personal story"] },
    { p: "Which choice correctly combines the sentences? “The bridge was closed. Drivers took a longer route.”", o: ["Because the bridge was closed, drivers took a longer route.", "The bridge was closed, drivers took a longer route.", "The bridge was closed drivers took a longer route.", "Although the bridge was closed, drivers took a longer route."] },
    { c: "The senator’s speech was so verbose that, after half an hour, the audience began to yawn.", p: "Based on the context, “verbose” means:", o: ["using more words than needed", "short and clear", "very exciting", "spoken very softly"] },
    { p: "Which sentence has correct subject-verb agreement?", o: ["Neither the manager nor the workers were told about the change.", "Neither the manager nor the workers was told about the change.", "Neither the manager nor the workers has been told about the change.", "Neither the manager or the workers were told about the change."] },
    { p: "Which sentence would best conclude an essay arguing for longer library hours?", o: ["Keeping libraries open longer is a small investment that returns a great deal to the whole community.", "Libraries have many books.", "My cousin works at a library.", "Some people prefer to read at home."] }
  ]
};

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
