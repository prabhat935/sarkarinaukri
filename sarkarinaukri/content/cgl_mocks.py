"""
SSC CGL Tier-I full mock tests.

The pattern follows the Notice of Combined Graduate Level Examination, 2026
(ssc.gov.in, uploaded 21.05.2026), para 13.8: four subjects of 25 questions
and 50 marks each, one hour in all with a 15-minute timer for each subject,
and 0.50 mark cut for each wrong answer. Sections run in the notice's order
(A Reasoning, B General Awareness, C Quantitative Aptitude, D English).

All questions and explanations are written for this site. In the source
lists below the correct option is always written FIRST; options are then
put in a fixed shuffled order (from the question id) so the answer letter
varies. Questions marked fixed=True keep their written order (for example
"No error" or the syllogism options), with ans given explicitly.
Question ids are permanent: browsers store attempts against them.
"""
import random

SECTION_MINUTES = 15
MARK_RIGHT = 2
MARK_WRONG = 0.5

_SYL = ['Only conclusion I follows', 'Only conclusion II follows', 'Both I and II follow',
        'Neither I nor II follows']


def _q(qid, text, options, why, fixed=False, ans=0):
    """options: correct answer first, unless fixed=True (then ans is its index)."""
    if fixed:
        return {'id': qid, 'q': text, 'options': list(options), 'ans': ans, 'why': why}
    order = list(range(len(options)))
    random.Random(qid).shuffle(order)
    return {'id': qid, 'q': text, 'options': [options[i] for i in order], 'ans': order.index(0), 'why': why}


def _err(qid, parts, wrong_part, why):
    """Spot-the-error: three parts of a sentence (A, B, C) plus "No error"."""
    text = 'Find the part of the sentence that has an error. ' + ' / '.join(
        '(%s) %s' % (l, p) for l, p in zip('ABC', parts))
    return _q(qid, text, ['A', 'B', 'C', 'No error'], why, fixed=True, ans=wrong_part)


