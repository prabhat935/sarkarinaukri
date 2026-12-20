"""
SSC CGL English practice.

The syllabus follows the Notice of Combined Graduate Level Examination, 2026
(ssc.gov.in, uploaded 21.05.2026): para 13.10.4 (Tier-I English
Comprehension) and para 13.11.3.1 (Tier-II English Language and
Comprehension), which lists the question types used below. Pattern figures:
paras 13.8 and 13.9; para 13.9.7 says the English part is set in English only.

Same data shape as cgl_quant.py. Question ids are permanent and must not
clash with other CGL modules.
"""
from .cgl_quant import NOTICE  # noqa: F401
from .cgl_mocks import _q, _err

PATTERN = [
    ('Tier-I', 'English Comprehension', '25 questions, 50 marks',
     'One hour for all four subjects, with a 15-minute timer for each subject',
     '0.50 mark cut for each wrong answer', 'Graduation level'),
    ('Tier-II, Paper-I', 'English Language and Comprehension (Section-II, Part A)', '45 questions, 3 marks each',
     'One hour for Section-II, with a 40-minute timer for English',
     '1 mark cut for each wrong answer', 'Set in English only'),
]

SYLLABUS = [
    ('Grammar', [
        ('Spot the error', 'error-spotting', 'error-spotting-grammar-rules-english-practice', ''),
        ('Fill in the blanks', 'error-spotting', 'error-spotting-grammar-rules-english-practice', ''),
        ('Improvement of sentences', 'error-spotting', 'error-spotting-grammar-rules-english-practice', ''),
    ]),
    ('Vocabulary', [
        ('Synonyms and homonyms', 'vocabulary', None, ''),
        ('Antonyms', 'vocabulary', None, ''),
        ('Spellings and detecting mis-spelt words', 'vocabulary', None, ''),
        ('Idioms and phrases', 'idioms-one-word', 'idioms-one-word-substitution-english-practice', ''),
        ('One-word substitution', 'idioms-one-word', 'idioms-one-word-substitution-english-practice', ''),
    ]),
    ('Sentence conversion', [
        ('Active and passive voice', 'voice-narration', 'active-passive-voice-english-practice', ''),
        ('Direct and indirect narration', 'voice-narration', 'direct-indirect-speech-english-practice', ''),
    ]),
    ('Sentence order', [
        ('Shuffling of sentence parts', None, None, ''),
        ('Shuffling of sentences in a passage', None, None, ''),
    ]),
    ('Reading', [
        ('Cloze passage', None, None, ''),
        ('Comprehension passages', None, None,
         'Tier-II: three or more passages, one from a book or story and two on current affairs'),
    ]),
]

