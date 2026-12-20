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
        ('Computation of whole numbers, decimals and fractions', None,
         'number-system-hcf-lcm-government-exams-practice', ''),
        ('Relationship between numbers', None, 'number-system-hcf-lcm-government-exams-practice', ''),
    ]),
    ('Arithmetic', [
        ('Percentage', 'percentage', 'percentages-government-exams-practice', ''),
        ('Ratio and proportion', 'ratio-proportion', 'ratio-proportion-government-exams-practice', ''),
        ('Square roots', None, None, ''),
        ('Averages', None, 'average-government-exams-practice', ''),
        ('Interest (simple and compound)', None, 'simple-compound-interest-government-exams', ''),
        ('Profit and loss', 'profit-loss-discount', 'profit-loss-discount-government-exams-practice', ''),
        ('Discount', 'profit-loss-discount', 'profit-loss-discount-government-exams-practice', ''),
        ('Partnership business', 'ratio-proportion', 'ratio-proportion-government-exams-practice', ''),
        ('Mixture and alligation', None, 'mixture-alligation-government-exams-practice', ''),
        ('Time and distance', None, 'time-speed-distance-government-exams-practice', ''),
        ('Time and work', None, 'time-and-work-government-exams-practice', ''),
    ]),
    ('Algebra', [
        ('Basic algebraic identities of school algebra and elementary surds', None,
         'algebra-identities-government-exams-practice', ''),
        ('Graphs of linear equations', None, None, ''),
    ]),
    ('Geometry', [
        ('Triangle and its various kinds of centres', None, 'geometry-trigonometry-government-exams-practice', ''),
        ('Congruence and similarity of triangles', None, 'geometry-trigonometry-government-exams-practice', ''),
        ('Circle: chords, tangents, angles subtended by chords, common tangents', None,
         'geometry-trigonometry-government-exams-practice', ''),
    ]),
    ('Mensuration', [
        ('Triangle, quadrilaterals, regular polygons, circle', None, 'mensuration-2d-3d-government-exams-practice', ''),
        ('Prism, cone, cylinder, sphere, hemisphere, cuboid, pyramid', None,
         'mensuration-2d-3d-government-exams-practice', ''),
    ]),
    ('Trigonometry', [
        ('Trigonometric ratios, degree and radian measures', None, 'geometry-trigonometry-government-exams-practice', ''),
        ('Standard identities and complementary angles', None, 'geometry-trigonometry-government-exams-practice', ''),
        ('Heights and distances', None, 'geometry-trigonometry-government-exams-practice', ''),
    ]),
    ('Statistics and data', [
        ('Histogram, frequency polygon, bar diagram and pie chart', None, None, ''),
        ('Mean, median, mode, standard deviation', None, None, 'Tier-II only'),
        ('Simple probability', None, None, 'Tier-II only'),
    ]),
]

TOPICS = [
    {
        'slug': 'percentage',
        'name': 'Percentage',
        'name_hi': 'प्रतिशत',
        'tutorial': 'percentages-government-exams-practice',
        'title': 'SSC CGL Percentage Practice: Rules, Shortcuts, Traps and 13 Questions',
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
        'title': 'SSC CGL Profit, Loss and Discount Practice: Rules, Traps and 12 Questions',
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
        'title': 'SSC CGL Ratio and Proportion Practice: Rules, Partnership and 12 Questions',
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
]

TOPICS_BY_SLUG = {t['slug']: t for t in TOPICS}
