"""
SSC CGL General Awareness practice.

The syllabus follows the Notice of Combined Graduate Level Examination, 2026
(ssc.gov.in, uploaded 21.05.2026): para 13.10.2 (Tier-I General Awareness)
and para 13.11.4 (Tier-II, Paper-I, Section-II, Part B). The notice describes
the area in prose (history, culture, geography, economic scene, general
policy, scientific research, current events and everyday science); the topic
headings below are our split of that text. Pattern figures: paras 13.8 and 13.9.

Same data shape as cgl_quant.py. Only stable, static facts are used here;
current affairs change every year and are left to a monthly source.
Question ids are permanent and must not clash with other CGL modules.
"""
from .cgl_quant import NOTICE  # noqa: F401
from .cgl_mocks import _q

PATTERN = [
    ('Tier-I', 'General Awareness', '25 questions, 50 marks',
     'One hour for all four subjects, with a 15-minute timer for each subject',
     '0.50 mark cut for each wrong answer', 'Graduation level, in Hindi and English'),
    ('Tier-II, Paper-I', 'General Awareness (Section-II, Part B)', '25 questions, 3 marks each',
     'One hour for Section-II, with a 20-minute timer for General Awareness',
     '1 mark cut for each wrong answer', 'In Hindi and English'),
]

SYLLABUS = [
    ('History', [
        ('Ancient India', 'history', 'ancient-indian-history-gk-practice', ''),
        ('Medieval India', 'history', 'medieval-indian-history-gk-practice', ''),
        ('Modern India and the freedom struggle', 'history', 'modern-india-freedom-struggle-gk-practice', ''),
    ]),
    ('Culture', [
        ('Dance, music, festivals and monuments', 'art-culture', None, ''),
        ('Books and authors', 'art-culture', None, ''),
    ]),
    ('Geography', [
        ('Physical geography of India', 'geography', 'indian-geography-gk-practice', ''),
        ('Rivers, soils, crops and resources', 'geography', 'indian-geography-gk-practice', ''),
        ('World geography and India\'s neighbours', None, None, ''),
    ]),
    ('Polity and general policy', [
        ('Constitution: Articles, Parts and Amendments', 'polity', 'indian-polity-basics-gk-practice', ''),
        ('Parliament, President and the courts', 'polity', 'indian-polity-basics-gk-practice', ''),
        ('Government schemes and policies', None, None, ''),
    ]),
    ('Economic scene', [
        ('Banking, the RBI and budget basics', 'economy', None, ''),
        ('Taxes, GST and economic terms', 'economy', None, ''),
    ]),
    ('Science and scientific research', [
        ('Physics in everyday life', 'science', 'general-science-physics-gk-practice', ''),
        ('Chemistry in everyday life', 'science', 'general-science-chemistry-gk-practice', ''),
        ('Biology and the human body', 'science', 'general-science-biology-gk-practice', ''),
        ('Space, defence and scientific research', None, None, ''),
    ]),
    ('Current events', [
        ('National and international events, awards, sports and appointments', None,
         'current-affairs-government-exams-best-sources', 'Changes every year: follow one monthly source'),
    ]),
]

