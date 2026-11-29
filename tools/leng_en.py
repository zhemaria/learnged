# -*- coding: utf-8 -*-
"""Reasoning through language arts, English path: lesson framework for LearnGED.

The English path is a new course, written for English (not a translation of the Spanish path).
It uses the same framework as the Spanish path (tools/leng_es.py → tools/ciencia.py), but
  · builds only in English (html lang="en");
  · pages go in rla/level-N/ (lesson-T-N.html, practice-T-N.html);
  · standards come from tools/rla.py with camino="en" (GED® RLA indicators and CCR);
  · pages load /rla/rla.css (level color) and /rla/leng.js (voice in English, recorded sounds
    from /rla/audio/, alphabet, matching, read-aloud button).
  · puente(): an optional box, in Spanish, for Spanish speakers (cognates, false friends,
    sounds and spelling that work differently in English).

Each builder (tools/build_rla1_T_N.py) does:
    import leng_en as LN
    from leng_en import C
    LN.level(1)
    ...
    LN.construye(N, lesson, practice)
Then: python3 tools/build_rla_indices.py && python3 tools/build_planes.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leng_es as _LE          # same option shuffling and page helpers
import ciencia as C
import rla as R

LEVELS = {
    1: ("Getting started with reading and writing", {
        1: "Letters and sounds: consonants, short vowels, and signs",
        2: "Long vowels, silent e, and the most common words",
        3: "Sound teams (sh, ch, th, wh) and endings -s, -ed, -ing",
        4: "The sentence: capital letters, end marks, subject and verb",
        5: "Everyday reading: labels, schedules, notices, and forms",
        6: "Short stories: who, what, where, and in what order",
        7: "Writing sentences and filling out forms",
        8: "Reading fluency and final project"}),
    2: ("Connecting ideas and texts", {
        1: "Longer words: syllables, prefixes, and suffixes",
        2: "Word meaning: context clues, cognates, and false friends",
        3: "Verbs: subject–verb agreement and verb tenses",
        4: "Pronouns and confusing words (their, there, they're)",
        5: "Main idea and details in informational texts",
        6: "Stories: character, setting, problem, and theme",
        7: "The paragraph: topic sentence, details, and transitions",
        8: "Reading at work (graphs, emails, memos) and final project"}),
    3: ("Exploring analysis and argument", {
        1: "Complete sentences: fragments, run-ons, and comma splices",
        2: "Punctuation: commas, apostrophes, and capital letters",
        3: "Academic words: Latin and Greek roots, word choice, and tone",
        4: "Inference and evidence",
        5: "Text structure, author's purpose, and graphics",
        6: "Literature: theme, point of view, and figurative language",
        7: "Arguments: claims, reasons, and evidence",
        8: "Writing to explain and argue; final project"}),
    4: ("Mastering the GED and argumentative writing", {
        1: "Editing like the GED: modifiers, parallel structure, and subordination",
        2: "Clear, formal writing: wordiness, informal usage, and transitions",
        3: "Complex nonfiction: science, social studies, and the workplace",
        4: "America's founding documents and the conversation that followed",
        5: "Literature: stories, novels, and drama; complex inference",
        6: "Two texts, two views: paired passages",
        7: "The extended response: analyzing two arguments",
        8: "Test day: item types, timing, and a full practice test"}),
}

LESSONS = {
    1: {
        "1-1": "The alphabet: letter names, capital and small letters",
        "1-2": "Consonant sounds and short vowels: reading short words",
        "1-3": "Signs around us: reading signs and safety words",
        "2-1": "Long vowels and silent e",
        "2-2": "Vowel teams: ai, ay, ee, ea, oa",
        "2-3": "Sight words: the words you see every day",
        "3-1": "Consonant teams: sh, ch, th, wh, ck, ng",
        "3-2": "Blends: st, bl, tr, and more",
        "3-3": "Word endings: -s, -ed, -ing",
        "4-1": "What is a sentence? Subject and verb",
        "4-2": "Capital letters and end marks",
        "4-3": "Statements, questions, and commands",
        "5-1": "Labels: food and medicine",
        "5-2": "Schedules and calendars",
        "5-3": "Notices and forms",
        "6-1": "Who and what: characters and events",
        "6-2": "Where and when: the setting",
        "6-3": "In what order: sequence words",
        "7-1": "Writing complete sentences",
        "7-2": "Filling out a form",
        "7-3": "Writing a short message: note, text, and email",
        "8-1": "Reading with speed and expression",
        "8-2": "Final project: my story, my goals",
        "8-3": "Level 1 final check",
    },
    2: {
        "1-1": "Syllables: breaking long words into parts",
        "1-2": "Prefixes: un-, re-, pre-, dis-, mis-, and more",
        "1-3": "Suffixes: -ful, -less, -ly, -er, -tion, and more",
        "2-1": "Context clues: figure out new words",
        "2-2": "Cognates: English words you already know from Spanish",
        "2-3": "False friends and words with many meanings",
        "3-1": "Subject–verb agreement",
        "3-2": "The past: regular and irregular verbs",
        "3-3": "Present, past, and future",
        "4-1": "Pronouns: I or me, he or him, they or them",
        "4-2": "Possessives: my, your, their, and 's",
        "4-3": "Confusing words: their, there, they're, and more",
        "5-1": "The main idea of a paragraph",
        "5-2": "Supporting details",
        "5-3": "Text features: headings, bold words, captions, and lists",
        "6-1": "Characters: traits and motives",
        "6-2": "Plot: problem, turning point, and resolution",
        "6-3": "Theme: the message of a story",
        "7-1": "The topic sentence",
        "7-2": "Supporting sentences and the closing sentence",
        "7-3": "Transitions: writing a paragraph that flows",
        "8-1": "Reading at work: emails, memos, and graphs",
        "8-2": "Final project: a paragraph about my community",
        "8-3": "Level 2 final check",
    },
    3: {
        "1-1": "Clauses: independent and dependent",
        "1-2": "Fragments and how to fix them",
        "1-3": "Run-ons and comma splices",
        "2-1": "Commas in series, introductions, and compound sentences",
        "2-2": "Commas with extra information: appositives and nonessential clauses",
        "2-3": "Capital letters, apostrophes, and other punctuation traps",
        "3-1": "Latin and Greek roots",
        "3-2": "Connotation and word choice",
        "3-3": "Tone and formal language",
        "4-1": "Making inferences",
        "4-2": "Citing text evidence",
        "4-3": "Drawing conclusions and making generalizations",
        "5-1": "Patterns of organization",
        "5-2": "Author's purpose and point of view",
        "5-3": "Procedures and graphics: a plant experiment",
        "6-1": "Theme in stories and poems",
        "6-2": "Point of view and the narrator",
        "6-3": "Figurative language and imagery",
        "7-1": "Claims, reasons, and evidence",
        "7-2": "Strong and weak evidence: facts and opinions",
        "7-3": "Faulty reasoning: common fallacies",
        "8-1": "Writing to explain: a multi-paragraph text",
        "8-2": "Final project: a short argument with evidence",
        "8-3": "Level 3 final check",
    },
    4: {
        "1-1": "Misplaced and dangling modifiers",
        "1-2": "Parallel structure",
        "1-3": "Subordination, coordination, and harder agreement",
        "2-1": "Wordiness and awkward sentences",
        "2-2": "Informal and nonstandard usage",
        "2-3": "Transitions and conjunctive adverbs",
        "3-1": "Science texts: claims and data",
        "3-2": "Social studies texts: history and civics",
        "3-3": "Workplace documents: policies, letters, and procedures",
        "4-1": "The Declaration of Independence",
        "4-2": "The Constitution and the Bill of Rights",
        "4-3": "The conversation continues: Seneca Falls, Douglass, and Lincoln",
        "5-1": "Short stories: complex inference",
        "5-2": "Longer fiction: character, setting, and foreshadowing",
        "5-3": "Drama: reading a play",
        "6-1": "Paired passages: same topic, different views",
        "6-2": "Text and data: when numbers support or contradict",
        "6-3": "Two arguments: which is better supported?",
        "7-1": "The extended response: the prompt and the two texts",
        "7-2": "Planning and writing the response",
        "7-3": "Revising and scoring with the rubric",
        "8-1": "GED item types and strategies",
        "8-2": "Pacing yourself on test day",
        "8-3": "Level 4 final check and your next step",
    },
}

LEVEL = 1
COLORS = {1: "#1d4ed8", 2: "#0f766e", 3: "#7e22ce", 4: "#be123c"}


def level(n):
    """Set up the framework for level n of the English path."""
    global LEVEL
    LEVEL = n
    name, topics = LEVELS[n]
    C.L = "en"
    R.L = "en"
    C.MAT.update({"nombre": (f"Language arts · Level {n}", f"Language arts · Level {n}"), "carpeta": (f"rla/level-{n}", f"rla/level-{n}"),
                  "builder": f"build_rla{n}_", "css": ["/science/science.css", "/rla/rla.css"], "icono": "📖"})
    C.TEMAS = {k: ((v, v), f"rla{n}") for k, v in topics.items()}
    C.COLOR = dict(C.COLOR, **{f"rla{k}": c for k, c in COLORS.items()})


def title(n):
    return LESSONS[LEVEL][n]


def standards(cods, base=(), fund=()):
    R.L = "en"
    return R.estandares(cods, base, camino="en", fund=fund)


def listen(text, label="Listen", vel=None):
    v = f' data-vel="{vel}"' if vel else ""
    al = "" if label else f' aria-label="Listen: {text}"'
    return f'<button type="button" class="btn-voz{"" if label else " mini"}" data-hablar="{text}"{v}{al}><span aria-hidden="true">🔊</span>{" " + label if label else ""}</button>'


def recorded(key, label="sound"):
    """Button for a recorded sound (/rla/audio/<key>.mp3|m4a|wav); hidden until the file exists."""
    return f'<button type="button" class="btn-voz mini" data-sonido="{key}" hidden><span aria-hidden="true">🔊</span> {label}</button>'


VOICE_NOTE = '<p class="aviso-voz" hidden>Your browser has no English voice, so the 🔊 buttons will not play. You can do the activities by reading out loud yourself.</p>'


def puente(cuerpo, titulo="Para hispanohablantes"):
    """Optional bridge for Spanish speakers, written in Spanish and folded by default."""
    return (f'<details class="puente" lang="es"><summary><span aria-hidden="true">🌉</span> {titulo} '
            f'<span class="puente-sub">(opcional)</span></summary>{cuerpo}</details>')


def _ver(rel):
    """Short hash of a shared file, added to its link so browsers load the new version after a change."""
    import hashlib
    return hashlib.md5(open(os.path.join(C.ROOT, rel), "rb").read()).hexdigest()[:8]


def construye(n, make_lesson, make_practice, horas="About 3 hours"):
    C.L = "en"
    R.L = "en"
    folder = os.path.join(C.ROOT, C.carpeta())
    os.makedirs(folder, exist_ok=True)
    for name, f in ((C.lec(n), make_lesson), (C.prac(n), make_practice)):
        html = f()
        html = _LE._ajusta(html, horas).replace("About 4 hours with practice and homework · take breaks", horas + " with practice and homework · take breaks")
        html = html.replace('href="/rla/rla.css"', f'href="/rla/rla.css?v={_ver("rla/rla.css")}"').replace('src="/rla/leng.js"', f'src="/rla/leng.js?v={_ver("rla/leng.js")}"')
        path = os.path.join(folder, name)
        open(path, "w", encoding="utf-8").write(html)
        print("ok", os.path.relpath(path, C.ROOT))