TOPICS = [
    {
        'slug': 'error-spotting',
        'name': 'Spot the Error',
        'name_hi': 'त्रुटि पहचानें',
        'tutorial': 'error-spotting-grammar-rules-english-practice',
        'title': 'SSC CGL Spot the Error: 12 Practice Questions',
        'h1': 'SSC CGL Spot the Error, Fill in the Blanks and Sentence Improvement',
        'meta': 'SSC CGL English grammar practice: the rules behind most error-spotting questions, common traps, '
                'and 12 questions with explanations.',
        'why': 'Error spotting, fill in the blanks and sentence improvement all test the same few grammar rules. '
               'Learn those rules once and you can answer all three types quickly.',
        'must_know': [
            'Each, every, either, neither and "one of the …" take a singular verb: "One of my friends has left."',
            'After "one of the", the noun is plural: "one of the best players".',
            'Advice, information, furniture, luggage and news have no plural. Say "much advice" or "a piece of '
            'advice", and "the news is".',
            'Use "since" with a point in time and "for" with a length of time, usually with the present perfect: '
            '"I have been living here since 2020."',
            'Past time words (yesterday, ago, last year) need the simple past, not the present perfect.',
        ],
        'shortcuts': [
            'Find the real subject first, then check the verb. Ignore phrases like "of the boys" in between.',
            'Look for time words (since, for, yesterday, ago). They decide the tense.',
            'Scan for doubles: "more cleverer", "unless … not", "return back". One of the two words is extra.',
        ],
        'traps': [
            'The noun next to the verb is not always the subject: "The box of apples is heavy."',
            '"Unless" and "lest" already carry "not". "Unless you do not work" is wrong.',
            '"No error" is a real answer. If every part is correct, choose it without fear.',
        ],
        'examples': [
            ('Find the error: The quality of the mangoes / were poor / this year.',
             ['The subject is "quality", not "mangoes".',
              '"Quality" is singular, so the verb must be "was".',
              'The error is in the second part: "was poor".']),
            ('Find the error: He has gone to Mumbai / last week / with his family.',
             ['"Last week" is a finished past time.',
              'The present perfect ("has gone") cannot be used with a finished past time.',
              'Correct: "He went to Mumbai last week." The error is in the first part.']),
        ],
        'questions': [
            _err('es01', ['Neither of the two answers', 'are correct', 'in this case.'], 1,
                 '"Neither" is singular: "Neither of the two answers is correct."'),
            _err('es02', ['He has returned', 'from Delhi', 'yesterday.'], 0,
                 '"Yesterday" is a finished past time, so use the simple past: "He returned from Delhi yesterday."'),
            _err('es03', ['She gave me', 'many useful advices', 'before the exam.'], 1,
                 '"Advice" has no plural: "much useful advice" or "some useful advice".'),
            _err('es04', ['I am living', 'in Pune', 'since 2020.'], 0,
                 'With "since", use the present perfect continuous: "I have been living in Pune since 2020."'),
            _err('es05', ['Hardly had he reached', 'the station', 'when the train left.'], 3,
                 'The sentence is correct: "Hardly … when" is the right pair.'),
            _err('es06', ['One of my friends', 'have gone', 'to Canada.'], 1,
                 'The subject is "one", so the verb is singular: "has gone".'),
            _err('es07', ['The children', 'were very happy', 'to see theirselves on TV.'], 2,
                 '"Theirselves" is not a word. The reflexive pronoun is "themselves".'),
            _err('es08', ['Unless you do not work hard,', 'you will not', 'pass the exam.'], 0,
                 '"Unless" already means "if not": "Unless you work hard, you will not pass the exam."'),
            _q('es09', 'Fill in the blank: Each of the players ____ given a medal.',
               ['was', 'were', 'are', 'have been'],
               '"Each" takes a singular verb, and the sentence is in the past: "was given".'),
            _q('es10', 'Fill in the blank: He insisted ____ paying the bill.', ['on', 'for', 'at', 'to'],
               'The verb "insist" is followed by "on".'),
            _q('es11', 'Fill in the blank: I wish I ____ a bird.', ['were', 'was', 'am', 'will be'],
               'For an unreal wish we use "were" with every subject.'),
            _q('es12', 'Choose the correct replacement for the part in capitals: The boy said that he HAS FINISHED his '
                       'work.', ['had finished', 'have finished', 'finished already', 'No improvement'],
               'After a past reporting verb ("said"), the present perfect moves back to the past perfect.'),
        ],
        'summary_hi': [
            'each, every, either, neither और "one of the" के साथ एकवचन क्रिया लगती है।',
            'advice, information, furniture, news का बहुवचन नहीं होता।',
            'since के साथ समय-बिंदु, for के साथ अवधि; yesterday/ago के साथ simple past।',
            'unless में "not" पहले से शामिल है; "No error" भी सही उत्तर हो सकता है।',
        ],
    },
    {
        'slug': 'vocabulary',
        'name': 'Synonyms, Antonyms and Spellings',
        'name_hi': 'समानार्थी, विलोम और वर्तनी',
        'tutorial': None,
        'title': 'SSC CGL Synonyms, Antonyms, Spellings: 12 Questions',
        'h1': 'SSC CGL Vocabulary Practice: Synonyms, Antonyms, Spellings and Homonyms',
        'meta': 'SSC CGL vocabulary practice: how to learn words faster with roots and pairs, common spelling and '
                'antonym traps, and 12 questions with explanations.',
        'why': 'Vocabulary questions take only seconds when you know the word and cannot be worked out when you do '
               'not. Learning words in pairs and by their roots makes each word you learn count twice.',
        'must_know': [
            'Learn each new word with one synonym and one antonym, and one short sentence of your own.',
            'Roots help with unknown words: bene (good), mal (bad), anti (against), chron (time), philo (love), '
            'phobia (fear).',
            'Prefixes such as un-, in-, im-, dis- and non- often make the antonym, but check that the word exists.',
            'Homonyms and homophones are tested as "choose the right word": principal and principle, stationary '
            'and stationery, compliment and complement, affect and effect.',
            'Many spelling questions turn on double letters: accommodate, committee, embarrass, millennium.',
        ],
        'shortcuts': [
            'In an antonym question, first cross out options that mean the same as the word. Often two do.',
            'If you half-know a word, recall a phrase you have seen it in ("frugal living") and test each option.',
            'For spellings, say the word slowly in syllables and count the double letters.',
        ],
        'traps': [
            'Choosing the synonym in an antonym question, or the other way round. Read the question twice.',
            'A related word is not a synonym: "Doctor" is related to "Hospital" but does not mean the same.',
            'Look-alike words: "eminent" (famous) and "imminent" (about to happen) are both real words.',
        ],
        'examples': [
            ('Choose the antonym of LUCID: Clear, Obscure, Bright, Simple.',
             ['Lucid means clear and easy to understand.',
              '"Clear" and "Simple" are close to its meaning, so they cannot be the opposite.',
              '"Obscure" (hard to understand) is the opposite.']),
            ('Choose the synonym of AMELIORATE.',
             ['The root "melior" means better.',
              'So ameliorate means to make better: improve.']),
        ],
        'questions': [
            _q('ev01', 'Choose the word closest in meaning to METICULOUS.',
               ['Very careful', 'Careless', 'Quick', 'Lazy'],
               'Meticulous means showing great attention to detail.'),
            _q('ev02', 'Choose the word closest in meaning to BENEVOLENT.', ['Kind', 'Cruel', 'Rich', 'Clever'],
               'The root "bene" means good: a benevolent person is kind and helpful.'),
            _q('ev03', 'Choose the word closest in meaning to FRUGAL.', ['Thrifty', 'Wasteful', 'Generous', 'Poor'],
               'Frugal means careful with money. Note that frugal is not the same as poor.'),
            _q('ev04', 'Choose the word closest in meaning to VERBOSE.', ['Wordy', 'Silent', 'Brief', 'Clear'],
               'A verbose speaker uses more words than needed.'),
            _q('ev05', 'Choose the word opposite in meaning to ARTIFICIAL.',
               ['Natural', 'Fake', 'Man-made', 'False'],
               'Fake, man-made and false are close to "artificial"; the opposite is natural.'),
            _q('ev06', 'Choose the word opposite in meaning to OPTIMIST.',
               ['Pessimist', 'Idealist', 'Realist', 'Activist'],
               'An optimist expects the best; a pessimist expects the worst.'),
            _q('ev07', 'Choose the word opposite in meaning to TRANSPARENT.',
               ['Opaque', 'Clear', 'Visible', 'Bright'],
               'Light passes through something transparent; it does not pass through something opaque.'),
            _q('ev08', 'Choose the word opposite in meaning to HOSTILE.', ['Friendly', 'Angry', 'Enemy', 'Rude'],
               'Hostile means unfriendly or aggressive, so the opposite is friendly.'),
            _q('ev09', 'Choose the correctly spelt word.', ['Separate', 'Seperate', 'Separete', 'Saperate'],
               'Remember "there is a rat in sep-a-rate".'),
            _q('ev10', 'Choose the correctly spelt word.', ['Millennium', 'Millenium', 'Milennium', 'Millenniem'],
               'Millennium has a double l and a double n.'),
            _q('ev11', 'Choose the correctly spelt word.', ['Committee', 'Commitee', 'Comittee', 'Committe'],
               'Committee doubles three letters: mm, tt and ee.'),
            _q('ev12', 'Choose the right word: The ____ of the school called a meeting of teachers.',
               ['principal', 'principle', 'principel', 'principale'],
               '"Principal" is the head of a school; a "principle" is a rule or belief.'),
        ],
        'summary_hi': [
            'हर नए शब्द को एक समानार्थी और एक विलोम के साथ याद करें।',
            'मूल शब्द मदद करते हैं: bene = अच्छा, mal = बुरा, chron = समय।',
            'विलोम प्रश्न में पहले वे विकल्प हटाएं जिनका अर्थ शब्द जैसा ही है।',
            'वर्तनी में दोहरे अक्षरों पर ध्यान दें: committee, millennium, embarrass।',
        ],
    },
    {
        'slug': 'idioms-one-word',
        'name': 'Idioms and One-Word Substitution',
        'name_hi': 'मुहावरे और एक शब्द',
        'tutorial': 'idioms-one-word-substitution-english-practice',
        'title': 'SSC CGL Idioms and One Word Substitution Practice',
        'h1': 'SSC CGL Idioms, Phrases and One-Word Substitution: 12 Questions',
        'meta': 'SSC CGL idioms and one-word substitution practice: how to use word roots, look-alike traps, and 12 '
                'questions with explanations.',
        'why': 'Idioms and one-word substitution appear in almost every CGL English section. They are pure memory, '
               'so short daily revision works better than one long sitting.',
        'must_know': [
            'An idiom\'s meaning is figurative. The literal meaning is almost never the answer.',
            'Word endings carry meaning: -cide (killing), -phobia (fear), -cracy (rule by), -logy (study of), '
            '-vorous (eating), -archy (rule).',
            'Beginnings too: omni- (all), mono- (one), poly- (many), il-, in- and im- (not), ex- (out of).',
            'Learn idioms in themes: failure, secrecy, last moment, wasting time, and so on.',
            'Similar-looking words have different meanings: illegible (cannot be read) and ineligible (not '
            'qualified).',
        ],
        'shortcuts': [
            'Split the option words into parts. "In-audible" is "not able to be heard".',
            'In idiom questions, first remove the literal option, then choose among the rest.',
            'Make a small Hindi link for each idiom you learn; it sticks faster.',
        ],
        'traps': [
            'Novice (a beginner) and amateur (not a professional) are different.',
            'Cemetery (where the dead are buried) and mortuary (where bodies are kept before burial or for '
            'identification) are different.',
            'Monologue (a long speech by one person) and soliloquy (talking to oneself, as in a play) are different.',
        ],
        'examples': [
            ('One word for "fear of water".',
             ['Hydro means water and phobia means fear.', 'So the word is hydrophobia.']),
            ('Meaning of "to burn one\'s boats".',
             ['The literal meaning, setting fire to boats, is never the answer.',
              'It means to take a step that makes going back impossible.']),
        ],
        'questions': [
            _q('ei01', 'Choose the meaning of the idiom "to beat about the bush".',
               ['To avoid coming to the main point', 'To search a forest', 'To punish someone',
                'To work in a garden'],
               'It means talking around a subject without saying the main thing.'),
            _q('ei02', 'Choose the meaning of the idiom "to turn a deaf ear".',
               ['To ignore a request or advice', 'To become deaf', 'To listen carefully', 'To speak loudly'],
               'To turn a deaf ear is to refuse to listen.'),
            _q('ei03', 'Choose the meaning of the idiom "a white elephant".',
               ['A costly possession that is of little use', 'A rare animal', 'A royal gift',
                'A very strong person'],
               'It is something that costs a lot to keep but gives little benefit.'),
            _q('ei04', 'Choose the meaning of the idiom "to cry over spilt milk".',
               ['To regret what cannot be undone', 'To waste food', 'To complain about prices',
                'To cry for no reason'],
               '"There is no use crying over spilt milk" means do not regret what is past.'),
            _q('ei05', 'Choose the meaning of the idiom "at the eleventh hour".',
               ['At the last moment', 'Late at night', 'Before noon', 'Very early'],
               'He submitted the form at the eleventh hour: just before the deadline.'),
            _q('ei06', 'Choose the meaning of the idiom "to bite the dust".',
               ['To be defeated', 'To eat poorly', 'To clean the floor', 'To travel far'],
               'It means to fail, be defeated, or (of a person) die.'),
            _q('ei07', 'One word for "an animal that eats both plants and flesh":',
               ['Omnivorous', 'Carnivorous', 'Herbivorous', 'Insectivorous'],
               'Omni means all and -vorous means eating.'),
            _q('ei08', 'One word for "a person who is new to a job or activity":',
               ['Novice', 'Veteran', 'Expert', 'Amateur'],
               'A novice is a beginner. A veteran is very experienced; an amateur is not a professional.'),
            _q('ei09', 'One word for "a speech made without any preparation":',
               ['Extempore', 'Monologue', 'Soliloquy', 'Dialogue'],
               'An extempore speech is given on the spot.'),
            _q('ei10', 'One word for "writing that cannot be read":',
               ['Illegible', 'Ineligible', 'Invisible', 'Inaudible'],
               'Illegible means not readable. Ineligible means not qualified.'),
            _q('ei11', 'One word for "government by the people":',
               ['Democracy', 'Monarchy', 'Autocracy', 'Bureaucracy'],
               'Demos means people and -cracy means rule.'),
            _q('ei12', 'One word for "a place where dead bodies are kept before burial or identification":',
               ['Mortuary', 'Cemetery', 'Asylum', 'Sanatorium'],
               'A mortuary keeps bodies; a cemetery is where they are buried.'),
        ],
        'summary_hi': [
            'मुहावरे का शाब्दिक अर्थ लगभग कभी उत्तर नहीं होता।',
            'शब्दांश याद रखें: -cide हत्या, -phobia डर, -cracy शासन, omni- सब।',
            'illegible (पढ़ा न जा सके) और ineligible (अयोग्य) अलग हैं।',
            'novice नौसिखिया, veteran अनुभवी; cemetery कब्रिस्तान, mortuary शवगृह।',
        ],
    },
    {
        'slug': 'voice-narration',
        'name': 'Active-Passive and Narration',
        'name_hi': 'वाच्य और कथन',
        'tutorial': 'active-passive-voice-english-practice',
        'title': 'SSC CGL Active-Passive and Narration: 12 Questions',
        'h1': 'SSC CGL Active and Passive Voice, Direct and Indirect Speech Practice',
        'meta': 'SSC CGL voice and narration practice: the tense tables, time-word changes, common traps, and 12 '
                'questions with explanations.',
        'why': 'Voice and narration questions follow fixed tables. Once you know the tables, you can find the right '
               'option by checking one helping verb or one time word.',
        'must_know': [
            'Passive helping verbs by tense: is/am/are + V3, is being + V3, has been + V3, was + V3, was being + '
            'V3, had been + V3, will be + V3.',
            'An order becomes passive with "let": "Open the door" becomes "Let the door be opened".',
            'In indirect speech after a past reporting verb, move tenses back: is → was, was → had been, '
            'will → would, can → could.',
            'Time and place words change: now → then, today → that day, tomorrow → the next day, yesterday → the '
            'day before, here → there.',
            'Universal truths keep their tense: "The earth goes round the sun" stays the same.',
        ],
        'shortcuts': [
            'For a passive answer, check the helping verb first. It usually removes two options at once.',
            'For narration, check in order: reporting verb (said, asked, requested), pronoun, tense, time word.',
            'Reported questions use if or whether (yes/no questions) and normal statement order, with no question '
            'mark.',
        ],
        'traps': [
            'Dropping "being" in continuous tenses: "is being written", not "is written".',
            'Keeping question order in a reported question: "where I lived", not "where did I live".',
            'Back-shifting a universal truth, or keeping "today" and "tomorrow" unchanged after "said".',
        ],
        'examples': [
            ('Change to passive: The cook was preparing lunch.',
             ['"Was preparing" is past continuous, so the passive uses was/were being + V3.',
              'Answer: Lunch was being prepared by the cook.']),
            ('Change to indirect speech: She said, "I can swim."',
             ['The reporting verb is past, so "can" becomes "could".',
              '"I" refers to her, so it becomes "she".',
              'Answer: She said that she could swim.']),
        ],
        'questions': [
            _q('en01', 'Choose the passive form of: She writes a letter.',
               ['A letter is written by her.', 'A letter was written by her.', 'A letter is being written by her.',
                'A letter has been written by her.'],
               'Simple present active (writes) becomes "is written".'),
            _q('en02', 'Choose the passive form of: They have completed the project.',
               ['The project has been completed by them.', 'The project had been completed by them.',
                'The project was completed by them.', 'The project has completed by them.'],
               'Present perfect (have completed) becomes "has been completed".'),
            _q('en03', 'Choose the passive form of: Open the window.',
               ['Let the window be opened.', 'The window is opened.', 'The window should open.',
                'Let the window open.'],
               'An order becomes passive with "Let + object + be + V3".'),
            _q('en04', 'Choose the passive form of: He will help you.',
               ['You will be helped by him.', 'You would be helped by him.', 'You will be help by him.',
                'You are helped by him.'],
               'Simple future (will help) becomes "will be helped".'),
            _q('en05', 'Choose the active form of: The song was being sung by Riya.',
               ['Riya was singing the song.', 'Riya sang the song.', 'Riya has sung the song.',
                'Riya is singing the song.'],
               '"Was being sung" is past continuous passive, so the active is "was singing".'),
            _q('en06', 'Choose the passive form of: Who has broken the glass?',
               ['By whom has the glass been broken?', 'By whom the glass has been broken?',
                'Who has been broken the glass?', 'By whom was the glass broken?'],
               '"Who" becomes "By whom", and the present perfect becomes "has … been broken", in question order.'),
            _q('en07', 'Choose the indirect form of: He said to me, "I am going to Delhi today."',
               ['He told me that he was going to Delhi that day.', 'He told me that I was going to Delhi that day.',
                'He said me that he was going to Delhi today.', 'He told me that he is going to Delhi today.'],
               '"Said to me" becomes "told me", "am going" becomes "was going", and "today" becomes "that day".'),
            _q('en08', 'Choose the indirect form of: The teacher said, "The earth goes round the sun."',
               ['The teacher said that the earth goes round the sun.',
                'The teacher said that the earth went round the sun.',
                'The teacher said that the earth had gone round the sun.',
                'The teacher said that the earth is going round the sun.'],
               'A universal truth keeps its present tense in indirect speech.'),
            _q('en09', 'Choose the indirect form of: She said to him, "Please help me."',
               ['She requested him to help her.', 'She told him please help her.', 'She requested him to help me.',
                'She ordered him to help her.'],
               'A polite request is reported with "requested" + to-infinitive, and "me" becomes "her".'),
            _q('en10', 'Choose the indirect form of: He said to me, "Have you finished your work?"',
               ['He asked me if I had finished my work.', 'He asked me if I have finished my work.',
                'He asked me had I finished my work.', 'He told me if I had finished my work.'],
               'A yes/no question uses "asked … if", statement order, and the present perfect moves to past perfect.'),
            _q('en11', 'Choose the indirect form of: Ravi said, "What a beautiful view!"',
               ['Ravi exclaimed that it was a very beautiful view.', 'Ravi said that what a beautiful view it is.',
                'Ravi exclaimed what a beautiful view.', 'Ravi asked that it was a beautiful view.'],
               'An exclamation is reported with "exclaimed that" and turned into a plain statement.'),
            _q('en12', 'Choose the direct form of: He told me that he had seen the film the day before.',
               ['He said to me, "I saw the film yesterday."', 'He said to me, "I had seen the film the day before."',
                'He said to me, "He saw the film yesterday."', 'He said to me, "I see the film yesterday."'],
               'Going back to direct speech: "he" becomes "I", past perfect becomes simple past, and "the day before" '
               'becomes "yesterday".'),
        ],
        'summary_hi': [
            'Passive में काल के अनुसार सहायक क्रिया: is + V3, is being + V3, has been + V3, will be + V3।',
            'आदेश का passive: Let + object + be + V3।',
            'Indirect में काल पीछे जाता है: is → was, will → would; today → that day, tomorrow → the next day।',
            'सार्वभौमिक सत्य का काल नहीं बदलता; प्रश्न में if/whether और सामान्य वाक्य क्रम।',
        ],
    },
]

TOPICS_BY_SLUG = {t['slug']: t for t in TOPICS}