TOPICS = [
    {
        'slug': 'polity',
        'name': 'Indian Polity',
        'name_hi': 'भारतीय राजव्यवस्था',
        'tutorial': 'indian-polity-basics-gk-practice',
        'title': 'SSC CGL Polity GK: 12 Practice Questions',
        'h1': 'SSC CGL Polity Practice: Constitution, Parliament and Key Articles',
        'meta': 'SSC CGL polity practice: the Articles, Parts and Amendments that are asked most, common traps, and '
                '12 questions with explanations.',
        'why': 'Polity is the most predictable part of General Awareness. The same Articles, Parts and Amendments '
               'come back every year, so a few hours of focused revision gives steady marks.',
        'must_know': [
            'Part III (Articles 12 to 35) holds the Fundamental Rights, Part IV (Articles 36 to 51) the Directive '
            'Principles, and Part IV-A (Article 51A) the Fundamental Duties.',
            'Key Articles: 14 equality before law, 17 abolition of untouchability, 19 six freedoms, 21 life and '
            'personal liberty, 21A education, 32 constitutional remedies, 368 amendment.',
            'Emergencies: Article 352 national emergency, 356 President\'s Rule in a state, 360 financial emergency.',
            'Borrowed features: parliamentary system from the UK, Fundamental Rights from the USA, Directive '
            'Principles from Ireland, emergency powers from Germany, a federation with a strong centre from Canada.',
            'Big Amendments: 42nd (1976) added Fundamental Duties; 44th (1978) moved the right to property out of '
            'Fundamental Rights; 61st lowered the voting age to 18; 73rd and 74th set up local bodies; 86th made '
            'education a Fundamental Right.',
        ],
        'shortcuts': [
            'Learn Articles in ranges by Part, not one at a time. If you know the range, you can rule out options.',
            'Emergency trio: 352, 356, 360. The middle one (356) is the state one.',
            'For "borrowed from" questions link one word to each country: rights–USA, directives–Ireland, '
            'parliament–UK, emergency–Germany.',
        ],
        'traps': [
            'Adopted is not the same as commenced: the Constitution was adopted on 26 November 1949 and came into '
            'force on 26 January 1950.',
            'The Vice-President chairs the Rajya Sabha. The Speaker presides over the Lok Sabha and over joint '
            'sittings.',
            'Education became a Fundamental Right through Article 21A (86th Amendment, 2002). Article 45 now deals '
            'with early childhood care.',
        ],
        'examples': [
            ('Which Article lets a citizen go straight to the Supreme Court when a Fundamental Right is violated?',
             ['Fundamental Rights are in Part III, Articles 12 to 35, so the answer lies in that range.',
              'Remedies come at the end of that Part: Article 32, the Right to Constitutional Remedies.',
              'Do not confuse it with Article 226, under which High Courts issue writs.']),
            ('A tax bill is first introduced in the Rajya Sabha. Is this allowed?',
             ['A bill only about taxes is a Money Bill (Article 110).',
              'Under Article 109 a Money Bill can be introduced only in the Lok Sabha.',
              'So it is not allowed. The Rajya Sabha can only suggest changes, within 14 days.']),
        ],
        'questions': [
            _q('gp01', 'Which Article of the Constitution provides equality before law?',
               ['Article 14', 'Article 19', 'Article 21', 'Article 32'],
               'Article 14 guarantees equality before law and equal protection of the laws.'),
            _q('gp02', 'Free and compulsory education for children aged 6 to 14 is a Fundamental Right under:',
               ['Article 21A', 'Article 45', 'Article 24', 'Article 51A'],
               'Article 21A was added by the 86th Amendment in 2002.'),
            _q('gp03', 'The Directive Principles of State Policy are in which Part of the Constitution?',
               ['Part IV', 'Part III', 'Part IV-A', 'Part V'],
               'Part IV (Articles 36 to 51). Part III is Fundamental Rights; Part IV-A is Fundamental Duties.'),
            _q('gp04', 'The idea of Directive Principles was taken from the constitution of which country?',
               ['Ireland', 'USA', 'United Kingdom', 'Canada'],
               'The Directive Principles were modelled on the Irish constitution.'),
            _q('gp05', 'Who is the ex-officio Chairman of the Rajya Sabha?',
               ['The Vice-President', 'The President', 'The Speaker of the Lok Sabha', 'The Prime Minister'],
               'Article 64 makes the Vice-President the ex-officio Chairman of the Council of States.'),
            _q('gp06', 'A Money Bill can be introduced only in:',
               ['The Lok Sabha', 'The Rajya Sabha', 'Either House', 'A joint sitting of both Houses'],
               'Article 109: a Money Bill starts only in the Lok Sabha.'),
            _q('gp07', 'Who decides whether a bill is a Money Bill?',
               ['The Speaker of the Lok Sabha', 'The President', 'The Finance Minister',
                'The Chairman of the Rajya Sabha'],
               'Under Article 110(3) the Speaker\'s decision on this is final.'),
            _q('gp08', 'A national emergency is declared under which Article?',
               ['Article 352', 'Article 356', 'Article 360', 'Article 368'],
               '352 is national emergency, 356 President\'s Rule in a state, 360 financial emergency.'),
            _q('gp09', 'How many Fundamental Duties are there in the Constitution today?', ['11', '10', '12', '9'],
               'The 42nd Amendment added 10; the 86th Amendment added the eleventh (education of children).'),
            _q('gp10', 'On which date was the Constitution of India adopted?',
               ['26 November 1949', '26 January 1950', '15 August 1947', '9 December 1946'],
               'It was adopted on 26 November 1949 (Constitution Day) and came into force on 26 January 1950.'),
            _q('gp11', 'What is the term of a member of the Rajya Sabha?', ['6 years', '5 years', '4 years', '2 years'],
               'Members serve six years; one-third of them retire every two years.'),
            _q('gp12', 'Which Schedule of the Constitution lists the official languages?',
               ['Eighth Schedule', 'Seventh Schedule', 'Tenth Schedule', 'Ninth Schedule'],
               'The Eighth Schedule lists 22 languages. The Seventh has the Union, State and Concurrent Lists; the '
               'Tenth covers anti-defection.'),
        ],
        'summary_hi': [
            'भाग III (अनुच्छेद 12–35) मौलिक अधिकार, भाग IV (36–51) नीति निदेशक तत्व, भाग IV-A (51A) मौलिक कर्तव्य।',
            'आपातकाल: 352 राष्ट्रीय, 356 राज्य में राष्ट्रपति शासन, 360 वित्तीय।',
            'संविधान 26 नवंबर 1949 को अपनाया गया और 26 जनवरी 1950 को लागू हुआ।',
            'राज्यसभा के सभापति उपराष्ट्रपति हैं; धन विधेयक केवल लोकसभा में पेश होता है।',
        ],
    },
    {
        'slug': 'history',
        'name': 'Indian History',
        'name_hi': 'भारतीय इतिहास',
        'tutorial': 'modern-india-freedom-struggle-gk-practice',
        'title': 'SSC CGL History GK: 12 Practice Questions',
        'h1': 'SSC CGL History Practice: Ancient, Medieval and Modern India',
        'meta': 'SSC CGL history practice: a timeline from the Harappans to 1947, dynasty orders, freedom-struggle '
                'dates, common traps and 12 questions with explanations.',
        'why': 'History usually gives three to five General Awareness questions in Tier-I. Most of them test order '
               'and dates, so a clean timeline in your head is worth more than long notes.',
        'must_know': [
            'Big frame: Harappan civilisation (about 2600 to 1900 BCE), Mauryas (about 321 to 185 BCE), Guptas '
            '(4th to 6th century CE), Delhi Sultanate (1206 to 1526), Mughals (1526 to 1857), Crown rule (1858 to '
            '1947).',
            'Battles: Tarain 1191 and 1192, Panipat 1526, 1556 and 1761, Plassey 1757, Buxar 1764.',
            'Freedom struggle order: Congress founded 1885, Partition of Bengal 1905, Champaran 1917, Jallianwala '
            'Bagh 1919, Non-Cooperation 1920 to 1922, Dandi March 1930, Quit India 1942.',
            'Buddha\'s four places: born at Lumbini, enlightened at Bodh Gaya, first sermon at Sarnath, died at '
            'Kushinagar.',
            'Delhi Sultanate dynasties in order: Slave (Mamluk), Khalji, Tughlaq, Sayyid, Lodi.',
        ],
        'shortcuts': [
            'Learn events with their year and in order. Many questions ask which came first.',
            'Remember the six great Mughals as Babur, Humayun, Akbar, Jahangir, Shah Jahan, Aurangzeb.',
            'Keep a two-column list of "leader – slogan or book". These questions are common and quick.',
        ],
        'traps': [
            'A. O. Hume founded the Congress; W. C. Bonnerjee presided over its first session. Read whether the '
            'question asks "founded" or "presided".',
            'Bengal was partitioned in 1905. The partition was annulled in 1911, the same year the capital was moved '
            'to Delhi.',
            'Chandragupta Maurya (Maurya dynasty) and Chandragupta I and II (Gupta dynasty) are different kings.',
        ],
        'examples': [
            ('Arrange in order: Quit India, Dandi March, Non-Cooperation, Champaran.',
             ['Write the years: Champaran 1917, Non-Cooperation 1920, Dandi March 1930, Quit India 1942.',
              'So the order is Champaran, Non-Cooperation, Dandi March, Quit India.']),
            ('Where did Gautama Buddha attain enlightenment?',
             ['Recall the four places in the order of his life: Lumbini, Bodh Gaya, Sarnath, Kushinagar.',
              'Enlightenment is the second: Bodh Gaya, under the Bodhi tree.']),
        ],
        'questions': [
            _q('gh01', 'A dockyard of the Harappan civilisation has been found at:',
               ['Lothal', 'Kalibangan', 'Harappa', 'Banawali'],
               'Lothal in Gujarat had a brick dockyard, showing sea trade.'),
            _q('gh02', 'Where did Gautama Buddha give his first sermon?', ['Sarnath', 'Bodh Gaya', 'Kushinagar', 'Lumbini'],
               'The first sermon, at the deer park in Sarnath near Varanasi, is called Dharmachakra Pravartana.'),
            _q('gh03', 'Who wrote the Arthashastra?', ['Kautilya', 'Kalidasa', 'Banabhatta', 'Megasthenes'],
               'Kautilya (Chanakya), adviser to Chandragupta Maurya, wrote this work on statecraft.'),
            _q('gh04', 'Which Gupta ruler is called the "Napoleon of India"?',
               ['Samudragupta', 'Chandragupta II', 'Skandagupta', 'Kumaragupta I'],
               'Historian V. A. Smith called Samudragupta this because of his many conquests.'),
            _q('gh05', 'Who founded the Slave (Mamluk) dynasty of the Delhi Sultanate?',
               ['Qutb-ud-din Aibak', 'Iltutmish', 'Balban', 'Alauddin Khalji'],
               'Qutb-ud-din Aibak founded it in 1206.'),
            _q('gh06', 'Which Mughal emperor started the Din-i-Ilahi?', ['Akbar', 'Babur', 'Humayun', 'Jahangir'],
               'Akbar started Din-i-Ilahi in 1582.'),
            _q('gh07', 'Which Vijayanagara ruler wrote the Telugu work "Amuktamalyada"?',
               ['Krishnadevaraya', 'Harihara I', 'Bukka I', 'Devaraya II'],
               'Krishnadevaraya of the Tuluva dynasty wrote it.'),
            _q('gh08', 'The Revolt of 1857 began at:', ['Meerut', 'Delhi', 'Kanpur', 'Lucknow'],
               'Sepoys rose at Meerut on 10 May 1857 and marched to Delhi.'),
            _q('gh09', 'In which year was Bengal partitioned?', ['1905', '1911', '1909', '1919'],
               'Lord Curzon partitioned Bengal in 1905; it was annulled in 1911.'),
            _q('gh10', 'Gandhiji called off the Non-Cooperation Movement after the violence at:',
               ['Chauri Chaura', 'Jallianwala Bagh', 'Champaran', 'Kakori'],
               'A police station was burnt at Chauri Chaura in February 1922, and Gandhiji stopped the movement.'),
            _q('gh11', 'In which year was the Quit India Movement launched?', ['1942', '1940', '1945', '1930'],
               'It was launched at the Bombay session of the Congress on 8 August 1942.'),
            _q('gh12', 'Who said, "Swaraj is my birthright and I shall have it"?',
               ['Bal Gangadhar Tilak', 'Gopal Krishna Gokhale', 'Lala Lajpat Rai', 'Bipin Chandra Pal'],
               'Tilak, one of the Lal-Bal-Pal leaders, made this declaration.'),
        ],
        'summary_hi': [
            'समयरेखा याद रखें: हड़प्पा, मौर्य, गुप्त, दिल्ली सल्तनत (1206–1526), मुगल (1526–1857)।',
            'युद्ध: तराइन 1191/1192, पानीपत 1526/1556/1761, प्लासी 1757, बक्सर 1764।',
            'स्वतंत्रता संग्राम: 1905 बंगाल विभाजन, 1917 चंपारण, 1919 जलियांवाला, 1930 दांडी, 1942 भारत छोड़ो।',
            'बुद्ध: जन्म लुंबिनी, ज्ञान बोधगया, पहला उपदेश सारनाथ, निर्वाण कुशीनगर।',
        ],
    },
    {
        'slug': 'geography',
        'name': 'Indian Geography',
        'name_hi': 'भारतीय भूगोल',
        'tutorial': 'indian-geography-gk-practice',
        'title': 'SSC CGL Geography GK: 12 Practice Questions',
        'h1': 'SSC CGL Geography Practice: Rivers, Soils, Passes and Places in India',
        'meta': 'SSC CGL geography practice: India\'s extent, rivers, soils, crops, passes and neighbours, common '
                'traps, and 12 questions with explanations.',
        'why': 'Geography questions in CGL are mostly about India: where something is, which river or soil, and the '
               '"largest, longest, highest" type. A map and a list of superlatives cover most of them.',
        'must_know': [
            'India lies between about 8°4′ N and 37°6′ N, and 68°7′ E and 97°25′ E. Indian Standard Time is based '
            'on 82°30′ E, 5 hours 30 minutes ahead of GMT.',
            'Narmada and Tapi flow west into the Arabian Sea through rift valleys and form estuaries. The Mahanadi, '
            'Godavari, Krishna and Kaveri flow east into the Bay of Bengal and form deltas.',
            'Soils: black (regur) soil suits cotton, alluvial soil suits wheat and rice, laterite forms in heavy '
            'rain areas, and red soil gets its colour from iron.',
            'Neighbours by land: Pakistan, Afghanistan, China, Nepal, Bhutan, Bangladesh and Myanmar. Sri Lanka is '
            'across the Palk Strait.',
            'Passes: Zoji La links Srinagar and Leh, Nathu La links Sikkim and Tibet, Shipki La links Himachal and '
            'Tibet, Bomdi La is in Arunachal Pradesh.',
        ],
        'shortcuts': [
            'Learn with a blank map. Placing a fact on a map makes it far easier to recall than a list.',
            'Keep one list of superlatives: largest state, longest river, highest dam, wettest place, and so on.',
            'Group facts by state: lake, dance, national park and crop for each state together.',
        ],
        'traps': [
            'Indira Point (Great Nicobar) is India\'s southernmost point. Kanyakumari is the southern tip of the '
            'mainland.',
            'Tehri is the highest dam in India; Hirakud is the longest.',
            'Mawsynram and Cherrapunji are both in Meghalaya; Mawsynram gets more rain.',
        ],
        'examples': [
            ('Which of these rivers flows west and does not form a delta: Godavari, Narmada, Krishna, Mahanadi?',
             ['West-flowing rivers run through narrow rift valleys and end in estuaries, not deltas.',
              'Of the four, only the Narmada flows west, so it is the answer.']),
            ('Which crop grows best in black soil?',
             ['Black soil holds moisture well and is rich in lime, iron and magnesium.',
              'It is also called black cotton soil because cotton grows best in it.']),
        ],
        'questions': [
            _q('gg01', 'Which is the southernmost point of India?',
               ['Indira Point', 'Kanyakumari', 'Rameswaram', 'Point Calimere'],
               'Indira Point on Great Nicobar is the southernmost point; Kanyakumari is the tip of the mainland.'),
            _q('gg02', 'Indian Standard Time is based on which longitude?', ['82°30′ E', '80° E', '77°30′ E', '85° E'],
               'IST is taken from 82°30′ E, which is 5 hours 30 minutes ahead of GMT.'),
            _q('gg03', 'Which of these rivers flows west into the Arabian Sea?',
               ['Narmada', 'Godavari', 'Krishna', 'Mahanadi'],
               'The Narmada flows west through a rift valley. The other three flow east into the Bay of Bengal.'),
            _q('gg04', 'Which is the highest peak of the Western Ghats?',
               ['Anamudi', 'Doddabetta', 'Mahendragiri', 'Guru Shikhar'],
               'Anamudi in Kerala is the highest peak in South India. Guru Shikhar is in the Aravallis.'),
            _q('gg05', 'Black soil is best suited for growing:', ['Cotton', 'Tea', 'Rice', 'Rubber'],
               'Black soil holds moisture, which suits cotton; it is also called black cotton soil.'),
            _q('gg06', 'Which state is the largest producer of tea in India?',
               ['Assam', 'West Bengal', 'Kerala', 'Tamil Nadu'],
               'Assam produces the most tea, followed by West Bengal.'),
            _q('gg07', 'The Palk Strait separates India from:', ['Sri Lanka', 'Maldives', 'Myanmar', 'Bangladesh'],
               'The Palk Strait lies between Tamil Nadu and northern Sri Lanka.'),
            _q('gg08', 'Which is the highest dam in India?',
               ['Tehri Dam', 'Bhakra Dam', 'Hirakud Dam', 'Sardar Sarovar Dam'],
               'Tehri on the Bhagirathi is the highest. Hirakud on the Mahanadi is the longest.'),
            _q('gg09', 'Loktak Lake, with its floating islands (phumdis), is in:',
               ['Manipur', 'Mizoram', 'Assam', 'Meghalaya'],
               'Loktak is in Manipur; Keibul Lamjao, the floating national park, is on it.'),
            _q('gg10', 'Which pass links Srinagar with Leh?', ['Zoji La', 'Nathu La', 'Shipki La', 'Bomdi La'],
               'Zoji La is on the Srinagar–Leh road. Nathu La is in Sikkim, Shipki La in Himachal Pradesh.'),
            _q('gg11', 'What is the capital of the Union Territory of Lakshadweep?',
               ['Kavaratti', 'Port Blair', 'Silvassa', 'Daman'],
               'Kavaratti is the capital. Port Blair (Sri Vijaya Puram) is the capital of Andaman and Nicobar.'),
            _q('gg12', 'Mawsynram, one of the wettest places on Earth, is in:',
               ['Meghalaya', 'Assam', 'Sikkim', 'Arunachal Pradesh'],
               'Mawsynram is in the Khasi Hills of Meghalaya, near Cherrapunji.'),
        ],
        'summary_hi': [
            'भारतीय मानक समय 82°30′ पूर्व देशांतर पर आधारित है, जो GMT से 5:30 घंटे आगे है।',
            'नर्मदा और तापी पश्चिम की ओर बहकर अरब सागर में गिरती हैं और डेल्टा नहीं बनातीं।',
            'काली मिट्टी कपास के लिए सबसे अच्छी है।',
            'सबसे दक्षिणी बिंदु इंदिरा पॉइंट है; सबसे ऊंचा बांध टिहरी, सबसे लंबा हीराकुड।',
        ],
    },
    {
        'slug': 'science',
        'name': 'General Science',
        'name_hi': 'सामान्य विज्ञान',
        'tutorial': 'general-science-biology-gk-practice',
        'title': 'SSC CGL General Science: 12 Practice Questions',
        'h1': 'SSC CGL General Science Practice: Physics, Chemistry and Biology Basics',
        'meta': 'SSC CGL general science practice: units, mirrors, common chemical names, vitamins and the human '
                'body, with common traps and 12 questions with explanations.',
        'why': 'The notice asks for "everyday observation and experience in their scientific aspect". In practice '
               'that means school-level physics, chemistry and biology, and it is one of the larger parts of General '
               'Awareness.',
        'must_know': [
            'Units: force newton, work and energy joule, power watt, pressure pascal, frequency hertz, current '
            'ampere, resistance ohm, charge coulomb.',
            'A convex mirror gives a wide, upright view (rear-view mirrors). A concave mirror converges light '
            '(shaving mirrors, torch reflectors). Short sight is corrected with a concave lens, long sight with a '
            'convex lens.',
            'Common names: baking soda is sodium hydrogen carbonate (NaHCO₃), washing soda is sodium carbonate, '
            'laughing gas is nitrous oxide (N₂O), dry ice is solid carbon dioxide.',
            'Vitamin deficiencies: A night blindness, B1 beriberi, C scurvy, D rickets, K slow clotting of blood.',
            'Human body: an adult has 206 bones; the liver is the largest gland; the pancreas makes insulin; the '
            'mitochondria are the cell\'s powerhouse.',
        ],
        'shortcuts': [
            'Acids in food: lemon has citric acid, vinegar acetic acid, curd lactic acid, tamarind tartaric acid.',
            'Most units are named after scientists (Newton, Joule, Watt, Pascal, Hertz). Match the scientist\'s work '
            'to the quantity.',
            'For vitamins, learn the deficiency and one food source together: C with citrus fruit and amla, D with '
            'sunlight.',
        ],
        'traps': [
            'O negative is the universal donor; AB positive is the universal recipient. Do not swap them.',
            'Baking soda (NaHCO₃) and washing soda (Na₂CO₃·10H₂O) are different compounds.',
            'Sound needs a medium and cannot travel through a vacuum; light can.',
        ],
        'examples': [
            ('Why is a convex mirror used as a rear-view mirror?',
             ['A convex mirror always gives an upright, smaller image.',
              'Because the image is smaller, the mirror shows a much wider area behind the vehicle.',
              'So it is the right choice for a rear-view mirror.']),
            ('Bleeding gums are a sign of the deficiency of which vitamin?',
             ['Bleeding and swollen gums are a symptom of scurvy.',
              'Scurvy is caused by a lack of vitamin C, found in citrus fruit and amla.']),
        ],
        'questions': [
            _q('gs01', 'Which mirror is used as a rear-view mirror in vehicles?',
               ['Convex mirror', 'Concave mirror', 'Plane mirror', 'Cylindrical mirror'],
               'A convex mirror gives an upright, smaller image and a wide field of view.'),
            _q('gs02', 'What is the SI unit of force?', ['Newton', 'Joule', 'Watt', 'Pascal'],
               'Force is measured in newtons. Joule is energy, watt is power, pascal is pressure.'),
            _q('gs03', 'Sound cannot travel through:', ['A vacuum', 'Water', 'Steel', 'Air'],
               'Sound needs a medium. It travels fastest in solids such as steel.'),
            _q('gs04', 'Which gas is known as laughing gas?',
               ['Nitrous oxide (N₂O)', 'Nitric oxide (NO)', 'Nitrogen dioxide (NO₂)', 'Ammonia (NH₃)'],
               'Nitrous oxide is used as a mild anaesthetic and is called laughing gas.'),
            _q('gs05', 'What is the chemical name of baking soda?',
               ['Sodium hydrogen carbonate', 'Sodium carbonate', 'Calcium carbonate', 'Sodium chloride'],
               'Baking soda is NaHCO₃. Sodium carbonate is washing soda.'),
            _q('gs06', 'What does iron need in order to rust?',
               ['Both oxygen and water', 'Only oxygen', 'Only water', 'Carbon dioxide'],
               'Rusting needs both oxygen (air) and water (moisture).'),
            _q('gs07', 'Which acid is found in lemon?', ['Citric acid', 'Acetic acid', 'Lactic acid', 'Tartaric acid'],
               'Citrus fruits contain citric acid. Vinegar has acetic acid and curd lactic acid.'),
            _q('gs08', 'Lack of vitamin C causes:', ['Scurvy', 'Rickets', 'Beriberi', 'Night blindness'],
               'Scurvy comes from lack of vitamin C. Rickets is vitamin D, beriberi B1, night blindness A.'),
            _q('gs09', 'Which organ makes insulin?', ['Pancreas', 'Liver', 'Kidney', 'Thyroid'],
               'The beta cells of the islets of Langerhans in the pancreas make insulin.'),
            _q('gs10', 'Which blood group is called the universal donor?',
               ['O negative', 'AB positive', 'A positive', 'B negative'],
               'O negative red cells carry no A, B or Rh antigens. AB positive is the universal recipient.'),
            _q('gs11', 'Which part of the cell is called its powerhouse?',
               ['Mitochondria', 'Nucleus', 'Ribosome', 'Golgi body'],
               'Mitochondria release energy from food in the form of ATP.'),
            _q('gs12', 'How many bones does an adult human body have?', ['206', '208', '212', '196'],
               'An adult has 206 bones; a newborn has many more, some of which join as it grows.'),
        ],
        'summary_hi': [
            'इकाइयां: बल न्यूटन, ऊर्जा जूल, शक्ति वाट, दाब पास्कल, आवृत्ति हर्ट्ज।',
            'पीछे देखने के लिए उत्तल दर्पण; बेकिंग सोडा = सोडियम हाइड्रोजन कार्बोनेट।',
            'विटामिन की कमी: A रतौंधी, B1 बेरी-बेरी, C स्कर्वी, D रिकेट्स।',
            'वयस्क में 206 हड्डियां; इंसुलिन अग्न्याशय बनाता है; O निगेटिव सर्वदाता।',
        ],
    },
    {
        'slug': 'economy',
        'name': 'Indian Economy',
        'name_hi': 'भारतीय अर्थव्यवस्था',
        'tutorial': '',
        'title': 'SSC CGL Indian Economy: RBI, GST and 12 Questions',
        'h1': 'SSC CGL Indian Economy Practice: RBI, Banking, Budget, GST and Taxes',
        'meta': 'SSC CGL economy practice: the RBI and its tools, banking ratios, the budget, deficits, GST and '
                'direct and indirect taxes, with 12 questions.',
        'why': 'The notice lists "economic scene" under General Awareness. Static questions come back every year: '
               'the RBI and its rates, the budget and deficits, GST, and which taxes are direct or indirect. '
               'Learn the definitions exactly, because the options are usually close.',
        'must_know': [
            'The Reserve Bank of India was set up on 1 April 1935 and nationalised on 1 January 1949. Its head '
            'office is in Mumbai. It issues all currency notes except the ₹1 note, which the Government of India '
            '(Ministry of Finance) issues.',
            'Repo rate: the rate at which the RBI lends short-term money to banks. Reverse repo: the rate at which '
            'it takes money from banks. A higher repo rate makes loans dearer and is used to control inflation.',
            'Cash Reserve Ratio (CRR): the share of deposits a bank must keep with the RBI as cash. Statutory '
            'Liquidity Ratio (SLR): the share a bank must keep itself in cash, gold or approved government '
            'securities.',
            'Union Budget: called the "Annual Financial Statement" in Article 112 of the Constitution. The '
            'financial year runs from 1 April to 31 March. Fiscal deficit = total expenditure − total receipts '
            'other than borrowings; primary deficit = fiscal deficit − interest payments.',
            'GST came into force on 1 July 2017 through the 101st Constitutional Amendment Act, 2016. The GST '
            'Council (Article 279A) is chaired by the Union Finance Minister. GST is a destination-based '
            'indirect tax that replaced taxes such as central excise, service tax and state VAT.',
            'Direct taxes are paid by the person they fall on (income tax, corporation tax). Indirect taxes are '
            'passed on to the buyer (GST, customs duty).',
            'Regulators: SEBI for the securities market, IRDAI for insurance, PFRDA for pensions, RBI for banks. '
            'NITI Aayog replaced the Planning Commission on 1 January 2015 and is chaired by the Prime Minister.',
        ],
        'shortcuts': [
            '"Repo" = RBI lends; "reverse repo" = RBI borrows. Remember it from the RBI\'s side.',
            'CRR is kept with the RBI; SLR is kept by the bank itself. C for "central bank", S for "self".',
            'If the tax burden can be shifted to someone else, it is indirect.',
        ],
        'traps': [
            'Saying the RBI issues the ₹1 note; it is issued by the Ministry of Finance.',
            'Confusing the Finance Commission (Article 280) with the GST Council (Article 279A).',
            'Mixing up fiscal and primary deficit: primary deficit leaves out interest payments.',
        ],
        'examples': [
            ('The RBI raises the repo rate. What happens to bank loans, and why does the RBI do it?',
             ['Banks now pay more to borrow from the RBI, so they charge more on their own loans.',
              'Dearer loans reduce borrowing and spending, which helps bring inflation down.']),
            ('A government spends ₹100 crore and earns ₹70 crore without borrowing; interest payments are ₹20 '
             'crore. Find the fiscal and primary deficits.',
             ['Fiscal deficit = 100 − 70 = ₹30 crore (this is what must be borrowed).',
              'Primary deficit = 30 − 20 = ₹10 crore.']),
        ],
        'questions': [
            _q('ge01', 'When was the Reserve Bank of India established?',
               ['1 January 1949', '15 August 1947', '1 April 1951', '1 April 1935'],
               'The RBI started on 1 April 1935 and was nationalised on 1 January 1949.', fixed=True, ans=3),
            _q('ge02', 'The rate at which the RBI lends short-term money to commercial banks is called the:',
               ['Repo rate', 'Reverse repo rate', 'Cash Reserve Ratio', 'Statutory Liquidity Ratio'],
               'Repo is the RBI\'s lending rate to banks; reverse repo is the rate at which it takes money from them.'),
            _q('ge03', 'The share of deposits that banks must keep with the RBI as cash is the:',
               ['Cash Reserve Ratio', 'Statutory Liquidity Ratio', 'Repo rate', 'Bank rate'],
               'CRR is held with the RBI; SLR is held by the bank itself in liquid assets.'),
            _q('ge04', 'Which currency note is issued by the Government of India and not by the RBI?',
               ['₹1 note', '₹2 note', '₹5 note', '₹10 note'],
               'The ₹1 note is issued by the Ministry of Finance and carries the Finance Secretary\'s signature.'),
            _q('ge05', 'GST came into force in India on:',
               ['1 April 2017', '1 January 2016', '1 July 2017', '8 November 2016'],
               'GST was launched on 1 July 2017 after the 101st Constitutional Amendment Act, 2016.', fixed=True, ans=2),
            _q('ge06', 'Who chairs the GST Council?',
               ['The Union Finance Minister', 'The Prime Minister', 'The RBI Governor', 'The President of India'],
               'The Union Finance Minister chairs it; state finance ministers are members.'),
            _q('ge07', 'Which Article of the Constitution provides for the GST Council?',
               ['Article 279A', 'Article 280', 'Article 112', 'Article 360'],
               'Article 279A. Article 280 is the Finance Commission, 112 the budget, 360 financial emergency.'),
            _q('ge08', 'What does the Constitution call the Union Budget?',
               ['Finance Bill', 'Economic Survey', 'Appropriation Account', 'Annual Financial Statement'],
               'Article 112 calls it the Annual Financial Statement.', fixed=True, ans=3),
            _q('ge09', 'Which of these is a direct tax?',
               ['Income tax', 'GST', 'Customs duty', 'Central excise duty'],
               'Income tax falls on the person who pays it and cannot be passed on; the others are indirect.'),
            _q('ge10', 'In which year did NITI Aayog replace the Planning Commission?',
               ['2015', '2014', '2017', '2010'],
               'NITI Aayog was set up on 1 January 2015.'),
            _q('ge11', 'Fiscal deficit is:',
               ['Total expenditure minus total receipts other than borrowings',
                'Revenue expenditure minus revenue receipts', 'Imports minus exports',
                'Fiscal deficit minus interest payments'],
               'Fiscal deficit shows how much the government must borrow. Revenue expenditure minus revenue '
               'receipts is the revenue deficit, and fiscal deficit minus interest is the primary deficit.'),
            _q('ge12', 'SEBI regulates:',
               ['The securities (share) market', 'Banks', 'Insurance companies', 'Pension funds'],
               'SEBI regulates the securities market; banks are regulated by the RBI, insurance by IRDAI and '
               'pensions by PFRDA.'),
        ],
        'summary_hi': [
            'RBI की स्थापना 1 अप्रैल 1935, राष्ट्रीयकरण 1 जनवरी 1949; ₹1 का नोट वित्त मंत्रालय जारी करता है।',
            'रेपो दर: RBI बैंकों को उधार देता है; रिवर्स रेपो: RBI बैंकों से पैसा लेता है।',
            'CRR: RBI के पास नकद; SLR: बैंक के पास नकद, सोना या सरकारी प्रतिभूतियाँ।',
            'बजट = वार्षिक वित्तीय विवरण (अनुच्छेद 112); राजकोषीय घाटा = कुल व्यय − उधार छोड़कर कुल प्राप्तियाँ।',
            'GST 1 जुलाई 2017 से; GST परिषद (अनुच्छेद 279A) के अध्यक्ष केंद्रीय वित्त मंत्री।',
            'आयकर प्रत्यक्ष कर; GST और सीमा शुल्क अप्रत्यक्ष कर।',
        ],
    },
    {
        'slug': 'art-culture',
        'name': 'Art and Culture',
        'name_hi': 'कला और संस्कृति',
        'tutorial': '',
        'title': 'SSC CGL Art and Culture: 12 Practice Questions',
        'h1': 'SSC CGL Art and Culture: Dances, Festivals, Monuments, Books and Authors',
        'meta': 'SSC CGL art and culture practice: classical and folk dances by state, festivals, monuments and '
                'their builders, books and authors, with 12 questions.',
        'why': 'The notice places India\'s culture and heritage under General Awareness, and almost every shift has '
               'a question on a dance, a festival, a monument or a book. These are matching questions, so learn '
               'each item with its state, builder or author.',
        'must_know': [
            'The eight classical dances recognised by the Sangeet Natak Akademi: Bharatanatyam (Tamil Nadu), Kathak '
            '(North India), Kathakali and Mohiniyattam (Kerala), Kuchipudi (Andhra Pradesh), Odissi (Odisha), '
            'Manipuri (Manipur) and Sattriya (Assam).',
            'Folk dances: Bihu (Assam), Garba (Gujarat), Bhangra (Punjab), Ghoomar (Rajasthan), Lavani '
            '(Maharashtra), Chhau (Odisha, Jharkhand and West Bengal).',
            'Festivals: Pongal (Tamil Nadu), Onam (Kerala), Bihu (Assam), Chhath (Bihar), Hornbill Festival '
            '(Nagaland), Losar (Ladakh, Sikkim and Arunachal Pradesh).',
            'Monuments and builders: Red Fort, Delhi (Shah Jahan); Qutub Minar (begun by Qutb-ud-din Aibak, '
            'completed by Iltutmish); Charminar, Hyderabad (Muhammad Quli Qutb Shah); Brihadeeswara Temple, '
            'Thanjavur (Rajaraja I, Chola); Sanchi Stupa (first built under Ashoka); Konark Sun Temple, Odisha '
            '(Narasimhadeva I, Eastern Ganga dynasty).',
            'Books and authors: Gitanjali (Rabindranath Tagore, Nobel Prize 1913), Arthashastra (Kautilya), '
            'Abhijnanashakuntalam (Kalidasa), Anandamath (Bankim Chandra Chattopadhyay, source of "Vande '
            'Mataram"), Godan (Premchand), The Discovery of India (Jawaharlal Nehru), Akbarnama (Abul Fazl), Indica '
            '(Megasthenes), Wings of Fire (A.P.J. Abdul Kalam).',
            'Musicians and instruments: Bismillah Khan (shehnai), Ravi Shankar (sitar), Zakir Hussain (tabla), '
            'Shivkumar Sharma (santoor), Hariprasad Chaurasia (flute).',
        ],
        'shortcuts': [
            'Kerala has two classical dances (Kathakali and Mohiniyattam); every other state on the list has one.',
            'Learn monuments in dynasty groups: Chola temples in Tamil Nadu, Mughal forts in Delhi and Agra, Qutb '
            'Shahi buildings in Hyderabad.',
            'For books, link the author to their period: Kautilya and Megasthenes to the Mauryas, Abul Fazl to '
            'Akbar, Kalidasa to the Guptas.',
        ],
        'traps': [
            'Bihu is both a festival and a folk dance of Assam; it is not a classical dance.',
            'There are two famous Sun Temples: Konark in Odisha and Modhera in Gujarat.',
            'Anandamath (Bankim Chandra) gave "Vande Mataram"; "Jana Gana Mana" was written by Tagore.',
        ],
        'examples': [
            ('Which state does the classical dance Sattriya come from, and who started it?',
             ['Sattriya comes from Assam.',
              'It grew in the Vaishnava monasteries (sattras) founded by the saint Srimanta Sankardev.']),
            ('Who began and who completed the Qutub Minar?',
             ['Qutb-ud-din Aibak began it, around the end of the 12th century.',
              'His successor Iltutmish completed the upper storeys.']),
        ],
        'questions': [
            _q('gc01', 'Kuchipudi is a classical dance of which state?',
               ['Andhra Pradesh', 'Kerala', 'Odisha', 'Tamil Nadu'],
               'Kuchipudi is named after a village in Andhra Pradesh.'),
            _q('gc02', 'Sattriya is a classical dance of:',
               ['Assam', 'Manipur', 'West Bengal', 'Odisha'],
               'Sattriya comes from the sattras (monasteries) of Assam.', fixed=True, ans=0),
            _q('gc03', 'Bihu is a festival and folk dance of:',
               ['Assam', 'Punjab', 'Gujarat', 'Kerala'],
               'Bihu marks the Assamese new year and harvest seasons.', fixed=True, ans=0),
            _q('gc04', 'Onam is mainly celebrated in:',
               ['Tamil Nadu', 'Karnataka', 'Kerala', 'Goa'],
               'Onam is the harvest festival of Kerala.', fixed=True, ans=2),
            _q('gc05', 'The Hornbill Festival is held in:',
               ['Nagaland', 'Meghalaya', 'Mizoram', 'Sikkim'],
               'Nagaland holds the Hornbill Festival every December.'),
            _q('gc06', 'Who built the Red Fort in Delhi?',
               ['Shah Jahan', 'Akbar', 'Humayun', 'Aurangzeb'],
               'Shah Jahan built the Red Fort when he moved the capital to Shahjahanabad (Delhi).'),
            _q('gc07', 'The Konark Sun Temple is in which state?',
               ['Odisha', 'Gujarat', 'Madhya Pradesh', 'Tamil Nadu'],
               'Konark is in Odisha. Gujarat has a different Sun Temple, at Modhera.'),
            _q('gc08', 'The Brihadeeswara Temple at Thanjavur was built by:',
               ['Rajaraja I', 'Krishnadeva Raya', 'Narasimhavarman I', 'Pulakeshin II'],
               'The Chola king Rajaraja I built it in the early 11th century.'),
            _q('gc09', 'Who wrote "Gitanjali"?',
               ['Rabindranath Tagore', 'Bankim Chandra Chattopadhyay', 'Sarojini Naidu', 'Premchand'],
               'Tagore won the Nobel Prize in Literature in 1913, largely for Gitanjali.'),
            _q('gc10', '"Arthashastra" was written by:',
               ['Kautilya', 'Kalidasa', 'Banabhatta', 'Megasthenes'],
               'Kautilya (Chanakya), adviser to Chandragupta Maurya, wrote the Arthashastra on statecraft.'),
            _q('gc11', '"Wings of Fire" is the autobiography of:',
               ['A.P.J. Abdul Kalam', 'Jawaharlal Nehru', 'Mahatma Gandhi', 'Rajendra Prasad'],
               'Abdul Kalam wrote it with Arun Tiwari. Gandhi\'s autobiography is "The Story of My Experiments '
               'with Truth".'),
            _q('gc12', 'Ustad Bismillah Khan is famous for playing the:',
               ['Shehnai', 'Sitar', 'Tabla', 'Santoor'],
               'Bismillah Khan made the shehnai a concert instrument; the sitar is linked with Ravi Shankar.'),
        ],
        'summary_hi': [
            'शास्त्रीय नृत्य: भरतनाट्यम (तमिलनाडु), कथक (उत्तर भारत), कथकली और मोहिनीअट्टम (केरल), कुचिपुड़ी (आंध्र प्रदेश), ओडिसी (ओडिशा), मणिपुरी (मणिपुर), सत्रिया (असम)।',
            'लोक नृत्य: बिहू (असम), गरबा (गुजरात), भांगड़ा (पंजाब), घूमर (राजस्थान), लावणी (महाराष्ट्र)।',
            'त्योहार: पोंगल (तमिलनाडु), ओणम (केरल), छठ (बिहार), हॉर्नबिल (नागालैंड)।',
            'लाल किला शाहजहाँ ने बनवाया; कोणार्क सूर्य मंदिर ओडिशा में; बृहदेश्वर मंदिर राजराज प्रथम ने बनवाया।',
            'गीतांजलि टैगोर, अर्थशास्त्र कौटिल्य, आनंदमठ बंकिमचंद्र, विंग्स ऑफ़ फ़ायर अब्दुल कलाम।',
        ],
    },
]

TOPICS_BY_SLUG = {t['slug']: t for t in TOPICS}
