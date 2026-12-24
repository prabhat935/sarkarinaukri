"""
SSC CGL Quantitative Aptitude practice (pilot).

The syllabus tree follows the Notice of Combined Graduate Level Examination,
2026 (ssc.gov.in, uploaded 21.05.2026): para 13.10.3 (Tier-I Quantitative
Aptitude) and para 13.11.1 (Tier-II Mathematical Abilities). Exam pattern
figures come from paras 13.8 and 13.9 of the same notice.

Topics with a 'page' have a practice page here; others link to the existing
tutorial article (by slug) or are listed as plain syllabus text. All
questions, worked examples and explanations are written for this site.
Question ids are permanent: browsers store progress against them, so never
reuse or renumber an id.
"""

NOTICE = {
    'name': 'Notice of Combined Graduate Level Examination, 2026',
    'date': '21 May 2026',
    'url': 'https://ssc.gov.in/home/notice-board',
}

PATTERN = [
    ('Tier-I', 'Quantitative Aptitude', '25 questions, 50 marks',
     'One hour for all four subjects, with a 15-minute timer for each subject',
     '0.50 mark cut for each wrong answer', '10th standard level, in Hindi and English'),
    ('Tier-II, Paper-I', 'Mathematical Abilities (Section-I, Part A)', '30 questions, 3 marks each',
     'One hour for Section-I, with a 30-minute timer each for maths and reasoning',
     '1 mark cut for each wrong answer', 'In Hindi and English'),
]

# Syllabus groups in the order of para 13.11.1 of the notice.
# Each item: (label, topic page slug or None, tutorial article slug or None, note)
SYLLABUS = [
    ('Number systems', [
        ('Computation of whole numbers, decimals and fractions', 'number-system',
         'number-system-hcf-lcm-government-exams-practice', ''),
        ('Relationship between numbers', 'number-system', 'number-system-hcf-lcm-government-exams-practice', ''),
    ]),
    ('Arithmetic', [
        ('Percentage', 'percentage', 'percentages-government-exams-practice', ''),
        ('Ratio and proportion', 'ratio-proportion', 'ratio-proportion-government-exams-practice', ''),
        ('Square roots', None, None, ''),
        ('Averages', 'averages', 'average-government-exams-practice', ''),
        ('Interest (simple and compound)', 'interest', 'simple-compound-interest-government-exams', ''),
        ('Profit and loss', 'profit-loss-discount', 'profit-loss-discount-government-exams-practice', ''),
        ('Discount', 'profit-loss-discount', 'profit-loss-discount-government-exams-practice', ''),
        ('Partnership business', 'ratio-proportion', 'ratio-proportion-government-exams-practice', ''),
        ('Mixture and alligation', None, 'mixture-alligation-government-exams-practice', ''),
        ('Time and distance', 'time-distance', 'time-speed-distance-government-exams-practice', ''),
        ('Time and work', 'time-work', 'time-and-work-government-exams-practice', ''),
    ]),
    ('Algebra', [
        ('Basic algebraic identities of school algebra and elementary surds', 'algebra',
         'algebra-identities-government-exams-practice', ''),
        ('Graphs of linear equations', None, None, ''),
    ]),
    ('Geometry', [
        ('Triangle and its various kinds of centres', 'geometry', 'geometry-trigonometry-government-exams-practice', ''),
        ('Congruence and similarity of triangles', 'geometry', 'geometry-trigonometry-government-exams-practice', ''),
        ('Circle: chords, tangents, angles subtended by chords, common tangents', 'geometry',
         'geometry-trigonometry-government-exams-practice', ''),
    ]),
    ('Mensuration', [
        ('Triangle, quadrilaterals, regular polygons, circle', 'mensuration', 'mensuration-2d-3d-government-exams-practice', ''),
        ('Prism, cone, cylinder, sphere, hemisphere, cuboid, pyramid', 'mensuration',
         'mensuration-2d-3d-government-exams-practice', ''),
    ]),
    ('Trigonometry', [
        ('Trigonometric ratios, degree and radian measures', 'trigonometry', 'geometry-trigonometry-government-exams-practice', ''),
        ('Standard identities and complementary angles', 'trigonometry', 'geometry-trigonometry-government-exams-practice', ''),
        ('Heights and distances', 'trigonometry', 'geometry-trigonometry-government-exams-practice', ''),
    ]),
    ('Statistics and data', [
        ('Histogram, frequency polygon, bar diagram and pie chart', 'statistics', None, ''),
        ('Mean, median, mode, standard deviation', 'statistics', None, 'Tier-II only'),
        ('Simple probability', 'statistics', None, 'Tier-II only'),
    ]),
]