MOCK_1 = {
    'slug': '1',
    'name': 'SSC CGL Tier-I Mock Test 1',
    'sections': [
        {'key': 'reasoning', 'name': 'General Intelligence and Reasoning', 'questions': [
            _q('m1r01', 'Bird : Nest :: Bee : ?', ['Hive', 'Honey', 'Flower', 'Wax'],
               'A bird lives in a nest; a bee lives in a hive.'),
            _q('m1r02', '6 : 35 :: 9 : ?', ['80', '81', '72', '82'],
               '35 = 6² − 1, so the answer is 9² − 1 = 80.'),
            _q('m1r03', 'DEF : WVU :: KLM : ?', ['PON', 'NOP', 'POM', 'QON'],
               'Each letter is replaced by its opposite (positions add to 27): D↔W, E↔V, F↔U. So K↔P, L↔O, M↔N: PON.'),
            _q('m1r04', 'Which number is the odd one out? 23, 31, 39, 41', ['39', '23', '31', '41'],
               '23, 31 and 41 are prime. 39 = 3 × 13 is not.'),
            _q('m1r05', 'Which word is the odd one out? Rupee, Dollar, Yen, Kilogram',
               ['Kilogram', 'Rupee', 'Dollar', 'Yen'],
               'Rupee, dollar and yen are currencies; a kilogram is a unit of mass.'),
            _q('m1r06', 'Find the next number: 4, 7, 12, 19, 28, ?', ['39', '37', '38', '40'],
               'Differences are 3, 5, 7, 9, so the next difference is 11: 28 + 11 = 39.'),
            _q('m1r07', 'Find the next number: 2, 10, 30, 68, 130, ?', ['222', '216', '210', '230'],
               'Each term is n³ + n: 1+1, 8+2, 27+3, 64+4, 125+5. Next is 216 + 6 = 222.'),
            _q('m1r08', 'Find the next letter: B, E, H, K, N, ?', ['Q', 'P', 'R', 'O'],
               'Each letter moves 3 places forward: N (14) + 3 = Q (17).'),
            _q('m1r09', 'If RAIN is coded as SBJO, how is SNOW coded?', ['TOPX', 'RMNV', 'TPOX', 'TOPW'],
               'Each letter moves +1: S→T, N→O, O→P, W→X.'),
            _q('m1r10', 'If MOTHER is written as NPUIFS, how is FATHER written?',
               ['GBUIFS', 'GBUHFS', 'EZSGDQ', 'GCUIFS'],
               'Each letter moves +1: F→G, A→B, T→U, H→I, E→F, R→S.'),
            _q('m1r11', 'Pointing to a man, Ritu, a woman, says, "He is the son of my father\'s only son." How is '
                        'the man related to Ritu?', ['Nephew', 'Brother', 'Son', 'Cousin'],
               'Ritu is a woman, so her father\'s only son is her brother. The man is her brother\'s son: her '
               'nephew.'),
            _q('m1r12', 'A is B\'s sister. C is B\'s mother. D is C\'s father. How is A related to D?',
               ['Granddaughter', 'Daughter', 'Grandmother', 'Niece'],
               'A is a daughter of C, and C is D\'s child, so A is D\'s granddaughter.'),
            _q('m1r13', 'Ravi walks 5 km north, turns right and walks 3 km, then turns right again and walks 5 km. '
                        'Where is he now from his starting point?',
               ['3 km east', '3 km west', '5 km north', '8 km east'],
               'North 5, east 3, south 5: the north and south walks cancel, leaving him 3 km east.'),
            _q('m1r14', 'A man is facing north. He turns 90° clockwise and then 180° anticlockwise. Which '
                        'direction is he facing now?', ['West', 'East', 'South', 'North'],
               'North, then 90° clockwise is east, then 180° is the opposite of east: west.'),
            _q('m1r15', 'In a row of 40 students, Meena is 15th from the left. What is her position from the right?',
               ['26th', '25th', '27th', '24th'],
               'Position from right = total − position from left + 1 = 40 − 15 + 1 = 26.'),
            _q('m1r16', 'A is taller than B but shorter than C. D is taller than C. E is the shortest of all five. '
                        'Who is the tallest?', ['D', 'C', 'A', 'B'],
               'The order is D > C > A > B > E, so D is the tallest.'),
            _q('m1r17', 'If × means +, + means ÷, − means × and ÷ means −, what is 18 + 3 × 4 − 2 ÷ 5?',
               ['9', '11', '7', '13'],
               'Rewrite: 18 ÷ 3 + 4 × 2 − 5 = 6 + 8 − 5 = 9.'),
            _q('m1r18', 'If 2 * 3 = 13 and 4 * 5 = 41, what is 6 * 7?', ['85', '84', '91', '78'],
               'The rule is a² + b²: 4 + 9 = 13, 16 + 25 = 41. So 36 + 49 = 85.'),
            _q('m1r19', 'Arrange in dictionary order: 1. Patience 2. Pattern 3. Patient 4. Patrol 5. Patch',
               ['5, 1, 3, 4, 2', '5, 3, 1, 4, 2', '1, 3, 5, 4, 2', '5, 1, 3, 2, 4'],
               'Compare the fourth letters: patC, patI, patI, patR, patT. Between Patience and Patient, the '
               'seventh letters are c and t, so Patience comes first: Patch, Patience, Patient, Patrol, Pattern.'),
            _q('m1r20', 'Statements: All doctors are graduates. Some graduates are singers.\nConclusions:\n'
                        'I. Some doctors are singers.\nII. Some graduates are doctors.', _SYL,
               'The singers may overlap only graduates who are not doctors, so I does not follow. All doctors are '
               'graduates, so some graduates are doctors (II).', fixed=True, ans=1),
            _q('m1r21', 'Statements: No pencil is a pen. All pens are markers.\nConclusions:\n'
                        'I. Some markers are not pencils.\nII. No marker is a pencil.', _SYL,
               'The markers that are pens are not pencils, so I follows. Pencils could still be markers outside '
               'the pens, so II does not.', fixed=True, ans=0),
            _q('m1r22', '1 January 2027 is a Friday. What day of the week is 1 March 2027?',
               ['Monday', 'Sunday', 'Tuesday', 'Saturday'],
               'January has 31 days and February 2027 has 28, so 1 March is 59 days later. 59 = 8 weeks + 3 days, '
               'and three days after Friday is Monday.'),
            _q('m1r23', 'What is the angle between the hands of a clock at 3:30?', ['75°', '90°', '60°', '80°'],
               'Angle = |30 × hours − 5.5 × minutes| = |90 − 165| = 75°.'),
            _q('m1r24', 'In a class of 50 students, 30 play cricket, 25 play football and 10 play both. How many '
                        'play neither?', ['5', '10', '15', '0'],
               'At least one game: 30 + 25 − 10 = 45. Neither: 50 − 45 = 5.'),
            _q('m1r25', 'Which word cannot be made from the letters of EDUCATION?',
               ['STATION', 'CAUTION', 'NOTICE', 'AUCTION'],
               'EDUCATION has no S and only one T, so STATION cannot be made.'),
        ]},
        {'key': 'ga', 'name': 'General Awareness', 'questions': [
            _q('m1g01', 'Which Article of the Constitution of India abolishes untouchability?',
               ['Article 17', 'Article 14', 'Article 21', 'Article 32'],
               'Article 17 abolishes untouchability and forbids its practice in any form.'),
            _q('m1g02', 'Who was the first President of India?',
               ['Dr Rajendra Prasad', 'Dr S. Radhakrishnan', 'Dr Zakir Husain', 'V. V. Giri'],
               'Dr Rajendra Prasad was President from 1950 to 1962.'),
            _q('m1g03', 'In which year was the Battle of Plassey fought?', ['1757', '1764', '1857', '1761'],
               'The Battle of Plassey was fought in 1757; Buxar was in 1764 and the third battle of Panipat in 1761.'),
            _q('m1g04', 'Which planet is known as the Red Planet?', ['Mars', 'Jupiter', 'Venus', 'Mercury'],
               'Iron oxide on its surface gives Mars its reddish colour.'),
            _q('m1g05', 'What is the chemical symbol of sodium?', ['Na', 'So', 'Sd', 'S'],
               'Na comes from natrium, the Latin name for sodium. S is sulphur.'),
            _q('m1g06', 'Which vitamin does the human skin make when exposed to sunlight?',
               ['Vitamin D', 'Vitamin A', 'Vitamin C', 'Vitamin K'],
               'Ultraviolet light helps the skin make vitamin D.'),
            _q('m1g07', 'Which is the largest state of India by area?',
               ['Rajasthan', 'Madhya Pradesh', 'Maharashtra', 'Uttar Pradesh'],
               'Rajasthan is the largest state by area; Madhya Pradesh is second.'),
            _q('m1g08', 'The Tropic of Cancer does NOT pass through which of these states?',
               ['Odisha', 'Gujarat', 'Rajasthan', 'Madhya Pradesh'],
               'The Tropic of Cancer crosses Gujarat, Rajasthan, Madhya Pradesh, Chhattisgarh, Jharkhand, West '
               'Bengal, Tripura and Mizoram, but not Odisha.'),
            _q('m1g09', 'Who founded the Indian National Congress in 1885?',
               ['A. O. Hume', 'Dadabhai Naoroji', 'W. C. Bonnerjee', 'Surendranath Banerjee'],
               'Allan Octavian Hume founded it; W. C. Bonnerjee presided over its first session.'),
            _q('m1g10', 'The Indus Valley site of Mohenjo-daro is in present-day:',
               ['Pakistan', 'India', 'Afghanistan', 'Bangladesh'],
               'Mohenjo-daro is in the Sindh province of Pakistan.'),
            _q('m1g11', 'What is the SI unit of electrical resistance?', ['Ohm', 'Volt', 'Ampere', 'Watt'],
               'Resistance is measured in ohms; volt is for potential difference and ampere for current.'),
            _q('m1g12', 'Which gas do green plants take in for photosynthesis?',
               ['Carbon dioxide', 'Oxygen', 'Nitrogen', 'Hydrogen'],
               'Plants use carbon dioxide and water, with sunlight, to make glucose, and they release oxygen.'),
            _q('m1g13', 'Fundamental Duties were added to the Constitution by which Amendment?',
               ['42nd Amendment', '44th Amendment', '24th Amendment', '73rd Amendment'],
               'The 42nd Amendment of 1976 added Part IV-A with the Fundamental Duties.'),
            _q('m1g14', 'What is the maximum strength of the Rajya Sabha allowed by the Constitution?',
               ['250', '245', '238', '552'],
               'Up to 250 members: up to 238 elected and 12 nominated by the President.'),
            _q('m1g15', 'Who wrote "The Discovery of India"?',
               ['Jawaharlal Nehru', 'Mahatma Gandhi', 'B. R. Ambedkar', 'Rabindranath Tagore'],
               'Jawaharlal Nehru wrote it while in Ahmednagar Fort prison during 1942 to 1946.'),
            _q('m1g16', 'Who is called the "Iron Man of India"?',
               ['Sardar Vallabhbhai Patel', 'Subhas Chandra Bose', 'Bal Gangadhar Tilak', 'Lala Lajpat Rai'],
               'Sardar Patel earned the title for uniting the princely states with India.'),
            _q('m1g17', 'What is the pH of pure water at 25 °C?', ['7', '0', '14', '1'],
               'Pure water is neutral, with a pH of 7.'),
            _q('m1g18', 'Which is the largest gland in the human body?',
               ['Liver', 'Pancreas', 'Thyroid', 'Pituitary'],
               'The liver is the largest gland; it also makes bile.'),
            _q('m1g19', 'Gir National Park is best known for which animal?',
               ['Asiatic lion', 'One-horned rhinoceros', 'Bengal tiger', 'Snow leopard'],
               'Gir in Gujarat is the only wild home of the Asiatic lion.'),
            _q('m1g20', 'In which year was the Reserve Bank of India established?', ['1935', '1947', '1949', '1969'],
               'The RBI began work on 1 April 1935; it was nationalised in 1949.'),
            _q('m1g21', 'Kathakali is a classical dance form of which state?',
               ['Kerala', 'Tamil Nadu', 'Odisha', 'Manipur'],
               'Kathakali is from Kerala. Bharatanatyam is from Tamil Nadu, Odissi from Odisha and Manipuri from '
               'Manipur.'),
            _q('m1g22', 'Which Mughal emperor built the Taj Mahal?', ['Shah Jahan', 'Akbar', 'Jahangir', 'Aurangzeb'],
               'Shah Jahan built it in Agra in memory of his wife Mumtaz Mahal.'),
            _q('m1g23', 'What is the approximate speed of light in a vacuum?',
               ['3 × 10⁸ m/s', '3 × 10⁶ m/s', '3 × 10⁵ m/s', '3 × 10¹⁰ m/s'],
               'Light travels at about 3 × 10⁸ metres per second (3 lakh km per second).'),
            _q('m1g24', 'Which of these is a Kharif crop?', ['Rice', 'Wheat', 'Mustard', 'Gram'],
               'Kharif crops are sown with the monsoon; rice is one. Wheat, mustard and gram are Rabi crops.'),
            _q('m1g25', 'Which river is the longest in India?', ['Ganga', 'Godavari', 'Yamuna', 'Narmada'],
               'The Ganga is the longest river in India; the Godavari is the longest in peninsular India.'),
        ]},
        {'key': 'quant', 'name': 'Quantitative Aptitude', 'questions': [
            _q('m1q01', 'If 20% of a number is 45, what is 35% of the same number?',
               ['78.75', '76.5', '80.25', '72'], '1% = 45 ÷ 20 = 2.25, so 35% = 2.25 × 35 = 78.75.'),
            _q('m1q02', 'A shopkeeper sells a chair for ₹1,560 after a 20% discount. What is its marked price?',
               ['₹1,950', '₹1,872', '₹1,900', '₹2,000'], 'Selling price is 80% of the marked price: 1,560 ÷ 0.8 = 1,950.'),
            _q('m1q03', 'The cost price and selling price of an article are in the ratio 5 : 6. What is the profit '
                        'percent?', ['20%', '16⅔%', '25%', '18%'],
               'Take CP = 5, SP = 6. Profit = 1 on 5 = 20%.'),
            _q('m1q04', '₹5,400 is divided among A, B and C in the ratio 2 : 3 : 4. What is C\'s share?',
               ['₹2,400', '₹1,200', '₹1,800', '₹2,700'], '9 parts = 5,400, so one part = 600 and C gets 4 × 600 = 2,400.'),
            _q('m1q05', 'The average of six numbers is 42. The average of the first four is 40. What is the average '
                        'of the last two?', ['46', '44', '48', '45'],
               'Total = 252; first four = 160; last two = 92, so their average is 46.'),
            _q('m1q06', 'What is the simple interest on ₹6,000 at 9% a year for 2½ years?',
               ['₹1,350', '₹1,250', '₹1,450', '₹1,500'], '6,000 × 9 × 2.5 ÷ 100 = 1,350.'),
            _q('m1q07', 'What is the compound interest on ₹12,500 for 2 years at 8% a year, compounded annually?',
               ['₹2,080', '₹2,000', '₹2,100', '₹1,980'],
               'Two years at 8% is 8 + 8 + 0.64 = 16.64% of 12,500 = 2,080.'),
            _q('m1q08', 'A can do a job in 15 days and B in 10 days. How long will they take together?',
               ['6 days', '5 days', '7.5 days', '12.5 days'], '15 × 10 ÷ (15 + 10) = 150 ÷ 25 = 6 days.'),
            _q('m1q09', 'What is 72 km/h in metres per second?', ['20 m/s', '18 m/s', '22 m/s', '25 m/s'],
               'Multiply by 5/18: 72 × 5 ÷ 18 = 20 m/s.'),
            _q('m1q10', 'What is the median of 3, 7, 9, 2, 5, 8?', ['6', '5', '7', '5.5'],
               'In order: 2, 3, 5, 7, 8, 9. With six values the median is the average of the middle two: '
               '(5 + 7) ÷ 2 = 6.'),
            _q('m1q11', 'A 300 m long train running at 72 km/h crosses a 200 m long platform. How long does it take?',
               ['25 seconds', '20 seconds', '30 seconds', '15 seconds'],
               'Distance = 300 + 200 = 500 m; speed = 20 m/s; time = 25 seconds.'),
            _q('m1q12', 'A boat goes at 12 km/h in still water and the stream flows at 3 km/h. How long will it take '
                        'to go 45 km downstream?', ['3 hours', '5 hours', '4 hours', '2.5 hours'],
               'Downstream speed = 12 + 3 = 15 km/h, so 45 ÷ 15 = 3 hours.'),
            _q('m1q13', '60 litres of a mixture has milk and water in the ratio 2 : 1. How much water must be added '
                        'to make the ratio 1 : 1?', ['20 litres', '10 litres', '15 litres', '25 litres'],
               'Milk = 40 L, water = 20 L. For 1 : 1 water must be 40 L, so add 20 L.'),
            _q('m1q14', 'If x + 1/x = 5, what is x² + 1/x²?', ['23', '25', '27', '21'],
               'Square both sides: x² + 2 + 1/x² = 25, so x² + 1/x² = 23.'),
            _q('m1q15', 'If a + b = 10 and ab = 21, what is a² + b²?', ['58', '79', '62', '42'],
               'a² + b² = (a + b)² − 2ab = 100 − 42 = 58.'),
            _q('m1q16', 'If a + b = 5 and ab = 6, what is a³ + b³?', ['35', '45', '25', '30'],
               'a³ + b³ = (a + b)³ − 3ab(a + b) = 125 − 90 = 35.'),
            _q('m1q17', 'The angles of a triangle are in the ratio 2 : 3 : 4. What is the largest angle?',
               ['80°', '60°', '90°', '75°'], '9 parts = 180°, so one part = 20° and the largest is 4 × 20° = 80°.'),
            _q('m1q18', 'What is each interior angle of a regular hexagon?', ['120°', '108°', '135°', '150°'],
               'Sum of interior angles = (6 − 2) × 180° = 720°; 720° ÷ 6 = 120°.'),
            _q('m1q19', 'A point is 13 cm from the centre of a circle of radius 5 cm. How long is the tangent from '
                        'the point to the circle?', ['12 cm', '8 cm', '10 cm', '18 cm'],
               'The tangent meets the radius at a right angle: √(13² − 5²) = √144 = 12 cm.'),
            _q('m1q20', 'The circumference of a circle is 44 cm. What is its area? (Take π = 22/7.)',
               ['154 cm²', '144 cm²', '164 cm²', '176 cm²'], '2πr = 44 gives r = 7, so area = 22/7 × 49 = 154 cm².'),
            _q('m1q21', 'What is the volume of a cylinder of radius 7 cm and height 10 cm? (Take π = 22/7.)',
               ['1,540 cm³', '1,450 cm³', '1,640 cm³', '1,240 cm³'], 'πr²h = 22/7 × 49 × 10 = 1,540 cm³.'),
            _q('m1q22', 'What is the total surface area of a cube with an edge of 6 cm?',
               ['216 cm²', '144 cm²', '196 cm²', '256 cm²'], '6 × 6² = 216 cm².'),
            _q('m1q23', 'What is the value of sin 30° × cos 60° + tan 45°?', ['5/4', '3/4', '1', '3/2'],
               '(1/2) × (1/2) + 1 = 1/4 + 1 = 5/4.'),
            _q('m1q24', 'If tan θ = 3/4 and θ is acute, what is sin θ?', ['3/5', '4/5', '3/4', '5/3'],
               'Opposite 3, adjacent 4, so the hypotenuse is 5 and sin θ = 3/5.'),
            _q('m1q25', 'From a point 30 m from the foot of a tower, the angle of elevation of its top is 60°. How '
                        'tall is the tower?', ['30√3 m', '30 m', '10√3 m', '60 m'],
               'tan 60° = height ÷ 30, and tan 60° = √3, so the height is 30√3 m (about 52 m).'),
        ]},
        {'key': 'english', 'name': 'English Comprehension', 'questions': [
            _q('m1e01', 'Choose the word closest in meaning to ABUNDANT.', ['Plentiful', 'Scarce', 'Rare', 'Empty'],
               'Abundant means available in large amounts, so plentiful.'),
            _q('m1e02', 'Choose the word opposite in meaning to ANCIENT.', ['Modern', 'Old', 'Historic', 'Aged'],
               'Ancient means very old; its opposite is modern.'),
            _q('m1e03', 'Choose the word closest in meaning to CANDID.', ['Frank', 'Secretive', 'Shy', 'Clever'],
               'A candid person says openly what they think: frank.'),
            _q('m1e04', 'Choose the word opposite in meaning to EXPAND.', ['Contract', 'Enlarge', 'Extend', 'Grow'],
               'To expand is to become larger; to contract is to become smaller.'),
            _q('m1e05', 'Choose the meaning of the idiom "a piece of cake".',
               ['Something very easy', 'A small reward', 'A sweet dish', 'A small share'],
               '"The test was a piece of cake" means it was very easy.'),
            _q('m1e06', 'Choose the meaning of the idiom "to burn the midnight oil".',
               ['To study or work late at night', 'To waste money', 'To start a fire', 'To be very angry'],
               'It means staying up late to work or study.'),
            _q('m1e07', 'One word for "a person who does not believe in the existence of God":',
               ['Atheist', 'Theist', 'Pagan', 'Agnostic'],
               'An atheist does not believe in God. An agnostic believes it cannot be known; a theist believes.'),
            _q('m1e08', 'One word for "a person who knows many languages":',
               ['Polyglot', 'Linguist', 'Bilingual', 'Translator'],
               'A polyglot speaks many languages. Bilingual means two languages only.'),
            _q('m1e09', 'Choose the correctly spelt word.', ['Accommodate', 'Acommodate', 'Accomodate', 'Acomodate'],
               'Accommodate has a double c and a double m.'),
            _q('m1e10', 'Choose the correctly spelt word.', ['Necessary', 'Neccessary', 'Necesary', 'Neccesary'],
               'Necessary has one c and a double s.'),
            _err('m1e11', ['He do not like', 'coffee in', 'the morning.'], 0,
                 'With "he", the verb is "does": "He does not like coffee in the morning."'),
            _err('m1e12', ['Each of the boys', 'have finished', 'their work.'], 1,
                 '"Each" is singular, so the verb is "has finished".'),
            _err('m1e13', ['My brother and I', 'went to the market', 'and buyed some fruits.'], 2,
                 'The past tense of "buy" is "bought".'),
            _err('m1e14', ['She has been living', 'in this city', 'for ten years.'], 3,
                 'The sentence is correct: "for" is used with a length of time.'),
            _q('m1e15', 'Fill in the blank: She has been working here ____ 2019.', ['since', 'for', 'from', 'by'],
               '"Since" is used with a point in time (2019); "for" is used with a length of time.'),
            _q('m1e16', 'Fill in the blank: He is very fond ____ music.', ['of', 'with', 'for', 'about'],
               'The correct phrase is "fond of".'),
            _q('m1e17', 'Fill in the blank: Neither the teacher nor the students ____ present.',
               ['were', 'was', 'is', 'has been'],
               'With "neither … nor", the verb agrees with the nearer subject, "students", which is plural.'),
            _q('m1e18', 'Choose the passive form of: The cat chased the mouse.',
               ['The mouse was chased by the cat.', 'The mouse is chased by the cat.',
                'The mouse has been chased by the cat.', 'The mouse was being chased by the cat.'],
               'Simple past active (chased) becomes "was chased" in the passive.'),
            _q('m1e19', 'Choose the passive form of: They are building a new bridge.',
               ['A new bridge is being built by them.', 'A new bridge is built by them.',
                'A new bridge was being built by them.', 'A new bridge has been built by them.'],
               'Present continuous (are building) becomes "is being built".'),
            _q('m1e20', 'Choose the indirect form of: He said, "I am tired."',
               ['He said that he was tired.', 'He said that I am tired.', 'He said that he is tired.',
                'He told that he was tired.'],
               'After "said", "I am" becomes "he was".'),
            _q('m1e21', 'Choose the indirect form of: She said to me, "Close the door."',
               ['She told me to close the door.', 'She said me to close the door.', 'She told me close the door.',
                'She asked that I closed the door.'],
               'An order is reported with "told" + object + "to" + verb.'),
            _q('m1e22', 'Choose the correct form of the underlined part: I look forward TO MEET you.',
               ['to meeting', 'for meeting', 'to meet', 'meeting'],
               'In "look forward to", "to" is a preposition, so it takes the -ing form: "to meeting".'),
            _q('m1e23', 'Choose the word closest in meaning to DILIGENT.', ['Hard-working', 'Lazy', 'Careless', 'Clever'],
               'A diligent person works carefully and steadily.'),
            _q('m1e24', 'Choose the word opposite in meaning to GENEROUS.', ['Stingy', 'Kind', 'Liberal', 'Noble'],
               'Generous means giving freely; stingy means unwilling to give or spend.'),
            _q('m1e25', 'Choose the meaning of the idiom "once in a blue moon".',
               ['Very rarely', 'Every night', 'At midnight', 'Very often'],
               '"He visits once in a blue moon" means he hardly ever visits.'),
        ]},
    ],
}

MOCKS = [MOCK_1]
MOCKS_BY_SLUG = {m['slug']: m for m in MOCKS}
