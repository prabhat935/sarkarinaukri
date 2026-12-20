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
        ('Venn diagrams', None, None, ''),
        ('Critical thinking, judgment and decision making', None, None, ''),
    ]),
    ('Problem solving and relationships', [
        ('Relationship concepts (such as family relations)', None, 'blood-relations-reasoning-practice', ''),
        ('Arithmetical reasoning, problem solving and trends', None, None, ''),
        ('Seating and ordering puzzles', None, 'seating-arrangement-puzzles-reasoning-practice', ''),
    ]),
    ('Visual and spatial', [
        ('Space orientation and space visualisation', None, 'direction-sense-reasoning-practice', ''),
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
]

TOPICS_BY_SLUG = {t['slug']: t for t in TOPICS}
