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
        ('Averages', 'averages', 'average-government-exams-practice', ''),
        ('Interest (simple and compound)', 'interest', 'simple-compound-interest-government-exams', ''),
        ('Profit and loss', 'profit-loss-discount', 'profit-loss-discount-government-exams-practice', ''),
        ('Discount', 'profit-loss-discount', 'profit-loss-discount-government-exams-practice', ''),
        ('Partnership business', 'ratio-proportion', 'ratio-proportion-government-exams-practice', ''),
        ('Mixture and alligation', None, 'mixture-alligation-government-exams-practice', ''),
        ('Time and distance', None, 'time-speed-distance-government-exams-practice', ''),
        ('Time and work', 'time-work', 'time-and-work-government-exams-practice', ''),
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
]

TOPICS_BY_SLUG = {t['slug']: t for t in TOPICS}
