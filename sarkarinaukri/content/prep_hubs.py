"""
Exam-wise preparation pages. Each hub gathers, for one group of exams, the
guides, subject tutorials, tools and open jobs that a student preparing for
those exams needs, in the order we suggest studying them.

Articles are listed by slug; a slug that does not exist yet (or is scheduled
for a later date) is simply skipped, so a hub can name a tutorial before it
is published.
"""
from django.db.models import Q

# Arithmetic tutorials shared by most exams, in study order
MATHS = [
    'number-system-hcf-lcm-government-exams-practice',
    'percentages-government-exams-practice',
    'ratio-proportion-government-exams-practice',
    'average-government-exams-practice',
    'profit-loss-discount-government-exams-practice',
    'simple-compound-interest-government-exams',
    'time-and-work-government-exams-practice',
    'time-speed-distance-government-exams-practice',
    'mixture-alligation-government-exams-practice',
    'mensuration-2d-3d-government-exams-practice',
    'algebra-identities-government-exams-practice',
    'geometry-trigonometry-government-exams-practice',
]

# Reasoning tutorials, in study order
REASONING = [
    'analogy-classification-reasoning-practice',
    'coding-decoding-reasoning-practice',
    'blood-relations-reasoning-practice',
    'number-series-reasoning-practice',
    'direction-sense-reasoning-practice',
    'syllogism-reasoning-practice',
    'seating-arrangement-puzzles-reasoning-practice',
    'inequalities-reasoning-practice',
]

# English tutorials, in study order
ENGLISH = [
    'error-spotting-grammar-rules-english-practice',
    'active-passive-voice-english-practice',
    'direct-indirect-speech-english-practice',
    'idioms-one-word-substitution-english-practice',
]

# General knowledge tutorials
GK = [
    'ancient-indian-history-gk-practice',
    'medieval-indian-history-gk-practice',
    'modern-india-freedom-struggle-gk-practice',
    'indian-polity-basics-gk-practice',
    'indian-geography-gk-practice',
    'general-science-physics-gk-practice',
    'general-science-chemistry-gk-practice',
    'general-science-biology-gk-practice',
]

EXAM_SKILLS = [
    'negative-marking-when-to-guess',
    'answer-key-calculate-score-raise-objection',
    'how-to-read-government-job-notification',
    'how-to-download-admit-cards-online',
    'document-verification-government-exams-checklist',
]

