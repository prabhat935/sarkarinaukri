"""
SSC CGL General Intelligence and Reasoning practice.

The syllabus list follows the Notice of Combined Graduate Level Examination,
2026 (ssc.gov.in, uploaded 21.05.2026): para 13.10.1 (Tier-I General
Intelligence & Reasoning) and para 13.11.2.1 (Tier-II Reasoning and General
Intelligence). The grouping into headings is ours; the topic names are the
notice's. Exam pattern figures come from paras 13.8, 13.9 and 13.10.5.

Same data shape as cgl_quant.py. Question ids are permanent (browsers store
progress against them) and must not clash with ids in cgl_quant.py.
"""
from .cgl_quant import NOTICE  # noqa: F401  (same notice for both subjects)

PATTERN = [
    ('Tier-I', 'General Intelligence and Reasoning', '25 questions, 50 marks',
     'One hour for all four subjects, with a 15-minute timer for each subject',
     '0.50 mark cut for each wrong answer', 'Graduation level, in Hindi and English'),
    ('Tier-II, Paper-I', 'Reasoning and General Intelligence (Section-I, Part B)', '30 questions, 3 marks each',
     'One hour for Section-I, with a 30-minute timer each for maths and reasoning',
     '1 mark cut for each wrong answer', 'In Hindi and English'),
]

# (label, topic page slug or None, tutorial article slug or None, note)
SYLLABUS = [
    ('Analogy and classification', [
        ('Semantic analogy', 'analogy-classification', 'analogy-classification-reasoning-practice', ''),
        ('Symbolic and number analogy', 'analogy-classification', 'analogy-classification-reasoning-practice', ''),
        ('Semantic classification', 'analogy-classification', 'analogy-classification-reasoning-practice', ''),
        ('Symbolic and number classification', 'analogy-classification',
         'analogy-classification-reasoning-practice', ''),
        ('Figural analogy and figural classification', None, None, ''),
    ]),
    ('Series', [
        ('Number series', 'series', 'number-series-reasoning-practice', ''),
        ('Semantic series', 'series', 'number-series-reasoning-practice', ''),
        ('Figural series and non-verbal series', None, None, ''),
    ]),
    ('Coding and operations', [
        ('Coding and decoding', 'coding-decoding', 'coding-decoding-reasoning-practice', ''),
        ('Small and capital letters and numbers: coding, decoding and classification', 'coding-decoding',
         'coding-decoding-reasoning-practice', ''),
        ('Numerical operations and symbolic operations', 'coding-decoding', None, ''),
        ('Word building', None, None, ''),
    ]),
    ('Logic and inference', [
        ('Syllogistic reasoning and statement-conclusion', 'syllogism', 'syllogism-reasoning-practice', ''),
        ('Drawing inferences', 'syllogism', 'syllogism-reasoning-practice', ''),
        ('Venn diagrams', 'venn-diagrams', None, ''),
        ('Critical thinking, judgment and decision making', None, None, ''),
    ]),
    ('Problem solving and relationships', [
        ('Relationship concepts (such as family relations)', 'blood-relations', 'blood-relations-reasoning-practice', ''),
        ('Arithmetical reasoning, problem solving and trends', None, None, ''),
        ('Seating and ordering puzzles', 'seating-ranking', 'seating-arrangement-puzzles-reasoning-practice', ''),
    ]),
    ('Visual and spatial', [
        ('Space orientation and space visualisation', 'direction-sense', 'direction-sense-reasoning-practice', ''),
        ('Punched hole, pattern folding and unfolding', None, None, ''),
        ('Figural pattern folding and completion', None, None, ''),
        ('Embedded figures', None, None, ''),
        ('Visual memory, discrimination and observation', None, None, ''),
    ]),
    ('Clerical checks', [
        ('Indexing, address matching, and date and city matching', None, None, ''),
        ('Classification of centre codes and roll numbers', None, None, ''),
    ]),
    ('Emotional and social intelligence', [
        ('Emotional intelligence and social intelligence', None, None, ''),
    ]),
]

SYLLOGISM_OPTIONS = ['Only conclusion I follows', 'Only conclusion II follows', 'Both I and II follow',
                     'Neither I nor II follows']


def _syl(qid, statements, c1, c2, ans, why):
    return {'id': qid,
            'q': 'Statements: ' + statements + '\nConclusions:\nI. ' + c1 + '\nII. ' + c2,
            'options': SYLLOGISM_OPTIONS, 'ans': ans, 'why': why}