TOPICS = [
    {
        'slug': 'number-system',
        'name': 'Number System',
        'name_hi': 'संख्या पद्धति',
        'tutorial': 'number-system-hcf-lcm-government-exams-practice',
        'h1': 'SSC CGL Number System Practice: Divisibility, HCF, LCM, Remainders and 12 Questions',
        'title': 'SSC CGL Number System: 12 Practice Questions',
        'meta': 'SSC CGL number system practice: divisibility rules, HCF and LCM, remainders, unit digits and '
                'number of factors, with 12 questions and explanations.',
        'why': 'Number systems open the SSC CGL maths syllabus: computation with whole numbers, decimals and '
               'fractions, and the relationship between numbers. These rules also speed up every other chapter, '
               'so it is the right place to start.',
        'must_know': [
            'Divisibility: by 3 or 9 if the digit sum is divisible by 3 or 9; by 4 if the last two digits are; by '
            '8 if the last three digits are; by 11 if the difference between the sums of alternate digits is 0 or '
            'a multiple of 11.',
            'HCF is the largest number that divides all the given numbers; LCM is the smallest number all of them '
            'divide. For two numbers, HCF × LCM = the product of the numbers.',
            'Unit digits repeat in cycles: 2, 3, 7 and 8 repeat every 4 powers; 4 and 9 every 2; 0, 1, 5 and 6 '
            'never change. Divide the power by 4 and use the remainder (a remainder of 0 means the 4th term).',
            'If N = p^a × q^b × r^c (p, q, r prime), N has (a + 1)(b + 1)(c + 1) factors.',
            'Sum of the first n natural numbers = n(n + 1) ÷ 2.',
        ],
        'shortcuts': [
            '"Largest number that divides x and y leaving remainder r" = HCF of (x − r) and (y − r).',
            '"Smallest number that leaves remainder r when divided by a, b and c" = LCM(a, b, c) + r.',
            'For remainders of powers, find the cycle of remainders: 2¹, 2², 2³ ÷ 7 leave 2, 4, 1 and then repeat.',
        ],
        'traps': [
            'Mixing up HCF and LCM: "largest that divides" is HCF; "smallest that is divisible by" is LCM.',
            'Using HCF × LCM = product for three numbers. It holds only for two.',
            'Taking the remainder 0 in a unit-digit cycle as the first term instead of the last.',
        ],
        'examples': [
            ('Three bells ring at intervals of 12, 15 and 20 minutes. They ring together at 9:00 am. When will '
             'they next ring together?',
             ['They ring together after a time that all three intervals divide, so find LCM(12, 15, 20).',
              '12 = 2² × 3, 15 = 3 × 5, 20 = 2² × 5, so the LCM = 2² × 3 × 5 = 60 minutes.',
              'They ring together again at 10:00 am.']),
            ('What is the unit digit of 3⁵⁰?',
             ['Powers of 3 end in 3, 9, 7, 1 and then repeat every 4.',
              '50 ÷ 4 leaves remainder 2, so take the second term of the cycle.',
              'The unit digit is 9.']),
        ],
        'questions': [
            {'id': 'ns01', 'q': 'What is the HCF of 36 and 84?',
             'options': ['12', '6', '18', '24'], 'ans': 0,
             'why': '36 = 2² × 3² and 84 = 2² × 3 × 7. Common factors: 2² × 3 = 12.'},
            {'id': 'ns02', 'q': 'What is the LCM of 12, 18 and 30?',
             'options': ['90', '180', '360', '120'], 'ans': 1,
             'why': '12 = 2² × 3, 18 = 2 × 3², 30 = 2 × 3 × 5. Take the highest powers: 2² × 3² × 5 = 180.'},
            {'id': 'ns03', 'q': 'What is the unit digit of 7²³?',
             'options': ['7', '9', '3', '1'], 'ans': 2,
             'why': 'Powers of 7 end in 7, 9, 3, 1, repeating every 4. 23 ÷ 4 leaves 3, so the unit digit is the '
                    'third term, 3.'},
            {'id': 'ns04', 'q': 'Which of these numbers is divisible by 11?',
             'options': ['3,452', '5,823', '4,107', '2,849'], 'ans': 3,
             'why': 'For 2,849: (2 + 4) − (8 + 9) = 6 − 17 = −11, a multiple of 11. The others give 2, −4 and −4.'},
            {'id': 'ns05', 'q': 'What is the remainder when 2¹⁰ is divided by 7?',
             'options': ['2', '4', '1', '3'], 'ans': 0,
             'why': '2¹, 2², 2³ leave 2, 4, 1 on division by 7, and the cycle repeats every 3. 10 ÷ 3 leaves 1, '
                    'so the remainder is 2. Check: 1,024 = 7 × 146 + 2.'},
            {'id': 'ns06', 'q': 'What is the smallest number that leaves a remainder of 3 when divided by 6, 8 or 12?',
             'options': ['24', '27', '51', '30'], 'ans': 1,
             'why': 'LCM(6, 8, 12) = 24, and adding the remainder gives 24 + 3 = 27.'},
            {'id': 'ns07', 'q': 'How many factors does 72 have?',
             'options': ['10', '8', '12', '6'], 'ans': 2,
             'why': '72 = 2³ × 3², so it has (3 + 1)(2 + 1) = 12 factors.'},
            {'id': 'ns08', 'q': 'The HCF of two numbers is 12 and their LCM is 144. If one number is 36, what is the '
                                'other?',
             'options': ['24', '72', '60', '48'], 'ans': 3,
             'why': 'HCF × LCM = product: 12 × 144 = 1,728, and 1,728 ÷ 36 = 48.'},
            {'id': 'ns09', 'q': 'What is the largest number that divides 245 and 1,029 leaving a remainder of 5 in '
                                'each case?',
             'options': ['16', '8', '32', '24'], 'ans': 0,
             'why': 'Take away the remainder: 240 and 1,024. 240 = 2⁴ × 15 and 1,024 = 2¹⁰, so the HCF is 2⁴ = 16.'},
            {'id': 'ns10', 'q': 'If the three-digit number 5x7 is divisible by 9, what is the digit x?',
             'options': ['3', '6', '9', '0'], 'ans': 1,
             'why': 'The digit sum 5 + x + 7 = 12 + x must be a multiple of 9. With x a single digit, x = 6.'},
            {'id': 'ns11', 'q': 'What is the sum of the first 20 natural numbers?',
             'options': ['200', '220', '210', '190'], 'ans': 2,
             'why': 'n(n + 1) ÷ 2 = 20 × 21 ÷ 2 = 210.'},
            {'id': 'ns12', 'q': 'What is the unit digit of 13⁴ × 18³?',
             'options': ['4', '6', '8', '2'], 'ans': 3,
             'why': 'Only unit digits matter. 3⁴ ends in 1 and 8³ = 512 ends in 2, so the product ends in 1 × 2 = 2.'},
        ],
        'summary_hi': [
            'विभाज्यता: 3 या 9 – अंकों का योग; 4 – अंतिम दो अंक; 11 – एकांतर अंकों के योग का अंतर 0 या 11 का गुणज।',
            'दो संख्याओं के लिए HCF × LCM = संख्याओं का गुणनफल।',
            'इकाई अंक का चक्र: 2, 3, 7, 8 – हर 4 घात पर दोहराता है; घात को 4 से भाग दें।',
            'N = p^a × q^b हो तो गुणनखंडों की संख्या (a + 1)(b + 1)।',
            'शेष r छोड़ने वाली सबसे बड़ी संख्या = (x − r) और (y − r) का HCF; सबसे छोटी संख्या = LCM + r।',
        ],
    },
    {
        'slug': 'percentage',
        'name': 'Percentage',
        'name_hi': 'प्रतिशत',
        'tutorial': 'percentages-government-exams-practice',
        'h1': 'SSC CGL Percentage Practice: Rules, Shortcuts, Traps and 13 Questions',
        'title': 'SSC CGL Percentage: Rules and 13 Practice Questions',
        'meta': 'SSC CGL percentage practice: must-know rules, fraction shortcuts, common traps and 13 exam-level '
                'questions with instant answers and explanations.',
        'why': 'Percentage is named on its own in the SSC CGL syllabus, and it is also the working underneath '
               'profit and loss, discount, interest, population growth and pie-chart questions. Speed here '
               'saves time across the whole maths section.',
        'must_know': [
            'x% of y = x × y ÷ 100, and x% of y is always equal to y% of x (8% of 50 = 50% of 8 = 4).',
            'To find what percent A is of B: A ÷ B × 100. The number after "of" always goes at the bottom.',
            'An increase of r% means multiply by (100 + r) ÷ 100; a decrease of r% means multiply by (100 − r) ÷ 100.',
            'Two changes one after another (a% then b%) give a net change of a + b + ab ÷ 100. Use minus signs '
            'for decreases.',
            'If A is r% more than B, then B is r ÷ (100 + r) × 100 percent less than A, not r% less.',
        ],
        'shortcuts': [
            'Learn these fractions by heart: 1/8 = 12.5%, 1/6 = 16⅔%, 1/7 ≈ 14.28%, 1/9 ≈ 11.11%, '
            '1/11 ≈ 9.09%, 1/12 = 8⅓%, 3/8 = 37.5%, 5/8 = 62.5%.',
            'Price up by r% and you want the same spending? Cut use by r ÷ (100 + r) × 100 percent. '
            'For 25% up, that is 25/125 = 20%.',
            'For "x% of a number is N", find 1% first (N ÷ x), then multiply by whatever percent is asked.',
        ],
        'traps': [
            'Adding percentages that apply to different bases. A 20% rise followed by a 20% fall is not zero: '
            'it is a 4% fall, because the fall is on the bigger amount.',
            'Mixing units. "What percent of 2.5 kg is 150 g?" needs both in grams first.',
            'Answering the wrong question. Many questions ask for the passing marks or the losing candidate\'s '
            'votes after you have found the total. Read the last line again before choosing.',
        ],
        'examples': [
            ('A shopkeeper\'s sales rose 25% in March and fell 20% in April. What is the overall change from '
             'February to April?',
             ['Use the successive change rule: a = +25, b = −20.',
              'Net change = 25 − 20 + (25 × −20) ÷ 100 = 5 − 5 = 0.',
              'Sales are back where they started: no overall change. A useful pair to remember: +25% and −20% '
              'cancel out, because 5/4 × 4/5 = 1.']),
            ('In a class, 45% of the students are girls. There are 22 more boys than girls. How many students '
             'are there?',
             ['Boys are 100 − 45 = 55%, so the gap between boys and girls is 10% of the class.',
              '10% of the class = 22, so the whole class = 220.',
              'Check: girls = 45% of 220 = 99, boys = 121, and 121 − 99 = 22. When people or coins are '
              'counted, the answer must be a whole number; if it is not, recheck your working.']),
        ],
        'questions': [
            {'id': 'pc01', 'q': 'A number is first increased by 20% and then decreased by 20%. What is the net change?',
             'options': ['No change', '4% decrease', '4% increase', '2% decrease'], 'ans': 1,
             'why': 'Net = 20 − 20 + (20 × −20) ÷ 100 = −4. The fall is taken on the bigger amount, so the result '
                    'is a 4% decrease.'},
            {'id': 'pc02', 'q': 'A\'s salary is 25% more than B\'s. By what percent is B\'s salary less than A\'s?',
             'options': ['25%', '22.5%', '20%', '15%'], 'ans': 2,
             'why': 'Take B = 100, so A = 125. B is 25 less than A, and 25 ÷ 125 × 100 = 20%.'},
            {'id': 'pc03', 'q': 'The price of sugar goes up by 20%. By how much must a family cut its use of sugar '
                                'so that its spending on sugar does not change?',
             'options': ['20%', '16⅔%', '18%', '15%'], 'ans': 1,
             'why': 'Cut = 20 ÷ (100 + 20) × 100 = 20/120 × 100 = 16⅔%.'},
            {'id': 'pc04', 'q': '40% of a number is 96. What is 65% of the same number?',
             'options': ['144', '150', '162', '156'], 'ans': 3,
             'why': '1% = 96 ÷ 40 = 2.4, so 65% = 2.4 × 65 = 156. No need to find the number (240) itself.'},
            {'id': 'pc05', 'q': 'A town has 50,000 people. The population grows by 10% in the first year and 8% in '
                                'the second year. What is it after two years?',
             'options': ['59,400', '59,000', '59,600', '58,800'], 'ans': 0,
             'why': '50,000 × 1.10 = 55,000, then 55,000 × 1.08 = 59,400. The second rise is on 55,000, not on '
                    '50,000.'},
            {'id': 'pc06', 'q': 'A candidate needs 36% to pass. She scores 153 marks and fails by 27 marks. What are '
                                'the maximum marks?',
             'options': ['450', '480', '500', '540'], 'ans': 2,
             'why': 'Pass mark = 153 + 27 = 180. So 36% of the maximum is 180, and the maximum is 180 ÷ 0.36 = 500.'},
            {'id': 'pc07', 'q': 'Two successive increases of 10% and 20% are equal to a single increase of:',
             'options': ['30%', '32%', '31%', '33%'], 'ans': 1,
             'why': '10 + 20 + (10 × 20) ÷ 100 = 30 + 2 = 32%.'},
            {'id': 'pc08', 'q': 'In an election between two candidates, the winner gets 58% of the valid votes and '
                                'wins by 2,400 votes. How many valid votes were cast?',
             'options': ['12,000', '14,000', '18,000', '15,000'], 'ans': 3,
             'why': 'The loser gets 42%, so the winning margin is 58 − 42 = 16% of the votes. 16% = 2,400, so '
                    '100% = 15,000.'},
            {'id': 'pc09', 'q': 'The length of a rectangle is increased by 20% and its breadth is decreased by 10%. '
                                'What happens to its area?',
             'options': ['8% increase', '10% increase', '2% decrease', '8% decrease'], 'ans': 0,
             'why': 'Area = length × breadth, so use the successive rule: 20 − 10 + (20 × −10) ÷ 100 = 10 − 2 = '
                    '+8%.'},
            {'id': 'pc10', 'q': 'What percent of 2.5 kg is 150 g?',
             'options': ['0.6%', '1.5%', '6%', '60%'], 'ans': 2,
             'why': '2.5 kg = 2,500 g. Then 150 ÷ 2,500 × 100 = 6%.'},
            {'id': 'pc11', 'q': 'After spending 75% of his monthly salary, a man saves ₹6,500. What is his salary?',
             'options': ['₹24,000', '₹26,000', '₹25,000', '₹28,000'], 'ans': 1,
             'why': 'He saves 25%, so 25% = 6,500 and 100% = 6,500 × 4 = ₹26,000.'},
            {'id': 'pc12', 'q': 'Fresh grapes contain 90% water and dry grapes contain 20% water. How much dry grapes '
                                'can be made from 40 kg of fresh grapes?',
             'options': ['4 kg', '8 kg', '5 kg', '10 kg'], 'ans': 2,
             'why': 'Only the water dries off. The solid part of 40 kg fresh grapes is 10% = 4 kg. In dry grapes '
                    'that 4 kg is 80% of the weight, so the dry weight is 4 ÷ 0.8 = 5 kg.'},
            {'id': 'pc13', 'q': 'A\'s marks are 20% more than B\'s, and B\'s marks are 20% less than C\'s. A\'s marks '
                                'are what percent of C\'s?',
             'options': ['100%', '104%', '98%', '96%'], 'ans': 3,
             'why': 'Take C = 100. B = 80, and A = 80 × 1.2 = 96. So A is 96% of C.'},
        ],
        'summary_hi': [
            'x% का y = x × y ÷ 100; यह हमेशा y% के x के बराबर होता है।',
            'लगातार दो बदलाव a% और b%: कुल बदलाव = a + b + ab ÷ 100 (कमी के लिए ऋण चिह्न)।',
            'A अगर B से r% ज़्यादा है, तो B, A से r ÷ (100 + r) × 100 प्रतिशत कम है।',
            'कीमत r% बढ़े और खर्च वही रखना हो, तो खपत r ÷ (100 + r) × 100 प्रतिशत घटाएं।',
            'सावधानी: इकाई एक जैसी करें (kg और g) और प्रश्न की आखिरी पंक्ति दोबारा पढ़ें।',
        ],
    },
    {
        'slug': 'profit-loss-discount',
        'name': 'Profit, Loss and Discount',
        'name_hi': 'लाभ, हानि और छूट',
        'tutorial': 'profit-loss-discount-government-exams-practice',
        'h1': 'SSC CGL Profit, Loss and Discount Practice: Rules, Traps and 12 Questions',
        'title': 'SSC CGL Profit and Loss: 12 Practice Questions',
        'meta': 'SSC CGL profit, loss and discount practice: CP, SP and MP rules, successive discounts, false weights '
                'and 12 exam-level questions with explanations.',
        'why': 'Profit and loss and discount are both listed in the SSC CGL syllabus, and they are really '
               'percentage questions with a story around them. The key habit is knowing which price each '
               'percentage is taken on.',
        'must_know': [
            'Profit % and loss % are always on the cost price (CP), unless the question clearly says otherwise.',
            'Discount % is always on the marked price (MP). Selling price (SP) = MP × (100 − discount) ÷ 100.',
            'SP = CP × (100 + profit%) ÷ 100, and SP = CP × (100 − loss%) ÷ 100.',
            'Successive discounts of a% and b% equal a single discount of a + b − ab ÷ 100.',
            'If an item is marked m% above CP and sold at d% discount, profit % = m − d − md ÷ 100.',
        ],
        'shortcuts': [
            'Two items sold at the same price, one at r% profit and one at r% loss, always give an overall loss '
            'of r² ÷ 100 percent.',
            'If the CP of x articles equals the SP of y articles, profit % = (x − y) ÷ y × 100.',
            'A dealer who sells at cost price but gives only G grams for every 1,000 grams gains '
            '(1,000 − G) ÷ G × 100 percent.',
        ],
        'traps': [
            'Taking profit on the selling price. A 20% profit on CP is only 16⅔% of the SP.',
            'Adding successive discounts. 20% and 10% off is 28% off, not 30%.',
            'Forgetting extra costs. Transport or repair money paid by the seller is part of the CP.',
        ],
        'examples': [
            ('A trader marks his goods 50% above cost and allows two successive discounts of 20% and 10%. Does '
             'he gain or lose, and by how much?',
             ['Single discount = 20 + 10 − (20 × 10) ÷ 100 = 28%.',
              'Profit % = 50 − 28 − (50 × 28) ÷ 100 = 22 − 14 = 8%.',
              'Check with CP = 100: MP = 150, after 20% off = 120, after 10% off = 108. Profit 8%.']),
            ('A man sells a watch for ₹1,710 at a loss of 10%. At what price should he sell it to gain 15%?',
             ['SP at 10% loss is 90% of CP, so CP = 1,710 ÷ 0.9 = ₹1,900.',
              'For a 15% gain, SP = 1,900 × 1.15 = ₹2,185.',
              'Faster: new SP = 1,710 × 115 ÷ 90 = ₹2,185, without finding the CP.']),
        ],
        'questions': [
            {'id': 'pl01', 'q': 'An article bought for ₹800 is sold for ₹920. What is the profit percent?',
             'options': ['12%', '15%', '13.5%', '20%'], 'ans': 1,
             'why': 'Profit = 920 − 800 = 120. Profit % = 120 ÷ 800 × 100 = 15%.'},
            {'id': 'pl02', 'q': 'A shopkeeper sells a fan at a 10% loss for ₹540. At what price should he sell it to '
                                'make a 10% profit?',
             'options': ['₹594', '₹640', '₹660', '₹650'], 'ans': 2,
             'why': 'CP = 540 ÷ 0.9 = 600. For 10% profit, SP = 600 × 1.1 = ₹660.'},
            {'id': 'pl03', 'q': 'The marked price of a jacket is ₹1,200. Two successive discounts of 20% and 10% are '
                                'given. What is the selling price?',
             'options': ['₹840', '₹864', '₹880', '₹900'], 'ans': 1,
             'why': '1,200 × 0.8 = 960, then 960 × 0.9 = ₹864. Not 1,200 × 0.7 = 840: the discounts are applied '
                    'one after the other.'},
            {'id': 'pl04', 'q': 'A shopkeeper marks his goods 40% above cost price and gives a 25% discount. What is '
                                'his profit percent?',
             'options': ['15%', '10%', '12.5%', '5%'], 'ans': 3,
             'why': 'Take CP = 100. MP = 140, SP = 140 × 0.75 = 105. Profit = 5%. Or: 40 − 25 − (40 × 25) ÷ 100 '
                    '= 15 − 10 = 5%.'},
            {'id': 'pl05', 'q': 'A dealer claims to sell rice at cost price but uses a 900 g weight in place of '
                                '1 kg. What is his gain percent?',
             'options': ['10%', '9 1/11%', '11 1/9%', '12.5%'], 'ans': 2,
             'why': 'He gives 900 g and is paid for 1,000 g. Gain = 100 ÷ 900 × 100 = 11 1/9%. The gain is on '
                    'what he actually gives (900 g), not on 1,000 g.'},
            {'id': 'pl06', 'q': 'The cost price of 15 pens equals the selling price of 12 pens. What is the profit '
                                'percent?',
             'options': ['20%', '30%', '15%', '25%'], 'ans': 3,
             'why': 'Profit % = (15 − 12) ÷ 12 × 100 = 25%. Divide by 12, the number sold, not by 15.'},
            {'id': 'pl07', 'q': 'Two phones are sold for ₹9,900 each, one at 10% profit and the other at 10% loss. '
                                'What is the overall result?',
             'options': ['No profit, no loss', '1% profit', '1% loss', '2% loss'], 'ans': 2,
             'why': 'Same SP, same r% profit and loss: overall loss = 10² ÷ 100 = 1%. Check: CPs are 9,000 and '
                    '11,000, total 20,000; total SP 19,800; loss 200 = 1%.'},
            {'id': 'pl08', 'q': 'Selling an article for ₹1,250 gives the same profit as the loss made when it is sold '
                                'for ₹950. What is its cost price?',
             'options': ['₹1,050', '₹1,150', '₹1,000', '₹1,100'], 'ans': 3,
             'why': 'Profit = loss means CP is exactly halfway: (1,250 + 950) ÷ 2 = ₹1,100.'},
            {'id': 'pl09', 'q': 'Successive discounts of 30% and 20% are equal to a single discount of:',
             'options': ['44%', '50%', '46%', '42%'], 'ans': 0,
             'why': '30 + 20 − (30 × 20) ÷ 100 = 50 − 6 = 44%.'},
            {'id': 'pl10', 'q': 'A retailer buys a book at 20% below its printed price and sells it at the printed '
                                'price. What is his profit percent?',
             'options': ['20%', '25%', '16⅔%', '30%'], 'ans': 1,
             'why': 'Printed price 100, CP 80, SP 100. Profit = 20 on a CP of 80 = 25%.'},
            {'id': 'pl11', 'q': 'An article marked at ₹650 is sold for ₹520. What is the rate of discount?',
             'options': ['25%', '18%', '20%', '22%'], 'ans': 2,
             'why': 'Discount = 650 − 520 = 130. Discount % is on the marked price: 130 ÷ 650 × 100 = 20%.'},
            {'id': 'pl12', 'q': 'A profit of 20% on the cost price is what percent of the selling price?',
             'options': ['16⅔%', '20%', '25%', '18%'], 'ans': 0,
             'why': 'CP 100, profit 20, SP 120. As a share of SP: 20 ÷ 120 × 100 = 16⅔%.'},
        ],
        'summary_hi': [
            'लाभ और हानि प्रतिशत क्रय मूल्य (CP) पर; छूट प्रतिशत अंकित मूल्य (MP) पर।',
            'लगातार छूट a% और b% = एकल छूट a + b − ab ÷ 100 (20% और 10% = 28%, 30% नहीं)।',
            'MP, CP से m% ऊपर और छूट d%: लाभ % = m − d − md ÷ 100।',
            'एक ही कीमत पर r% लाभ और r% हानि: कुल हानि r² ÷ 100 प्रतिशत।',
            'झूठा तौल: 1000 g की जगह G g देने पर लाभ = (1000 − G) ÷ G × 100 प्रतिशत।',
        ],
    },
    {
        'slug': 'ratio-proportion',
        'name': 'Ratio, Proportion and Partnership',
        'name_hi': 'अनुपात, समानुपात और साझेदारी',
        'tutorial': 'ratio-proportion-government-exams-practice',
        'h1': 'SSC CGL Ratio and Proportion Practice: Rules, Partnership and 12 Questions',
        'title': 'SSC CGL Ratio and Proportion: 12 Practice Questions',
        'meta': 'SSC CGL ratio, proportion and partnership practice: parts method, combining ratios, ages, coins '
                'and 12 exam-level questions with explanations.',
        'why': 'Ratio and proportion and partnership business are both in the SSC CGL syllabus, and the same '
               '"parts" idea solves ages, coins, incomes, mixtures and many geometry questions.',
        'must_know': [
            'Think in parts. If A : B = 3 : 5, write A = 3x and B = 5x, and the total is 8 parts.',
            'To join A : B and B : C, make the B terms equal: 2 : 3 and 4 : 5 become 8 : 12 and 12 : 15, so '
            'A : B : C = 8 : 12 : 15.',
            'In a : b = c : d, d is the fourth proportional, found as d = bc ÷ a.',
            'The mean proportional of a and b is √(ab). The third proportional of a and b is b² ÷ a.',
            'In a partnership, profit is shared in the ratio of capital × time for each partner.',
        ],
        'shortcuts': [
            'Duplicate ratio of a : b is a² : b²; sub-duplicate is √a : √b; triplicate is a³ : b³.',
            'When a number is added to both terms of a ratio, set up (ax + k) ÷ (bx + k) = new ratio and '
            'cross-multiply. It solves in one line.',
            'For coins, multiply each count by its value in rupees before adding (a 25-paise coin is ₹0.25).',
        ],
        'traps': [
            'Adding ratios across different totals. You can only combine 2 : 3 and 4 : 5 after making the '
            'common term equal.',
            'Forgetting time in partnership. ₹60,000 for 6 months earns the same share as ₹30,000 for 12 months.',
            'Answering with x. After finding x, multiply back to get the actual amount the question asks for.',
        ],
        'examples': [
            ('The ratio of the ages of A and B is 4 : 5. Eight years ago it was 2 : 3. How old is B now?',
             ['Now A = 4x and B = 5x. Eight years ago: (4x − 8) ÷ (5x − 8) = 2 ÷ 3.',
              'Cross-multiply: 12x − 24 = 10x − 16, so 2x = 8 and x = 4.',
              'B is 5 × 4 = 20 years old (A is 16). Check: eight years ago, 8 : 12 = 2 : 3.']),
            ('A starts a business with ₹45,000. After 4 months B joins with ₹60,000. Out of a year-end profit '
             'of ₹34,000, how much does B get?',
             ['A\'s share of capital × time = 45,000 × 12 = 5,40,000.',
              'B joins after 4 months, so B\'s money is in for 8 months: 60,000 × 8 = 4,80,000.',
              'Ratio = 5,40,000 : 4,80,000 = 9 : 8. B gets 8/17 of 34,000 = ₹16,000.']),
        ],
        'questions': [
            {'id': 'rp01', 'q': 'Divide ₹1,350 between Ravi and Sita in the ratio 4 : 5. What is Sita\'s share?',
             'options': ['₹600', '₹700', '₹750', '₹810'], 'ans': 2,
             'why': 'Total parts = 9. One part = 1,350 ÷ 9 = 150. Sita gets 5 × 150 = ₹750.'},
            {'id': 'rp02', 'q': 'If a : b = 2 : 3 and b : c = 4 : 5, then a : b : c is:',
             'options': ['2 : 3 : 5', '8 : 12 : 15', '8 : 12 : 10', '4 : 6 : 5'], 'ans': 1,
             'why': 'Make b equal: 2 : 3 = 8 : 12 and 4 : 5 = 12 : 15. So a : b : c = 8 : 12 : 15.'},
            {'id': 'rp03', 'q': 'What is the mean proportional between 9 and 25?',
             'options': ['17', '16', '225', '15'], 'ans': 3,
             'why': 'Mean proportional = √(9 × 25) = √225 = 15. 17 is the average, not the mean proportional.'},
            {'id': 'rp04', 'q': 'What is the fourth proportional to 4, 9 and 12?',
             'options': ['27', '24', '18', '36'], 'ans': 0,
             'why': '4 : 9 = 12 : d, so d = 9 × 12 ÷ 4 = 27.'},
            {'id': 'rp05', 'q': 'The ages of A and B are in the ratio 5 : 7. After 6 years the ratio will be 3 : 4. '
                                'What is B\'s present age?',
             'options': ['35 years', '42 years', '49 years', '28 years'], 'ans': 1,
             'why': '(5x + 6) ÷ (7x + 6) = 3 ÷ 4 gives 20x + 24 = 21x + 18, so x = 6. B = 7 × 6 = 42 years.'},
            {'id': 'rp06', 'q': 'The incomes of P and Q are in the ratio 3 : 2 and their expenses in the ratio 5 : 3. '
                                'If each saves ₹2,000, what is P\'s income?',
             'options': ['₹9,000', '₹10,000', '₹12,000', '₹15,000'], 'ans': 2,
             'why': 'Incomes 3x and 2x, expenses 5y and 3y. 3x − 5y = 2,000 and 2x − 3y = 2,000. Multiply the '
                    'first by 2 and the second by 3: 6x − 10y = 4,000 and 6x − 9y = 6,000, so y = 2,000 and '
                    'x = 4,000. P\'s income = 3 × 4,000 = ₹12,000.'},
            {'id': 'rp07', 'q': 'A bag has ₹1, 50-paise and 25-paise coins in the ratio 2 : 3 : 4. The total value '
                                'is ₹36. How many 50-paise coins are there?',
             'options': ['18', '24', '32', '16'], 'ans': 1,
             'why': 'Value in rupees: 2x × 1 + 3x × 0.5 + 4x × 0.25 = 2x + 1.5x + x = 4.5x = 36, so x = 8. '
                    '50-paise coins = 3 × 8 = 24.'},
            {'id': 'rp08', 'q': 'Two numbers are in the ratio 3 : 5. If 9 is added to each, the ratio becomes 3 : 4. '
                                'What is the sum of the numbers?',
             'options': ['32', '16', '40', '24'], 'ans': 3,
             'why': '(3x + 9) ÷ (5x + 9) = 3 ÷ 4 gives 12x + 36 = 15x + 27, so x = 3. Numbers 9 and 15, sum 24.'},
            {'id': 'rp09', 'q': 'What is the compound ratio of 2 : 3 and 9 : 8?',
             'options': ['3 : 4', '11 : 11', '4 : 3', '18 : 11'], 'ans': 0,
             'why': 'Multiply the terms: (2 × 9) : (3 × 8) = 18 : 24 = 3 : 4.'},
            {'id': 'rp10', 'q': 'A invests ₹40,000 for 12 months and B invests ₹60,000 for 6 months. Out of a profit '
                                'of ₹21,000, what is A\'s share?',
             'options': ['₹8,400', '₹10,500', '₹12,000', '₹9,000'], 'ans': 2,
             'why': 'Capital × time: A = 4,80,000, B = 3,60,000, ratio 4 : 3. A gets 4/7 × 21,000 = ₹12,000.'},
            {'id': 'rp11', 'q': 'If x : y = 3 : 4, what is (5x + 2y) : (3x + 4y)?',
             'options': ['23 : 25', '25 : 23', '19 : 25', '23 : 27'], 'ans': 0,
             'why': 'Put x = 3 and y = 4: (15 + 8) : (9 + 16) = 23 : 25.'},
            {'id': 'rp12', 'q': 'What is the sub-duplicate ratio of 49 : 64?',
             'options': ['2401 : 4096', '7 : 8', '49 : 32', '14 : 16'], 'ans': 1,
             'why': 'Sub-duplicate means square roots: √49 : √64 = 7 : 8. (14 : 16 also equals 7 : 8 in value, '
                    'but the ratio is written in its lowest terms.)'},
        ],
        'summary_hi': [
            'भागों में सोचें: A : B = 3 : 5 हो तो A = 3x, B = 5x और कुल 8 भाग।',
            'A : B और B : C जोड़ने से पहले B के पद बराबर करें।',
            'मध्यानुपाती = √(ab); चतुर्थानुपाती d = bc ÷ a; तृतीयानुपाती = b² ÷ a।',
            'साझेदारी में लाभ का बँटवारा पूँजी × समय के अनुपात में।',
            'x निकालने के बाद असली राशि निकालना न भूलें।',
        ],
    },
    {
        'slug': 'averages',
        'name': 'Averages',
        'name_hi': 'औसत',
        'tutorial': 'average-government-exams-practice',
        'h1': 'SSC CGL Averages Practice: Rules, Shortcuts, Traps and 12 Questions',
        'title': 'SSC CGL Averages: Rules and 12 Practice Questions',
        'meta': 'SSC CGL averages practice: sum and count rules, replacement and new-member shortcuts, average speed '
                'and 12 questions with explanations.',
        'why': 'Averages are named in the SSC CGL syllabus, and the same idea appears inside data interpretation, '
               'cricket-score, age and speed questions. Nearly every averages question becomes easy once you '
               'switch from averages to totals.',
        'must_know': [
            'Average = sum ÷ count, so sum = average × count. Work with sums, then divide at the end.',
            'If every value goes up by k, the average goes up by k. If every value is multiplied by k, the '
            'average is multiplied by k.',
            'For evenly spaced numbers (consecutive, consecutive odd, and so on), the average is '
            '(first + last) ÷ 2, which is also the middle number.',
            'The average of two groups is a weighted average: (n₁ × a₁ + n₂ × a₂) ÷ (n₁ + n₂), not '
            '(a₁ + a₂) ÷ 2.',
            'If equal distances are covered at speeds x and y, the average speed is 2xy ÷ (x + y).',
        ],
        'shortcuts': [
            'Replacement: when one person is replaced and the average of n people rises by d, the new person '
            'is n × d more than the person who left.',
            'Average of the first n natural numbers = (n + 1) ÷ 2; of the first n odd numbers = n; of the first '
            'n even numbers = n + 1.',
            'Assumed average: pick a round number near the values, average the differences from it, and add '
            'that back. Useful for adding five or six marks quickly.',
        ],
        'traps': [
            'Averaging two averages when the groups are of different sizes. A bigger group pulls the average '
            'towards its own value.',
            'Taking the simple average of two speeds. 40 km/h one way and 60 km/h back is 48 km/h, not 50.',
            'Forgetting that the count changes when someone joins or leaves. Recalculate the total with the new '
            'count.',
        ],
        'examples': [
            ('The average of five numbers is 24. When one number is removed, the average of the rest is 22. '
             'Which number was removed?',
             ['Sum of five numbers = 5 × 24 = 120.',
              'Sum of the remaining four = 4 × 22 = 88.',
              'Removed number = 120 − 88 = 32.']),
            ('Class A has 30 students with an average of 60 marks, and class B has 20 students with an average '
             'of 70. What is the average of all 50 students?',
             ['Totals: A = 30 × 60 = 1,800 and B = 20 × 70 = 1,400.',
              'Combined average = (1,800 + 1,400) ÷ 50 = 3,200 ÷ 50 = 64.',
              'Not 65: the larger class A pulls the average towards 60.']),
        ],
        'questions': [
            {'id': 'av01', 'q': 'What is the average of the first 25 natural numbers?',
             'options': ['12.5', '13', '12', '26'], 'ans': 1,
             'why': 'Average of 1 to n is (n + 1) ÷ 2 = 26 ÷ 2 = 13.'},
            {'id': 'av02', 'q': 'The average of 7 numbers is 18. If the number 30 is taken out, what is the average '
                                'of the remaining numbers?',
             'options': ['16', '15', '17', '14'], 'ans': 0,
             'why': 'Total = 7 × 18 = 126. Without 30 the total is 96, and 96 ÷ 6 = 16.'},
            {'id': 'av03', 'q': 'The average weight of 8 people goes up by 1.5 kg when one of them, who weighs 65 kg, '
                                'is replaced by a new person. What does the new person weigh?',
             'options': ['75 kg', '77 kg', '78 kg', '80 kg'], 'ans': 1,
             'why': 'The total rose by 8 × 1.5 = 12 kg, so the new person is 12 kg heavier than 65 kg: 77 kg.'},
            {'id': 'av04', 'q': 'A batsman scores 87 runs in his 17th innings and this raises his average by 3. What '
                                'is his average after the 17th innings?',
             'options': ['42', '36', '39', '38'], 'ans': 2,
             'why': 'Let the new average be x. Then 16(x − 3) + 87 = 17x, so 16x − 48 + 87 = 17x and x = 39. '
                    'Shortcut: 87 − 16 × 3 = 39.'},
            {'id': 'av05', 'q': 'A car goes from A to B at 40 km/h and comes back by the same road at 60 km/h. What '
                                'is its average speed for the whole journey?',
             'options': ['50 km/h', '45 km/h', '52 km/h', '48 km/h'], 'ans': 3,
             'why': 'Equal distances, so average speed = 2 × 40 × 60 ÷ (40 + 60) = 4,800 ÷ 100 = 48 km/h.'},
            {'id': 'av06', 'q': 'The average of three numbers is 28. The first is twice the second, and the second is '
                                'twice the third. What is the largest number?',
             'options': ['48', '36', '24', '42'], 'ans': 0,
             'why': 'Let the third be x: the numbers are 4x, 2x and x, total 7x = 3 × 28 = 84, so x = 12. The '
                    'largest is 4x = 48.'},
            {'id': 'av07', 'q': 'The average age of a family of five is 24 years. The youngest member is 8 years old. '
                                'What is the average age of the other four?',
             'options': ['26 years', '27 years', '28 years', '30 years'], 'ans': 2,
             'why': 'Total = 5 × 24 = 120. Without the youngest: 112 ÷ 4 = 28 years.'},
            {'id': 'av08', 'q': 'The average of 11 results is 50. The average of the first six is 49 and of the last '
                                'six is 52. What is the sixth result?',
             'options': ['50', '56', '54', '52'], 'ans': 1,
             'why': 'The sixth result is counted in both groups: 6 × 49 + 6 × 52 − 11 × 50 = 294 + 312 − 550 = 56.'},
            {'id': 'av09', 'q': 'What is the average of the first 10 even numbers?',
             'options': ['11', '10', '12', '10.5'], 'ans': 0,
             'why': 'The first n even numbers average n + 1. Check: 2 to 20 gives (2 + 20) ÷ 2 = 11.'},
            {'id': 'av10', 'q': 'A man\'s average monthly income is ₹12,000 for the first 4 months of a year and '
                                '₹15,000 for the remaining 8 months. What is his average monthly income for the year?',
             'options': ['₹13,500', '₹14,500', '₹14,000', '₹13,000'], 'ans': 2,
             'why': '(4 × 12,000 + 8 × 15,000) ÷ 12 = (48,000 + 1,20,000) ÷ 12 = ₹14,000. A weighted average, not '
                    '₹13,500.'},
            {'id': 'av11', 'q': 'The average marks of 40 students was found to be 72. Later it was noticed that a '
                                'score of 64 had been entered as 46. What is the correct average?',
             'options': ['71.55', '72.45', '72.40', '72.50'], 'ans': 1,
             'why': 'The total was 64 − 46 = 18 too low, so the average rises by 18 ÷ 40 = 0.45 to 72.45.'},
            {'id': 'av12', 'q': 'The average of five consecutive odd numbers is 61. What is the largest of them?',
             'options': ['67', '63', '69', '65'], 'ans': 3,
             'why': 'The average is the middle number, 61. The five numbers are 57, 59, 61, 63 and 65.'},
        ],
        'summary_hi': [
            'औसत = योग ÷ संख्या; पहले योग निकालें, फिर भाग दें।',
            'दो समूहों का औसत भारित होता है: (n₁a₁ + n₂a₂) ÷ (n₁ + n₂)।',
            'बराबर दूरी x और y की गति से: औसत गति = 2xy ÷ (x + y)।',
            'एक व्यक्ति बदलने पर n लोगों का औसत d बढ़े, तो नया व्यक्ति पुराने से n × d अधिक।',
            'लगातार संख्याओं का औसत = (पहली + आखिरी) ÷ 2, यानी बीच की संख्या।',
        ],
    },
    {
        'slug': 'interest',
        'name': 'Simple and Compound Interest',
        'name_hi': 'साधारण और चक्रवृद्धि ब्याज',
        'tutorial': 'simple-compound-interest-government-exams',
        'h1': 'SSC CGL Simple and Compound Interest Practice: Formulas, Traps and 12 Questions',
        'title': 'SSC CGL Interest (SI and CI): 12 Practice Questions',
        'meta': 'SSC CGL simple and compound interest practice: formulas, CI minus SI shortcuts, half-yearly rates '
                'and 12 questions with explanations.',
        'why': 'Interest (simple and compound) is in the SSC CGL syllabus. Compound interest is really successive '
               'percentage change, so the percentage rules you already know do most of the work.',
        'must_know': [
            'Simple interest (SI) = P × R × T ÷ 100, where P is the principal, R the rate per year and T the '
            'time in years. Amount = P + SI.',
            'Compound interest: Amount = P × (1 + R ÷ 100)ᵀ, and CI = Amount − P.',
            'For 2 years: CI − SI = P × (R ÷ 100)².',
            'For 3 years: CI − SI = P × (R ÷ 100)² × (3 + R ÷ 100).',
            'Compounded half-yearly: use half the rate and twice the number of periods.',
        ],
        'shortcuts': [
            'CI for 2 years at R% is (2R + R² ÷ 100) percent of the principal. At 10% that is 21%.',
            'A sum doubles at simple interest in T years when R = 100 ÷ T.',
            'Under compound interest, if a sum becomes x times in n years, it becomes x² times in 2n years and '
            'x³ times in 3n years.',
        ],
        'traps': [
            'Leaving time in months. 8 months is 8 ÷ 12 = 2/3 of a year.',
            'Giving the amount when the question asks for the interest, or the other way round.',
            'Using the simple interest formula for compound interest over more than one year.',
        ],
        'examples': [
            ('What is the difference between compound and simple interest on ₹8,000 for 2 years at 5% a year?',
             ['For 2 years, CI − SI = P × (R ÷ 100)².',
              '= 8,000 × (5 ÷ 100)² = 8,000 × 0.0025 = ₹20.',
              'Check: SI = 800; CI = 8,000 × 1.05² − 8,000 = 8,820 − 8,000 = 820; difference 20.']),
            ('A sum at simple interest amounts to ₹7,200 in 2 years and ₹8,400 in 5 years. Find the principal '
             'and the rate.',
             ['The extra 3 years earn 8,400 − 7,200 = ₹1,200, so interest is ₹400 a year.',
              'Two years of interest = 800, so the principal = 7,200 − 800 = ₹6,400.',
              'Rate = 400 ÷ 6,400 × 100 = 6.25% a year.']),
        ],
        'questions': [
            {'id': 'in01', 'q': 'What is the simple interest on ₹5,000 at 8% a year for 3 years?',
             'options': ['₹1,200', '₹1,000', '₹1,250', '₹1,500'], 'ans': 0,
             'why': 'SI = 5,000 × 8 × 3 ÷ 100 = ₹1,200.'},
            {'id': 'in02', 'q': 'At what rate of simple interest will a sum double itself in 8 years?',
             'options': ['10%', '12.5%', '8%', '15%'], 'ans': 1,
             'why': 'Doubling means the interest equals the principal: R × 8 = 100, so R = 12.5%.'},
            {'id': 'in03', 'q': 'What is the compound interest on ₹10,000 for 2 years at 10% a year, compounded '
                                'annually?',
             'options': ['₹2,000', '₹2,200', '₹2,100', '₹2,050'], 'ans': 2,
             'why': 'Two years at 10% is 2 × 10 + 10² ÷ 100 = 21% of the principal = ₹2,100.'},
            {'id': 'in04', 'q': 'What is the difference between compound and simple interest on ₹15,000 for 2 years '
                                'at 6% a year?',
             'options': ['₹45', '₹50', '₹60', '₹54'], 'ans': 3,
             'why': 'CI − SI = 15,000 × (6 ÷ 100)² = 15,000 × 0.0036 = ₹54.'},
            {'id': 'in05', 'q': 'A sum lent at simple interest amounts to ₹6,600 in 2 years and ₹7,200 in 3 years. '
                                'What is the sum?',
             'options': ['₹5,400', '₹5,000', '₹6,000', '₹4,800'], 'ans': 0,
             'why': 'One year\'s interest = 7,200 − 6,600 = 600. Two years\' interest = 1,200, so the sum = '
                    '6,600 − 1,200 = ₹5,400.'},
            {'id': 'in06', 'q': 'What will ₹8,000 amount to in one year at 10% a year, compounded half-yearly?',
             'options': ['₹8,800', '₹8,820', '₹8,840', '₹8,400'], 'ans': 1,
             'why': 'Half-yearly: 5% for 2 periods. 8,000 × 1.05 × 1.05 = ₹8,820.'},
            {'id': 'in07', 'q': 'At compound interest, a sum becomes 3 times itself in 4 years. In how many years will '
                                'it become 9 times itself?',
             'options': ['12 years', '16 years', '8 years', '6 years'], 'ans': 2,
             'why': '9 = 3², so it takes twice as long: 2 × 4 = 8 years. (At simple interest the answer would be '
                    'different.)'},
            {'id': 'in08', 'q': 'The simple interest on a sum for 4 years at 7% a year is ₹1,260. What is the sum?',
             'options': ['₹4,200', '₹4,800', '₹5,000', '₹4,500'], 'ans': 3,
             'why': 'P = SI × 100 ÷ (R × T) = 1,260 × 100 ÷ 28 = ₹4,500.'},
            {'id': 'in09', 'q': 'What is the difference between compound and simple interest on ₹10,000 for 3 years '
                                'at 10% a year?',
             'options': ['₹300', '₹310', '₹331', '₹320'], 'ans': 1,
             'why': 'CI − SI = P × (R ÷ 100)² × (3 + R ÷ 100) = 10,000 × 0.01 × 3.1 = ₹310. Check: CI = 3,310 and '
                    'SI = 3,000.'},
            {'id': 'in10', 'q': 'What is the simple interest on ₹3,600 for 8 months at 10% a year?',
             'options': ['₹240', '₹288', '₹180', '₹300'], 'ans': 0,
             'why': '8 months = 2/3 year. SI = 3,600 × 10 × 2/3 ÷ 100 = ₹240.'},
            {'id': 'in11', 'q': 'A sum at compound interest becomes ₹4,840 in 2 years at 10% a year. What is the sum?',
             'options': ['₹4,400', '₹4,000', '₹3,800', '₹4,200'], 'ans': 1,
             'why': 'P × 1.1² = 4,840, so P = 4,840 ÷ 1.21 = ₹4,000.'},
            {'id': 'in12', 'q': 'A bank pays 10% a year compounded half-yearly. What is the equivalent annual rate '
                                '(compounded once a year)?',
             'options': ['10%', '10.5%', '10.25%', '11%'], 'ans': 2,
             'why': 'Two half-years at 5%: 5 + 5 + (5 × 5) ÷ 100 = 10.25%.'},
        ],
        'summary_hi': [
            'साधारण ब्याज = P × R × T ÷ 100; मिश्रधन = मूलधन + ब्याज।',
            'चक्रवृद्धि मिश्रधन = P × (1 + R ÷ 100)ᵀ।',
            '2 साल का अंतर: CI − SI = P × (R ÷ 100)²; 3 साल: P × (R ÷ 100)² × (3 + R ÷ 100)।',
            'छमाही चक्रवृद्धि: दर आधी और समय की अवधियाँ दोगुनी।',
            'महीनों को साल में बदलें (8 महीने = 2/3 साल) और देखें कि ब्याज पूछा है या मिश्रधन।',
        ],
    },
    {
        'slug': 'time-work',
        'name': 'Time and Work',
        'name_hi': 'समय और कार्य',
        'tutorial': 'time-and-work-government-exams-practice',
        'h1': 'SSC CGL Time and Work Practice: LCM Method, Pipes and 12 Questions',
        'title': 'SSC CGL Time and Work: 12 Practice Questions',
        'meta': 'SSC CGL time and work practice: per-day rates, the LCM method, men-days-hours, pipes and leaks, '
                'and 12 questions with explanations.',
        'why': 'Time and work is in the SSC CGL syllabus, and pipes-and-cisterns questions use exactly the same '
               'method. Think in work per day, never in days, and these become quick.',
        'must_know': [
            'If A finishes a job in n days, A does 1/n of it each day.',
            'People working together add their daily work. A alone in a days and B alone in b days together '
            'take ab ÷ (a + b) days.',
            'LCM method: call the whole job the LCM of the days, then each person\'s units per day are whole '
            'numbers.',
            'For groups: (men × days × hours) ÷ work stays the same, so M₁D₁H₁ ÷ W₁ = M₂D₂H₂ ÷ W₂.',
            'A pipe that fills adds to the work; a pipe or leak that empties takes away.',
        ],
        'shortcuts': [
            'If A is k times as efficient as B, A takes 1/k of the time B takes.',
            'If A and B together take x days and A alone takes y days, B alone takes xy ÷ (y − x) days.',
            'When people work for the same number of days, pay is shared in the ratio of their efficiency.',
        ],
        'traps': [
            'Adding days instead of daily work. 10 days and 15 days together is 6 days, not 25.',
            'Forgetting to subtract a leak or an emptying pipe.',
            'When someone leaves part-way, first count the work already done, then divide what is left.',
        ],
        'examples': [
            ('A can do a job in 12 days and B in 18 days. How long will they take together?',
             ['Take the job as LCM(12, 18) = 36 units.',
              'A does 36 ÷ 12 = 3 units a day; B does 36 ÷ 18 = 2 units a day; together 5 units a day.',
              'Time = 36 ÷ 5 = 7.2 days. Same as 12 × 18 ÷ (12 + 18) = 216 ÷ 30.']),
            ('A and B together finish a job in 10 days, and A alone takes 15 days. How long does B take alone?',
             ['B\'s daily work = 1/10 − 1/15 = 3/30 − 2/30 = 1/30.',
              'So B alone takes 30 days.',
              'Shortcut: xy ÷ (y − x) = 10 × 15 ÷ 5 = 30.']),
        ],
        'questions': [
            {'id': 'tw01', 'q': 'A can do a piece of work in 20 days and B in 30 days. In how many days can they finish '
                                'it together?',
             'options': ['12 days', '25 days', '15 days', '10 days'], 'ans': 0,
             'why': '20 × 30 ÷ (20 + 30) = 600 ÷ 50 = 12 days.'},
            {'id': 'tw02', 'q': 'A and B together can finish a job in 8 days. A alone can do it in 12 days. How long '
                                'will B take alone?',
             'options': ['20 days', '24 days', '16 days', '28 days'], 'ans': 1,
             'why': 'B = 8 × 12 ÷ (12 − 8) = 96 ÷ 4 = 24 days.'},
            {'id': 'tw03', 'q': '12 men can finish a piece of work in 18 days. How many days will 27 men take to finish '
                                'it?',
             'options': ['6 days', '9 days', '8 days', '10 days'], 'ans': 2,
             'why': 'Men × days stays the same: 12 × 18 = 216 man-days, and 216 ÷ 27 = 8 days.'},
            {'id': 'tw04', 'q': 'A is twice as efficient as B, and together they finish a job in 14 days. How long '
                                'would A take alone?',
             'options': ['28 days', '42 days', '18 days', '21 days'], 'ans': 3,
             'why': 'A does 2 units a day and B 1, so the job is 3 × 14 = 42 units. A alone takes 42 ÷ 2 = 21 days.'},
            {'id': 'tw05', 'q': 'Pipe A can fill a tank in 6 hours and pipe B can empty it in 9 hours. If both are '
                                'opened together on an empty tank, how long will it take to fill?',
             'options': ['18 hours', '15 hours', '12 hours', '3 hours'], 'ans': 0,
             'why': 'Each hour: 1/6 − 1/9 = 3/18 − 2/18 = 1/18 of the tank, so 18 hours.'},
            {'id': 'tw06', 'q': 'A can do a job in 10 days and B in 15 days. They work together for 4 days, and then A '
                                'leaves. How many more days will B take to finish the job?',
             'options': ['4 days', '5 days', '6 days', '3 days'], 'ans': 1,
             'why': 'Take the job as 30 units: A does 3 a day, B 2. In 4 days they do 20 units. B does the last 10 '
                    'units in 10 ÷ 2 = 5 days.'},
            {'id': 'tw07', 'q': 'A, B and C can do a job in 12, 15 and 20 days respectively. How long will they take '
                                'working together?',
             'options': ['6 days', '4 days', '5 days', '7 days'], 'ans': 2,
             'why': 'Job = LCM 60 units. Daily work: A 5, B 4, C 3, total 12. Time = 60 ÷ 12 = 5 days.'},
            {'id': 'tw08', 'q': 'A alone can do a job in 6 days and B alone in 12 days. Working together they finish it '
                                'and are paid ₹4,500. What is A\'s share?',
             'options': ['₹2,250', '₹1,500', '₹2,500', '₹3,000'], 'ans': 3,
             'why': 'They work the same days, so pay follows efficiency. A does 1/6 a day and B 1/12, a ratio of '
                    '2 : 1. A gets 2/3 × 4,500 = ₹3,000.'},
            {'id': 'tw09', 'q': '20 men working 8 hours a day finish a job in 12 days. How many days will 16 men working '
                                '10 hours a day take to do the same job?',
             'options': ['12 days', '10 days', '15 days', '9.6 days'], 'ans': 0,
             'why': '20 × 8 × 12 = 1,920 man-hours. 16 men × 10 hours = 160 man-hours a day, so 1,920 ÷ 160 = '
                    '12 days.'},
            {'id': 'tw10', 'q': 'A finishes 2/3 of a job in 10 days. B alone can do the whole job in 20 days. How long '
                                'will they take together to do the whole job?',
             'options': ['9 days', '8 4/7 days', '8 days', '7 1/2 days'], 'ans': 1,
             'why': 'A does the whole job in 10 ÷ 2/3 = 15 days. Together: 15 × 20 ÷ 35 = 300 ÷ 35 = 8 4/7 days.'},
            {'id': 'tw11', 'q': 'A tap can fill a tank in 4 hours, but because of a leak it takes 5 hours. How long '
                                'would the leak take to empty a full tank?',
             'options': ['9 hours', '10 hours', '20 hours', '16 hours'], 'ans': 2,
             'why': 'The leak empties 1/4 − 1/5 = 1/20 of the tank each hour, so it empties a full tank in '
                    '20 hours.'},
            {'id': 'tw12', 'q': 'A can do a job in 16 days. A works alone for 4 days, then B joins and together they '
                                'finish the rest in 6 days. How long would B take alone?',
             'options': ['12 days', '24 days', '20 days', '16 days'], 'ans': 3,
             'why': 'A works 10 days in all and does 10/16 of the job. B does the other 6/16 in 6 days, which is '
                    '1/16 a day, so B alone takes 16 days.'},
        ],
        'summary_hi': [
            'कोई काम n दिन में पूरा करे तो रोज़ 1/n काम करता है; साथ में काम करने पर रोज़ का काम जोड़ें।',
            'A अकेले a दिन, B अकेले b दिन: साथ में ab ÷ (a + b) दिन।',
            'LCM विधि: पूरा काम = दिनों का LCM, फिर हर व्यक्ति की रोज़ की इकाइयाँ निकालें।',
            'M₁D₁H₁ ÷ W₁ = M₂D₂H₂ ÷ W₂ (आदमी × दिन × घंटे)।',
            'भरने वाला नल जोड़ें, खाली करने वाला नल या रिसाव घटाएं।',
        ],
    },
    {
        'slug': 'time-distance',
        'name': 'Speed, Time and Distance',
        'name_hi': 'चाल, समय और दूरी',
        'tutorial': 'time-speed-distance-government-exams-practice',
        'h1': 'SSC CGL Speed, Time and Distance Practice: Trains, Boats and 12 Questions',
        'title': 'SSC CGL Speed, Time and Distance: 12 Questions',
        'meta': 'SSC CGL speed, time and distance practice: unit conversion, average speed, trains, boats and '
                'streams, relative speed, and 12 questions with explanations.',
        'why': 'Time and distance is listed under Arithmetic in the SSC CGL syllabus, and trains and boats are '
               'just two forms of it. One formula, one unit check and the idea of relative speed solve almost '
               'every question.',
        'must_know': [
            'Speed = distance ÷ time, so distance = speed × time and time = distance ÷ speed.',
            'To change km/h into m/s multiply by 5/18; to change m/s into km/h multiply by 18/5. So 72 km/h = '
            '20 m/s.',
            'A train passing a pole or a person covers its own length. Passing a platform, bridge or another '
            'train, it covers its own length plus the other length.',
            'Relative speed: add the speeds when two bodies move towards each other (opposite directions); '
            'subtract them when they move the same way.',
            'Boats: downstream speed = boat + stream, upstream speed = boat − stream. So boat speed = (down + up) '
            '÷ 2 and stream speed = (down − up) ÷ 2.',
        ],
        'shortcuts': [
            'For the same distance at x and y km/h, the average speed is 2xy ÷ (x + y), not (x + y) ÷ 2.',
            'For a fixed distance, time is in the inverse ratio of speed: speeds 3 : 4 mean times 4 : 3.',
            'If you travel at a/b of your usual speed, you take b/a of your usual time. The extra time is '
            '(b/a − 1) of the usual time, which gives the usual time at once.',
        ],
        'traps': [
            'Taking the simple average of two speeds. 30 and 20 km/h over equal distances average 24 km/h, '
            'not 25.',
            'Mixing units: a speed in km/h with a length in metres. Convert first.',
            'Adding speeds when both move in the same direction, as in a chase. There you subtract.',
            'Leaving out the train\'s own length when it crosses a platform or a bridge.',
        ],
        'examples': [
            ('A train 300 m long runs at 90 km/h. How long will it take to cross a bridge 200 m long?',
             ['Speed = 90 × 5/18 = 25 m/s.',
              'Distance = train + bridge = 300 + 200 = 500 m.',
              'Time = 500 ÷ 25 = 20 seconds.']),
            ('A cyclist rides to a village at 30 km/h and returns along the same road at 20 km/h. What is the '
             'average speed for the whole trip?',
             ['The two distances are equal, so use 2xy ÷ (x + y).',
              '2 × 30 × 20 ÷ (30 + 20) = 1,200 ÷ 50 = 24 km/h.',
              'Check with 60 km each way: 2 hours + 3 hours = 5 hours for 120 km, which is 24 km/h.']),
        ],
        'questions': [
            {'id': 'sd01', 'q': 'A car covers 270 km in 4 hours 30 minutes. What is its speed?',
             'options': ['60 km/h', '54 km/h', '65 km/h', '45 km/h'], 'ans': 0,
             'why': '4 hours 30 minutes = 4.5 hours, and 270 ÷ 4.5 = 60 km/h.'},
            {'id': 'sd02', 'q': 'What is 54 km/h in metres per second?',
             'options': ['12 m/s', '15 m/s', '18 m/s', '20 m/s'], 'ans': 1,
             'why': '54 × 5/18 = 15 m/s.'},
            {'id': 'sd03', 'q': 'A train 240 m long runs at 72 km/h. How long does it take to pass a signal pole?',
             'options': ['10 seconds', '15 seconds', '12 seconds', '20 seconds'], 'ans': 2,
             'why': '72 km/h = 20 m/s. Passing a pole the train covers its own length: 240 ÷ 20 = 12 seconds.'},
            {'id': 'sd04', 'q': 'A train 150 m long runs at 54 km/h. How long will it take to cross a platform '
                                '300 m long?',
             'options': ['20 seconds', '25 seconds', '45 seconds', '30 seconds'], 'ans': 3,
             'why': '54 km/h = 15 m/s. Distance = 150 + 300 = 450 m, so time = 450 ÷ 15 = 30 seconds.'},
            {'id': 'sd05', 'q': 'A man drives from A to B at 40 km/h and comes back by the same road at 60 km/h. '
                                'What is his average speed for the whole journey?',
             'options': ['48 km/h', '50 km/h', '45 km/h', '52 km/h'], 'ans': 0,
             'why': 'Equal distances: 2 × 40 × 60 ÷ (40 + 60) = 4,800 ÷ 100 = 48 km/h.'},
            {'id': 'sd06', 'q': 'Two trains 120 m and 180 m long run on parallel tracks in opposite directions at '
                                '50 km/h and 40 km/h. How long do they take to cross each other?',
             'options': ['10 seconds', '12 seconds', '15 seconds', '18 seconds'], 'ans': 1,
             'why': 'Opposite directions, so add: 90 km/h = 25 m/s. Distance = 120 + 180 = 300 m, and '
                    '300 ÷ 25 = 12 seconds.'},
            {'id': 'sd07', 'q': 'A boat moves at 15 km/h in still water and the stream flows at 3 km/h. How long will '
                                'the boat take to go 36 km downstream?',
             'options': ['3 hours', '2.4 hours', '2 hours', '1.5 hours'], 'ans': 2,
             'why': 'Downstream speed = 15 + 3 = 18 km/h, so 36 ÷ 18 = 2 hours.'},
            {'id': 'sd08', 'q': 'Walking at 3/4 of his usual speed, a man reaches his office 20 minutes late. What is '
                                'his usual time for the walk?',
             'options': ['40 minutes', '80 minutes', '45 minutes', '60 minutes'], 'ans': 3,
             'why': 'At 3/4 of the speed he takes 4/3 of the usual time. The extra 1/3 of the usual time is 20 '
                    'minutes, so the usual time is 60 minutes.'},
            {'id': 'sd09', 'q': 'A policeman sees a thief 200 m ahead. The thief runs at 10 km/h and the policeman '
                                'chases at 12 km/h. How long will the policeman take to catch him?',
             'options': ['6 minutes', '10 minutes', '5 minutes', '12 minutes'], 'ans': 0,
             'why': 'Same direction, so subtract: 2 km/h. The gap is 0.2 km, and 0.2 ÷ 2 = 0.1 hour = '
                    '6 minutes.'},
            {'id': 'sd10', 'q': 'A boat goes 24 km downstream in 2 hours and comes back the same distance upstream in '
                                '3 hours. What is the speed of the stream?',
             'options': ['4 km/h', '2 km/h', '3 km/h', '1 km/h'], 'ans': 1,
             'why': 'Downstream 24 ÷ 2 = 12 km/h, upstream 24 ÷ 3 = 8 km/h. Stream = (12 − 8) ÷ 2 = 2 km/h.'},
            {'id': 'sd11', 'q': 'Two towns are 300 km apart. Two cars leave them at the same time and drive towards '
                                'each other at 70 km/h and 80 km/h. After how long do they meet?',
             'options': ['2.5 hours', '1.5 hours', '2 hours', '3 hours'], 'ans': 2,
             'why': 'Towards each other, so add: 150 km/h. Time = 300 ÷ 150 = 2 hours.'},
            {'id': 'sd12', 'q': 'A train passes a pole in 15 seconds and a platform 100 m long in 25 seconds. How long '
                                'is the train?',
             'options': ['120 m', '200 m', '100 m', '150 m'], 'ans': 3,
             'why': 'The extra 10 seconds are spent covering the 100 m platform, so the speed is 10 m/s. The train '
                    'is 10 × 15 = 150 m long.'},
        ],
        'summary_hi': [
            'चाल = दूरी ÷ समय; km/h को m/s में बदलने के लिए 5/18 से गुणा करें (72 km/h = 20 m/s)।',
            'खंभे को पार करते समय ट्रेन अपनी लंबाई तय करती है; प्लेटफॉर्म या पुल पर दोनों लंबाइयों का योग।',
            'आमने-सामने चलें तो चालें जोड़ें, एक ही दिशा में चलें तो घटाएं।',
            'धारा के साथ = नाव + धारा, धारा के विरुद्ध = नाव − धारा।',
            'बराबर दूरी पर औसत चाल 2xy ÷ (x + y) होती है, साधारण औसत नहीं।',
        ],
    },
    {
        'slug': 'mensuration',
        'name': 'Mensuration',
        'name_hi': 'क्षेत्रमिति',
        'tutorial': 'mensuration-2d-3d-government-exams-practice',
        'h1': 'SSC CGL Mensuration Practice: 2D and 3D Formulas and 12 Questions',
        'title': 'SSC CGL Mensuration: 12 Practice Questions',
        'meta': 'SSC CGL mensuration practice: areas of triangles and circles, volumes and surfaces of cubes, '
                'cylinders, cones and spheres, with 12 solved questions.',
        'why': 'Mensuration is a full group in the SSC CGL syllabus: triangles, quadrilaterals, regular polygons '
               'and circles, then prisms, cones, cylinders, spheres, cuboids and pyramids. A short list of '
               'formulas, learnt well, covers most questions.',
        'must_know': [
            'Rectangle: area = l × b, perimeter = 2(l + b). Square: area = a², diagonal = a√2.',
            'Triangle: area = ½ × base × height. Equilateral triangle of side a: area = (√3/4)a². Right triangle: '
            'hypotenuse² = sum of the squares of the other two sides.',
            'Rhombus: area = ½ × d₁ × d₂, and the diagonals cut each other at right angles, so side = '
            '√((d₁/2)² + (d₂/2)²).',
            'Circle of radius r: area = πr², circumference = 2πr. Use π = 22/7 when the radius is a multiple of 7.',
            'Cube of side a: volume a³, total surface 6a². Cuboid: volume lbh, total surface 2(lb + bh + hl).',
            'Cylinder: volume πr²h, curved surface 2πrh. Cone: volume ⅓πr²h, curved surface πrl, where slant '
            'height l = √(r² + h²). Sphere: volume ⁴⁄₃πr³, surface 4πr².',
        ],
        'shortcuts': [
            'If two sides change by a% and b%, the area changes by a + b + ab/100 percent (use a minus sign for a '
            'decrease).',
            'If every length of a figure grows by r%, its area grows by 2r + r²/100 percent. 20% longer sides give '
            '44% more area.',
            'Learn the common right triangles: 3-4-5, 5-12-13, 8-15-17, 7-24-25 and their multiples.',
            '1 m³ = 1,000 litres, and 1 litre = 1,000 cm³.',
        ],
        'traps': [
            'Using the diameter where the formula needs the radius.',
            'Giving the total surface area when the question asks for the curved surface, or the other way round.',
            'Using the height of a cone where its slant height is needed.',
            'Mixing centimetres and metres in one answer.',
        ],
        'examples': [
            ('A cylindrical tank has a radius of 7 m and a height of 3 m. How many litres of water can it hold?',
             ['Volume = πr²h = 22/7 × 7 × 7 × 3 = 462 m³.',
              '1 m³ = 1,000 litres, so the tank holds 462 × 1,000 = 4,62,000 litres.']),
            ('The length of a rectangle is increased by 20% and its breadth is reduced by 10%. By what percent '
             'does its area change?',
             ['Use a + b + ab/100 with a = 20 and b = −10.',
              '20 − 10 + (20 × −10)/100 = 10 − 2 = 8.',
              'The area increases by 8%. Check: 1.2 × 0.9 = 1.08.']),
        ],
        'questions': [
            {'id': 'mn01', 'q': 'The perimeter of a rectangle is 60 cm and its length is 18 cm. What is its area?',
             'options': ['216 cm²', '180 cm²', '240 cm²', '196 cm²'], 'ans': 0,
             'why': 'l + b = 60 ÷ 2 = 30, so b = 12 cm. Area = 18 × 12 = 216 cm².'},
            {'id': 'mn02', 'q': 'What is the area of a circle of radius 14 cm? (Take π = 22/7.)',
             'options': ['440 cm²', '616 cm²', '308 cm²', '1,232 cm²'], 'ans': 1,
             'why': 'πr² = 22/7 × 14 × 14 = 22 × 2 × 14 = 616 cm².'},
            {'id': 'mn03', 'q': 'What is the area of an equilateral triangle of side 8 cm?',
             'options': ['32√3 cm²', '8√3 cm²', '16√3 cm²', '64 cm²'], 'ans': 2,
             'why': '(√3/4) × 8² = (√3/4) × 64 = 16√3 cm².'},
            {'id': 'mn04', 'q': 'The two shorter sides of a right-angled triangle are 9 cm and 12 cm. What is its area?',
             'options': ['108 cm²', '45 cm²', '72 cm²', '54 cm²'], 'ans': 3,
             'why': 'The two shorter sides are the base and height: ½ × 9 × 12 = 54 cm².'},
            {'id': 'mn05', 'q': 'The total surface area of a cube is 150 cm². What is its volume?',
             'options': ['125 cm³', '150 cm³', '216 cm³', '100 cm³'], 'ans': 0,
             'why': '6a² = 150, so a² = 25 and a = 5 cm. Volume = 5³ = 125 cm³.'},
            {'id': 'mn06', 'q': 'What is the volume of a cylinder of radius 7 cm and height 10 cm? (Take π = 22/7.)',
             'options': ['1,440 cm³', '1,540 cm³', '770 cm³', '3,080 cm³'], 'ans': 1,
             'why': 'πr²h = 22/7 × 49 × 10 = 22 × 7 × 10 = 1,540 cm³.'},
            {'id': 'mn07', 'q': 'A cone has a base radius of 3 cm and a height of 4 cm. What is its curved surface area?',
             'options': ['12π cm²', '24π cm²', '15π cm²', '20π cm²'], 'ans': 2,
             'why': 'Slant height = √(3² + 4²) = 5 cm. Curved surface = πrl = π × 3 × 5 = 15π cm².'},
            {'id': 'mn08', 'q': 'What is the volume of a sphere of radius 3 cm?',
             'options': ['27π cm³', '108π cm³', '12π cm³', '36π cm³'], 'ans': 3,
             'why': '⁴⁄₃ × π × 3³ = ⁴⁄₃ × 27π = 36π cm³.'},
            {'id': 'mn09', 'q': 'A wheel has a radius of 35 cm. How far does it travel in 100 full turns? (Take π = '
                                '22/7.)',
             'options': ['220 m', '110 m', '440 m', '22 m'], 'ans': 0,
             'why': 'One turn = circumference = 2 × 22/7 × 35 = 220 cm. 100 turns = 22,000 cm = 220 m.'},
            {'id': 'mn10', 'q': 'Each side of a square is increased by 20%. By what percent does its area increase?',
             'options': ['40%', '44%', '20%', '21%'], 'ans': 1,
             'why': '2r + r²/100 = 40 + 4 = 44%. Check: 1.2 × 1.2 = 1.44.'},
            {'id': 'mn11', 'q': 'What is the total surface area of a cuboid 10 cm long, 8 cm wide and 5 cm high?',
             'options': ['400 cm²', '170 cm²', '340 cm²', '300 cm²'], 'ans': 2,
             'why': '2(lb + bh + hl) = 2(80 + 40 + 50) = 2 × 170 = 340 cm².'},
            {'id': 'mn12', 'q': 'The diagonals of a rhombus are 16 cm and 12 cm. What is its perimeter?',
             'options': ['48 cm', '28 cm', '56 cm', '40 cm'], 'ans': 3,
             'why': 'The diagonals bisect each other at right angles, so each side = √(8² + 6²) = 10 cm. '
                    'Perimeter = 4 × 10 = 40 cm.'},
        ],
        'summary_hi': [
            'आयत: क्षेत्रफल l × b, परिमाप 2(l + b); वर्ग: a², विकर्ण a√2।',
            'त्रिभुज: ½ × आधार × ऊँचाई; समबाहु त्रिभुज: (√3/4)a²; समचतुर्भुज: ½ × d₁ × d₂।',
            'वृत्त: क्षेत्रफल πr², परिधि 2πr (त्रिज्या 7 का गुणज हो तो π = 22/7)।',
            'बेलन πr²h, शंकु ⅓πr²h (वक्र पृष्ठ πrl, l = √(r² + h²)), गोला ⁴⁄₃πr³।',
            'भुजाएँ r% बढ़ें तो क्षेत्रफल 2r + r²/100 प्रतिशत बढ़ता है; 1 m³ = 1,000 लीटर।',
        ],
    },
    {
        'slug': 'algebra',
        'name': 'Algebra',
        'name_hi': 'बीजगणित',
        'tutorial': 'algebra-identities-government-exams-practice',
        'h1': 'SSC CGL Algebra Practice: Identities, x + 1/x Questions and 12 Problems',
        'title': 'SSC CGL Algebra: 12 Practice Questions',
        'meta': 'SSC CGL algebra practice: square and cube identities, x + 1/x questions, a + b + c = 0, '
                'linear equations, with 12 questions and explanations.',
        'why': 'Basic algebraic identities of school algebra are in the SSC CGL syllabus. A few identities, used '
               'the right way round, turn long calculations into one line.',
        'must_know': [
            '(a + b)² = a² + 2ab + b² and (a − b)² = a² − 2ab + b². So a² + b² = (a + b)² − 2ab.',
            'a² − b² = (a + b)(a − b). (a + b)² − (a − b)² = 4ab.',
            '(a + b)³ = a³ + b³ + 3ab(a + b), so a³ + b³ = (a + b)³ − 3ab(a + b).',
            'If x + 1/x = k, then x² + 1/x² = k² − 2 and x³ + 1/x³ = k³ − 3k. If x − 1/x = k, then x² + 1/x² = '
            'k² + 2.',
            'If a + b + c = 0, then a³ + b³ + c³ = 3abc.',
        ],
        'shortcuts': [
            'Products near a round number: 102 × 98 = 100² − 2² = 9,996.',
            'Squares near a round number: 999² = (1,000 − 1)² = 1,000,000 − 2,000 + 1 = 998,001.',
            'In x + 1/x questions, square once for x² + 1/x², square again for x⁴ + 1/x⁴ (subtract 2 each time).',
        ],
        'traps': [
            'Writing (a + b)² as a² + b²; the 2ab term is easy to drop.',
            'Using +2 instead of −2 when going from x + 1/x to x² + 1/x² (and the other way for x − 1/x).',
            'Cancelling terms in a fraction instead of factors: (x² − 9) ÷ (x − 3) is x + 3, not x − 3.',
        ],
        'examples': [
            ('If x + 1/x = 4, find x² + 1/x² and x⁴ + 1/x⁴.',
             ['Square both sides: x² + 2 + 1/x² = 16, so x² + 1/x² = 14.',
              'Square again: x⁴ + 2 + 1/x⁴ = 196, so x⁴ + 1/x⁴ = 194.']),
            ('Find 103 × 97 without long multiplication.',
             ['Both are 3 away from 100, so use (a + b)(a − b) = a² − b².',
              '100² − 3² = 10,000 − 9 = 9,991.']),
        ],
        'questions': [
            {'id': 'al01', 'q': 'If a + b = 10 and ab = 21, what is a² + b²?',
             'options': ['58', '79', '100', '42'], 'ans': 0,
             'why': 'a² + b² = (a + b)² − 2ab = 100 − 42 = 58.'},
            {'id': 'al02', 'q': 'If x + 1/x = 5, what is x² + 1/x²?',
             'options': ['25', '23', '27', '21'], 'ans': 1,
             'why': 'x² + 1/x² = 5² − 2 = 23.'},
            {'id': 'al03', 'q': 'What is the value of (7 + 3)² − (7 − 3)²?',
             'options': ['48', '64', '84', '96'], 'ans': 2,
             'why': '(a + b)² − (a − b)² = 4ab = 4 × 7 × 3 = 84. Check: 100 − 16 = 84.'},
            {'id': 'al04', 'q': 'If x − 1/x = 3, what is x² + 1/x²?',
             'options': ['9', '7', '13', '11'], 'ans': 3,
             'why': 'Squaring gives x² − 2 + 1/x² = 9, so x² + 1/x² = 9 + 2 = 11.'},
            {'id': 'al05', 'q': 'If a + b = 5 and ab = 6, what is a³ + b³?',
             'options': ['35', '125', '215', '65'], 'ans': 0,
             'why': 'a³ + b³ = (a + b)³ − 3ab(a + b) = 125 − 90 = 35. (a and b are 2 and 3: 8 + 27 = 35.)'},
            {'id': 'al06', 'q': 'What is 999²?',
             'options': ['998,101', '998,001', '999,001', '997,001'], 'ans': 1,
             'why': '(1,000 − 1)² = 1,000,000 − 2,000 + 1 = 998,001.'},
            {'id': 'al07', 'q': 'Simplify (x² − 9) ÷ (x − 3), for x ≠ 3.',
             'options': ['x − 3', 'x² + 3', 'x + 3', 'x − 9'], 'ans': 2,
             'why': 'x² − 9 = (x + 3)(x − 3), and the (x − 3) cancels, leaving x + 3.'},
            {'id': 'al08', 'q': 'If x + 1/x = 3, what is x³ + 1/x³?',
             'options': ['27', '24', '9', '18'], 'ans': 3,
             'why': 'x³ + 1/x³ = k³ − 3k = 27 − 9 = 18.'},
            {'id': 'al09', 'q': 'If a + b + c = 0, what is a³ + b³ + c³ equal to?',
             'options': ['3abc', '0', 'abc', 'a + b + c'], 'ans': 0,
             'why': 'a³ + b³ + c³ − 3abc = (a + b + c)(a² + b² + c² − ab − bc − ca), which is 0 when a + b + c = 0. '
                    'So a³ + b³ + c³ = 3abc.'},
            {'id': 'al10', 'q': 'Solve 3x − 7 = 2x + 5.',
             'options': ['2', '12', '−2', '6'], 'ans': 1,
             'why': 'Move x terms to one side and numbers to the other: 3x − 2x = 5 + 7, so x = 12.'},
            {'id': 'al11', 'q': 'If 2x + 3y = 12 and x − y = 1, what is x?',
             'options': ['2', '4', '3', '5'], 'ans': 2,
             'why': 'From the second equation x = y + 1. Then 2(y + 1) + 3y = 12, so 5y = 10, y = 2 and x = 3.'},
            {'id': 'al12', 'q': 'What is 102 × 98?',
             'options': ['10,004', '9,994', '9,904', '9,996'], 'ans': 3,
             'why': '(100 + 2)(100 − 2) = 100² − 2² = 10,000 − 4 = 9,996.'},
        ],
        'summary_hi': [
            '(a + b)² = a² + 2ab + b²; a² + b² = (a + b)² − 2ab।',
            'a² − b² = (a + b)(a − b); (a + b)² − (a − b)² = 4ab।',
            'a³ + b³ = (a + b)³ − 3ab(a + b)।',
            'x + 1/x = k हो तो x² + 1/x² = k² − 2 और x³ + 1/x³ = k³ − 3k; x − 1/x = k हो तो x² + 1/x² = k² + 2।',
            'a + b + c = 0 हो तो a³ + b³ + c³ = 3abc।',
        ],
    },
    {
        'slug': 'geometry',
        'name': 'Geometry',
        'name_hi': 'ज्यामिति',
        'tutorial': 'geometry-trigonometry-government-exams-practice',
        'h1': 'SSC CGL Geometry Practice: Triangles, Centres, Circles and 12 Problems',
        'title': 'SSC CGL Geometry: Rules and 12 Questions',
        'meta': 'SSC CGL geometry practice: angles, polygons, triangle centres, similar triangles, circles and '
                'tangents, with 12 questions and explanations.',
        'why': 'Triangles and their centres, congruence and similarity, and circles with chords and tangents are '
               'all named in the SSC CGL syllabus. Most questions need one fact and one line of working, so the '
               'facts below are worth learning exactly.',
        'must_know': [
            'Angles of a triangle add to 180°. An exterior angle equals the sum of the two interior opposite angles.',
            'Interior angles of an n-sided polygon add to (n − 2) × 180°. Each exterior angle of a regular polygon '
            'is 360° ÷ n, and interior + exterior = 180°.',
            'Pythagoras: in a right triangle, hypotenuse² = sum of squares of the other two sides. Common triplets: '
            '3-4-5, 5-12-13, 8-15-17, 7-24-25.',
            'Centroid divides each median in the ratio 2 : 1 from the vertex. In a right triangle the circumcentre '
            'is the midpoint of the hypotenuse, so the circumradius is half the hypotenuse.',
            'Equilateral triangle of side a: height = (√3/2)a, inradius = a ÷ (2√3), circumradius = a ÷ √3 '
            '(twice the inradius).',
            'Incentre I: ∠BIC = 90° + A/2. Circumcentre O (acute triangle): ∠BOC = 2A. Orthocentre H: ∠BHC = '
            '180° − A.',
            'Similar triangles: corresponding sides are in one ratio, and areas are in the square of that ratio.',
            'Circles: the angle at the centre is twice the angle at the circumference on the same arc; the angle in '
            'a semicircle is 90°; opposite angles of a cyclic quadrilateral add to 180°; a tangent is perpendicular '
            'to the radius at the point of contact; the two tangents from an outside point are equal.',
        ],
        'shortcuts': [
            'Tangent length from a point d away from the centre of a circle of radius r: √(d² − r²).',
            'Basic proportionality: a line parallel to one side of a triangle cuts the other two sides in the same '
            'ratio (AD/DB = AE/EC).',
            'Number of diagonals of an n-sided polygon: n(n − 3) ÷ 2.',
            'If an interior angle is given, find the exterior angle first (180° − interior), then n = 360° ÷ exterior.',
        ],
        'traps': [
            'Using the side ratio for areas of similar triangles; areas need the ratio squared.',
            'Mixing up the centres: 90° + A/2 is for the incentre, 2A for the circumcentre, 180° − A for the '
            'orthocentre.',
            'Taking the centroid as the midpoint of the median; it is two-thirds of the way from the vertex.',
        ],
        'examples': [
            ('In triangle ABC, ∠A = 70° and I is the incentre. Find ∠BIC.',
             ['For the incentre, ∠BIC = 90° + A/2.',
              '90° + 35° = 125°.']),
            ('Two similar triangles have areas 81 cm² and 144 cm². A side of the smaller triangle is 6 cm. Find '
             'the matching side of the larger one.',
             ['Ratio of areas 81 : 144, so ratio of sides = √81 : √144 = 9 : 12 = 3 : 4.',
              'Matching side = 6 × 4/3 = 8 cm.']),
        ],
        'questions': [
            {'id': 'gm01', 'q': 'Each interior angle of a regular polygon is 140°. How many sides does it have?',
             'options': ['8', '9', '10', '12'], 'ans': 1,
             'why': 'Exterior angle = 180° − 140° = 40°, so n = 360° ÷ 40° = 9.'},
            {'id': 'gm02', 'q': 'The angles of a triangle are in the ratio 2 : 3 : 4. What is the largest angle?',
             'options': ['80°', '60°', '90°', '100°'], 'ans': 0,
             'why': '2 + 3 + 4 = 9 parts = 180°, so one part is 20° and the largest angle is 4 × 20° = 80°.'},
            {'id': 'gm03', 'q': 'An exterior angle of a triangle is 115° and one of the interior opposite angles '
                                'is 45°. What is the other interior opposite angle?',
             'options': ['65°', '45°', '70°', '135°'], 'ans': 2,
             'why': 'Exterior angle = sum of the two interior opposite angles, so the other is 115° − 45° = 70°.'},
            {'id': 'gm04', 'q': 'The two shorter sides of a right triangle are 8 cm and 15 cm. What is its '
                                'circumradius?',
             'options': ['7.5 cm', '8 cm', '17 cm', '8.5 cm'], 'ans': 3,
             'why': 'Hypotenuse = 17 cm (8-15-17). The circumradius of a right triangle is half the hypotenuse: '
                    '8.5 cm.'},
            {'id': 'gm05', 'q': 'How many diagonals does a decagon (10 sides) have?',
             'options': ['35', '45', '40', '30'], 'ans': 0,
             'why': 'n(n − 3) ÷ 2 = 10 × 7 ÷ 2 = 35.'},
            {'id': 'gm06', 'q': 'What is the inradius of an equilateral triangle of side 6√3 cm?',
             'options': ['6 cm', '2√3 cm', '3 cm', '3√3 cm'], 'ans': 2,
             'why': 'Inradius = a ÷ (2√3) = 6√3 ÷ 2√3 = 3 cm. (The circumradius is twice this, 6 cm.)'},
            {'id': 'gm07', 'q': 'G is the centroid of triangle ABC and the median AD is 12 cm. What is AG?',
             'options': ['6 cm', '8 cm', '4 cm', '9 cm'], 'ans': 1,
             'why': 'The centroid divides the median 2 : 1 from the vertex, so AG = 2/3 × 12 = 8 cm.'},
            {'id': 'gm08', 'q': 'In an acute triangle ABC, ∠A = 50° and O is the circumcentre. What is ∠BOC?',
             'options': ['130°', '115°', '25°', '100°'], 'ans': 3,
             'why': 'The angle at the centre is twice the angle at the circumference: ∠BOC = 2 × 50° = 100°.'},
            {'id': 'gm09', 'q': 'A point is 13 cm from the centre of a circle of radius 5 cm. What is the length of '
                                'the tangent from the point to the circle?',
             'options': ['12 cm', '8 cm', '18 cm', '√194 cm'], 'ans': 0,
             'why': 'The tangent is perpendicular to the radius, so length = √(13² − 5²) = √144 = 12 cm.'},
            {'id': 'gm10', 'q': 'ABCD is a cyclic quadrilateral with ∠A = 75°. What is ∠C?',
             'options': ['75°', '105°', '115°', '95°'], 'ans': 1,
             'why': 'Opposite angles of a cyclic quadrilateral add to 180°: ∠C = 180° − 75° = 105°.'},
            {'id': 'gm11', 'q': 'In triangle ABC, D is on AB and E is on AC with DE parallel to BC. AD = 4 cm, '
                                'DB = 6 cm and AE = 6 cm. What is EC?',
             'options': ['4 cm', '6 cm', '9 cm', '10 cm'], 'ans': 2,
             'why': 'AD/DB = AE/EC, so 4/6 = 6/EC and EC = 36 ÷ 4 = 9 cm.'},
            {'id': 'gm12', 'q': 'The sides of two similar triangles are in the ratio 2 : 5. What is the ratio of '
                                'their areas?',
             'options': ['2 : 5', '4 : 10', '√2 : √5', '4 : 25'], 'ans': 3,
             'why': 'Areas of similar triangles are in the square of the side ratio: 2² : 5² = 4 : 25.'},
        ],
        'summary_hi': [
            'त्रिभुज के कोणों का योग 180°; बाहरी कोण = दो सम्मुख अंतः कोणों का योग।',
            'n भुजा वाले बहुभुज के अंतः कोणों का योग (n − 2) × 180°; सम बहुभुज का प्रत्येक बाहरी कोण 360° ÷ n।',
            'केन्द्रक माध्यिका को शीर्ष से 2 : 1 में बाँटता है; समकोण त्रिभुज में परिकेन्द्र कर्ण का मध्य बिंदु है।',
            'अंतःकेन्द्र: ∠BIC = 90° + A/2; परिकेन्द्र: ∠BOC = 2A; लम्बकेन्द्र: ∠BHC = 180° − A।',
            'समरूप त्रिभुजों के क्षेत्रफल भुजाओं के अनुपात के वर्ग में होते हैं।',
            'केन्द्र पर कोण परिधि पर कोण का दोगुना; अर्धवृत्त में कोण 90°; चक्रीय चतुर्भुज के सम्मुख कोणों का योग 180°।',
        ],
    },
    {
        'slug': 'trigonometry',
        'name': 'Trigonometry',
        'name_hi': 'त्रिकोणमिति',
        'tutorial': 'geometry-trigonometry-government-exams-practice',
        'h1': 'SSC CGL Trigonometry Practice: Ratios, Identities, Heights and Distances',
        'title': 'SSC CGL Trigonometry: Rules and 12 Questions',
        'meta': 'SSC CGL trigonometry practice: ratios and standard values, identities, complementary angles, '
                'radians, heights and distances, with 12 questions.',
        'why': 'Trigonometric ratios, standard identities, complementary angles and heights and distances are in '
               'the SSC CGL syllabus. A short table of values and three identities answer most of these questions.',
        'must_know': [
            'In a right triangle: sin θ = opposite ÷ hypotenuse, cos θ = adjacent ÷ hypotenuse, tan θ = opposite ÷ '
            'adjacent. cosec, sec and cot are their reciprocals.',
            'Standard values: sin 0°, 30°, 45°, 60°, 90° = 0, 1/2, 1/√2, √3/2, 1 (cos runs the same list backwards). '
            'tan 30° = 1/√3, tan 45° = 1, tan 60° = √3.',
            'Identities: sin²θ + cos²θ = 1; 1 + tan²θ = sec²θ; 1 + cot²θ = cosec²θ.',
            'Complementary angles: sin(90° − θ) = cos θ, tan(90° − θ) = cot θ, sec(90° − θ) = cosec θ.',
            'π radians = 180°, so π/6 = 30°, π/4 = 45°, π/3 = 60°. One radian is about 57.3°.',
            'Heights and distances: tan(angle of elevation) = height ÷ horizontal distance. The angle of depression '
            'from the top equals the angle of elevation from the ground (alternate angles).',
        ],
        'shortcuts': [
            'If sec θ + tan θ = k, then sec θ − tan θ = 1/k, because their product is sec²θ − tan²θ = 1. The same '
            'works for cosec θ + cot θ.',
            'tan A × tan B = 1 whenever A + B = 90°, so long products like tan 1° × tan 2° × … × tan 89° equal 1.',
            'At 45° the height equals the distance; at 60° the height is √3 times the distance; at 30° the distance '
            'is √3 times the height.',
        ],
        'traps': [
            'Reading sin²θ as sin(θ²); it means (sin θ)².',
            'Using the complementary rule when the angles do not add to 90°.',
            'Using the slant length (ladder, string) as the horizontal distance; draw the right triangle first.',
        ],
        'examples': [
            ('If sec θ + tan θ = 3, find sec θ.',
             ['sec θ − tan θ = 1/3, because the product of the two is 1.',
              'Add the two equations: 2 sec θ = 3 + 1/3 = 10/3, so sec θ = 5/3.']),
            ('From a point 40 m from the foot of a tower, the angle of elevation of the top is 60°. Find the height.',
             ['tan 60° = height ÷ 40, and tan 60° = √3.',
              'Height = 40√3 m, about 69.3 m.']),
        ],
        'questions': [
            {'id': 'tg01', 'q': 'What is sin 30° + cos 60°?',
             'options': ['1', '1/2', '√3', '0'], 'ans': 0,
             'why': 'sin 30° = 1/2 and cos 60° = 1/2, so the sum is 1.'},
            {'id': 'tg02', 'q': 'What is sin²25° + sin²65°?',
             'options': ['0', '1', '2', '1/2'], 'ans': 1,
             'why': 'sin 65° = cos 25° (complementary), so the sum is sin²25° + cos²25° = 1.'},
            {'id': 'tg03', 'q': 'What is tan 20° × tan 70°?',
             'options': ['0', '√3', '1', '1/√3'], 'ans': 2,
             'why': 'tan 70° = cot 20°, and tan 20° × cot 20° = 1.'},
            {'id': 'tg04', 'q': 'If sin θ = 3/5 and θ is acute, what is tan θ?',
             'options': ['4/3', '3/5', '4/5', '3/4'], 'ans': 3,
             'why': 'Opposite 3, hypotenuse 5, so adjacent 4 (3-4-5). tan θ = 3/4.'},
            {'id': 'tg05', 'q': 'How many degrees is π/6 radians?',
             'options': ['30°', '60°', '45°', '15°'], 'ans': 0,
             'why': 'π radians = 180°, so π/6 = 180° ÷ 6 = 30°.'},
            {'id': 'tg06', 'q': 'If cosec θ + cot θ = 4, what is cosec θ − cot θ?',
             'options': ['4', '1/4', '3', '1/2'], 'ans': 1,
             'why': '(cosec θ + cot θ)(cosec θ − cot θ) = cosec²θ − cot²θ = 1, so the answer is 1/4.'},
            {'id': 'tg07', 'q': 'Simplify (1 + tan²θ) × cos²θ.',
             'options': ['tan²θ', 'sin²θ', '1', 'sec²θ'], 'ans': 2,
             'why': '1 + tan²θ = sec²θ, and sec²θ × cos²θ = 1.'},
            {'id': 'tg08', 'q': 'A ladder makes an angle of 60° with the ground and its foot is 5 m from the wall. '
                                'How long is the ladder?',
             'options': ['5√3 m', '5 m', '10√3 m', '10 m'], 'ans': 3,
             'why': 'cos 60° = 5 ÷ length, and cos 60° = 1/2, so the length is 10 m.'},
            {'id': 'tg09', 'q': 'The shadow of a pole is equal to its height. What is the angle of elevation of the '
                                'sun?',
             'options': ['45°', '30°', '60°', '90°'], 'ans': 0,
             'why': 'tan θ = height ÷ shadow = 1, so θ = 45°.'},
            {'id': 'tg10', 'q': 'What is tan 60° × cot 30°?',
             'options': ['1', '3', '√3', '1/3'], 'ans': 1,
             'why': 'tan 60° = √3 and cot 30° = √3, so the product is 3.'},
            {'id': 'tg11', 'q': 'What is 2 sin 30° cos 30°?',
             'options': ['1/2', '1', '√3/2', '√3'], 'ans': 2,
             'why': '2 × 1/2 × √3/2 = √3/2.'},
            {'id': 'tg12', 'q': 'From the top of a 30 m building, the angle of depression of a car on the road is '
                                '30°. How far is the car from the foot of the building?',
             'options': ['30 m', '10√3 m', '15√3 m', '30√3 m'], 'ans': 3,
             'why': 'The angle of elevation of the top from the car is also 30°. tan 30° = 30 ÷ distance, so '
                    'distance = 30 ÷ (1/√3) = 30√3 m.'},
        ],
        'summary_hi': [
            'sin = लम्ब/कर्ण, cos = आधार/कर्ण, tan = लम्ब/आधार; cosec, sec, cot इनके व्युत्क्रम हैं।',
            'sin 0°, 30°, 45°, 60°, 90° = 0, 1/2, 1/√2, √3/2, 1; cos में यही क्रम उल्टा।',
            'sin²θ + cos²θ = 1; 1 + tan²θ = sec²θ; 1 + cot²θ = cosec²θ।',
            'sin(90° − θ) = cos θ; tan(90° − θ) = cot θ।',
            'sec θ + tan θ = k हो तो sec θ − tan θ = 1/k।',
            'उन्नयन कोण का tan = ऊँचाई ÷ क्षैतिज दूरी; अवनमन कोण = उन्नयन कोण।',
        ],
    },
    {
        'slug': 'statistics',
        'name': 'Statistics and Data Interpretation',
        'name_hi': 'सांख्यिकी और आँकड़ों की व्याख्या',
        'tutorial': '',
        'h1': 'SSC CGL Statistics and Data Interpretation: Mean, Median, Pie Charts and Probability',
        'title': 'SSC CGL Statistics and DI: Rules and 12 Questions',
        'meta': 'SSC CGL statistics and data interpretation: mean, median, mode, standard deviation, pie charts, '
                'tables and simple probability, with 12 questions.',
        'why': 'The SSC CGL syllabus lists bar diagrams, pie charts and histograms, and Tier-II adds mean, median, '
               'mode, standard deviation and simple probability. Data questions mostly test percentages and '
               'averages on numbers read from a chart, so careful reading matters as much as speed.',
        'must_know': [
            'Mean = sum of values ÷ number of values. Adding k to every value adds k to the mean; multiplying every '
            'value by k multiplies the mean by k.',
            'Median: arrange the values in order first. With an odd count it is the middle value; with an even count '
            'it is the average of the two middle values.',
            'Mode is the value that occurs most often. For moderately skewed data: Mode = 3 × Median − 2 × Mean.',
            'Range = largest − smallest. Standard deviation measures spread: adding a constant to every value does '
            'not change it, and multiplying every value by k multiplies it by k. Variance = (standard deviation)².',
            'Pie chart: sector angle = (part ÷ total) × 360°. So 1% of the total is 3.6°, and 10% is 36°.',
            'Probability = favourable outcomes ÷ total outcomes, always between 0 and 1. P(not A) = 1 − P(A). One die '
            'has 6 outcomes, two dice 36, two coins 4, and a pack of cards 52 (13 of each suit, 4 of each rank).',
        ],
        'shortcuts': [
            'Corrected mean after a misread value: new mean = old mean + (correct value − wrong value) ÷ n.',
            'When one value is added to a group: new value = new total − old total = (n + 1) × new mean − n × old mean.',
            'Percentage change between two years in a table: (new − old) ÷ old × 100. Always divide by the earlier '
            'year.',
            '"At least one" probabilities are easier as 1 − P(none).',
        ],
        'traps': [
            'Finding the median without sorting the values first.',
            'Dividing by the later year (or the bigger number) in percentage change questions.',
            'Counting (1, 2) and (2, 1) as the same outcome with two dice; they are two different outcomes out of 36.',
        ],
        'examples': [
            ('The mean of 20 numbers is 35. Later it was found that 64 had been read as 46. Find the correct mean.',
             ['The total was short by 64 − 46 = 18.',
              'Correct mean = 35 + 18 ÷ 20 = 35 + 0.9 = 35.9.']),
            ('A family spends 30% of a monthly budget of ₹1,20,000 on food. Find the food sector angle in a pie '
             'chart and the amount spent on food.',
             ['Angle = 30 × 3.6° = 108°.',
              'Amount = 30% of 1,20,000 = ₹36,000.']),
        ],
        'questions': [
            {'id': 'st01', 'q': 'What is the median of 7, 3, 9, 4, 12 and 5?',
             'options': ['5', '6', '7', '6.5'], 'ans': 1,
             'why': 'In order: 3, 4, 5, 7, 9, 12. Six values, so the median is the average of the 3rd and 4th: '
                    '(5 + 7) ÷ 2 = 6.'},
            {'id': 'st02', 'q': 'What is the mean of the first 10 natural numbers?',
             'options': ['5.5', '5', '6', '10'], 'ans': 0,
             'why': 'Sum = 10 × 11 ÷ 2 = 55, and 55 ÷ 10 = 5.5.'},
            {'id': 'st03', 'q': 'The mean of 5 numbers is 24. When a sixth number is added, the mean becomes 25. '
                                'What is the sixth number?',
             'options': ['25', '26', '30', '31'], 'ans': 2,
             'why': 'New total 6 × 25 = 150, old total 5 × 24 = 120, so the sixth number is 30.'},
            {'id': 'st04', 'q': 'What is the mode of 2, 3, 3, 5, 7, 7, 7, 9?',
             'options': ['3', '5', '9', '7'], 'ans': 3,
             'why': '7 occurs three times, more than any other value.'},
            {'id': 'st05', 'q': 'For a set of data the mean is 40 and the median is 42. Using the empirical '
                                'relation, what is the mode?',
             'options': ['46', '44', '38', '48'], 'ans': 0,
             'why': 'Mode = 3 × Median − 2 × Mean = 126 − 80 = 46.'},
            {'id': 'st06', 'q': 'The standard deviation of a set of values is 4. If 10 is added to every value, '
                                'what is the new standard deviation?',
             'options': ['14', '4', '40', '16'], 'ans': 1,
             'why': 'Adding the same number to every value shifts the data but does not change its spread, so the '
                    'standard deviation stays 4.'},
            {'id': 'st07', 'q': 'In a pie chart, one sector has an angle of 72°. What percentage of the total does '
                                'it show?',
             'options': ['72%', '25%', '20%', '18%'], 'ans': 2,
             'why': '72 ÷ 360 × 100 = 20%. (Or 72 ÷ 3.6 = 20.)'},
            {'id': 'st08', 'q': 'A fair die is rolled once. What is the probability of getting a number greater '
                                'than 4?',
             'options': ['1/2', '2/3', '1/6', '1/3'], 'ans': 3,
             'why': 'Favourable outcomes are 5 and 6: 2 out of 6 = 1/3.'},
            {'id': 'st09', 'q': 'Two fair coins are tossed. What is the probability of getting at least one head?',
             'options': ['3/4', '1/2', '1/4', '2/3'], 'ans': 0,
             'why': 'P(no head) = P(TT) = 1/4, so P(at least one head) = 1 − 1/4 = 3/4.'},
            {'id': 'st10', 'q': 'A table shows that a shop sold 250 units in 2024 and 300 units in 2025. What is the '
                                'percentage increase?',
             'options': ['50%', '20%', '16.67%', '25%'], 'ans': 1,
             'why': '(300 − 250) ÷ 250 × 100 = 20%. Divide by the earlier year, not the later one (which gives '
                    '16.67%).'},
            {'id': 'st11', 'q': 'Two fair dice are thrown. What is the probability that the sum is 7?',
             'options': ['1/12', '7/36', '1/6', '5/36'], 'ans': 2,
             'why': 'Sum 7 comes from (1,6), (2,5), (3,4), (4,3), (5,2), (6,1): 6 out of 36 = 1/6.'},
            {'id': 'st12', 'q': 'One card is drawn from a well-shuffled pack of 52. What is the probability that '
                                'it is a king?',
             'options': ['1/52', '1/4', '4/13', '1/13'], 'ans': 3,
             'why': 'There are 4 kings: 4/52 = 1/13.'},
        ],
        'summary_hi': [
            'माध्य = मानों का योग ÷ मानों की संख्या; हर मान में k जोड़ें तो माध्य भी k बढ़ता है।',
            'माध्यिका निकालने से पहले मानों को क्रम में लगाएँ; सम संख्या हो तो बीच के दो मानों का औसत।',
            'बहुलक = सबसे अधिक बार आने वाला मान; बहुलक = 3 × माध्यिका − 2 × माध्य।',
            'हर मान में एक ही संख्या जोड़ने से मानक विचलन नहीं बदलता।',
            'पाई चार्ट में कोण = (भाग ÷ कुल) × 360°; 1% = 3.6°।',
            'प्रायिकता = अनुकूल परिणाम ÷ कुल परिणाम; P(A नहीं) = 1 − P(A)।',
        ],
    },
]

TOPICS_BY_SLUG = {t['slug']: t for t in TOPICS}