HUBS = [
    {
        'slug': 'police',
        'name': 'Police Exams',
        'covers': 'Constable, SI, CAPF, State Police',
        'icon': 'fas fa-user-shield',
        'color': '#b91c1c',
        'title': 'Police Exam Preparation: Constable, SI and CAPF',
        'meta': 'Prepare for police constable, sub inspector and CAPF exams: police jobs guide, maths tutorials with solved questions, age rules and open police jobs.',
        'intro': (
            '<p>Police recruitment in India happens at two levels. State police boards recruit constables and sub '
            'inspectors for their own states, and the central armed police forces recruit through exams such as SSC '
            'GD and SSC CPO. Almost all police exams combine a written test in general knowledge, reasoning, '
            'arithmetic and language with a physical test of running and body measurements, followed by document '
            'checks and a medical examination.</p>'
            '<p>Because the physical test is usually qualifying and the written test decides the merit, give the '
            'written subjects steady daily time while you train for the run. Always check your state\'s notice for '
            'the exact running distance, time and height rules, since these differ between states and between men '
            'and women.</p>'
        ),
        'steps': [
            'Read the police jobs guide to compare state police, CAPF and SI routes.',
            'Check your age and category relaxation against the notice.',
            'Work through the maths tutorials in order for the written test.',
            'Train for the running test from the start, not after the written exam.',
        ],
        # One row per exam: (exam, conducted by, minimum qualification, selection stages)
        'exams': [
            ('State Police Constable', 'State police recruitment board', '10th or 12th pass (varies by state)',
             'Written test, physical efficiency and measurement test, documents, medical'),
            ('State Police Sub Inspector', 'State police board or state service commission', 'Graduation',
             'Written test, physical test, documents and medical; some states add an interview'),
            ('SSC GD Constable (CAPF, Assam Rifles)', 'Staff Selection Commission', '10th pass',
             'Computer based test, physical efficiency and standard test, medical'),
            ('SSC CPO: SI in Delhi Police and CAPFs', 'Staff Selection Commission', 'Graduation',
             'Paper 1, physical test, Paper 2, medical'),
        ],
        'sections': [
            ('Start here: exam guide', [
                'police-jobs-india-2026-guide',
                'top-government-jobs-after-12th-pass-2026',
            ]),
            ('Physical test', [
                'police-physical-test-running-height-chest',
            ]),
            ('Eligibility', [
                'age-relaxation-government-jobs-2026',
                'ex-servicemen-age-relaxation-calculation',
                'obc-non-creamy-layer-certificate-central-jobs',
                'ews-certificate-central-government-jobs',
            ]),
            ('Maths tutorials (in study order)', MATHS),
            ('Reasoning tutorials', REASONING),
            ('English tutorials', ENGLISH),
            ('General knowledge', GK),
            ('Exam day and after', EXAM_SKILLS),
        ],
        'tools': [
            ('age_calculator', 'Age Eligibility Calculator'),
            ('photo_resizer', 'Photo and Signature Resizer'),
            ('score_calculator', 'Exam Score Calculator'),
        ],
        'jobs': Q(exam_category__slug='police'),
    },
    {
        'slug': 'ssc',
        'name': 'SSC Exams',
        'covers': 'CGL, CHSL, MTS, GD, CPO, Stenographer',
        'icon': 'fas fa-landmark',
        'color': '#1d4ed8',
        'title': 'SSC Exam Preparation: CGL, CHSL, MTS and GD',
        'meta': 'Prepare for SSC CGL, CHSL, MTS and GD in one place: exam guides, maths tutorials with solved questions, typing test practice and open SSC jobs.',
        'intro': (
            '<p>The Staff Selection Commission (SSC) recruits for Group B and Group C posts in central government '
            'ministries, departments and forces. Its exams follow a similar pattern: a computer based test on '
            'quantitative aptitude, reasoning, English and general awareness, followed for some posts by a second '
            'tier, a skill test such as typing, or a physical test. Because the subjects overlap so much, one '
            'preparation plan covers most SSC exams.</p>'
            '<p>Start with the guide for your exam to understand its stages and syllabus. Then build speed in '
            'arithmetic, which carries the most marks that can be improved quickly. If your post needs a typing '
            'test, begin typing practice early: speed comes slowly and cannot be crammed after the written exam.</p>'
        ),
        'steps': [
            'Read the guide for your exam (CGL or CHSL) to learn the stages, papers and marking.',
            'Work through the maths tutorials in order, starting with percentages.',
            'Practise typing daily if your post has a skill test.',
            'Learn when to guess under negative marking, then take timed mock tests.',
        ],
        # One row per exam: (exam, conducted by, minimum qualification, selection stages)
        'exams': [
            ('SSC CGL', 'Staff Selection Commission', 'Graduation',
             'Tier 1 and Tier 2 computer based tests; skill or typing test for some posts'),
            ('SSC CHSL', 'Staff Selection Commission', '12th pass',
             'Tier 1 computer based test, Tier 2 with a typing or skill test'),
            ('SSC MTS and Havaldar', 'Staff Selection Commission', '10th pass',
             'Computer based test; physical test for Havaldar'),
            ('SSC GD Constable', 'Staff Selection Commission', '10th pass',
             'Computer based test, physical efficiency and standard test, medical'),
            ('SSC Stenographer Grade C and D', 'Staff Selection Commission', '12th pass',
             'Computer based test, stenography skill test'),
        ],
        'sections': [
            ('Start here: exam guides', [
                'ssc-cgl-2026-complete-guide',
                'ssc-chsl-2026-exam-pattern-syllabus',
                'how-to-prepare-for-ssc-exams',
            ]),
            ('Maths tutorials (in study order)', MATHS),
            ('Reasoning tutorials', REASONING),
            ('English tutorials', ENGLISH),
            ('General knowledge', GK),
            ('Skill test and study plan', [
                'ssc-typing-skill-test-preparation',
                'current-affairs-government-exams-best-sources',
                'prepare-government-exams-while-working',
            ]),
            ('Exam day and after', EXAM_SKILLS),
        ],
        'tools': [
            ('typing_test', 'SSC Typing Test'),
            ('hindi_typing_test', 'Hindi Typing Test'),
            ('score_calculator', 'Exam Score Calculator'),
            ('age_calculator', 'Age Eligibility Calculator'),
        ],
        'jobs': Q(organization__slug='ssc'),
    },
    {
        'slug': 'railway',
        'name': 'Railway Exams',
        'covers': 'RRB NTPC, Group D, ALP, JE, Apprentice',
        'icon': 'fas fa-train',
        'color': '#047857',
        'title': 'Railway Exam Preparation: RRB NTPC, Group D, ALP, JE',
        'meta': 'Prepare for RRB NTPC, Group D, ALP and JE: railway exam guide, maths tutorials with solved questions, exam-day guides and open railway jobs.',
        'intro': (
            '<p>Railway Recruitment Boards (RRBs) and Railway Recruitment Cells (RRCs) fill posts across Indian '
            'Railways, from Level 1 posts to station and clerical posts, technicians, loco pilots and junior '
            'engineers, while apprentice places are usually filled on merit without an exam. Most RRB written '
            'exams are computer based tests in mathematics, general intelligence and reasoning, and general '
            'awareness, with technical subjects added for ALP and JE and a physical test for some Level 1 posts.</p>'
            '<p>Our railway guide explains the different exams and posts. After that, arithmetic is where steady '
            'practice pays off most, so work through the maths tutorials in order and time yourself.</p>'
        ),
        'steps': [
            'Read the railway jobs guide to find which exam fits your qualification.',
            'Work through the maths tutorials in order, starting with percentages.',
            'Follow current affairs regularly for the general awareness section.',
            'Prepare your documents early; railway posts also need a medical test.',
        ],
        # One row per exam: (exam, conducted by, minimum qualification, selection stages)
        'exams': [
            ('RRB NTPC (Graduate posts)', 'Railway Recruitment Boards', 'Graduation',
             'CBT 1, CBT 2, typing or aptitude test for some posts, documents, medical'),
            ('RRB NTPC (Undergraduate posts)', 'Railway Recruitment Boards', '12th pass',
             'CBT 1, CBT 2, typing test for clerk posts, documents, medical'),
            ('RRB Group D (Level 1)', 'Railway Recruitment Boards', '10th pass or ITI',
             'Computer based test, physical efficiency test, documents, medical'),
            ('RRB ALP (Assistant Loco Pilot)', 'Railway Recruitment Boards', '10th with ITI, or diploma',
             'CBT 1, CBT 2, computer based aptitude test, documents, medical'),
            ('RRB JE', 'Railway Recruitment Boards', 'Engineering diploma or degree',
             'CBT 1, CBT 2, documents, medical'),
            ('Act Apprentice', 'Railway Recruitment Cells', '10th with ITI',
             'Merit list of 10th and ITI marks, no written exam'),
        ],
        'sections': [
            ('Start here: exam guide', [
                'railway-jobs-2026-complete-guide',
                'top-government-jobs-after-12th-pass-2026',
            ]),
            ('Maths tutorials (in study order)', MATHS),
            ('Reasoning tutorials', REASONING),
            ('General knowledge', GK),
            ('Study plan', [
                'current-affairs-government-exams-best-sources',
                'prepare-government-exams-while-working',
            ]),
            ('Exam day and after', EXAM_SKILLS),
        ],
        'tools': [
            ('score_calculator', 'Exam Score Calculator'),
            ('age_calculator', 'Age Eligibility Calculator'),
            ('photo_resizer', 'Photo and Signature Resizer'),
        ],
        'jobs': Q(exam_category__slug='railway') | Q(organization__slug__startswith='rrb')
                | Q(organization__slug__startswith='rrc'),
    },
    {
        'slug': 'banking',
        'name': 'Bank Exams',
        'covers': 'IBPS PO, Clerk, SBI PO, RBI Grade A, SO',
        'icon': 'fas fa-university',
        'color': '#b45309',
        'title': 'Bank Exam Preparation: IBPS, SBI and RBI',
        'meta': 'Prepare for IBPS PO and Clerk, SBI PO and RBI Grade A: exam comparison, maths tutorials with solved questions, study plans and open bank jobs.',
        'intro': (
            '<p>Bank recruitment is run by IBPS for public sector banks, by SBI for its own posts, and by the RBI '
            'and other financial institutions for officer posts. Most bank exams have a preliminary exam in '
            'reasoning, quantitative aptitude and English, a main exam that adds general and banking awareness '
            '(and for officer posts often a descriptive paper), and an interview for officer posts.</p>'
            '<p>Bank exams are known for tight sectional time limits, so speed matters as much as accuracy. '
            'The arithmetic tutorials below cover the topics that appear inside data interpretation sets as well '
            'as in single questions. Read the current notice for your exam before you plan: patterns differ '
            'between IBPS, SBI and RBI.</p>'
        ),
        'steps': [
            'Read the IBPS PO vs SBI PO comparison to understand the main officer exams.',
            'Work through the maths tutorials in order, then practise data interpretation sets.',
            'Build a daily current affairs and banking awareness habit for the mains.',
            'Take sectional timed tests: each section has its own time limit.',
        ],
        # One row per exam: (exam, conducted by, minimum qualification, selection stages)
        'exams': [
            ('IBPS PO', 'IBPS, for public sector banks', 'Graduation',
             'Prelims, mains, interview'),
            ('IBPS Clerk', 'IBPS, for public sector banks', 'Graduation',
             'Prelims, mains, local language test; no interview'),
            ('IBPS RRB Officer Scale-I and Office Assistant', 'IBPS, for regional rural banks', 'Graduation',
             'Prelims and mains; interview for officers only'),
            ('SBI PO', 'State Bank of India', 'Graduation',
             'Prelims, mains, then psychometric test, group exercise and interview'),
            ('SBI Clerk (Junior Associates)', 'State Bank of India', 'Graduation',
             'Prelims, mains, local language test'),
            ('RBI Grade B and other officer posts', 'Reserve Bank of India', 'Graduation with the marks the notice sets',
             'Phase I, Phase II, interview'),
        ],
        'sections': [
            ('Start here: exam guide', [
                'ibps-po-vs-sbi-po-comparison',
                'best-government-jobs-after-graduation-2026',
            ]),
            ('Maths tutorials (in study order)', MATHS),
            ('Reasoning tutorials', REASONING),
            ('English tutorials', ENGLISH),
            ('General knowledge', GK),
            ('Study plan', [
                'exam-study-strategy-prelims-mains',
                'current-affairs-government-exams-best-sources',
                'prepare-government-exams-while-working',
            ]),
            ('Exam day and after', EXAM_SKILLS),
        ],
        'tools': [
            ('score_calculator', 'Exam Score Calculator'),
            ('cgpa_converter', 'CGPA to Percentage'),
            ('age_calculator', 'Age Eligibility Calculator'),
        ],
        'jobs': Q(exam_category__slug='bank'),
    },
    {
        'slug': 'upsc-defence',
        'name': 'UPSC and Defence',
        'covers': 'Civil Services, CDS, NDA',
        'icon': 'fas fa-shield-alt',
        'color': '#7c3aed',
        'title': 'UPSC and Defence Exam Prep: Civil Services, CDS, NDA',
        'meta': 'Prepare for UPSC Civil Services, CDS and NDA: exam guides, prelims and mains strategy, current affairs sources, maths tutorials and open UPSC posts.',
        'intro': (
            '<p>The Union Public Service Commission conducts the Civil Services Examination for the IAS, IPS, IFS '
            'and other central services, and the CDS and NDA exams for officer entry into the Army, Navy and Air '
            'Force. These are among the most competitive exams in the country, and each has several stages: the '
            'Civil Services exam has a prelims, a written mains and a personality test, while CDS and NDA have a '
            'written exam followed by the SSB interview.</p>'
            '<p>Preparation for these exams is long, so plan it. Start with the guide for your exam, then follow '
            'our strategy for preparing for prelims and mains together. The elementary mathematics in CDS and NDA, '
            'and the CSAT paper in the Civil Services prelims, use the same arithmetic covered in our maths '
            'tutorials.</p>'
        ),
        'steps': [
            'Read the guide for your exam: Civil Services, or CDS for graduates.',
            'Set up a daily current affairs routine; it feeds every stage.',
            'Plan prelims and mains preparation together, not one after the other.',
            'Practise arithmetic for CSAT and the CDS/NDA mathematics paper.',
        ],
        # One row per exam: (exam, conducted by, minimum qualification, selection stages)
        'exams': [
            ('Civil Services (IAS, IPS, IFS and others)', 'Union Public Service Commission', 'Graduation',
             'Prelims, mains (written), personality test'),
            ('CDS (IMA, INA, AFA, OTA)', 'Union Public Service Commission',
             'Graduation; engineering for INA; physics and maths for AFA',
             'Written exam, SSB interview, medical'),
            ('NDA and NA', 'Union Public Service Commission',
             '12th pass; physics and maths for Air Force and Navy wings',
             'Written exam (maths and general ability), SSB interview, medical'),
        ],
        'sections': [
            ('Start here: exam guides', [
                'upsc-civil-services-2026-guide',
                'cds-exam-guide-eligibility-pattern-syllabus-ssb',
            ]),
            ('English tutorials', ENGLISH),
            ('Polity and general studies', GK),
            ('Strategy and current affairs', [
                'exam-study-strategy-prelims-mains',
                'current-affairs-government-exams-best-sources',
                'prepare-government-exams-while-working',
            ]),
            ('Maths tutorials for CSAT, CDS and NDA', MATHS),
            ('Exam day and after', EXAM_SKILLS),
        ],
        'tools': [
            ('age_calculator', 'Age Eligibility Calculator'),
            ('exam_countdown', 'Exam Countdown'),
            ('score_calculator', 'Exam Score Calculator'),
        ],
        'jobs': Q(organization__slug='upsc') | Q(exam_category__slug='defence'),
    },
]

HUBS_BY_SLUG = {h['slug']: h for h in HUBS}

# Lists that several hubs share: shown as short titles only, so the hub pages do not repeat
# the same guide descriptions word for word
SHARED_LISTS = [MATHS, REASONING, ENGLISH, GK, EXAM_SKILLS]