TOPICS = [
    {
        'slug': 'analogy-classification',
        'name': 'Analogy and Classification',
        'name_hi': 'सादृश्यता और वर्गीकरण',
        'tutorial': 'analogy-classification-reasoning-practice',
        'title': 'SSC CGL Analogy and Odd One Out: 12 Questions',
        'h1': 'SSC CGL Analogy and Classification Practice: Word, Number and Letter Questions',
        'meta': 'SSC CGL analogy and classification practice: word, number and letter analogies, odd one out, the '
                'traps to avoid and 12 questions with explanations.',
        'why': 'Semantic, number and symbolic analogy and classification are all named in the SSC CGL reasoning '
               'syllabus. They are usually the quickest marks in the section, if you find the exact relationship '
               'instead of a loose one.',
        'must_know': [
            'In an analogy A : B :: C : ?, first say the A–B link as a sentence ("a doctor works in a '
            'hospital"), then apply the same sentence to C.',
            'Number links to test first: square, cube, square ± 1, cube ± 1, × or ÷ by a fixed number, and the '
            'sum or product of digits.',
            'Letter links: count each letter\'s position in the alphabet (A = 1 … Z = 26) and look at the gaps '
            'between letters.',
            'Odd one out: find the rule that three options share. The answer is the one that breaks it, not '
            'the one that merely looks different.',
            'Both words of the answer pair must keep the same order and type as the question pair.',
        ],
        'shortcuts': [
            'Learn squares up to 30 and cubes up to 15. Most number analogies and odd-one-out sets use them.',
            'Remember the letter positions EJOTY = 5, 10, 15, 20, 25. Count from the nearest one.',
            'Opposite letters add up to 27: A–Z, B–Y, M–N. Pairs like AZ, BY, CX use this rule.',
        ],
        'traps': [
            'Accepting a loose link. "Pen : Write" is tool : its use, so "Knife : Cut" fits, but "Knife : '
            'Kitchen" does not.',
            'Reversing the order. If the question is worker : workplace, the answer must not be workplace : '
            'worker.',
            'Stopping at the first rule that fits two numbers. Check that it fits every given pair.',
        ],
        'examples': [
            ('Find the missing number: 4 : 65 :: 5 : ?',
             ['Try the common rules: 4² = 16 (no), 4³ = 64, and 64 + 1 = 65. So the rule is n³ + 1.',
              'Apply it to 5: 5³ + 1 = 125 + 1 = 126.',
              'Check that the rule is exact, not just close: 64 + 1 = 65 exactly.']),
            ('Find the odd one out: 21, 35, 49, 63, 74',
             ['21, 35, 49 and 63 are all multiples of 7 (7 × 3, 5, 7, 9).',
              '74 is not a multiple of 7, so 74 is the odd one.',
              'Note that 21, 35 and 63 are also odd multiples of 7, which supports the same rule.']),
        ],
        'questions': [
            {'id': 'ac01', 'q': 'Doctor : Hospital :: Teacher : ?',
             'options': ['Student', 'School', 'Book', 'Principal'], 'ans': 1,
             'why': 'A doctor works in a hospital, so a teacher works in a school. "Student" is who the teacher '
                    'teaches, a different relationship.'},
            {'id': 'ac02', 'q': '8 : 64 :: 11 : ?',
             'options': ['121', '111', '132', '99'], 'ans': 0,
             'why': '64 = 8², so the answer is 11² = 121.'},
            {'id': 'ac03', 'q': '3 : 28 :: 5 : ?',
             'options': ['125', '124', '126', '130'], 'ans': 2,
             'why': '28 = 3³ + 1, so the answer is 5³ + 1 = 126.'},
            {'id': 'ac04', 'q': 'ACE : BDF :: GIK : ?',
             'options': ['HKL', 'IKM', 'HJM', 'HJL'], 'ans': 3,
             'why': 'Each letter moves forward by one: A→B, C→D, E→F. So G→H, I→J, K→L, giving HJL.'},
            {'id': 'ac05', 'q': 'Which one is the odd one out? Mercury, Venus, Moon, Mars',
             'options': ['Mercury', 'Venus', 'Moon', 'Mars'], 'ans': 2,
             'why': 'Mercury, Venus and Mars are planets. The Moon is a natural satellite of the Earth.'},
            {'id': 'ac06', 'q': 'Which number is the odd one out? 27, 64, 125, 144',
             'options': ['27', '64', '125', '144'], 'ans': 3,
             'why': '27, 64 and 125 are cubes (3³, 4³, 5³). 144 is 12², a square but not a cube. (64 is both, '
                    'but it still fits the cube rule.)'},
            {'id': 'ac07', 'q': 'Which number is the odd one out? 13, 17, 21, 29',
             'options': ['21', '13', '17', '29'], 'ans': 0,
             'why': '13, 17 and 29 are prime numbers. 21 = 3 × 7 is not.'},
            {'id': 'ac08', 'q': 'Which letter group is the odd one out? BDF, HJL, RTW, MOQ',
             'options': ['BDF', 'HJL', 'RTW', 'MOQ'], 'ans': 2,
             'why': 'In BDF, HJL and MOQ the letters go up by 2 each time. In RTW the gaps are 2 and then 3 '
                    '(T→W).'},
            {'id': 'ac09', 'q': 'Pen : Write :: Knife : ?',
             'options': ['Sharp', 'Cut', 'Steel', 'Kitchen'], 'ans': 1,
             'why': 'The pair is a tool and the action it is used for. A knife is used to cut. "Sharp" is a '
                    'quality and "Steel" a material, not an action.'},
            {'id': 'ac10', 'q': '7 : 50 :: 9 : ?',
             'options': ['80', '81', '82', '90'], 'ans': 2,
             'why': '50 = 7² + 1, so the answer is 9² + 1 = 82.'},
            {'id': 'ac11', 'q': 'Which pair is the odd one out? 3 – 9, 4 – 16, 5 – 25, 6 – 30',
             'options': ['3 – 9', '4 – 16', '5 – 25', '6 – 30'], 'ans': 3,
             'why': 'In the first three pairs the second number is the square of the first. 6² is 36, not 30.'},
            {'id': 'ac12', 'q': 'Which word is the odd one out? Rose, Neem, Lotus, Marigold',
             'options': ['Rose', 'Neem', 'Lotus', 'Marigold'], 'ans': 1,
             'why': 'Rose, lotus and marigold are flowers. Neem is a tree.'},
        ],
        'summary_hi': [
            'पहले A और B का संबंध एक वाक्य में बोलें, फिर वही संबंध C पर लगाएं।',
            'संख्या में पहले जांचें: वर्ग, घन, वर्ग ± 1, घन ± 1, स्थिर संख्या से गुणा या भाग।',
            'अक्षरों की स्थिति याद रखें: E J O T Y = 5, 10, 15, 20, 25; विपरीत अक्षरों का योग 27।',
            'विषम चुनते समय वह नियम खोजें जो तीन विकल्पों में समान है।',
            'उत्तर जोड़ी में क्रम और प्रकार वही रहना चाहिए जो प्रश्न जोड़ी में है।',
        ],
    },
    {
        'slug': 'coding-decoding',
        'name': 'Coding-Decoding',
        'name_hi': 'कोडिंग-डिकोडिंग',
        'tutorial': 'coding-decoding-reasoning-practice',
        'title': 'SSC CGL Coding-Decoding: 12 Practice Questions',
        'h1': 'SSC CGL Coding-Decoding Practice: Letter Shifts, Word Codes and Symbol Operations',
        'meta': 'SSC CGL coding-decoding practice: letter shifts, reverse alphabet, word-to-code sentences, symbol '
                'operations and 12 questions with explanations.',
        'why': 'Coding and decoding, letter and number coding, and numerical and symbolic operations are all in '
               'the SSC CGL reasoning syllabus. Every code follows one simple rule; the skill is finding it fast.',
        'must_know': [
            'Write the position number under each letter (A = 1 … Z = 26), then compare the word with its code '
            'letter by letter.',
            'Common rules: every letter shifted by the same number, the reverse alphabet (A↔Z, so position '
            'becomes 27 − position), the word written backwards, or letters swapped in pairs.',
            'Shifts wrap around: one step after Z is A.',
            'Sentence codes: find the word that two sentences share; its code is the code they share.',
            'Symbol operations: replace every symbol first, then solve using BODMAS.',
        ],
        'shortcuts': [
            'Check the first and the last letter only. If both follow the same shift, the rest almost always '
            'do, and you can pick the option quickly.',
            'For reverse-alphabet codes, use the pairs A–Z, B–Y, C–X, D–W, E–V, F–U, G–T, H–S, I–R, J–Q, '
            'K–P, L–O, M–N.',
            'In symbol questions, rewrite the whole expression on paper before calculating. Solving while '
            'translating causes most mistakes.',
        ],
        'traps': [
            'Assuming the same shift for every letter. Some codes use +1, +2, +3 in turn, or a different rule '
            'for odd and even positions.',
            'Forgetting BODMAS after replacing the symbols.',
            'Mixing up which side is the word and which is the code when the question asks you to decode.',
        ],
        'examples': [
            ('If GOLD is written as JROG, how is SILK written in that code?',
             ['Compare positions: G(7)→J(10), O(15)→R(18), L(12)→O(15), D(4)→G(7). Each letter moves +3.',
              'Apply +3 to SILK: S→V, I→L, L→O, K→N.',
              'The code is VLON.']),
            ('In a code, "red is bright" is "ka ti mo", "bright sun" is "mo zu" and "sun is hot" is "zu ti '
             'pe". What is the code for "red"?',
             ['"bright" is in the first two sentences; their common code is "mo".',
              '"is" is in the first and third sentences; their common code is "ti".',
              'The first sentence is "ka ti mo", so the remaining word "red" is "ka".']),
        ],
        'questions': [
            {'id': 'cd01', 'q': 'If CAT is coded as DBU, how is DOG coded?',
             'options': ['EPH', 'EPG', 'CNF', 'FQI'], 'ans': 0,
             'why': 'Each letter moves forward by one: C→D, A→B, T→U. So D→E, O→P, G→H: EPH.'},
            {'id': 'cd02', 'q': 'If MANGO is written as NBOHP, how is APPLE written?',
             'options': ['ZOOKD', 'BQQMF', 'BQPMF', 'BRRNG'], 'ans': 1,
             'why': 'Every letter moves +1 (M→N, A→B, N→O, G→H, O→P). APPLE becomes BQQMF.'},
            {'id': 'cd03', 'q': 'In a code, each letter is replaced by the letter in the same position from the other '
                                'end of the alphabet (A by Z, B by Y and so on). What is the code for SKY?',
             'options': ['HQB', 'GPB', 'HPB', 'HPC'], 'ans': 2,
             'why': 'Opposite letters add to 27. S(19)→H(8), K(11)→P(16), Y(25)→B(2). The code is HPB.'},
            {'id': 'cd04', 'q': 'If CAT = 24 because C + A + T = 3 + 1 + 20, what is DOG?',
             'options': ['24', '25', '27', '26'], 'ans': 3,
             'why': 'D + O + G = 4 + 15 + 7 = 26.'},
            {'id': 'cd05', 'q': 'In a code, "sky is blue" is "ta na ri", "blue water" is "ri po" and "water is cold" is '
                                '"po na ke". What is the code for "sky"?',
             'options': ['na', 'ri', 'ta', 'po'], 'ans': 2,
             'why': '"blue" is common to the first two sentences, so blue = ri. "is" is common to the first and '
                    'third, so is = na. What is left in "ta na ri" is ta, so sky = ta.'},
            {'id': 'cd06', 'q': 'If TEACHER is written as VGCEJGT, how is STUDENT written in that code?',
             'options': ['UVWFGPV', 'UVWFGOV', 'TUVEFOU', 'UWWFGPV'], 'ans': 0,
             'why': 'Each letter moves +2 (T→V, E→G, A→C …). STUDENT becomes U V W F G P V.'},
            {'id': 'cd07', 'q': 'If PENCIL is coded as LICNEP, how is ERASER coded?',
             'options': ['RESAER', 'RESARE', 'ERSARE', 'RASERE'], 'ans': 1,
             'why': 'The code is the word written backwards. ERASER backwards is R-E-S-A-R-E: RESARE.'},
            {'id': 'cd08', 'q': 'If 2 is coded as 8, 3 as 27 and 4 as 64, what is 6 coded as?',
             'options': ['36', '196', '216', '226'], 'ans': 2,
             'why': 'Each number is coded as its cube. 6³ = 216.'},
            {'id': 'cd09', 'q': 'If "+" means "×", "−" means "+", "×" means "÷" and "÷" means "−", what is the value of '
                                '8 + 4 − 12 × 6 ÷ 3?',
             'options': ['29', '33', '35', '31'], 'ans': 3,
             'why': 'Rewrite first: 8 × 4 + 12 ÷ 6 − 3. Then BODMAS: 32 + 2 − 3 = 31.'},
            {'id': 'cd10', 'q': 'If BOOK is written as 2-15-15-11, how is PEN written?',
             'options': ['16-5-14', '15-5-14', '16-4-14', '16-5-13'], 'ans': 0,
             'why': 'Each letter is replaced by its position: P = 16, E = 5, N = 14.'},
            {'id': 'cd11', 'q': 'If ROAD is coded as URDG, what is the code for SWAN?',
             'options': ['VYDQ', 'VZDQ', 'UZDQ', 'VZEQ'], 'ans': 1,
             'why': 'Each letter moves +3 (R→U, O→R, A→D, D→G). S→V, W→Z, A→D, N→Q gives VZDQ.'},
            {'id': 'cd12', 'q': 'In a code, GARDEN is written as AGDRNE. How is FLOWER written in that code?',
             'options': ['LFOWRE', 'FLWORE', 'LFWORE', 'LFWOER'], 'ans': 2,
             'why': 'The letters are swapped in pairs: GA→AG, RD→DR, EN→NE. So FL→LF, OW→WO, ER→RE: LFWORE.'},
        ],
        'summary_hi': [
            'हर अक्षर के नीचे उसकी स्थिति (A = 1 … Z = 26) लिखें और शब्द व कोड की तुलना करें।',
            'आम नियम: बराबर खिसकाव, उल्टी वर्णमाला (स्थिति 27 − स्थिति), उल्टा शब्द, या जोड़ों में अदला-बदली।',
            'वाक्य कोड: दो वाक्यों में जो शब्द समान है, उसका कोड भी दोनों में समान होगा।',
            'चिह्न वाले प्रश्न: पहले सभी चिह्न बदलें, फिर BODMAS से हल करें।',
            'जल्दी जांच: पहला और आखिरी अक्षर देखें; दोनों एक नियम पर हों तो विकल्प चुनें।',
        ],
    },
    {
        'slug': 'series',
        'name': 'Number and Letter Series',
        'name_hi': 'संख्या और अक्षर श्रृंखला',
        'tutorial': 'number-series-reasoning-practice',
        'title': 'SSC CGL Number and Letter Series: 13 Questions',
        'h1': 'SSC CGL Number and Letter Series Practice: Patterns, Wrong Terms and 13 Questions',
        'meta': 'SSC CGL number and letter series practice: differences, squares and cubes, multiply-and-add '
                'patterns, alternating series and 13 questions.',
        'why': 'Number series and semantic series are named in the SSC CGL reasoning syllabus. A short, fixed '
               'checklist of patterns solves almost all of them in under a minute.',
        'must_know': [
            'Step 1: write the differences between neighbouring terms. If they are equal, or themselves form a '
            'simple pattern, you are done.',
            'Step 2: if the numbers grow fast, try multiplying: × 2, × 3, or × 2 + 1 and similar.',
            'Step 3: look for squares and cubes, exactly or ± 1 (such as 3, 8, 15, 24 = n² − 1).',
            'Step 4: if the numbers go up and down, split the series into two: odd places and even places.',
            'Letter series use the same checklist on letter positions (A = 1 … Z = 26).',
        ],
        'shortcuts': [
            'If the differences grow by the same amount each time (2, 4, 6, 8), the next difference is easy: '
            'add one more step.',
            'Products of consecutive numbers (2, 6, 12, 20, 30 = 1×2, 2×3, 3×4 …) are very common.',
            'For a "wrong number" question, find the rule from the first three or four terms, then check each '
            'term against it.',
        ],
        'traps': [
            'Picking a rule that fits only two or three terms. Check it on every term.',
            'Missing an alternating pattern because the numbers look random.',
            'Counting letters wrongly. Write the position numbers down rather than counting in your head.',
        ],
        'examples': [
            ('Find the next number: 6, 11, 21, 41, 81, ?',
             ['Differences: 5, 10, 20, 40. Each difference doubles.',
              'Next difference = 80, so the next term is 81 + 80 = 161.',
              'Another way to see it: each term is the previous × 2 − 1 (6 × 2 − 1 = 11).']),
            ('Find the next term: Z, X, U, Q, L, ?',
             ['Positions: 26, 24, 21, 17, 12. Differences: −2, −3, −4, −5.',
              'Next difference is −6, so 12 − 6 = 6.',
              'Position 6 is F. The answer is F.']),
        ],
        'questions': [
            {'id': 'sr01', 'q': 'Find the next number: 2, 6, 12, 20, 30, ?',
             'options': ['40', '42', '44', '36'], 'ans': 1,
             'why': 'The terms are 1×2, 2×3, 3×4, 4×5, 5×6, so the next is 6×7 = 42. (Differences 4, 6, 8, 10, '
                    '12 give the same answer.)'},
            {'id': 'sr02', 'q': 'Find the next number: 3, 7, 15, 31, 63, ?',
             'options': ['125', '126', '127', '129'], 'ans': 2,
             'why': 'Each term is the previous × 2 + 1: 63 × 2 + 1 = 127.'},
            {'id': 'sr03', 'q': 'Find the next number: 1, 4, 9, 16, 25, ?',
             'options': ['36', '30', '35', '49'], 'ans': 0,
             'why': 'These are the squares 1², 2², 3², 4², 5², so the next is 6² = 36.'},
            {'id': 'sr04', 'q': 'Find the next number: 5, 11, 23, 47, ?',
             'options': ['94', '96', '93', '95'], 'ans': 3,
             'why': 'Each term is the previous × 2 + 1: 47 × 2 + 1 = 95.'},
            {'id': 'sr05', 'q': 'Find the next number: 2, 3, 5, 7, 11, 13, ?',
             'options': ['15', '17', '19', '16'], 'ans': 1,
             'why': 'These are the prime numbers in order. The prime after 13 is 17.'},
            {'id': 'sr06', 'q': 'Find the next number: 120, 99, 80, 63, 48, ?',
             'options': ['35', '36', '33', '39'], 'ans': 0,
             'why': 'Each term is a square minus 1: 11² − 1, 10² − 1, 9² − 1, 8² − 1, 7² − 1. Next is 6² − 1 = 35.'},
            {'id': 'sr07', 'q': 'Find the next letter: A, C, F, J, O, ?',
             'options': ['T', 'U', 'V', 'S'], 'ans': 1,
             'why': 'Positions 1, 3, 6, 10, 15 go up by 2, 3, 4, 5. Next is 15 + 6 = 21, which is U.'},
            {'id': 'sr08', 'q': 'Find the next term: AZ, BY, CX, DW, ?',
             'options': ['EU', 'FV', 'EV', 'DV'], 'ans': 2,
             'why': 'The first letter goes forward (A, B, C, D, E) and the second goes back (Z, Y, X, W, V). '
                    'Next is EV.'},
            {'id': 'sr09', 'q': 'Which number is wrong in the series 4, 9, 16, 25, 35, 49?',
             'options': ['9', '25', '35', '49'], 'ans': 2,
             'why': 'The series is the squares 2² to 7². The fifth term should be 6² = 36, not 35.'},
            {'id': 'sr10', 'q': 'Find the next number: 1, 2, 6, 24, 120, ?',
             'options': ['600', '720', '840', '620'], 'ans': 1,
             'why': 'Multiply by 2, 3, 4, 5, then 6: 120 × 6 = 720.'},
            {'id': 'sr11', 'q': 'Find the next number: 7, 10, 8, 11, 9, 12, ?',
             'options': ['13', '11', '14', '10'], 'ans': 3,
             'why': 'The steps alternate +3 and −2: 7, 10, 8, 11, 9, 12, then 12 − 2 = 10.'},
            {'id': 'sr12', 'q': 'Find the next number: 2, 5, 4, 10, 6, 15, 8, ?',
             'options': ['18', '16', '25', '20'], 'ans': 3,
             'why': 'Two series are mixed. Odd places: 2, 4, 6, 8. Even places: 5, 10, 15, so the next is 20.'},
            {'id': 'sr13', 'q': 'Find the next term: B2, D4, F6, H8, ?',
             'options': ['J10', 'I9', 'K11', 'J9'], 'ans': 0,
             'why': 'Each letter skips one (B, D, F, H, J) and the number is its position (J = 10).'},
        ],
        'summary_hi': [
            'पहले क्रमिक अंतर लिखें; अंतर बराबर हो या आसान पैटर्न बनाए तो उत्तर मिल गया।',
            'संख्याएँ तेज़ी से बढ़ें तो गुणा आज़माएँ: × 2, × 3, × 2 + 1 आदि।',
            'वर्ग और घन देखें, ठीक या ± 1 के साथ।',
            'संख्याएँ ऊपर-नीचे हों तो विषम और सम स्थानों की दो अलग श्रृंखलाएँ बनाएं।',
            'अक्षर श्रृंखला में अक्षरों की स्थिति लिखकर यही नियम लगाएं।',
        ],
    },
    {
        'slug': 'syllogism',
        'name': 'Syllogism and Inferences',
        'name_hi': 'न्याय निगमन (सिलोजिज़्म)',
        'tutorial': 'syllogism-reasoning-practice',
        'title': 'SSC CGL Syllogism: Rules and 12 Practice Questions',
        'h1': 'SSC CGL Syllogism Practice: Statement and Conclusion Rules with 12 Questions',
        'meta': 'SSC CGL syllogism practice: what "all", "some" and "no" allow you to conclude, the Venn method, '
                'common traps and 12 questions with explanations.',
        'why': 'Syllogistic reasoning, statement and conclusion, and drawing inferences are in the SSC CGL '
               'reasoning syllabus. A handful of fixed rules decides every answer, so these are reliable marks once '
               'the rules are clear.',
        'must_know': [
            'Treat the statements as true, even if they go against common sense, and judge only what must '
            'follow from them.',
            '"All A are B" lets you say "Some B are A". It does not let you say "All B are A".',
            '"Some A are B" lets you say "Some B are A". "No A is B" lets you say "No B is A".',
            'Joining: "All A are B" + "All B are C" gives "All A are C". "Some A are B" + "All B are C" gives '
            '"Some A are C".',
            'Two "some" statements together never give a definite conclusion about the two outer groups.',
        ],
        'shortcuts': [
            'Draw the smallest Venn diagram that makes the statements true. If a conclusion can be false in '
            'any diagram that still fits the statements, it does not follow.',
            'A conclusion that just turns a statement around (All A are B → Some B are A) follows almost '
            'every time. Check these first.',
            'If a conclusion uses a group that is linked only by "some" on both sides, it does not follow.',
        ],
        'traps': [
            'Turning "All A are B" into "All B are A".',
            'Reading "Some A are B" as "Some A are not B". "Some" says nothing about the rest.',
            'Using outside knowledge, such as "all roses are red" being false in real life. Stay inside the '
            'statements.',
        ],
        'examples': [
            ('Statements: All pens are books. Some books are bags. Conclusions: I. Some bags are pens. II. Some '
             'books are pens.',
             ['Draw "pens" fully inside "books". "Bags" only overlaps "books" somewhere.',
              'The bags can overlap the part of "books" that has no pens, so I does not have to be true.',
              'II follows: all pens are books, so some books are pens. Only II follows.']),
            ('Statements: No cup is a plate. All plates are bowls. Conclusions: I. Some bowls are not cups. II. '
             'No cup is a bowl.',
             ['All plates are bowls, so some bowls are plates; those bowls are not cups. I follows.',
              'Cups could still overlap the bowls that are not plates, so II does not have to be true.',
              'Only I follows.']),
        ],
        'questions': [
            _syl('sy01', 'All pens are books. All books are tables.',
                 'All pens are tables.', 'Some tables are pens.', 2,
                 'Pens sit inside books, and books inside tables, so all pens are tables (I). Turning I around '
                 'gives some tables are pens (II). Both follow.'),
            _syl('sy02', 'All cats are dogs. Some dogs are rats.',
                 'Some cats are rats.', 'All rats are dogs.', 3,
                 'The rats may overlap only the dogs that are not cats, so I need not be true. "Some dogs are '
                 'rats" says nothing about all rats, so II does not follow either.'),
            _syl('sy03', 'Some flowers are red. All red things are beautiful.',
                 'Some flowers are beautiful.', 'All beautiful things are red.', 0,
                 'The flowers that are red are also beautiful, so I follows. "All red are beautiful" cannot be '
                 'turned into "all beautiful are red", so II does not.'),
            _syl('sy04', 'No man is a tree. All trees are green.',
                 'No man is green.', 'Some green things are trees.', 1,
                 'Men could still be green in the part of "green" outside the trees, so I does not follow. '
                 '"All trees are green" gives "some green things are trees", so II follows.'),
            _syl('sy05', 'All teachers are educated. No educated person is lazy.',
                 'No teacher is lazy.', 'Some lazy people are teachers.', 0,
                 'Teachers sit inside "educated", which has no overlap with "lazy", so no teacher is lazy (I). '
                 'II says the opposite of I, so it cannot follow.'),
            _syl('sy06', 'Some boys are players. All players are singers.',
                 'Some boys are singers.', 'Some singers are players.', 2,
                 'The boys who are players are also singers, so I follows. All players are singers, so some '
                 'singers are players, and II follows too.'),
            _syl('sy07', 'All apples are fruits. Some fruits are sweet.',
                 'Some apples are sweet.', 'Some fruits are apples.', 1,
                 'The sweet fruits may all be fruits that are not apples, so I does not follow. All apples are '
                 'fruits, so some fruits are apples (II).'),
            _syl('sy08', 'No bird is a fish. Some fish are blue.',
                 'Some blue things are not birds.', 'No bird is blue.', 0,
                 'The blue fish are not birds, so some blue things are not birds (I). Birds could still be blue '
                 'outside the fish, so II does not follow.'),
            _syl('sy09', 'All cars are buses. All buses are trains.',
                 'All trains are cars.', 'Some trains are buses.', 1,
                 'Cars are inside buses, which are inside trains. There may be trains that are not cars, so I '
                 'does not follow. All buses are trains, so some trains are buses (II).'),
            _syl('sy10', 'Some doctors are rich. Some rich people are honest.',
                 'Some doctors are honest.', 'All honest people are rich.', 3,
                 'Two "some" statements give no definite link between doctors and honest people, so I does not '
                 'follow. "Some rich are honest" says nothing about all honest people, so II does not follow.'),
            _syl('sy11', 'All mangoes are sweet. All sweet things are tasty. No tasty thing is bitter.',
                 'No mango is bitter.', 'Some sweet things are bitter.', 0,
                 'Mangoes are inside sweet, sweet is inside tasty, and tasty has no overlap with bitter. So no '
                 'mango is bitter (I), and no sweet thing is bitter, which makes II false.'),
            _syl('sy12', 'All rivers are long. All long things are deep.',
                 'Some deep things are rivers.', 'All rivers are deep.', 2,
                 'Rivers are inside long, and long is inside deep, so all rivers are deep (II). Turning that '
                 'around gives some deep things are rivers (I). Both follow.'),
        ],
        'summary_hi': [
            'कथनों को सच मानें, भले वे सामान्य ज्ञान के उलट हों; केवल वही चुनें जो निश्चित रूप से निकलता है।',
            '"सभी A, B हैं" से "कुछ B, A हैं" निकलता है; "सभी B, A हैं" नहीं।',
            '"कुछ A, B हैं" से "कुछ B, A हैं"; "कोई A, B नहीं" से "कोई B, A नहीं"।',
            'दो "कुछ" वाले कथनों से बाहरी समूहों के बीच कोई निश्चित निष्कर्ष नहीं निकलता।',
            'छोटा वेन आरेख बनाएं: अगर किसी सही आरेख में निष्कर्ष गलत हो सकता है, तो वह नहीं निकलता।',
        ],
    },
    {
        'slug': 'blood-relations',
        'name': 'Blood Relations',
        'name_hi': 'रक्त संबंध',
        'tutorial': 'blood-relations-reasoning-practice',
        'title': 'SSC CGL Blood Relations: Rules and 12 Questions',
        'h1': 'SSC CGL Blood Relations Practice: Family Trees, Coded Relations and 12 Questions',
        'meta': 'SSC CGL blood relations practice: family tree method, "only son" clues, coded relations and '
                'the gender trap, with 12 questions and explanations.',
        'why': 'Relationship concepts are named in the SSC CGL reasoning syllabus, and they come as pointing '
               'questions, chains of relations and coded relations. Drawing a small family tree turns each one '
               'into a two-step problem.',
        'must_know': [
            'Draw a family tree: one row per generation, a vertical line from parent to child, a horizontal line '
            'between brothers and sisters, and a double line between husband and wife.',
            'Mark gender as you go (+ for male, − for female). Never guess a gender the question does not give.',
            '"My father\'s only son" or "my mother\'s only son" is the speaker himself, if the speaker is male. '
            '"My mother\'s only daughter" is the speaker herself, if she is female.',
            'Read a long chain from the end nearest the speaker: in "my father\'s sister\'s son", start at '
            '"my father", then his sister (my aunt), then her son (my cousin).',
            'Common names: father\'s or mother\'s brother = uncle, their sister = aunt, their child = cousin; a '
            'brother\'s or sister\'s son = nephew, daughter = niece.',
        ],
        'shortcuts': [
            'In pointing questions, find the person in the speaker\'s own generation first, then move up or down.',
            'For coded relations (A + B, A × B and so on), write each code as an arrow in the tree before reading '
            'the question.',
            'If the options contain an answer like "grandchild" or "cannot be determined" and the gender is not '
            'given, that is usually the right one.',
        ],
        'traps': [
            'Assuming a person is male or female from a letter or from the order of words. "D is the brother of '
            'E" tells you D is male, not E.',
            'Missing the word "only". "My mother\'s only son" is me; "my mother\'s son" could be my brother.',
            'Reading the chain from the wrong end and landing one generation off.',
        ],
        'examples': [
            ('Pointing to a boy, Priya says, "He is the son of the only brother of my mother." How is the boy '
             'related to Priya?',
             ['Start with "my mother". Her only brother is Priya\'s maternal uncle.',
              'The boy is that uncle\'s son.',
              'An uncle\'s son is a cousin, so the boy is Priya\'s cousin.']),
            ('If A × B means A is the brother of B, and A + B means A is the father of B, what does P × Q + R '
             'mean?',
             ['P × Q: P is the brother of Q.',
              'Q + R: Q is the father of R.',
              'P is the brother of R\'s father, so P is R\'s uncle.']),
        ],
        'questions': [
            {'id': 'br01', 'q': 'Pointing to a man, Ravi says, "He is the son of my father\'s only son." How is the man '
                                'related to Ravi?',
             'options': ['Son', 'Brother', 'Nephew', 'Cousin'], 'ans': 0,
             'why': 'Ravi\'s father\'s only son is Ravi himself, so the man is Ravi\'s son.'},
            {'id': 'br02', 'q': 'A is the brother of B. B is the daughter of C. C is the husband of D. How is D related '
                                'to A?',
             'options': ['Aunt', 'Mother', 'Sister', 'Grandmother'], 'ans': 1,
             'why': 'A and B are children of C. D is C\'s wife, so D is A\'s mother.'},
            {'id': 'br03', 'q': 'Introducing a woman, Amit says, "She is the wife of my mother\'s only son." How is the '
                                'woman related to Amit?',
             'options': ['Sister', 'Sister-in-law', 'Wife', 'Mother'], 'ans': 2,
             'why': 'Amit\'s mother\'s only son is Amit, so the woman is Amit\'s wife.'},
            {'id': 'br04', 'q': 'P is the father of Q. Q is the sister of R. S is the mother of R. How is S related to P?',
             'options': ['Sister', 'Mother', 'Daughter', 'Wife'], 'ans': 3,
             'why': 'Q and R are sister and brother, so they share parents: P is their father and S their mother. '
                    'S is P\'s wife.'},
            {'id': 'br05', 'q': 'Pointing to a man in a photograph, Neha says, "His mother is the only daughter of my '
                                'mother." How is Neha related to the man?',
             'options': ['Mother', 'Sister', 'Aunt', 'Grandmother'], 'ans': 0,
             'why': 'The only daughter of Neha\'s mother is Neha herself. So the man\'s mother is Neha.'},
            {'id': 'br06', 'q': 'X is the son of Y. Y is the sister of Z. Z is the son of W. How is X related to Z?',
             'options': ['Son', 'Nephew', 'Brother', 'Cousin'], 'ans': 1,
             'why': 'X is the son of Z\'s sister, so X is Z\'s nephew.'},
            {'id': 'br07', 'q': 'How is Meena\'s father\'s sister\'s son related to Meena?',
             'options': ['Nephew', 'Brother', 'Cousin', 'Uncle'], 'ans': 2,
             'why': 'Meena\'s father\'s sister is her aunt, and her aunt\'s son is her cousin.'},
            {'id': 'br08', 'q': 'If A + B means A is the father of B, and A − B means A is the wife of B, how is P '
                                'related to R in P − Q + R?',
             'options': ['Sister', 'Aunt', 'Daughter', 'Mother'], 'ans': 3,
             'why': 'P − Q: P is Q\'s wife. Q + R: Q is R\'s father. So P is R\'s mother.'},
            {'id': 'br09', 'q': 'Pointing to a girl, Sunil says, "She is the daughter of my grandfather\'s only son." How '
                                'is the girl related to Sunil?',
             'options': ['Sister', 'Cousin', 'Daughter', 'Niece'], 'ans': 0,
             'why': 'Sunil\'s grandfather\'s only son is Sunil\'s father. His daughter is Sunil\'s sister.'},
            {'id': 'br10', 'q': 'A\'s mother is the sister of B. B is the son of Mrs C. How is C related to A?',
             'options': ['Mother', 'Grandmother', 'Aunt', 'Sister'], 'ans': 1,
             'why': 'B is Mrs C\'s son, and A\'s mother is B\'s sister, so A\'s mother is also Mrs C\'s child. Mrs C is '
                    'A\'s grandmother.'},
            {'id': 'br11', 'q': 'Ankit is Rohit\'s son. Pooja is Ankit\'s sister, and Kiran is Pooja\'s mother. How is '
                                'Kiran related to Rohit?',
             'options': ['Sister', 'Mother', 'Wife', 'Daughter-in-law'], 'ans': 2,
             'why': 'Ankit and Pooja are Rohit\'s children, and Kiran is their mother, so Kiran is Rohit\'s wife.'},
            {'id': 'br12', 'q': 'D is the brother of E. F is the father of D. G is the father of F. How is E related to '
                                'G?',
             'options': ['Son', 'Nephew', 'Daughter', 'Grandchild'], 'ans': 3,
             'why': 'E is F\'s child and F is G\'s son, so E is G\'s grandchild. E\'s gender is not given, so '
                    '"grandson" or "granddaughter" cannot be chosen.'},
        ],
        'summary_hi': [
            'परिवार वृक्ष बनाएं: हर पीढ़ी एक पंक्ति में; पुरुष (+) और महिला (−) का निशान लगाएं।',
            '"मेरे पिता का इकलौता पुत्र" स्वयं बोलने वाला है (यदि वह पुरुष है)।',
            'लंबी कड़ी को बोलने वाले के पास से पढ़ें: पिता की बहन = बुआ, उसका पुत्र = चचेरा/फुफेरा भाई (कज़िन)।',
            'जिसका लिंग न दिया हो, उसका लिंग मानकर उत्तर न दें।',
            'कोड वाले संबंधों (A + B आदि) को पहले वृक्ष में तीर बनाकर लिखें।',
        ],
    },
    {
        'slug': 'direction-sense',
        'name': 'Direction Sense',
        'name_hi': 'दिशा ज्ञान',
        'tutorial': 'direction-sense-reasoning-practice',
        'title': 'SSC CGL Direction Sense: Rules and 12 Questions',
        'h1': 'SSC CGL Direction Sense Practice: Turns, Distances, Shadows and 12 Questions',
        'meta': 'SSC CGL direction sense practice: left and right turns, the eight directions, shortest distance '
                'by Pythagoras, shadows and the sun, with 12 questions.',
        'why': 'Space orientation is in the SSC CGL reasoning syllabus, and direction questions appear in most '
               'shifts. Draw the path on rough paper and almost every question takes under a minute.',
        'must_know': [
            'The eight directions go clockwise: North, North-east, East, South-east, South, South-west, West, '
            'North-west, each 45° from the next.',
            'A right turn is 90° clockwise and a left turn is 90° anticlockwise, from the way you are facing at '
            'that moment, not from North.',
            'The shortest distance back to the start is the straight line, found with Pythagoras: √(east-west '
            'distance² + north-south distance²).',
            'The sun rises in the east, so in the morning shadows fall to the west; in the evening they fall to '
            'the east.',
            'On a clock face with 12 at North, 3 is East, 6 is South and 9 is West.',
        ],
        'shortcuts': [
            'Keep two running totals: net east-west and net north-south. The answer comes straight from them.',
            'Turning 180° from any direction gives the opposite one; turning 135° is three 45° steps.',
            'For shadow questions, first fix where the shadow falls (west in the morning, east in the evening), '
            'then work out which way the person faces.',
        ],
        'traps': [
            'Turning right or left from North instead of from the current direction.',
            'Adding up all the distances walked instead of finding the straight-line distance.',
            'Giving only the distance when the question also asks for the direction, or the other way round.',
        ],
        'examples': [
            ('A man walks 6 km north, turns right and walks 8 km. How far is he from the start, and in which '
             'direction?',
             ['Facing north, a right turn faces east. So he is 8 km east and 6 km north of the start.',
              'Distance = √(8² + 6²) = √100 = 10 km.',
              'He is north and east of the start, so 10 km to the north-east.']),
            ('One morning Rina stands facing north. On which side of her does her shadow fall?',
             ['In the morning the sun is in the east, so the shadow falls to the west.',
              'Facing north, west is on her left.',
              'Her shadow falls to her left.']),
        ],
        'questions': [
            {'id': 'ds01', 'q': 'Ram walks 4 km north, turns right and walks 3 km. How far is he from his starting point?',
             'options': ['5 km', '7 km', '6 km', '4 km'], 'ans': 0,
             'why': 'He ends 4 km north and 3 km east of the start: √(4² + 3²) = 5 km.'},
            {'id': 'ds02', 'q': 'A girl faces north. She turns 90° clockwise and then 180°. Which way is she facing now?',
             'options': ['East', 'West', 'South', 'North'], 'ans': 1,
             'why': '90° clockwise from north is east; a further 180° turns east into west.'},
            {'id': 'ds03', 'q': 'Asha walks 10 m south, turns left and walks 6 m, then turns left again and walks 10 m. '
                                'Where is she now from her starting point?',
             'options': ['6 m west', '16 m east', '6 m east', '10 m north'], 'ans': 2,
             'why': 'Facing south, a left turn faces east (6 m). Another left faces north, and 10 m north cancels '
                    'the 10 m south. She is 6 m east of the start.'},
            {'id': 'ds04', 'q': 'One morning Ravi\'s shadow falls to his right. Which direction is he facing?',
             'options': ['North', 'East', 'West', 'South'], 'ans': 3,
             'why': 'Morning shadows fall to the west. If west is on his right, he is facing south.'},
            {'id': 'ds05', 'q': 'Town A is 5 km east of town B, and town C is 12 km north of town B. What is the '
                                'straight-line distance from A to C?',
             'options': ['13 km', '17 km', '12 km', '15 km'], 'ans': 0,
             'why': 'A and C are at right angles from B: √(5² + 12²) = √169 = 13 km.'},
            {'id': 'ds06', 'q': 'A man faces south-east and turns 135° anticlockwise. Which way does he face now?',
             'options': ['East', 'North', 'West', 'North-east'], 'ans': 1,
             'why': 'Anticlockwise in 45° steps from south-east: east, north-east, north. Three steps make 135°.'},
            {'id': 'ds07', 'q': 'Mohan walks 3 km east, then 4 km north, then 3 km west. Where is he from the start?',
             'options': ['4 km south', '10 km north', '4 km north', '7 km east'], 'ans': 2,
             'why': 'The 3 km east and 3 km west cancel, leaving 4 km north.'},
            {'id': 'ds08', 'q': 'One evening a boy stands with his shadow falling straight behind him. Which direction is '
                                'he facing?',
             'options': ['East', 'North', 'South', 'West'], 'ans': 3,
             'why': 'In the evening the sun is in the west and shadows fall to the east. The shadow is behind him, '
                    'so he faces west, towards the sun.'},
            {'id': 'ds09', 'q': 'P is 6 m west of Q, and R is 6 m south of Q. In which direction is R from P?',
             'options': ['South-east', 'South-west', 'North-east', 'South'], 'ans': 0,
             'why': 'From P, R is 6 m east and 6 m south, which is south-east.'},
            {'id': 'ds10', 'q': 'A woman faces west. She turns left, then left again, then right. Which way is she facing?',
             'options': ['East', 'South', 'North', 'West'], 'ans': 1,
             'why': 'West, left to south, left to east, right to south.'},
            {'id': 'ds11', 'q': 'Kunal walks 20 m north, turns right and walks 10 m, turns right and walks 20 m, then '
                                'turns left and walks 15 m. Where is he from the start?',
             'options': ['25 m west', '15 m east', '25 m east', '35 m east'], 'ans': 2,
             'why': 'North 20, east 10, south 20 (back level with the start), then facing south a left turn is '
                    'east, 15 m more. He is 10 + 15 = 25 m east.'},
            {'id': 'ds12', 'q': 'A clock is placed so that at 3 o\'clock the minute hand points north. In which direction '
                                'does the hour hand point?',
             'options': ['West', 'South', 'North', 'East'], 'ans': 3,
             'why': 'At 3:00 the minute hand is at 12, which points north. The hour hand is at 3, a quarter turn '
                    'clockwise from 12, so it points east.'},
        ],
        'summary_hi': [
            'आठ दिशाएँ घड़ी की दिशा में: उत्तर, उत्तर-पूर्व, पूर्व, दक्षिण-पूर्व, दक्षिण, दक्षिण-पश्चिम, पश्चिम, उत्तर-पश्चिम (हर एक 45°)।',
            'दाएँ मुड़ना = 90° घड़ी की दिशा में, बाएँ = 90° उल्टी दिशा में, उसी दिशा से जिधर आप मुँह किए हैं।',
            'सीधी दूरी: √(पूर्व-पश्चिम² + उत्तर-दक्षिण²)।',
            'सुबह परछाईं पश्चिम में, शाम को पूर्व में पड़ती है।',
            'कुल पूर्व-पश्चिम और कुल उत्तर-दक्षिण दूरी अलग-अलग जोड़ते चलें।',
        ],
    },
    {
        'slug': 'seating-ranking',
        'name': 'Seating Arrangement and Ranking',
        'name_hi': 'बैठक व्यवस्था और क्रम',
        'tutorial': 'seating-arrangement-puzzles-reasoning-practice',
        'h1': 'SSC CGL Seating Arrangement and Ranking: Rows, Circles, Order and 12 Puzzles',
        'title': 'SSC CGL Seating and Ranking: Rules and 12 Questions',
        'meta': 'SSC CGL seating arrangement and ranking practice: linear rows, circular tables, rank from both '
                'ends, ordering by height, with 12 questions.',
        'why': 'Seating and ordering puzzles are named in the SSC CGL reasoning syllabus, and ranking questions '
               'appear in almost every shift. Both reward one habit: draw the positions before reading the next '
               'clue.',
        'must_know': [
            'In a row facing north, left and right are your own left and right as you look at the page. If the row '
            'faces south, they are reversed.',
            'Around a table facing the centre, a person\'s left is the clockwise direction and right is '
            'anticlockwise. If everyone faces outward, this is reversed.',
            'Rank from the top + rank from the bottom − 1 = total. The same holds for position from the left and '
            'from the right.',
            'In a circle of n people equally spaced, the person opposite is n/2 places away (only when n is even).',
            'Solve with the definite clues first (ends, middle, "immediately next to"), then neighbours, then '
            '"not" clues to settle what is left.',
        ],
        'shortcuts': [
            'Total in a row = position from left + position from right − 1.',
            'A is p-th from the left and B is q-th from the right in a row of n. If they do not cross, the number '
            'between them is n − p − q. If they cross (p + q > n), it is p + q − n − 2.',
            'Position from the other end = total − position + 1.',
            'In ordering puzzles (taller, heavier, richer), write the chain with ">" signs as you read each clue.',
        ],
        'traps': [
            'Forgetting to flip left and right when people face south or face away from the centre.',
            'Reading "second to the left" as "immediately to the left".',
            'Adding instead of subtracting 1 when finding the total from two ranks.',
        ],
        'examples': [
            ('Rohan is 14th from the top and 23rd from the bottom in his class. How many students are there?',
             ['Total = 14 + 23 − 1, because Rohan is counted in both ranks.',
              'Total = 36 students.']),
            ('P, Q, R, S and T sit in a row facing north. Q is at the left end and R is immediately to the right of '
             'Q. T is at the right end and S is immediately to the left of T. Who sits in the middle?',
             ['Number the seats 1 to 5 from the left. Q = 1, R = 2, T = 5, S = 4.',
              'The only seat left is 3, so P sits in the middle.']),
        ],
        'questions': [
            {'id': 'sa01', 'q': 'In a class of 40 students, Meena is 15th from the top. What is her rank from the '
                                'bottom?',
             'options': ['25', '26', '24', '27'], 'ans': 1,
             'why': 'Rank from bottom = 40 − 15 + 1 = 26.'},
            {'id': 'sa02', 'q': 'Ravi is 9th from the left and 12th from the right in a row. How many people are in '
                                'the row?',
             'options': ['20', '21', '19', '22'], 'ans': 0,
             'why': '9 + 12 − 1 = 20.'},
            {'id': 'sa03', 'q': 'In a row of 30 children, A is 8th from the left and B is 10th from the right, and A '
                                'is to the left of B. How many children are between them?',
             'options': ['10', '11', '12', '13'], 'ans': 2,
             'why': 'They do not cross, so between = 30 − 8 − 10 = 12.'},
            {'id': 'sa04', 'q': 'In a row of 20, A is 12th from the left and B is 11th from the right. How many '
                                'people are between A and B?',
             'options': ['3', '2', '0', '1'], 'ans': 3,
             'why': 'B is 20 − 11 + 1 = 10th from the left. Between positions 10 and 12 there is one person '
                    '(also 12 + 11 − 20 − 2 = 1).'},
            {'id': 'sa05', 'q': 'A, B, C, D, E and F sit around a round table, equally spaced and facing the centre. '
                                'A is opposite D. B is immediately to the left of A. C is opposite B. E is '
                                'immediately to the right of D. Who is opposite E?',
             'options': ['F', 'A', 'C', 'B'], 'ans': 0,
             'why': 'Number the seats 1 to 6 clockwise and put A at seat 1, so D is at seat 4. Left is clockwise, '
                    'so B is at seat 2 and C, opposite B, is at seat 5. Right is anticlockwise, so E is at seat 3. F '
                    'takes seat 6, which is opposite seat 3: F is opposite E.'},
            {'id': 'sa06', 'q': 'In a row facing north, X is third to the left of Y. If everyone turns to face south, '
                                'where is X with respect to Y?',
             'options': ['Third to the left', 'Third to the right', 'Fourth to the right', 'Second to the left'],
             'ans': 1,
             'why': 'Nobody moves, but facing the other way swaps left and right: X is now third to the right of Y.'},
            {'id': 'sa07', 'q': 'Ten people numbered 1 to 10 sit clockwise around a round table, equally spaced. '
                                'Who sits opposite person 3?',
             'options': ['7', '9', '8', '6'], 'ans': 2,
             'why': 'Opposite is 10 ÷ 2 = 5 places away: 3 + 5 = 8.'},
            {'id': 'sa08', 'q': 'A is taller than B, B is taller than C, D is taller than A, and E is shorter than C. '
                                'Who is in the middle by height?',
             'options': ['A', 'C', 'D', 'B'], 'ans': 3,
             'why': 'The chain is D > A > B > C > E, so B is third of five.'},
            {'id': 'sa09', 'q': 'In a queue, Amit is 10th from the front and Sunil is 25th from the back. Amit is '
                                'ahead of Sunil and there are 8 people between them. How many are in the queue?',
             'options': ['43', '42', '44', '41'], 'ans': 0,
             'why': '10 (up to Amit) + 8 (between) + 25 (Sunil to the back) = 43.'},
            {'id': 'sa10', 'q': 'P, Q, R, S and T sit in a row facing north. R is in the middle, P is immediately to '
                                'the left of R, and T is at the right end. Q is not at either end. Who is at the '
                                'left end?',
             'options': ['Q', 'S', 'P', 'T'], 'ans': 1,
             'why': 'Seats 1–5 from the left: R = 3, P = 2, T = 5. Q and S take seats 1 and 4; Q is not at an end, '
                    'so Q = 4 and S = 1.'},
            {'id': 'sa11', 'q': 'Arun is 16th from the left in a row of 40. What is his position from the right?',
             'options': ['24', '26', '25', '23'], 'ans': 2,
             'why': '40 − 16 + 1 = 25.'},
            {'id': 'sa12', 'q': 'A, B, C, D, E and F sit around a round table facing the centre. B is immediately to '
                                'the left of A, and C is immediately to the left of B. Who is second to the left of '
                                'A?',
             'options': ['B', 'E', 'D', 'C'], 'ans': 3,
             'why': 'One place to the left of A is B, and one more place in the same direction is C.'},
        ],
        'summary_hi': [
            'उत्तर की ओर मुख वाली पंक्ति में बायाँ-दायाँ आपका अपना; दक्षिण की ओर मुख हो तो उल्टा।',
            'केन्द्र की ओर मुख करके गोल मेज़ पर बायाँ = दक्षिणावर्त (clockwise), दायाँ = वामावर्त।',
            'ऊपर से क्रम + नीचे से क्रम − 1 = कुल संख्या।',
            'n लोगों के गोले में आमने-सामने वाला n/2 स्थान दूर होता है।',
            'पहले निश्चित संकेत (छोर, बीच, ठीक बगल में), फिर पड़ोसी, अंत में "नहीं" वाले संकेत।',
        ],
    },
    {
        'slug': 'venn-diagrams',
        'name': 'Venn Diagrams',
        'name_hi': 'वेन आरेख',
        'tutorial': '',
        'h1': 'SSC CGL Venn Diagrams: Logical Diagrams, Set Counting and 12 Questions',
        'title': 'SSC CGL Venn Diagrams: Rules and 12 Questions',
        'meta': 'SSC CGL Venn diagram practice: choosing the right diagram for three classes, counting with two '
                'and three sets, "only" and "neither", with 12 questions.',
        'why': 'Venn diagrams are a named topic in the SSC CGL reasoning syllabus. Questions either ask which '
               'diagram shows how three classes are related, or ask you to count people in a region of two or '
               'three overlapping sets.',
        'must_know': [
            'Three ways two classes can relate: one inside the other (all dogs are animals), overlapping (some '
            'doctors are women), or separate (no cat is a fish).',
            'For two sets: n(A or B) = n(A) + n(B) − n(A and B).',
            'Only A = n(A) − n(A and B). Neither = total − n(A or B).',
            'For three sets: n(A or B or C) = A + B + C − (A and B) − (B and C) − (C and A) + (A and B and C).',
            'In a region question, a region belongs to every shape it is inside and to none of the shapes it is '
            'outside. Read each shape\'s label before you count.',
        ],
        'shortcuts': [
            'Exactly one of two = n(A) + n(B) − 2 × n(A and B).',
            'Fill a three-set diagram from the centre outward: the "all three" region first, then the pairs, then '
            'the "only" regions.',
            'For the logical diagram, test each pair of classes separately (inside, overlap or separate), then pick '
            'the figure that matches all three pairs.',
        ],
        'traps': [
            'Adding the two sets without subtracting the overlap, which counts the overlap twice.',
            'Answering "A" when the question asks for "only A".',
            'Choosing overlapping circles for "all X are Y"; that needs one circle inside the other.',
        ],
        'examples': [
            ('In a group of 60 people, 35 like tea, 30 like coffee and 12 like both. How many like neither?',
             ['Tea or coffee = 35 + 30 − 12 = 53.',
              'Neither = 60 − 53 = 7.']),
            ('Which diagram best shows Mothers, Women and Doctors?',
             ['Every mother is a woman, so Mothers sits inside Women.',
              'Some women and some mothers are doctors, and some doctors are men, so Doctors overlaps both.']),
        ],
        'questions': [
            {'id': 'vd01', 'q': 'In a class of 50, 30 play cricket, 25 play football and 10 play both. How many '
                                'play at least one of the two?',
             'options': ['55', '45', '40', '35'], 'ans': 1,
             'why': '30 + 25 − 10 = 45.'},
            {'id': 'vd02', 'q': 'Of 80 people, 45 read a Hindi newspaper, 40 read an English one and 15 read both. '
                                'How many read neither?',
             'options': ['10', '15', '5', '20'], 'ans': 0,
             'why': 'At least one = 45 + 40 − 15 = 70, so neither = 80 − 70 = 10.'},
            {'id': 'vd03', 'q': 'Of 100 students, 60 passed Maths, 50 passed Science and 30 passed both. How many '
                                'passed only Maths?',
             'options': ['60', '20', '30', '40'], 'ans': 2,
             'why': 'Only Maths = 60 − 30 = 30.'},
            {'id': 'vd04', 'q': 'Which diagram best shows Animals, Dogs and Cats?',
             'options': ['Three overlapping circles', 'Three separate circles',
                         'One circle inside another inside a third', 'Two separate circles inside a larger circle'],
             'ans': 3,
             'why': 'Dogs and cats are both animals but no dog is a cat: two separate circles inside Animals.'},
            {'id': 'vd05', 'q': 'Which diagram best shows Indians, Doctors and Women?',
             'options': ['Three overlapping circles', 'Two separate circles inside a larger circle',
                         'Three separate circles', 'One circle inside another inside a third'], 'ans': 0,
             'why': 'Some Indians are doctors, some are women, some doctors are women, and each class has members '
                    'outside the others: three overlapping circles.'},
            {'id': 'vd06', 'q': 'Which diagram best shows India, Rajasthan and Jaipur?',
             'options': ['Three separate circles', 'One circle inside another inside a third',
                         'Three overlapping circles', 'Two overlapping circles inside a larger circle'], 'ans': 1,
             'why': 'Jaipur is in Rajasthan, which is in India: one circle inside another inside a third.'},
            {'id': 'vd07', 'q': '40 people like tea, 35 like coffee and 15 like both. How many like exactly one of '
                                'the two?',
             'options': ['60', '75', '45', '30'], 'ans': 2,
             'why': 'Exactly one = 40 + 35 − 2 × 15 = 45. (Only tea 25 + only coffee 20.)'},
            {'id': 'vd08', 'q': 'Which diagram best shows Fish, Birds and Trees?',
             'options': ['Three overlapping circles', 'One circle inside another inside a third',
                         'Two separate circles inside a larger circle', 'Three separate circles'], 'ans': 3,
             'why': 'No member of any one class belongs to another: three separate circles.'},
            {'id': 'vd09', 'q': 'In a survey of 100 people, 50 like A, 40 like B and 30 like C; 15 like A and B, 10 '
                                'like B and C, 12 like C and A, and 5 like all three. How many like none of them?',
             'options': ['12', '88', '7', '17'], 'ans': 0,
             'why': 'At least one = 50 + 40 + 30 − 15 − 10 − 12 + 5 = 88, so none = 100 − 88 = 12.'},
            {'id': 'vd10', 'q': '70 people speak Hindi or English or both. 50 speak Hindi and 35 speak English. How '
                                'many speak both?',
             'options': ['20', '15', '10', '25'], 'ans': 1,
             'why': '70 = 50 + 35 − both, so both = 15.'},
            {'id': 'vd11', 'q': 'Which diagram best shows the Sun, Planets and the Earth?',
             'options': ['Three separate circles', 'Three overlapping circles',
                         'One circle inside another, and a separate third circle',
                         'One circle inside another inside a third'], 'ans': 2,
             'why': 'The Earth is a planet (one circle inside another). The Sun is a star, not a planet, so it is '
                    'a separate circle.'},
            {'id': 'vd12', 'q': 'In a group, 25 people can only swim, 15 can only cycle, 10 can do both and 5 can do '
                                'neither. How many are in the group?',
             'options': ['50', '40', '45', '55'], 'ans': 3,
             'why': '25 + 15 + 10 + 5 = 55. The "only" figures already exclude the overlap, so just add the four '
                    'regions.'},
        ],
        'summary_hi': [
            'दो वर्गों के तीन संबंध: एक दूसरे के अंदर, आंशिक रूप से साझा, या पूरी तरह अलग।',
            'n(A या B) = n(A) + n(B) − n(A और B)।',
            'केवल A = n(A) − n(A और B); कोई नहीं = कुल − n(A या B)।',
            'ठीक एक = n(A) + n(B) − 2 × n(A और B)।',
            'तीन समुच्चय: A + B + C − (AB) − (BC) − (CA) + (ABC)।',
        ],
    },
]

TOPICS_BY_SLUG = {t['slug']: t for t in TOPICS}
