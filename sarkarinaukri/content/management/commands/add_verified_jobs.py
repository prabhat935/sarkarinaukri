"""
Job posts written for this site from the recruiting body's official
notification. Every fact here was checked against the notification PDF named
in the job's `source` note; the wording is our own.
"""
import datetime
from decimal import Decimal

from django.core.management.base import BaseCommand
from content.models import ExamCategory, JobPosting, Organization, QualificationLevel, State
from content.seeding import upsert
from content.states import get_state
from content.search_ping import notify_jobs


ORGANIZATIONS = [
    {'name': 'RRC Eastern Railway', 'slug': 'rrc-eastern-railway', 'website': 'https://www.rrcer.org'},
    {'name': 'MPPSC', 'slug': 'mppsc', 'website': 'https://mppsc.mp.gov.in'},
    {'name': 'UPSRTC', 'slug': 'upsrtc', 'website': 'https://upsrtc.up.gov.in'},
    {'name': 'United India Insurance Company (UIIC)', 'slug': 'uiic', 'website': 'https://uiic.co.in'},
    {'name': 'NLC India Limited', 'slug': 'nlc-india', 'website': 'https://www.nlcindia.in'},
    {'name': 'SIDBI', 'slug': 'sidbi', 'website': 'https://www.sidbi.in'},
    {'name': 'ASRB (ICAR)', 'slug': 'asrb', 'website': 'https://www.asrb.gov.in'},
    {'name': 'DSSSB', 'slug': 'dsssb', 'website': 'https://dsssb.delhi.gov.in'},
    {'name': 'RRC Central Railway', 'slug': 'rrc-central-railway', 'website': 'https://www.rrccr.com'},
    {'name': 'RRC Northern Railway', 'slug': 'rrc-northern-railway', 'website': 'https://www.rrcnr.org'},
    {'name': 'UKSSSC', 'slug': 'uksssc', 'website': 'https://sssc.uk.gov.in'},
    {'name': 'Exim Bank', 'slug': 'exim-bank', 'website': 'https://www.eximbankindia.in'},
    {'name': 'RRB', 'slug': 'rrb', 'website': 'https://rrb.indianrailways.gov.in'},
    {'name': 'Banaras Hindu University (BHU)', 'slug': 'bhu', 'website': 'https://www.bhu.ac.in'},
    {'name': 'RSSB Rajasthan', 'slug': 'rssb', 'website': 'https://rssb.rajasthan.gov.in'},
    {'name': 'Bihar Vidhan Sabha', 'slug': 'bihar-vidhan-sabha', 'website': 'https://vidhansabha.bihar.gov.in'},
    {'name': 'Union Public Service Commission', 'slug': 'upsc', 'website': 'https://www.upsc.gov.in'},
    {'name': 'Punjab & Sind Bank', 'slug': 'punjab-sind-bank', 'website': 'https://punjabandsind.bank.in'},
    {'name': 'Gujarat Police Recruitment Board', 'slug': 'gujarat-police-recruitment-board', 'website': 'https://gprb.gujarat.gov.in'},
    {'name': 'Telangana State Level Police Recruitment Board (TSLPRB)', 'slug': 'tslprb', 'website': 'https://www.tgprb.in'},
    {'name': 'Gujarat Subordinate Service Selection Board (GSSSB)', 'slug': 'gsssb', 'website': 'https://gsssb.gujarat.gov.in'},
    {'name': 'Bharat Heavy Electricals Limited (BHEL)', 'slug': 'bhel', 'website': 'https://careers.bhel.in'},
    {'name': 'NHPC Limited', 'slug': 'nhpc', 'website': 'https://www.nhpcindia.com'},
    {'name': 'Reserve Bank of India (RBI)', 'slug': 'rbi', 'website': 'https://www.rbi.org.in'},
    {'name': 'Rashtriya Chemicals and Fertilizers (RCF)', 'slug': 'rcf', 'website': 'https://www.rcfltd.com'},
    {'name': 'Deendayal Port Authority (DPA)', 'slug': 'deendayal-port-authority', 'website': 'https://www.deendayalport.gov.in'},
    {'name': 'Bihar Public Service Commission (BPSC)', 'slug': 'bpsc', 'website': 'https://bpsc.bihar.gov.in'},
    {'name': 'UP Police (UPPRB)', 'slug': 'upprb', 'website': 'https://uppbpb.gov.in'},
    {'name': 'Punjab State Power Corporation Limited (PSPCL)', 'slug': 'pspcl', 'website': 'https://pspcl.in'},
    {'name': 'National Seeds Corporation Limited (NSCL)', 'slug': 'nscl', 'website': 'https://www.indiaseeds.com'},
    {'name': 'Coconut Development Board', 'slug': 'coconut-development-board', 'website': 'https://coconutboard.gov.in'},
    {'name': 'Electronics Corporation of India Limited (ECIL)', 'slug': 'ecil', 'website': 'https://www.ecil.co.in'},
    {'name': 'Indian Oil Corporation Limited (IOCL)', 'slug': 'iocl', 'website': 'https://iocl.com'},
    {'name': 'Bank of Baroda', 'slug': 'bank-of-baroda', 'website': 'https://www.bankofbaroda.bank.in'},
    {'name': 'Indian Navy', 'slug': 'indian-navy', 'website': 'https://www.joinindiannavy.gov.in'},
    {'name': 'Indian Coast Guard', 'slug': 'coast-guard', 'website': 'https://joinindiancoastguard.cdac.in'},
    {'name': 'CSIR-National Metallurgical Laboratory (NML)', 'slug': 'csir-nml', 'website': 'https://www.nml.res.in'},
    {'name': 'Jammu & Kashmir Bank (J&K Bank)', 'slug': 'jk-bank', 'website': 'https://www.jkb.bank.in'},
    {'name': 'Himachal Pradesh Rajya Chayan Aayog (HPRCA)', 'slug': 'hprca', 'website': 'https://hprca.hp.gov.in'},
    {'name': 'PGIMER Chandigarh', 'slug': 'pgimer', 'website': 'https://pgimer.edu.in'},
    {'name': 'Goa Staff Selection Commission (GSSC)', 'slug': 'goa-gssc', 'website': 'https://gssc.goa.gov.in'},
    {'name': 'DRDO - Armament Research and Development Establishment (ARDE), Pune', 'slug': 'drdo-arde', 'website': 'https://drdo.gov.in'},
    {'name': 'DRDO - Centre for High Energy Systems and Sciences (CHESS), Hyderabad', 'slug': 'drdo-chess', 'website': 'https://drdo.gov.in'},
    {'name': 'Bank of Maharashtra', 'slug': 'bank-of-maharashtra', 'website': 'https://bankofmaharashtra.bank.in'},
    {'name': 'Chhattisgarh Staff Selection Board (CGSSB, formerly CG Vyapam)', 'slug': 'cgssb', 'website': 'https://cgssb.cgstate.gov.in'},
    {'name': 'Rani Lakshmi Bai Central Agricultural University (RLBCAU), Jhansi', 'slug': 'rlbcau', 'website': 'https://rlbcau.ac.in'},
    {'name': 'Tamil Nadu Public Service Commission (TNPSC)', 'slug': 'tnpsc', 'website': 'https://www.tnpsc.gov.in'},
    {'name': 'India Post Payments Bank (IPPB)', 'slug': 'ippb', 'website': 'https://ippbonline.bank.in'},
    {'name': 'Kerala Public Service Commission (Kerala PSC)', 'slug': 'kerala-psc', 'website': 'https://keralapsc.gov.in'},    {'name': 'Maharashtra Public Service Commission (MPSC)', 'slug': 'mpsc', 'website': 'https://mpsc.gov.in'},
]


VERIFIED_JOBS = [
    {
        'source': (
            'RRC Eastern Railway Notification No. RRC/ER/Sports Quota/(Open Advertisement)/2026-27 published '
            '01.12.2026 (17-page notification; fee, dates and notification number also checked on the official '
            'application page rrcrecruit.co.in/rrcERsportsQ2627vl1)'
        ),
        'slug': 'rrc-eastern-railway-sports-quota-2026-27-60-posts',
        'watch_words': 'RRC/ER/Sports Quota\nEastern Railway Sports Quota',
        'summary_hi': (
            'पद: पूर्व रेलवे खेल कोटा (खुला विज्ञापन) 2026-27 – कुल 60: लेवल 4/5 के 5, लेवल 2/3 के 16, लेवल 1 के 39\n'
            'लेवल 4/5: एथलेटिक्स (महिला) 2, बास्केटबॉल (महिला) 1, शूटिंग (पुरुष/महिला) 2\n'
            'योग्यता: लेवल 4/5 के लिए स्नातक; लेवल 2/3 के लिए 12वीं (या 10वीं + ITI/एक्ट अप्रेंटिस); लेवल 1 के लिए 10वीं या ITI; साथ में निर्धारित खेल उपलब्धि\n'
            'आयु (1 जनवरी 2027 को): 18 से 25 वर्ष; कोई छूट नहीं\n'
            'चयन: फील्ड ट्रायल (फरवरी 2027 से), खेल उपलब्धि के 50, ट्रायल के 40 और शिक्षा के 10 अंक; फिर मेडिकल\n'
            'शुल्क: ₹500 (UR/OBC/EWS पुरुष); ₹250 (SC/ST, महिला, पूर्व सैनिक, अल्पसंख्यक, दिव्यांग, EBC)\n'
            'आरक्षण: इस भर्ती में कोई आरक्षण या छूट नहीं\n'
            'तिथियाँ: ऑनलाइन आवेदन 9 दिसंबर 2026 से 8 जनवरी 2027 शाम 6 बजे तक (rrcer.org)'
        ),
        'location': ('Railway Recruitment Cell, 11th Floor, N.K.G. Building, 14 Strand Road', 'Kolkata', 'West Bengal', '700001'),
        'qualification': '12th',
        'state': 'West Bengal',
        'title': 'Eastern Railway Sports Quota Recruitment 2026-27: 60 Posts for Sportspersons (RRC/ER Open Advertisement)',
        'organization': 'rrc-eastern-railway',
        'category': 'railway',
        'vacancies': 60,
        'application_start_date': datetime.date(2026, 12, 9),
        'application_end_date': datetime.date(2027, 1, 8),
        'exam_date': None,
        'max_age': 25,
        'min_age': 18,
        'salary_min': None,
        'salary_max': None,
        'application_fee': Decimal('500'),
        'application_link': 'https://rrcrecruit.co.in/rrcERsportsQ2627vl1/',
        'meta_description': (
            'Eastern Railway sports quota 2026-27: 60 posts in Level 4/5, 2/3 and 1 for sportspersons aged 18-25. '
            'Apply 9 Dec 2026 to 8 Jan 2027; trials from Feb.'
        ),
        'eligibility': (
            'Who can apply: Indian sportspersons who meet the sports achievement norms for the post level, set out '
            'in the notification sport by sport. Recognised achievements must fall in the current or the previous '
            'two financial years. You can apply for more than one level or sport if you qualify, but each needs a '
            'separate application and fee.\n\n'
            'Education: Level 4/5 needs a graduation (any subject) from a recognised university. Level 2/3 needs '
            'class 12, or class 10 plus an Act Apprenticeship course, or class 10 plus ITI or an NAC from NCVT. '
            'Level 1 needs class 10, or ITI, or an NAC. No relaxation in education is allowed.\n\n'
            'Age on 1 January 2027: 18 to 25 years, with no relaxation at either end. Upload an age proof such as '
            'the class 10 certificate.\n\n'
            'There is no reservation for any community and no relaxation in the qualifying criteria in this '
            'recruitment, as per the Railway Board\'s master circular on sports quota. You must also be found '
            'medically fit for the post.'
        ),
        'description': (
            'The Railway Recruitment Cell (RRC) of Eastern Railway, Kolkata, has invited online applications from '
            'sportspersons under its Sports Quota (Open Advertisement) 2026-27, Notification No. RRC/ER/Sports '
            'Quota/(Open Advertisement)/2026-27, published on 1 December 2026.\n\n'
            'Posts: 60 in all.\n'
            '- Level 4/5 (grade pay Rs 2,400 or 2,800): 5 posts - athletics (women) 2, basketball (women) 1 and '
            'shooting (men or women) 2.\n'
            '- Level 2/3 (grade pay Rs 1,900 or 2,000): 16 posts, one or two per sport across archery, athletics, '
            'badminton, basketball, chess, cricket (women), cycling, football, gymnastics, shooting, tennis, '
            'volleyball and water polo.\n'
            '- Level 1 (grade pay Rs 1,800, the old Group D): 39 posts across a wider list of sports, including '
            'archery, athletics, badminton, basketball, cricket, cycling and cross country. The notification lists '
            'the events or playing positions wanted in each sport and the number of places.\n'
            'Appointments are to suitable posts in any unit of Eastern Railway, in the pay band of Rs 5,200 to '
            '20,200 (as per the notification).\n\n'
            'Selection: there is no written exam. Eligible candidates are called to field trials, tentatively from '
            'February 2027, with dates posted on rrcer.org; the e-call letter can be downloaded for 20 days before '
            'the trial. The trial is video-recorded. The marking is out of 100: 50 for recognised sports '
            'achievement, 40 for game skill, fitness and the coach\'s observation at the trial, and 10 for '
            'educational qualification. You need at least 25 of the 40 trial marks to be declared fit and go to the '
            'next stage. Those who are fit then face the medical examination.\n\n'
            'Fee: Rs 500 for general, OBC and EWS men; Rs 250 for SC, ST, women, ex-servicemen, minorities, EBC and '
            'persons with disabilities, plus the online service charge. Each form needs its own fee.\n\n'
            'Dates: the form opened at 10 am on 9 December 2026 and closes at 6 pm on 8 January 2027. Apply at '
            'rrcer.org (the link for the 2026-27 sports quota form takes you to the application system). Documents '
            'proving your sports achievement, education and age must be uploaded with the form, and the originals '
            'are checked at the trial. Photo 20 to 50 KB, signature and left thumb impression 10 to 40 KB, other '
            'documents PDF of 100 KB to 2 MB.'
        ),
    },
    {
        'source': (
            'MPPSC Advertisement No. 15/2026 dated 24.12.2026, State Service Examination 2027 (10-page Hindi '
            'advertisement with appendices, from mppsc.mp.gov.in)'
        ),
        'slug': 'mppsc-state-service-exam-2027-361-posts',
        'watch_words': '15/2026\nराज्य सेवा परीक्षा 2027\nState Service Examination 2027',
        'summary_hi': (
            'पद: राज्य सेवा परीक्षा 2027 – कुल 361 पद (विज्ञापन 15/2026): उप जिलाध्यक्ष (डिप्टी कलेक्टर) 13, उप पुलिस अधीक्षक 22, वाणिज्यिक कर अधिकारी 13, जिला आबकारी अधिकारी 5, नायब तहसीलदार 117, वाणिज्यिक कर निरीक्षक 24, आबकारी उप निरीक्षक 37, सहकारी निरीक्षक 37 आदि\n'
            'वर्गवार: अनारक्षित 144, SC 55, ST 77, OBC 47, EWS 38\n'
            'योग्यता: किसी मान्यता प्राप्त विश्वविद्यालय से स्नातक (अंतिम वर्ष के विद्यार्थी भी पात्र, मुख्य परीक्षा के आवेदन तक डिग्री ज़रूरी)\n'
            'आयु (1 जनवरी 2027 को): 21 से 40 वर्ष; वर्दीधारी पदों के लिए 21 से 33 वर्ष; मध्य प्रदेश के आरक्षित वर्ग व महिलाओं को 5 वर्ष की छूट, अधिकतम 45 वर्ष\n'
            'शुल्क: मप्र के SC/ST/OBC/EWS/दिव्यांग ₹250; अन्य सभी ₹500; पोर्टल शुल्क ₹40 अतिरिक्त\n'
            'चयन: प्रारंभिक परीक्षा (7 फरवरी 2027, दो प्रश्न पत्र, गलत उत्तर पर ऋणात्मक अंक), मुख्य परीक्षा, साक्षात्कार\n'
            'तिथियाँ: ऑनलाइन आवेदन 26 दिसंबर 2026 से 8 जनवरी 2027 (रात 12 बजे); विलंब शुल्क ₹3000 के साथ 12 जनवरी तक; त्रुटि सुधार 28 दिसंबर से 13 जनवरी; प्रवेश-पत्र 28 जनवरी 2027'
        ),
        'location': ('Madhya Pradesh Public Service Commission, Residency Area', 'Indore', 'Madhya Pradesh', '452001'),
        'qualification': 'graduate',
        'state': 'Madhya Pradesh',
        'title': 'MPPSC State Service Exam 2027 Recruitment: 361 Posts incl. Deputy Collector, DSP and Naib Tehsildar (Advt 15/2026)',
        'organization': 'mppsc',
        'category': 'state-psc',
        'vacancies': 361,
        'application_start_date': datetime.date(2026, 12, 26),
        'application_end_date': datetime.date(2027, 1, 8),
        'exam_date': datetime.date(2027, 2, 7),
        'max_age': 40,
        'min_age': 21,
        'salary_min': None,
        'salary_max': None,
        'application_fee': Decimal('500'),
        'application_link': 'https://mppsc.mp.gov.in',
        'meta_description': (
            'MPPSC State Service Exam 2027: 361 posts incl. Deputy Collector, DSP, Naib Tehsildar. Graduates aged '
            '21-40. Apply 26 Dec 2026 to 8 Jan 2027; prelims 7 Feb.'
        ),
        'eligibility': (
            'Qualification: a bachelor\'s degree from a university or institution recognised under the UGC Act, or '
            'an equivalent qualification. Students in the final year of a degree can apply for the preliminary '
            'exam, but must have passed the degree by the last date for applying for the Main exam. A '
            'professional or technical degree that the state government treats as equal to a degree also counts.\n\n'
            'Age on 1 January 2027: 21 or more and under 40 years for non-uniformed posts; 21 or more and under '
            '33 years for uniformed posts (the police, commercial tax and excise, jail and transport posts that '
            'have a physical standard). Women, candidates of the reserved '
            'categories, and state government and corporation employees get 5 extra years under the state rules, '
            'with special rules for ex-servicemen. In no case can the upper age be more than 45 years (38 for uniformed '
            'posts), after all relaxations.\n\n'
            'Reservation, domicile and age relaxation apply only to natives of Madhya Pradesh; candidates from '
            'other states are treated as unreserved. Women, disabled candidates and ex-servicemen are '
            'accommodated horizontally within each category.\n\n'
            'Physical standard for the uniformed posts (home/police, commercial tax and excise, jail and transport '
            'departments): men 168 cm tall with a '
            'chest of 84 cm (89 cm expanded); women 155 cm.'
        ),
        'description': (
            'The Madhya Pradesh Public Service Commission (MPPSC), Indore, has invited online applications for the '
            'State Service Examination 2027 under Advertisement No. 15/2026 dated 24 December 2026. The '
            'recruitment is for 361 posts in the state government, and the number can change if the government '
            'revises it before the preliminary result.\n\n'
            'Posts by category: unreserved 144, SC 55, ST 77, OBC 47 and EWS 38. The vacancies are subject to the '
            'Supreme Court\'s decision on special leave petition SLP(C) 040141/2026.\n\n'
            'Class II gazetted posts (241): Naib Tehsildar 117; Deputy Superintendent of Police 22; State '
            'Administrative Service Deputy Collector 13; Commercial Tax Officer 13; Additional Assistant Development '
            'Commissioner (CEO, Janpad Panchayat) 22; Assistant Director (School Education) 12; Assistant Regional '
            'Transport Officer 8; Assistant Director (Public Relations) 8; Assistant Commissioner or Assistant '
            'Registrar of Cooperative Societies 7; Chief Municipal Officer Grade B 7; District Excise Officer 5; '
            'District Registrar 5; Assistant Director (Urban Development) 2.\n\n'
            'Class III executive posts (120): Excise Sub Inspector 37; Cooperative Inspector or Cooperative '
            'Extension Officer 37; Commercial Tax Inspector 24; Sub Registrar 12; Chief Municipal Officer Grade C 10. '
            'The notice gives the pay scale of each post in its table; dearness allowance and other allowances '
            'are paid on top as the state government decides.\n\n'
            'Selection: three stages. First the State Service Preliminary Examination (objective, OMR-based, with '
            'negative marking) on Sunday 7 February 2027, in two papers on the same day: General Studies from 10:30 am '
            'to 12:30 pm and General Aptitude Test from 2:45 pm to 4:45 pm. It only decides who goes to the Main '
            'exam. Then the State Service Main Examination (written, descriptive), and finally an interview and '
            'personality test. For uniformed posts there are physical standards. The final merit is the total of '
            'the written Main exam and the interview. Candidates can give a preference order for the posts after '
            'the Main exam. The same preliminary exam is used for the State Forest Service (Advt 16/2026).\n\n'
            'Fee: Rs 250 for natives of Madhya Pradesh who are SC, ST, OBC, EWS or disabled; Rs 500 for everyone '
            'else, including candidates from other states. A portal fee of Rs 40 is charged in addition. The fee is '
            'paid online through MPOnline, and it is refunded only if the advertisement itself is cancelled.\n\n'
            'Dates: apply online from 26 December 2026 to 8 January 2027 (midnight) on mponline.gov.in or '
            'mppsc.mp.gov.in. A late application with a fee of Rs 3,000 is accepted from 9 to 12 January 2027. Errors '
            'in the form can be corrected from 28 December 2026 to 13 January 2027 at Rs 50 per correction. Admit cards '
            'will be available from 28 January 2027. Make sure your name, parents\' names and date of birth match your '
            'class 10 mark sheet.\n\n'
            'Exam centres: the preliminary exam is held in district headquarters; the notice lists 55 cities such as '
            'Indore, Ujjain, Gwalior, Bhopal, Jabalpur, Rewa and Sagar. Candidates from Madhya Pradesh choose their home '
            'district; others are allotted a centre by the Commission.\n\n'
            'How to apply: register at mponline.gov.in (or through the Commission\'s website), fill in the form, upload '
            'a recent passport photo (25 to 200 KB) and signature, pay the fee online or at an MPOnline kiosk, and '
            'keep the printout.'
        ),
    },
    {
        'source': (
            'MPPSC Advertisement No. 16/2026 dated 24.12.2026, State Forest Service Preliminary Examination 2027 '
            '(9-page Hindi advertisement, from mppsc.mp.gov.in)'
        ),
        'slug': 'mppsc-state-forest-service-exam-2027-36-posts',
        'watch_words': '16/2026\nराज्य वन सेवा परीक्षा 2027\nState Forest Service Examination 2027',
        'summary_hi': (
            'पद: राज्य वन सेवा परीक्षा 2027 – कुल 36 पद (विज्ञापन 16/2026): सहायक वन संरक्षक 2 (वेतन ₹56,100–1,77,500), वन क्षेत्रपाल 34 (वेतन ₹9,300–34,800 + ग्रेड पे 3600)\n'
            'योग्यता: विज्ञान/इंजीनियरिंग/तकनीकी की किसी शाखा में स्नातक\n'
            'आयु (1 जनवरी 2027 को): सहायक वन संरक्षक 21 से 40 वर्ष; वन क्षेत्रपाल 21 से 33 वर्ष, नियमानुसार छूट\n'
            'शारीरिक मापदंड: पुरुष ऊँचाई 163 सेमी (अनु. जनजाति 152), सीना 79 सेमी (फुलाकर 84); महिला 150 सेमी (अनु. जनजाति 145), सीना 74 सेमी; पैदल चाल पुरुष 25 किमी चार घंटे में\n'
            'चयन: राज्य सेवा प्रारंभिक परीक्षा 7 फरवरी 2027 (संयुक्त), वन सेवा मुख्य परीक्षा, साक्षात्कार, शारीरिक परीक्षण, स्वास्थ्य परीक्षण\n'
            'तिथियाँ: ऑनलाइन आवेदन 26 दिसंबर 2026 से 8 जनवरी 2027; विलंब शुल्क ₹3000 के साथ 12 जनवरी तक; प्रवेश-पत्र 28 जनवरी 2027'
        ),
        'location': ('Madhya Pradesh Public Service Commission, Residency Area', 'Indore', 'Madhya Pradesh', '452001'),
        'qualification': 'graduate',
        'state': 'Madhya Pradesh',
        'title': 'MPPSC State Forest Service Exam 2027 Recruitment: 36 Posts, Assistant Conservator and Forest Range Officer (Advt 16/2026)',
        'organization': 'mppsc',
        'category': 'state-psc',
        'vacancies': 36,
        'application_start_date': datetime.date(2026, 12, 26),
        'application_end_date': datetime.date(2027, 1, 8),
        'exam_date': datetime.date(2027, 2, 7),
        'max_age': 40,
        'min_age': 21,
        'salary_min': None,
        'salary_max': None,
        'application_fee': Decimal('500'),
        'application_link': 'https://mppsc.mp.gov.in',
        'meta_description': (
            'MPPSC State Forest Service 2027: 36 posts, 2 Assistant Conservator and 34 Forest Range Officer. '
            'Science degree. Apply 26 Dec 2026 to 8 Jan 2027.'
        ),
        'eligibility': (
            'Qualification: a bachelor\'s degree in any branch of science, engineering or technology.\n\n'
            'Training: for Assistant Conservator of Forests, you must complete two years of training at the Indian '
            'Forest College, Dehradun, or equivalent training set by the government, and pass the departmental '
            'exam. Forest Range Officers also undergo two years of training, at the Dehradun forest college or an '
            'institution the government names.\n\n'
            'Age on 1 January 2027: Assistant Conservator 21 or more and under 40 years; Forest Range Officer 21 or '
            'more and under 33 years. The relaxations are the same as in the State Service Examination notice. '
            'For Forest Range Officer, the notice says only SC and ST candidates who are natives of Madhya '
            'Pradesh are considered for the SC and ST posts.\n\n'
            'Physical standard (men / women): height 163 cm / 150 cm (152 cm / 145 cm for scheduled tribes); chest '
            '79 cm / 74 cm unexpanded, with at least 5 cm of expansion; and a walking test, 25 km in four hours for '
            'men (14 km in four hours for women applying as Assistant Conservator). Failing the physical or medical tests means '
            'the selection is cancelled.'
        ),
        'description': (
            'The Madhya Pradesh Public Service Commission (MPPSC) has invited applications for the State Forest '
            'Service Examination 2027 under Advertisement No. 16/2026 dated 24 December 2026, for posts in the '
            'Madhya Pradesh Forest Department.\n\n'
            'Posts: Assistant Conservator of Forests 2 (one unreserved and one ST, pay Rs 56,100 to 1,77,500, '
            'permanent gazetted Class II); Forest Range Officer 34 (7 unreserved, 9 SC, 12 ST, 2 OBC and 4 EWS, pay '
            'Rs 9,300 to 34,800 with grade pay Rs 3,600 and allowances). Total 36. The number can be revised before the '
            'State Service Preliminary result.\n\n'
            'Selection has five steps. (1) The State Service Preliminary Examination 2027, which is the combined '
            'preliminary for both the State Service and the State Forest Service, on Sunday 7 February 2027 '
            '(General Studies 10:30 am to 12:30 pm, General Aptitude Test 2:45 to 4:45 pm; OMR sheets, negative marking). '
            'You must also take it to be eligible for the Forest Service; only science, engineering and technology '
            'graduates qualify. The preliminary is a screening test, and its marks do not count in the final merit. (2) '
            'The State Forest Service Main Examination. (3) An interview at the Commission. (4) The physical standards and '
            'fitness test set by the state government. (5) A medical examination by the medical board.\n\n'
            'Fee and dates: this notice refers you to the appendices of the State Service advertisement (Advt '
            '15/2026) for the fee and form: Rs 250 for Madhya Pradesh natives of the reserved and disabled '
            'categories, Rs 500 for the rest, plus a Rs 40 portal fee. Apply online at mponline.gov.in or mppsc.mp.gov.in from 26 December 2026 to 8 January '
            '2027; with a late fee of Rs 3,000 until 12 January. Corrections are open from 28 December 2026 to 13 '
            'January 2027, and admit cards from 28 January 2027.\n\n'
            'Bond: selected Assistant Conservators sign a bond before training; if you leave the training, you repay '
            'the cost, and after training you must serve the department for five years.'
        ),
    },
    {
        'source': (
            'UPSRTC Parivahan Nigam Mukhyalaya, Lucknow, notice No. 6270 CNT/26-810 Nigam/Bharti-Bahali/2010 dated '
            '24.12.2026, region-wise contract bus conductors (1-page notice, from sugamyatra.up.in/recruitment.html)'
        ),
        'slug': 'upsrtc-contract-conductor-2026-4087-posts',
        'watch_words': '6270\nसंविदा परिचालक\nContract Conductor',
        'summary_hi': (
            'पद: संविदा बस परिचालक (कंडक्टर), कुल 4087 – सामान्य 1635, OBC 1103, SC 858, ST 82, EWS 409; सीधे अनुबंध पर, स्थायी पद नहीं\n'
            'क्षेत्रवार: गाजियाबाद 654, वाराणसी 424, मेरठ 405, सहारनपुर 355, गोरखपुर 340, मुरादाबाद 305, अयोध्या 251, देवीपाटन 250 आदि (18 क्षेत्र)\n'
            'योग्यता: इंटरमीडिएट पास और मान्यता प्राप्त संस्था से CCC प्रमाण पत्र; सेवायोजन पोर्टल पर पंजीकरण ज़रूरी\n'
            'आयु: 18 से 40 वर्ष; OBC/SC/ST को नियमानुसार छूट\n'
            'मानदेय: ₹2.16 प्रति संचालित किलोमीटर\n'
            'शुल्क: सामान्य व OBC ₹200; SC/ST ₹100\n'
            'तिथियाँ: ऑनलाइन आवेदन 25 दिसंबर 2026 सुबह 10 बजे से 8 जनवरी 2027 शाम 5 बजे तक (sugamyatra.up.in)\n'
            'ध्यान दें: भर्ती इलाहाबाद हाईकोर्ट की रिट याचिका 16112/2026 के अंतिम निर्णय के अधीन है'
        ),
        'location': ('Parivahan Nigam Mukhyalaya, Tehri Kothi, MG Marg', 'Lucknow', 'Uttar Pradesh', '226001'),
        'qualification': '12th',
        'state': 'Uttar Pradesh',
        'title': 'UPSRTC Contract Conductor Recruitment 2026 (4087 Posts)',
        'organization': 'upsrtc',
        'category': 'state-psc',
        'vacancies': 4087,
        'application_start_date': datetime.date(2026, 12, 25),
        'application_end_date': datetime.date(2027, 1, 8),
        'exam_date': None,
        'max_age': 40,
        'min_age': 18,
        'salary_min': None,
        'salary_max': None,
        'application_fee': Decimal('200'),
        'application_link': 'https://sugamyatra.up.in/recruitment.html',
        'meta_description': (
            'UPSRTC contract conductor 2026: 4087 posts in 18 regions for 12th pass with CCC, age 18-40, paid Rs '
            '2.16 per km. Apply 25 Dec 2026 to 8 Jan 2027.'
        ),
        'eligibility': (
            'Qualification: Intermediate (class 12) pass, and a CCC computer certificate from an institution '
            'recognised by the central or state government. You must also be registered on the UP Sewayojan '
            '(employment) portal.\n\n'
            'Age: 18 to 40 years, with relaxation for OBC, SC and ST candidates as per rules.\n\n'
            'This is a contract engagement: conductors are taken on directly by UPSRTC on contract (samvida), not '
            'appointed to permanent posts.'
        ),
        'description': (
            'Uttar Pradesh State Road Transport Corporation (UPSRTC) will engage 4,087 bus conductors on direct '
            'contract for its bus fleet in 18 regions, under a notice from the Parivahan Nigam headquarters in '
            'Lucknow dated 24 December 2026.\n\n'
            'Posts by category: general 1,635, OBC 1,103, SC 858, ST 82 and EWS 409.\n\n'
            'Posts by region: Ghaziabad 654, Varanasi 424, Meerut 405, Saharanpur 355, Gorakhpur 340, Moradabad '
            '305, Ayodhya 251, Devipatan 250, Hardoi 222, Aligarh 202, Kanpur 161, Etawah 123, Bareilly 115, '
            'Azamgarh 107, Agra 67, Jhansi 62, Chitrakootdham-Banda 27 and Noida 17. Each region\'s split by '
            'category is in the table in the notice.\n\n'
            'Pay: contract conductors are paid by the distance their bus runs, at Rs 2.16 per kilometre operated. '
            'There is no fixed monthly salary.\n\n'
            'Court case: the notice says this recruitment is subject to the final decision of the Allahabad High '
            'Court in Writ Petition (A) No. 16112/2026, Akash Kumar and 5 others versus Parivahan Nigam.\n\n'
            'Fee: Rs 200 for general and OBC candidates, Rs 100 for SC and ST.\n\n'
            'How to apply: online from 10 am on 25 December 2026 to 5 pm on 8 January 2027 at '
            'sugamyatra.up.in/recruitment.html. Detailed instructions are on that page and on upsrtc.up.gov.in. '
            'UPSRTC says all its appointments are made only through these two websites, so do not pay anyone who '
            'offers a conductor job another way.'
        ),
    },
    {
        'source': (
            'UIIC notification Ref HO:HRM:REC:ASST:1:2026 dated 24.12.2026, Recruitment of 400 Assistants '
            '(17-page notification, from uiic.co.in/web/recruitment/details/1624)'
        ),
        'slug': 'uiic-assistant-2026-400-posts',
        'watch_words': 'HO:HRM:REC:ASST:1:2026\nUIIC Assistant\nRecruitment of 400 Assistants',
        'summary_hi': (
            'पद: असिस्टेंट, कुल 400 (अस्थायी संख्या) – UR 188, SC 49, ST 22, OBC 101, EWS 40; भर्ती राज्यवार (सबसे अधिक तमिलनाडु 83, केरल 58, राजस्थान 51)\n'
            'योग्यता: किसी भी विषय में स्नातक (30 नवंबर 2026 तक) और जिस राज्य के लिए आवेदन करें उसकी क्षेत्रीय भाषा पढ़ना, लिखना, बोलना\n'
            'आयु (30 नवंबर 2026 को): 21 से 30 वर्ष; SC/ST 5, OBC 3, दिव्यांग 10 वर्ष की छूट\n'
            'वेतन: ₹36,290–1,00,865; महानगर में शुरुआती कुल वेतन लगभग ₹50,000 प्रति माह\n'
            'चयन: टियर I प्रारंभिक (100 प्रश्न, 60 मिनट), टियर II मुख्य (200 प्रश्न, 250 अंक, 120 मिनट), फिर क्षेत्रीय भाषा टेस्ट; गलत उत्तर पर 1/4 अंक कटेगा\n'
            'शुल्क: ₹1,000 + GST; SC/ST/दिव्यांग ₹250 + GST\n'
            'तिथियाँ: आवेदन 26 दिसंबर 2026 से 14 जनवरी 2027 तक; टियर I परीक्षा 20 फरवरी 2027 (uiic.co.in)'
        ),
        'location': ('Head Office, 24 Whites Road', 'Chennai', 'Tamil Nadu', '600014'),
        'qualification': 'graduate',
        'title': 'UIIC Assistant Recruitment 2026 (400 Posts)',
        'organization': 'uiic',
        'category': 'bank',
        'vacancies': 400,
        'application_start_date': datetime.date(2026, 12, 26),
        'application_end_date': datetime.date(2027, 1, 14),
        'exam_date': datetime.date(2027, 2, 20),
        'max_age': 30,
        'min_age': 21,
        'salary_min': Decimal('36290'),
        'salary_max': Decimal('100865'),
        'application_fee': Decimal('1000'),
        'application_link': 'https://uiic.co.in/web/recruitment/details/1624',
        'meta_description': (
            'UIIC Assistant 2026: 400 posts for graduates aged 21-30, filled state-wise with a regional language '
            'test. Apply 26 Dec 2026 to 14 Jan 2027.'
        ),
        'eligibility': (
            'Qualification: a degree in any discipline (engineering, arts, science, commerce, agriculture and so '
            'on) from a recognised university, completed on or before 30 November 2026. You must have the '
            'certificate or mark sheet to prove it.\n\n'
            'Language: you must be able to read, write and speak the regional language of the state or union '
            'territory you apply for. Shortlisted candidates take a regional language test conducted by UIIC, '
            'and failing it means you are not selected. You can apply for vacancies in one state or UT only.\n\n'
            'Age on 30 November 2026: 21 to 30 years, that is, born between 30 November 1996 and 30 November '
            '2005. Upper age relaxation: 5 years for SC and ST, 3 years for OBC (non-creamy layer), 10 years for '
            'persons with benchmark disabilities, 5 years for widows and divorced women not remarried, 5 years '
            'for UIIC employees, and for ex-servicemen as per government rules up to a maximum age of 45.'
        ),
        'description': (
            'United India Insurance Company (UIIC), a public sector general insurance company wholly owned by the '
            'Government of India, will recruit 400 Assistants (a clerical post) under notification Ref '
            'HO:HRM:REC:ASST:1:2026 dated 24 December 2026. The number is provisional.\n\n'
            'Posts by category: unreserved 188, SC 49, ST 22, OBC 101 and EWS 40. Of these, 18 are for persons '
            'with benchmark disabilities, 50 for ex-servicemen and 24 for disabled ex-servicemen.\n\n'
            'Posts by state: recruitment is state-wise. The largest numbers are Tamil Nadu 83, Kerala 58, '
            'Rajasthan 51, Karnataka 30, Maharashtra 25, Telangana 16, Haryana 15, Punjab 15, West Bengal 14, '
            'Assam 12, Andhra Pradesh 11, Chhattisgarh 11 and Uttar Pradesh 10. Smaller numbers are in Gujarat, '
            'Delhi, Madhya Pradesh, Odisha, Uttarakhand, Jammu and Kashmir, Puducherry, Goa, Bihar, Chandigarh, '
            'Himachal Pradesh, Ladakh, Meghalaya and Sikkim. Check the state table in the notification before '
            'you choose your state.\n\n'
            'Pay: Rs 36,290 to 1,00,865. UIIC puts the total monthly pay at the start at about Rs 50,000 in a '
            'metro city, with allowances.\n\n'
            'Selection:\n'
            '- Tier I (preliminary): 100 questions, 100 marks, 60 minutes, in three timed sections of 20 minutes '
            'each: English 30 questions, Reasoning 35 and Numerical Ability 35.\n'
            '- Tier II (main): 200 questions, 250 marks, 120 minutes: English, Reasoning and Numerical Ability '
            '(40 questions, 50 marks, 30 minutes each), General Awareness with a focus on the financial sector '
            '(40 questions, 50 marks, 15 minutes) and Computer Knowledge (40 questions, 50 marks, 15 minutes).\n'
            '- A quarter of the marks for a question is deducted for each wrong answer.\n'
            '- Regional language test for those shortlisted after Tier II.\n'
            'The final merit list is drawn up state-wise and category-wise on the Tier II score, for those who '
            'pass the regional language test. Tier I marks are not counted in the final merit.\n\n'
            'Service: selected candidates join on probation for at least six months. The posts are permanent; '
            'you must serve at least five years at the place of posting before asking for a transfer.\n\n'
            'Fee: Rs 1,000 plus GST, or Rs 250 plus GST for SC, ST, PwBD and permanent UIIC employees, paid online.\n\n'
            'Dates: online registration and fee payment from 26 December 2026 to 14 January 2027. Tier I is '
            'scheduled for 20 February 2027; the Tier II date will be announced later. Call letters are released '
            'about 7 days before each exam.\n\n'
            'How to apply: online through the link on the UIIC recruitment page (uiic.co.in, Recruitment).'
        ),
    },
    {
        'source': (
            'RCF Ltd Advertisement No. 10112026, Officer (Finance) E1 Grade for Trombay, Thal and area offices '
            '(29-page detailed advertisement, from rcfltd.com/hrrecruitment/recruitment-1); online registration '
            'through ibpsreg.ibps.in/rcffodec26'
        ),
        'slug': 'rcf-officer-finance-e1-10112026',
        'watch_words': '10112026\nOfficer (Finance) E1',
        'summary_hi': (
            'पद: ऑफिसर (फाइनेंस) E1 ग्रेड, कुल 10 – UR 6, SC 1, OBC 2, EWS 1 (विज्ञापन 10112026)\n'
            'योग्यता: CA या CMA; या वाणिज्य/लेखा/वित्त में स्नातक (B.Com, BMS, BAF, BBA) और वित्त विशेषज्ञता के साथ 2 वर्ष का MBA/MMS/PGDM (कम से कम 60%, SC 55%); M.Com मान्य नहीं\n'
            'अनुभव: योग्यता के बाद लेखा-वित्त (ऑडिट, बजट, टैक्सेशन) में कम से कम 2 वर्ष का एग्ज़ीक्यूटिव अनुभव; SAP FICO का ज्ञान वांछनीय\n'
            'अधिकतम आयु: UR/EWS 34, OBC 37, SC 39 वर्ष (विज्ञापन में कट-ऑफ तिथि 1 फरवरी 2025 छपी है)\n'
            'वेतन: ₹40,000–1,40,000 (E1), शुरुआती कुल मासिक वेतन लगभग ₹83,880\n'
            'चयन: ऑनलाइन टेस्ट (80%) और साक्षात्कार (20%)\n'
            'शुल्क: ₹1,000 + GST; SC, ST, दिव्यांग, पूर्व सैनिक, महिलाएँ निःशुल्क\n'
            'अंतिम तिथि: 9 जनवरी 2027, शाम 5 बजे (rcfltd.com)'
        ),
        'state': 'Maharashtra',
        'location': ('Administrative Building, Chembur', 'Mumbai', 'Maharashtra', '400074'),
        'qualification': 'pg',
        'title': 'RCF Officer Finance E1 Recruitment 2026 (10 Posts, Advt 10112026)',
        'organization': 'rcf',
        'category': 'engineering',
        'vacancies': 10,
        'application_start_date': datetime.date(2026, 12, 24),
        'application_end_date': datetime.date(2027, 1, 9),
        'exam_date': None,
        'max_age': 34,
        'min_age': None,
        'salary_min': Decimal('40000'),
        'salary_max': Decimal('140000'),
        'application_fee': Decimal('1000'),
        'application_link': 'https://www.rcfltd.com/hrrecruitment/recruitment-1',
        'meta_description': (
            'RCF Officer (Finance) E1 2026: 10 posts for CA, CMA or finance MBA with 2 years\' experience. Pay '
            'Rs 40,000-1,40,000. Apply by 9 Jan 2027.'
        ),
        'eligibility': (
            'Qualification, either of these:\n'
            'A. CA or CMA (no minimum percentage).\n'
            'B. A regular, full-time bachelor\'s degree in commerce, accounting or finance (B.Com, BMS, BAF or BBA), '
            'and a two-year regular, full-time MBA, MMS, PGDBM or PGDM with specialisation in finance, or an '
            'equivalent master\'s degree in finance, with at least 60 percent in the final year or the last two '
            'semesters (55 percent for SC). M.Com is not accepted. If your mark sheet or certificate does not show '
            'the finance specialisation, you need a letter from the college or university saying so. If you have a '
            'CGPA, get the equivalent percentage from your university and enter it in the application.\n\n'
            'Experience: at least 2 years after the qualification in an executive cadre handling accounts and '
            'finance, including audit, budgeting or taxation. Training, internship and articleship do not count. '
            'Knowledge of the SAP FICO module is desirable.\n\n'
            'Upper age limit: 34 years for unreserved and EWS, 37 for OBC (non-creamy layer) and 39 for SC, with 5 '
            'more years for children and family members of victims of the 1984 riots, and relaxation for candidates '
            'with disabilities under government rules. The advertisement prints 1 February 2025 as the cut-off date '
            'for qualification, age and experience; check rcfltd.com in case RCF corrects it.'
        ),
        'description': (
            'Rashtriya Chemicals and Fertilizers Limited (RCF), a Navratna central public sector fertiliser and '
            'chemicals company, will recruit 10 Officers (Finance) in the E1 grade under Advertisement No. 10112026, '
            'for its Trombay (Mumbai) and Thal (Raigad) units and area offices across India. The posts: unreserved '
            '6, SC 1, OBC (non-creamy layer) 2 and EWS 1. RCF may also keep a panel for vacancies that arise within '
            'a year.\n\n'
            'Pay: the E1 scale is Rs 40,000 to 1,40,000. RCF puts the gross monthly salary at the start at about Rs '
            '83,880, including basic pay, variable dearness allowance, perks at 34 percent and HRA at the class A '
            'city rate. Officers also get company accommodation (in the township at Thal, and at Trombay if '
            'available), performance-related pay, free medical care for the family, gratuity, provident fund, a '
            'pension scheme and insurance.\n\n'
            'Selection: an online test and a personal interview.\n'
            '- Online test: 100 questions in 90 minutes, in Hindi and English: 50 questions of 2 marks each on '
            'your finance qualification and 50 of 1 mark each on general English, quantitative aptitude, reasoning '
            'and general awareness, with negative marking for wrong answers. Centres are in Bhopal, Delhi NCR, '
            'Lucknow, Hyderabad, Bengaluru, Chennai, Guwahati, Kolkata, Mumbai region and Nagpur. SC, ST and PwBD '
            'candidates from outside the test city get their rail or bus fare refunded.\n'
            '- Interview: about 7 candidates per post, chosen on the online test, after document checking.\n'
            'The final merit list weights the online test 80 percent and the interview 20 percent.\n\n'
            'Fee: Rs 1,000 plus bank charges and GST, paid online and not refunded. SC, ST, PwBD, ex-servicemen and '
            'women candidates do not pay.\n\n'
            'How to apply: online through the IBPS portal linked from rcfltd.com (HR, Recruitment) from 8 am on 24 '
            'December 2026 to 5 pm on 9 January 2027.'
        ),
    },
    {
        'source': (
            'PSPCL CRA 319/2026, Recruitment of 450 vacancies of Clerk (30-page advertisement dated 23.12.2026), '
            'from pspcl.in'
        ),
        'slug': 'pspcl-clerk-cra-319-2026',
        'watch_words': 'CRA 319/2026\nCRA 319/26\nCRA-319-2026',
        'summary_hi': (
            'पद: क्लर्क, कुल 450 (CRA 319/2026), जिनमें 159 महिलाओं के लिए आरक्षित\n'
            'वर्गवार: सामान्य 171, EWS 44, BC 45, SC (मज़हबी/बाल्मीकि) 39, SC (अन्य) 42, पूर्व सैनिक 31, बाकी उप-वर्गों में\n'
            'योग्यता: स्नातक; 120 घंटे का कंप्यूटर कोर्स या DOEACC \'O\' लेवल के बराबर (कंप्यूटर/IT में डिग्री वालों को छूट); मैट्रिक स्तर तक पंजाबी पास\n'
            'आयु (1 जनवरी 2026 को): 18 से 37 वर्ष; पंजाब के SC/BC को 5 वर्ष, दिव्यांग को 10 वर्ष की छूट\n'
            'वेतन: परिवीक्षा (3 वर्ष) में न्यूनतम वेतन ₹19,900 प्रति माह\n'
            'चयन: ऑनलाइन परीक्षा – भाग I पंजाबी (50 प्रश्न, कम से कम 50% ज़रूरी), भाग II 100 प्रश्न, 3 घंटे, गलत उत्तर पर 1/4 अंक कटेगा; फिर दस्तावेज़ जाँच\n'
            'शुल्क: ₹1,416 (GST सहित); SC व दिव्यांग ₹885\n'
            'तिथियाँ: आवेदन 29 दिसंबर 2026 से 18 जनवरी 2027 तक, शुल्क 23 जनवरी 2027 तक (pspcl.in)'
        ),
        'location': ('PSEB Head Office, The Mall', 'Patiala', 'Punjab', '147001'),
        'qualification': 'graduate',
        'state': 'Punjab',
        'title': 'PSPCL Clerk Recruitment 2026 (450 Posts, CRA 319/2026)',
        'organization': 'pspcl',
        'category': 'state-psc',
        'vacancies': 450,
        'application_start_date': datetime.date(2026, 12, 29),
        'application_end_date': datetime.date(2027, 1, 18),
        'exam_date': None,
        'max_age': 37,
        'min_age': 18,
        'salary_min': Decimal('19900'),
        'salary_max': None,
        'application_fee': Decimal('1416'),
        'application_link': 'https://www.pspcl.in/otherlinks/CRA-319-2026.aspx',
        'meta_description': (
            'PSPCL Clerk 2026 (CRA 319/2026): 450 posts for graduates with Punjabi up to matric and a computer course. '
            'Age 18-37. Apply 29 Dec to 18 Jan 2027.'
        ),
        'eligibility': (
            'Education: a bachelor\'s degree from a recognised university or institution, and a computer course of '
            'at least 120 hours with hands-on use of office or desktop publishing software from a government-'
            'recognised or ISO 9001 certified institution, or a course equal to the DOEACC \'O\' level certificate. '
            'You do not need the computer certificate if your degree or postgraduate degree is in computers or IT, or '
            'if you studied a computer subject in one of your semesters.\n\n'
            'Punjabi: you must have passed Punjabi at least up to matriculation (Class 10) level. After joining, you '
            'must also pass English and Punjabi typing tests at 30 words per minute within the probation period, with '
            'relaxation for candidates with disabilities under Punjab government rules.\n\n'
            'The qualifications must be held by the last date of the month in which applications are taken.\n\n'
            'Age on 1 January 2026: 18 to 37 years. Relaxation in the upper age limit follows Punjab government rules: '
            '5 years for SC and Backward Class candidates, 10 years for candidates with disabilities, a special rule '
            'for ex-servicemen based on their armed forces service, and an upper limit of 40 years for some groups '
            'such as Punjab government and PSPCL employees and certain widows. Reservation for women, EWS, ex-servicemen '
            'and the other reserved groups is for candidates of Punjab domicile.'
        ),
        'description': (
            'Punjab State Power Corporation Limited (PSPCL), the power generation and distribution company of the '
            'Punjab government, will recruit 450 Clerks by direct recruitment under CRA 319/2026. Of these, 439 are '
            'new vacancies and 11 are carried over from earlier recruitments, and 159 of the 450 are reserved for '
            'women.\n\n'
            'Category-wise posts: General 171, EWS 44, Backward Class 45 (plus 12 for BC ex-servicemen), SC (Mazhabi '
            'and Balmiki) 39 (plus 14 for ex-servicemen and 2 for sportspersons), SC (others) 42 (plus 9 for '
            'ex-servicemen and 3 for sportspersons), ex-servicemen 31, sportspersons (general) 9, freedom fighters\' '
            'dependants 4, and 25 for candidates with disabilities (5 for low vision, 7 for hearing, 4 for orthopedic '
            'and 9 for intellectual or multiple disabilities). If no eligible woman is found for a vacancy reserved '
            'for women, it goes to other eligible candidates of the same category. Choose your category and '
            'sub-category carefully: PSPCL will not change it later and rejects applications made under the wrong '
            'category.\n\n'
            'Pay: during probation, which is 3 years, a newly appointed Clerk gets only the minimum pay of the post, '
            'Rs 19,900 a month, without grade pay, dearness allowance or increments, as per the Punjab finance '
            'department letter of 17 July 2020. Travelling allowance and medical reimbursement are still paid.\n\n'
            'Exam pattern: a computer-based test in two parts.\n'
            '- Part I, Punjabi language (qualifying): 50 multiple-choice questions of 1 mark each with no negative '
            'marking. You must score at least 25 out of 50, or you are out of the merit list whatever your Part II '
            'score. This follows the Punjab rule that every Group C recruit must pass a matric-level Punjabi test.\n'
            '- Part II: 100 questions of 1 mark each in English or Punjabi, in 3 hours: logical reasoning 20, Punjabi '
            'language 20, basic computer knowledge 20, general knowledge 20, general English 10 and quantitative '
            'aptitude 10. A quarter of a mark is cut for each wrong answer.\n'
            'The test is held at centres in Punjab and Chandigarh. Admit cards without the centre come 1 to 2 weeks '
            'before the exam, and the final admit card with the centre at least 3 days before it. PSPCL publishes the '
            'question paper with the answer key on pspcl.in after the exam. Shortlisted candidates are called for '
            'document checking in order of merit.\n\n'
            'Fee: Rs 1,200 plus 18 percent GST, Rs 1,416 in all, for every category except SC and candidates with '
            'disabilities, who pay Rs 750 plus GST, Rs 885. Bank charges are extra, and the fee is paid online only '
            'and is not refunded. An application is complete only once the fee is paid.\n\n'
            'How to apply: online at pspcl.in from 29 December 2026 to 18 January 2027; the fee can be paid until 23 '
            'January 2027, but PSPCL asks candidates to pay at the same time as applying and not to wait for the '
            'last day.'
        ),
    },
    {
        'source': (
            'RCF Ltd Advertisement No. 10122026, Operator (Chemical) Trainee in the unionised category (detailed '
            'advertisement dated 18.12.2026, from rcfltd.com/hrrecruitment/recruitment-1); online registration '
            'through ibpsreg.ibps.in/rcflocedec26'
        ),
        'slug': 'rcf-operator-chemical-trainee-10122026',
        'watch_words': '10122026\nOPERATOR (CHEMICAL) TRAINEE\nOperator (Chemical) Trainee',
        'summary_hi': (
            'पद: ऑपरेटर (केमिकल) ट्रेनी, कुल 50 (21 बैकलॉग सहित) – UR 15, SC 3, ST 10, OBC 7, EWS 15 (विज्ञापन 10122026)\n'
            'योग्यता (1 दिसंबर 2026 को): भौतिकी के साथ B.Sc. (रसायन) और उसके बाद NCVT से अटेंडेंट ऑपरेटर (केमिकल प्लांट) ट्रेड; या केमिकल इंजीनियरिंग में डिप्लोमा और उसके बाद 1 वर्ष की BOAT अप्रेंटिसशिप; या सैंडविच पैटर्न डिप्लोमा – कम से कम 55% अंक (SC/ST 50%)\n'
            'अधिकतम आयु: UR/EWS 30, OBC 33, SC/ST 35 वर्ष\n'
            'वेतन: 6 महीने प्रशिक्षण में ₹22,000 स्टाइपेंड, फिर ग्रेड A6 (₹22,000–60,000), कुल लगभग ₹49,000 प्रति माह\n'
            'चयन: ऑनलाइन टेस्ट (100 प्रश्न, 200 अंक, 90 मिनट, नेगेटिव मार्किंग) और क्वालिफाइंग स्किल टेस्ट\n'
            'शुल्क: ₹700 + GST; SC, ST, महिलाएँ, पूर्व सैनिक, दिव्यांग निःशुल्क\n'
            'अंतिम तिथि: 6 जनवरी 2027, शाम 5 बजे (rcfltd.com)'
        ),
        'state': 'Maharashtra',
        'location': ('Administrative Building, Chembur', 'Mumbai', 'Maharashtra', '400074'),
        'qualification': 'graduate',
        'title': 'RCF Operator Chemical Trainee Recruitment 2026 (50 Posts, Advt 10122026)',
        'organization': 'rcf',
        'category': 'engineering',
        'vacancies': 50,
        'application_start_date': datetime.date(2026, 12, 23),
        'application_end_date': datetime.date(2027, 1, 6),
        'exam_date': None,
        'max_age': 30,
        'min_age': None,
        'salary_min': Decimal('22000'),
        'salary_max': Decimal('60000'),
        'application_fee': Decimal('700'),
        'application_link': 'https://www.rcfltd.com/hrrecruitment/recruitment-1',
        'meta_description': (
            'RCF Operator (Chemical) Trainee 2026: 50 posts for B.Sc. Chemistry with NCVT AO(CP) or chemical '
            'engineering diploma holders. Apply by 6 Jan 2027.'
        ),
        'eligibility': (
            'One of these three routes, with the qualification held on the cut-off date of 1 December 2026:\n'
            '1. A full-time, regular B.Sc. in Chemistry with Physics as a subject in any of the three years, and then '
            'the NCVT examination in the Attendant Operator (Chemical Plant) trade. The NCVT trade must be completed '
            'after the B.Sc.\n'
            '2. A full-time, regular three-year diploma in chemical engineering or technology (or Class 12 science '
            'with direct admission to the second year of that diploma), and then one year of apprenticeship training '
            '(BOAT) under the Apprentices Act, completed after the diploma.\n'
            '3. A full-time, regular diploma in chemical engineering or technology of 4 years or 3.5 years under the '
            'sandwich pattern, which includes industrial training (or Class 12 science with direct admission to its '
            'second year).\n\n'
            'Marks: at least 55 percent in the final year, or the average of the last two semesters, of the B.Sc. or '
            'diploma (50 percent for SC and ST). Only theory and in-plant training marks are counted. Allied branches '
            'count only if the certificate names chemical engineering first, for example Chemical and Petrochemical '
            'Engineering.\n\n'
            'Upper age limit on 1 December 2026: 30 years for unreserved and EWS, 33 for OBC (non-creamy layer) and 35 '
            'for SC and ST, with 5 more years for ex-servicemen and for children and family members of victims of the '
            '1984 riots.'
        ),
        'description': (
            'Rashtriya Chemicals and Fertilizers Limited (RCF), a Navratna central public sector company with fertiliser '
            'and chemical plants at Trombay (Chembur, Mumbai) and Thal (Raigad district) in Maharashtra, will recruit '
            '50 Operator (Chemical) Trainees in its unionised category under Advertisement No. 10122026. The 50 posts '
            'include 21 backlog vacancies: unreserved 15, SC 3, ST 10 (8 of them backlog), OBC (non-creamy layer) 7 and '
            'EWS 15 (13 of them backlog). RCF may also keep a panel of candidates for vacancies that arise within a '
            'year.\n\n'
            'The job: operators work in rotating shifts, including night shifts, in any plant or department at Trombay '
            'or Thal, whatever their gender. RCF says the work is physically heavy, such as lifting equipment and '
            'operating valves, and selected candidates must meet its medical and physical fitness standards.\n\n'
            'Pay: six months of on-the-job training on a consolidated stipend of Rs 22,000 a month, with free shared '
            'hostel or quarters, medical care for yourself at the RCF hospital and use of the sports complex. After '
            'training you are absorbed as Operator (Chemical) Grade II in grade A6 (Rs 22,000 to 60,000). RCF puts the '
            'gross monthly salary at the start of this scale at about Rs 49,000, including basic pay, variable '
            'dearness allowance, perks and HRA at the rate for class A cities, plus performance pay, free medical '
            'care for the family, gratuity, provident fund and insurance.\n\n'
            'Selection: an online test and a skill test, with no interview.\n'
            '- Online test: 100 questions of 2 marks each (200 marks) in 90 minutes, 80 from the subjects of your '
            'qualifying degree or diploma and 20 from general English, quantitative aptitude, reasoning and general '
            'awareness, with negative marking for wrong answers. Centres are in Mumbai and Nagpur, and outstation '
            'candidates get their train fare refunded. Candidates with nil or negative marks are out.\n'
            '- Skill test: about 7 candidates per post, chosen on the online test, after document checking. It has '
            '80 marks for practical job knowledge and handling of technical equipment and 20 for safety awareness and '
            'computer knowledge. You must score 60 out of 100 (55 for SC and ST). The skill test only decides whether '
            'you qualify: the final merit list is based entirely on the online test marks.\n\n'
            'Fee: Rs 700 plus bank charges and GST for general, EWS and OBC candidates, paid online and not refunded. '
            'SC, ST, women, ex-servicemen and candidates with disabilities do not pay.\n\n'
            'How to apply: online through the IBPS portal linked from rcfltd.com (HR, Recruitment) from 8 am on 23 '
            'December 2026 to 5 pm on 6 January 2027, uploading the documents listed in the advertisement\'s Annexure '
            'IV. The application can be printed until 21 January 2027. Maharashtra reserved-category candidates '
            'without a caste validity certificate can upload the self-declaration in Annexure V instead.'
        ),
    },
    {
        'source': (
            'RCF Ltd Advertisement No. 05122026, various posts in the unionised category through a direct skill test '
            '(detailed advertisement dated 14.12.2026, from rcfltd.com/hrrecruitment/recruitment-1); online '
            'registration through ibpsreg.ibps.in/rcflvapdec26'
        ),
        'slug': 'rcf-various-posts-05122026',
        'watch_words': '05122026\nVARIOUS POSTS UNDER UNIONISED CATEGORY',
        'summary_hi': (
            'पद: कुल 7 (विज्ञापन 05122026) – इक्विपमेंट अटेंडेंट (ऑटो वर्कशॉप – क्रेन ऑपरेटर) ग्रेड II 3, नर्स ग्रेड II 1, एक्स-रे टेक्नीशियन ग्रेड II 1, बॉयलर ऑपरेटर ग्रेड III 2\n'
            'योग्यता: क्रेन ऑपरेटर – 10वीं, भारी वाहन और मोबाइल क्रेन लाइसेंस, 2 वर्ष अनुभव; नर्स – GNM या B.Sc. नर्सिंग (55%), पंजीकरण, 2 वर्ष अनुभव; एक्स-रे – 12वीं + 2 वर्ष डिप्लोमा या B.Sc. रेडियोग्राफी (55%), 2 वर्ष अनुभव; बॉयलर ऑपरेटर – 10वीं और द्वितीय श्रेणी बॉयलर अटेंडेंट प्रमाणपत्र, 2 वर्ष अनुभव\n'
            'अधिकतम आयु (1 दिसंबर 2026 को): क्रेन ऑपरेटर व बॉयलर ऑपरेटर 30, नर्स व एक्स-रे टेक्नीशियन 31 वर्ष (अनारक्षित)\n'
            'वेतन: ग्रेड A3 से A6, शुरुआती कुल वेतन लगभग ₹40,100 से ₹49,000 प्रति माह\n'
            'चयन: केवल स्किल टेस्ट\n'
            'शुल्क: ₹700 + GST; SC, ST, महिलाएँ, पूर्व सैनिक, दिव्यांग निःशुल्क\n'
            'अंतिम तिथि: 2 जनवरी 2027, शाम 5 बजे (rcfltd.com)'
        ),
        'state': 'Maharashtra',
        'location': ('Administrative Building, Chembur', 'Mumbai', 'Maharashtra', '400074'),
        'qualification': '10th',
        'title': 'RCF Nurse, X-Ray, Crane and Boiler Operator Recruitment 2026 (7 Posts, Advt 05122026)',
        'organization': 'rcf',
        'category': 'engineering',
        'vacancies': 7,
        'application_start_date': datetime.date(2026, 12, 19),
        'application_end_date': datetime.date(2027, 1, 2),
        'exam_date': None,
        'max_age': 31,
        'min_age': None,
        'salary_min': Decimal('18000'),
        'salary_max': Decimal('60000'),
        'application_fee': Decimal('700'),
        'application_link': 'https://www.rcfltd.com/hrrecruitment/recruitment-1',
        'meta_description': (
            'RCF 2026 (Advt 05122026): 7 posts - crane operator, nurse, X-ray technician, boiler operator. 2 years\' '
            'experience needed; skill test only. Apply by 2 Jan.'
        ),
        'eligibility': (
            'Equipment Attendant (Auto Workshop - Crane Operator) Grade II: Class 10 (SSC) pass with a valid heavy '
            'motor vehicle driving licence and a mobile crane driving and operating licence (a learner\'s licence does '
            'not count), and 2 years\' experience after getting them of driving heavy vehicles or operating a '
            'hydraulic telescopic boom mobile crane of at least 30 tonnes. Upper age limit 30 years.\n\n'
            'Nurse Grade II: Class 12 and a 3-year full-time General Nursing and Midwifery course, or a B.Sc. Nursing, '
            'with at least 55 percent in the final year or last two semesters; registration with a central or state '
            'nursing council; and 2 years\' experience after that in a hospital of at least 20 beds with an operation '
            'theatre. Upper age limit 31 years.\n\n'
            'X-Ray Technician Grade II: Class 12 and a 2-year diploma in X-ray or radiography (medical), or a 3-year '
            'B.Sc. in radiography or X-ray technology, with at least 55 percent, and 2 years\' relevant experience '
            'after it. Upper age limit 31 years.\n\n'
            'Boiler Operator Grade III: Class 10 pass and a second-class Boiler Attendant certificate of competency '
            'from the state Director of Steam Boilers, or an NCVT certificate in the Boiler Attendant trade endorsed '
            'by that Director as equal to it, and 2 years\' experience as a boiler attendant or operator. Upper age '
            'limit 30 years for unreserved and EWS.\n\n'
            'Qualifications, experience and age are counted on 1 December 2026. Training or apprenticeship does not '
            'count as experience. Ex-servicemen and children and family members of victims of the 1984 riots get 5 '
            'more years of age.'
        ),
        'description': (
            'Rashtriya Chemicals and Fertilizers Limited (RCF), a Navratna central public sector fertiliser and '
            'chemicals company, will fill 7 posts in its unionised category under Advertisement No. 05122026, through '
            'a skill test only. Postings can be at its Trombay (Mumbai) or Thal (Raigad) units or any project site.\n\n'
            'Posts: Equipment Attendant (Auto Workshop - Crane Operator) Grade II, 3 posts, all unreserved, grade A3 '
            '(Rs 18,000 to 42,000); Nurse Grade II, 1 unreserved post, which is reserved for a candidate with a '
            'hearing disability, grade A6 (Rs 22,000 to 60,000); X-Ray Technician Grade II, 1 unreserved post, grade A6; '
            'and Boiler Operator Grade III, 2 posts (1 unreserved and 1 EWS), grade A5 (Rs 20,000 to 55,000). One post '
            'across all of these is for an ex-serviceman. RCF puts the gross monthly salary at the start of each scale '
            'at about Rs 40,100 for A3, Rs 44,600 for A5 and Rs 49,000 for A6, including dearness allowance, perks and '
            'HRA at the class A city rate.\n\n'
            'Selection: there is no written test or interview. RCF checks the documents you upload with the '
            'application, and eligible candidates are called for a skill test of 100 marks, which tests practical job '
            'knowledge and handling of equipment (for the nurse and X-ray technician, patient preparation and '
            'related tasks), with marks for safety awareness and computer knowledge. Upload every document asked for '
            'in the advertisement: an application with missing documents is not processed. All messages come to your '
            'registered email.\n\n'
            'Fee: Rs 700 plus bank charges and GST for general, EWS and OBC candidates, paid online and not refunded. '
            'SC, ST, women, candidates with disabilities and ex-servicemen do not pay.\n\n'
            'How to apply: online through the IBPS portal linked from rcfltd.com (HR, Recruitment) from 8 am on 19 '
            'December 2026 to 5 pm on 2 January 2027. The application can be printed until 17 January 2027.'
        ),
    },
    {
        'source': (
            'SBI Advertisement No. CRPD/SCO/2026-27/37, Engagement of Specialist Cadre Officer on Fixed Term '
            'Employment Basis, online 22.12.2026 to 11.01.2027, official PDF on sbi.bank.in'
        ),
        'slug': 'sbi-sco-fte-crpd-sco-2026-27-37',
        'watch_words': 'CRPD/SCO/2026-27/37',
        'summary_hi': (
            'पद: मार्केट रिसर्च एनालिस्ट 2 और प्रोसेस एनालिस्ट 2 (दोनों UR, हर पद में 1 कम दृष्टि वाले दिव्यांग के लिए), संविदा पर (विज्ञापन CRPD/SCO/2026-27/37)\n'
            'योग्यता: MBA/PGDM या संबंधित विषय में स्नातकोत्तर, कम से कम 60% अंक; 3 वर्ष का संबंधित अनुभव\n'
            'आयु (30 नवंबर 2026 को): 27–35 वर्ष\n'
            'वेतन: वार्षिक CTC ₹25 लाख तक, बातचीत से तय (80% निश्चित, 20% परिवर्तनीय)\n'
            'अवधि: 3 वर्ष, फिर 2 वर्ष तक बढ़ सकती है (कुल अधिकतम 5 वर्ष); तैनाती मुंबई या बैंक जहाँ तय करे\n'
            'चयन: शॉर्टलिस्टिंग, 100 अंकों का साक्षात्कार, फिर CTC पर बातचीत\n'
            'शुल्क: सामान्य, EWS, OBC ₹750; SC, ST, दिव्यांग निःशुल्क\n'
            'अंतिम तिथि: 11 जनवरी 2027 (sbi.bank.in)'
        ),
        'location': ('Central Recruitment & Promotion Department, Corporate Centre', 'Mumbai', 'Maharashtra', '400021'),
        'qualification': 'pg',
        'title': 'SBI Specialist Cadre Officer Recruitment 2026 (Market Research and Process Analyst, Advt CRPD/SCO/2026-27/37)',
        'organization': 'sbi',
        'category': 'bank',
        'vacancies': 4,
        'application_start_date': datetime.date(2026, 12, 22),
        'application_end_date': datetime.date(2027, 1, 11),
        'exam_date': None,
        'max_age': 35,
        'min_age': 27,
        'salary_min': None,
        'salary_max': None,
        'application_fee': Decimal('750'),
        'application_link': 'https://sbi.bank.in/web/careers/current-openings',
        'meta_description': (
            'SBI SCO 2026 (CRPD/SCO/2026-27/37): 4 contract posts, Market Research Analyst and Process Analyst in '
            'Mumbai. Age 27-35, CTC up to Rs 25 lakh. Apply by 11 Jan.'
        ),
        'eligibility': (
            'Market Research Analyst: an MBA, PGDM or PGDBM (or equivalent) in marketing, finance, business analytics '
            'or a related field, or a postgraduate degree in economics, statistics, psychology or a related subject, '
            'with at least 60 percent marks; and at least 3 years of experience after qualifying in customer research, '
            'customer experience, market intelligence, service quality or product benchmarking, in a bank, financial '
            'services or fintech company, consulting firm, market research agency or a large customer-facing '
            'organisation. A certification in market research, customer experience or analytics is preferred.\n\n'
            'Process Analyst: an MBA or PGDM (or equivalent), or a postgraduate degree in any subject, with at least '
            '60 percent marks; and at least 3 years of full-time experience in business analysis, operations, quality '
            'assurance or a similar analytical role in the same kinds of organisations. Lean Six Sigma (Green or '
            'Black Belt) or IIBA business analysis certifications (ECBA, CCBA or CBAP) are preferred.\n\n'
            'For both posts, experience in banking, financial services and insurance is preferred, and teaching or '
            'training experience does not count. Age on 30 November 2026: 27 to 35 years, with upper age relaxation '
            'for candidates with disabilities under Government of India rules. Qualifications and certificates are '
            'counted as on 30 November 2026.'
        ),
        'description': (
            'State Bank of India has advertised 4 Specialist Cadre Officer posts on a fixed-term contract under '
            'Advertisement No. CRPD/SCO/2026-27/37: 2 posts of Market Research Analyst and 2 of Process Analyst. All '
            'four are unreserved, and in each post one vacancy is reserved horizontally for a candidate with low '
            'vision. The suggested place of posting is Mumbai, but SBI can post the officers anywhere in India.\n\n'
            'The work: a Market Research Analyst tracks competitors, market share and customer feedback, does field '
            'research, assesses how the bank\'s products are doing and writes market intelligence reports to support '
            'decisions. A Process Analyst finds delays, rework and complaint patterns in the bank\'s processes, '
            'redesigns and automates them (straight-through processing, APIs, robotic process automation), writes '
            'business requirements and SOP changes, analyses turnaround times and supports testing and rollout.\n\n'
            'Pay and term: the annual cost to company is up to Rs 25 lakh and is negotiated, based on your experience, '
            'current pay and place of posting; 80 percent is fixed and 20 percent is variable pay linked to '
            'performance, and the yearly increase from the second year can be up to 10 percent. The contract is for 3 '
            'years and can be renewed for 2 more, up to 5 years in all, and either side can end it with three months\' '
            'notice.\n\n'
            'Selection: SBI shortlists applications on parameters set by its committee (meeting the minimum '
            'qualification does not guarantee a call), then holds an interview of 100 marks, followed by negotiation '
            'of the pay offered. Candidates are taken in order of merit, and anyone who does not accept the pay '
            'offered drops out. Ties are broken by age, older first.\n\n'
            'How to apply: register and pay online at sbi.bank.in (Careers, Current Openings) from 22 December 2026 to '
            '11 January 2027. Upload your resume, ID and age proof, certificates and experience proof, or the '
            'application will not be considered. The fee is Rs 750 for General, EWS and OBC candidates and nil for SC, '
            'ST and PwBD candidates, and is not refunded. Employees of government bodies or public sector '
            'organisations need a no-objection certificate at the interview.'
        ),
    },
    {
        'source': (
            'IOCL Panipat Refinery & Petrochemical Complex Advertisement No. PR/P/Apprentice/61(2026-27) dated '
            '04.12.2026 (Engagement of Apprentices, Cycle II), from iocl.com/apprenticeships'
        ),
        'slug': 'iocl-panipat-apprentice-61-2026-27',
        'summary_hi': (
            'भर्ती: इंडियन ऑयल पानीपत रिफाइनरी एवं पेट्रोकेमिकल कॉम्प्लेक्स में अप्रेंटिसशिप (साइकिल-II), विज्ञापन PR/P/Apprentice/61(2026-27), कुल 324 सीटें\n'
            'ट्रेड: अटेंडेंट ऑपरेटर (केमिकल प्लांट) 60, फिटर 50, टेक्नीशियन अप्रेंटिस – केमिकल 45, मैकेनिकल 40, इलेक्ट्रिकल 60, इंस्ट्रूमेंटेशन 26, सेक्रेटेरियल असिस्टेंट 26, अकाउंटेंट 1, डाटा एंट्री ऑपरेटर 16\n'
            'योग्यता: ट्रेड के अनुसार 12वीं, ITI (फिटर), 3 वर्षीय डिप्लोमा या B.A./B.Sc./B.Com – नियमित कोर्स में कम से कम 50% (SC/दिव्यांग 45%); B.E./MBA/CA जैसी उच्च योग्यता वाले पात्र नहीं\n'
            'आयु: 30 नवंबर 2026 को 18–24 वर्ष; SC 5, OBC 3, दिव्यांग 10 वर्ष छूट\n'
            'चयन: कोई लिखित परीक्षा नहीं – योग्यता के अंकों की मेरिट और दस्तावेज़ सत्यापन (11–14 जनवरी 2027, अस्थायी)\n'
            'स्टाइपेंड: अप्रेंटिस अधिनियम के अनुसार; HRA या आवास नहीं\n'
            'आवेदन: NAPS (apprenticeshipindia.gov.in) या NATS (nats.education.gov.in) पर पंजीकरण और आवेदन, साथ में Microsoft Form; केवल एक ट्रेड चुनें\n'
            'अंतिम तिथि: 20 दिसंबर 2026, शाम 5 बजे'
        ),
        'location': ('Panipat Refinery & Petrochemical Complex', 'Panipat', 'Haryana', ''),
        'qualification': '12th',
        'state': 'Haryana',
        'title': 'IOCL Panipat Refinery Apprentice 2026-27: 324 Seats, Advt PR/P/Apprentice/61',
        'organization': 'iocl',
        'category': 'engineering',
        'vacancies': 324,
        'application_start_date': datetime.date(2026, 12, 4),
        'application_end_date': datetime.date(2026, 12, 20),
        'exam_date': None,
        'max_age': 24,
        'min_age': 18,
        'salary_min': None,
        'salary_max': None,
        'application_fee': None,
        'application_link': 'https://iocl.com/apprenticeships',
        'meta_description': (
            'IOCL Panipat Refinery Apprentice 2026-27: 324 trade and technician apprentice seats for 12th, ITI, '
            'diploma and graduates, no exam. Apply by 20 Dec 2026.'
        ),
        'eligibility': (
            'Education, by trade (regular full-time course, at least 50% aggregate, 45% for SC and PwBD candidates '
            'against seats reserved for them; ITI needs a pass):\n'
            'Code 101, Attendant Operator (Chemical Plant): 3-year B.Sc. with Physics, Mathematics and Chemistry or '
            'Industrial Chemistry.\n'
            'Code 102, Fitter: Matric with a 2-year ITI in the Fitter trade.\n'
            'Codes 104-107, Technician Apprentice: a 3-year diploma in Chemical / Petrochemical / Chemical '
            'Technology / Refinery and Petrochemical Engineering (104), Mechanical (105), Electrical or Electrical '
            'and Electronics (106), or Instrumentation and related branches (107).\n'
            'Code 108, Secretarial Assistant: a 3-year B.A., B.Sc. or B.Com.\n'
            'Code 109, Accountant: a 3-year B.Com.\n'
            'Code 110, Data Entry Operator (fresher apprentice): Class 12 pass.\n'
            'Not eligible: anyone with B.E./B.Tech, MBA, CA, LLB, MCA or similar higher qualifications; anyone with '
            'a year or more of job experience after the qualification; anyone who qualified more than five years '
            'ago; and correspondence or distance-mode qualifications. Those who already did an apprenticeship in '
            'another trade can apply after a one-year gap, but first-time applicants get preference. Apply for one '
            'trade only.\n\n'
            'Age on 30 November 2026: 18 to 24 years. SC candidates get 5 years and OBC (NCL) candidates 3 years '
            'more against reserved seats, and PwBD candidates 10 years.'
        ),
        'description': (
            'Indian Oil Corporation Limited (IOCL) is engaging 324 apprentices at its Panipat Refinery & '
            'Petrochemical Complex in Haryana under the Apprentices Act (Advertisement No. PR/P/Apprentice/61 '
            '(2026-27), Cycle II, dated 4 December 2026). Reservation follows Haryana state rules, so there are no '
            'ST seats.\n\n'
            'Seats (UR, EWS, SC, OBC, PwBD):\n'
            '101 Attendant Operator (Chemical Plant): 60 - 26, 6, 11, 17, nil.\n'
            '102 Fitter: 50 - 22, 5, 10, 13, 2.\n'
            '104 Technician Apprentice, Chemical: 45 - 19, 5, 8, 13, nil.\n'
            '105 Technician Apprentice, Mechanical: 40 - 18, 4, 8, 10, 2.\n'
            '106 Technician Apprentice, Electrical: 60 - 26, 6, 12, 16, 3.\n'
            '107 Technician Apprentice, Instrumentation: 26 - 12, 2, 5, 7, 1.\n'
            '108 Secretarial Assistant: 19 at Panipat and 7 at New Delhi (15 months of training).\n'
            '109 Accountant: 1. 110 Data Entry Operator (fresher): 16.\n'
            'Training lasts 12 months (15 months for Secretarial Assistant). The seat numbers are tentative.\n\n'
            'Selection: there is no written test. Candidates are ranked on the aggregate percentage of marks in the '
            'qualification for their trade; ties go to the older candidate, then to higher Matric marks. Those '
            'shortlisted are called for document verification, tentatively from 11 to 14 January 2027, with the '
            'list due around 1 January 2027, followed by a pre-engagement medical check.\n\n'
            'Stipend: as prescribed under the Apprentices Act and Rules and IOCL guidelines. No HRA or accommodation '
            'is provided. Safety shoes and a helmet are issued for plant trades.\n\n'
            'How to apply: register and apply on the NAPS portal (apprenticeshipindia.gov.in) for codes 101, 102, '
            '108, 109 and 110, or on the NATS portal (nats.education.gov.in) for codes 104 to 107, using the '
            'Panipat establishment ID (NAPS E10150600035, NATS NHRPPC000003), and also fill the Microsoft Form '
            'linked on iocl.com/apprenticeships. Both steps must be done by 5 pm on 20 December 2026. Queries: '
            'prpcrecruitment@indianoil.in, phone 0180-2522087.'
        ),
    },
    {
        'source': (
            'ECIL Advt. No. 12/2026 dated 24.11.2026 (Engagement of Graduate Engineer Apprentices and Technician '
            '(Diploma) Apprentices for 2026-27 at ECIL Hyderabad), from ecil.co.in Careers'
        ),
        'slug': 'ecil-graduate-diploma-apprentice-advt-12-2026',
        'summary_hi': (
            'भर्ती: ECIL हैदराबाद (परमाणु ऊर्जा विभाग का उपक्रम) में अप्रेंटिसशिप, विज्ञापन 12/2026 – ग्रेजुएट इंजीनियर अप्रेंटिस 200 और डिप्लोमा (टेक्नीशियन) अप्रेंटिस 42, कुल 242 सीटें\n'
            'ब्रांच: ECE, CSE/IT, मैकेनिकल, EEE, EIE, सिविल, केमिकल\n'
            'योग्यता: इन ब्रांच में 1 अप्रैल 2024 या उसके बाद पास B.E./B.Tech (GEA) या 3 वर्षीय डिप्लोमा (TA); पहले अप्रेंटिसशिप कर चुके अभ्यर्थी पात्र नहीं\n'
            'आयु: 31 दिसंबर 2026 को अधिकतम 25 वर्ष; SC/ST 5, OBC 3, दिव्यांग 10 वर्ष छूट\n'
            'स्टाइपेंड: GEA ₹12,300, डिप्लोमा ₹10,900 प्रति माह; अवधि 1 वर्ष (1 जनवरी 2027 से); नौकरी की गारंटी नहीं\n'
            'चयन: कोई परीक्षा नहीं – डिग्री/डिप्लोमा के अंकों की मेरिट और दस्तावेज़ सत्यापन (17–19 दिसंबर 2026, हैदराबाद)\n'
            'आवेदन: पहले nats.education.gov.in पर पंजीकरण, फिर ecil.co.in पर ऑनलाइन आवेदन; कोई शुल्क नहीं बताया गया\n'
            'अंतिम तिथि: 13 दिसंबर 2026, रात 11:59 बजे'
        ),
        'location': ('CLDC, Nalanda Complex, ECIL (PO)', 'Hyderabad', 'Telangana', '500062'),
        'qualification': 'engineering',
        'state': '',
        'title': 'ECIL Graduate and Diploma Apprentice 2026-27: 242 Seats at Hyderabad, Advt 12/2026',
        'organization': 'ecil',
        'category': 'engineering',
        'vacancies': 242,
        'application_start_date': datetime.date(2026, 11, 24),
        'application_end_date': datetime.date(2026, 12, 13),
        'exam_date': None,
        'max_age': 25,
        'min_age': None,
        'salary_min': Decimal('10900'),
        'salary_max': Decimal('12300'),
        'application_fee': None,
        'application_link': 'https://www.ecil.co.in',
        'meta_description': (
            'ECIL Apprentice 2026-27 (Advt 12/2026): 200 Graduate Engineer and 42 Diploma apprentice seats at '
            'Hyderabad, merit-based, no exam. Apply by 13 Dec 2026.'
        ),
        'eligibility': (
            'Education: Graduate Engineer Apprentice - a B.E. or B.Tech in ECE, CSE/IT, Mechanical, EEE, EIE, Civil '
            'or Chemical Engineering, passed on or after 1 April 2024 from an AICTE-approved college or recognised '
            'Indian university. Technician (Diploma) Apprentice - a three-year diploma in one of these branches, '
            'passed on or after 1 April 2024.\n\n'
            'Age: at most 25 years on 31 December 2026; 5 years more for SC/ST, 3 for OBC (non-creamy layer) and 10 '
            'for persons with 40% or more disability.\n\n'
            'Not eligible: anyone who has already done, or is now doing, an apprenticeship under the Apprentices Act '
            'in any government, PSU or private organisation. Candidates from all over India can apply.'
        ),
        'description': (
            'Electronics Corporation of India Limited (ECIL), a Miniratna public sector company under the '
            'Department of Atomic Energy, is engaging apprentices for one year of training at Hyderabad under the '
            'Apprentices Act, 1961 (Advt. No. 12/2026 dated 24 November 2026).\n\n'
            'Seats: 200 for Graduate Engineer Apprentices (GEA) and 42 for Technician (Diploma) Apprentices (TA), '
            'across ECE, CSE/IT, Mechanical, EEE, EIE, Civil and Chemical. Reservation for SC, ST, OBC, EWS and PwD '
            'follows government rules. If not enough graduates join, the seats can go to diploma holders, and the '
            'other way round.\n\n'
            'Stipend: Rs 12,300 a month for GEA and Rs 10,900 a month for TA. Training starts on 1 January 2027 and '
            'lasts one year. ECIL has no obligation to employ apprentices after training.\n\n'
            'Selection: there is no written test. Shortlisted candidates are called for document verification at '
            'ECIL\'s Corporate Learning and Development Centre, Hyderabad, from 17 to 19 December 2026, and selection '
            'is on the merit of consolidated marks in the degree or diploma (with a CGPA conversion certificate if '
            'needed). Offer letters go out by email on 23-24 December 2026. Selected apprentices must give a '
            'character certificate, police verification and a fitness certificate when joining. No TA/DA is paid.\n\n'
            'How to apply: first register on the National Apprenticeship Training Scheme portal '
            '(nats.education.gov.in), then submit the online application on ecil.co.in under Careers > Current Job '
            'Openings by 11:59 pm on 13 December 2026. Only applications made on the ECIL website are considered. '
            'The advertisement does not mention any application fee.'
        ),
    },
    {
        'source': (
            'Coconut Development Board Recruitment Notice dated 06.11.2026 (direct recruitment, 13 posts), published in '
            'Employment News 21-27 November 2026, and the online application link with last date 21.12.2026, from '
            'coconutboard.gov.in Vacancy page'
        ),
        'slug': 'coconut-development-board-recruitment-2026',
        'watch_words': 'Direct Recruitment 2026\nLower Division Clerk\nField Officer',
        'summary_hi': (
            'भर्ती: नारियल विकास बोर्ड (कृषि एवं किसान कल्याण मंत्रालय, भारत सरकार), कोच्चि – सीधी भर्ती, 13 प्रकार के पद, कुल 35 रिक्तियाँ\n'
            'मुख्य पद: निम्न श्रेणी लिपिक 13, क्षेत्र अधिकारी 5, उप निदेशक (विकास) 4, विकास अधिकारी 2, विकास अधिकारी (प्रौद्योगिकी) 2, आशुलिपिक ग्रेड-II 2, और अन्य पदों पर 1-1\n'
            'योग्यता: पद के अनुसार – LDC के लिए 12वीं व टाइपिंग (अंग्रेज़ी 35 / हिंदी 30 शब्द प्रति मिनट), क्षेत्र अधिकारी के लिए विज्ञान सहित 12वीं व कृषि/बागवानी में डिप्लोमा, अधिकारी पदों के लिए स्नातक/स्नातकोत्तर व अनुभव\n'
            'आयु: LDC, क्षेत्र अधिकारी, DEO – अधिकतम 27 वर्ष; अधिकांश ग्रुप B पद – 30 वर्ष; सहायक निदेशक 35; उप निदेशक 40; SC/ST 5, OBC 3, दिव्यांग 10 वर्ष छूट\n'
            'वेतन: लेवल-2 (₹19,900–63,200) से लेवल-11 (₹67,700–2,08,700) तक, पद के अनुसार\n'
            'शुल्क: ₹300 (SBI Collect); SC/ST/दिव्यांग/पूर्व सैनिक/महिला के लिए कोई शुल्क नहीं\n'
            'अंतिम तिथि: 21 दिसंबर 2026, coconutboard.gov.in के Vacancy पेज से ऑनलाइन आवेदन'
        ),
        'location': ('Kera Bhavan, SRV Road', 'Kochi', 'Kerala', '682011'),
        'qualification': '12th',
        'state': '',
        'title': 'Coconut Development Board Recruitment 2026: 35 LDC, Field Officer and Other Posts',
        'organization': 'coconut-development-board',
        'category': 'ssc-central',
        'vacancies': 35,
        'application_start_date': datetime.date(2026, 11, 21),
        'application_end_date': datetime.date(2026, 12, 21),
        'exam_date': None,
        'max_age': 27,
        'min_age': None,
        'salary_min': Decimal('19900'),
        'salary_max': Decimal('208700'),
        'application_fee': Decimal('300'),
        'application_link': 'https://coconutboard.gov.in/vacancy.aspx',
        'meta_description': (
            'Coconut Development Board 2026: 35 posts incl. 13 LDC and 5 Field Officers, 12th pass to PG, Level 2 '
            'to 11 pay. Apply online by 21 Dec 2026.'
        ),
        'eligibility': (
            'Education and experience, by post:\n'
            'Lower Division Clerk: Higher Secondary (Class 12) pass and computer typing speed of 35 words per minute '
            'in English or 30 in Hindi. A degree is desirable.\n'
            'Field Officer: Intermediate or Class 12 with science, and a diploma or certificate in Agriculture or '
            'Horticulture.\n'
            'Data Entry Operator: a bachelor\'s degree and a speed of 15,000 key depressions per hour.\n'
            'Stenographer Grade II: a degree, with shorthand at 120 words per minute and typing at 45 words per '
            'minute.\n'
            'Development Officer: a degree in Agriculture or Horticulture and two years of experience in '
            'agriculture or horticulture development.\n'
            'Development Officer (Technology): B.Tech in Food Processing or Food Technology, or a master\'s in Food '
            'and Nutrition, with two years of food processing experience.\n'
            'Assistant: a degree in Arts, Science or Commerce with three years of experience in a government office, '
            'autonomous body or PSU.\n'
            'Auditor, Accounts Officer, Administrative Officer and Junior Translation Officer: degree or '
            'postgraduate qualifications (M.Com, CA/CMA Inter or Associate, PG, or Hindi with translation diploma) '
            'plus the experience given in the notice.\n'
            'Assistant Director (Development) and Deputy Director (Development): a master\'s in Horticulture, '
            'Agriculture or Plant Sciences with 3 to 7 years of experience at the pay levels given in the notice.\n\n'
            'Upper age limit on the last date of application: 27 years for LDC, Field Officer and Data Entry '
            'Operator; 30 years for Administrative Officer, Accounts Officer, both Development Officer posts, '
            'Assistant, Auditor, Junior Translation Officer and Stenographer; 35 years for Assistant Director; 40 '
            'years for Deputy Director. SC/ST candidates get 5 years and OBC candidates 3 years against reserved '
            'posts, PwBD candidates 10 years, and ex-servicemen and government servants as per central rules.'
        ),
        'description': (
            'The Coconut Development Board, a statutory body under the Ministry of Agriculture and Farmers Welfare, '
            'Government of India, with its head office in Kochi, is filling 35 vacancies in 13 posts by direct '
            'recruitment (notice dated 6 November 2026, published in Employment News of 21-27 November 2026). The '
            'job is transferable anywhere in India.\n\n'
            'Posts and vacancies:\n'
            'Deputy Director (Development), Group A, Level 11 (Rs 67,700-2,08,700): 4 (UR 2, OBC 1 backlog, SC 1).\n'
            'Assistant Director (Development), Group A, Level 10 (Rs 56,100-1,77,500): 1 (OBC).\n'
            'Administrative Officer, Accounts Officer: 1 each (UR); Development Officer: 2 (UR 1, OBC 1); '
            'Development Officer (Technology): 2 (UR) - all Group B, Level 7 (Rs 44,900-1,42,400).\n'
            'Assistant: 1 (ST); Auditor: 1 (UR); Junior Translation Officer: 1 (UR); Stenographer Grade II: 2 (UR 1, '
            'OBC 1; one for a candidate with locomotor disability) - all Group B, Level 6 (Rs 35,400-1,12,400).\n'
            'Field Officer: 5 (UR 3, OBC 2) and Data Entry Operator: 1 (UR) - Group C, Level 4 (Rs 25,500-81,100).\n'
            'Lower Division Clerk: 13 (UR 8, OBC 3, SC 2; 2 for ex-servicemen) - Group C, Level 2 (Rs '
            '19,900-63,200).\n'
            'The numbers include expected vacancies and may change, and more vacancies arising while the panel is '
            'valid may be filled from it.\n\n'
            'Selection: the notice does not set out the selection method in detail; it refers to a written test or '
            'interview, at which candidates working in government, PSUs or autonomous bodies must produce a '
            'no-objection certificate. Check the Board\'s website for updates.\n\n'
            'Fee: Rs 300 through SBI Collect only. No fee for SC, ST, PwBD, ex-servicemen and women candidates.\n\n'
            'How to apply: online through the Vacancy page of coconutboard.gov.in. The last date for online '
            'applications is 21 December 2026, and the upper age limit is counted on that date. Incomplete or late '
            'applications are rejected.'
        ),
    },
    {
        'source': (
            'National Seeds Corporation Ltd detailed advertisement No. RECTT/2/NSC/2026 (published 9 December 2026), '
            'from indiaseeds.com, Current Vacancy page'
        ),
        'slug': 'nscl-recruitment-rectt-2-nsc-2026',
        'summary_hi': (
            'भर्ती: नेशनल सीड्स कॉर्पोरेशन लिमिटेड (NSCL), भारत सरकार का उपक्रम, विज्ञापन RECTT/2/NSC/2026, कुल 177 पद\n'
            'पद: ट्रेनी (कृषि) 87, ट्रेनी (मार्केटिंग) 39, डिप्लोमा ट्रेनी (कृषि अभियांत्रिकी) 12, ट्रेनी (अकाउंट्स) 11, मैनेजमेंट ट्रेनी (मार्केटिंग) 10, जूनियर ऑफिसर-I (राजभाषा) 10, मैनेजमेंट ट्रेनी (HR) 4, ट्रेनी (क्वालिटी कंट्रोल) 4\n'
            'योग्यता: पद के अनुसार – B.Sc. (कृषि) 60%, B.Com 60%, कृषि/मैकेनिकल डिप्लोमा 55%, MBA/PG डिप्लोमा या M.Sc. (कृषि) 60%, राजभाषा के लिए स्नातकोत्तर\n'
            'आयु (8 जनवरी 2027 को): अधिकतम 27 वर्ष (जूनियर ऑफिसर-I के लिए 30); SC/ST 5, OBC 3, दिव्यांग 10 वर्ष छूट\n'
            'वेतन/स्टाइपेंड: ट्रेनी ₹27,047, डिप्लोमा ट्रेनी ₹35,002, मैनेजमेंट ट्रेनी ₹63,640 प्रति माह; जूनियर ऑफिसर-I लगभग ₹41,602 (HRA अलग)\n'
            'चयन: कंप्यूटर आधारित परीक्षा – 100 प्रश्न, 90 मिनट, गलत उत्तर पर 0.25 अंक कटेगा, न्यूनतम 35 अंक; मैनेजमेंट ट्रेनी के लिए इंटरव्यू भी\n'
            'शुल्क: सामान्य/EWS/OBC ₹1,350; SC/ST/दिव्यांग/पूर्व सैनिक/महिला ₹500\n'
            'तिथियाँ: ऑनलाइन आवेदन 9 दिसंबर 2026 से 8 जनवरी 2027 तक (indiaseeds.com); केवल एक पद के लिए आवेदन करें'
        ),
        'location': ('Beej Bhawan, Pusa Complex', 'New Delhi', 'Delhi', '110012'),
        'qualification': 'graduate',
        'state': '',
        'title': 'NSCL Recruitment 2026: 177 Trainee, Management Trainee and Junior Officer Posts',
        'organization': 'nscl',
        'category': 'engineering',
        'vacancies': 177,
        'application_start_date': datetime.date(2026, 12, 9),
        'application_end_date': datetime.date(2027, 1, 8),
        'exam_date': None,
        'max_age': 27,
        'min_age': 18,
        'salary_min': Decimal('27047'),
        'salary_max': None,
        'application_fee': Decimal('1350'),
        'application_link': 'https://www.indiaseeds.com',
        'meta_description': (
            'National Seeds Corporation (NSCL) 2026: 177 Trainee, Management Trainee and Junior Officer posts, '
            'B.Sc. Agri, B.Com or diploma. Apply by 8 Jan 2027.'
        ),
        'eligibility': (
            'Education, by post (60% marks needed unless stated; rounding is not allowed, so 59.99% is not 60%):\n'
            'Management Trainee (Marketing): B.Sc. (Agriculture) plus a full-time MBA (Marketing / Agri-Business '
            'Management) or a two-year full-time PG degree or diploma in Marketing / Agri-Business Management, or '
            'M.Sc. (Agriculture), with 60%.\n'
            'Management Trainee (HR): a two-year full-time PG degree or diploma in Personnel Management, Industrial '
            'Relations, Labour Welfare or HR Management, or a two-year full-time MBA (HRM), with 60%.\n'
            'Junior Officer I (Official Language): a master\'s degree in Hindi or English with the other language at '
            'degree level (or the other accepted combinations in the notice), and two years of Hindi-English '
            'translation experience in government or a PSU. The experience is not needed if you hold a diploma or '
            'certificate in Hindi-English translation.\n'
            'Diploma Trainee (Agri. Engg.): a three-year diploma in Agricultural or Mechanical Engineering with 55%.\n'
            'Trainee (Agriculture), Trainee (Quality Control) and Trainee (Marketing): B.Sc. (Agriculture) with 60%.\n'
            'Trainee (Accounts): B.Com with 60%.\n'
            'Knowledge of computers (MS Office) is required for all posts. All qualifications must be full-time and '
            'completed by 8 January 2027; final-year students cannot apply. Equivalent qualifications are not '
            'accepted.\n\n'
            'Age on 8 January 2027: at least 18; at most 27 years for Management Trainee, Diploma Trainee and '
            'Trainee posts and 30 years for Junior Officer I. Relaxation: SC/ST 5 years, OBC (non-creamy layer) 3 '
            'years, PwD 10 years, ex-commissioned officers with 5 years\' service 5 years, and ex-servicemen (other '
            'ranks) 3 years after deducting military service for some posts. Nobody can be over 56 including '
            'relaxation. OBC and EWS certificates must be issued on or after 1 April 2026. Government and PSU '
            'employees need a no-objection certificate.'
        ),
        'description': (
            'National Seeds Corporation Limited (NSCL), a Mini Ratna company of the Government of India under the '
            'Ministry of Agriculture, has advertised 177 posts under Advertisement No. RECTT/2/NSC/2026, published '
            'on 9 December 2026. All posts carry all-India service liability, so selected candidates can be posted '
            'to any of its offices or farms.\n\n'
            'Posts (UR, EWS, OBC, SC, ST):\n'
            'Trainee (Agriculture): 87 - 28, 10, 21 (+1 backlog), 16, 10 (+1 backlog).\n'
            'Trainee (Marketing): 39 - 14, 5, 9, 8, 3.\n'
            'Diploma Trainee (Agri. Engg.): 12 - 6, 1, 4, 1, 0.\n'
            'Trainee (Accounts): 11 - 4, 2, 3, 1, 1.\n'
            'Management Trainee (Marketing): 10 - 4, 1, 3, 1, 1.\n'
            'Junior Officer I (Official Language): 10 - 3, 1, 3, 2, 1.\n'
            'Management Trainee (HR): 4 - 1, 1, 2, 0, 0.\n'
            'Trainee (Quality Control): 4 - 1, 0, 1, 1, 1.\n'
            'Nine posts are reserved for persons with disabilities and nine for ex-servicemen across these posts.\n\n'
            'Pay: during the one-year training (extendable by six months), Trainees get a consolidated stipend of Rs '
            '27,047 a month, Diploma Trainees Rs 35,002 and Management Trainees Rs 63,640. Junior Officer I is in '
            'the scale Rs 22,000-77,000 (about Rs 41,602 a month with DA and perks, on probation). HRA or single '
            'accommodation is extra, depending on the place of posting.\n\n'
            'Selection: a computer-based test of 100 questions in 90 minutes - 70 on professional knowledge (60 '
            'minutes) and 30 on aptitude (reasoning, current affairs, general knowledge, MS Office, English and '
            'quantitative or numerical aptitude, 5 each, 30 minutes). One mark per question, 0.25 deducted for each '
            'wrong answer, and at least 35 out of 100 needed to be shortlisted. For Management Trainee posts, the '
            'CBT (70%) is followed by an interview (30%); for the other posts, selection is on CBT merit and '
            'document verification.\n\n'
            'Fee: Rs 1,350 (Rs 850 application fee plus Rs 500 intimation charges) for UR, EWS and OBC candidates, '
            'and Rs 500 intimation charges only for SC, ST, PwBD, ex-servicemen and women candidates, paid online '
            'and not refundable.\n\n'
            'How to apply: online only, through the Current Vacancy page of indiaseeds.com, from 9 December 2026 to '
            '8 January 2027. Apply for only one post; if you apply for more, only the last post applied for is '
            'considered. Helpdesk: nscrecruitment2026@gmail.com.'
        ),
    },
    {
        'source': (
            'PSPCL Notification No. 01/Apprenticelineman/2026-27 dated 30.11.2026 (Apprenticeship in Lineman Trade, '
            'session 2026-27) and public notices of 02.12.2026 and 03.12.2026, from pspcl.in'
        ),
        'slug': 'pspcl-lineman-apprentice-2026-27',
        'summary_hi': (
            'पद: लाइनमैन ट्रेड में अप्रेंटिसशिप (प्रशिक्षण), सत्र 2026-27 – PSPCL 2400 और PSTCL 100, कुल 2500 सीटें\n'
            'वर्गवार (PSPCL): सामान्य 1416, SC 600, BC 288, दिव्यांग 96\n'
            'योग्यता: NCVT/SCVT से वायरमैन या इलेक्ट्रीशियन ट्रेड में ITI, और कम से कम मैट्रिक स्तर तक पंजाबी पास; केवल पंजाब के निवासी\n'
            'आयु: 1 जनवरी 2026 को न्यूनतम 18 वर्ष\n'
            'स्टाइपेंड: ₹10,560 प्रति माह; अवधि 1 वर्ष (यह नौकरी नहीं, केवल प्रशिक्षण है)\n'
            'चयन: ऑनलाइन परीक्षा – 100 प्रश्न, 2 घंटे (ट्रेड 70, पंजाबी व्याकरण 10, सामान्य ज्ञान 10, रीज़निंग व गणित 10); न्यूनतम 20%, नेगेटिव मार्किंग नहीं\n'
            'शुल्क: सामान्य/BC ₹1,416, SC/दिव्यांग ₹708 (GST सहित)\n'
            'अंतिम तिथि: आवेदन 29 दिसंबर 2026, शुल्क 31 दिसंबर 2026 (pspcl.in/Recruitment)'
        ),
        'location': ('PSEB Head Office, The Mall', 'Patiala', 'Punjab', '147001'),
        'qualification': '10th',
        'state': 'Punjab',
        'title': 'PSPCL Lineman Apprentice 2026-27: 2500 Apprenticeship Seats for ITI Holders',
        'organization': 'pspcl',
        'category': 'engineering',
        'vacancies': 2500,
        'application_start_date': datetime.date(2026, 12, 1),
        'application_end_date': datetime.date(2026, 12, 29),
        'exam_date': None,
        'max_age': None,
        'min_age': 18,
        'salary_min': Decimal('10560'),
        'salary_max': None,
        'application_fee': Decimal('1416'),
        'application_link': 'https://pspcl.in/Recruitment',
        'update_date': datetime.date(2026, 12, 3),
        'update_note': (
            'Online registration was briefly held up by a technical problem on 2 December 2026 and reopened on 3 '
            'December. All dates and conditions in the original notification are unchanged.'
        ),
        'meta_description': (
            'PSPCL Lineman Apprentice 2026-27: 2500 seats (PSPCL 2400, PSTCL 100) for ITI Wireman/Electrician holders '
            'from Punjab, Rs 10,560 stipend. Apply by 29 Dec 2026.'
        ),
        'eligibility': (
            'Education: ITI in the Wireman or Electrician trade, with the certificate issued by NCVT or SCVT, by the '
            'last date of application. Candidates waiting for their result can apply only if they qualify by the '
            'last date. You must also have passed Punjabi at least at Matriculation level.\n\n'
            'Domicile: only candidates with a Punjab domicile can apply, and the domicile certificate must be issued '
            'on or after 1 January 2026.\n\n'
            'Age: at least 18 years on 1 January 2026, as per the Apprentices Act, 1961. The notification gives no '
            'upper age limit.\n\n'
            'Other rules: someone who has already done an ITI apprenticeship can do it again only if they hold ITI '
            'in two different trades. Those who did an apprenticeship in the Electrician or Wireman trade can still '
            'apply for the Lineman trade. There is no separate quota for women; men, women and transgender '
            'candidates can apply for all seats.'
        ),
        'description': (
            'Punjab State Power Corporation Limited (PSPCL) has invited applications for one-year apprenticeship '
            'training in the Lineman trade for the 2026-27 session, for itself and on behalf of the Punjab State '
            'Transmission Corporation (PSTCL). This is training under the Apprentices Act, not a job: completing it '
            'does not lead to permanent appointment, and regular recruitment in PSPCL and PSTCL is separate.\n\n'
            'Seats: 2,500 in all. PSPCL 2,400 - General 1,416, SC 600, BC 288 and persons with disabilities 96. '
            'PSTCL 100 - General 59, SC 25, BC 12 and persons with disabilities 4. The PwD seats are for deaf and hard '
            'of hearing candidates, mild autism spectrum disorder, specific learning disability and mental illness '
            '(at least 40% disability, Punjab domicile). Seats are filled in this order: the first 50% for PSPCL, '
            'then all PSTCL seats, then the remaining 50% for PSPCL.\n\n'
            'Stipend: Rs 10,560 a month (consolidated), as per the Apprenticeship Rules.\n\n'
            'Selection: an online computer-based test of 100 objective questions in 2 hours: 70 on the Wireman and '
            'Electrician trade syllabus, 10 on Punjabi grammar, 10 on general knowledge and 10 on reasoning and '
            'arithmetic. One mark per question, no negative marking, and a minimum of 20% for all categories. The '
            'paper is in English and Punjabi, except the Punjabi grammar part. Marks are normalised across shifts, '
            'and ties are broken in favour of the older candidate. Candidates in the merit list are called for '
            'document checking, and selected candidates must register on apprenticeshipindia.gov.in before joining.\n\n'
            'Fee (non-refundable, including 18% GST): Rs 1,416 for General and BC candidates and Rs 708 for SC and '
            'PwD candidates, paid online. An application without the fee is rejected.\n\n'
            'How to apply: through the HRD Activities / Recruitment section of pspcl.in, from 1 December 2026 to 29 '
            'December 2026; the fee can be paid until 31 December 2026. The test will be held at centres in Punjab '
            'and Chandigarh, and updates are posted on docs.pspcl.in. Queries: applm_recruitment@pspcl.in.'
        ),
    },
    {
        'source': (
            'UPPRPB notice PRPB-B (Constable cadre)-18/2026 dated 10.12.2026, "Direct Recruitment-2026 for Constable '
            'Civil Police and equivalent posts", from uppbpb.gov.in (in Hindi)'
        ),
        'slug': 'up-police-constable-2026-2954-posts',
        'watch_words': 'Constable Civil Police\nआरक्षी नागरिक पुलिस\nConstable cadre)-18/2026',
        'summary_hi': (
            'पद: आरक्षी नागरिक पुलिस (पुरुष/महिला) 2060 और आरक्षी विशेष सुरक्षा बल (केवल पुरुष) 894, कुल 2954\n'
            'नागरिक पुलिस वर्गवार: अनारक्षित 825, SC 432, ST 41, OBC 556, EWS 206\n'
            'योग्यता: इंटरमीडिएट (12वीं) पास\n'
            'आयु (1 जुलाई 2026 को): पुरुष 18–22 वर्ष, महिला 18–25 वर्ष; उ.प्र. के SC/ST/OBC और राज्य कर्मचारियों को 5 वर्ष की छूट\n'
            'वेतन: पे लेवल-3, ₹21,700–69,100\n'
            'चयन: लिखित परीक्षा (150 प्रश्न, 300 अंक, 2 घंटे), अभिलेखों की संवीक्षा व शारीरिक मानक परीक्षण, फिर दौड़ (पुरुष 4.8 किमी 25 मिनट, महिला 2.4 किमी 14 मिनट)\n'
            'ऊँचाई: पुरुष 168 सेमी (ST 160), महिला 152 सेमी (ST 147); महिला वजन कम से कम 40 किलो\n'
            'शुल्क: सामान्य/EWS/OBC ₹500, SC/ST ₹400\n'
            'तिथियाँ: आवेदन 11 दिसंबर 2026 से 10 जनवरी 2027 तक, uppbpb.gov.in पर OTR के बाद'
        ),
        'location': ('Tulsi Ganga Complex, 19-C Vidhan Sabha Marg', 'Lucknow', 'Uttar Pradesh', '226001'),
        'qualification': '12th',
        'state': 'Uttar Pradesh',
        'title': 'UP Police Constable Recruitment 2026: 2954 Civil Police and SSF Posts (UPPRPB)',
        'organization': 'upprb',
        'category': 'police',
        'vacancies': 2954,
        'application_start_date': datetime.date(2026, 12, 11),
        'application_end_date': datetime.date(2027, 1, 10),
        'exam_date': None,
        'max_age': 22,
        'min_age': 18,
        'salary_min': Decimal('21700'),
        'salary_max': Decimal('69100'),
        'application_fee': Decimal('500'),
        'application_link': 'https://uppbpb.gov.in',
        'meta_description': (
            'UP Police Constable 2026: 2954 posts (2060 Civil Police, 894 SSF), 12th pass, age 18-22 for men and '
            '18-25 for women. Apply by 10 Jan 2027.'
        ),
        'eligibility': (
            'Education: Intermediate (Class 12) from a board established by law in India, or an equivalent '
            'qualification recognised by the government. You must already have passed when you apply; candidates '
            'who have appeared or are appearing in the exam are not eligible.\n\n'
            'Preferential qualifications (no marks, used only to break ties): a DOEACC/NIELIT "O" level computer '
            'certificate, at least two years in the Territorial Army, or an NCC "B" certificate. Only one counts.\n\n'
            'Age on 1 July 2026: men 18 to 22 years (born between 2 July 2004 and 1 July 2008); women 18 to 25 '
            'years (born between 2 July 2001 and 1 July 2008). SC, ST and OBC candidates who are natives of Uttar '
            'Pradesh and UP state government employees get 5 years more (men born on or after 2 July 1999, women '
            'on or after 2 July 1996). UP ex-servicemen get 3 years after deducting their army service from their '
            'age. The Special Security Force posts are for men only.\n\n'
            'Physical standards: height at least 168 cm for General, OBC and SC men and 160 cm for ST men; 152 cm '
            'for General, OBC and SC women and 147 cm for ST women. Men need a chest of 79 cm unexpanded and 84 cm '
            'expanded (ST: 77 and 82 cm), with at least 5 cm expansion. Women must weigh at least 40 kg. Only the '
            'measurement taken by the board\'s team counts; earlier measurements are not accepted.'
        ),
        'description': (
            'The Uttar Pradesh Police Recruitment and Promotion Board (UPPRPB) has published the notice for Direct '
            'Recruitment 2026 to 2,954 Constable posts in UP Police (notice dated 10 December 2026).\n\n'
            'Posts:\n'
            'Constable Civil Police (men and women): 2,060 - Unreserved 825, SC 432, ST 41, OBC 556, EWS 206.\n'
            'Constable, Special Security Force (men only): 894 - Unreserved 360, SC 187, ST 17, OBC 241, EWS 89.\n'
            'The number of posts can change before the exam. Selection is on written exam merit and the order of '
            'preference you give for the posts in the form; preferences cannot be changed later.\n\n'
            'Pay: Pay Level 3, Rs 21,700 to 69,100 (old Pay Band 5200-20200, Grade Pay 2000).\n\n'
            'Written exam: an offline OMR test of 150 objective questions for 300 marks (2 marks each) in 2 hours, '
            'covering General Knowledge, General Hindi, Numerical and Mental Ability, and Mental Aptitude, IQ and '
            'Reasoning. Each question has four options. Minimum marks: 30% for Unreserved, 25% for EWS and OBC, and '
            '20% for SC and ST. If the exam is held in more than one shift, marks are normalised. The board '
            'publishes an answer key and takes objections online before the final key.\n\n'
            'After the written exam: candidates who pass are called for document verification and the physical '
            'standards test, and those who pass that take the physical efficiency test, a run of 4.8 km in 25 '
            'minutes for men and 2.4 km in 14 minutes for women. The run is qualifying only. A medical test follows '
            'for those in the selection list.\n\n'
            'Fee: Rs 500 for General, EWS and OBC candidates and Rs 400 for SC and ST candidates.\n\n'
            'How to apply: complete the One Time Registration (OTR) and then apply online on uppbpb.gov.in from 11 '
            'December 2026 to 10 January 2027. The fee can be paid in the same period, and fee reconciliation runs '
            'until 13 January 2027. Upload your education, reservation and other certificates with the form; '
            'documents sent any other way are not accepted. Admit cards and exam dates will be put on the board\'s '
            'website.'
        ),
    },
    {
        'source': (
            'UPPRPB notice PRPB-B (Sub Inspector cadre)-25/2026 dated 04.12.2026, "Direct Recruitment-2026 for Sub '
            'Inspector Civil Police and equivalent posts", from uppbpb.gov.in (in Hindi)'
        ),
        'slug': 'up-police-si-2026-1668-posts',
        'watch_words': 'Sub Inspector Civil Police\nउपनिरीक्षक नागरिक पुलिस\nSub Inspector cadre)-25/2026',
        'summary_hi': (
            'पद: उप निरीक्षक नागरिक पुलिस (पुरुष/महिला) 115, प्लाटून कमाण्डर PAC / उप निरीक्षक सशस्त्र पुलिस (पुरुष) 1513, प्लाटून कमाण्डर / उप निरीक्षक विशेष सुरक्षा बल (पुरुष) 40; कुल 1668\n'
            'योग्यता: किसी मान्यता प्राप्त विश्वविद्यालय से स्नातक\n'
            'आयु (1 जुलाई 2026 को): 21–28 वर्ष; उ.प्र. के SC/ST/OBC और राज्य कर्मचारियों को 5 वर्ष की छूट\n'
            'वेतन: पे लेवल-6, ₹35,400–1,12,400\n'
            'लिखित परीक्षा: 160 प्रश्न, 400 अंक, 2 घंटे – सामान्य हिंदी, मूलविधि/संविधान/सामान्य ज्ञान, संख्यात्मक व मानसिक योग्यता, मानसिक अभिरुचि/तार्किक (हर भाग 100 अंक); हर भाग में 35% और कुल 50% ज़रूरी\n'
            'शारीरिक: ऊँचाई पुरुष 168 सेमी (ST 160), महिला 152 सेमी (ST 147); दौड़ पुरुष 4.8 किमी 28 मिनट, महिला 2.4 किमी 16 मिनट\n'
            'शुल्क: सामान्य/EWS/OBC ₹500, SC/ST ₹400\n'
            'तिथियाँ: आवेदन 5 दिसंबर 2026 से 4 जनवरी 2027 तक, uppbpb.gov.in पर OTR के बाद'
        ),
        'location': ('Tulsi Ganga Complex, 19-C Vidhan Sabha Marg', 'Lucknow', 'Uttar Pradesh', '226001'),
        'qualification': 'graduate',
        'state': 'Uttar Pradesh',
        'title': 'UP Police SI Recruitment 2026: 1668 Sub Inspector and Platoon Commander Posts',
        'organization': 'upprb',
        'category': 'police',
        'vacancies': 1668,
        'application_start_date': datetime.date(2026, 12, 5),
        'application_end_date': datetime.date(2027, 1, 4),
        'exam_date': None,
        'max_age': 28,
        'min_age': 21,
        'salary_min': Decimal('35400'),
        'salary_max': Decimal('112400'),
        'application_fee': Decimal('500'),
        'application_link': 'https://uppbpb.gov.in',
        'meta_description': (
            'UP Police SI 2026: 1668 Sub Inspector, PAC and SSF Platoon Commander posts, graduates aged 21-28, Level '
            '6 pay. Apply on uppbpb.gov.in by 4 Jan 2027.'
        ),
        'eligibility': (
            'Education: a bachelor\'s degree from a university established by law in India, or an equivalent '
            'qualification recognised by the government. You must already have passed when you apply.\n\n'
            'Preferential qualifications (no marks, used only to break ties): a DOEACC/NIELIT "O" level computer '
            'certificate, at least two years in the Territorial Army, or an NCC "B" certificate.\n\n'
            'Age on 1 July 2026: 21 to 28 years (born between 2 July 1998 and 1 July 2005). SC, ST and OBC '
            'candidates who are natives of Uttar Pradesh and UP state government employees get 5 years more (born '
            'on or after 2 July 1993). UP ex-servicemen get 3 years after deducting their army service from their '
            'age. The Platoon Commander PAC / SI Armed Police and Special Security Force posts are for men only.\n\n'
            'Physical standards: height at least 168 cm for General, OBC and SC men and 160 cm for ST men; 152 cm '
            'for General, OBC and SC women and 147 cm for ST women. Men need a chest of 79 cm unexpanded and 84 cm '
            'expanded (ST: 77 and 82 cm), with at least 5 cm expansion. Women must weigh at least 40 kg.'
        ),
        'description': (
            'The Uttar Pradesh Police Recruitment and Promotion Board (UPPRPB) has published the notice for Direct '
            'Recruitment 2026 to 1,668 Sub Inspector and equivalent posts (notice dated 4 December 2026).\n\n'
            'Posts (Unreserved, EWS, OBC, SC, ST):\n'
            'Sub Inspector Civil Police (men and women): 115 - 47, 11, 31, 24, 2.\n'
            'Platoon Commander PAC / Sub Inspector Armed Police (men only): 1,513 - 607, 151, 408, 317, 30.\n'
            'Platoon Commander / Sub Inspector, Special Security Force (men only): 40 - 18, 4, 10, 8, 0.\n'
            'The number of posts can change before the exam. Selection is on written exam merit and the order of '
            'preference you give for the posts in the form; preferences cannot be changed later.\n\n'
            'Pay: Pay Level 6, Rs 35,400 to 1,12,400 (old Pay Band 9300-34800, Grade Pay 4200).\n\n'
            'Written exam: an offline OMR test of 160 objective questions for 400 marks in 2 hours, in four '
            'sections of 40 questions and 100 marks each: General Hindi; Basic Law, Constitution and General '
            'Knowledge; Numerical and Mental Ability; and Mental Aptitude, IQ and Reasoning. Each question has four '
            'options. You need at least 35% in each section and 50% overall. Marks are normalised if the exam is '
            'held in more than one shift.\n\n'
            'After the written exam: document verification and the physical standards test, then the physical '
            'efficiency test, a run of 4.8 km in 28 minutes for men and 2.4 km in 16 minutes for women. The run is '
            'qualifying only, and no extra chance is given after the last PET date.\n\n'
            'Fee: Rs 500 for General, EWS and OBC candidates and Rs 400 for SC and ST candidates.\n\n'
            'How to apply: complete the One Time Registration (OTR) and then apply online on uppbpb.gov.in from 5 '
            'December 2026 to 4 January 2027. The fee can be paid in the same period, and fee reconciliation runs '
            'until 7 January 2027. Upload all certificates with the form. Admit cards and exam dates will be put on '
            'the board\'s website.'
        ),
    },
    {
        'source': (
            'BPSC Advt No. 16/2026 dated 26.11.2026 (Assistant Education Development Officer, Education Department, '
            'Bihar) and its Important Notice, from bpsc.bihar.gov.in (in Hindi)'
        ),
        'slug': 'bpsc-aedo-advt-16-2026',
        'summary_hi': (
            'पद: सहायक शिक्षा विकास पदाधिकारी (AEDO), शिक्षा विभाग, बिहार, कुल 935 (विज्ञापन 16/2026; पुराना विज्ञापन 87/2025 रद्द)\n'
            'वर्गवार: अनारक्षित 374, EWS 93, SC 150, ST 10, EBC 168, BC 112, पिछड़े वर्ग की महिलाएँ 28; बिहार की मूल निवासी महिलाओं के लिए 35% (319 पद)\n'
            'योग्यता: किसी मान्यता प्राप्त विश्वविद्यालय से स्नातक\n'
            'आयु: न्यूनतम 21 वर्ष (1 अगस्त 2026 को); अधिकतम (1 अगस्त 2025 को) अनारक्षित पुरुष 37, BC/EBC व अनारक्षित महिला 40, SC/ST 42 वर्ष\n'
            'वेतन: वेतन स्तर-5, मूल वेतन ₹29,200\n'
            'चयन: प्रारंभिक परीक्षा (150 प्रश्न, 2 घंटे) और मुख्य परीक्षा (सामान्य भाषा क्वालीफाइंग, सामान्य अध्ययन 100, सामान्य योग्यता 100); गलत उत्तर पर 1/3 अंक कटेगा\n'
            'शुल्क: सभी के लिए ₹100; आधार नंबर न देने पर ₹200 बायोमेट्रिक शुल्क अतिरिक्त\n'
            'अंतिम तिथि: 31 दिसंबर 2026 (शुल्क 30 दिसंबर तक), bpsconline.bihar.gov.in पर OTR के बाद'
        ),
        'location': ('15, Nehru Path (Bailey Road)', 'Patna', 'Bihar', '800001'),
        'qualification': 'graduate',
        'state': 'Bihar',
        'title': 'BPSC AEDO Recruitment 2026: 935 Assistant Education Development Officer Posts, Advt 16/2026',
        'organization': 'bpsc',
        'category': 'state-psc',
        'vacancies': 935,
        'application_start_date': datetime.date(2026, 12, 1),
        'application_end_date': datetime.date(2026, 12, 31),
        'exam_date': None,
        'max_age': 37,
        'min_age': 21,
        'salary_min': Decimal('29200'),
        'salary_max': None,
        'application_fee': Decimal('100'),
        'application_link': 'https://bpsconline.bihar.gov.in',
        'meta_description': (
            'BPSC AEDO 2026: 935 Assistant Education Development Officer posts in Bihar (Advt 16/2026), any '
            'graduate, Level 5 pay. Apply by 31 Dec 2026.'
        ),
        'eligibility': (
            'Education: a bachelor\'s degree or equivalent from a recognised university, in any subject.\n\n'
            'Age: at least 21 years on 1 August 2026. The upper age limit is counted on 1 August 2025: 37 years '
            'for unreserved men; 40 years for BC and EBC candidates (men and women) and unreserved women; 42 years '
            'for SC and ST candidates (men and women). Candidates with disabilities get 10 more years. '
            'Ex-servicemen get their defence service plus 3 years, as long as their actual age on the last date of '
            'application is not over 57. Regular employees of the Bihar government get up to 5 years, but can use '
            'this relaxation for at most 5 attempts in BPSC exams counted from 12 December 2022.\n\n'
            'Reservation is only for natives of Bihar. The 35% reservation for women is only for women who are '
            'natives of Bihar. Certificates for reservation and other claims must be issued on or before 31 '
            'December 2026.'
        ),
        'description': (
            'The Bihar Public Service Commission (BPSC) is recruiting 935 Assistant Education Development Officers '
            '(AEDO) for the Education Department, Government of Bihar, under Advertisement No. 16/2026 dated 26 '
            'November 2026. This advertisement replaces the earlier Advertisement No. 87/2025 of 22 August 2025, '
            'which has been cancelled, so candidates must apply again.\n\n'
            'Posts by category: Unreserved 374, EWS 93, SC 150, ST 10, EBC 168, BC 112 and Backward Class women 28. '
            'Out of these, 319 posts are reserved for women (35%), 19 for grandchildren of freedom fighters (2%), '
            'and 37 for candidates with disabilities (10 visually impaired, 9 deaf and hard of hearing, 9 locomotor '
            'disability, 9 mental illness or multiple disabilities). The number of posts may change.\n\n'
            'Selection has two stages. The preliminary exam is a 2-hour objective paper on general studies, with '
            '150 questions for 150 marks: general science, current events, history of India and Bihar, geography, '
            'Indian polity and economy, the national movement and mental ability. It is a screening test only; ten '
            'times as many candidates as posts are called to the main exam, and they apply again for it. The main '
            'exam has three objective papers of 100 questions in 2 hours each: General Language (English 30 marks '
            'and Hindi 70 marks, qualifying, with at least 30% needed), General Studies (100 marks) and General '
            'Aptitude (100 marks). Each question has five options, with option E for "not attempted"; a third of a '
            'mark is deducted for each wrong answer and for each question left completely blank. Minimum qualifying '
            'marks are 40% for General, 36.5% for BC, 34% for EBC and 32% for SC, ST, women and candidates with '
            'disabilities. The merit list is made on main exam marks after document verification. There is no '
            're-evaluation.\n\n'
            'Pay: Pay Level 5, starting basic pay Rs 29,200 a month, plus allowances as revised by the state '
            'government.\n\n'
            'Fee: Rs 100 for every candidate, plus bank charges. Candidates who do not give their Aadhaar number as '
            'identity proof in the online form pay Rs 200 more as a biometric fee.\n\n'
            'How to apply: first do the One Time Registration (OTR) on bpsconline.bihar.gov.in, then fill the AEDO '
            'form. Online applications and fee payment open on 1 December 2026. The last date to pay the fee is 30 '
            'December 2026 and the last date to submit the form is 31 December 2026. Do not send a hard copy to the '
            'Commission.'
        ),
    },
    {
        'source': (
            'BPSC Advt No. 17/2026 to 21/2026 dated 26.11.2026 (Agriculture Department, Bihar: Assistant Director '
            'Agri Engineering, Statistics, Chemistry, Plant Protection and Assistant Controller Weights and Measures) '
            'and its Important Notice, from bpsc.bihar.gov.in (in Hindi)'
        ),
        'slug': 'bpsc-agriculture-advt-17-21-2026',
        'summary_hi': (
            'पद: कृषि विभाग, बिहार में कुल 147 पद (विज्ञापन 17/2026 से 21/2026)\n'
            'पदवार: सहायक निदेशक (कृषि अभियंत्रण) 50, सहायक निदेशक (सांख्यिकी) 36, सहायक नियंत्रक (माप एवं तौल) 26, सहायक निदेशक (रसायन) 21, सहायक निदेशक (पौधा संरक्षण) 14\n'
            'योग्यता: पद के अनुसार कृषि अभियंत्रण, सांख्यिकी/गणित, विज्ञान (भौतिकी के साथ)/अभियंत्रण, कृषि विज्ञान/रसायन, या पौधा संरक्षण के साथ कृषि में स्नातक\n'
            'आयु (1 अगस्त 2026 को): 21 से 37 वर्ष (अनारक्षित पुरुष); BC/EBC व अनारक्षित महिला 40, SC/ST 42 वर्ष; संविदा कर्मियों को छूट\n'
            'वेतन: वेतन स्तर-9\n'
            'चयन: लिखित परीक्षा (सामान्य हिंदी क्वालीफाइंग 100, सामान्य ज्ञान 100, विषय के दो पत्र 200-200) और 50 अंक का साक्षात्कार; संविदा अनुभव पर अधिकतम 25 अंक की वरीयता\n'
            'शुल्क: सभी के लिए ₹100; आधार न देने पर ₹200 अतिरिक्त\n'
            'तिथियाँ: आवेदन 15 दिसंबर 2026 से 12 जनवरी 2027 तक (शुल्क 11 जनवरी तक), bpsconline.bihar.gov.in'
        ),
        'location': ('15, Nehru Path (Bailey Road)', 'Patna', 'Bihar', '800001'),
        'qualification': 'graduate',
        'state': 'Bihar',
        'title': 'BPSC Agriculture Department Recruitment 2026: 147 Assistant Director Posts, Advt 17-21/2026',
        'organization': 'bpsc',
        'category': 'state-psc',
        'vacancies': 147,
        'application_start_date': datetime.date(2026, 12, 15),
        'application_end_date': datetime.date(2027, 1, 12),
        'exam_date': None,
        'max_age': 37,
        'min_age': 21,
        'salary_min': Decimal('53100'),
        'salary_max': None,
        'application_fee': Decimal('100'),
        'application_link': 'https://bpsconline.bihar.gov.in',
        'meta_description': (
            'BPSC Agriculture 2026: 147 Assistant Director and Assistant Controller posts in Bihar (Advt 17-21/2026), '
            'Level 9. Apply 15 Dec 2026 to 12 Jan 2027.'
        ),
        'eligibility': (
            'Education, by post:\n'
            'Assistant Director (Agriculture Engineering), Bihar Agriculture Service Category-2: a bachelor\'s degree '
            'in Agricultural Engineering from a recognised agricultural university, institute or central university '
            '(agriculture faculty).\n'
            'Assistant Director (Statistics), Category-9: a bachelor\'s degree in Statistics or Mathematics, or in '
            'Agriculture Statistics in Agriculture Science, from a recognised agricultural university, institute or '
            'central university.\n'
            'Assistant Controller (Weights and Measures), Category-8: a bachelor\'s degree in Science with Physics, '
            'or in Engineering or Technology, from a recognised university, institute or national university.\n'
            'Assistant Director (Chemistry), Category-3: a bachelor\'s degree in Agriculture Science, or in Science '
            'with Chemistry.\n'
            'Assistant Director (Plant Protection), Category-5: a bachelor\'s degree in Agriculture with Plant '
            'Protection as an elective, from a recognised agricultural university, institute or central university.\n\n'
            'Age on 1 August 2026: at least 21 years. Upper limit 37 years for unreserved men; 40 for BC and EBC '
            'candidates and unreserved women; 42 for SC and ST candidates. Contract staff working on the same post '
            'under the Bihar government get as many years of relaxation as they have worked, up to an age of 60 on '
            '1 August 2026. Candidates who were within the age limit at any time between 1 August 2024 (Advt 17 '
            'and 21), 1 August 1992 (Advt 18 and 19) or 1 August 2015 (Advt 20) and 1 August 2026 are also eligible. '
            'Disabled candidates get 10 more years, ex-servicemen their defence service plus 3 years (actual age up '
            'to 57), and regular Bihar government employees up to 5 years for at most 5 attempts.'
        ),
        'description': (
            'The Bihar Public Service Commission (BPSC) has advertised 147 posts in the Agriculture Department, '
            'Government of Bihar, under Advertisement Nos. 17/2026 to 21/2026 dated 26 November 2026. All posts are '
            'in Pay Level 9.\n\n'
            'Posts (Unreserved, SC, ST, EBC, BC, EWS, BC women):\n'
            'Advt 17/2026, Assistant Director (Agriculture Engineering): 50 posts - 25, 4, 0, 7, 9, 5, 0.\n'
            'Advt 18/2026, Assistant Director (Statistics): 36 posts - 14, 6, 1, 7, 4, 3, 1.\n'
            'Advt 19/2026, Assistant Controller (Weights and Measures): 26 posts - 10, 4, 1, 4, 3, 3, 1.\n'
            'Advt 20/2026, Assistant Director (Chemistry): 21 posts - 8, 4, 0, 2, 4, 2, 1.\n'
            'Advt 21/2026, Assistant Director (Plant Protection): 14 posts - 10, 0, 1, 1, 1, 1, 0.\n'
            '35% of posts in each category are for women who are natives of Bihar, and 4% for candidates with '
            'disabilities. The numbers may change.\n\n'
            'Selection: a written exam and an interview. The written exam has four objective papers, each with '
            '100 questions in 2 hours: General Hindi (100 marks, qualifying with at least 30 marks, not counted in '
            'merit), General Knowledge (100 marks) and two papers on the subject of the post (200 marks each). '
            'Each question has five options, with E for "not attempted"; a third of a mark is cut for each wrong or '
            'fully blank answer. Minimum qualifying marks in the written exam are 40% for General, 36.5% for BC, '
            '34% for EBC and 32% for SC, ST, women and disabled candidates. Two and a half times as many candidates '
            'as posts are called for an interview of 50 marks. The final merit list gives up to 75 marks for the '
            'written and interview score and up to 25 marks for contract service on the same post under the Bihar '
            'government (5 marks per year). There is no re-evaluation.\n\n'
            'Fee: Rs 100 for every candidate, plus bank charges; Rs 200 more as a biometric fee if you do not give '
            'your Aadhaar number in the form.\n\n'
            'How to apply: complete the One Time Registration (OTR) on bpsconline.bihar.gov.in and then apply '
            'online between 15 December 2026 and 12 January 2027. The fee must be paid by 11 January 2027. The '
            'syllabus for each subject is on bpsc.bihar.gov.in.'
        ),
    },
    {
        'source': (
            'BPSC Advt No. 22/2026 dated 27.11.2026 (Assistant Government Examiner of Questioned Documents, Home '
            'Department, Police Branch, Bihar) and its Important Notice, from bpsc.bihar.gov.in (in Hindi)'
        ),
        'slug': 'bpsc-ageqd-advt-22-2026',
        'summary_hi': (
            'पद: सहायक राजकीय संदिग्ध लेख्य परीक्षक, गृह विभाग (आरक्षी शाखा), बिहार, कुल 6 (विज्ञापन 22/2026)\n'
            'वर्गवार: अनारक्षित 2, EWS 1, SC 1, EBC 1, BC 1\n'
            'योग्यता: रसायन विज्ञान, भौतिकी, गणित या फॉरेंसिक विज्ञान में स्नातकोत्तर (M.Sc.)\n'
            'आयु (1 अगस्त 2026 को): 21 से 37 वर्ष (अनारक्षित पुरुष); BC/EBC व अनारक्षित महिला 40, SC/ST 42 वर्ष\n'
            'वेतन: पे लेवल-8\n'
            'चयन: शैक्षणिक योग्यता के अंक (अधिकतम 80) और 20 अंक का साक्षात्कार; पदों के पाँच गुना अभ्यर्थी साक्षात्कार के लिए बुलाए जाएँगे\n'
            'शुल्क: सभी के लिए ₹100; आधार न देने पर ₹200 अतिरिक्त\n'
            'तिथियाँ: आवेदन 15 दिसंबर 2026 से 14 जनवरी 2027 तक (शुल्क 13 जनवरी तक), bpsconline.bihar.gov.in'
        ),
        'location': ('15, Nehru Path (Bailey Road)', 'Patna', 'Bihar', '800001'),
        'qualification': 'pg',
        'state': 'Bihar',
        'title': 'BPSC AGEQD Recruitment 2026: 6 Questioned Documents Examiner Posts, Advt 22/2026',
        'organization': 'bpsc',
        'category': 'state-psc',
        'vacancies': 6,
        'application_start_date': datetime.date(2026, 12, 15),
        'application_end_date': datetime.date(2027, 1, 14),
        'exam_date': None,
        'max_age': 37,
        'min_age': 21,
        'salary_min': Decimal('47600'),
        'salary_max': None,
        'application_fee': Decimal('100'),
        'application_link': 'https://bpsconline.bihar.gov.in',
        'meta_description': (
            'BPSC AGEQD 2026 (Advt 22/2026): 6 Assistant Government Examiner of Questioned Documents posts, M.Sc. '
            'needed, no written exam. Apply by 14 Jan 2027.'
        ),
        'eligibility': (
            'Education: a master\'s degree in Chemistry, Physics, Mathematics or Forensic Science from a recognised '
            'university, or an equivalent. An equivalent means a postgraduate degree in one of these subjects '
            'earned through 10+2+3+2, 10+2+4+1 or 10+2+5 (integrated master\'s) years of study.\n\n'
            'Age on 1 August 2026: at least 21 years. Upper limit 37 years for unreserved men; 40 for BC and EBC '
            'candidates and unreserved women; 42 for SC and ST candidates. Candidates who were within the age limit '
            'at any time between 1 August 2010 and 1 August 2026 are also eligible. Disabled candidates get 10 more '
            'years, ex-servicemen their defence service plus 3 years (actual age up to 57), and regular Bihar '
            'government employees up to 5 years for at most 5 attempts. Reservation is only for natives of Bihar.'
        ),
        'description': (
            'The Bihar Public Service Commission (BPSC) is recruiting 6 Assistant Government Examiners of Questioned '
            'Documents (Sahayak Rajkiya Sandigdh Lekhya Parikshak) for the Home Department (Police Branch), '
            'Government of Bihar, under Advertisement No. 22/2026 dated 27 November 2026. The examiner checks '
            'disputed handwriting, signatures and documents for police and court cases.\n\n'
            'Posts: Unreserved 2, EWS 1, SC 1, EBC 1 and BC 1. No posts are reserved for women, freedom fighters\' '
            'grandchildren or disabled candidates in this advertisement. The number may change. Pay: Pay Level 8.\n\n'
            'Selection: there is no written exam. Candidates are ranked on marks for their academic record (up to '
            '80) and an interview (20 marks). Academic marks depend on the division in each exam: Matric 15, 13 or '
            '11; Intermediate (I.Sc.) 18, 16 or 14; B.Sc. 22, 20 or 18; and M.Sc. 25, 23 or 21 for first, second or '
            'third division. CGPA is converted to percentage using the university\'s own formula, so keep that '
            'formula ready. Five times as many candidates as posts are called for document verification and the '
            'interview, and the merit list is made on the total.\n\n'
            'Fee: Rs 100 for every candidate, plus bank charges; Rs 200 more as a biometric fee if you do not give '
            'your Aadhaar number in the form.\n\n'
            'How to apply: complete the One Time Registration (OTR) on bpsconline.bihar.gov.in and apply online '
            'between 15 December 2026 and 14 January 2027. The fee must be paid by 13 January 2027.'
        ),
    },
    {
        'source': (
            'BPSC Advt No. 26/2026 dated 07.12.2026 (District Art and Culture Officer, Bihar Art and Culture Service, '
            'Art and Culture Department) and its Important Notice, from bpsc.bihar.gov.in (in Hindi)'
        ),
        'slug': 'bpsc-district-art-culture-officer-26-2026',
        'summary_hi': (
            'पद: जिला कला एवं संस्कृति पदाधिकारी (बिहार कला एवं संस्कृति सेवा), कुल 4 (विज्ञापन 26/2026)\n'
            'वर्गवार: अनारक्षित 1 (मूक बधिर दिव्यांग के लिए), SC 2, EBC 1\n'
            'योग्यता: स्नातक के साथ नाट्यकला में स्नातकोत्तर/PG डिप्लोमा, या नृत्य/संगीत में स्नातकोत्तर, या ललित कला/कला इतिहास में मास्टर डिग्री\n'
            'आयु (1 अगस्त 2026 को): 21 से 37 वर्ष (अनारक्षित पुरुष); BC/EBC व अनारक्षित महिला 40, SC/ST 42 वर्ष\n'
            'वेतन: वेतन स्तर-6, ₹35,400–1,12,400\n'
            'चयन: प्रारंभिक परीक्षा (150 अंक), मुख्य परीक्षा (सामान्य हिंदी क्वालीफाइंग, सामान्य अध्ययन 2 पत्र, कला इतिहास, कला प्रबंधन) और 100 अंक का साक्षात्कार\n'
            'शुल्क: सभी के लिए ₹100; आधार न देने पर ₹200 अतिरिक्त\n'
            'तिथियाँ: आवेदन 23 दिसंबर 2026 से 22 जनवरी 2027 तक (शुल्क 21 जनवरी तक), bpsconline.bihar.gov.in'
        ),
        'location': ('15, Nehru Path (Bailey Road)', 'Patna', 'Bihar', '800001'),
        'qualification': 'pg',
        'state': 'Bihar',
        'title': 'BPSC District Art and Culture Officer Recruitment 2026: 4 Posts, Advt 26/2026',
        'organization': 'bpsc',
        'category': 'state-psc',
        'vacancies': 4,
        'application_start_date': datetime.date(2026, 12, 23),
        'application_end_date': datetime.date(2027, 1, 22),
        'exam_date': None,
        'max_age': 37,
        'min_age': 21,
        'salary_min': Decimal('35400'),
        'salary_max': Decimal('112400'),
        'application_fee': Decimal('100'),
        'application_link': 'https://bpsconline.bihar.gov.in',
        'meta_description': (
            'BPSC District Art and Culture Officer 2026: 4 posts (Advt 26/2026), PG in drama, dance, music or fine '
            'arts, Level 6 pay. Apply 23 Dec 2026 to 22 Jan 2027.'
        ),
        'eligibility': (
            'Education: a graduation degree from a recognised university, and in addition a postgraduate diploma in '
            'Dramatic Arts or a PG in Theatre or Dramatics, or a postgraduate or equivalent degree in dance, music, '
            'fine arts or art history.\n\n'
            'Age on 1 August 2026: at least 21 years. Upper limit 37 years for unreserved men; 40 for BC and EBC '
            'candidates and unreserved women; 42 for SC and ST candidates. Candidates who were within the age limit '
            'at any time between 1 August 2021 and 1 August 2026 are also eligible. Disabled candidates get 10 more '
            'years, ex-servicemen their defence service plus 3 years (actual age up to 57), and regular Bihar '
            'government employees up to 5 years for at most 5 attempts. Reservation is only for natives of Bihar.'
        ),
        'description': (
            'The Bihar Public Service Commission (BPSC) is recruiting 4 District Art and Culture Officers (Bihar Art '
            'and Culture Service) for the Art and Culture Department, Government of Bihar, under Advertisement No. '
            '26/2026 dated 7 December 2026.\n\n'
            'Posts: Unreserved 1, SC 2 and EBC 1. The one unreserved post is for a deaf or hard of hearing '
            'candidate. The number may change. Pay: Pay Level 6, Rs 35,400 to 1,12,400.\n\n'
            'Selection has three stages. The preliminary exam is a 2-hour objective paper on general studies for 150 '
            'marks, at the level of the BPSC combined competitive exam; it is only a screening test, and ten times '
            'as many candidates as posts go to the main exam. A third of a mark is cut for each wrong or fully '
            'blank answer. The main (written, descriptive) exam has General Hindi (100 marks in 3 hours, qualifying '
            'with at least 30%: essay 30, grammar 30, sentence structure 25, precis 15), General Studies Paper 1 and '
            'Paper 2 (100 marks each, 3 hours each), History of Art and the Art Tradition of Bihar (100 marks) and '
            'Art Management (100 marks). Minimum qualifying marks are 40% for General, 36.5% for BC, 34% for EBC and '
            '32% for SC, ST, women and disabled candidates. Two and a half times as many candidates as posts are '
            'called for an interview of 100 marks, and the final list is made on main exam plus interview marks.\n\n'
            'Fee: Rs 100 for every candidate, plus bank charges; Rs 200 more as a biometric fee if you do not give '
            'your Aadhaar number in the form.\n\n'
            'How to apply: complete the One Time Registration (OTR) on bpsconline.bihar.gov.in and apply online '
            'between 23 December 2026 and 22 January 2027. The fee must be paid by 21 January 2027. The detailed '
            'syllabus is on bpsc.bihar.gov.in.'
        ),
    },
    {
        'source': (
            'BPSC Advt No. 27/2026 dated 07.12.2026 (Exploration and Excavation Officer / Assistant Director '
            '(Conservation) / Conservation Officer, Bihar Archaeology Service, Art and Culture Department) and its '
            'Important Notice, from bpsc.bihar.gov.in (in Hindi)'
        ),
        'slug': 'bpsc-exploration-excavation-officer-27-2026',
        'summary_hi': (
            'पद: अन्वेषण एवं उत्खनन पदाधिकारी / सहायक निदेशक (संरक्षण) / संरक्षण पदाधिकारी (बिहार पुरातत्व सेवा), कुल 2 – अनारक्षित 1, पिछड़ा वर्ग 1 (विज्ञापन 27/2026)\n'
            'योग्यता: प्राचीन भारतीय इतिहास एवं संस्कृति/पुरातत्व या प्राचीन भारतीय एवं एशियाई अध्ययन/प्राचीन भारतीय इतिहास एवं कला इतिहास में स्नातकोत्तर; साथ में म्यूज़ियोलॉजी/पुरातत्व में PG डिप्लोमा (कम से कम 55%) या उत्खनन/संरक्षण/संग्रहालय में 3 वर्ष का अनुभव\n'
            'आयु (1 अगस्त 2026 को): 21 से 37 वर्ष (अनारक्षित पुरुष); BC/EBC व अनारक्षित महिला 40, SC/ST 42 वर्ष\n'
            'वेतन: वेतन स्तर-6, ₹35,400–1,12,400\n'
            'चयन: लिखित परीक्षा (दो वस्तुनिष्ठ पत्र, 45-45 अंक, 1-1 घंटा) और 10 अंक का साक्षात्कार\n'
            'शुल्क: सभी के लिए ₹100; आधार न देने पर ₹200 अतिरिक्त\n'
            'तिथियाँ: आवेदन 23 दिसंबर 2026 से 22 जनवरी 2027 तक (शुल्क 21 जनवरी तक), bpsconline.bihar.gov.in'
        ),
        'location': ('15, Nehru Path (Bailey Road)', 'Patna', 'Bihar', '800001'),
        'qualification': 'pg',
        'state': 'Bihar',
        'title': 'BPSC Exploration and Excavation Officer / Assistant Director (Conservation) Recruitment 2026',
        'organization': 'bpsc',
        'category': 'state-psc',
        'vacancies': 2,
        'application_start_date': datetime.date(2026, 12, 23),
        'application_end_date': datetime.date(2027, 1, 22),
        'exam_date': None,
        'max_age': 37,
        'min_age': 21,
        'salary_min': Decimal('35400'),
        'salary_max': Decimal('112400'),
        'application_fee': Decimal('100'),
        'application_link': 'https://bpsconline.bihar.gov.in',
        'meta_description': (
            'BPSC Exploration and Excavation Officer 2026 (Advt 27/2026): 2 Bihar Archaeology Service posts, PG in '
            'ancient history or archaeology. Apply by 22 Jan 2027.'
        ),
        'eligibility': (
            'Essential qualifications:\n'
            '(a) A postgraduate degree in Ancient Indian History and Culture or Archaeology, or in Ancient Indian '
            'and Asian Studies or Ancient Indian History and Art History; and\n'
            '(b) a postgraduate diploma in Museology or in Archaeology with at least 55% marks, or three years of '
            'work experience in excavation, conservation or a museum. Experience on any post in excavation, '
            'conservation or a museum counts, and the experience certificate must come from the head of the museum '
            'or archaeology office. If the diploma is graded in CGPA, the conversion formula of the board or '
            'university is needed, otherwise the AICTE formula is used.\n\n'
            'Age on 1 August 2026: at least 21 years. Upper limit 37 years for unreserved men; 40 for BC and EBC '
            'candidates and unreserved women; 42 for SC and ST candidates. Candidates who were within the age limit '
            'at any time between 1 August 1979 and 1 August 2026 are also eligible. Disabled candidates get 10 more '
            'years, ex-servicemen their defence service plus 3 years (actual age up to 57), and regular Bihar '
            'government employees up to 5 years for at most 5 attempts. Reservation is only for natives of Bihar.'
        ),
        'description': (
            'The Bihar Public Service Commission (BPSC) is recruiting for 2 posts of Exploration and Excavation '
            'Officer / Assistant Director (Conservation) / Conservation Officer in the Bihar Archaeology Service, '
            'under the Art and Culture Department, Government of Bihar. The advertisement is No. 27/2026 dated 7 '
            'December 2026.\n\n'
            'Posts: 2 in all, 1 Unreserved and 1 Backward Class (BC). The number may change. Pay: Pay Level 6, Rs '
            '35,400 to 1,12,400.\n\n'
            'Selection: a written exam and an interview. The written exam has two objective papers of 45 questions '
            'and 45 marks each, 1 hour each. Paper 1 covers ancient Indian political and cultural history up to 1206 '
            'AD; Paper 2 covers iconography, epigraphy, numismatics, museology and archaeology. Each question has '
            'five options, with E for "not attempted"; a third of a mark is cut for each wrong or fully blank '
            'answer. Minimum qualifying marks are 40% for General, 36.5% for BC, 34% for EBC and 32% for SC, ST, '
            'women and disabled candidates. Two and a half times as many candidates as posts are called for an '
            'interview of 10 marks, and the merit list is made on the total. There is no re-evaluation.\n\n'
            'Fee: Rs 100 for every candidate, plus bank charges; Rs 200 more as a biometric fee if you do not give '
            'your Aadhaar number in the form.\n\n'
            'How to apply: complete the One Time Registration (OTR) on bpsconline.bihar.gov.in and apply online '
            'between 23 December 2026 and 22 January 2027. The fee must be paid by 21 January 2027.'
        ),
    },
    {
        'source': (
            'GSSSB Advt No. 465/202627 and 466/202627 (Food Safety Officer, Class-3), detailed instructions of '
            '27 Oct 2026 and amendment notice of 10 Dec 2026, from ojas.gujarat.gov.in (in Gujarati)'
        ),
        'slug': 'gsssb-food-safety-officer-465-466-202627',
        'summary_hi': (
            'पद: फूड सेफ्टी ऑफिसर, वर्ग-3, कुल 90 – सामान्य भर्ती 84 (विज्ञापन 465/202627) और दिव्यांग विशेष भर्ती 6 (विज्ञापन 466/202627); स्वास्थ्य एवं परिवार कल्याण विभाग, गुजरात\n'
            'योग्यता: डेयरी टेक्नोलॉजी, बायोटेक्नोलॉजी, ऑयल टेक्नोलॉजी, पशु चिकित्सा विज्ञान, बायो-केमिस्ट्री, माइक्रोबायोलॉजी, रसायन विज्ञान या मेडिसिन में स्नातक/स्नातकोत्तर/डॉक्टरेट; या MBBS, BDS, BHMS, BUMS, BSMS, BAMS; या फूड टेक्नोलॉजी अथवा कृषि विज्ञान से जुड़े विषयों में डिग्री; साथ में कंप्यूटर का बुनियादी ज्ञान और गुजराती या हिंदी का ज्ञान\n'
            'आयु (10 नवंबर 2026 को): 18–37 वर्ष; सामान्य वर्ग की महिलाओं और आरक्षित वर्ग के पुरुषों को 5 वर्ष (अधिकतम 42), आरक्षित वर्ग की महिलाओं को 10 वर्ष (अधिकतम 45) की छूट\n'
            'वेतन: पहले 5 वर्ष ₹40,800 प्रति माह निश्चित वेतन, फिर लेवल-5 (₹29,200–92,300)\n'
            'चयन: एक चरण की MCQ परीक्षा (CBRT/OMR) – 210 प्रश्न, 3 घंटे; भाग-A 90 अंक, भाग-B 120 अंक; गलत उत्तर पर 1/4 अंक कटेगा; दोनों भागों में अलग-अलग 40% ज़रूरी\n'
            'शुल्क: सामान्य वर्ग ₹500; सभी महिलाएँ, SEBC, SC, ST, EWS, दिव्यांग व पूर्व सैनिक ₹400; परीक्षा देने पर शुल्क वापस\n'
            'अंतिम तिथि: 28 दिसंबर 2026, रात 11:59 बजे; शुल्क 31 दिसंबर 2026 तक (ojas.gujarat.gov.in)'
        ),
        'location': ('Block No. 2, First Floor, Karmayogi Bhavan, Sector 10-A', 'Gandhinagar', 'Gujarat', ''),
        'qualification': 'graduate',
        'state': 'Gujarat',
        'title': 'GSSSB Food Safety Officer Recruitment 2026: 90 Posts, Advt 465 and 466/202627',
        'organization': 'gsssb',
        'category': 'state-psc',
        'vacancies': 90,
        'application_start_date': datetime.date(2026, 10, 27),
        'application_end_date': datetime.date(2026, 12, 28),
        'exam_date': None,
        'max_age': 37,
        'min_age': 18,
        'salary_min': Decimal('40800'),
        'salary_max': None,
        'application_fee': Decimal('500'),
        'application_link': 'https://ojas.gujarat.gov.in',
        'update_date': datetime.date(2026, 12, 10),
        'update_note': (
            'GSSSB has extended the last date to 28 December 2026 (fee by 31 December) and widened the qualification '
            'under the amended recruitment rules of 8 December 2026. Candidates who already applied need not apply again.'
        ),
        'meta_description': (
            'GSSSB Food Safety Officer 2026: 90 Class-3 posts (Advt 465 and 466) in Gujarat, Rs 40,800 fixed pay, '
            'age 18-37. Apply on OJAS by 28 Dec 2026.'
        ),
        'eligibility': (
            'Education (as amended by the Health and Family Welfare Department notification of 8 December 2026): a '
            'bachelor\'s, master\'s or doctorate degree in Dairy Technology, Biotechnology, Oil Technology, Veterinary '
            'Sciences, Bio-Chemistry, Microbiology, Chemistry or Medicine; or an MBBS, BDS, BHMS, BUMS, BSMS, BAMS or '
            'Bachelor of Sowa Rigpa Medicine and Surgery; or a bachelor\'s, master\'s or doctorate degree in a '
            'discipline allied to Food Technology (such as Food Engineering, Food Processing Technology, Food '
            'Biotechnology, or Food Safety and Quality Management) or to Agricultural Science (Agriculture, '
            'Agricultural Engineering, Biotechnology, Dairy Technology, Fisheries, Food Technology, Food Nutrition and '
            'Dietetics, Horticulture), from a recognised university. You also need basic computer knowledge as laid '
            'down in the Gujarat Civil Services Classification and Recruitment (General) Rules, 1967, and adequate '
            'knowledge of Gujarati or Hindi or both. Anyone with a financial interest in the manufacture, import or '
            'sale of food cannot be appointed.\n\n'
            'Age on 10 November 2026: 18 to 37 years. This age cut-off date did not change with the extension; the '
            'cut-off date for qualifications and for the SEBC non-creamy layer and EWS certificates is now 28 '
            'December 2026. Upper age relaxation: 5 years for General category women and for reserved category men '
            '(maximum 42); 10 years for reserved category women (maximum 45); 10 to 20 years for candidates with '
            'disabilities depending on category and gender (maximum 45); ex-servicemen get their length of service '
            'plus 3 years. Reservation is only for reserved category candidates originally from Gujarat, and SEBC '
            'and EWS candidates need certificates in the formats and date ranges given in the notice to get the age '
            'relaxation.'
        ),
        'description': (
            'The Gujarat Subordinate Service Selection Board (GSSSB) is recruiting Food Safety Officers, Class-3, '
            'for the office of the Commissioner, Food and Drugs Control Administration, under the Health and Family '
            'Welfare Department of the Government of Gujarat. There are two advertisements:\n'
            'Advt No. 465/202627 (general recruitment): 84 posts - General 40, EWS 8, SEBC 19, SC 7, ST 10. Of '
            'these, 26 are reserved for women (General 13, EWS 2, SEBC 6, SC 2, ST 3) and 8 for ex-servicemen.\n'
            'Advt No. 466/202627 (special recruitment drive for persons with disabilities): 6 posts - 2 for blind '
            'or low vision, 2 for deaf or hard of hearing, 1 for locomotor disability (including cerebral palsy, '
            'leprosy cured, dwarfism, acid attack victims and muscular dystrophy) and 1 for groups D and E (autism, '
            'intellectual disability, specific learning disability, mental illness and multiple disabilities).\n'
            'The numbers may change.\n\n'
            'Extension: the advertisements first opened on 27 October 2026. On 10 December 2026 GSSSB extended the '
            'last date to 28 December 2026 (11:59 pm), with fees payable online until 31 December 2026, because the '
            'recruitment rules were amended on 8 December 2026 to accept the wider qualifications set by the '
            'Government of India. Candidates who applied earlier do not need to apply again.\n\n'
            'Selection: a single-stage objective (MCQ) exam, computer based or OMR, of 210 questions in 3 hours. '
            'Part A (90 marks): reasoning and data interpretation 30, quantitative aptitude 30, and the Constitution '
            'of India, current affairs and Gujarati and English comprehension 30. Part B (120 marks): questions on '
            'the subject related to the post. A quarter of the marks for a question is deducted for each wrong '
            'answer. You need at least 40% in Part A and 40% in Part B separately, for every category. About twice '
            'as many candidates as posts in each category are then called for certificate verification, and the '
            'selection list is drawn up on total marks.\n\n'
            'Pay: a fixed salary of Rs 40,800 a month for the first five years, after which, on satisfactory service, '
            'the officer is appointed to the regular 7th Pay Commission scale of Rs 29,200 to 92,300 (Level 5).\n\n'
            'Fee: Rs 500 for General category candidates and Rs 400 for all women, SEBC, SC, ST, EWS, disabled and '
            'ex-servicemen candidates, paid online. The fee is refunded to candidates who appear in the exam.\n\n'
            'Important dates: apply on ojas.gujarat.gov.in until 11:59 pm on 28 December 2026 and pay the fee by '
            '11:59 pm on 31 December 2026. The exam date and admit card notice will be published on '
            'gsssb.gujarat.gov.in. For help, GSSSB gives the phone number 079-23258916.'
        ),
    },
    {
        'source': 'NLCIL Advt. No. 10/2026 (official PDF on nlcindia.in)',
        'slug': 'nlc-graduate-executive-trainee-gate-2025',
        'summary_hi': (
            'पद: ग्रेजुएट एग्ज़ीक्यूटिव ट्रेनी कुल 143 – मैकेनिकल 66, इलेक्ट्रिकल 44, सिविल 23, माइनिंग 10 (विज्ञापन 10/2026)\n'
            'योग्यता: मैकेनिकल, इलेक्ट्रिकल, सिविल या माइनिंग इंजीनियरिंग में डिग्री 60% अंकों के साथ (SC/ST 50%) और GATE 2025 का वैध स्कोर (ME, EE, CE या MN); दूसरे वर्ष का GATE स्कोर मान्य नहीं\n'
            'आयु (1 नवंबर 2026 को): UR/EWS 30, OBC (NCL) 33, SC/ST 35 वर्ष\n'
            'वेतन: एक वर्ष प्रशिक्षण में मूल वेतन ₹50,000 (E-2), फिर E-3 ग्रेड में ₹60,000; लगभग ₹14.5 लाख वार्षिक CTC\n'
            'चयन: कोई लिखित परीक्षा नहीं – GATE 2025 अंक 80% और साक्षात्कार 20%\n'
            'शुल्क: UR, EWS, OBC ₹854; SC, ST, दिव्यांग व पूर्व सैनिक ₹354\n'
            'अंतिम तिथि: 14 दिसंबर 2026, शाम 5 बजे (शुल्क रात 11:45 बजे तक) (nlcindia.in)'
        ),
        'location': ('Corporate Office, Block-1', 'Neyveli', 'Tamil Nadu', '607801'),
        'qualification': 'graduate',
        'title': 'NLC India Graduate Executive Trainee Recruitment 2026 (143 Posts through GATE 2025)',
        'organization': 'nlc-india',
        'category': 'engineering',
        'vacancies': 143,
        'application_start_date': datetime.date(2026, 11, 13),
        'application_end_date': datetime.date(2026, 12, 14),
        'exam_date': None,
        'max_age': 30,
        'min_age': None,
        'salary_min': Decimal('50000'),
        'salary_max': Decimal('160000'),
        'application_fee': Decimal('854'),
        'application_link': 'https://www.nlcindia.in',
        'meta_description': (
            'NLC India GET 2026: 143 posts via GATE 2025 in Mechanical, Electrical, Civil and Mining. '
            'Rs 50,000 basic pay, last date 14 Dec 2026.'
        ),
        'eligibility': (
            'A full-time or part-time bachelor\'s degree in Mechanical, Electrical, Civil or Mining '
            'Engineering (or the closely related branches listed in the notification), with at least '
            '60% marks (50% for SC/ST), held on 1 November 2026. You must also have a valid GATE 2025 '
            'score in the matching paper (ME, EE, CE or MN); scores from other GATE years are not accepted.\n\n'
            'Upper age limit on 1 November 2026: 30 years for UR/EWS, 33 for OBC (NCL), 35 for SC/ST, '
            'with further relaxation for PwBD and ex-servicemen as per government rules.'
        ),
        'description': (
            'NLC India Limited, the Navratna public sector company known for lignite mining and thermal '
            'power at Neyveli, is hiring 143 Graduate Executive Trainees (Advertisement No. 10/2026). '
            'There is no separate written test: candidates are selected on their GATE 2025 score and an '
            'interview, which makes this a good option for engineers who already have a strong GATE result.\n\n'
            'Posts by discipline: Mechanical 66, Electrical 44, Civil 23 and Mining 10. The vacancies are '
            'spread over four work areas: thermal power stations, mines and allied services, renewable '
            'energy and projects, and services and support. You choose your preferred area when applying, '
            'and postings can be at Neyveli (Tamil Nadu), Barsingsar (Rajasthan), Talabira (Odisha), South '
            'Pachwara (Jharkhand), solar and wind project sites, or joint ventures at Tuticorin and Ghatampur.\n\n'
            'How selection works: your GATE 2025 marks carry 80% of the final score and the interview 20%. '
            'NLC shortlists candidates for interview area by area, in order of GATE marks, keeping the '
            'reservation rules in mind. Ties are broken by age (the older candidate ranks higher) and then '
            'alphabetically.\n\n'
            'Pay and training: trainees spend one year in training on a basic pay of Rs 50,000 a month in '
            'the E-2 scale (Rs 50,000 to 1,60,000), plus dearness allowance and a 35% common allowance. '
            'NLC puts the cost to company at about Rs 14.5 lakh a year. After training, officers move to the '
            'E-3 grade with a basic pay of Rs 60,000. Selected candidates cannot ask for a transfer during '
            'their first three years.\n\n'
            'Fee: Rs 854 for UR, EWS and OBC (NCL) candidates (a Rs 500 application fee plus a Rs 354 '
            'processing fee). SC, ST, PwBD and ex-servicemen candidates pay only the Rs 354 processing fee.\n\n'
            'Important dates: online registration is open from 13 November 2026 (10 am) to 14 December 2026 '
            '(5 pm). The last time to pay the fee online is 14 December 2026 at 11:45 pm, and candidates who '
            'registered and paid in time can complete their application until 16 December 2026 (5 pm). '
            'Apply only through the official website, www.nlcindia.in; paper applications are not accepted.\n\n'
            'Before you apply: check that your degree branch exactly matches one in the notification, because '
            'NLC says equivalent or combined branches will not be considered. If your university gives a '
            'CGPA, the notification treats 6.0 on a 10-point scale as 60%, and percentages are not rounded '
            'up. Reserved category candidates need certificates in the central government format; see our '
            'guides to the EWS certificate and the OBC Non-Creamy Layer certificate for the common mistakes.'
        ),
    },
    {
        'source': 'SIDBI Advertisement No. 8/Grade \'A\' and \'B\'/2026-27 (official PDF on sidbi.in)',
        'slug': 'sidbi-assistant-manager-grade-a-b-2026',
        'location': ('SIDBI Tower, 15 Ashok Marg', 'Lucknow', 'Uttar Pradesh', '226001'),
        'qualification': 'graduate',
        'title': 'SIDBI Grade A and Grade B Officer Recruitment 2026 (68 Posts)',
        'organization': 'sidbi',
        'category': 'bank',
        'vacancies': 68,
        'application_start_date': datetime.date(2026, 11, 21),
        'application_end_date': datetime.date(2026, 12, 11),
        'exam_date': datetime.date(2026, 12, 27),
        'max_age': 30,
        'min_age': 21,
        'salary_min': Decimal('62500'),
        'salary_max': Decimal('126100'),
        'application_fee': None,
        'application_link': 'https://www.sidbi.in/en/careers',
        'meta_description': (
            'SIDBI Assistant Manager Grade A and Manager Grade B 2026: 68 posts, 2 years experience needed, '
            'exam 27 Dec 2026, last date 11 Dec 2026.'
        ),
        'eligibility': (
            'Assistant Manager Grade A (General stream): a graduation degree in Commerce, Economics, '
            'Mathematics, Statistics, Business Administration or Engineering with at least 60% marks (50% '
            'for SC/ST/PwBD), or CA, CS, CMA, CFA, or a full-time two-year MBA/PGDM. You also need at least '
            'two years of work experience as an officer after your qualification. The Hindi, Legal and IT '
            'streams, and the Grade B posts, have their own qualification and experience rules in the '
            'notification.\n\n'
            'Age on 21 November 2026: 21 to 30 years for Grade A (born between 21 November 1996 and 21 '
            'November 2005) and 25 to 33 years for Grade B. Relaxation: 5 years for SC/ST, 3 years for '
            'OBC (NCL), 10 years for PwBD.'
        ),
        'description': (
            'The Small Industries Development Bank of India (SIDBI), the main financial institution for the '
            'MSME sector, is recruiting officers under Advertisement No. 8/Grade A and B/2026-27. There are '
            '68 posts in total: 63 for Assistant Manager Grade A and 5 for Manager Grade B.\n\n'
            'Grade A posts by stream: General 53, Hindi 2, Legal 3 and IT 5. Grade B (specialist) posts: '
            'Hindi 1, Legal 3 and IT 1. The IT posts look for skills in AI/ML automation, full-stack '
            'development, security, or infrastructure and networking. You can apply for only one post; if '
            'you submit more than one application, only the latest complete one is kept.\n\n'
            'Note the experience requirement. Unlike most bank PO exams, the General stream is not open to '
            'fresh graduates: you need at least two years of officer-level work experience after your '
            'qualification, counted up to 11 December 2026. Read the experience conditions in the '
            'notification carefully before you pay the fee.\n\n'
            'Selection has three phases. Phase I is a 60-mark objective screening test (reasoning, English, '
            'quantitative aptitude and general awareness, 15 questions each, 60 minutes in total). Phase II '
            'carries 200 marks: an English descriptive paper and a stream-specific paper. Phase I and II are '
            'held on the same day, and Phase II is evaluated only for candidates who clear the Phase I '
            'cut-off. Phase III is a 100-mark interview, which can include marks for achievements in '
            'extracurricular activities if you have documents to show for them.\n\n'
            'Pay: Grade A officers are in the Rs 62,500 to 1,26,100 scale, with gross monthly pay of about '
            'Rs 1.2 lakh to start. SIDBI puts the yearly cost to company at Rs 30 to 34 lakh for Grade A and '
            'Rs 40 to 43 lakh for Grade B, depending on the place of posting. New officers are on probation '
            'for two years, which SIDBI can extend to four.\n\n'
            'Important dates: registration and fee payment are open from 21 November to 11 December 2026. '
            'The online exam (Phase I and II) is tentatively on 27 December 2026, and interviews are expected '
            'in February 2027. Check the official notification on sidbi.in for the application fee and the '
            'full syllabus.\n\n'
            'Preparing in the short time available: with the exam about two weeks after the last date, '
            'focus on speed in the Phase I sections and practise writing short essays and letters for the '
            'descriptive paper. Our guide to negative marking explains when an educated guess is worth '
            'taking in objective tests.'
        ),
    },
    {
        'source': (
            'ASRB F. No. 2(2)/2025-Exam dated 11 Nov 2026 (official PDF on asrb.gov.in); date extension notice '
            'F. No. 2(2)/2025-Exam (Pt-II) dated 17 Dec 2026; fisheries qualification notice F. No. 7(3)/2026-Exam '
            'dated 18 Dec 2026'
        ),
        'slug': 'asrb-icar-technical-assistant-t3-t4-2026',
        'watch_words': '2(2)/2025-Exam\nTechnical Assistant (T-3)',
        'summary_hi': (
            'पद: कुल 1393 – तकनीकी सहायक (T-3) 1254 ICAR संस्थानों में और वरिष्ठ तकनीकी सहायक (T-4) 139 कृषि विज्ञान केंद्रों में\n'
            'योग्यता: चुने गए समूह के अनुसार स्नातक – कृषि समूह के लिए B.Sc कृषि/बागवानी आदि, पशु विज्ञान के लिए B.V.Sc, मत्स्य के लिए B.F.Sc, वर्कशॉप पदों के लिए B.E./B.Tech या डिप्लोमा, IT के लिए BCA/B.Sc CS आदि\n'
            'आयु (17 दिसंबर 2026 को): 21–30 वर्ष; SC/ST 5, OBC (NCL) 3, दिव्यांग 10 वर्ष की छूट\n'
            'वेतन: T-3 लेवल-5 (₹29,200–92,300), T-4 लेवल-6 (₹35,400–1,12,400)\n'
            'चयन: साक्षात्कार नहीं – 100 प्रश्नों की प्रारंभिक परीक्षा (केवल क्वालिफाइंग, 0.25 नेगेटिव मार्किंग), फिर 300 अंकों की मुख्य परीक्षा (गलत उत्तर पर 1 अंक कटेगा); मेरिट केवल मुख्य परीक्षा से\n'
            'ध्यान दें: केवल एक समूह में आवेदन; T-3 और T-4 दोनों चुनने पर वरीयता बाद में नहीं बदलेगी\n'
            'शुल्क: UR ₹300 (दोनों पद ₹600); EWS, OBC ₹150 (₹300); महिला, SC, ST, दिव्यांग, ट्रांसजेंडर व पूर्व सैनिक निःशुल्क\n'
            'मत्स्य (फील्ड/फार्म व लैब टेक्नीशियन) समूह: केरल हाईकोर्ट के आदेश पर B.Sc एक्वाकल्चर, B.Sc जूलॉजी, B.Sc इंडस्ट्रियल फिशरीज़ और B.Sc जूलॉजी (मॉडल 2 एक्वाकल्चर) वाले भी अस्थायी रूप से आवेदन कर सकते हैं; उम्मीदवारी केस के फैसले पर निर्भर\n'
            'अंतिम तिथि: बढ़कर 31 दिसंबर 2026, रात 11:59 बजे (asrb.gov.in)'
        ),
        'location': ('Chayan Bhavan, Pusa Campus', 'New Delhi', 'Delhi', '110012'),
        'qualification': 'graduate',
        'title': 'ICAR ASRB Technical Assistant T-3, T-4 Recruitment 2026 (1393 Posts, incl. Senior Technical Assistant)',
        'organization': 'asrb',
        'category': 'ssc-central',
        'vacancies': 1393,
        'application_start_date': datetime.date(2026, 11, 18),
        'application_end_date': datetime.date(2026, 12, 31),
        'exam_date': None,
        'max_age': 30,
        'min_age': 21,
        'salary_min': Decimal('29200'),
        'salary_max': Decimal('112400'),
        'application_fee': Decimal('300'),
        'application_link': 'https://www.asrb.gov.in',
        'meta_description': (
            'ICAR Technical Assistant 2026: 1393 T-3 and T-4 posts for agriculture, veterinary, fisheries, '
            'engineering, IT and library graduates. Apply by 31 Dec 2026.'
        ),
        'eligibility': (
            'A bachelor\'s degree in the subject that matches the functional group you apply for, completed '
            'by 17 December 2026. Agriculture group: B.Sc. Agriculture, Horticulture, Agricultural Engineering, '
            'Agro-forestry, Food Science, Biotechnology, Environmental Science, Home/Community Science or '
            'Natural Farming. Animal Science: B.V.Sc. & A.H. Fisheries: B.F.Sc. Workshop posts (Civil, '
            'Agricultural/Mechanical, Electrical, Electronics): B.E./B.Tech or a three-year diploma in that '
            'branch. Library: a bachelor\'s in Library (and Information) Science. IT: BCA, B.Sc. Computer '
            'Science/IT, or B.E./B.Tech in IT, CS or ECE.\n\n'
            'Fisheries field/farm and laboratory technician group: under a Kerala High Court order of 16 December '
            '2026 (WP(C) No. 43825/2026), candidates with B.Sc. Aquaculture, B.Sc. Zoology, B.Sc. Industrial '
            'Fisheries or B.Sc. Zoology (Model 2 Aquaculture) may also apply for now. Their candidature depends on '
            'the outcome of the case, and the fee is not refunded if it goes against them.\n\n'
            'Age on 17 December 2026: 21 to 30 years. Upper age relaxation: 5 years for SC/ST, 3 years for '
            'OBC (Non-Creamy Layer), 10 years for PwBD, and 3 years after deducting military service for '
            'ex-servicemen. In-service ICAR technical staff can apply up to 40 (UR).'
        ),
        'description': (
            'The Agricultural Scientists Recruitment Board (ASRB) is holding the Centralized Combined '
            'Examination 2026 to fill 1393 technical posts in the Indian Council of Agricultural Research: '
            '1254 Technical Assistant (T-3) posts in ICAR institutes and 139 Senior Technical Assistant (T-4) '
            'posts in Krishi Vigyan Kendras (KVKs). Most posts are for agriculture, veterinary and fisheries '
            'graduates, but there are also engineering, IT and library posts.\n\n'
            'Where the T-3 vacancies are: Agriculture 699 (476 field/farm technician and 223 laboratory '
            'technician), Information Technology 133, Animal Science 115, Fisheries 90, Library 59, Workshop '
            'Civil 51, Workshop Agricultural Engineering 42, Workshop Electrical 35, Workshop Electronics 25, '
            'and Home/Community Science 5. The T-4 posts in KVKs are Agriculture 73, IT 48, Animal Science 9, '
            'Fisheries 7 and Home/Community Science 2. ASRB says these numbers are tentative.\n\n'
            'Choose your group carefully. You can apply in only one functional group, even if your degree fits '
            'more than one. Within that group you can ask to be considered for T-3, T-4 or both, and if you pick '
            'both you must rank them. That order of preference cannot be changed later.\n\n'
            'How selection works: there is no interview. First comes a one-hour preliminary test of 100 '
            'questions (General Knowledge, General English, Quantitative Aptitude and General Agriculture, 25 '
            'each), with 0.25 marks deducted for each wrong answer. It only qualifies you: you need 30% (UR), '
            '25% (EWS/OBC) or 20% (SC/ST/PwBD), and about 15 candidates per vacancy in each group go through to '
            'the mains. The mains is a two-hour, 300-mark paper of 100 questions on your own subject, with one '
            'mark cut for each wrong answer. Your mains score alone decides the final merit list. Both papers '
            'are computer-based and in Hindi and English.\n\n'
            'Pay: T-3 is at Pay Level 5 (Rs 29,200 to 92,300) and T-4 at Pay Level 6 (Rs 35,400 to 1,12,400), '
            'plus central government allowances.\n\n'
            'Fee: Rs 300 for one post (T-3 or T-4) or Rs 600 for both if you are UR; Rs 150 or Rs 300 for EWS '
            'and OBC. Women, SC, ST, PwBD, transgender and ex-servicemen candidates pay nothing. The fee is paid '
            'through Bharatkosh, and a payment without a submitted form is neither counted nor refunded.\n\n'
            'Important dates: online applications opened on 18 November 2026. The original last date of 17 '
            'December was extended by ASRB\'s notice of 17 December 2026: you can now register and apply until 31 '
            'December 2026 (11:59 pm). The original notification set a correction window of 18 to 20 December; '
            'the extension notice does not give new correction dates or change the 17 December cut-off date for '
            'age and qualification, so check asrb.gov.in for any later notice. The '
            'preliminary exam is expected in February 2027, and the mains date will be announced later.\n\n'
            'Tips: ASRB checks documents only after the final result, so a wrong category or a certificate in '
            'the wrong format can cost you the job at the last step. Get your caste, EWS or OBC (Non-Creamy '
            'Layer) certificate in the central government format before you apply; our guides on these '
            'certificates list the usual mistakes. Since the mains carries a full one-mark penalty on a '
            'three-mark question, read our negative marking guide before deciding how much to guess.'
        ),
    },
    {
        'source': 'DSSSB Advertisement No. 06/2026 dated 06 Nov 2026 (official PDF on dsssb.delhi.gov.in)',
        'slug': 'dsssb-mts-junior-engineer-electrical-2026',
        'location': ('FC-18, Institutional Area, Karkardooma', 'Delhi', 'Delhi', '110092'),
        'qualification': '10th',
        'title': 'DSSSB MTS and Junior Engineer Electrical Recruitment 2026 (1260 Posts, Advt. 06/2026)',
        'organization': 'dsssb',
        'category': 'state-psc',
        'state': 'Delhi',
        'vacancies': 1260,
        'application_start_date': datetime.date(2026, 11, 12),
        'application_end_date': datetime.date(2026, 12, 11),
        'exam_date': None,
        'max_age': 27,
        'min_age': 18,
        'salary_min': Decimal('18000'),
        'salary_max': Decimal('151100'),
        'application_fee': Decimal('100'),
        'application_link': 'https://dsssbonline.nic.in',
        'meta_description': (
            'DSSSB 2026: 1075 MTS posts for 10th pass and 185 Junior Engineer (Electrical) posts in Delhi. '
            'Age 18-27, fee Rs 100, last date 11 Dec 2026.'
        ),
        'eligibility': (
            'Multi-Tasking Staff (all departments): 10th (Matriculation) pass from a recognised board; for the '
            'DUSIB MTS post an ITI pass also qualifies. Age 18 to 27 years.\n\n'
            'Junior Engineer (Electrical): Delhi Transco and DUSIB accept a degree or a diploma in Electrical '
            'Engineering with no experience. NDMC and MCD need a degree, or a diploma plus 2 years of '
            'professional experience. Delhi Agricultural Marketing Board needs a diploma plus 2 years of '
            'electrical installation or maintenance work. Age 18 to 27 years, except NDMC (18 to 32).\n\n'
            'Eligibility and age are judged on 11 December 2026. Upper age relaxation: 5 years for SC/ST, '
            '3 years for OBC, 10 years for PwBD (15 for PwBD SC/ST, 13 for PwBD OBC), plus further relaxation '
            'for ex-servicemen, departmental candidates and, for Group C posts, widowed or divorced women (up '
            'to 35). OBC relaxation and reservation apply only to holders of an OBC (Delhi) certificate.'
        ),
        'description': (
            'The Delhi Subordinate Services Selection Board (DSSSB) has announced 1260 posts under Advertisement '
            'No. 06/2026: 1075 Multi-Tasking Staff posts open to 10th-pass candidates, and 185 Junior Engineer '
            '(Electrical) posts for electrical diploma and degree holders. The jobs are in departments and local '
            'bodies of the Government of NCT of Delhi.\n\n'
            'MTS vacancies (post code 810/26): Directorate of Education 757 MTS (General Duty) and 239 MTS Aaya '
            '(women only), Department of Trade and Taxes 26, DUSIB 20, Weights and Measures 19, Land and '
            'Building 7, Directorate of Higher Education 3, Principal Accounts Office 2 and the Chief Electoral '
            'Officer 2. MTS posts are Group C at Pay Level 1 (Rs 18,000 to 56,900).\n\n'
            'Junior Engineer vacancies (post code 809/26): Delhi Transco 75, NDMC 67, MCD 26, DUSIB 14 and the '
            'Delhi Agricultural Marketing Board 3. These are Group B posts at Pay Level 6 (Rs 35,400 to '
            '1,12,400), except Delhi Transco, which is at Pay Level 8. Delhi Transco also accepts fresh diploma '
            'holders, so it is the best fit for most new electrical diploma graduates. Note that the '
            'qualification rules differ by department (see Eligibility).\n\n'
            'Exam pattern: MTS candidates take a single two-hour computer-based test of 200 one-mark questions, '
            '40 each on General Awareness, Reasoning, Arithmetic, Hindi and English. JE candidates take two '
            'tiers. Tier I (two hours) has 100 general questions and 100 electrical engineering questions; it '
            'only shortlists you for Tier II. Tier II (two and a half hours) has 100 one-mark and 50 two-mark '
            'questions on electrical engineering, and its marks decide the merit list. Wrong answers cost 0.25 '
            'marks on one-mark questions and 0.50 on two-mark questions. The minimum qualifying marks are 40% '
            'for General/EWS, 35% for OBC (Delhi) and 30% for SC/ST/PwBD.\n\n'
            'Fee: Rs 100, paid online through SBI e-pay. Women and SC, ST, PwBD and ex-servicemen candidates '
            'do not pay.\n\n'
            'Important dates: apply only online at dsssbonline.nic.in from 12 November 2026 (noon) to 11 '
            'December 2026 (11:59 pm). DSSSB will announce exam dates on its website later.\n\n'
            'Tips: if you are OBC from outside Delhi, you must apply as Unreserved, because DSSSB gives OBC '
            'benefits only for an OBC (Delhi) certificate issued on or before 11 December 2026. You cannot '
            'change any detail, including category, after you submit the form, so check it twice. The MTS test '
            'gives Hindi and English 40 marks each, as much as General Awareness or Arithmetic, so practise '
            'both languages instead of treating them as easy marks.'
        ),
    },
    {
        'source': (
            'RRC Central Railway Notification No. RRC/CR/AA/2026 dated 03 Nov 2026 (official PDF on '
            'rrccr.com)'
        ),
        'slug': 'rrc-central-railway-act-apprentice-2026',
        'location': ("Wadi Bunder, P. D'Mello Road", 'Mumbai', 'Maharashtra', '400010'),
        'qualification': '10th',
        'title': 'Central Railway Act Apprentice Recruitment 2026 (2861 Slots, 10th + ITI, No Exam)',
        'organization': 'rrc-central-railway',
        'category': 'railway',
        'vacancies': 2861,
        'application_start_date': datetime.date(2026, 11, 3),
        'application_end_date': datetime.date(2026, 12, 2),
        'exam_date': None,
        'max_age': 24,
        'min_age': 15,
        'salary_min': Decimal('9600'),
        'salary_max': Decimal('9600'),
        'application_fee': Decimal('100'),
        'application_link': 'https://www.rrccr.com',
        'meta_description': (
            'Central Railway Apprentice 2026: 2861 slots for 10th pass with ITI, merit-based with no exam, '
            'Rs 9,600 stipend. Apply at rrccr.com by 2 Dec 2026, 5 pm.'
        ),
        'eligibility': (
            'Class 10 (or equivalent) passed with at least 50% aggregate marks, plus an ITI certificate (NCVT, or '
            'a provisional NCVT/SCVT certificate) in the trade you apply for. Engineering graduates and diploma '
            'holders cannot apply under this notification.\n\n'
            'Age on 3 November 2026: at least 15 and below 24 (UR candidates born between 3 November 2002 and '
            '3 November 2011). Upper age relaxation: 5 years for SC/ST, 3 years for OBC, 10 years for PwBD, and '
            'extra relaxation for ex-servicemen based on their service.'
        ),
        'description': (
            'Railway Recruitment Cell, Central Railway (Mumbai) is taking online applications for 2861 Act '
            'Apprentice training slots under the Apprentices Act 1961 (Notification No. RRC/CR/AA/2026). The '
            'training is at Central Railway workshops, loco sheds, carriage and wagon depots and other units in '
            'five clusters: Mumbai, Bhusawal, Pune, Nagpur and Solapur.\n\n'
            'There is no written test or interview. RRC makes a merit list from the simple average of your '
            'Class 10 percentage and your ITI percentage in the trade you apply for. The merit list is made '
            'separately for each cluster, unit, trade and category. If two candidates have the same marks, the '
            'older one ranks higher, and if the dates of birth also match, the one who passed Class 10 earlier.\n\n'
            'Trades include Fitter, Electrician, Welder, Turner, Machinist, several Mechanic trades, Painter, '
            'Carpenter, Mason, Crane Driver, Motor Mechanic and Stenographer (English or Hindi shorthand). The trade-wise slot tables in the notification show how many seats each unit has '
            'for your trade and category.\n\n'
            'Choose your cluster carefully. You may pick only one cluster, and within it you list the units you '
            'prefer. If you choose a cluster or unit with no slots for your ITI trade, your application is of '
            'no use, and you cannot edit it after final submission. Submitting more than one application gets '
            'all of them rejected.\n\n'
            'Training and stipend: one year of training for every trade, with a stipend of Rs 9,600 a month for '
            'National or State Trade Certificate holders. No hostel is provided. Completing the apprenticeship '
            'does not give you a right to a railway job.\n\n'
            'Fee: Rs 100 (non-refundable), paid online. SC, ST, PwBD and women candidates pay nothing.\n\n'
            'Important dates: apply only online at rrccr.com from 3 November 2026 (11 am) to 2 December 2026 '
            '(5 pm). Note the 5 pm deadline: the portal does not stay open until midnight on the last day.\n\n'
            'Tip for students with grades: if your board gave letter grades instead of marks, RRC asks you to '
            'enter the midpoint of the grade range (for example, 84.5 for an A grade covering 80 to 89). If '
            'there are only subject grades, average the midpoints of all subjects. Work this out before you fill '
            'in the form, because a mismatch between the figure you enter and RRC\'s own calculation leads to '
            'rejection.'
        ),
    },
    {
        'source': (
            'RRC Northern Railway Notification No. RRC/NR/03/2026/Act Apprentice dated 06 Nov 2026 (official '
            'PDF on rrcnr.org)'
        ),
        'slug': 'rrc-northern-railway-act-apprentice-2026',
        'location': ('Lajpat Nagar', 'New Delhi', 'Delhi', '110024'),
        'qualification': '10th',
        'title': 'Northern Railway Act Apprentice Recruitment 2026 (4651 Slots, 10th + ITI, Merit Based)',
        'organization': 'rrc-northern-railway',
        'category': 'railway',
        'vacancies': 4651,
        'application_start_date': datetime.date(2026, 11, 11),
        'application_end_date': datetime.date(2026, 12, 11),
        'exam_date': None,
        'max_age': 24,
        'min_age': 15,
        'salary_min': None,
        'salary_max': None,
        'application_fee': Decimal('100'),
        'application_link': 'https://www.rrcnr.org',
        'meta_description': (
            'Northern Railway Apprentice 2026: 4651 slots in Lucknow, Delhi, Ambala, Firozpur, Moradabad and '
            'Jammu for 10th + ITI. No exam. Apply by 11 Dec 2026.'
        ),
        'eligibility': (
            'Class 10 (or equivalent) passed with at least 50% aggregate marks, and an ITI pass in the relevant '
            'trade (NCVT or SCVT). Both results must already be out on 6 November 2026, the date of the '
            'notification; candidates whose Class 10 or ITI result was still awaited then cannot apply.\n\n'
            'Age on 11 December 2026: at least 15 and below 24. Upper age relaxation: 5 years for SC/ST, '
            '3 years for OBC, 10 years for PwBD, and up to 10 more years for ex-servicemen depending on their '
            'service.'
        ),
        'description': (
            'Railway Recruitment Cell, Northern Railway (New Delhi) has notified 4651 Act Apprentice training '
            'slots under the Apprentices Act 1961 (Notification No. RRC/NR/03/2026/Act Apprentice, dated 6 '
            'November 2026). It is open to ITI holders in a wide range of trades, with slots across north India.\n\n'
            'Slots by cluster: Lucknow 1525, Delhi 1312, Ambala 979, Firozpur 740, Moradabad 63 and Jammu 32. '
            'The units include workshops and sheds such as Charbagh and Alambagh in Lucknow, Tughlakabad diesel '
            'shed and Tilak Bridge in Delhi, and the Jagadhri workshop. The trade-wise and category-wise slot '
            'tables are in Annexure A of the notification.\n\n'
            'Selection is purely on marks: there is no written test or viva. RRC averages your Class 10 '
            'percentage and your ITI percentage with equal weight and prepares a separate merit list for each '
            'cluster, trade and category. Ties go to the older candidate, and then to the one who passed Class '
            '10 earlier. The merit list is expected in February 2027.\n\n'
            'Pick the right cluster and unit. Choose only where slots are notified for your ITI trade; an '
            'application for a cluster or unit with no slots in your trade is rejected and the fee is not '
            'refunded. You cannot change anything after final submission, and if you submit more than one '
            'application, all of them are rejected.\n\n'
            'Training: the stipend and training period follow the current apprenticeship rules. Before training '
            'starts, selected candidates sign a contract of apprenticeship (a guardian signs for a minor). '
            'Completing the training does not guarantee a railway job.\n\n'
            'Fee: Rs 100, paid online only. SC, ST, PwBD and women candidates pay nothing.\n\n'
            'Important dates: apply online at rrcnr.org from 11 November to 11 December 2026 (11:59 pm). RRC '
            'advises applying well before the last day, when the site gets slow.\n\n'
            'If your Class 10 board gave grades: RRC takes the midpoint of each subject\'s grade range, treats '
            'each subject as out of 100 and averages them. Convert your CGPA or grades to marks this way before '
            'you fill in the form, and add all subjects, not just a group of them. Applying to Central Railway '
            'too? Its apprentice notice (2861 slots) closes earlier, on 2 December, at 5 pm.'
        ),
    },
    {
        'source': 'UKSSSC Advt. No. 84/UKSSSC/2026 dated 17 Nov 2026 (official PDF on sssc.uk.gov.in, in Hindi)',
        'slug': 'uksssc-uniformed-constable-1694-posts-2026',
        'summary_hi': (
            'पद: वर्दीधारी आरक्षी कुल 1684 पद – नागरिक पुलिस (पुरुष) 464, पीएसी/आईआरबी 284, महिला आरक्षी '
            '238, फायरमैन 201, वन आरक्षी 171, बंदी रक्षक 117, स्पेशल टाइगर गार्ड 75, सचिवालय रक्षक 44 (16 दिसम्बर के शुद्धि-पत्र से 54 से घटकर), '
            'आबकारी सिपाही 45, महिला बंदी रक्षक 27, परिवहन आरक्षी 18 (विज्ञापन संख्या 84/2026)\n'
            'योग्यता: इण्टरमीडिएट (12वीं) उत्तीर्ण\n'
            'आयु (01 जुलाई 2026 को): पुलिस, पीएसी/आईआरबी व फायरमैन 18–25; वन आरक्षी व स्पेशल टाइगर गार्ड '
            '18–28 (4 दिसम्बर का संशोधन); बंदी रक्षक 21–35; सचिवालय रक्षक व परिवहन आरक्षी 18–30; आबकारी '
            'सिपाही 18–35\n'
            'ऊँचाई: पुरुष – सामान्य/SC/OBC 165 सेमी, पर्वतीय क्षेत्र 160 सेमी, ST 157.5 सेमी; महिला – '
            'सामान्य/SC/OBC 152 सेमी, ST व पर्वतीय क्षेत्र 147 सेमी\n'
            'वेतन: लेवल-3 (₹21,700–69,100)\n'
            'चयन: शारीरिक मानक व शारीरिक दक्षता परीक्षा, फिर 100 अंकों की ऑफलाइन (OMR) लिखित परीक्षा '
            '(संभावित 4 अप्रैल 2027)\n'
            'शुल्क: अनारक्षित व उत्तराखण्ड OBC ₹300; उत्तराखण्ड SC, ST, EWS व दिव्यांग ₹150; अनाथ निःशुल्क\n'
            'अंतिम तिथि: 25 दिसम्बर 2026; वन आरक्षी व स्पेशल टाइगर गार्ड के लिए 8 से 30 दिसम्बर 2026\n'
            'आवेदन: केवल sssc.uk.gov.in पर ऑनलाइन'
        ),
        'update_date': datetime.date(2026, 12, 16),
        'update_note': (
            'Corrigendum of 16 December 2026 (UKSSSC letter 3011): Secretariat Guard (post code 661/451/84/2026) '
            'vacancies cut from 54 to 44 on the Secretariat Administration department\'s letter of 14 December, '
            'so the advertisement now has 1684 posts. New Secretariat Guard split: UR 21, SC 10, OBC 6, EWS 6, ST 1. '
            'Earlier, on 4 December: upper age limit raised for Forest Constable (171 posts) and Special Tiger Guard (75 posts): from 25 '
            'to 28 years on 1 July 2026, so candidates born between 2 July 1998 and 1 July 2008 can now apply. '
            'For these two posts, apply online from 8 to 30 December 2026; corrections from 31 December 2026 to '
            '2 January 2027. All other terms of Advertisement 84 are unchanged.'
        ),
        'location': ('Thano Road, near Maharana Pratap Sports College, Raipur', 'Dehradun', 'Uttarakhand', '248008'),
        'qualification': '12th',
        'title': 'UKSSSC Uniformed Constable Recruitment 2026 (1684 Posts: Police, PAC, Fireman, Forest, Jail and More)',
        'organization': 'uksssc',
        'category': 'police',
        'state': 'Uttarakhand',
        'vacancies': 1684,
        'application_start_date': datetime.date(2026, 11, 25),
        'application_end_date': datetime.date(2026, 12, 25),
        'exam_date': datetime.date(2027, 4, 4),
        'max_age': 35,
        'min_age': 18,
        'salary_min': Decimal('21700'),
        'salary_max': Decimal('69100'),
        'application_fee': Decimal('300'),
        'application_link': 'https://sssc.uk.gov.in',
        'meta_description': (
            'UKSSSC Constable 2026: 1684 posts in Uttarakhand Police, PAC, Fire, Forest, Jail and more. 12th pass, '
            'Rs 21,700-69,100. Apply 25 Nov to 25 Dec 2026.'
        ),
        'eligibility': (
            'Education: Intermediate (Class 12) from the Uttarakhand board (Ramnagar) or an equivalent. Preference '
            'is given to candidates with at least two years in the Territorial Army or an NCC B or C certificate.\n\n'
            'Uttarakhand link: as for other Group C posts outside UKPSC, you need one of these: an Uttarakhand '
            'domicile or permanent residence certificate, registration with an employment exchange in Uttarakhand '
            'by 25 December 2026, or Class 10 and Class 12 passed from schools in Uttarakhand.\n\n'
            'Age on 1 July 2026 depends on the post: Civil Police (men and women), PAC/IRB and Fireman 18 to 25; '
            'Forest Constable and Special Tiger Guard 18 to 28 (raised from 25 by the amendment of 4 December 2026, '
            'so born between 2 July 1998 and 1 July 2008); Jail Warder (men and women) 21 to 35; Secretariat Guard '
            'and Transport Constable 18 to 30; Excise Constable 18 to 35. Reserved categories of Uttarakhand get '
            'age relaxation as per state rules.\n\n'
            'Height (men): 165 cm for General, SC and OBC, 160 cm for hill-area candidates, 157.5 cm for ST. '
            'Height (women): 152 cm for General, SC and OBC, 147 cm for ST and hill-area candidates. Chest for '
            'men: 78.8 cm unexpanded and 83.8 cm expanded (76.5 and 81.5 for ST and hill-area candidates).'
        ),
        'description': (
            'The Uttarakhand Subordinate Service Selection Commission (UKSSSC) has advertised 1694 uniformed '
            'constable (Group C) posts in several state departments under Advertisement No. 84/UKSSSC/2026, '
            'dated 17 November 2026; a corrigendum of 16 December 2026 cut Secretariat Guard posts from 54 to 44, '
            'so the total is now 1684. All the posts are in pay level 3 (Rs 21,700 to 69,100).\n\n'
            'Posts: Uttarakhand Police Constable, civil police (men) 464; Constable PAC/IRB (men) 284; Police '
            'Constable (women) 238; Fireman (men and women) 201; Forest Constable 171; Jail Warder 117; Special '
            'Tiger Guards 75; Secretariat Guard 44 (was 54); Excise Constable 45; Women Jail Warder 27; and Transport '
            'Constable 18.\n\n'
            'Selection has two stages. First, a physical standards test and a physical efficiency test under the '
            'Uttarakhand uniformed constable recruitment rules (2025, as amended in 2026). The efficiency test is '
            'scored, and you must reach the minimum marks in every event; for the Excise Constable post, for '
            'example, the events include a run (5 km for men, 2 km for women), long jump, cricket ball throw, '
            'chin-ups for men and a shuttle race for women. Candidates who pass then sit a 100-mark, two-hour '
            'objective written test on an OMR sheet, offline. A quarter mark is deducted for each wrong answer, '
            'and you need at least 45% (UR, EWS, OBC) or 35% (SC, ST) to qualify. The written exam is '
            'provisionally fixed for 4 April 2027.\n\n'
            'Fee: Rs 300 for Unreserved and Uttarakhand OBC candidates; Rs 150 for Uttarakhand SC, ST and EWS '
            'candidates and for disabled candidates of Uttarakhand; no fee for orphans.\n\n'
            'Important dates: apply online at sssc.uk.gov.in from 25 November to 25 December 2026. A correction '
            'window runs from 28 to 30 December 2026. Admit cards will be on the website only, not sent by post.\n\n'
            'Update, 4 December 2026: following a Uttarakhand government letter of 3 December, UKSSSC has raised '
            'the upper age limit for the 171 Forest Constable (Van Arakshi) and 75 Special Tiger Guard posts from '
            '25 to 28 years on 1 July 2026. For these posts the amendment gives an online application window from '
            '8 to 30 December 2026, with corrections from 31 December 2026 to 2 January 2027. All other terms of '
            'Advertisement 84 are unchanged.\n\n'
            'Before you apply: upload your high school certificate and both sides of your Aadhaar card, along with '
            'any reservation and hill-area certificates you are claiming; these are compulsory. Candidates for the '
            'Civil Police, PAC/IRB and Fireman posts sign a bond to serve at least five years after training, or '
            'repay the training cost and stipend. Check the age band for the exact post you want, because it '
            'ranges from 18-25 to 21-35 across this advertisement.'
        ),
    },
    {
        'source': (
            'Exim Bank Advt. No. HRM/MT/M/2026-27/05 and addendum dated 20 Nov 2026 (official PDFs on '
            'eximbankindia.in/careers)'
        ),
        'slug': 'exim-bank-management-trainee-manager-2026',
        'location': ('Centre One Building, World Trade Centre Complex, Cuffe Parade', 'Mumbai', 'Maharashtra', '400005'),
        'qualification': 'pg',
        'title': 'Exim Bank Management Trainee and Manager Recruitment 2026 (120 Posts)',
        'organization': 'exim-bank',
        'category': 'bank',
        'vacancies': 120,
        'application_start_date': datetime.date(2026, 11, 27),
        'application_end_date': datetime.date(2026, 12, 11),
        'exam_date': None,
        'max_age': 30,
        'min_age': 21,
        'salary_min': Decimal('48480'),
        'salary_max': Decimal('93960'),
        'application_fee': Decimal('600'),
        'application_link': 'https://www.eximbankindia.in/careers',
        'meta_description': (
            'Exim Bank 2026: 90 Management Trainee and 30 Manager posts. Rs 65,000 stipend, about Rs 25 lakh CTC '
            'after training. Apply 27 Nov to 11 Dec 2026.'
        ),
        'eligibility': (
            'Management Trainee: generally at least 60% in a three-year full-time graduation, plus a two-year '
            'full-time MBA/PGDBA/PGDBM/MMS (60%) in the specialisation the stream asks for, or CA (ICAI '
            'membership needed) or CMA for the banking operations streams. Some streams have their own rules: '
            'Legal needs an LLB with 60%; Digital Technology and Cyber Security need a B.E./B.Tech (or MCA) in '
            'CS, IT or ECE with 60%; Compliance needs ACS. Degrees through distance, part-time or online '
            'learning are not accepted. Final-year students can apply if they will finish by May 2027 and can '
            'show the qualification before joining (by 30 June 2027 at the latest).\n\n'
            'Manager (MM-II): the same kind of degree plus at least four years of relevant post-qualification '
            'experience in a bank, financial institution or a reputed organisation.\n\n'
            'Age on 1 November 2026: Management Trainee 21 to 28; Manager 24 to 30. Upper age limit goes up by '
            '5 years for SC/ST, 3 years for OBC (Non-Creamy Layer) and 10 years for PwBD (more for PwBD in '
            'reserved categories).'
        ),
        'description': (
            'Export-Import Bank of India (Exim Bank), the government-owned bank that finances India\'s '
            'international trade, is recruiting 120 officers under Advertisement No. HRM/MT/M/2026-27/05: '
            '90 Management Trainees and 30 Managers in Grade MM-II. By category, the trainee posts are UR 40, '
            'OBC 25, ST 9, EWS 9 and SC 7; the manager posts are UR 15, OBC 7, SC 3, EWS 3 and ST 2.\n\n'
            'Management Trainee streams: after an addendum on 20 November, there is now one combined stream of '
            '60 posts for Banking Operations (credit and loans, treasury and accounts, internal audit and risk '
            'management), which also accepts CMA. The other trainee streams are Legal 10, Digital Technology 9, '
            'Cyber Security 2, Compliance 2, Human Resources 2, Administration 2, International Relations 1, ESG '
            '1 and Corporate Communications 1. Manager posts cover areas such as credit appraisal, loan '
            'operations and documentary credit, internal audit, MSME lending and corporate communications or '
            'CSR, each needing four years of experience. You can apply for only one post; if you submit more, '
            'only your latest complete application is kept and the other fees are lost.\n\n'
            'Selection: a written test and then a personal interview. The written test is unusual for a bank '
            'exam: it is fully subjective, two and a half hours long and worth 100 marks. Part I (40 marks) is a '
            'compulsory question or case study on your chosen specialisation, and Part II (60 marks) asks you to '
            'answer 6 of 8 questions on the same specialisation. The exam is expected in December 2026 at '
            'Chennai, Guwahati, Kolkata, Mumbai or New Delhi, with interviews in Mumbai or New Delhi.\n\n'
            'Pay: trainees get a stipend of Rs 65,000 a month for one year and then become Deputy Managers '
            '(JM-I, basic pay Rs 48,480 to 85,920), which the bank puts at about Rs 25 lakh a year in CTC. '
            'Managers (MM-II, Rs 64,820 to 93,960) start at about Rs 30 lakh a year. Officers can be posted '
            'anywhere in India, and abroad with their consent.\n\n'
            'Service bond: trainees sign a Rs 3 lakh bond to serve one year as a trainee and at least five years '
            'as a Deputy Manager; managers sign a Rs 3 lakh bond for at least three years.\n\n'
            'Fee: Rs 600 for General and OBC candidates. SC, ST, PwBD, EWS and women candidates pay only Rs 100 '
            'as intimation charges.\n\n'
            'Important dates: the online application link opens on 27 November 2026 and closes on 11 December '
            '2026, which is also the last day to pay the fee. Registration counts only once the fee is paid.\n\n'
            'Preparing: with the exam likely within weeks of the last date, practise writing structured answers '
            'and short case analyses in your specialisation under time pressure; there is no objective section '
            'to make up marks. OBC candidates need a Non-Creamy Layer certificate issued within one year before '
            'the last date, with the caste name matching the central list exactly.'
        ),
    },
    {
        'source': 'NLCIL Advt. No. 11/2026 (official PDF on web.nlcindia.in/rec112026)',
        'slug': 'nlc-india-executive-recruitment-advt-11-2026',
        'summary_hi': (
            'पद: कुल 145 अनुभवी एग्ज़ीक्यूटिव पद, E-1 से E-7 ग्रेड; सबसे अधिक एग्ज़ीक्यूटिव इंजीनियर (E-4) – अकेले मैकेनिकल (माइंस) में 40 पद (विज्ञापन 11/2026)\n'
            'योग्यता: यह फ्रेशर्स के लिए नहीं है; अधिकांश E-4 पदों के लिए संबंधित शाखा में इंजीनियरिंग डिग्री और कम से कम 5 वर्ष का अनुभव; HR, लीगल व सुरक्षा पदों के अलग नियम\n'
            'आयु (1 नवंबर 2026 को, छूट सहित): E-4 के लिए 36 (UR/EWS), 39 (OBC), 41 (SC/ST); अन्य ग्रेड के लिए अधिसूचना देखें\n'
            'वेतन: E-2 ₹50,000 से E-7 ₹2,60,000 तक मूल वेतन; E-4 के लिए लगभग ₹20.3 लाख वार्षिक CTC\n'
            'चयन: अधिकांश पदों पर केवल साक्षात्कार; अधिक आवेदन होने पर पहले कंप्यूटर आधारित स्क्रीनिंग टेस्ट हो सकता है\n'
            'शुल्क: UR, EWS, OBC ₹854; SC, ST, दिव्यांग व पूर्व सैनिक ₹354\n'
            'अंतिम तिथि: 19 दिसंबर 2026, शाम 5 बजे (nlcindia.in)'
        ),
        'location': ('Corporate Office, Block-1', 'Neyveli', 'Tamil Nadu', '607801'),
        'qualification': 'graduate',
        'title': 'NLC India Executive Recruitment 2026 (145 Experienced Posts, E1 to E7 Grades, Advt. 11/2026)',
        'organization': 'nlc-india',
        'category': 'engineering',
        'vacancies': 145,
        'application_start_date': datetime.date(2026, 11, 20),
        'application_end_date': datetime.date(2026, 12, 19),
        'exam_date': None,
        'max_age': 36,
        'min_age': None,
        'salary_min': Decimal('50000'),
        'salary_max': Decimal('260000'),
        'application_fee': Decimal('854'),
        'application_link': 'https://www.nlcindia.in',
        'meta_description': (
            'NLC India Advt 11/2026: 145 executive posts for experienced engineers, HR, legal and security '
            'professionals. CTC up to Rs 29 lakh. Apply by 19 Dec 2026.'
        ),
        'eligibility': (
            'These are posts for experienced professionals, not freshers. Most are Executive Engineer (E-4) posts '
            'that need a full-time or part-time bachelor\'s degree in the relevant engineering branch and at least '
            'five years of post-qualification experience in the stated area (for example opencast or underground '
            'mines, heavy earth-moving machinery, or coal or lignite thermal power stations of 200 MW and above). '
            'Deputy General Manager (E-7) posts need 19 years of experience. HR, legal, security and other posts '
            'have their own qualification and experience rules in the notification.\n\n'
            'Upper age limit on 1 November 2026, including relaxation: E-7 52 (UR/EWS), 55 (OBC), 57 (SC/ST); '
            'E-6 47/50/52; E-4 36/39/41; E-3 32/35/37; E-2 and E-1 30/33/35. PwBD candidates get 10 more years '
            '(13 for OBC, 15 for SC/ST), with a ceiling of 58. Candidates from PSUs, government or public sector '
            'banks usually need at least two years in the next lower pay scale (one year for E-3 posts).'
        ),
        'description': (
            'NLC India Limited, the Navratna company behind the lignite mines and power stations at Neyveli, has '
            'advertised 145 executive posts under Advertisement No. 11/2026 for its units in Tamil Nadu, '
            'Rajasthan, Odisha and Jharkhand, its solar and wind sites, and its joint ventures at Tuticorin and '
            'Ghatampur. This is a lateral recruitment for experienced people, separate from NLC\'s Graduate '
            'Executive Trainee notice for GATE 2025 candidates.\n\n'
            'Posts range from E-1 to E-7 grade. The largest group is Executive Engineer (E-4): Mechanical (Mines) '
            'alone has 40 posts, and there are E-4 posts in mechanical thermal and projects, electrical, civil, '
            'mining (12), chemical and safety. There are also Deputy General Manager (E-7) posts in mechanical, '
            'electrical and civil, Manager (Scientific) posts at E-2, Deputy Manager posts in HR (7) and Legal '
            '(3) at E-3, and security posts at E-6 (Manager) and E-1 (Assistant Manager, for former armed forces '
            'officers).\n\n'
            'Pay and CTC (approximate, per year): E-7 Rs 1,00,000 to 2,60,000 basic (about Rs 29 lakh CTC); E-6 '
            'Rs 90,000 to 2,40,000 (about Rs 26 lakh); E-4 Rs 70,000 to 2,00,000 (about Rs 20.3 lakh); E-3 Rs '
            '60,000 to 1,80,000 (about Rs 17.4 lakh); E-2 Rs 50,000 to 1,60,000 (about Rs 14.5 lakh). Performance '
            'related pay, medical cover and township housing (subject to availability) are extra. New joiners '
            'are on probation for one year and can be posted to any NLC unit, subsidiary or joint venture.\n\n'
            'Selection: for most posts it is a personal interview only. If a post gets more than six applicants '
            'per vacancy, NLC may hold a computer-based screening test first and call candidates in a 1:6 ratio. '
            'You need at least 50% in the interview (40% for SC, ST, OBC and PwBD candidates on reserved posts). '
            'Legal posts have an 80-mark written test (50% to qualify) and a 20-mark interview.\n\n'
            'Fee: Rs 854 for UR, EWS and OBC (NCL) candidates (Rs 500 application fee plus Rs 354 processing '
            'fee). SC, ST, PwBD and ex-servicemen candidates pay only the Rs 354 processing fee.\n\n'
            'Important dates: register online from 20 November 2026 (10 am) to 19 December 2026 (5 pm). '
            'Category status, experience and age are all counted as on 1 November 2026.\n\n'
            'Before you apply: upload proof of every year of experience you claim in the exact area the post '
            'asks for, because NLC shortlists on the documents you upload. OBC (NCL) and EWS certificates must '
            'be issued on or after 1 April 2026, and if you work in a PSU or government body you will need a '
            'No Objection Certificate at the interview. Interviewed candidates get their travel fare reimbursed.'
        ),
    },
    {
        'source': (
            'RRB CEN No. 09/2026 (Isolated Categories) detailed notice, FAQs and corrigendum '
            '(rrb.indianrailways.gov.in; downloaded by the site owner)'
        ),
        'slug': 'rrb-isolated-categories-cen-09-2026',
        'qualification': 'graduate',
        'title': 'RRB Ministerial and Isolated Categories Recruitment 2026 (CEN 09/2026, 191 Posts)',
        'organization': 'rrb',
        'category': 'railway',
        'vacancies': 191,
        'application_start_date': datetime.date(2026, 11, 5),
        'application_end_date': datetime.date(2026, 12, 4),
        'exam_date': None,
        'max_age': 40,
        'min_age': 18,
        'salary_min': Decimal('19900'),
        'salary_max': Decimal('44900'),
        'application_fee': Decimal('500'),
        'application_link': 'https://www.rrbapply.gov.in',
        'meta_description': (
            'RRB CEN 09/2026: 191 railway posts incl. 79 Junior Translator (Hindi), Lab Assistant, Public '
            'Prosecutor. Single CBT. Apply by 4 Dec 2026.'
        ),
        'eligibility': (
            'Each post has its own qualification. Chief Law Assistant: law degree with 3 years of practice at '
            'the bar. Public Prosecutor: law degree with 5 years as an advocate. Senior Publicity Inspector: '
            'degree plus a diploma in public relations, advertising, journalism or mass communication. Junior '
            'Translator/Hindi: master\'s degree in Hindi or English (with the other language at degree level), '
            'or in another subject with Hindi and English at degree level, plus a translation diploma or two '
            'years of translation experience. Staff and Welfare Inspector: graduation plus a diploma in labour '
            'or social welfare, labour laws, an LLB with labour law papers, or an MBA/PG diploma in personnel '
            'management or HR. Scientific Assistant (Training): master\'s in Psychology with 50%. Lab Assistant '
            'Grade III: Class 12 with Physics and Chemistry.\n\n'
            'Age on 1 January 2027: from 18, with the upper limit set per post - 40 for Chief Law Assistant, '
            '35 for Scientific Assistant, 33 for Junior Translator, Publicity and Welfare Inspector, 32 for '
            'Public Prosecutor and 30 for Lab Assistant. Usual relaxations apply for reserved categories, '
            'PwBD and ex-servicemen.'
        ),
        'description': (
            'The Railway Recruitment Boards have notified 191 posts in the "Isolated Categories" under '
            'Centralised Employment Notification (CEN) No. 09/2026. These are specialist posts that railways '
            'recruit only now and then, so this notice matters for law, Hindi, HR, psychology and science '
            'candidates who rarely see railway openings in their field.\n\n'
            'Posts and pay: Chief Law Assistant 17 and Public Prosecutor 21 (Level 7, Rs 44,900 starting pay); '
            'Junior Translator/Hindi 79, Staff and Welfare Inspector 27, Senior Publicity Inspector 8 and '
            'Scientific Assistant (Training) 3 (Level 6, Rs 35,400); and Lab Assistant Grade III (Chemist and '
            'Metallurgist) 36 (Level 2, Rs 19,900). The vacancies are spread over 16 RRBs; Chandigarh and '
            'Kolkata have 31 each, Guwahati 30 and Secunderabad 21.\n\n'
            'Apply to only one RRB. Applying to more than one gets all your applications rejected and can '
            'bar you from future RRB exams. Once chosen, the RRB cannot be changed.\n\n'
            'Selection: a single computer-based test of 100 questions in 90 minutes (120 minutes for scribe '
            'users), with a third of a mark deducted per wrong answer. For all posts except Junior Translator, '
            'the paper has Professional Ability 50, General Awareness 15, Reasoning 15, Mathematics 10 and '
            'General Science 10 (up to Class 10 level). Minimum marks to be considered: 40% for UR and EWS, '
            '30% for OBC and SC, 25% for ST. Junior Translator candidates take a language-heavy CBT, and ten '
            'times the vacancies are then called for a qualifying translation test (60% needed); their merit '
            'is based on the CBT alone. Document verification and a medical test follow.\n\n'
            'Fee: Rs 500, of which Rs 400 is refunded after you appear in the CBT. SC, ST, ex-servicemen, PwBD, '
            'women, transgender, minority and Economically Backward Class candidates pay Rs 250, all of it '
            'refunded on appearing.\n\n'
            'Important dates: apply on rrbapply.gov.in from 5 November to 4 December 2026 (11:59 pm); fee '
            'payment by 6 December. A paid correction window runs from 7 to 16 December 2026 (Rs 250 each '
            'time), but your chosen RRB and account details cannot be changed.\n\n'
            'Tip: the EBC fee concession is not the same as OBC or EWS, and not the "Extremely Backward Class" '
            'certificate some states issue. You need the railway\'s EBC income certificate, a BPL card or a '
            'similar central scheme certificate issued on or before 4 December 2026.'
        ),
    },
    {
        'source': 'BHU Advertisement No. 06/2026-27, Non-Teaching Group A, B & C (Medical Sector), bhu.ac.in',
        'slug': 'bhu-non-teaching-medical-advt-06-2026-27',
        'summary_hi': (
            'पद: काशी हिन्दू विश्वविद्यालय (BHU) विज्ञापन 06/2026-27 – कुल 601 गैर-शैक्षणिक (मेडिकल) पद, '
            'जिनमें 381 नर्सिंग ऑफिसर (स्टाफ नर्स) पद\n'
            'नर्सिंग ऑफिसर योग्यता: GNM डिप्लोमा के साथ 5 वर्ष का अनुभव, या B.Sc. नर्सिंग (55%) के साथ 3 वर्ष '
            'का अनुभव (कम से कम 100 बेड के अस्पताल में), और राज्य नर्सिंग काउंसिल में पंजीकरण\n'
            'आयु सीमा: नर्सिंग ऑफिसर 35 वर्ष; मेडिकल ऑफिसर 40 वर्ष; टेक्निकल असिस्टेंट व लैब अटेंडेंट 32 वर्ष; '
            'आरक्षित वर्ग को केंद्र सरकार के नियमों के अनुसार छूट\n'
            'वेतन: नर्सिंग ऑफिसर लेवल-7 (₹44,900–1,42,400)\n'
            'चयन: ग्रुप B व C – लिखित परीक्षा, फिर स्किल टेस्ट, फिर दस्तावेज़ सत्यापन\n'
            'शुल्क: ग्रुप A ₹1,000, ग्रुप B व C ₹500 (UR, EWS, OBC); SC, ST, दिव्यांग और महिलाएँ निःशुल्क\n'
            'अंतिम तिथि: 15 दिसम्बर 2026, शाम 5 बजे तक\n'
            'आवेदन: केवल bhu.ac.in/rac पर ऑनलाइन'
        ),
        'location': ('Banaras Hindu University', 'Varanasi', 'Uttar Pradesh', '221005'),
        'qualification': 'graduate',
        'title': 'BHU Nursing Officer / Staff Nurse and Non-Teaching Recruitment 2026 (601 Posts incl. 381 Nursing Officers, Advt 06/2026-27)',
        'organization': 'bhu',
        'category': 'medical',
        'vacancies': 601,
        'application_start_date': None,
        'application_end_date': datetime.date(2026, 12, 15),
        'exam_date': None,
        'max_age': 35,
        'min_age': None,
        'salary_min': Decimal('18000'),
        'salary_max': Decimal('209200'),
        'application_fee': Decimal('500'),
        'application_link': 'https://www.bhu.ac.in/rac',
        'meta_description': (
            'BHU staff nurse vacancy 2026: Banaras Hindu University Advt 06/2026-27 has 381 Nursing Officer '
            'posts among 601. Last date 15 Dec 2026.'
        ),
        'eligibility': (
            'Every post has its own qualification and age limit; check yours in the advertisement. Nursing '
            'Officer (Level 7): GNM diploma with 5 years\' experience as a Nursing Officer, or B.Sc. Nursing '
            '(or Post Basic B.Sc. Nursing) with 55% and 3 years\' experience, in a hospital of at least 100 '
            'beds or a government/corporate hospital, plus registration as a nurse/midwife with a State '
            'Nursing Council; age limit 35. Medical Officer (Level 10): MBBS with two years of clinical '
            'experience after internship; age limit 40. Technical Assistant posts generally need a B.Sc. in '
            'the speciality with 55% and experience; age limit 32. Laboratory Attendant: B.Sc. or I.Sc. with '
            'three years\' experience; Laboratory Attendant (OT-cum-Anaesthesia): Class 12 Science with a '
            'diploma in OT/Anaesthesia technology; both up to 32.\n\n'
            'Age relaxation for SC, ST, OBC, PwBD and ex-servicemen follows central government rules, and '
            'there is no age bar for permanent BHU employees.'
        ),
        'description': (
            'Banaras Hindu University has advertised 601 non-teaching posts in its medical sector under '
            'Advertisement No. 06/2026-27, for Sir Sunderlal Hospital, the Trauma Centre, the Institute of '
            'Medical Sciences, the National Centre of Ageing, the Faculty of Ayurveda and the RGSC at '
            'Barkachha, Mirzapur. The 381 Nursing Officer posts are what most candidates know as BHU staff nurse '
            'jobs.\n\n'
            'The big opening is Nursing Officer: 381 posts in all (233 female and 65 male at the hospital '
            'complex, 67 female and 16 male at the National Centre of Ageing), at Level 7 (Rs 44,900 to '
            '1,42,400). Other large groups are Laboratory Attendant 64, Laboratory Attendant (OT-cum-Anaesthesia) '
            '41 (both Level 1, Rs 18,000 to 56,900) and Medical Officer 29 across three units (Level 10). '
            'There are also posts for physiotherapists, medical social workers, dialysis, cath lab, OT and '
            'perfusion technicians, optometrists, radiology and speech-and-hearing staff, a dietician, '
            'Panchakarma and biofeedback therapists, and senior posts such as Deputy Medical Superintendent '
            '(Level 12). By group, there are 39 Group A, 407 Group B and 155 Group C posts.\n\n'
            'Selection: for Group B and C posts BHU will hold a written test, followed by a skill test for '
            'those shortlisted, and then document verification. For Group A posts BHU may hold a written test '
            'or presentation to shortlist, followed by an interview.\n\n'
            'Fee: Rs 1,000 for Group A and Rs 500 for Group B and C posts, for UR, EWS and OBC candidates. SC, '
            'ST, PwBD and women candidates pay nothing.\n\n'
            'Important dates: apply online only, through bhu.ac.in/rac, by 15 December 2026 at 5 pm, which is '
            'also the fee deadline.\n\n'
            'Worth knowing: several posts advertised back in 2018 (Advt. 06/2018-19) were never filled and '
            'have now been cancelled. If you paid a fee then, you can claim a refund by emailing the Assistant '
            'Registrar (RAC) with the post, your transaction ID and bank details. Experience is checked '
            'carefully for most posts here, so keep certificates that show the hospital\'s bed strength and '
            'your exact role.'
        ),
    },
    {
        'source': (
            'RSSB Advt. No. 10/2026 Junior Engineer combined direct recruitment 2026, revised notice '
            '(rssb.rajasthan.gov.in; downloaded by the site owner; in Hindi)'
        ),
        'slug': 'rssb-junior-engineer-2026-revised-1909-posts',
        'summary_hi': (
            'पद: राजस्थान कनिष्ठ अभियंता (JE) संयुक्त भर्ती 2026 – संशोधित कुल 1909 पद (पहले 874), सिविल, '
            'विद्युत व यांत्रिक, डिग्री व डिप्लोमा (विज्ञापन संख्या 10/2026)\n'
            'योग्यता: पद के अनुसार संबंधित शाखा में डिग्री या डिप्लोमा\n'
            'आयु (01 जनवरी 2027 को): 18 से 40 वर्ष; कुछ विभागों में 1 या 3 वर्ष की अतिरिक्त छूट; राजस्थान के '
            'आरक्षित वर्ग और महिलाओं को नियमानुसार छूट\n'
            'शुल्क (OTR): सामान्य ₹600; राजस्थान के OBC/MBC (नॉन-क्रीमी लेयर), EWS, SC, ST और सभी दिव्यांग '
            '₹400; पहले OTR शुल्क दे चुके हैं तो दोबारा नहीं\n'
            'अंतिम तिथि: नए आवेदन 17 दिसम्बर 2026 (रात 11:59 बजे) तक\n'
            'पुराने आवेदक: अगस्त में आवेदन कर चुके हैं तो दोबारा आवेदन नहीं करना; 22 से 31 दिसम्बर 2026 तक विभाग '
            'वरीयता निःशुल्क बदल सकते हैं\n'
            'परीक्षा: 3 से 6 फरवरी 2027 (संभावित)\n'
            'आवेदन: sso.rajasthan.gov.in > Recruitment Portal'
        ),
        'location': ('State Agriculture Management Institute Campus, Durgapura', 'Jaipur', 'Rajasthan', '302018'),
        'qualification': 'graduate',
        'title': 'RSSB Rajasthan Junior Engineer Recruitment 2026, Revised (1909 Posts, Advt 10/2026)',
        'organization': 'rssb',
        'category': 'engineering',
        'state': 'Rajasthan',
        'vacancies': 1909,
        'application_start_date': datetime.date(2026, 11, 18),
        'application_end_date': datetime.date(2026, 12, 17),
        'exam_date': datetime.date(2027, 2, 3),
        'max_age': 40,
        'min_age': 18,
        'salary_min': None,
        'salary_max': None,
        'application_fee': Decimal('600'),
        'application_link': 'https://sso.rajasthan.gov.in',
        'meta_description': (
            'RSSB JE 2026 revised: posts up from 874 to 1909 (civil, electrical, mechanical; degree and '
            'diploma). New applications till 17 Dec 2026; exam from 3 Feb 2027.'
        ),
        'eligibility': (
            'A degree or diploma in the branch named in the post (Civil, Electrical or Mechanical/Electrical), '
            'as listed for each department in the notice.\n\n'
            'Age on 1 January 2027: 18 to 40. Because these departments had no recruitment for some years, '
            'everyone gets one extra year for the PWD, Water Resources, PHED, Agricultural Marketing Board and '
            'Local Self Government (civil degree) posts, and three extra years for the UDH and Local Self '
            'Government electrical degree posts. Further relaxation: 5 years for SC, ST, OBC, MBC and EWS men '
            'of Rajasthan and for general category women; 10 years for reserved category women of Rajasthan; '
            '5 years over the category relaxation for benchmark disabled candidates; and other relaxations in '
            'the notice. Relaxations do not add up; only the most favourable one applies.'
        ),
        'description': (
            'The Rajasthan Staff Selection Board (RSSB) has revised Advertisement No. 10/2026 for the Junior '
            'Engineer combined direct recruitment 2026. The original August notice had 874 posts in the Public '
            'Works, Water Resources and Public Health Engineering departments. New requests added 41 posts from '
            'the Rajasthan State Agricultural Marketing Board, 770 from the Urban Development and Housing '
            'department and 150 from Local Self Government, and revised some others, so the total is now 1909 '
            '(1814 in non-scheduled areas and 95 in scheduled areas).\n\n'
            'Biggest groups: UDH Junior Engineer Civil (Degree) 583, PWD Civil (Degree) 351, PHED Civil '
            '(Diploma) 196, Water Resources Civil (Diploma) 179, UDH Civil (Diploma) 154 and Local Self '
            'Government Civil (Degree) 134. There are also electrical and mechanical posts in PWD, UDH, PHED '
            'and Local Self Government, and 41 civil degree posts in the Agricultural Marketing Board.\n\n'
            'If you applied in August, you do not need to apply again. You can change your department '
            'preference order free of charge from 22 to 31 December 2026; other corrections cost Rs 300 '
            'through a fresh application. After selection, departments are allotted on merit and on the '
            'preference order you give, so fill it carefully.\n\n'
            'New candidates apply through the SSO portal (sso.rajasthan.gov.in > Recruitment Portal) from 18 '
            'November to 17 December 2026 (11:59 pm). You need a one-time registration (OTR) first: Rs 600 for '
            'General and creamy-layer OBC/MBC candidates, Rs 400 for non-creamy-layer OBC/MBC, EWS, SC and ST '
            'candidates of Rajasthan and for all disabled candidates. Candidates from other states pay the '
            'general fee. If you already paid the OTR fee, you do not pay again. A photo no more than a month '
            'old is required.\n\n'
            'Exam: RSSB plans to hold the exams from 3 to 6 February 2027, by computer, tablet or OMR, '
            'possibly in more than one shift with normalised scores. Admit cards will be issued only online.\n\n'
            'Watch out: under Rajasthan\'s OTR rules, if you register for exams but skip two in the same '
            'financial year, your OTR is blocked until you pay a penalty of Rs 750 (Rs 1,500 the second '
            'time). Apply only for exams you intend to take.'
        ),
    },
    {
        'source': (
            'Bihar Vidhan Sabha Secretariat Advt. No. 01/2026 (Junior Secretariat Assistant) and 02/2026 '
            '(Office Attendant), vidhansabha.bihar.gov.in (in Hindi)'
        ),
        'slug': 'bihar-vidhan-sabha-jsa-office-attendant-2026',
        'location': ('Bihar Vidhan Sabha Secretariat', 'Patna', 'Bihar', '800015'),
        'qualification': '12th',
        'title': 'Bihar Vidhan Sabha JSA and Office Attendant Recruitment 2026 (20 Posts)',
        'organization': 'bihar-vidhan-sabha',
        'category': 'state-psc',
        'state': 'Bihar',
        'vacancies': 20,
        'application_start_date': datetime.date(2026, 11, 7),
        'application_end_date': datetime.date(2026, 12, 6),
        'exam_date': None,
        'max_age': 42,
        'min_age': 18,
        'salary_min': Decimal('18000'),
        'salary_max': Decimal('63200'),
        'application_fee': Decimal('600'),
        'application_link': 'https://vidhansabha.bihar.gov.in',
        'meta_description': (
            'Bihar Vidhan Sabha 2026: 15 Junior Secretariat Assistant (12th pass + typing) and 5 Office '
            'Attendant (10th pass) posts. Apply by 6 Dec 2026.'
        ),
        'eligibility': (
            'Junior Secretariat Assistant: Intermediate (Class 12) in any subject from a recognised board. '
            'Office Attendant: Matriculation (Class 10). Both must be passed by 6 December 2026.\n\n'
            'Age on 1 August 2026: at least 18. Upper limit: 37 for unreserved men; 40 for unreserved women and '
            'for BC and EBC candidates; 42 for SC and ST candidates. Regular Bihar government employees get 5 '
            'more years (if they have not used 5 attempts), disabled candidates 10 more years, and '
            'ex-servicemen 3 years plus their service period, up to 57. Age is taken from the Class 10 '
            'certificate.\n\n'
            'Reservation, including the 35% horizontal reservation for women, is only for permanent residents '
            'of Bihar; candidates from other states apply as unreserved.'
        ),
        'description': (
            'The Bihar Vidhan Sabha Secretariat in Patna is recruiting for two posts: 15 Junior Secretariat '
            'Assistants (Advertisement No. 01/2026, Pay Level 2, Rs 19,900 to 63,200) and 5 Office Attendants '
            '(Advertisement No. 02/2026, Pay Level 1, Rs 18,000 to 56,900).\n\n'
            'Vacancies: Junior Secretariat Assistant - unreserved 7, EWS 2, SC 4, EBC 2, with 4 of the 15 for '
            'women. Office Attendant - unreserved 1, ST 1, EBC 1, BC 2, with 3 of the 5 for women.\n\n'
            'Junior Secretariat Assistant selection: a 2-hour OMR preliminary exam of 100 questions for 400 '
            'marks (4 marks each, 1 mark deducted per wrong answer), at matriculation level, in Hindi and '
            'English: General Studies 50 questions, General Science and Maths 20, and Mental Ability and '
            'Logical Reasoning 30. You must score at least 40% (General), 36.5% (BC), 34% (EBC) or 32% (SC, '
            'ST, women and disabled). About ten times the vacancies are then called for a computer typing test '
            'in Hindi and English, 30 words a minute each for 10 minutes, with Hindi typed in the Kruti Dev '
            'font; up to 1.5% mistakes are allowed. The merit list comes from those who pass the typing test.\n\n'
            'Office Attendant selection: a 100-mark interview decides the merit list, with the same minimum '
            'percentages. If more than 40,000 people apply, an OMR preliminary exam may be held first to '
            'shortlist about ten candidates per post.\n\n'
            'Fee: Rs 600 for Junior Secretariat Assistant and Rs 400 for Office Attendant for Bihar EBC, BC, '
            'EWS and unreserved men and all candidates from other states. Bihar SC, ST, 40% or more disabled '
            'candidates and all women from Bihar pay Rs 150 (Junior Secretariat Assistant) or Rs 100 (Office '
            'Attendant). Pay online by card or net banking.\n\n'
            'Important dates: apply online from 7 November to 6 December 2026, which is also the last day for '
            'the fee. If you will type in Hindi, practise on the Kruti Dev layout now; it is different from '
            'phonetic Hindi typing.'
        ),
    },
    {
        'source': 'UPSC Advertisement No. 13/2026, published 14 Nov 2026 (official PDF on upsc.gov.in)',
        'slug': 'upsc-advt-13-2026-dental-surgeon-ayush-scientist-b',
        'location': ('Dholpur House, Shahjahan Road', 'New Delhi', 'Delhi', '110069'),
        'qualification': 'graduate',
        'title': 'UPSC Dental Surgeon, AYUSH Physician and Scientist B Recruitment 2026 (13 Posts, Advt 13/2026)',
        'organization': 'upsc',
        'category': 'medical',
        'vacancies': 13,
        'application_start_date': datetime.date(2026, 11, 14),
        'application_end_date': datetime.date(2026, 12, 4),
        'exam_date': None,
        'max_age': 40,
        'min_age': None,
        'salary_min': Decimal('56100'),
        'salary_max': Decimal('177500'),
        'application_fee': Decimal('25'),
        'application_link': 'https://upsconline.nic.in',
        'meta_description': (
            'UPSC Advt 13/2026: 13 Dental Surgeon, Ayurveda and Homeopathic Physician and Scientist B posts at '
            'Pay Level 10. Apply by 6 pm, 4 Dec 2026.'
        ),
        'eligibility': (
            'Dental Surgeon (5 posts): a recognised BDS degree under the Dentists Act, 1948 (or the older or '
            'foreign dental qualifications the Act recognises), registration with a State Dental Council, and '
            'completion of the compulsory rotating internship. You can apply before finishing the internship, '
            'but it must be done before appointment.\n\n'
            'Ayurveda Physician (2 posts): a degree in Ayurveda recognised under the Indian Medicine Central '
            'Council Act, 1970, and enrolment on the Central or a State Register of Indian Medicine.\n\n'
            'Homeopathic Physician (1 post): a degree in Homoeopathy recognised under the Homoeopathic Central '
            'Council Act, 1973, and enrolment on the Central or a State Register of Homoeopathy.\n\n'
            'Scientist B (5 posts): a Master\'s degree in Botany, Horticulture or Organic Chemistry. A doctorate '
            'in the same subject is desirable. The posts are split as 3 for Botany, 1 for Horticulture and 1 for '
            'Organic Chemistry.\n\n'
            'Upper age limit: 35 for unreserved and EWS candidates, 38 for OBC (Scientist B only) and 40 for SC. '
            'Candidates with benchmark disabilities get up to 10 more years. Age and all other eligibility are '
            'judged on the closing date, 4 December 2026, except for Scientist B, where the original closing '
            'date of 3 July 2026 still applies.'
        ),
        'description': (
            'The Union Public Service Commission has advertised 13 Group A gazetted posts under Advertisement No. '
            '13/2026. All are at Level 10 of the 7th Pay Commission pay matrix (Rs 56,100 to 1,77,500 basic), '
            'and the two NDMC physician posts also carry a non-practising allowance.\n\n'
            'The posts:\n'
            '1. Dental Surgeon, Ministry of Health and Family Welfare: 5 vacancies (UR 3, EWS 1, SC 1), one '
            'reserved for a candidate with a benchmark disability (hearing impairment). Work is in the OPDs and '
            'wards of Safdarjung Hospital, Dr. RML Hospital and RHTC Najafgarh, and treating CGHS beneficiaries. '
            'Headquarters anywhere in India; probation one year.\n'
            '2. Ayurveda Physician, New Delhi Municipal Council: 2 vacancies (UR 1, EWS 1). OPD and IPD work, '
            'running an Ayurveda unit and attending health camps. Based in New Delhi; private practice is not '
            'allowed.\n'
            '3. Homeopathic Physician, New Delhi Municipal Council: 1 vacancy (EWS). Same duties for a '
            'Homoeopathy unit, also in New Delhi.\n'
            '4. Scientist B, Botanical Survey of India (Ministry of Environment, Forest and Climate Change): 5 '
            'vacancies (UR 2, EWS 1, OBC 1, SC 1). Research on plant taxonomy, identifying plants, field '
            'excursions and supervising technical staff. Based at the CGO Complex, Salt Lake, Kolkata; probation '
            'two years.\n\n'
            'Note on Scientist B: these 5 posts were first advertised in Advertisement No. 06/2026 (closing date '
            '3 July 2026). They are being advertised again only because the posts are now also open to candidates '
            'with hearing impairment, specific learning disability, mental illness or multiple disabilities. If you '
            'applied under 06/2026 you do not need to apply again; you can edit your old application if you wish.\n\n'
            'Selection: UPSC usually shortlists candidates from the information in their online application and '
            'then interviews them; it may hold a Recruitment Test first if many people apply. Shortlisting can be '
            'based on higher qualifications or more experience than the minimum, so fill in every qualification '
            'and upload clear, signed certificates. The minimum interview score is 50 out of 100 for unreserved, '
            '45 for OBC and 40 for SC, ST and disabled candidates.\n\n'
            'Fee: Rs 25, paid online by card, UPI or net banking. Women, SC, ST and disabled candidates pay no fee.\n\n'
            'Important dates: apply on upsconline.nic.in from 14 November 2026 until 6 pm on 4 December 2026. '
            'Interview dates will be announced separately.'
        ),
    },
    {
        'source': 'UPSC Advertisement No. 14/2026, uploaded 27 Nov 2026 (official PDF on upsc.gov.in)',
        'slug': 'upsc-advt-14-2026-specialist-microbiology-radio',
        'summary_hi': (
            'पद: कुल 8 – स्पेशलिस्ट ग्रेड-III (माइक्रोबायोलॉजी/बैक्टीरियोलॉजी) 6, स्पेशलिस्ट ग्रेड-II (रेडियो-डायग्नोसिस, NDMC) 2 (विज्ञापन 14/2026)\n'
            'योग्यता: माइक्रोबायोलॉजी के लिए MD/DNB (बैक्टीरियोलॉजी या माइक्रोबायोलॉजी) आदि और PG के बाद 3 वर्ष का अनुभव; रेडियो-डायग्नोसिस के लिए MD या DMRD और निर्धारित अनुभव\n'
            'आयु: माइक्रोबायोलॉजी – UR 40, OBC 43, SC 45 वर्ष; रेडियो-डायग्नोसिस – OBC 48, SC 50 वर्ष; दिव्यांग को 10 वर्ष तक अतिरिक्त छूट\n'
            'वेतन: लेवल-11 (₹67,700–2,08,700) और नॉन-प्रैक्टिसिंग भत्ता\n'
            'चयन: आवेदन के आधार पर शॉर्टलिस्ट, फिर साक्षात्कार (भर्ती परीक्षा भी हो सकती है)\n'
            'शुल्क: ₹25; महिलाएँ, SC, ST और दिव्यांग निःशुल्क\n'
            'अंतिम तिथि: 18 दिसंबर 2026, शाम 6 बजे (upsconline.nic.in)'
        ),
        'location': ('Dholpur House, Shahjahan Road', 'New Delhi', 'Delhi', '110069'),
        'qualification': 'pg',
        'title': 'UPSC Microbiology and Radio-diagnosis Specialist Recruitment 2026 (8 Posts, Advt 14/2026)',
        'organization': 'upsc',
        'category': 'medical',
        'vacancies': 8,
        'application_start_date': datetime.date(2026, 11, 28),
        'application_end_date': datetime.date(2026, 12, 18),
        'exam_date': None,
        'max_age': 50,
        'min_age': None,
        'salary_min': Decimal('67700'),
        'salary_max': Decimal('208700'),
        'application_fee': Decimal('25'),
        'application_link': 'https://upsconline.nic.in',
        'meta_description': (
            'UPSC Advt 14/2026: 6 Specialist Grade-III (Microbiology/Bacteriology) and 2 Radio-diagnosis '
            'posts at Level 11 plus NPA. Apply by 6 pm, 18 Dec 2026.'
        ),
        'eligibility': (
            'Specialist Grade-III (Microbiology or Bacteriology), 6 posts: a post-graduate medical qualification '
            'listed in Schedule-VI of the CHS (amended) Rules 2019, namely MD or DNB in Bacteriology or '
            'Microbiology, or MBBS with an M.Sc. in Medical Bacteriology, or an M.Sc. in Medical Microbiology or '
            'Medical Bacteriology with a Ph.D. or D.Sc. in the same subject. You also need three years\' '
            'experience in the speciality after your first post-graduate degree.\n\n'
            'Specialist Grade-II (Junior Scale), Radio-diagnosis, 2 posts: a recognised medical qualification '
            'under the Indian Medical Council Act, 1956, plus an MD in Radio-diagnosis or a two-year DMRD or '
            'equivalent diploma, with three years\' experience after the post-graduate degree or five years after '
            'the diploma.\n\n'
            'Upper age limit: for the Microbiology posts, 40 years for unreserved, 43 for OBC and 45 for SC '
            'candidates; for the Radio-diagnosis posts (one OBC and one SC vacancy), 48 for OBC and 50 for SC. '
            'Candidates with benchmark disabilities get up to 10 more years. Age and all other conditions are '
            'judged on the closing date, 18 December 2026.'
        ),
        'description': (
            'The Union Public Service Commission has advertised eight Group A gazetted specialist doctor posts '
            'under Advertisement No. 14/2026. Both posts are at Level 11 of the 7th Pay Commission pay matrix '
            '(Rs 67,700 to 2,08,700 basic), plus non-practising allowance; private practice of any kind is not '
            'allowed.\n\n'
            'The posts:\n'
            '1. Specialist Grade-III (Microbiology or Bacteriology), Department of Health and Family Welfare: '
            '6 vacancies (UR 3, OBC 2, SC 1). This is a permanent post in the non-teaching specialist sub-cadre '
            'of the Central Health Service. The work is research in the speciality and patient care. '
            'Headquarters are in Himachal Pradesh, Delhi and West Bengal, but officers can be posted anywhere in '
            'India, and may be required to serve in defence-related posts for up to four years (not after ten '
            'years of service, and ordinarily not after the age of 45).\n'
            '2. Specialist Grade-II (Junior Scale), Radio-diagnosis, New Delhi Municipal Council: 2 vacancies '
            '(OBC 1, SC 1), based in New Delhi. The work is patient care and research in the speciality.\n\n'
            'Both posts are not reserved for, but are open to, candidates with suitable benchmark disabilities, '
            'as set out in the notice. Probation is one year.\n\n'
            'Selection: UPSC usually shortlists candidates on the information in the online application and '
            'calls them for an interview, and may hold a Recruitment Test first. Shortlisting can use higher '
            'qualifications or more experience than the minimum, so enter every qualification and upload clear '
            'experience certificates in the prescribed format. The minimum interview score is 50 out of 100 for '
            'unreserved, 45 for OBC and 40 for SC, ST and disabled candidates.\n\n'
            'Fee: Rs 25, paid online. Women, SC, ST and disabled candidates pay no fee.\n\n'
            'Important dates: apply on upsconline.nic.in from 28 November 2026 until 6 pm on 18 December 2026. '
            'Interview dates will be announced separately.'
        ),
    },
    {
        'source': (
            'SBI Advertisement No. CRPD/SCO/2026-27/32 (Rajbhasha Adhikari, JMGS-I), official PDF on '
            'sbi.bank.in'
        ),
        'slug': 'sbi-rajbhasha-adhikari-crpd-sco-2026-27-32',
        'summary_hi': (
            'पद: राजभाषा अधिकारी (JMGS-I) कुल 21 – UR 10, OBC 5, SC 3, EWS 2, ST 1 (विज्ञापन CRPD/SCO/2026-27/32)\n'
            'योग्यता: हिंदी या अंग्रेज़ी में स्नातकोत्तर (स्नातक स्तर पर दूसरी भाषा विषय या माध्यम के रूप में), या किसी भी विषय में स्नातकोत्तर जिसमें स्नातक स्तर पर हिंदी और अंग्रेज़ी दोनों हों\n'
            'अनुभव: अंग्रेज़ी से हिंदी और हिंदी से अंग्रेज़ी अनुवाद का कम से कम 1 वर्ष का पूर्णकालिक अनुभव\n'
            'आयु (31 अक्टूबर 2026 को): 23–32 वर्ष; आरक्षित वर्गों को नियमानुसार छूट\n'
            'वेतन: JMGS-I स्केल, मूल वेतन ₹48,480 से ₹85,920 तक, साथ में DA, HRA व अन्य भत्ते\n'
            'चयन: ऑनलाइन लिखित परीक्षा (संभावित जनवरी 2027) और साक्षात्कार, 70:30 अनुपात; नेगेटिव मार्किंग नहीं; वर्णनात्मक उत्तर इनस्क्रिप्ट या रेमिंगटन (GAIL) में टाइप करने होंगे\n'
            'शुल्क: सामान्य, EWS, OBC ₹750; SC, ST, दिव्यांग निःशुल्क\n'
            'अंतिम तिथि: 20 दिसंबर 2026 (sbi.bank.in)'
        ),
        'location': ('Central Recruitment & Promotion Department, Corporate Centre', 'Mumbai', 'Maharashtra', '400021'),
        'qualification': 'pg',
        'title': 'SBI Rajbhasha Adhikari Recruitment 2026 (21 Posts, JMGS-I, Advt CRPD/SCO/2026-27/32)',
        'organization': 'sbi',
        'category': 'bank',
        'vacancies': 21,
        'application_start_date': datetime.date(2026, 11, 30),
        'application_end_date': datetime.date(2026, 12, 20),
        'exam_date': None,
        'max_age': 32,
        'min_age': 23,
        'salary_min': Decimal('48480'),
        'salary_max': Decimal('85920'),
        'application_fee': Decimal('750'),
        'application_link': 'https://sbi.bank.in/web/careers/current-openings',
        'meta_description': (
            'SBI Rajbhasha Adhikari 2026: 21 JMGS-I posts for postgraduates in Hindi/English with translation '
            'experience. Age 23-32. Apply 30 Nov to 20 Dec 2026.'
        ),
        'eligibility': (
            'Education: a Master\'s degree from a recognised university in one of these combinations: Hindi, with '
            'English as a compulsory or elective subject or the medium of examination at degree level; English, '
            'with Hindi as a compulsory or elective subject or the medium at degree level; or any other subject, '
            'with Hindi and English at degree level as compulsory or elective subjects or as the medium of '
            'examination (one of them as the medium and the other as a subject also qualifies).\n\n'
            'Experience: at least 1 year of full-time work after qualifying, translating from English to Hindi and '
            'vice versa, in central or state government, an autonomous or statutory body, a public sector '
            'undertaking, or the banking, financial services and insurance sector. SBI also lists reading and '
            'writing one Indian language other than Hindi and English as a specific skill for the post.\n\n'
            'Age on 31 October 2026: 23 to 32 years for unreserved candidates, with relaxation under Government of '
            'India rules for reserved categories; for candidates with benchmark disabilities SBI gives 10 years '
            '(UR/EWS), 13 (OBC) and 15 (SC/ST). Relaxations cannot be combined. OBC candidates in the creamy layer '
            'apply as unreserved, and the OBC non-creamy layer certificate must be dated between 1 April 2026 and '
            'the interview date.'
        ),
        'description': (
            'State Bank of India has advertised 21 regular posts of Rajbhasha Adhikari (official language officer) '
            'in Junior Management Grade Scale I under Advertisement No. CRPD/SCO/2026-27/32. Vacancies: SC 3, '
            'ST 1, OBC 5, EWS 2 and unreserved 10, with 1 post for a visually impaired candidate reserved '
            'horizontally within these. Officers can be posted anywhere in India.\n\n'
            'The work: implementing the bank\'s official language policy, translating between English, Hindi and '
            'other Indian languages, running Hindi meetings, workshops, competitions and Hindi fortnight, training '
            'staff in functional Hindi, Hindi typing and Unicode, publishing magazines and bank literature, '
            'inspecting branches for official language compliance, and coordinating with the Department of '
            'Financial Services, the Reserve Bank and parliamentary committees on official language.\n\n'
            'Pay: basic pay in the JMGS-I scale of Rs 48,480-2,000/7-62,480-2,340/2-67,160-2,680/7-85,920, plus DA, '
            'HRA, CCA, NPS pension contribution, leave fare concession, medical facilities and other benefits under '
            'the bank\'s rules.\n\n'
            'Selection: an online written test, tentatively in January 2027, followed by an interview. The objective '
            'test has General Aptitude (Reasoning, General Awareness and English, 25 questions each, qualifying '
            'only, 60 minutes together) and Professional Knowledge (25 questions, 25 marks, 20 minutes), which '
            'counts for merit. The descriptive test has 26 questions for 75 marks in 100 minutes, typed on the '
            'computer; Hindi answers must be typed using the InScript or Remington (GAIL) keyboard layout. There '
            'is no negative marking. Candidates must qualify in both the objective and descriptive tests, and the '
            'final merit list combines the written test and interview in a 70:30 ratio. Test centres are spread '
            'across the country, from Guwahati and Patna to Mumbai, Chennai and Jaipur; you choose one in the form.\n\n'
            'Fee: Rs 750 for General, EWS and OBC candidates; no fee for SC, ST and PwBD candidates. It is not '
            'refundable.\n\n'
            'Important dates: online registration and fee payment from 30 November to 20 December 2026; the '
            'application can be printed until 4 January 2027. Upload your resume, ID, age proof, certificates and '
            'experience proof with the application, or it will not be considered. Candidates working in government '
            'or public sector organisations need a no-objection certificate from their employer at the interview.'
        ),
    },
    {
        'source': (
            'Punjab & Sind Bank notification "Lateral Recruitment of Specialist Officers in MMGS II, MMGS '
            'III and SMGS IV" (H.O. HRD Dept., online 01.12.2026 to 15.12.2026), official PDF'
        ),
        'slug': 'punjab-sind-bank-specialist-officers-2026',
        'watch_words': 'Lateral Recruitment of Specialist Officers',
        'summary_hi': (
            'पद: अनुभवी स्पेशलिस्ट ऑफिसर कुल 171 – मैनेजर (MMGS-II) 155, सीनियर मैनेजर (MMGS-III) 10, चीफ मैनेजर (SMGS-IV) 6; IT, फॉरेक्स, क्रेडिट, साइबर सुरक्षा, ट्रेज़री आदि\n'
            'योग्यता: हर पद के लिए अलग शिक्षा और अनुभव, जैसे मैनेजर-क्रेडिट के लिए स्नातक (60%) या CA/CMA/CFA/MBA फाइनेंस और बैंक में 3 वर्ष का क्रेडिट अनुभव\n'
            'आयु (1 दिसंबर 2026 को): MMGS-II 25–35, MMGS-III 26–38, SMGS-IV 30–45 वर्ष; SC/ST 5, OBC (NCL) 3, दिव्यांग 10 वर्ष की छूट\n'
            'वेतन (मूल): MMGS-II ₹64,820 से, MMGS-III ₹85,920 से, SMGS-IV ₹1,02,300 से\n'
            'चयन: ऑनलाइन लिखित परीक्षा (यदि हो) – 100 अंक, 105 मिनट; फिर साक्षात्कार\n'
            'शुल्क: सामान्य, EWS, OBC ₹850 + कर; SC, ST, दिव्यांग ₹100 + कर\n'
            'अंतिम तिथि: 15 दिसंबर 2026 (punjabandsind.bank.in)'
        ),
        'location': ('H.O. HRD Dept., NBCC Building Block 3, Kidwai Nagar', 'New Delhi', 'Delhi', '110023'),
        'qualification': 'graduate',
        'title': 'Punjab & Sind Bank Specialist Officer Recruitment 2026 (171 Posts, MMGS II, III and SMGS IV)',
        'organization': 'punjab-sind-bank',
        'category': 'bank',
        'vacancies': 171,
        'application_start_date': datetime.date(2026, 12, 1),
        'application_end_date': datetime.date(2026, 12, 15),
        'exam_date': None,
        'max_age': 45,
        'min_age': 25,
        'salary_min': Decimal('64820'),
        'salary_max': Decimal('120940'),
        'application_fee': Decimal('850'),
        'application_link': 'https://punjabandsind.bank.in/',
        'meta_description': (
            'Punjab & Sind Bank 2026: 171 experienced specialist officer posts (IT, Forex, Credit, Cyber Security '
            'and more) in MMGS II-SMGS IV. Apply by 15 Dec 2026.'
        ),
        'eligibility': (
            'Each post has its own qualification and experience requirement, set out post by post in the '
            'notification; work experience and qualifications are counted up to 15 December 2026. Two examples: '
            'Manager - Credit needs full-time graduation with 60% (55% for SC, ST, OBC-NCL and PwBD), or CA, CMA or '
            'CFA, or a full-time 2-year MBA/PGDM in Finance with 60%, plus at least 3 years as an officer in a '
            'scheduled commercial bank in credit appraisal, processing or sanction (teaching experience does not '
            'count). Manager - IT needs a full-time B.E./B.Tech in Computer Science, IT, Electronics and '
            'Communication, Electronics or Electrical and Electronics, or a full-time MCA or M.Sc. (Computer Science '
            'or IT), with 60% (55% for reserved categories), plus the experience listed for that post.\n\n'
            'Age on 1 December 2026: MMGS-II 25 to 35 years; MMGS-III 26 to 38 (born 2 December 1988 to 1 December '
            '2000); SMGS-IV 30 to 45 (born 2 December 1981 to 1 December 1996). The upper limit is for General and '
            'EWS candidates. Relaxation: SC/ST 5 years, OBC (non-creamy layer) 3 years, persons with benchmark '
            'disabilities 10 years, ex-service commissioned officers with at least 5 years of service 5 years, and '
            'persons affected by the 1984 riots 5 years. The SC/ST/OBC relaxation can be combined with only one of '
            'the other relaxations.'
        ),
        'description': (
            'Punjab & Sind Bank, a Government of India undertaking, is recruiting 171 experienced specialist officers '
            'on a regular basis through lateral recruitment. The posts:\n'
            'Manager (MMGS-II), 155 posts: IT 46, Forex 40, Credit 30, Agriculture 10, Cyber Security 10, Treasury '
            '10, Artificial Intelligence 5, Data Privacy 3 and Company Secretary 1.\n'
            'Senior Manager (MMGS-III), 10 posts: Forex 5, Data Privacy 2, Risk 2 and Artificial Intelligence 1.\n'
            'Chief Manager (SMGS-IV), 6 posts: Company Secretary 2, Risk 1, Chartered Accountant 1, Data Privacy 1 '
            'and Treasury Dealer 1.\n'
            'In total: UR 76, OBC 44, SC 24, ST 14 and EWS 13 (some reserved posts are backlog vacancies), with 5 '
            'posts for hearing-impaired and 3 for orthopedically challenged candidates within these.\n\n'
            'Pay (basic): MMGS-II Rs 64,820-2,340/1-67,160-2,680/10-93,960; MMGS-III Rs 85,920-2,680/5-99,320-'
            '2,980/2-1,05,280; SMGS-IV Rs 1,02,300-2,980/4-1,14,220-3,360/2-1,20,940. DA, HRA or leased '
            'accommodation, CCA, medical, LTC and other benefits are paid as per the bank\'s rules and the place of '
            'posting.\n\n'
            'Service bond: selected officers serve a 1-year probation and sign a bond to serve at least 2 years, '
            'with one surety. Leaving earlier means paying the bond amount, equal to 3 months\' gross salary '
            '(initial basic, DA, special allowance and DA on it) in that scale.\n\n'
            'Selection: an online written test where the bank holds one, then shortlisting and a personal '
            'interview. The test has English Language (20 questions, 20 marks, 15 minutes), General Awareness (20, '
            '20, 30 minutes) and Professional Knowledge (60, 60, 60 minutes): 100 marks in 105 minutes. The minimum '
            'is 40% in each test for General and EWS candidates and 35% for reserved categories, and only the '
            'Professional Knowledge marks are used to shortlist and rank candidates. The interview also needs 40% '
            '(35% for reserved categories) and is held in New Delhi unless the bank decides otherwise. The final '
            'merit list combines the written test and interview scores.\n\n'
            'Fee: Rs 850 plus taxes and gateway charges for General, EWS and OBC candidates, Rs 100 plus taxes for '
            'SC, ST and PwD candidates; not refundable.\n\n'
            'Important dates: apply online, edit the application and pay the fee from 1 to 15 December 2026 '
            '(through the link on punjabandsind.bank.in). Keep scans of your photo, signature, thumb impression, '
            'hand-written declaration and all education and experience certificates ready before you start; '
            'candidates in government or public sector jobs need a no-objection certificate at the interview.'
        ),
    },
    {
        'source': (
            'UPPSC Advt. No. A-6/E-1/2026 dated 20/11/2026, U.P. Judicial Service Civil Judge (Junior '
            'Division) Examination 2026 (official PDF from uppsc.up.nic.in)'
        ),
        'slug': 'uppsc-civil-judge-junior-division-2026',
        'summary_hi': (
            'पद: उ.प्र. न्यायिक सेवा सिविल जज (जूनियर डिवीजन) – 365 पद (विज्ञापन A-6/E-1/2026)\n'
            'योग्यता: LL.B., अधिवक्ता के रूप में नामांकन, और 20 नवम्बर 2026 तक कम से कम 1 वर्ष की वकालत '
            '(सुप्रीम कोर्ट के 21 अगस्त 2026 के निर्णय के बाद नया नियम); हिन्दी (देवनागरी) का अच्छा ज्ञान\n'
            'आयु (01 जुलाई 2027 को): 22 से 35 वर्ष; उ.प्र. के SC, ST, OBC को 5 वर्ष और दिव्यांग को 15 वर्ष '
            'की छूट; अधिकतम 4 प्रयास\n'
            'वेतन: लेवल-10 (₹77,840–1,36,520)\n'
            'चयन: प्रारंभिक परीक्षा (गलत उत्तर पर 1/3 अंक कटेगा), मुख्य परीक्षा और साक्षात्कार\n'
            'शुल्क: अनारक्षित, EWS, OBC व अन्य राज्य ₹125; उ.प्र. के SC, ST ₹65; उ.प्र. के दिव्यांग ₹25\n'
            'अंतिम तिथि: 2 जनवरी 2027 तक बढ़ी (पहले 21 दिसम्बर 2026); सुधार व शुल्क समाधान 8 जनवरी 2027 तक\n'
            'आवेदन: पहले otr.pariksha.nic.in पर OTR, फिर uppsc.up.nic.in पर ऑनलाइन आवेदन; आरक्षण का लाभ '
            'केवल उ.प्र. के स्थायी निवासियों को'
        ),
        'location': ('Uttar Pradesh Public Service Commission, 10 Kasturba Gandhi Marg', 'Prayagraj', 'Uttar Pradesh', '211001'),
        'qualification': 'graduate',
        'title': 'UPPSC Civil Judge Junior Division Recruitment 2026 (365 Posts, Advt A-6/E-1/2026)',
        'organization': 'uppsc',
        'category': 'state-psc',
        'state': 'Uttar Pradesh',
        'vacancies': 365,
        'application_start_date': datetime.date(2026, 11, 20),
        'application_end_date': datetime.date(2027, 1, 2),
        'exam_date': None,
        'max_age': 35,
        'min_age': 22,
        'salary_min': Decimal('77840'),
        'salary_max': Decimal('136520'),
        'application_fee': Decimal('125'),
        'application_link': 'https://uppsc.up.nic.in',
        'meta_description': (
            'UPPSC Civil Judge (Junior Division) 2026: 365 posts. LL.B., advocate enrolment and 1 year of practice '
            'now required. Last date extended to 2 Jan 2027.'
        ),
        'eligibility': (
            'Under the transitional arrangement following the Supreme Court judgment of 21 August 2026 (Bhumika '
            'Trust vs. Union of India), a candidate must: (A) be an Indian national and hold a Bachelor of Laws '
            'degree from a university established by law in Uttar Pradesh or another Indian university recognised '
            'by the Governor; (B) be enrolled as an advocate under the Advocates Act, 1961; and (C) have completed '
            'at least one year of legal practice by the date of the advertisement (20 November 2026), counted from '
            'the date of provisional enrolment with the State Bar Council, with a certificate of practice. For the '
            'period from passing the LL.B. up to 21 August 2026, no certificate of practice is needed; candidates '
            'are treated as having practised during that time. Candidates must also have a thorough knowledge of '
            'Hindi in Devanagari script, and all qualifications must be held by the last date of application.\n\n'
            'Age: at least 22 and not more than 35 years on 1 July 2027, that is, born between 2 July 1992 and '
            '1 July 2005. The upper limit is 5 years higher for SC, ST and OBC candidates of U.P. and for skilled '
            'players of U.P., 3 years plus the period of army service for ex-army personnel and ECO/SSC officers of '
            'U.P., and 15 years higher for candidates with disabilities (not born before 2 July 1977). Candidates '
            'who were eligible by age for the 2023, 2024 or 2025 examination are treated as eligible (not born '
            'before 2 July 1989). A candidate may take the examination at most four times. Government employees '
            'may apply but get no age relaxation, and the U.P. rule raising the limit to 40 does not apply to this '
            'post. Reservation and relaxation are only for permanent residents of Uttar Pradesh; others apply as '
            'unreserved.'
        ),
        'description': (
            'The Uttar Pradesh Public Service Commission has advertised the U.P. Judicial Service Civil Judge '
            '(Junior Division) Examination, 2026 (Advertisement No. A-6/E-1/2026) for 365 Group B gazetted posts, '
            'at Pay Level 10 (revised pay scale Rs 77,840 to 1,36,520). The vacancy count may change.\n\n'
            'Vacancies: SC 76, ST 7, OBC 98, EWS 36 and unreserved 148. Horizontal reservation within these: women '
            '71 (UR 29, SC 15, ST 1, OBC 19, EWS 7), ex-servicemen 15, persons with disabilities 12 and dependents '
            'of freedom fighters 4.\n\n'
            'The big change this year: following the Supreme Court judgment of 21 August 2026, fresh law graduates '
            'can no longer apply straight after the LL.B. You must be an enrolled advocate with at least one year of '
            'practice. Check this condition first before you apply.\n\n'
            'Selection: a preliminary examination of objective questions at centres across U.P., a main (written) '
            'examination and an interview. In the preliminary exam each question has four options, and one third '
            'of the marks for a question is deducted for a wrong answer (or more than one answer); blank answers '
            'carry no penalty. Candidates are shortlisted for the main exam at 1:10 and for interview at 1:3 of '
            'the vacancies. The minimum is 40% in the preliminary and main examinations (35% for SC, ST and '
            'disabled candidates). Final selection is on the total of the main examination and interview marks.\n\n'
            'Fee for the preliminary exam: Rs 125 (Rs 100 + Rs 25 processing) for unreserved, EWS, OBC and '
            'other-state candidates; Rs 65 for SC and ST candidates of U.P. and ex-army personnel of U.P.; Rs 25 '
            'for candidates with disabilities of U.P. Those who pass pay a separate main examination fee (Rs 225, '
            'Rs 105 or Rs 25 by category).\n\n'
            'How to apply: you need a One Time Registration (OTR) number from otr.pariksha.nic.in at least 72 hours '
            'before applying, then apply on uppsc.up.nic.in, pay the fee by net banking, card or other modes, and '
            'print the application and payment slip. Your category, domicile, date of birth and other details '
            'come from your OTR, so check them first. Date of birth is taken from the High School certificate.\n\n'
            'Important dates: online application from 20 November 2026; last date for fee payment and submission '
            '2 January 2027 (extended from 21 December 2026); last date for correction and fee reconciliation 8 '
            'January 2027 (earlier 28 December 2026).'
        ),
        'update_date': datetime.date(2026, 12, 23),
        'update_note': (
            'UPPSC extended the dates by a notice of 23 December 2026, because its server was busy and the website '
            'was not working smoothly: you can now pay the fee and submit the online application until 2 January '
            '2027 (earlier 21 December 2026), and correct a submitted application and reconcile the fee until 8 '
            'January 2027.'
        ),
    },
    {
        'source': 'UPSC Examination Notice No. 4/2027-CDS-I dated 02.12.2026 (official PDF on upsc.gov.in)',
        'slug': 'upsc-cds-1-2027',
        'watch_words': 'CDS-I 2027\nCDS (I) 2027\nCombined Defence Services Examination (I), 2027',
        'summary_hi': (
            'पद: कुल 451 – IMA देहरादून 100, नौसेना अकादमी एझिमाला 26, वायु सेना अकादमी हैदराबाद 32, OTA चेन्नई SSC पुरुष 275, OTA SSC महिला 18 (परीक्षा सूचना 4/2027-CDS-I)\n'
            'योग्यता: IMA व OTA के लिए स्नातक; नौसेना अकादमी के लिए इंजीनियरिंग डिग्री या भौतिकी के साथ B.Sc; वायु सेना अकादमी के लिए 12वीं में भौतिकी व गणित के साथ स्नातक या B.E.; अंतिम वर्ष के छात्र भी आवेदन कर सकते हैं\n'
            'आयु: IMA व नौसेना अकादमी – अविवाहित पुरुष, जन्म 1 जनवरी 2004 से 1 जनवरी 2009; वायु सेना अकादमी – जन्म 1 जनवरी 2004 से 1 जनवरी 2008; OTA – जन्म 1 जनवरी 2003 से 1 जनवरी 2009\n'
            'चयन: लिखित परीक्षा 11 अप्रैल 2027 (IMA, INA, AFA के लिए अंग्रेज़ी, सामान्य ज्ञान, प्रारंभिक गणित; OTA के लिए अंग्रेज़ी व सामान्य ज्ञान), गलत उत्तर पर 1/3 अंक कटेगा; फिर SSB इंटरव्यू\n'
            'वेतन: प्रशिक्षण में ₹56,100 प्रति माह स्टाइपेंड; लेफ्टिनेंट के रूप में लेवल-10 (₹56,100–1,77,500) और ₹15,500 सैन्य सेवा वेतन\n'
            'शुल्क: ₹200; महिलाएँ, SC और ST निःशुल्क\n'
            'अंतिम तिथि: 22 दिसंबर 2026, शाम 6 बजे (upsc.gov.in)'
        ),
        'location': ('Dholpur House, Shahjahan Road', 'New Delhi', 'Delhi', '110069'),
        'qualification': 'graduate',
        'title': 'UPSC CDS I 2027: IMA, INA, AFA and OTA Officer Entry (451 Posts, Notice 4/2027-CDS-I)',
        'organization': 'upsc',
        'category': 'defence',
        'vacancies': 451,
        'application_start_date': datetime.date(2026, 12, 2),
        'application_end_date': datetime.date(2026, 12, 22),
        'exam_date': datetime.date(2027, 4, 11),
        'max_age': 25,
        'min_age': 19,
        'salary_min': Decimal('56100'),
        'salary_max': Decimal('177500'),
        'application_fee': Decimal('200'),
        'application_link': 'https://upsc.gov.in',
        'meta_description': (
            'UPSC CDS I 2027: 451 officer posts in IMA, Naval Academy, Air Force Academy and OTA for graduates. '
            'Apply by 22 Dec 2026; exam 11 April 2027.'
        ),
        'eligibility': (
            'Education: a degree from a recognised university for IMA and OTA; a degree in Engineering, or a B.Sc. '
            'with Physics as a core or elective subject (with Physics and Mathematics in Class 12), for the Indian '
            'Naval Academy; and a degree with Physics and Mathematics in Class 12, or a B.E., for the Air Force '
            'Academy. Final-year students can apply, but must show proof of passing by the date the course starts '
            '(1 January 2028 for IMA and INA, 13 November 2027 for AFA, 1 April 2028 for OTA) and bring a bonafide '
            'certificate from their college to the SSB interview.\n\n'
            'Age (dates of birth, both days included):\n'
            'IMA and Indian Naval Academy: unmarried men born between 1 January 2004 and 1 January 2009 (19 to 24).\n'
            'Air Force Academy: born between 1 January 2004 and 1 January 2008 (20 to 24 on 1 January 2028); up to '
            '26 for holders of a commercial pilot licence issued by DGCA, that is born between 1 January 2002 and '
            '1 January 2008. Candidates under 25 must be unmarried.\n'
            'OTA (SSC men): unmarried men born between 1 January 2003 and 1 January 2009 (19 to 25).\n'
            'OTA (SSC women, non-technical): unmarried women, and issueless widows or divorcees who have not '
            'remarried, born between 1 January 2003 and 1 January 2009.\n'
            'Divorced or widowed men are not eligible for any course, and marriage is not permitted during '
            'training. The date of birth is taken from the Class 10 certificate.'
        ),
        'description': (
            'The Union Public Service Commission has notified the Combined Defence Services Examination (I), 2027 '
            '(Examination Notice No. 4/2027-CDS-I) for entry as officers into the Army, Navy and Air Force. There '
            'are about 451 vacancies:\n'
            'Indian Military Academy, Dehradun, 164th (DE) Course from January 2028: 100 (13 reserved for NCC '
            '"C" certificate holders, Army Wing).\n'
            'Indian Naval Academy, Ezhimala, Executive Branch (General Service)/Hydro, from January 2028: 26 (6 for '
            'NCC "C" Naval Wing).\n'
            'Air Force Academy, Hyderabad, 223 F(P) Course (pre-flying) from January 2028: 32 (3 for NCC "C" Air '
            'Wing through NCC Special Entry).\n'
            'Officers\' Training Academy, Chennai, 127th SSC (Men) non-technical course from April 2028: 275.\n'
            'Officers\' Training Academy, Chennai, 127th SSC Women non-technical course from April 2028: 18.\n'
            'The numbers are tentative. Candidates choose their courses in order of preference in the form; anyone '
            'who wants the OTA short service course as well as a permanent commission course should list OTA last, '
            'and AFA must be the first choice for those wanting the Air Force.\n\n'
            'Selection: a written exam on 11 April 2027, followed by the SSB intelligence and personality test. '
            'IMA, INA and AFA candidates write three objective papers - English, General Knowledge and Elementary '
            'Mathematics - of 2 hours and 100 marks each; OTA candidates write only English and General Knowledge. '
            'One third of the marks for a question is deducted for each wrong answer, and calculators are not '
            'allowed. The SSB interview carries the same maximum marks as the written exam (300 for IMA, INA and '
            'AFA, 200 for OTA). Our CDS exam guide covers the syllabus and the SSB stages in detail.\n\n'
            'Pay: officer cadets receive a fixed stipend of Rs 56,100 a month during training at IMA, INA, AFA and '
            'OTA. On commission, a Lieutenant is at Level 10 (Rs 56,100 to 1,77,500), plus Military Service Pay of '
            'Rs 15,500 a month and other allowances.\n\n'
            'Fee: Rs 200, paid online by net banking, card or UPI. Women, SC and ST candidates pay no fee.\n\n'
            'Important dates: notification on 2 December 2026; apply online on upsc.gov.in until 6 pm on 22 December '
            '2026; written exam on 11 April 2027.'
        ),
    },
    {
        'source': 'UPSC Examination Notice No. 3/2027 NDA-I dated 02.12.2026 (official PDF on upsc.gov.in)',
        'slug': 'upsc-nda-na-1-2027',
        'watch_words': 'NDA-I 2027\nNDA & NA (I) 2027\nNational Defence Academy and Naval Academy Examination (I), 2027',
        'summary_hi': (
            'पद: कुल 394 (पुरुष 370, महिला 24) – NDA थल सेना 208, नौसेना 42, वायु सेना 120; नौसेना अकादमी (10+2 कैडेट एंट्री) 24 (परीक्षा सूचना 3/2027)\n'
            'योग्यता: थल सेना के लिए 12वीं पास; वायु सेना, नौसेना और नौसेना अकादमी के लिए भौतिकी, रसायन और गणित के साथ 12वीं पास; 12वीं में पढ़ रहे छात्र भी आवेदन कर सकते हैं\n'
            'आयु: अविवाहित पुरुष व महिला, जन्म 1 जुलाई 2008 से 1 जुलाई 2011 के बीच\n'
            'चयन: लिखित परीक्षा 11 अप्रैल 2027 – गणित 300 अंक और सामान्य योग्यता परीक्षा 600 अंक (गलत उत्तर पर 1/3 अंक कटेगा), फिर 900 अंकों का SSB इंटरव्यू\n'
            'प्रशिक्षण व वेतन: NDA खडकवासला में 3 वर्ष; सेवा अकादमी में ₹56,100 प्रति माह स्टाइपेंड; कमीशन पर लेवल-10\n'
            'शुल्क: ₹100; SC, ST, महिलाएँ और JCO/NCO/OR के आश्रित निःशुल्क\n'
            'अंतिम तिथि: 22 दिसंबर 2026, शाम 6 बजे (upsc.gov.in)'
        ),
        'location': ('National Defence Academy, Khadakwasla', 'Pune', 'Maharashtra', '411023'),
        'qualification': '12th',
        'title': 'UPSC NDA and NA I 2027: Army, Navy and Air Force Entry after 12th (394 Posts, Notice 3/2027)',
        'organization': 'upsc',
        'category': 'defence',
        'vacancies': 394,
        'application_start_date': datetime.date(2026, 12, 2),
        'application_end_date': datetime.date(2026, 12, 22),
        'exam_date': datetime.date(2027, 4, 11),
        'max_age': 19,
        'min_age': 16,
        'salary_min': Decimal('56100'),
        'salary_max': Decimal('177500'),
        'application_fee': Decimal('100'),
        'application_link': 'https://upsc.gov.in',
        'meta_description': (
            'UPSC NDA and NA I 2027: 394 seats in the Army, Navy and Air Force wings of NDA and the Naval Academy '
            'for 12th pass. Apply by 22 Dec 2026; exam 11 April.'
        ),
        'eligibility': (
            'Education: Army wing of NDA - Class 12 pass (10+2 pattern) from a State Board or University. Air Force '
            'and Naval wings of NDA, and the 10+2 Cadet Entry Scheme at the Indian Naval Academy - Class 12 pass with '
            'Physics, Chemistry and Mathematics. Students now in Class 12 can apply; they must produce their pass '
            'certificate as the notice requires, and the originals of their Class 10 and 12 certificates at the '
            'SSB interview.\n\n'
            'Age: unmarried men and women born not earlier than 1 July 2008 and not later than 1 July 2011. The date '
            'of birth is taken from the Class 10 (matriculation) certificate. Candidates must remain unmarried until '
            'they complete their training.'
        ),
        'description': (
            'The Union Public Service Commission has notified the National Defence Academy and Naval Academy '
            'Examination (I), 2027 (Examination Notice No. 3/2027 NDA-I) for the 159th Course of the NDA and the 121st '
            'Indian Naval Academy Course (10+2 Cadet Entry Scheme), both starting on 1 January 2028. It is the main '
            'way to become an officer in the armed forces straight after Class 12.\n\n'
            'Vacancies (approximate, total 394: 370 for men, 24 for women):\n'
            'NDA Army: 208 (198 men, 10 women).\n'
            'NDA Navy: 42 (37 men, 5 women), all Executive branch.\n'
            'NDA Air Force: Flying 92 (90 men, 2 women); Ground Duties (Technical) 18 (16, 2); Ground Duties '
            '(Non-Technical) 10 (8, 2).\n'
            'Indian Naval Academy, 10+2 Cadet Entry Scheme: 24 (21 men, 3 women), all Executive branch.\n'
            'Results and merit lists for men and women are prepared separately as per the vacancies notified.\n\n'
            'Selection: a written exam on 11 April 2027, then the SSB intelligence and personality test. The written '
            'exam has two objective papers of 2 hours 30 minutes each: Mathematics (300 marks) and the General '
            'Ability Test (600 marks: English 200, General Knowledge 400, covering Physics, Chemistry, General '
            'Science, Social Studies, Geography and current events). The SSB carries another 900 marks. One third of '
            'the marks for a question is deducted for a wrong answer. The Mathematics paper and the General Knowledge '
            'part are set in Hindi and English.\n\n'
            'Training: selected cadets spend 3 years at the National Defence Academy, Khadakwasla, Pune, and earn a '
            'degree from Jawaharlal Nehru University (B.Sc., B.Sc. Computer or B.A. for Army cadets; B.Tech for '
            'Naval cadets; B.Tech, B.Sc. or B.Sc. Computer for Air Force cadets), then go on to their service '
            'academy. During training at the service academy (for example IMA) cadets receive a fixed stipend of '
            'Rs 56,100 a month, and on commissioning their pay is fixed in the first cell of Pay Level 10. On joining '
            'NDA, parents deposit amounts including a pocket allowance of Rs 40,000 a year (Rs 1,20,000 for three '
            'years) and Rs 14,000 for the Army Group Insurance Fund; financial help is available through the '
            'District Magistrate for families who need it.\n\n'
            'Fee: Rs 100, paid online by net banking, card or UPI. SC and ST candidates, women, and wards of JCOs, '
            'NCOs and ORs as specified in the notice pay no fee.\n\n'
            'Important dates: notification on 2 December 2026; apply online on upsc.gov.in until 6 pm on 22 December '
            '2026; written exam on 11 April 2027.'
        ),
    },
    {
        'source': (
            'Gujarat Police Recruitment Board, Advt GPRB/202627/1 (Lokrakshak Cadre), detailed instructions '
            'PDF from ojas.gujarat.gov.in'
        ),
        'slug': 'gujarat-police-lokrakshak-gprb-202627-1',
        'summary_hi': (
            'पद: कुल 12,752 – निहत्थे पुलिस कांस्टेबल 8,233, सशस्त्र पुलिस कांस्टेबल 1,132, SRPF (केवल पुरुष) 3,107, जेल सिपाही (पुरुष) 251, जेल सिपाही (महिला/मैट्रन) 29 (विज्ञापन GPRB/202627/1)\n'
            'योग्यता: 12वीं पास, कंप्यूटर का बुनियादी ज्ञान और गुजराती या हिंदी का कार्यसाधक ज्ञान\n'
            'आयु (16 दिसंबर 2026 को): 18–33 वर्ष; सामान्य वर्ग की महिलाओं को 5, आरक्षित वर्ग के पुरुषों को 5 और आरक्षित वर्ग की महिलाओं को 10 वर्ष की छूट (अधिकतम 45); आरक्षण केवल गुजरात के मूल निवासियों को\n'
            'शारीरिक मानक: पुरुष ऊँचाई 165 सेमी (गुजरात के ST 162 सेमी), सीना 79–84 सेमी; महिला ऊँचाई 155 सेमी (गुजरात की ST 150 सेमी)\n'
            'चयन: पहले दौड़ – पुरुष 5,000 मीटर 25 मिनट में, महिला 1,600 मीटर 9 मिनट 30 सेकंड में; फिर 200 अंकों की 3 घंटे की MCQ परीक्षा (हर भाग में 40% ज़रूरी, गलत उत्तर पर 0.25 अंक कटेगा)\n'
            'वेतन: 5 वर्ष तक ₹26,000 प्रति माह निश्चित वेतन, फिर नियमित वेतनमान\n'
            'शुल्क: सामान्य वर्ग ₹100 (19 दिसंबर तक); EWS, SC, ST, SEBC व पूर्व सैनिक निःशुल्क\n'
            'अंतिम तिथि: 16 दिसंबर 2026, रात 11:59 बजे (ojas.gujarat.gov.in)'
        ),
        'location': ('Bungalow No. G-12, near Sarita Udyan, Sector 9', 'Gandhinagar', 'Gujarat', '382007'),
        'qualification': '12th',
        'state': 'Gujarat',
        'title': 'Gujarat Police Lokrakshak Constable and Jail Sepoy Recruitment 2026: 12,752 Posts',
        'organization': 'gujarat-police-recruitment-board',
        'category': 'police',
        'vacancies': 12752,
        'application_start_date': datetime.date(2026, 11, 26),
        'application_end_date': datetime.date(2026, 12, 16),
        'exam_date': None,
        'max_age': 33,
        'min_age': 18,
        'salary_min': Decimal('26000'),
        'salary_max': None,
        'application_fee': Decimal('100'),
        'application_link': 'https://ojas.gujarat.gov.in',
        'meta_description': (
            'Gujarat Police Lokrakshak 2026 (GPRB/202627/1): 12,752 constable and jail sepoy posts for 12th pass. '
            'Apply on OJAS by 16 Dec 2026.'
        ),
        'eligibility': (
            'Education: Higher Secondary (Class 12) pass from the Gujarat Secondary and Higher Secondary Education '
            'Board, or an equivalent qualification recognised by the Government. Candidates also need basic '
            'computer knowledge and a working knowledge of Gujarati, Hindi or both, as the recruitment rules require.\n\n'
            'Age on 16 December 2026: 18 to 33 years (born between 16 December 1993 and 16 December 2008). Upper '
            'age relaxation: 5 years for General category women, 5 years for reserved category men, 10 years for '
            'reserved category women (maximum age 45), a further 5 years for sportspersons (maximum 45), and for '
            'ex-servicemen their length of service plus 3 years. Reservation and age relaxation apply only to SC, '
            'ST, SEBC and EWS candidates originally from Gujarat, with certificates issued by the Gujarat Government '
            'by 16 December 2026.\n\n'
            'Minimum physical standards: men - height 165 cm (162 cm for Scheduled Tribe candidates originally from '
            'Gujarat), chest 79 cm unexpanded and 84 cm expanded, with at least 5 cm expansion; women - height 155 cm '
            '(150 cm for Scheduled Tribe candidates originally from Gujarat). Candidates with defects such as knock '
            'knee, flat feet, squint eye, varicose veins or colour blindness are treated as unfit (colour blindness '
            'does not apply to jail sepoy posts).'
        ),
        'description': (
            'The Gujarat Police Recruitment Board has published Advertisement No. GPRB/202627/1 for direct '
            'recruitment to the Lokrakshak cadre of the Gujarat State Police (Class III). There are 12,752 posts:\n'
            'Unarmed Police Constable: 8,233 (2,717 reserved for women).\n'
            'Armed Police Constable: 1,132 (374 for women).\n'
            'Armed Police Constable (SRPF), men only: 3,107.\n'
            'Jail Sepoy (men): 251.\n'
            'Jail Sepoy (women/matron): 29.\n'
            'By category the total is General 5,214, EWS 1,271, SEBC 3,431, SC 890 and ST 1,946. Ten per cent of '
            'the posts are reserved for ex-servicemen under the rules, and the numbers may change.\n\n'
            'Selection has two stages. Stage 1 is a qualifying physical test: a 5,000 metre run in 25 minutes for '
            'men, 1,600 metres in 9 minutes 30 seconds for women, and 2,400 metres in 12 minutes 30 seconds for '
            'ex-servicemen, followed by measurement of height and chest. Stage 2 is an objective MCQ test of 200 '
            'questions and 200 marks in 3 hours. Part A (80 marks) covers reasoning and data interpretation (30), '
            'quantitative aptitude (30) and comprehension in Gujarati (20). Part B (120 marks) covers the '
            'Constitution of India (30), current affairs, science and technology and general knowledge (40), and '
            'the history, cultural heritage and geography of Gujarat and India (50). Candidates need at least 40% '
            'in each part separately. A wrong answer, or a question left with no option marked, costs 0.25 marks; '
            'choosing option E ("not attempted") costs nothing. The merit list is drawn from the total out of 200.\n\n'
            'Pay: appointments are on a five-year contract at a fixed monthly pay of Rs 26,000; after satisfactory '
            'service the candidate is appointed to the regular pay scale of the post. Selected candidates '
            'must obtain a light or heavy motor vehicle driving licence during the contract (within two years of appointment for SRPF).\n\n'
            'Fee: Rs 100 plus bank charges for General category candidates, paid online by 19 December 2026. EWS, '
            'SC, ST, SEBC and ex-servicemen candidates pay no fee.\n\n'
            'Important dates: apply online on ojas.gujarat.gov.in from 2 pm on 26 November 2026 to 11:59 pm on '
            '16 December 2026; fee payment closes at 11:59 pm on 19 December 2026. Dates for the physical test, '
            'written test and document verification will be announced on gprb.gujarat.gov.in and '
            'ojas.gujarat.gov.in.'
        ),
    },
    {
        'source': (
            'Gujarat Police Recruitment Board, Advt GPRB/202627/4 (PSI Cadre), detailed instructions PDF '
            'from ojas.gujarat.gov.in'
        ),
        'slug': 'gujarat-police-psi-jailer-gprb-202627-4',
        'summary_hi': (
            'पद: कुल 241 – निहत्थे पुलिस सब इंस्पेक्टर (PSI) 225 (महिलाओं के लिए 74) और जेलर ग्रुप-2 (महिला) 16 (विज्ञापन GPRB/202627/4)\n'
            'योग्यता: किसी मान्यता प्राप्त विश्वविद्यालय से स्नातक\n'
            'आयु (16 दिसंबर 2026 को): अधिकतम 35 वर्ष; सामान्य वर्ग की महिलाओं को 5, आरक्षित वर्ग के पुरुषों को 5 और आरक्षित वर्ग की महिलाओं को 10 वर्ष की छूट (अधिकतम 45)\n'
            'शारीरिक मानक: पुरुष ऊँचाई 165 सेमी (गुजरात के ST 162 सेमी), सीना 79–84 सेमी; महिला ऊँचाई 155 सेमी (गुजरात की ST 150 सेमी)\n'
            'चयन: पहले दौड़ – पुरुष 5,000 मीटर 25 मिनट में, महिला 1,600 मीटर 9 मिनट 30 सेकंड में; फिर 300 अंकों की लिखित मुख्य परीक्षा (सामान्य अध्ययन 200 अंक और गुजराती-अंग्रेज़ी भाषा 100 अंक)\n'
            'वेतन: 5 वर्ष तक ₹49,600 प्रति माह निश्चित वेतन, फिर नियमित वेतनमान\n'
            'शुल्क: सामान्य वर्ग ₹100 (19 दिसंबर तक); EWS, SC, ST, SEBC व पूर्व सैनिक निःशुल्क\n'
            'अंतिम तिथि: 16 दिसंबर 2026, रात 11:59 बजे (ojas.gujarat.gov.in)'
        ),
        'location': ('Bungalow No. G-12, near Sarita Udyan, Sector 9', 'Gandhinagar', 'Gujarat', '382007'),
        'qualification': 'graduate',
        'state': 'Gujarat',
        'title': 'Gujarat Police PSI and Jailer Group-2 Recruitment 2026: 241 Posts, GPRB/202627/4',
        'organization': 'gujarat-police-recruitment-board',
        'category': 'police',
        'vacancies': 241,
        'application_start_date': datetime.date(2026, 11, 26),
        'application_end_date': datetime.date(2026, 12, 16),
        'exam_date': None,
        'max_age': 35,
        'min_age': None,
        'salary_min': Decimal('49600'),
        'salary_max': None,
        'application_fee': Decimal('100'),
        'application_link': 'https://ojas.gujarat.gov.in',
        'meta_description': (
            'Gujarat Police PSI 2026 (GPRB/202627/4): 225 Unarmed PSI and 16 Jailer Group-2 (women) posts for '
            'graduates. Apply on OJAS by 16 Dec 2026.'
        ),
        'eligibility': (
            'Education: a bachelor\'s degree from a university established or incorporated by a Central or State '
            'Act, or an institution deemed to be a university under section 3 of the UGC Act, 1956, or an '
            'equivalent qualification recognised by the Government.\n\n'
            'Age: not more than 35 years on 16 December 2026 (born on or after 16 December 1991). Upper age '
            'relaxation: 5 years for General category women, 5 years for reserved category men, 10 years for '
            'reserved category women (maximum 45), a further 5 years for sportspersons (maximum 45), a further 3 '
            'years for serving constables, head constables and ASIs of the State Police (maximum 45), and for '
            'ex-servicemen their length of service plus 3 years. Reservation applies only to SC, ST, SEBC and EWS '
            'candidates originally from Gujarat.\n\n'
            'Minimum physical standards: men - height 165 cm (162 cm for Scheduled Tribe candidates originally from '
            'Gujarat), chest 79 cm unexpanded and 84 cm expanded, with at least 5 cm expansion; women - height 155 cm '
            '(150 cm for Scheduled Tribe candidates originally from Gujarat). Physical defects such as knock knee, '
            'flat feet, squint eye, varicose veins and colour blindness make a candidate unfit.'
        ),
        'description': (
            'The Gujarat Police Recruitment Board has published Advertisement No. GPRB/202627/4 for the PSI cadre. '
            'There are 241 posts:\n'
            'Unarmed Police Sub Inspector (men and women): 225 (General 95, EWS 22, SEBC 60, SC 15, ST 33), of which '
            '74 are reserved for women.\n'
            'Jailer Group-2 (women): 16 (General 7, EWS 2, SEBC 4, SC 1, ST 2).\n'
            'Ten per cent of the posts are reserved for ex-servicemen under the rules, and the numbers may change.\n\n'
            'Selection: Stage 1 is a qualifying physical test - a 5,000 metre run in 25 minutes for men, 1,600 '
            'metres in 9 minutes 30 seconds for women and 2,400 metres in 12 minutes 30 seconds for ex-servicemen - '
            'followed by measurement of height and chest. Stage 2 is a written main exam of 300 marks:\n'
            'Paper 1, General Studies (MCQ), 200 marks, 3 hours. Part A (100): reasoning and data interpretation '
            '50, quantitative aptitude 50. Part B (100): Constitution of India and public administration 25; '
            'history, geography and cultural heritage 25; current affairs and general knowledge 25; environment, '
            'science and technology and economics 25. At least 40% is needed in each part, and a wrong or blank '
            'answer costs 0.25 marks (option E, "not attempted", costs nothing).\n'
            'Paper 2, Gujarati and English Language Skill (descriptive), 100 marks, 3 hours: Gujarati essay of 350 '
            'words (30), precis, comprehension, report and letter writing (10 each); English precis and '
            'comprehension (10 each) and translation from Gujarati to English (10). The qualifying mark is 40%. '
            'Paper 2 is evaluated only for about twenty times as many top Paper 1 qualifiers as there are vacancies.\n\n'
            'Pay: selected candidates serve a five-year contract on a fixed monthly pay of Rs 49,600, then move to '
            'the regular pay scale of the post after satisfactory service and training. They must obtain a light or '
            'heavy motor vehicle driving licence during the contract period.\n\n'
            'Fee: Rs 100 plus bank charges for General category candidates, paid online by 19 December 2026. EWS, '
            'SC, ST, SEBC and ex-servicemen candidates pay no fee.\n\n'
            'Important dates: apply online on ojas.gujarat.gov.in from 2 pm on 26 November 2026 to 11:59 pm on '
            '16 December 2026; fee payment closes on 19 December 2026. Physical and written test dates will be '
            'announced on gprb.gujarat.gov.in and ojas.gujarat.gov.in.'
        ),
    },
    {
        'source': (
            'BHEL Advt. 02/2026, Engineer/Executive Trainee 2027 Recruitment, detailed advertisement PDF '
            'from careers.bhel.in'
        ),
        'slug': 'bhel-engineer-executive-trainee-2027-advt-02-2026',
        'summary_hi': (
            'पद: इंजीनियर/एग्ज़ीक्यूटिव ट्रेनी कुल 200 – मैकेनिकल 80, इलेक्ट्रिकल 30, इलेक्ट्रॉनिक्स 25, सिविल 15, HR 20, फाइनेंस 20, IT/CS 10 (विज्ञापन 02/2026)\n'
            'योग्यता: इंजीनियर ट्रेनी के लिए संबंधित शाखा में B.E./B.Tech; फाइनेंस के लिए CA या CMA; HR के लिए स्नातक (60%) और HR में दो वर्षीय PG (55%)\n'
            'आयु (1 नवंबर 2026 को): इंजीनियर ट्रेनी 27 वर्ष (दो वर्षीय PG वालों के लिए 29), फाइनेंस व HR 29 वर्ष; SC/ST 5, OBC (NCL) 3 वर्ष की छूट\n'
            'वेतन: एक वर्ष प्रशिक्षण में मूल वेतन ₹50,000, फिर ₹60,000 (₹60,000–1,80,000)\n'
            'चयन: कंप्यूटर आधारित परीक्षा (27 जनवरी 2027) और साक्षात्कार; अंतिम मेरिट में CBE 75% और साक्षात्कार 25%\n'
            'शुल्क: सामान्य, EWS, OBC ₹1,072; SC, ST, दिव्यांग व पूर्व सैनिक ₹472\n'
            'अंतिम तिथि: 28 दिसंबर 2026 (careers.bhel.in)'
        ),
        'location': ('BHEL House, Siri Fort', 'New Delhi', 'Delhi', '110049'),
        'qualification': 'graduate',
        'title': 'BHEL Engineer and Executive Trainee 2027 Recruitment: 200 Posts, Advt 02/2026',
        'organization': 'bhel',
        'category': 'engineering',
        'vacancies': 200,
        'application_start_date': datetime.date(2026, 11, 25),
        'application_end_date': datetime.date(2026, 12, 28),
        'exam_date': datetime.date(2027, 1, 27),
        'max_age': 27,
        'min_age': None,
        'salary_min': Decimal('50000'),
        'salary_max': Decimal('180000'),
        'application_fee': Decimal('1072'),
        'application_link': 'https://careers.bhel.in',
        'meta_description': (
            'BHEL Engineer and Executive Trainee 2027 (Advt 02/2026): 200 posts for B.E./B.Tech, CA/CMA and HR. '
            'Apply by 28 Dec 2026; CBE on 27 Jan 2027.'
        ),
        'eligibility': (
            'Engineer Trainee (Mechanical, Electrical, Electronics, Civil, IT/CS): a full-time bachelor\'s degree '
            'in engineering or technology, or a five-year integrated master\'s or dual degree, in the discipline '
            'from a recognised Indian university or institute. BHEL also accepts the allied branches listed in the '
            'advertisement for each discipline.\n'
            'Executive Trainee (Finance): CA or CMA qualified from ICAI or the Institute of Cost Accountants of India.\n'
            'Executive Trainee (HR): a full-time regular bachelor\'s degree with at least 60% aggregate, plus a '
            'two-year full-time PG degree or diploma in HR, personnel management, industrial relations, social work '
            'or MBA with at least 55%; social work and MBA holders need a specialisation in personnel management, '
            'labour welfare or HRM in the final year.\n'
            'Final-year students may apply but must show proof of passing at document verification.\n\n'
            'Upper age on 1 November 2026: 27 years for Engineer Trainees (born on or after 1 November 1999), or 29 '
            'with a two-year full-time PG in engineering or management; 29 years for Finance and HR (born on or '
            'after 1 November 1997). Relaxation: SC/ST 5 years, OBC (NCL) 3 years, PwBD 10/13/15 years (General/'
            'OBC/SC-ST), ex-servicemen as per Government rules, and 5 years for those domiciled in Jammu and Kashmir '
            'from 1 January 1980 to 31 December 1989. BHEL employees already selected as ET, ST or artisan, or '
            'serving probation, cannot apply.'
        ),
        'description': (
            'Bharat Heavy Electricals Limited has advertised 200 Engineer/Executive Trainee posts (Advt. 02/2026) '
            'for 2027. The discipline-wise break-up (tentative) is:\n'
            'Mechanical: 80. Electrical: 30. Electronics: 25. Civil: 15. HR: 20 (also used to fill Welfare Officer '
            'positions). Finance: 20. IT/CS: 10 (posted in Delhi).\n'
            'By category: UR 82, EWS 20, OBC 55, SC 29, ST 14; 8 posts are identified for persons with '
            'disabilities. Postings are at BHEL manufacturing units (such as Trichy, Ranipet, Vizag, Bangalore, '
            'Hyderabad, Bhopal, Haridwar and Jhansi) and power sector sites, and selected trainees must serve at '
            'the allotted place for at least 10 years.\n\n'
            'Selection: a computer based examination (CBE), bilingual in Hindi and English except the English '
            'section, followed by an interview for those shortlisted at 1:5 in each category. The minimum CBE mark '
            'is 40% for UR and EWS and 30% for OBC (NCL), SC and ST, with relaxation for PwBD candidates. Final '
            'merit gives 75% weight to the CBE score and 25% to the interview. The ET and Supervisor Trainee exams '
            'for the same discipline are on the same day, so candidates should apply for only one of them.\n\n'
            'Pay: one year of training on a basic pay of Rs 50,000 in the scale Rs 50,000-1,60,000; after training, '
            'absorption as Engineer or Executive in the scale Rs 60,000-1,80,000 with basic pay of Rs 60,000. BHEL '
            'gives the approximate CTC as Rs 12 lakh a year. A service bond of 3 years after training applies, with '
            'liquidated damages of Rs 5,00,000.\n\n'
            'Fee: UR, EWS and OBC - Rs 600 exam fee plus Rs 400 processing fee plus GST (Rs 1,072); SC, ST, PwBD '
            'and ex-servicemen - processing fee only (Rs 472).\n\n'
            'Important dates (tentative): apply online on careers.bhel.in from 10 am on 25 November 2026 to 11:45 '
            'pm on 28 December 2026; computer based exam on 27 January 2027.'
        ),
    },
    {
        'source': (
            'BHEL Advt. 03/2026, Supervisor Trainee 2027 Recruitment, detailed advertisement PDF from '
            'careers.bhel.in'
        ),
        'slug': 'bhel-supervisor-trainee-2027-advt-03-2026',
        'summary_hi': (
            'पद: सुपरवाइज़र ट्रेनी कुल 215 – मैकेनिकल 103, इलेक्ट्रिकल 30, इलेक्ट्रॉनिक्स 11, सिविल 26, HR 20, फाइनेंस 25 (विज्ञापन 03/2026)\n'
            'योग्यता: इंजीनियरिंग पदों के लिए संबंधित शाखा में पूर्णकालिक डिप्लोमा; HR के लिए BBA/BSW/BBM/BBS/BMS; फाइनेंस के लिए B.Com – सभी में कम से कम 65% (SC/ST 60%)\n'
            'आयु (1 नवंबर 2026 को): अधिकतम 27 वर्ष; SC/ST 5, OBC (NCL) 3 वर्ष की छूट\n'
            'वेतन: एक वर्ष प्रशिक्षण में मूल वेतन ₹32,000, फिर सुपरवाइज़र के रूप में ₹33,500 (₹33,500–1,20,000)\n'
            'चयन: कंप्यूटर आधारित परीक्षा (27 जनवरी 2027), फिर दस्तावेज़ सत्यापन; साक्षात्कार नहीं, मेरिट केवल CBE अंकों से\n'
            'शुल्क: सामान्य, EWS, OBC ₹1,072; SC, ST, दिव्यांग व पूर्व सैनिक ₹472\n'
            'अंतिम तिथि: 28 दिसंबर 2026 (careers.bhel.in)'
        ),
        'location': ('BHEL House, Siri Fort', 'New Delhi', 'Delhi', '110049'),
        'title': 'BHEL Supervisor Trainee 2027 Recruitment: 215 Posts for Diploma, BBA and B.Com',
        'organization': 'bhel',
        'category': 'engineering',
        'vacancies': 215,
        'application_start_date': datetime.date(2026, 11, 25),
        'application_end_date': datetime.date(2026, 12, 28),
        'exam_date': datetime.date(2027, 1, 27),
        'max_age': 27,
        'min_age': None,
        'salary_min': Decimal('32000'),
        'salary_max': Decimal('120000'),
        'application_fee': Decimal('1072'),
        'application_link': 'https://careers.bhel.in',
        'meta_description': (
            'BHEL Supervisor Trainee 2027 (Advt 03/2026): 215 posts for engineering diploma, BBA/BSW and B.Com '
            'holders with 65%. Apply by 28 Dec 2026.'
        ),
        'eligibility': (
            'Supervisor Trainee (Mechanical, Electrical, Civil, Electronics): a full-time regular diploma in '
            'engineering in the discipline from a recognised Indian university or institute.\n'
            'Supervisor Trainee (HR): a full-time regular bachelor\'s degree in business administration, social '
            'work or business management, or BBS or BMS.\n'
            'Supervisor Trainee (Finance): a full-time regular bachelor\'s degree in commerce.\n'
            'For all posts a minimum of 65% marks (or equivalent CGPA) in aggregate across all years or semesters '
            'is needed, relaxed to 60% for SC and ST candidates applying against reserved posts. Only full-time '
            'regular courses count. Final-year students may apply but must show proof of passing at document '
            'verification.\n\n'
            'Upper age on 1 November 2026: 27 years (born on or after 1 November 1999). Relaxation: SC/ST 5 years, '
            'OBC (NCL) 3 years, PwBD 10/13/15 years (General/OBC/SC-ST), ex-servicemen as per Government rules, and '
            '5 years for those domiciled in Jammu and Kashmir from 1 January 1980 to 31 December 1989.'
        ),
        'description': (
            'Bharat Heavy Electricals Limited has advertised 215 Supervisor Trainee posts (Advt. 03/2026) for 2027. '
            'The discipline-wise break-up (tentative) is:\n'
            'Mechanical: 103. Electrical: 30. Electronics: 11. Civil: 26. HR: 20. Finance: 25.\n'
            'By category: UR 102, EWS 16, OBC 54, SC 33, ST 10; 12 posts are identified for persons with '
            'disabilities and 29 for ex-servicemen. Some posts are earmarked for dependants of deceased BHEL '
            'employees on compassionate grounds. Selected trainees must serve at the allotted unit or power sector '
            'site for at least 10 years.\n\n'
            'Selection: Stage I is a computer based examination (CBE). The minimum mark is 40% for UR and EWS and '
            '30% for OBC (NCL), SC and ST, with relaxation for PwBD and ex-servicemen. Candidates are shortlisted '
            'for Stage II, document verification, at 1:3 in order of merit. Document verification is qualifying '
            'only; final merit is based on the CBE score alone. There is no interview. The ST and Engineer/Executive '
            'Trainee exams for the same discipline are on the same day.\n\n'
            'Pay: one year of training on a basic pay of Rs 32,000 in the scale Rs 32,000-1,00,000; after training, '
            'absorption as Supervisor in the scale Rs 33,500-1,20,000 with basic pay of Rs 33,500. BHEL gives the '
            'approximate CTC as Rs 7.5 lakh a year. A service bond of 3 years after training applies, with '
            'liquidated damages of Rs 3,00,000.\n\n'
            'Fee: UR, EWS and OBC - Rs 600 exam fee plus Rs 400 processing fee plus GST (Rs 1,072); SC, ST, PwBD '
            'and ex-servicemen - processing fee only (Rs 472).\n\n'
            'Important dates (tentative): apply online on careers.bhel.in from 10 am on 25 November 2026 to 11:45 '
            'pm on 28 December 2026; computer based exam on 27 January 2027.'
        ),
    },
    {
        'source': (
            'RBI Services Board Advt. No. RBISB/DA/03/2026-27 (Grade \'A\' DR General, CSG cadre, PY 2026), '
            'official PDF from opportunities.rbi.org.in'
        ),
        'slug': 'rbi-grade-a-general-csg-py-2026',
        'summary_hi': (
            "पद: ग्रेड 'A' अधिकारी (सामान्य) कुल 40 – UR 17, EWS 4, OBC 10, SC 6, ST 3 (विज्ञापन RBISB/DA/03/2026-27)\n"
            'योग्यता: किसी भी विषय में स्नातक, कम से कम 55% अंक (SC, ST, दिव्यांग 45%), या किसी भी विषय में स्नातकोत्तर\n'
            'आयु (1 दिसंबर 2026 को): 21–28 वर्ष (जन्म 2 दिसंबर 1998 से 1 दिसंबर 2005 के बीच); SC/ST 5, OBC 3 वर्ष की छूट\n'
            'प्रयास: सामान्य और EWS के लिए अधिकतम 6 प्रयास\n'
            'वेतन: प्रारंभिक मूल वेतन ₹62,500 (₹62,500–1,26,100); प्रारंभिक सकल लगभग ₹1,33,730 प्रति माह (HRA के बिना)\n'
            'चयन: 200 अंकों की ऑनलाइन परीक्षा (18 जनवरी 2027) और 40 अंकों का पर्सनल इंटरैक्शन; पेपर-I में गलत उत्तर पर 1/3 अंक कटेगा\n'
            'शुल्क: सामान्य, OBC, EWS ₹850 + GST; SC, ST, दिव्यांग ₹100 + GST\n'
            'अंतिम तिथि: 24 दिसंबर 2026, शाम 6 बजे (opportunities.rbi.org.in)'
        ),
        'location': ('Shahid Bhagat Singh Marg, Fort', 'Mumbai', 'Maharashtra', '400001'),
        'qualification': 'graduate',
        'title': 'RBI Grade A General Officer 2026 Recruitment: 40 Posts, Advt RBISB/DA/03/2026-27',
        'organization': 'rbi',
        'category': 'bank',
        'vacancies': 40,
        'application_start_date': datetime.date(2026, 12, 4),
        'application_end_date': datetime.date(2026, 12, 24),
        'exam_date': datetime.date(2027, 1, 18),
        'max_age': 28,
        'min_age': 21,
        'salary_min': Decimal('62500'),
        'salary_max': Decimal('126100'),
        'application_fee': Decimal('850'),
        'application_link': 'https://opportunities.rbi.org.in',
        'meta_description': (
            'RBI Grade A (General) 2026: 40 officer posts for graduates with 55%, age 21-28. Apply by 24 Dec 2026; '
            'online exam on 18 Jan 2027.'
        ),
        'eligibility': (
            'Education on 1 December 2026: a graduation degree in any discipline with at least 55% aggregate marks '
            '(45% for SC, ST and PwBD candidates applying against posts reserved for them), or a post-graduation '
            'degree in any discipline with a pass. The percentage is worked out over all semesters or years; '
            '54.99% counts as below 55%. Where a university gives no conversion rule, a CGPA of 6.25 on a 10-point '
            'scale equals 55%.\n\n'
            'Age on 1 December 2026: 21 to 28 years (born between 2 December 1998 and 1 December 2005, both days '
            'included). Upper age relaxation: SC/ST 5 years and OBC 3 years (where the post is reserved for them), '
            'PwBD 10 years (OBC 13, SC/ST 15), up to 5 years for eligible ex-servicemen and ECOs/SSCOs, and 5 years '
            'for retrenched bank and Government employees as described in the advertisement.\n\n'
            'Attempts: General and EWS candidates may take the exam at most six times; there is no limit for SC, ST, '
            'OBC and PwBD candidates where the post is reserved for them. Category certificates (OBC-NCL, EWS) must '
            'be dated on or before 24 December 2026.'
        ),
        'description': (
            'The Reserve Bank of India Services Board has advertised 40 posts of Officers in Grade \'A\' (Direct '
            'Recruit) (General) in the Combined Seniority Group cadre for Panel Year 2026 (Advt. No. RBISB/DA/03/'
            '2026-27). By category: UR 17, EWS 4, OBC 10, SC 6, ST 3; within these, one post each is identified for '
            'PwBD categories B and C.\n\n'
            'Selection (out of 240 marks): an online exam of 200 marks on 18 January 2027, then a personal '
            'interaction of 40 marks.\n'
            'Paper I (objective, 170 marks): Reasoning 50 questions / 50 marks / 45 minutes; Quantitative Aptitude '
            'including data analysis and interpretation 50 / 50 / 45 minutes; English Language 20 / 20 / 15 '
            'minutes; General Awareness 50 / 50 / 30 minutes. One third of the marks for a question is deducted for '
            'each wrong answer.\n'
            'Paper II (descriptive English, typed on a keyboard, 30 marks, 45 minutes): two short essays of 10 marks '
            'each and one precis of 10 marks.\n'
            'Papers are set in Hindi and English except the English tests. There are sectional and aggregate '
            'cut-offs in Paper I; Paper II is marked only for candidates up to 15 times the vacancies in each '
            'category, and up to 3 times the vacancies are called to the personal interaction, which has two group '
            'activities (a structured group discussion and a case study, 10 marks each) and an interview of 20 '
            'marks. Final merit adds Paper I, Paper II and the personal interaction.\n\n'
            'Pay: starting basic pay of Rs 62,500 a month in the scale Rs 62,500-1,26,100, with initial gross '
            'monthly emoluments of about Rs 1,33,730 (without HRA). HRA of 15% of pay is paid if the Bank does not '
            'provide quarters. Appointment is on probation for two years, and new joiners are covered by NPS and '
            'gratuity.\n\n'
            'Fee: Rs 850 plus 18% GST for General, OBC and EWS candidates; Rs 100 plus GST (intimation charges) for '
            'SC, ST and PwBD candidates; nil for eligible RBI staff. The Bank also offers free six-day online '
            'pre-exam training for SC, ST, OBC and PwBD candidates.\n\n'
            'Important dates: apply online and pay the fee from 4 December 2026 to 6 pm on 24 December 2026; online '
            'exam on 18 January 2027. The advertisement is on rbi.org.in and opportunities.rbi.org.in.'
        ),
    },
    {
        'source': (
            'NHPC Advt. No. NH/Talent Acquisition/07/2026 (Trainee Engineer Civil, Electrical, Mechanical '
            'through GATE 2025/2026), official PDF from nhpcindia.com'
        ),
        'slug': 'nhpc-trainee-engineer-civil-electrical-mech-gate',
        'watch_words': 'Talent Acquisition/07/2026',
        'summary_hi': (
            'पद: ट्रेनी इंजीनियर कुल 205 – सिविल 64, इलेक्ट्रिकल 76 (NHPC) व 12 (NHDC), मैकेनिकल 48 (NHPC) व 5 (NHDC) (विज्ञापन 07/2026)\n'
            'योग्यता: सिविल, इलेक्ट्रिकल या मैकेनिकल में पूर्णकालिक B.E./B.Tech/B.Sc (Engg) 60% अंकों के साथ (SC, ST, दिव्यांग 50%) और GATE 2025 या 2026 का वैध स्कोर (CE, EE या ME पेपर)\n'
            'आयु (26 दिसंबर 2026 को): अधिकतम 30 वर्ष; SC/ST 5, OBC (NCL) 3 वर्ष की छूट\n'
            'वेतन: E2 ग्रेड, ₹50,000–1,60,000 (IDA)\n'
            'चयन: GATE अंकों से शॉर्टलिस्ट, फिर ग्रुप डिस्कशन और साक्षात्कार; अंतिम अंक में GATE 75%, GD 5%, साक्षात्कार 20%\n'
            'ध्यान दें: NHPC और NHDC दोनों के लिए अलग-अलग आवेदन, अलग शुल्क और अलग ईमेल ID\n'
            'शुल्क: सामान्य, EWS, OBC ₹708; SC, ST, दिव्यांग, महिला व पूर्व सैनिक निःशुल्क\n'
            'अंतिम तिथि: 26 दिसंबर 2026, शाम 5 बजे (nhpcindia.com)'
        ),
        'location': ('NHPC Office Complex, Sector 33', 'Faridabad', 'Haryana', '121003'),
        'qualification': 'graduate',
        'title': 'NHPC Trainee Engineer Recruitment 2026 via GATE: 205 Civil, Electrical, Mech Posts',
        'organization': 'nhpc',
        'category': 'engineering',
        'vacancies': 205,
        'application_start_date': datetime.date(2026, 11, 27),
        'application_end_date': datetime.date(2026, 12, 26),
        'exam_date': None,
        'max_age': 30,
        'min_age': None,
        'salary_min': Decimal('50000'),
        'salary_max': Decimal('160000'),
        'application_fee': Decimal('708'),
        'application_link': 'https://www.nhpcindia.com',
        'meta_description': (
            'NHPC Trainee Engineer 2026 (Advt 07/2026): 205 Civil, Electrical and Mechanical posts in NHPC and NHDC '
            'through GATE 2025/2026. Apply by 26 Dec.'
        ),
        'eligibility': (
            'Education: a full-time regular B.E., B.Tech or B.Sc (Engineering) from a recognised AICTE-approved '
            'Indian university or institute, or AMIE (enrolled up to 31 May 2013), with at least 60% marks or '
            'equivalent grade (50% for SC, ST and PwBD). Only these branches are accepted: Civil; Electrical '
            '(Electrical, Electrical and Electronics, Power Systems and High Voltage, Power Engineering); Mechanical '
            '(Mechanical, Production, Thermal, Mechanical and Automation).\n\n'
            'GATE: a valid score in GATE 2025 or GATE 2026 in the matching paper - Civil (CE), Electrical (EE) or '
            'Mechanical (ME). If you took both, enter your better score; it cannot be changed later. Final-year '
            'students are not eligible.\n\n'
            'Age: at most 30 years on 26 December 2026. Relaxation: SC/ST 5 years, OBC (NCL) 3 years, PwBD 10/13/15 '
            'years (General/OBC/SC-ST), ex-servicemen as per Government rules, and 5 years for those domiciled in '
            'Jammu and Kashmir from 1 January 1980 to 31 December 1989. Only Indian nationals may apply.'
        ),
        'description': (
            'NHPC Limited, the Navratna hydropower company, has advertised Trainee Engineer posts through GATE '
            '(Advt. No. NH/Talent Acquisition/07/2026), for itself and for its joint venture NHDC Limited:\n'
            'Trainee Engineer (Civil), NHPC: 64 (UR 20, EWS 12, OBC 19, SC 8, ST 5).\n'
            'Trainee Engineer (Electrical), NHPC: 76 (UR 37, EWS 14, OBC 14, SC 7, ST 4); NHDC: 12.\n'
            'Trainee Engineer (Mechanical), NHPC: 48 (UR 25, EWS 16, OBC 4, SC 2, ST 1); NHDC: 5.\n'
            'That makes 205 posts, with 8 more identified for persons with benchmark disabilities. To be considered '
            'for both NHPC and NHDC in Electrical or Mechanical you must submit two separate applications, each '
            'with its own fee; NHPC\'s notice of 4 December 2026 adds that each must use a different email ID '
            '(the same phone number is allowed).\n\n'
            'Selection: candidates are shortlisted on their normalised GATE marks out of 100 (up to five times the '
            'vacancies) for a group discussion and personal interview, and may also take a psychometric '
            'assessment. Final score: GATE 75%, group discussion 5%, interview 20%. The combined GD and interview '
            'score must be at least 40% (UR, OBC, EWS) or 30% (SC, ST, PwBD). Ties go to the older candidate.\n\n'
            'Pay: E2 grade, Rs 50,000-3%-1,60,000 (IDA), during one year of training and then as Engineer on one '
            'year of probation; NHPC puts total annual emoluments for a new joiner at about Rs 16 to 17 lakh. '
            'Postings can be at projects, power stations and offices anywhere in India or abroad. A service bond '
            'for four years (including training) of Rs 4,00,000 plus GST (Rs 2,00,000 plus GST for SC, ST and PwBD) '
            'applies.\n\n'
            'Fee: Rs 600 plus taxes (Rs 708) for UR, EWS and OBC (NCL). SC, ST, PwBD, women and ex-servicemen pay '
            'no fee.\n\n'
            'Important dates: apply online at nhpcindia.com (Career) from 10 am on 27 November 2026 to 5 pm on 26 '
            'December 2026.'
        ),
    },
    {
        'source': (
            'NHPC Advt. No. NH/Talent Acquisition/09/2026 (E&C, Environment, IT, Geology, Geophysicist '
            'through GATE 2026), official PDF from nhpcindia.com'
        ),
        'slug': 'nhpc-trainee-ec-env-it-geology-gate-2026',
        'watch_words': 'Talent Acquisition/09/2026',
        'summary_hi': (
            'पद: कुल 45 – E&C 11, पर्यावरण 10, IT 13, भूविज्ञान (Geology) 7, भूभौतिकी (Geophysicist) 4 (विज्ञापन 09/2026)\n'
            'योग्यता: संबंधित शाखा में B.E./B.Tech, MCA या M.Sc/M.Tech (60% अंक) और GATE 2026 का वैध स्कोर (EC, ES, CS या GG पेपर); अंतिम वर्ष के छात्र पात्र नहीं\n'
            'आयु (26 दिसंबर 2026 को): अधिकतम 30 वर्ष; SC/ST 5, OBC (NCL) 3 वर्ष की छूट\n'
            'वेतन: E2 ग्रेड, ₹50,000–1,60,000 (IDA)\n'
            'चयन: GATE 2026 अंकों से शॉर्टलिस्ट, फिर ग्रुप डिस्कशन और साक्षात्कार; अंतिम अंक में GATE 75%, GD 5%, साक्षात्कार 20%\n'
            'शुल्क: सामान्य, EWS, OBC ₹708; SC, ST, दिव्यांग, महिला व पूर्व सैनिक निःशुल्क\n'
            'अंतिम तिथि: 26 दिसंबर 2026, शाम 5 बजे (nhpcindia.com)'
        ),
        'location': ('NHPC Office Complex, Sector 33', 'Faridabad', 'Haryana', '121003'),
        'qualification': 'graduate',
        'title': 'NHPC Trainee E&C, IT, Environment, Geology Recruitment 2026 via GATE: 45 Posts',
        'organization': 'nhpc',
        'category': 'engineering',
        'vacancies': 45,
        'application_start_date': datetime.date(2026, 11, 27),
        'application_end_date': datetime.date(2026, 12, 26),
        'exam_date': None,
        'max_age': 30,
        'min_age': None,
        'salary_min': Decimal('50000'),
        'salary_max': Decimal('160000'),
        'application_fee': Decimal('708'),
        'application_link': 'https://www.nhpcindia.com',
        'meta_description': (
            'NHPC Trainee 2026 (Advt 09/2026): 45 E&C, Environment, IT, Geology and Geophysicist posts through GATE '
            '2026. Apply by 26 Dec 2026.'
        ),
        'eligibility': (
            'Education (full-time regular, from a recognised AICTE-approved Indian university or institute):\n'
            'E&C: B.E., B.Tech or B.Sc (Engg) in Electronics and Communication, Electronics, Electronics and '
            'Telecommunication, Electronics and Power, Power Electronics, Electronics and Instrumentation, or '
            'Instrumentation and Control; or AMIE (enrolled up to 31 May 2013) with at least 60%.\n'
            'Environment: B.E./B.Tech in Environmental Engineering or M.Sc in Environmental Science, with at least '
            '60% (MSW or MBA Rural Management desirable).\n'
            'IT: B.E., B.Tech or B.Sc (Engg) in Information Technology, Computer Science or Computer Engineering, '
            'or MCA, with at least 60%.\n'
            'Geology: M.Sc Geology or M.Tech Applied Geology (with Geology plus Maths or Physics at graduation), '
            'with at least 60% in the master\'s degree.\n'
            'Geophysicist: M.Tech or M.Sc (Tech) in Applied, Exploration or General Geophysics, with at least 60% in '
            'the master\'s degree.\n'
            'Only the listed branches are accepted.\n\n'
            'GATE 2026 (no other year): EC for E&C, ES for Environment, CS for IT, and GG for Geology and '
            'Geophysicist. Final-year students are not eligible.\n\n'
            'Age: at most 30 years on 26 December 2026, with relaxation of 5 years for SC/ST, 3 for OBC (NCL), '
            '10/13/15 for PwBD, as per rules for ex-servicemen, and 5 years for those domiciled in Jammu and Kashmir '
            'from 1980 to 1989.'
        ),
        'description': (
            'NHPC Limited has advertised Trainee Engineer and Trainee Officer posts in five disciplines through GATE '
            '2026 (Advt. No. NH/Talent Acquisition/09/2026):\n'
            'Trainee Engineer (E&C): 11 (UR 6, EWS 1, OBC 3, SC 1).\n'
            'Trainee Engineer/Officer (Environment): 10 (UR 4, EWS 1, OBC 3, SC 1, ST 1).\n'
            'Trainee Engineer/Officer (IT): 13 (UR 4, EWS 2, OBC 4, SC 2, ST 1).\n'
            'Trainee Officer (Geology): 7 (UR 4, EWS 1, OBC 1, SC 1).\n'
            'Trainee Officer (Geophysicist): 4 (UR 3, OBC 1).\n'
            'The total of 45 includes 6 backlog vacancies carried over from Advt. NH/Rectt./04/2023-24; one IT post '
            'and one Environment post are reserved for persons with benchmark disabilities.\n\n'
            'Selection: shortlisting on GATE 2026 marks out of 100 (up to five times the vacancies) for a group '
            'discussion and personal interview, possibly with a psychometric assessment. Final score: GATE 75%, '
            'group discussion 5%, interview 20%, and the combined GD and interview score must be at least 40% (UR, '
            'OBC, EWS) or 30% (SC, ST, PwBD).\n\n'
            'Pay: E2 grade, Rs 50,000-3%-1,60,000 (IDA), during one year of training and afterwards; NHPC puts total '
            'annual emoluments for a new joiner at about Rs 16 to 17 lakh. A four-year service bond of Rs 4,00,000 '
            'plus GST (Rs 2,00,000 plus GST for SC, ST and PwBD) applies.\n\n'
            'Fee: Rs 600 plus taxes (Rs 708) for UR, EWS and OBC (NCL). SC, ST, PwBD, women and ex-servicemen pay '
            'no fee.\n\n'
            'Important dates: apply online at nhpcindia.com from 10 am on 27 November 2026 to 5 pm on 26 December '
            '2026.'
        ),
    },
    {
        'source': (
            'NHPC Advt. No. NH/Talent Acquisition/08/2026 (Trainee Officer HR and PR through UGC NET June '
            '2026, Law through CLAT PG 2026), official PDF from nhpcindia.com'
        ),
        'slug': 'nhpc-trainee-officer-hr-pr-law-2026',
        'watch_words': 'Talent Acquisition/08/2026',
        'summary_hi': (
            'पद: ट्रेनी ऑफिसर कुल 44 – HR 25, PR 2, लॉ 12 (NHPC) व 2 (NHDC), और दिव्यांगों के लिए विशेष भर्ती में 3 (विज्ञापन 08/2026)\n'
            'योग्यता: HR व PR के लिए संबंधित विषय में दो वर्षीय PG (60%) और UGC NET जून 2026 का स्कोर; लॉ के लिए LLB (60%) और CLAT (PG) 2026 का स्कोर\n'
            'आयु (26 दिसंबर 2026 को): अधिकतम 30 वर्ष; SC/ST 5, OBC (NCL) 3 वर्ष की छूट\n'
            'वेतन: E2 ग्रेड, ₹50,000–1,60,000 (IDA)\n'
            'चयन: NET या CLAT अंकों से शॉर्टलिस्ट, फिर ग्रुप डिस्कशन और साक्षात्कार; अंतिम अंक में NET/CLAT 75%, GD 5%, साक्षात्कार 20%\n'
            'शुल्क: सामान्य, EWS, OBC ₹708; SC, ST, दिव्यांग, महिला व पूर्व सैनिक निःशुल्क\n'
            'अंतिम तिथि: 26 दिसंबर 2026, शाम 5 बजे (nhpcindia.com)'
        ),
        'location': ('NHPC Office Complex, Sector 33', 'Faridabad', 'Haryana', '121003'),
        'qualification': 'pg',
        'title': 'NHPC Trainee Officer HR, PR, Law Recruitment 2026 via UGC NET/CLAT PG: 44 Posts',
        'organization': 'nhpc',
        'category': '',
        'vacancies': 44,
        'application_start_date': datetime.date(2026, 11, 27),
        'application_end_date': datetime.date(2026, 12, 26),
        'exam_date': None,
        'max_age': 30,
        'min_age': None,
        'salary_min': Decimal('50000'),
        'salary_max': Decimal('160000'),
        'application_fee': Decimal('708'),
        'application_link': 'https://www.nhpcindia.com',
        'meta_description': (
            'NHPC Trainee Officer 2026 (Advt 08/2026): 44 HR, PR and Law posts through UGC NET June 2026 and CLAT '
            'PG 2026. Apply by 26 Dec 2026.'
        ),
        'eligibility': (
            'Trainee Officer (HR): a full-time two-year PG degree, diploma or programme in management with '
            'specialisation in HR, HRM, industrial relations or personnel management; or a two-year MSW in personnel '
            'management and industrial relations; or MHROD (MBA HRD); or a two-year MBA with HR as a major - with at '
            'least 60% marks. Score needed: UGC NET June 2026, subject code 55.\n'
            'Trainee Officer (PR): a full-time two-year PG degree or diploma in communication, mass communication, '
            'journalism or public relations with at least 60%. Score needed: UGC NET June 2026, subject code 63 (Mass '
            'Communication and Journalism).\n'
            'Trainee Officer (Law): a full-time professional law degree (3-year LLB or 5-year integrated course) '
            'recognised by the Bar Council of India with at least 60%. Score needed: CLAT (PG) 2026.\n'
            'Only the listed branches are accepted, and only June 2026 NET or '
            'CLAT PG 2026 scores count.\n\n'
            'Age: at most 30 years on 26 December 2026, with relaxation of 5 years for SC/ST, 3 for OBC (NCL), '
            '10/13/15 for PwBD, as per rules for ex-servicemen, and 5 years for those domiciled in Jammu and Kashmir '
            'from 1980 to 1989.'
        ),
        'description': (
            'NHPC Limited has advertised Trainee Officer posts in HR, PR and Law (Advt. No. NH/Talent Acquisition/'
            '08/2026), using UGC NET June 2026 scores for HR and PR and CLAT (PG) 2026 scores for Law:\n'
            'Trainee Officer (HR), NHPC: 25 (UR 14, EWS 2, OBC 7, SC 2).\n'
            'Trainee Officer (PR), NHPC: 2 (UR 1, SC 1).\n'
            'Trainee Officer (Law), NHPC: 12 (UR 6, EWS 1, OBC 1, SC 3, ST 1); NHDC: 2 (UR 1, OBC 1).\n'
            'Special recruitment drive for persons with benchmark disabilities: HR (NHPC) 2 and Law (NHDC) 1.\n'
            'That makes 44 posts. Candidates who want the Law post in both NHPC and NHDC must apply separately to '
            'each, with a different email ID for each application (NHPC notice of 4 December 2026).\n\n'
            'Selection: shortlisting by merit on the marks in the relevant UGC NET or CLAT PG paper (up to five times '
            'the vacancies) for a group discussion and personal interview, possibly with a psychometric assessment. '
            'Final score: NET or CLAT 75%, group discussion 5%, interview 20%; the combined GD and interview score '
            'must be at least 40% (UR, OBC, EWS) or 30% (SC, ST, PwBD).\n\n'
            'Pay: E2 grade, Rs 50,000-3%-1,60,000 (IDA), during one year of training and afterwards; NHPC puts total '
            'annual emoluments for a new joiner at about Rs 16 to 17 lakh. A four-year service bond of Rs 4,00,000 '
            'plus GST (Rs 2,00,000 plus GST for SC, ST and PwBD) applies.\n\n'
            'Fee: Rs 600 plus taxes (Rs 708) for UR, EWS and OBC (NCL). SC, ST, PwBD, women and ex-servicemen pay '
            'no fee.\n\n'
            'Important dates: apply online at nhpcindia.com from 10 am on 27 November 2026 to 5 pm on 26 December '
            '2026.'
        ),
    },
    {
        'source': (
            'Deendayal Port Authority Advertisement No. GA/PS/1736/2026/3663, detailed advertisement PDF from '
            'the Recruitment section of deendayalport.gov.in'
        ),
        'slug': 'deendayal-port-aee-atm-recruitment-2026',
        'summary_hi': (
            'पद: कुल 5 – सहायक कार्यपालक अभियंता (मैकेनिकल) 2, सहायक कार्यपालक अभियंता (सिविल) 2, सहायक यातायात प्रबंधक ग्रेड-I 1 (विज्ञापन GA/PS/1736/2026/3663)\n'
            'योग्यता: अभियंता पदों के लिए संबंधित शाखा (मैकेनिकल या सिविल) में इंजीनियरिंग डिग्री; यातायात प्रबंधक के लिए किसी भी विषय में स्नातक\n'
            'आयु (1 दिसंबर 2026 को): अधिकतम 30 वर्ष; OBC (NCL) पदों पर 3 वर्ष और दिव्यांग को 10 वर्ष की छूट\n'
            'वेतन: मूल वेतन ₹50,000 (₹50,000–1,60,000, IDA), साथ में DA, HRA व अन्य भत्ते\n'
            'चयन: 100 अंकों की 90 मिनट की ऑनलाइन परीक्षा (नेगेटिव मार्किंग नहीं), फिर साक्षात्कार और दस्तावेज़ सत्यापन\n'
            'शुल्क: ₹485 + GST; दिव्यांग और बंदरगाह कर्मचारियों के लिए ₹100 + GST\n'
            'अंतिम तिथि: 4 जनवरी 2027 (deendayalport.gov.in)'
        ),
        'state': 'Gujarat',
        'location': ('Deendayal Port Authority, New Kandla', 'Kandla', 'Gujarat', '370210'),
        'qualification': 'graduate',
        'title': 'Deendayal Port AEE, Traffic Manager Recruitment 2026: 5 Posts, Kandla (DPA)',
        'organization': 'deendayal-port-authority',
        'category': 'engineering',
        'vacancies': 5,
        'application_start_date': datetime.date(2026, 12, 5),
        'application_end_date': datetime.date(2027, 1, 4),
        'exam_date': None,
        'max_age': 30,
        'min_age': None,
        'salary_min': Decimal('50000'),
        'salary_max': Decimal('160000'),
        'application_fee': Decimal('485'),
        'application_link': 'https://www.deendayalport.gov.in',
        'meta_description': (
            'Deendayal Port (Kandla) recruitment 2026: Assistant Executive Engineer (Mech, Civil) and '
            'Assistant Traffic Manager, 5 posts. Apply by 4 Jan 2027.'
        ),
        'eligibility': (
            'Assistant Executive Engineer (Mechanical): a degree or equivalent in Mechanical Engineering from a '
            'recognised university or institution.\n'
            'Assistant Executive Engineer (Civil): a degree or equivalent in Civil Engineering from a recognised '
            'university or institution.\n'
            'Assistant Traffic Manager Grade I: a degree (any subject) from a recognised university.\n'
            'Two years of executive-level experience in the relevant field in an industrial, commercial or '
            'government undertaking is desirable for each post, not essential. Qualifications must be from a '
            'UGC-recognised university or AICTE-approved institute, and candidates must hold the mark sheet and '
            'degree by 1 December 2026.\n\n'
            'Upper age on 1 December 2026: 30 years. Relaxation: 3 years for OBC (NCL) candidates for the OBC '
            'post of Assistant Executive Engineer (Civil) and the Assistant Traffic Manager post; 10 years for '
            'PwBD candidates (in addition to the OBC relaxation); ex-servicemen as per Government rules; and up to '
            '55 years for employees of Major Port Authorities who have the required qualification and experience. '
            'The Mechanical posts are both unreserved, so no category relaxation applies there except for PwBD and '
            'ex-servicemen.'
        ),
        'description': (
            'Deendayal Port Authority (DPA), the major port at Kandla in Kutch, Gujarat, under the Ministry of '
            'Ports, Shipping and Waterways, has advertised five posts by direct recruitment (Advertisement No. '
            'GA/PS/1736/2026/3663):\n'
            'Assistant Executive Engineer (Mechanical): 2 posts, both UR.\n'
            'Assistant Executive Engineer (Civil): 2 posts, UR 1 and OBC (NCL) 1.\n'
            'Assistant Traffic Manager Grade I: 1 post, OBC (NCL).\n'
            'The advertisement lists the disability categories each post is suitable for, and says the numbers '
            'are provisional and may change. All three posts may involve outdoor work needing considerable '
            'physical effort.\n\n'
            'Selection: a 90-minute online objective test of 100 marks with no negative marking, in English or '
            'Hindi, then a personal interview for those shortlisted on merit, and document verification. For the '
            'two engineer posts the test has 50 questions on the post\'s technical subject plus reasoning (15), '
            'English (15), quantitative aptitude (10) and general awareness (10). The Traffic Manager test has 25 '
            'questions each on reasoning, English, quantitative aptitude and general awareness. Exam dates will be '
            'announced later on the DPA website, and call letters will be downloaded from there.\n\n'
            'Pay: basic pay of Rs 50,000 in the scale Rs 50,000-1,60,000 (IDA pattern), with industrial DA, HRA, '
            'cafeteria allowance, gratuity, NPS, group insurance, medical facilities for self and dependants, '
            'quarters and leave encashment as per DPA rules.\n\n'
            'Fee (non-refundable): Rs 485 plus GST for most candidates; Rs 100 plus GST (intimation charges only) '
            'for PwBD candidates and employees of DPA or other major ports. Bank charges are extra. SC/ST '
            'candidates can claim travel expenses using the form in Annexure I.\n\n'
            'Government and PSU employees must apply through proper channel or bring an NOC to the interview. Only '
            'one application per post is kept (the latest complete one).\n\n'
            'Important dates: apply online through the link on deendayalport.gov.in from 5 December 2026 to 4 '
            'January 2027 (fee payment in the same window).'
        ),
    },
    {
        'source': (
            'RCF Ltd Advertisement No. 15072026 (unionised category), revised detailed advertisement of 4 December '
            '2026 and corrigendum of 4 December 2026, from rcfltd.com HR > Recruitment'
        ),
        'slug': 'rcf-technician-trainee-equipment-attendant-2026',
        'watch_words': '15072026\nTechnician Trainee\nEquipment Attendant',
        'summary_hi': (
            'पद: कुल 56 – टेक्नीशियन ट्रेनी मैकेनिकल 11, इलेक्ट्रिकल 20, इंस्ट्रूमेंटेशन 9; इक्विपमेंट अटेंडेंट ग्रेड-II 16 (विज्ञापन 15072026; जूनियर फायरमैन के 25 पद रद्द)\n'
            'योग्यता: टेक्नीशियन के लिए संबंधित शाखा में तीन वर्षीय डिप्लोमा (55%, SC/ST 50%) और डिप्लोमा के बाद एक वर्ष की BOAT अप्रेंटिसशिप; इक्विपमेंट अटेंडेंट के लिए 10वीं पास, भारी वाहन ड्राइविंग लाइसेंस और 2 वर्ष का भारी वाहन चलाने का अनुभव\n'
            'आयु (1 फरवरी 2026 को): अधिकतम 30 वर्ष; OBC (NCL) 33, SC/ST 35 वर्ष\n'
            'वेतन: टेक्नीशियन ट्रेनी को 6 महीने ₹22,000 स्टाइपेंड, फिर ग्रेड A6 (₹22,000–60,000); इक्विपमेंट अटेंडेंट ग्रेड A3 (₹18,000–42,000)\n'
            'चयन: 100 प्रश्नों की 90 मिनट की ऑनलाइन परीक्षा (0.25 नेगेटिव मार्किंग), फिर दस्तावेज़ जाँच और कौशल परीक्षा; साक्षात्कार नहीं\n'
            'शुल्क: सामान्य, EWS, OBC ₹700 + बैंक शुल्क व GST; SC, ST, महिला, दिव्यांग व पूर्व सैनिक निःशुल्क\n'
            'अंतिम तिथि: 21 दिसंबर 2026, शाम 5 बजे (rcfltd.com)'
        ),
        'state': 'Maharashtra',
        'location': ('Administrative Building, Chembur', 'Mumbai', 'Maharashtra', '400074'),
        'qualification': '10th',
        'title': 'RCF Technician Trainee, Equipment Attendant Recruitment 2026: 56 Posts, Advt 15072026',
        'organization': 'rcf',
        'category': 'engineering',
        'vacancies': 56,
        'application_start_date': datetime.date(2026, 12, 5),
        'application_end_date': datetime.date(2026, 12, 21),
        'exam_date': None,
        'max_age': 30,
        'min_age': None,
        'salary_min': Decimal('22000'),
        'salary_max': Decimal('60000'),
        'application_fee': Decimal('700'),
        'application_link': 'https://www.rcfltd.com/hrrecruitment/recruitment-1',
        'update_date': datetime.date(2026, 12, 4),
        'update_note': (
            'RCF has cancelled the 25 Junior Fireman Grade II posts from this advertisement (corrigendum of 4 '
            'December 2026). The remaining 56 posts continue, and a revised detailed advertisement was issued.'
        ),
        'meta_description': (
            'Rashtriya Chemicals and Fertilizers (RCF) recruitment 2026: 56 Technician Trainee and Equipment '
            'Attendant posts. Apply by 21 Dec 2026.'
        ),
        'eligibility': (
            'Technician Trainee (Mechanical, Electrical or Instrumentation): a full-time three-year diploma in that '
            'branch (or an allied branch whose name starts with it) from a UGC/AICTE-recognised institution plus '
            'one-year BOAT apprenticeship training completed after the diploma; or a 3.5 or 4-year sandwich-pattern '
            'diploma; lateral entry to the second year after HSC (Science) is accepted. At least 55% in the last '
            'year or the average of the last two semesters (50% for SC/ST).\n'
            'Instrumentation only: a B.Sc (Physics) with Chemistry as a subject plus the NCVT Instrument Mechanic '
            '(Chemical Plant) trade passed after the degree, with 55% (50% for SC/ST), is also accepted.\n'
            'Equipment Attendant Grade II: SSC (10th) passed, a valid heavy motor vehicle driving licence (a '
            'learner licence is not accepted) and 2 years of experience driving heavy vehicles (training does not '
            'count).\n'
            'Ex-servicemen with an equivalent AICTE/MHRD-recognised qualification gained in service need not have a '
            'full-time course.\n\n'
            'Upper age on 1 February 2026 (the cut-off date the advertisement gives for qualification, age and '
            'experience): 30 years for UR, 33 for OBC (NCL) and 35 for SC/ST against reserved posts. PwBD: up to '
            '10 years (UR/EWS), 13 (OBC) or 15 (SC/ST). Ex-servicemen: military service plus 3 years; children and '
            'family members of victims of the 1984 riots: 5 more years.'
        ),
        'description': (
            'Rashtriya Chemicals and Fertilizers Limited (RCF), a Navratna central PSU with plants at Trombay '
            '(Chembur, Mumbai) and Thal (Raigad), is recruiting in the unionised (workman) category under '
            'Advertisement No. 15072026:\n'
            'Technician (Mechanical) Trainee: 11 (UR 5, SC 1, ST 1, OBC 3, EWS 1).\n'
            'Technician (Electrical) Trainee: 20 (UR 10, SC 2, ST 1, OBC 5, EWS 2).\n'
            'Technician (Instrumentation) Trainee: 9 (UR 4, SC 1, ST 2 backlog, OBC 2).\n'
            'Equipment Attendant Grade II: 16 (UR 8, SC 1, ST 1, OBC 5, EWS 1).\n'
            'Six ex-servicemen posts are included across these. Postings can be at Trombay, Thal or any project '
            'site, with rotating shifts including nights. The Technician jobs need high physical fitness; the '
            'Equipment Attendant operates pay loaders, dozers, fork lifts, dumpers and similar heavy equipment.\n\n'
            'Selection: a 90-minute online test of 100 questions (200 marks) with 0.25 negative marking: 80 '
            'questions on the qualifying course of the discipline and 20 on English, quantitative aptitude, '
            'reasoning and general awareness. The test is held in Mumbai and Nagpur in Marathi, Hindi and English. '
            'Candidates are shortlisted 1:7 for document scrutiny and a qualifying skill test; there is no '
            'interview. Documents must be uploaded with the online application, as no later chance is given.\n\n'
            'Pay: Technician Trainees get a stipend of Rs 22,000 a month for six months of training, with free '
            'shared hostel or quarters, then join as Technician Grade II (A6, Rs 22,000-60,000; gross about Rs '
            '49,080 a month). Equipment Attendant Grade II is grade A3 (Rs 18,000-42,000; gross about Rs 40,100 a '
            'month). Both get performance pay, free medical care, gratuity and provident fund.\n\n'
            'Fee: Rs 700 plus bank charges and GST for General, EWS and OBC (NCL). SC, ST, women, PwBD and '
            'ex-servicemen pay no fee. SC/ST candidates and outstation candidates called for the skill test get '
            'travel fare reimbursed as set out in the advertisement.\n\n'
            'Important dates: apply online on rcfltd.com (HR > Recruitment > Apply Online) from 5 pm on 5 '
            'December 2026 to 5 pm on 21 December 2026. The test date will be given on the admit card.'
        ),
    },
    {
        'source': 'UKSSSC Advt. No. 85/UKSSSC/2026 dated 25 Nov 2026 (official PDF on sssc.uk.gov.in, in Hindi)',
        'slug': 'uksssc-sub-inspector-200-posts-2026',
        'watch_words': 'वर्दीधारी उपनिरीक्षक\nUniformed Sub Inspector',
        'summary_hi': (
            'पद: उत्तराखण्ड पुलिस उप निरीक्षक नागरिक पुलिस 93, उप निरीक्षक अभिसूचना 19, प्लाटून कमाण्डर '
            'पीएसी/आईआरबी 81, अग्निशमन द्वितीय अधिकारी 5 और उप आबकारी निरीक्षक 2 (कुल 200 पद, विज्ञापन '
            'संख्या 85/2026)\n'
            'योग्यता: स्नातक; अग्निशमन द्वितीय अधिकारी के लिए विज्ञान में स्नातक; उप आबकारी निरीक्षक के लिए '
            'इण्टरमीडिएट\n'
            'आयु (01 जुलाई 2026 को): 21 से 35 वर्ष (उप आबकारी निरीक्षक 21 से 42 वर्ष); उत्तराखण्ड के SC, ST, '
            'OBC को 5 वर्ष की छूट\n'
            'वेतन: लेवल-7 (₹44,900–1,42,400); उप आबकारी निरीक्षक लेवल-5 (₹29,200–92,300)\n'
            'चयन: पहले शारीरिक मानक एवं शारीरिक दक्षता परीक्षा, फिर 200 अंकों की ऑफलाइन (OMR) लिखित परीक्षा; '
            'गलत उत्तर पर 1/4 अंक कटेगा\n'
            'दौड़ (उप निरीक्षक/प्लाटून कमाण्डर): पुरुष 5 किमी 32 मिनट में, महिला 2 किमी 15 मिनट में\n'
            'शुल्क: अनारक्षित व उत्तराखण्ड OBC ₹300; उत्तराखण्ड SC, ST, EWS ₹150; अनाथ निःशुल्क\n'
            'महत्वपूर्ण तिथियाँ: आवेदन 1 से 31 दिसम्बर 2026; संशोधन 4–6 जनवरी 2027; लिखित परीक्षा '
            '(संभावित) 18 अप्रैल 2027\n'
            'ध्यान दें: उत्तराखण्ड का मूल/स्थायी निवास प्रमाण-पत्र, उत्तराखण्ड के सेवायोजन कार्यालय में पंजीकरण, '
            'या 10वीं व 12वीं उत्तराखण्ड से उत्तीर्ण – इनमें से एक होना ज़रूरी है\n'
            'आवेदन: केवल sssc.uk.gov.in पर ऑनलाइन'
        ),
        'location': ('Thano Road, near Maharana Pratap Sports College, Raipur', 'Dehradun', 'Uttarakhand', '248008'),
        'qualification': 'graduate',
        'title': 'UKSSSC Sub Inspector Recruitment 2026: Uttarakhand Police SI, Platoon Commander, Fire Officer (200 Posts)',
        'organization': 'uksssc',
        'category': 'police',
        'state': 'Uttarakhand',
        'vacancies': 200,
        'application_start_date': datetime.date(2026, 12, 1),
        'application_end_date': datetime.date(2026, 12, 31),
        'exam_date': datetime.date(2027, 4, 18),
        'max_age': 35,
        'min_age': 21,
        'salary_min': Decimal('44900'),
        'salary_max': Decimal('142400'),
        'application_fee': Decimal('300'),
        'application_link': 'https://sssc.uk.gov.in',
        'meta_description': (
            'UKSSSC Sub Inspector recruitment 2026: 200 Uttarakhand Police SI, Platoon Commander, Fire Second '
            'Officer and Excise posts for graduates. Apply by 31 Dec 2026.'
        ),
        'eligibility': (
            'Sub Inspector (Civil Police and Intelligence) and Platoon Commander (PAC/IRB/SDRF): a graduation degree '
            'from a university established by law in India, or an equivalent qualification.\n'
            'Fire Second Officer: a graduation degree in science; a computer applications certificate of at least '
            '6 months from a recognised institution gets preference.\n'
            'Deputy Excise Inspector: Intermediate (12th) from the Uttarakhand board or an equivalent.\n'
            'Ex-servicemen need only Intermediate for the police and fire posts. Two years in the Territorial Army or '
            'an NCC B or C certificate gets preference.\n'
            'Candidates must meet one of these: registered at an employment office in Uttarakhand by the last date, '
            'or hold an Uttarakhand domicile/permanent residence certificate, or have passed high school and '
            'intermediate from recognised institutions in Uttarakhand (with exceptions in the advertisement for '
            'some serving employees and their families).\n\n'
            'Age on 1 July 2026: 21 to 35 years for the police and fire posts (born between 2 July 1991 and 1 July '
            '2005); 21 to 42 years for Deputy Excise Inspector (born between 2 July 1984 and 1 July 2005). '
            'Relaxation of 5 years for SC, ST and OBC of Uttarakhand and for dependants of Uttarakhand freedom '
            'fighters; ex-servicemen of Uttarakhand may deduct their military service, and qualify if the result is '
            'no more than 3 years above the limit. Reservation applies only to residents of Uttarakhand.\n\n'
            'Physical standards (Appendix 1(a)) for Sub Inspector and Platoon Commander: height for men 167.7 cm '
            '(General/SC/OBC), 160 cm (ST), 162.6 cm (hill areas); for women 152 cm (General/SC/OBC) and 147 cm '
            '(ST/hill areas). Men\'s chest 78.8 cm unexpanded and 83.8 cm expanded (76.5/81.5 cm for ST and hill '
            'candidates). Women must weigh at least 45 kg. Fire Second Officer has the same limits; '
            'for Deputy Excise Inspector see the appendix. Eyesight 6/6 and 6/9 without glasses; '
            'knock-knee, flat feet, varicose veins, colour blindness and similar defects disqualify.'
        ),
        'description': (
            'The Uttarakhand Subordinate Service Selection Commission (UKSSSC) has advertised 200 uniformed Sub '
            'Inspector level (Group C) posts by direct recruitment under Advertisement No. 85/UKSSSC/2026:\n'
            'Sub Inspector, Civil Police (men and women): 93 posts (UR 52, SC 11, ST 8, OBC 13, EWS 9; 27 for '
            'Uttarakhand women).\n'
            'Sub Inspector, Intelligence (men and women): 19 posts (UR 15, EWS 4; 5 for Uttarakhand women).\n'
            'Platoon Commander (men), PAC/IRB/SDRF: 81 posts (UR 43, SC 14, ST 3, OBC 12, EWS 9).\n'
            'Fire Second Officer: 5 posts (UR 2, SC 2, OBC 1).\n'
            'Deputy Excise Inspector (Excise Department): 2 posts (UR).\n'
            'The police and fire posts are in pay level 7 (Rs 44,900-1,42,400), permanent and pensionable under the '
            'contributory scheme; Deputy Excise Inspector is level 5 (Rs 29,200-92,300).\n\n'
            'Selection in two stages: first the physical standard and physical efficiency test under the 2025 '
            'Uniformed Sub Inspector rules (amended 2026), then a 200-mark objective offline (OMR) written exam '
            'on subjects related to the post\'s qualification, with 1/4 negative marking. The syllabus will be '
            'published separately. Minimum qualifying marks in the written exam: 45% for UR, EWS and OBC, 35% for SC '
            'and ST. The final merit list is based on the written exam.\n\n'
            'Physical efficiency test for Sub Inspector and Platoon Commander (all events must be passed): men run 5 '
            'km in 32 minutes, throw a cricket ball 50 m, long jump 13 feet and do 5 chin-ups; women run 2 km in 15 '
            'minutes, throw 20 m, long jump 8 feet and finish a 25 m x 4 shuttle race in 30 seconds. Fire Second '
            'Officer candidates instead carry a 65 kg (men) or 45 kg (women) weight 90 m in 1 minute. Hill-area '
            'and ST candidates must upload their certificates to claim the lower physical standards. Our police '
            'physical test guide explains how to prepare.\n\n'
            'Selected police and fire candidates sign a bond to serve at least 5 years from the start of training, '
            'or repay training costs and stipend.\n\n'
            'Fee: Rs 300 for UR and Uttarakhand OBC; Rs 150 for Uttarakhand SC, ST and EWS; no fee for orphans. '
            'Pay online by card, net banking or UPI. Registration uses Aadhaar, and the high school certificate and '
            'both sides of the Aadhaar card must be uploaded; the photo is taken live by camera.\n\n'
            'Important dates: apply online on sssc.uk.gov.in from 1 December 2026 to 31 December 2026; correct '
            'the form from 4 to 6 January 2027; written exam (tentative) 18 April 2027. Admit cards are only on the '
            'Commission\'s website.'
        ),
    },
    {
        'source': 'UKSSSC Advt. No. 86/UKSSSC/2026 dated 30 Nov 2026 (official PDF on sssc.uk.gov.in, in Hindi)',
        'slug': 'uksssc-draftsman-surveyor-cartographer-186-posts',
        'summary_hi': (
            'पद: प्रारूपकार (सिंचाई 48, लघु सिंचाई 5), सर्वेयर (वन) 31, मानचित्रकार (लोक निर्माण 29, ग्रामीण '
            'निर्माण 20, वन 17), मानचित्रक अधीनस्थ कृषि सेवा 10, तकनीकी प्रबन्धक (वन विकास निगम) 4, '
            'ड्राफ्ट्समैन (UPCL 19, ब्रिडकुल 3) – कुल 186 पद (विज्ञापन संख्या 86/2026)\n'
            'योग्यता: पद के अनुसार सिविल इंजीनियरिंग डिप्लोमा, सर्वेक्षण डिप्लोमा, या नक्शानवीसी/ड्राफ्ट्समैन '
            'प्रमाण-पत्र (ITI/NCVT सहित); ब्रिडकुल ड्राफ्ट्समैन के लिए 2 वर्ष का अनुभव भी\n'
            'आयु (01 जुलाई 2026 को): अधिकांश पदों के लिए 18 से 42 वर्ष; प्रारूपकार (सिंचाई), तकनीकी प्रबन्धक '
            'और ड्राफ्ट्समैन (ब्रिडकुल) के लिए 21 से 42 वर्ष; उत्तराखण्ड के SC, ST, OBC को 5 वर्ष और दिव्यांग '
            'को 10 वर्ष की छूट\n'
            'वेतन: अधिकांश पद लेवल-6 (₹35,400–1,12,400); तकनीकी प्रबन्धक लेवल-5; UPCL व ब्रिडकुल '
            'ड्राफ्ट्समैन लेवल-4\n'
            'चयन: 100 अंकों की 2 घंटे की ऑफलाइन (OMR) लिखित परीक्षा; गलत उत्तर पर 1/4 अंक कटेगा\n'
            'शुल्क: अनारक्षित व उत्तराखण्ड OBC ₹300; उत्तराखण्ड SC, ST, EWS व दिव्यांग ₹150; अनाथ निःशुल्क\n'
            'महत्वपूर्ण तिथियाँ: आवेदन 8 दिसम्बर 2026 से 7 जनवरी 2027; संशोधन 11–13 जनवरी 2027; लिखित '
            'परीक्षा (संभावित) 2 मई 2027\n'
            'आवेदन: sssc.uk.gov.in पर ऑनलाइन, आधार नंबर से पंजीकरण'
        ),
        'location': ('Thano Road, near Maharana Pratap Sports College, Raipur', 'Dehradun', 'Uttarakhand', '248008'),
        'qualification': '10th',
        'title': 'UKSSSC Draftsman, Surveyor, Cartographer Recruitment 2026: 186 Posts (Advt 86/2026)',
        'organization': 'uksssc',
        'category': 'engineering',
        'state': 'Uttarakhand',
        'vacancies': 186,
        'application_start_date': datetime.date(2026, 12, 8),
        'application_end_date': datetime.date(2027, 1, 7),
        'exam_date': datetime.date(2027, 5, 2),
        'max_age': 42,
        'min_age': 18,
        'salary_min': Decimal('25500'),
        'salary_max': Decimal('112400'),
        'application_fee': Decimal('300'),
        'application_link': 'https://sssc.uk.gov.in',
        'meta_description': (
            'UKSSSC Draftsman, Surveyor and Cartographer recruitment 2026: 186 Group C posts for civil diploma '
            'and draftsman ITI holders. Apply by 7 Jan 2027.'
        ),
        'eligibility': (
            'Draftsman (Irrigation, 48): any one of a three-year civil engineering diploma (Uttarakhand Board of '
            'Technical Education or another recognised institution), or a draftsmanship (naksha-navisi) '
            'certificate from the Uttarakhand board, Roorkee University, BHU (3 years), AMU (2.5 years) or the '
            'NCVT/ITI.\n'
            'Surveyor (Forest, 31): a diploma of at least 2 years in surveying, or a civil engineering diploma.\n'
            'Cartographer (PWD 29, Rural Works 20, Forest 17): PWD - high school plus a cartographer diploma from a '
            'polytechnic, ITI or university; Rural Works - NCVT certificate in Draughtsman (Civil); Forest - a '
            'cartography certificate or civil engineering diploma.\n'
            'Cartographer, Subordinate Agriculture Service Grade 2 (10): high school plus a cartography or '
            'draftsmanship certificate (Roorkee, Uttarakhand board, BHU, AMU, NCVT) or a civil engineering diploma.\n'
            'Draftsman (Minor Irrigation, 5): high school plus a draftsman certificate from the Uttarakhand '
            'technical education board or equivalent.\n'
            'Technical Manager (Uttarakhand Forest Development Corporation, 4): a cartography certificate or civil '
            'engineering diploma.\n'
            'Draftsman (UPCL power corporation, 19): a draftsmanship certificate or civil engineering diploma from '
            'the institutions listed in the advertisement, or an ITI draftsman certificate.\n'
            'Draftsman (BRIDCUL, 3): a diploma or certificate in engineering draftsman course plus 2 years of '
            'experience after qualifying.\n'
            'Knowledge of Hindi in Devanagari is required for several posts. Candidates must be registered at an '
            'Uttarakhand employment office, or hold Uttarakhand domicile, or have passed high school and '
            'intermediate in Uttarakhand.\n\n'
            'Age on 1 July 2026: 18 to 42 years for most posts (born between 2 July 1984 and 1 July 2008); 21 to 42 '
            'years for Draftsman (Irrigation), Technical Manager and Draftsman (BRIDCUL). Relaxation: 5 years for '
            'SC, ST and OBC of Uttarakhand and for dependants of Uttarakhand freedom fighters, 10 years for '
            'Uttarakhand divyang candidates; ex-servicemen may deduct military service (result within 3 years of '
            'the limit).'
        ),
        'description': (
            'The Uttarakhand Subordinate Service Selection Commission (UKSSSC) has advertised 186 Group C technical '
            'posts in Uttarakhand departments under Advertisement No. 86/UKSSSC/2026:\n'
            'Draftsman, Irrigation Department: 48.\n'
            'Surveyor, Forest Department: 31.\n'
            'Cartographer, Public Works Department: 29.\n'
            'Cartographer, Rural Works Department: 20.\n'
            'Cartographer, Forest Department: 17.\n'
            'Cartographer, Subordinate Agriculture Service Grade 2: 10.\n'
            'Draftsman, Minor Irrigation Department: 5.\n'
            'Technical Manager, Uttarakhand Forest Development Corporation: 4.\n'
            'Draftsman, Uttarakhand Power Corporation (UPCL): 19.\n'
            'Draftsman, BRIDCUL: 3.\n'
            'Pay: the first seven posts are level 6 (Rs 35,400-1,12,400); Technical Manager level 5 (Rs '
            '29,200-92,300); UPCL Draftsman level 4 (Rs 27,200-86,100); BRIDCUL Draftsman level 4 (Rs 25,500-81,100). '
            'The category-wise split of each post, including posts for Uttarakhand women, ex-servicemen and '
            'divyang candidates, is in the advertisement.\n\n'
            'Selection: one offline (OMR) objective written exam of 100 marks in 2 hours, on subjects related to the '
            'qualification for the post, with 1/4 negative marking. Minimum marks: 45% for UR, EWS and OBC; 35% for '
            'SC and ST. The merit list is made on the written exam marks; the syllabus will be published '
            'separately.\n\n'
            'Fee: Rs 300 for UR and Uttarakhand OBC; Rs 150 for Uttarakhand SC, ST, EWS and divyang candidates; no '
            'fee for orphans. Registration uses Aadhaar; the high school certificate, both sides of the Aadhaar '
            'card and, for posts that need it, the experience certificate must be uploaded.\n\n'
            'Important dates: apply online on sssc.uk.gov.in from 8 December 2026 to 7 January 2027; correct the '
            'form from 11 to 13 January 2027; written exam (tentative) 2 May 2027.'
        ),
    },
    {
        'source': (
            'Bank of Baroda Advertisement No. BOB/HRM/REC/ADVT/2026/22 "Recruitment of Human Resource on Regular '
            'Basis for Various Departments" (online 08.12.2026 to 28.12.2026), official PDF from bankofbaroda.bank.in '
            '(Career > Current Opportunities)'
        ),
        'slug': 'bank-of-baroda-ai-engineer-company-secretary-2026',
        'summary_hi': (
            'पद: कुल 105 नियमित पद – मैनेजर AI इंजीनियर (MMG/S-II) 103, ऑफिसर कंपनी सचिवालय (JMG/S-I) 1, मैनेजर कंपनी सचिवालय (MMG/S-II) 1 (विज्ञापन BOB/HRM/REC/ADVT/2026/22)\n'
            'योग्यता (AI इंजीनियर): कंप्यूटर साइंस/IT/AI/डेटा साइंस/डेटा इंजीनियरिंग में पूर्णकालिक B.E./B.Tech/M.E./M.Tech या MCA, और AI/ML/डेटा साइंस आदि में कम से कम 3 वर्ष का अनुभव\n'
            'योग्यता (कंपनी सचिवालय): ICSI की एसोसिएट सदस्यता (ACS); ऑफिसर के लिए 2 वर्ष, मैनेजर के लिए 3 वर्ष का सूचीबद्ध बैंक/कंपनी में अनुभव\n'
            'आयु (1 दिसंबर 2026 को): AI इंजीनियर 23–33, ऑफिसर 24–36, मैनेजर 25–37 वर्ष; SC/ST 5, OBC (NCL) 3, दिव्यांग 10 वर्ष की छूट\n'
            'वेतन (मूल): JMG/S-I ₹48,480–85,920; MMG/S-II ₹64,820–93,960\n'
            'चयन: आवेदन जाँच, ऑनलाइन टेस्ट/साइकोमेट्रिक टेस्ट (यदि हो), फिर GD/साक्षात्कार; साक्षात्कार में न्यूनतम 60% (आरक्षित वर्ग 55%)\n'
            'शुल्क: सामान्य, EWS, OBC ₹850; SC, ST, दिव्यांग, पूर्व सैनिक और महिलाएँ ₹175 (GST सहित)\n'
            'अंतिम तिथि: 28 दिसंबर 2026 (bankofbaroda.bank.in > Career > Current Opportunities)'
        ),
        'location': ('Baroda Corporate Centre, Bandra Kurla Complex', 'Mumbai', 'Maharashtra', '400051'),
        'qualification': 'engineering',
        'title': 'Bank of Baroda AI Engineer and Company Secretariat Recruitment 2026 (105 Posts, Advt 2026/22)',
        'organization': 'bank-of-baroda',
        'category': 'bank',
        'vacancies': 105,
        'application_start_date': datetime.date(2026, 12, 8),
        'application_end_date': datetime.date(2026, 12, 28),
        'exam_date': None,
        'max_age': 37,
        'min_age': 23,
        'salary_min': Decimal('48480'),
        'salary_max': Decimal('93960'),
        'application_fee': Decimal('850'),
        'application_link': 'https://www.bankofbaroda.bank.in/career/current-opportunities',
        'meta_description': (
            'Bank of Baroda 2026: 103 Manager AI Engineer posts (B.Tech/MCA, 3 years AI/ML experience) and 2 '
            'Company Secretariat posts. Apply by 28 Dec 2026.'
        ),
        'eligibility': (
            'All conditions are counted on 1 December 2026. Apply for only one post; if you apply more than once, '
            'only your latest completed application is kept and the other fees are forfeited.\n\n'
            'Manager - AI Engineer (MMG/S-II, 103 posts): a full-time B.E., B.Tech., M.E. or M.Tech. in Computer '
            'Science, Information Technology, AI, Data Science or Data Engineering, or an MCA. An M.Tech. or MS in '
            'AI, Machine Learning, Data Science, Computer Vision or NLP, or a PG Diploma in AI and ML from an IIT, '
            'IISc, IIIT or NIT, is preferred. At least 3 years of work experience in AI, ML, Gen AI, data science, '
            'data or predictive analytics, NLP, content analysis, Python or another relevant field in IT or the '
            'banking and financial sector. Age 23 to 33.\n\n'
            'Officer in Company Secretariat (JMG/S-I, 1 post): Associate Member of the Institute of Company '
            'Secretaries of India (ACS); a graduate with LLB or ICWA is preferred. At least 2 years of experience in '
            'a listed bank or company. Age 24 to 36.\n\n'
            'Manager in Company Secretariat (MMG/S-II, 1 post): ACS, and at least 3 years of experience in a listed '
            'bank or company. Age 25 to 37.\n\n'
            'Experience rules: experience of less than six months in one organisation after qualifying is not '
            'counted (unless it is your current job), and clerical, teaching and training experience does not '
            'count. Upper age relaxation: SC/ST 5 years, OBC (non-creamy layer) 3 years, PwBD 10 years (OBC 13, '
            'SC/ST 15), and 5 years (OBC 8, SC/ST 10) for ex-servicemen and commissioned officers with 5 years of '
            'service, only where the post has a reserved roster point.'
        ),
        'description': (
            'Bank of Baroda has advertised 105 regular officer posts under Advertisement No. BOB/HRM/REC/ADVT/2026/'
            '22: 103 posts of Manager - AI Engineer in the Information Technology department, and one post each of '
            'Officer and Manager in the Company Secretariat department. These are permanent posts, not contract '
            'jobs, and selected candidates can be posted anywhere in India.\n\n'
            'AI Engineer vacancies by category: 85 new vacancies (UR 35, OBC 23, SC 13, EWS 8, ST 6) and 18 unfilled '
            'vacancies carried over from earlier recruitments (OBC 7, UR 5, SC 3, EWS 2, ST 1). Four posts are '
            'identified for persons with benchmark disabilities, one each for locomotor, hearing, visual and '
            'clause d&e disabilities. Both Company Secretariat posts are unreserved.\n\n'
            'Pay: the Bank gives the scales as JMG/S-I Rs 48,480 rising to Rs 85,920 and MMG/S-II Rs 64,820 rising '
            'to Rs 93,960 basic, plus allowances under the banking industry settlement and the Bank\'s own '
            'policies. Probation is 12 months. There is a service bond: you must serve at least 3 years or pay '
            'three months\' gross salary, capped at Rs 2 lakh for JMG/S-I and Rs 3 lakh for MMG/S-II.\n\n'
            'Selection: the Bank may use application scrutiny, an online test, a psychometric test or another '
            'test, followed by a group discussion and/or one or more interviews. If an online test is held, its '
            'structure and date will be put on the Bank\'s career page, and you need a minimum score in each '
            'section and in total to be called. The minimum in the interview is 60% for General and EWS and 55% '
            'for reserved categories. Where candidates tie at the cut-off, the older one ranks higher. The Bank '
            'says its shortlisting criteria are internal and that meeting the minimum eligibility does not '
            'guarantee an interview.\n\n'
            'Fee (non-refundable, including GST, plus payment gateway charges): Rs 850 for General, EWS and OBC; '
            'Rs 175 for SC, ST, PwBD, ex-servicemen and women.\n\n'
            'How to apply: online only, at bankofbaroda.bank.in under Career > Current Opportunities, from 8 '
            'December to 28 December 2026. Keep the email ID you give active, as call letters and interview dates '
            'are sent only by email.'
        ),
    },
    {
        'source': (
            'Bank of Baroda Advertisement No. BOB/HRM/REC/ADVT/2026/21 "Recruitment of Professionals on Fixed Term '
            'Engagement on Contractual Basis for Various Departments" (online 08.12.2026 to 28.12.2026), official '
            'PDF from bankofbaroda.bank.in (Career > Current Opportunities): position tables pp.1-6, reservation '
            'table (grand total 138), fee clause 4, remuneration clause 5, nature of employment clause 6, selection '
            'clause 9'
        ),
        'slug': 'bank-of-baroda-contract-professionals-2026',
        'summary_hi': (
            'पद: कुल 138 संविदा (कॉन्ट्रैक्ट) पद, 27 तरह के – डिजिटल बैंकिंग 106, AI इंजीनियर (AVP-I) 15, कैश मैनेजमेंट 9, सूचना सुरक्षा 5, HRMS डेवलपर 3 (विज्ञापन BOB/HRM/REC/ADVT/2026/21)\n'
            'प्रकृति: नियमित नौकरी नहीं; डिप्टी मैनेजर और AVP-I के लिए 5 वर्ष का अनुबंध (5 वर्ष तक बढ़ सकता है), डिप्टी वाइस प्रेसिडेंट के लिए 3 वर्ष (कुल 5 वर्ष तक)\n'
            'योग्यता: ज़्यादातर डिजिटल बैंकिंग पदों के लिए किसी भी विषय में स्नातक और बैंक/फिनटेक/पेमेंट्स में 3 वर्ष का अनुभव; तकनीकी पदों के लिए B.E./B.Tech/MCA\n'
            'आयु (1 दिसंबर 2026 को): पद के अनुसार 23 से 50 वर्ष, ज़्यादातर डिप्टी मैनेजर पदों के लिए 25–40; SC/ST 5, OBC (NCL) 3 वर्ष की छूट\n'
            'वेतन: तय नहीं; योग्यता, अनुभव, पिछले वेतन और बाज़ार के अनुसार बैंक तय करेगा\n'
            'चयन: आवेदन जाँच, ऑनलाइन/साइकोमेट्रिक टेस्ट (यदि हो), फिर साक्षात्कार; साक्षात्कार में न्यूनतम 60% (आरक्षित वर्ग 55%)\n'
            'शुल्क: सामान्य, EWS, OBC ₹850; SC, ST, दिव्यांग, पूर्व सैनिक और महिलाएँ ₹175 (GST सहित)\n'
            'अंतिम तिथि: 28 दिसंबर 2026 (bankofbaroda.bank.in > Career > Current Opportunities)'
        ),
        'location': ('Baroda Corporate Centre, Bandra Kurla Complex', 'Mumbai', 'Maharashtra', '400051'),
        'qualification': 'graduate',
        'title': 'Bank of Baroda Contract Recruitment 2026 (138 Posts: Digital Banking, AI, Cyber Security)',
        'organization': 'bank-of-baroda',
        'category': 'bank',
        'vacancies': 138,
        'application_start_date': datetime.date(2026, 12, 8),
        'application_end_date': datetime.date(2026, 12, 28),
        'exam_date': None,
        'max_age': 50,
        'min_age': 23,
        'salary_min': None,
        'salary_max': None,
        'application_fee': Decimal('850'),
        'application_link': 'https://www.bankofbaroda.bank.in/career/current-opportunities',
        'meta_description': (
            'Bank of Baroda 2026: 138 contract posts in digital banking, AI, cyber security and cash management for '
            'experienced graduates. Apply by 28 Dec 2026.'
        ),
        'eligibility': (
            'All conditions are counted on 1 December 2026, and each post has its own education, experience and '
            'age limits in the advertisement. Every post needs work experience; there is nothing here for '
            'freshers. Apply for one post only.\n\n'
            'Digital Banking Deputy Managers (most of the 106 posts): graduation in any discipline (a two-year MCA, '
            'MBA or M.Tech. is preferred for some) and usually at least 3 years of experience with a bank, merchant '
            'acquirer, card network or fintech in online payments, UPI, cards, digital sales, fraud prevention, '
            'merchant operations or a similar area. Debit Card Support needs 5 years. Age usually 25 to 40. The '
            'testing, project and product roles ask for a B.E., B.Tech. or MCA in computer science or IT, and some '
            'have a 25 to 35 or 26 to 36 age band.\n\n'
            'Assistant Vice President I - AI Engineer (15 posts): full-time B.E., B.Tech., M.E., M.Tech. in Computer '
            'Science, IT, AI, Data Science or Data Engineering, or MCA; at least 5 years of technical or IT '
            'experience in IT or banking, of which at least 2 years in AI, ML, Gen AI, data science, analytics, NLP or '
            'Python. Age 25 to 35.\n\n'
            'Assistant Vice President I - Acquisition and Relationship Manager, Cash Management (9 posts): '
            'graduation in any discipline and at least 3 years in cash management or related fields in banking and '
            'financial services. Age 23 to 35.\n\n'
            'Information Security (5 posts): B.E. or B.Tech. in computer science, IT or electronics branches, or MCA, '
            'M.Sc. or M.Tech. in computer science, IT or cyber security, with a set certification: CRISC for '
            'Cybersecurity Risk Analyst, OSCP for Threat Hunting Expert (both at least 5 years in information '
            'security, age 28 to 38), and CISSP, CISA or CISM for Deputy SOC Head (12 years in IT or security, 10 of '
            'them in security, age 35 to 45).\n\n'
            'Deputy Manager - PeopleSoft Technical Developer, HRMS (3 posts): full-time B.Tech., M.Tech. or MCA and '
            'at least 5 years of hands-on PeopleSoft HRMS/HCM technical work. Age 26 to 35.\n\n'
            'Upper age relaxation, where the post has a reserved roster point: SC/ST 5 years and OBC (non-creamy '
            'layer) 3 years, with further relaxation for persons with disabilities as set out in the advertisement.'
        ),
        'description': (
            'Bank of Baroda has advertised 138 posts of professionals on a fixed-term contract under Advertisement '
            'No. BOB/HRM/REC/ADVT/2026/21. These are contract jobs, not regular bank officer posts. If you want a '
            'permanent post, see the Bank\'s separate regular recruitment (Advt 2026/22) for AI Engineers and '
            'Company Secretariat officers.\n\n'
            'Posts by department: Digital Banking 106 across 21 roles, Information Technology 15 (Assistant Vice '
            'President I - AI Engineer), Baroda Cash Management Services 9, Information Security 5 and Human '
            'Resource Management 3. The biggest Digital Banking roles are Digital Sales (14), Digital Support (13), '
            'Debit Card Support (13), Merchant Acquiring Operations (10), New Age Mobile Banking App Product Manager '
            '(10) and ATM / Kiosk Business Unit Manager (7). There are also posts for digital fraud prevention, '
            'digital marketing platforms, payment aggregators, international digital payments, start-up and '
            'fintech engagement, testing, project management, ONDC, CBDC and mobile business apps, and two senior '
            'Deputy Vice President roles.\n\n'
            'By category, the 138 posts are UR 74, OBC 31, SC 15, EWS 13 and ST 5, with 3 identified for persons '
            'with disabilities. Some posts, including the 9 cash management posts, are vacancies left unfilled from '
            'earlier recruitments.\n\n'
            'Contract terms: Deputy Manager and Assistant Vice President I posts are for an initial 5 years, which '
            'the Bank may extend by up to another 5 years if your performance is satisfactory. Deputy Vice '
            'President posts are for 3 years, extendable a year at a time up to 5 years in all. The engagement ends '
            'on the expiry date unless extended, and in any case at age 60. You can be posted at any office or branch '
            'in India.\n\n'
            'Pay: there is no fixed scale. The Bank will offer pay based on your qualifications, experience, '
            'suitability, last drawn salary and the market rate for the role.\n\n'
            'Selection: application scrutiny, possibly an online test or psychometric test, and then an interview. '
            'The Bank shortlists by its own internal criteria, so meeting the minimum eligibility does not '
            'guarantee a call. The minimum in the interview is 60% for General and EWS candidates and 55% for '
            'reserved categories.\n\n'
            'Fee (non-refundable, including GST, plus payment gateway charges): Rs 850 for UR, EWS and OBC; Rs 175 '
            'for SC, ST, persons with disabilities, ex-servicemen and women.\n\n'
            'How to apply: online only at bankofbaroda.bank.in under Career > Current Opportunities, from 8 December '
            'to 28 December 2026. Keep your email ID active, because call letters and interview dates are sent only '
            'by email.'
        ),
    },
    {
        'source': (
            'Indian Navy advertisement "10+2 (B.Tech) Cadet Entry Scheme (Permanent Commission), Course Commencing '
            'Jul 2027" (opening 18 Dec 2026, last date 11 Jan 2027), official PDF 10+2_B.Tech_Jul_27_Notification.pdf '
            'from joinindiannavy.gov.in'
        ),
        'slug': 'indian-navy-10-2-btech-cadet-entry-jul-2027',
        'watch_words': 'B.Tech Cadet Entry\nB Tech Cadet Entry Scheme Jul 2027',
        'summary_hi': (
            'पद: 10+2 (B.Tech) कैडेट एंट्री, जुलाई 2027 कोर्स – कुल 60 (मैकेनिकल इंजीनियरिंग 30, इलेक्ट्रॉनिक्स एवं कम्युनिकेशन 30; महिलाओं के लिए अधिकतम 8)\n'
            'योग्यता: 12वीं में भौतिकी, रसायन और गणित (PCM) में कम से कम 70% और अंग्रेज़ी में 50% (10वीं या 12वीं में); JEE (Main) 2026 में शामिल होना ज़रूरी\n'
            'आयु: जन्म 2 जनवरी 2008 से 1 जुलाई 2010 के बीच; केवल अविवाहित पुरुष और महिलाएँ\n'
            'चयन: JEE (Main) 2026 की CRL रैंक से SSB के लिए शॉर्टलिस्ट, फिर SSB इंटरव्यू (मार्च 2027 से बेंगलुरु, भोपाल, कोलकाता, विशाखापत्तनम) और मेडिकल\n'
            'प्रशिक्षण: भारतीय नौसेना अकादमी, एझिमाला में 4 वर्ष का B.Tech, खर्च नौसेना देगी; डिग्री JNU से; फिर स्थायी कमीशन\n'
            'आवेदन: 18 दिसंबर 2026 से 11 जनवरी 2027 तक joinindiannavy.gov.in पर'
        ),
        'location': ('Indian Naval Academy, Ezhimala', 'Kannur', 'Kerala', '670310'),
        'qualification': '12th',
        'title': 'Indian Navy 10+2 B.Tech Cadet Entry July 2027: 60 Posts, Apply 18 Dec to 11 Jan',
        'organization': 'indian-navy',
        'category': 'defence',
        'vacancies': 60,
        'application_start_date': datetime.date(2026, 12, 18),
        'application_end_date': datetime.date(2027, 1, 11),
        'exam_date': None,
        'max_age': 19,
        'min_age': 16,
        'salary_min': None,
        'salary_max': None,
        'application_fee': Decimal('0'),
        'application_link': 'https://www.joinindiannavy.gov.in',
        'meta_description': (
            'Indian Navy 10+2 B.Tech Cadet Entry Jul 2027: 60 seats for 12th PCM (70%) with JEE Main 2026 rank. '
            'Free B.Tech at INA. Apply 18 Dec to 11 Jan 2027.'
        ),
        'eligibility': (
            'Who can apply: unmarried men and women who meet the Government of India nationality rules. Only '
            'unmarried candidates can be trained; a cadet who marries during training is discharged and must repay '
            'the full training cost.\n\n'
            'Age: born between 2 January 2008 and 1 July 2010 (both dates included).\n\n'
            'Education: passed Class 12 (10+2) or equivalent from a recognised board with at least 70% aggregate in '
            'Physics, Chemistry and Mathematics (PCM), and at least 50% in English in Class 10 or Class 12.\n\n'
            'JEE (Main): you must have appeared in JEE (Main) 2026 for B.E./B.Tech. You enter your Common Rank List '
            '(CRL) rank in the application, and the SSB call is based on that rank and the branch you choose.\n\n'
            'Medical: candidates recommended by the SSB take the medical exam for this entry. Those already declared '
            'medically fit for NDA/INA June 2027 need not repeat it. There is no relaxation in medical standards.'
        ),
        'description': (
            'The Indian Navy has invited applications for the 10+2 (B.Tech) Cadet Entry Scheme for the course '
            'starting in July 2027. Selected cadets do a four-year B.Tech at the Indian Naval Academy, Ezhimala, '
            'and then become Permanent Commissioned Officers in the Navy\'s technical branches.\n\n'
            'Seats: 60 in all, 30 in Mechanical Engineering and 30 in Electronics and Communication Engineering. '
            'Up to 8 seats can go to women, 4 in each branch. You choose one branch in the application, and the '
            'numbers may change with service needs. Apply only once; more than one application cancels your '
            'candidature.\n\n'
            'Selection: there is no written exam. Naval Headquarters will set separate cut-offs for each branch '
            'based on the JEE (Main) 2026 Common Rank List and call shortlisted candidates to the Services Selection '
            'Board (SSB) at Bengaluru, Bhopal, Kolkata or Visakhapatnam from March 2027, by email and SMS. The merit '
            'list is made from SSB marks and medical fitness, and joining depends on police and character '
            'verification and the vacancies. First-time SSB candidates get AC 3-tier rail fare.\n\n'
            'Training: the Navy pays the whole cost of the B.Tech, including books, and provides clothing and '
            'messing. The B.Tech degree is awarded by Jawaharlal Nehru University (JNU). Pay, allowances and leave '
            'after commissioning are explained on joinindiannavy.gov.in.\n\n'
            'How to apply: register and apply online at www.joinindiannavy.gov.in between 18 December 2026 and 11 '
            'January 2027. Keep scans of your date-of-birth proof, Class 10 and Class 12 mark sheets and a recent '
            'colour passport photo ready; an unreadable scan gets the application rejected, and it cannot be changed '
            'after you submit. Print the application and take it, with original documents, to the SSB. The Navy\'s '
            'officer entry helpline is 011 2405 1240.'
        ),
    },
    {
        'source': 'UPPBPB notice PRPB-B(Lipik Sanvarg)-01/2026 dated 17 Dec 2026 (36-page Hindi advertisement on uppbpb.gov.in)',
        'slug': 'up-police-si-confidential-asi-clerk-accounts-2026',
        'watch_words': 'Lipik Sanvarg\nउपनिरीक्षक (गोपनीय)\nसहायक उपनिरीक्षक (लिपिक)\nSub Inspector Confidential\nASI Clerk',
        'summary_hi': (
            'पद: उ0प्र0 पुलिस उपनिरीक्षक (गोपनीय) 29, सहायक उपनिरीक्षक (लिपिक) 104, सहायक उपनिरीक्षक (लेखा) 18 – कुल 151 पद\n'
            'वेतन: उपनिरीक्षक (गोपनीय) लेवल-6 (₹35,400–1,12,400); सहायक उपनिरीक्षक लेवल-5 (₹29,200–92,300)\n'
            'योग्यता: स्नातक (लेखा पद के लिए वाणिज्य स्नातक); हिंदी/अंग्रेजी टंकण; NIELIT "ओ" लेवल; गोपनीय पद के लिए हिंदी आशुलिपि 80 शब्द प्रति मिनट\n'
            'आयु (01 जुलाई 2026 को): 21 से 28 वर्ष; उ0प्र0 के आरक्षित वर्गों को 5 वर्ष की छूट\n'
            'चयन: 400 अंकों की ऑफलाइन OMR लिखित परीक्षा, फिर अभिलेख संवीक्षा, शारीरिक मानक परीक्षण और टंकण/आशुलिपि परीक्षा\n'
            'शुल्क: सामान्य/EWS/OBC ₹500; SC/ST ₹400\n'
            'आवेदन: 18 दिसंबर 2026 से 17 जनवरी 2027 तक uppbpb.gov.in पर; पहले OTR जरूरी'
        ),
        'location': ('Tulsi Ganga Complex, 19-C Vidhan Sabha Marg', 'Lucknow', 'Uttar Pradesh', '226001'),
        'qualification': 'graduate',
        'state': 'Uttar Pradesh',
        'title': 'UP Police SI Confidential, ASI Clerk and ASI Accounts Recruitment 2026 (151 Posts)',
        'organization': 'upprb',
        'category': 'police',
        'vacancies': 151,
        'application_start_date': datetime.date(2026, 12, 18),
        'application_end_date': datetime.date(2027, 1, 17),
        'exam_date': None,
        'max_age': 28,
        'min_age': 21,
        'salary_min': Decimal('29200'),
        'salary_max': Decimal('112400'),
        'application_fee': Decimal('500'),
        'application_link': 'https://uppbpb.gov.in',
        'meta_description': (
            'UP Police SI Confidential 29, ASI Clerk 104, ASI Accounts 18: 151 posts. Graduate with typing and O level. '
            'Apply 18 Dec 2026 to 17 Jan 2027.'
        ),
        'eligibility': (
            'Education: a graduate degree from a recognised university for SI (Confidential) and ASI (Clerk); a '
            'commerce degree, or a postgraduate diploma in accountancy, for ASI (Accounts). You must hold the '
            'qualification when you apply; candidates still appearing are not eligible.\n\n'
            'Typing and shorthand: SI (Confidential) and ASI (Clerk) need Hindi typing at 25 words a minute '
            '(Inscript keyboard, Unicode) and English typing at 30 words a minute; SI (Confidential) also needs Hindi '
            'shorthand at 80 words a minute; ASI (Accounts) needs Hindi typing at 15 words a minute. The board '
            'passes candidates at 85% accuracy.\n\n'
            'Computer: the NIELIT (formerly DOEACC) "O" level certificate, or a qualification the government '
            'treats as equivalent, is required for all three posts. Preference goes to candidates with a higher '
            'NIELIT certificate or a computer degree, a law degree, two years in the Territorial Army or an NCC "B" '
            'certificate.\n\n'
            'Age: 21 to 28 years on 1 July 2026, that is, born between 1 July 1998 and 1 July 2005 for General and '
            'EWS candidates. SC, ST and OBC candidates who are natives of Uttar Pradesh, and UP state government '
            'employees, get 5 years more (born from 1 July 1993). UP ex-servicemen get 3 years after deducting '
            'their service.\n\n'
            'Physical standards (checked, not scored): men need a height of 163 cm (156 cm for ST) and a chest of '
            '77-82 cm (75-80 cm for ST), with at least 5 cm expansion; women need 150 cm (145 cm for ST) and a '
            'weight of at least 40 kg. Both men and women can apply.'
        ),
        'description': (
            'The Uttar Pradesh Police Recruitment and Promotion Board (UPPRPB), Lucknow, has advertised 151 '
            'ministerial posts in UP Police under notice PRPB-B(Lipik Sanvarg)-01/2026 dated 17 December 2026: Sub '
            'Inspector (Confidential) 29 posts, Assistant Sub Inspector (Clerk) 104 posts and Assistant Sub '
            'Inspector (Accounts) 18 posts, all Group C.\n\n'
            'Posts by category: SI (Confidential) UR 14, EWS 2, OBC 7, SC 6. ASI (Clerk) UR 43, EWS 10, OBC 28, SC '
            '21, ST 2. ASI (Accounts) UR 10, EWS 1, OBC 4, SC 3.\n\n'
            'Pay: SI (Confidential) is in pay level 6 (Rs 35,400 to 1,12,400, grade pay 4200); the two ASI posts '
            'are in level 5 (Rs 29,200 to 92,300, grade pay 2800).\n\n'
            'How to apply: complete the One Time Registration (OTR) on uppbpb.gov.in first, then apply online '
            'from 18 December 2026 to 17 January 2027. The fee must be paid by 17 January, and 20 January 2027 is '
            'the last date for fee adjustment. Fee: Rs 500 for General, EWS and OBC candidates and Rs 400 for SC and '
            'ST candidates. Upload your educational and reservation certificates with the form, and give your '
            'order of preference for the posts carefully: it cannot be changed later, and posts are allotted on '
            'merit and that order.\n\n'
            'Written exam: a 400-mark offline OMR test of 200 objective questions in 2 hours 30 minutes, in four '
            'sections of 50 questions and 100 marks each: General Hindi and Computer Knowledge; General Knowledge '
            'and Current Affairs; Numerical and Mental Ability; and Mental Aptitude, Intelligence and Reasoning. '
            'You need at least 35% in each section and 40% overall. Questions other than General Hindi are in Hindi '
            'and English. If the exam runs in more than one shift, marks are normalised. The board publishes an '
            'answer key online and invites objections before the final key.\n\n'
            'After the written exam: successful candidates are called for document verification and the physical '
            'standards test, both qualifying, and the board will announce the computer typing and shorthand test '
            'procedure on its website. Selection follows the Uttar Pradesh Police Clerical, Accounts and '
            'Confidential Assistant Cadre Service Rules, 2015, as amended. Exam dates and admit cards will be '
            'posted on uppbpb.gov.in.'
        ),
    },
    {
        'source': 'UKSSSC Advt. No. 87/UKSSSC/2026 dated 1 Dec 2026, Graduate Level (Group C), 34-page Hindi PDF on sssc.uk.gov.in',
        'slug': 'uksssc-graduate-level-293-posts-advt-87-2026',
        'summary_hi': (
            'पद: स्नातक स्तरीय (समूह ग) कुल 293 पद – ग्राम पंचायत विकास अधिकारी 91, सुपरवाइजर 76, राजस्व उप निरीक्षक (पटवारी) 60, कार्यालय सहायक-तृतीय 30, सहायक समाज कल्याण अधिकारी 18 व अन्य (विज्ञापन 87/2026)\n'
            'योग्यता: स्नातक; पद के अनुसार अतिरिक्त योग्यता (जैसे हिंदी टंकण 4000 की-डिप्रेशन प्रति घंटा)\n'
            'आयु (01 जुलाई 2026 को): पटवारी 21–28, लेखपाल 21–35, अन्य पद 21–42 वर्ष; उत्तराखण्ड के SC/ST/OBC को 5 वर्ष की छूट\n'
            'वेतन: लेवल-2 से लेवल-7 (₹19,900 से ₹1,42,400), पद के अनुसार\n'
            'चयन: 100 अंकों की ऑफलाइन वस्तुनिष्ठ परीक्षा (2 घंटे, गलत उत्तर पर 1/4 अंक कटेगा); पटवारी/लेखपाल के लिए शारीरिक परीक्षा, कुछ पदों के लिए टंकण परीक्षा\n'
            'आवेदन: 11 दिसंबर 2026 से 10 जनवरी 2027 तक sssc.uk.gov.in पर; संशोधन 13 से 15 जनवरी 2027\n'
            'परीक्षा: संभावित 23 मई 2027'
        ),
        'location': ('Thano Road, near Maharana Pratap Sports College, Raipur', 'Dehradun', 'Uttarakhand', '248008'),
        'qualification': 'graduate',
        'title': 'UKSSSC Graduate Level Recruitment 2026 (293 Posts: Patwari, Lekhpal, VDO, Supervisor and More)',
        'organization': 'uksssc',
        'category': 'state-psc',
        'state': 'Uttarakhand',
        'vacancies': 293,
        'application_start_date': datetime.date(2026, 12, 11),
        'application_end_date': datetime.date(2027, 1, 10),
        'exam_date': datetime.date(2027, 5, 23),
        'max_age': 42,
        'min_age': 21,
        'salary_min': Decimal('19900'),
        'salary_max': Decimal('142400'),
        'application_fee': None,
        'application_link': 'https://sssc.uk.gov.in',
        'meta_description': (
            'UKSSSC Advt 87/2026: 293 graduate level posts incl. Patwari, Lekhpal, Gram Panchayat VDO, Supervisor. '
            'Apply 11 Dec 2026 to 10 Jan 2027.'
        ),
        'eligibility': (
            'Education: a graduate degree for every post, with extra requirements for some. Assistant Review '
            'Officer needs Hindi typing on a computer at 4,000 key depressions an hour (the Governor\'s Secretariat '
            'post also asks for a computer diploma or NIELIT O level), and some welfare posts need particular subjects '
            'in the degree. Check the exact qualification for your post in the advertisement.\n\n'
            'Age on 1 July 2026: Revenue Sub Inspector (Patwari) 21 to 28 (born 2 July 1998 to 1 July 2005); '
            'Revenue Sub Inspector (Lekhpal) 21 to 35 (born 2 July 1991 to 1 July 2005); all other posts 21 to 42 '
            '(born 2 July 1984 to 1 July 2005). SC, ST and OBC candidates of Uttarakhand get 5 years more and '
            'disabled candidates 10 years.\n\n'
            'Uttarakhand link: as for other Group C posts outside UKPSC, you need one of these: registration at '
            'an employment exchange in Uttarakhand by the last date, an Uttarakhand domicile or permanent residence '
            'certificate, or Class 10 and 12 passed from institutions in Uttarakhand. Preference goes to candidates '
            'with two years in the Territorial Army or an NCC B certificate.'
        ),
        'description': (
            'The Uttarakhand Subordinate Service Selection Commission (UKSSSC) has advertised 293 graduate-level '
            'Group C posts in various state departments under Advertisement No. 87/UKSSSC/2026, dated 1 December '
            '2026.\n\n'
            'Posts: Gram Panchayat Vikas Adhikari (Panchayati Raj, various districts) 91; Supervisor (Women '
            'Empowerment and Child Development) 76; Revenue Sub Inspector (Patwari) 60, in Chamoli 21, Bageshwar 21, '
            'Pithoragarh 8, Pauri 6 and Nainital 4; Office Assistant III 30 (UJVN Ltd 20, Power Transmission '
            'Corporation of Uttarakhand 10); Assistant Social Welfare Officer 18; Assistant Minority Welfare Officer '
            '4; Weaving Teacher 5 and Salesman 3 (Khadi and Village Industries Board); Hostel Superintendent 2; '
            'Revenue Sub Inspector (Lekhpal) 2 (Pauri and Nainital); and Assistant Review Officer 2 (Governor\'s '
            'Secretariat and the State Information Commission).\n\n'
            'Pay: from level 2 (Rs 19,900 to 63,200, Salesman) up to level 7 (Rs 44,900 to 1,42,400, Assistant '
            'Review Officer at the Governor\'s Secretariat). Most posts, including Patwari, Supervisor and Assistant '
            'Social Welfare Officer, are in level 5 (Rs 29,200 to 92,300); Gram Panchayat Vikas Adhikari and Office '
            'Assistant III are in level 4.\n\n'
            'How to apply: online on sssc.uk.gov.in from 11 December 2026 to 10 January 2027; corrections from 13 to '
            '15 January 2027. Register with your Aadhaar number and upload your high school certificate and both '
            'sides of your Aadhaar card to verify name and date of birth, plus your reservation certificates and, '
            'for posts with physical tests, the hill-area certificate if you claim a relaxation. Pay the fee online '
            'by card, net banking or UPI; the fee for each category is given in the advertisement.\n\n'
            'Selection: a 100-mark offline objective test of 2 hours on an OMR sheet, with a quarter mark deducted '
            'for each wrong answer. The commission gives the tentative exam date as 23 May 2027. UR, EWS and OBC '
            'candidates need 45% and SC and ST candidates 35% to qualify. Patwari and Lekhpal candidates who pass '
            'take a physical standards and efficiency test, and for Assistant Review Officer and Office Assistant III '
            'a qualifying typing test is held for four times the number of vacancies, chosen on written-test merit.'
        ),
    },
    {
        'source': (
            'GSSSB Advt No. 456/202627 (Technical Assistant, Class-3, Directorate of ICT and e-Governance, Science and '
            'Technology Department), 34-page detailed instructions from ojas.gujarat.gov.in (in Gujarati)'
        ),
        'slug': 'gsssb-technical-assistant-456-202627',
        'watch_words': 'Technical Assistant\n456/202627',
        'summary_hi': (
            'पद: टेक्निकल असिस्टेंट, वर्ग-3, कुल 25 (सामान्य 13, EWS 2, SEBC 6, SC 1, ST 3); निदेशक, ICT और ई-गवर्नेंस कार्यालय, विज्ञान एवं प्रौद्योगिकी विभाग, गुजरात (विज्ञापन 456/202627)\n'
            'योग्यता: IT, कंप्यूटर साइंस, कंप्यूटर इंजीनियरिंग, इलेक्ट्रॉनिक्स, इलेक्ट्रॉनिक्स एवं कम्युनिकेशन, कंप्यूटर टेक्नोलॉजी या ICT में B.E./B.Tech; या BCA; या MCA या M.Sc. (IT); साथ में गुजराती या हिंदी का ज्ञान और कंप्यूटर का बुनियादी ज्ञान\n'
            'आयु (30 दिसंबर 2026 को): 18–37 वर्ष; सामान्य वर्ग की महिलाओं और आरक्षित वर्ग के पुरुषों को 5 वर्ष (अधिकतम 42), आरक्षित वर्ग की महिलाओं को 10 वर्ष (अधिकतम 45) की छूट\n'
            'वेतन: पहले 5 वर्ष ₹49,600 प्रति माह निश्चित वेतन, फिर लेवल-7 (₹39,900–1,26,600)\n'
            'चयन: एक चरण की MCQ परीक्षा (CBRT/OMR) – 210 प्रश्न, 3 घंटे; भाग-A 90 अंक, भाग-B (विषय) 120 अंक; गलत उत्तर पर 1/4 अंक कटेगा; दोनों भागों में अलग-अलग 40% ज़रूरी\n'
            'शुल्क: सामान्य वर्ग ₹500; सभी महिलाएँ, SEBC, SC, ST, EWS, दिव्यांग व पूर्व सैनिक ₹400; परीक्षा देने पर शुल्क वापस\n'
            'आवेदन: 16 दिसंबर (दोपहर 2 बजे) से 30 दिसंबर 2026 (रात 11:59) तक; शुल्क 2 जनवरी 2027 तक (ojas.gujarat.gov.in)'
        ),
        'location': ('Block No. 2, First Floor, Karmayogi Bhavan, Sector 10-A', 'Gandhinagar', 'Gujarat', ''),
        'qualification': 'graduate',
        'state': 'Gujarat',
        'title': 'GSSSB Technical Assistant Recruitment 2026: 25 Posts in ICT and e-Governance, Advt 456/202627',
        'organization': 'gsssb',
        'category': 'state-psc',
        'vacancies': 25,
        'application_start_date': datetime.date(2026, 12, 16),
        'application_end_date': datetime.date(2026, 12, 30),
        'exam_date': None,
        'max_age': 37,
        'min_age': 18,
        'salary_min': Decimal('49600'),
        'salary_max': None,
        'application_fee': Decimal('500'),
        'application_link': 'https://ojas.gujarat.gov.in',
        'meta_description': (
            'GSSSB Technical Assistant 2026: 25 Class-3 posts (Advt 456/202627) for B.E. IT/CS, BCA or MCA, Rs 49,600 '
            'fixed pay. Apply on OJAS by 30 Dec.'
        ),
        'eligibility': (
            'Education: a Bachelor\'s degree in Engineering or Technology in Information Technology, Computer Science, '
            'Computer Engineering, Electronics, Electronics and Communication, Computer Technology or Information and '
            'Communication Technology; or a Bachelor of Computer Applications (BCA); or a Master\'s degree in Computer '
            'Applications (MCA) or Science (IT), from a university set up by a central or state Act or a deemed '
            'university. You also need adequate knowledge of Gujarati or Hindi or both, and basic computer knowledge '
            'as laid down by the Gujarat government (a certificate from a training institute, a computer course, '
            'computer as a subject in your degree or diploma, or Class 10 or 12 passed with computer).\n\n'
            'Age on 30 December 2026: 18 to 37 years. Relaxation: 5 years for General women and for reserved-category '
            'men (up to 42), 10 years for reserved-category women (up to 45), 10 to 20 years for candidates with '
            'disabilities (up to 45), and service period plus 3 years for ex-servicemen. Reserved-category benefits '
            'are only for candidates who belong to Gujarat. SEBC candidates need a non-creamy layer certificate and '
            'EWS candidates an EWS certificate issued within the dates given in the notice.'
        ),
        'description': (
            'The Gujarat Subordinate Service Selection Board (GSSSB), Gandhinagar, is recruiting Technical Assistants '
            '(Class-3) for the office of the Director, ICT and e-Governance, under the Science and Technology '
            'Department of Gujarat, through Advertisement No. 456/202627.\n\n'
            'Posts: 25 in all: General 13, EWS 2, SEBC 6, SC 1 and ST 3. Of these, 7 are reserved for women (General '
            '4, SEBC 2, ST 1). One post is for a candidate with low vision (40 to 80%), and two are counted for '
            'ex-servicemen. The number of posts may change.\n\n'
            'Pay: a fixed Rs 49,600 a month for the first five years. After five years of satisfactory service you '
            'become eligible for regular appointment in Pay Level 7 (Rs 39,900 to Rs 1,26,600) of the 7th Pay '
            'Commission, subject to the Supreme Court cases named in the notice.\n\n'
            'Exam: one stage, a multiple-choice test on computer (CBRT) or OMR sheet, at the level of the required '
            'qualification. One paper of 210 questions in 3 hours, in two parts. Part A (90 marks): reasoning and data '
            'interpretation 30, quantitative aptitude 30, and the Indian Constitution, current affairs and Gujarati '
            'and English comprehension 30. Part B (120 marks): questions on the subject of the post. A wrong answer '
            'costs a quarter of the marks for that question. You need at least 40% in Part A and 40% in Part B '
            'separately. About twice as many candidates as posts, by merit and category, are called for document '
            'verification, and the selection list follows.\n\n'
            'Fee: Rs 500 for General candidates; Rs 400 for all women, SEBC, SC, ST, EWS, candidates with '
            'disabilities and ex-servicemen, plus the online transaction charge. The fee is refunded to candidates '
            'who appear for the exam. It is not refunded if your form is rejected.\n\n'
            'How to apply: apply online on ojas.gujarat.gov.in from 16 December 2026 (2:00 pm) to 30 December 2026 '
            '(11:59 pm), and pay the fee online by 2 January 2027 (11:59 pm). Keep your certificates with you while '
            'filling the form and enter details exactly as in them, because wrong details can lead to rejection. The '
            'category cannot be changed after the form is confirmed. Exam dates and admit cards will be announced on '
            'gsssb.gujarat.gov.in. For help, the GSSSB office number is 079-23258916.'
        ),
    },
    {
        'source': (
            'CSIR-NML Advt. No. 01/2026 dated 27.11.2026 (Technician (1)/Group II (1), 25 pages, bilingual) and '
            'NML notice No. 2-NML(196)/2026-E.I of 11.12.2026 on the application portal, from nml.res.in'
        ),
        'slug': 'csir-nml-technician-01-2026',
        'watch_words': 'Technician\n01/2026\nnml_tech',
        'summary_hi': (
            'पद: टेक्नीशियन (1)/ग्रुप-II (1), कुल 28 (UR 14, EWS 5, OBC 1, SC 1, ST 7); CSIR-राष्ट्रीय धातुकर्म प्रयोगशाला (NML), जमशेदपुर (विज्ञापन 01/2026)\n'
            'ट्रेड: फिटर 3, टर्नर 3, इलेक्ट्रीशियन 3, लैब असिस्टेंट (केमिकल प्लांट) 7, फाउंड्रीमैन 1, वेल्डर 1, ड्राफ्ट्समैन (सिविल) 2, COPA 3, CHNM 1, ड्राइवर कम मैकेनिक 1, हॉस्पिटल हाउसकीपिंग 2, प्लंबर 1\n'
            'योग्यता: विज्ञान विषयों के साथ 10वीं में कम से कम 55% अंक, साथ में संबंधित ट्रेड में ITI; या 2 वर्ष अप्रेंटिस प्रशिक्षण; या सरकारी संस्था में 3 वर्ष का अनुभव\n'
            'आयु (8 जनवरी 2027 को): 18–28 वर्ष; SC/ST 5, OBC 3 वर्ष छूट (आरक्षित पदों पर)\n'
            'वेतन: लेवल-2 (₹19,900–63,200), जमशेदपुर में कुल लगभग ₹37,000 प्रति माह\n'
            'चयन: ट्रेड टेस्ट (केवल क्वालिफाइंग), फिर लिखित परीक्षा (3 पेपर, 150 प्रश्न, 2.5 घंटे); मेरिट पेपर-II और III के अंकों से\n'
            'शुल्क: ₹500; SC, ST, दिव्यांग, महिलाएँ, CSIR कर्मचारी व पात्र पूर्व सैनिक शुल्क मुक्त\n'
            'आवेदन: 15 दिसंबर 2026 (सुबह 10 बजे) से 8 जनवरी 2027 (शाम 5 बजे) तक, tiru.ngri.res.in/nml_tech पर; 15 दिसंबर से पहले भरे फॉर्म हटा दिए गए हैं'
        ),
        'location': ('Burmamines', 'Jamshedpur', 'Jharkhand', '831007'),
        'qualification': '10th',
        'state': 'Jharkhand',
        'title': 'CSIR NML Technician Recruitment 2026: 28 Posts for 10th + ITI in 12 Trades, Advt 01/2026',
        'organization': 'csir-nml',
        'category': 'engineering',
        'vacancies': 28,
        'application_start_date': datetime.date(2026, 12, 15),
        'application_end_date': datetime.date(2027, 1, 8),
        'exam_date': None,
        'max_age': 28,
        'min_age': 18,
        'salary_min': Decimal('19900'),
        'salary_max': Decimal('63200'),
        'application_fee': Decimal('500'),
        'application_link': 'https://tiru.ngri.res.in/nml_tech/',
        'meta_description': (
            'CSIR-NML Jamshedpur Technician 2026: 28 Level-2 posts in 12 trades for 10th (55%) + ITI. '
            'Trade test and written exam. Apply online by 8 Jan 2027.'
        ),
        'eligibility': (
            'Education, for every trade: Class 10 (SSC or equivalent) with science subjects and at least 55% marks, '
            'plus one of these in the trade you apply for: (a) an ITI certificate or a national or state trade '
            'certificate; or (b) two years of full-time training as an apprentice from a recognised institution; or '
            '(c) three years of work experience in that trade in a ministry, department, public sector undertaking or '
            'autonomous body of the central or a state government. Qualifications and experience are counted up to the '
            'last date, 8 January 2027.\n\n'
            'Age on 8 January 2027: 18 to 28 years. Relaxation, only where the post is reserved for your category: '
            '5 years for SC and ST, 3 years for OBC (non-creamy layer). Also up to 5 years for employees of CSIR, '
            'government departments, autonomous bodies and PSUs; up to 35 years (40 for SC/ST) for widows and divorced '
            'or judicially separated women who have not remarried; 10 years for candidates with benchmark disabilities '
            '(15 for SC/ST, 13 for OBC); and the usual relaxation for ex-servicemen. Applicants must be Indian citizens.'
        ),
        'description': (
            'CSIR-National Metallurgical Laboratory (NML), Jamshedpur, a laboratory of the Council of Scientific and '
            'Industrial Research, is recruiting Technician (1) / Group II (1) staff through Advertisement No. 01/2026 '
            'dated 27 November 2026. These are regular Group C posts.\n\n'
            'Posts: 28 in all (UR 14, EWS 5, OBC 1, SC 1, ST 7), by trade and post code: T-01 Fitter 3, T-02 Turner 3, '
            'T-03 Electrician 3, T-04 Laboratory Assistant (Chemical Plant) 7, T-05 Foundryman 1, T-06 Welder 1, '
            'T-07 Draughtsman (Civil) 2, T-08 Computer Operator and Programming Assistant (COPA) 3, T-09 Computer '
            'Hardware and Networking Maintenance 1, T-10 Driver cum Mechanic (Light Motor Vehicle) 1, T-11 Hospital '
            'House Keeping 2 and T-12 Plumber 1. One T-04 post is for a candidate with a locomotor disability and one '
            'T-08 post for a blind or low-vision candidate; three posts are for ex-servicemen. The numbers are '
            'provisional and may change.\n\n'
            'Pay: Level 2 of the pay matrix (Rs 19,900 to Rs 63,200), about Rs 37,000 a month in total at the start '
            'with allowances in Jamshedpur. New staff come under the National Pension System. The usual posting is NML '
            'Jamshedpur, but two T-04 posts are for the Digha centre and two for the NML Madras centre, and staff can '
            'be posted to any CSIR laboratory. Probation is two years.\n\n'
            'Selection: a screening committee shortlists applicants for a trade test, which is qualifying only. Those '
            'who pass take a written exam (OMR or computer based, 150 questions in 2 hours 30 minutes, in Hindi and '
            'English, at the level of Class 10 + ITI or Class 12). Paper I: mental ability, 50 questions for 100 marks, '
            'no negative marking. Paper II: general awareness 25 and English 25 questions, 3 marks each. Paper III: '
            'the trade subject, 50 questions for 150 marks. Papers II and III carry one negative mark per wrong answer '
            'and are checked only for candidates who reach the cut-off in Paper I. The merit list is made from Papers '
            'II and III.\n\n'
            'Fee: Rs 500 per post code, paid online through SBI Collect from the form. SC, ST, PwBD, women, CSIR '
            'employees and ex-servicemen eligible for reservation pay nothing. The fee is not refunded.\n\n'
            'How to apply: online only at tiru.ngri.res.in/nml_tech (linked from nml.res.in) from 15 December 2026, '
            '10:00 am, to 8 January 2027, 5:00 pm. Register once and send a separate application and fee for each post '
            'code. Upload your photo (up to 50 KB), signature (up to 30 KB) and PDFs of your Class 10 certificate and '
            'marks sheet, ITI, apprentice or experience certificate, fee receipt and category certificate. Government '
            'employees need a no-objection certificate. NML says forms filled during a trial run before 15 December '
            'were deleted, so anyone who applied early must apply again. Help: recruitment2025@admn.nml.in, '
            'phone 0657-2345158.'
        ),
    },
    {
        'source': (
            'J&K Bank notification "Engagement of Apprentices under Apprentices Act, 1961", Ref. JKB/HR/Rectt/2026-523 '
            'dated 02-12-2026 (7 pages), from jkb.bank.in'
        ),
        'slug': 'jk-bank-apprentice-614-2026',
        'watch_words': 'Apprentice\nJKB/HR/Rectt/2026-523',
        'summary_hi': (
            'सीटें: 614 अप्रेंटिस (जम्मू-कश्मीर के 20 ज़िलों में 579, लद्दाख में 35: कारगिल 15, लेह 20); जम्मू एंड कश्मीर बैंक\n'
            'योग्यता: किसी भी विषय में स्नातक; केवल जम्मू-कश्मीर और लद्दाख के डोमिसाइल; अपने डोमिसाइल ज़िले के लिए ही आवेदन\n'
            'आयु (1 अक्टूबर 2026 को): 20–28 वर्ष; आरक्षित वर्गों को सरकारी नियमों से छूट, पर अनुबंध के दिन अधिकतम 35 वर्ष\n'
            'स्टाइपेंड: ₹12,300 प्रति माह (₹1,500 सरकार DBT से) + ₹1,250 तक वाहन भत्ता; प्रशिक्षण 12 महीने\n'
            'चयन: कोई परीक्षा नहीं – स्नातक के प्रतिशत अंकों से ज़िलेवार मेरिट, फिर दस्तावेज़ सत्यापन\n'
            'पात्र नहीं: जो पहले अप्रेंटिसशिप कर चुके हैं या स्नातक के बाद 1 वर्ष या अधिक का अनुभव रखते हैं\n'
            'आवेदन: चरण 1 – 7 से 21 दिसंबर 2026 तक apprenticeshipindia.gov.in पर; चरण 2 – 22 से 26 दिसंबर तक ईमेल से मिलने वाला अतिरिक्त फॉर्म (दोनों ज़रूरी)'
        ),
        'location': ('Corporate Headquarters, M.A. Road', 'Srinagar', 'Jammu and Kashmir', ''),
        'qualification': 'graduate',
        'state': 'Jammu and Kashmir',
        'title': 'J&K Bank Apprentice 2026-27: 614 Slots for Graduates of J&K and Ladakh, No Exam',
        'organization': 'jk-bank',
        'category': 'bank',
        'vacancies': 614,
        'application_start_date': datetime.date(2026, 12, 7),
        'application_end_date': datetime.date(2026, 12, 26),
        'exam_date': None,
        'max_age': 28,
        'min_age': 20,
        'salary_min': Decimal('12300'),
        'salary_max': None,
        'application_fee': None,
        'application_link': 'https://www.apprenticeshipindia.gov.in/candidate-login',
        'meta_description': (
            'J&K Bank Apprentice 2026: 614 one-year seats for graduates from J&K and Ladakh, Rs 12,300 stipend, merit '
            'by marks. NAPS by 21 Dec, form by 26 Dec.'
        ),
        'eligibility': (
            'Domicile: only domiciles of the Union Territories of Jammu and Kashmir and Ladakh, with a domicile '
            'certificate. You apply only for your own domicile district (or cluster in Ladakh).\n\n'
            'Education: a graduate degree in any subject from a recognised university, held on the date you apply.\n\n'
            'Age on 1 October 2026: 20 to 28 years. SC, ST, OBC, PwBD and other categories get the usual government '
            'relaxation, but nobody can be over 35 on the day the contract is made on the NAPS portal.\n\n'
            'Not eligible: anyone who has already done or is doing an apprenticeship under the Apprentices Act (with '
            'J&K Bank or elsewhere), anyone with one year or more of training or job experience after their '
            'qualification, and anyone whose apprenticeship was ended for their own misconduct.'
        ),
        'description': (
            'Jammu & Kashmir Bank is taking 614 apprentices for one year of on-the-job training in its branches and '
            'offices under the National Apprenticeship Promotion Scheme (NAPS), by a notification dated 2 December 2026 '
            '(Ref. JKB/HR/Rectt/2026-523). This is training, not a job: the bank does not offer employment afterwards.\n\n'
            'Seats: 579 in Jammu and Kashmir, by district: Anantnag 55, Bandipora 13, Baramulla 38, Budgam 35, Doda 32, '
            'Ganderbal 16, Jammu 22, Kathua 28, Kishtwar 17, Kulgam 18, Kupwara 26, Poonch 23, Pulwama 42, Rajouri 29, '
            'Ramban 12, Reasi 22, Samba 18, Shopian 15, Srinagar 98, Udhampur 20. In Ladakh 35: Kargil 15 and Leh 20. '
            'Reservation follows the rules of each Union Territory.\n\n'
            'Stipend: Rs 12,300 a month (the bank pays Rs 10,800 and the government Rs 1,500 directly by DBT), plus up '
            'to Rs 1,250 a month for travel on self-declaration. Training runs 10 am to 5 pm on working days, with 12 '
            'days of casual leave in the year. Your mobile number, Aadhaar and bank account must be linked and DBT '
            'enabled. Apprentices who finish the course get a one-year age relaxation and 2.5 bonus marks out of 100 in '
            'the written test when J&K Bank later recruits Banking Associates.\n\n'
            'Selection: no exam. A district-wise merit list is made from your graduation percentage (up to two '
            'decimal places; the older candidate goes first on a tie). Shortlisted candidates are told by email and '
            'called for document verification, followed by a medical fitness check. A waiting list of 50% of the seats '
            'is kept for one year.\n\n'
            'How to apply, in two compulsory steps. Step A, 7 to 21 December 2026: register on apprenticeshipindia.gov.in, '
            'complete your profile 100%, search the establishment "JAMMU AND KASHMIR BANK LIMITED" and apply for '
            '"Customer Service Associate - Financial Services v2.0". Upload your graduation marks sheets, Class 10 '
            'certificate, domicile certificate and category certificate (if any), and enter your percentage. Step B, '
            '22 to 26 December 2026: fill in the Additional Application Form whose link the bank emails to those who '
            'applied on NAPS, using the same email and mobile number. Updates appear only on jkb.bank.in. Help: '
            'apprenticeship@jkbmail.com.'
        ),
    },
    {
        'source': (
            'HPRCA Advertisement No. 17/2026 dated 16.12.2026 (Sub Fire Officer and Fireman, Job Trainee, 12 pages, '
            'scanned), from hprca.hp.gov.in'
        ),
        'slug': 'hprca-sub-fire-officer-fireman-17-2026',
        'watch_words': '17/2026\n26063\n26064\nFireman',
        'summary_hi': (
            'पद: सब फायर ऑफिसर (जॉब ट्रेनी) 12 (पोस्ट कोड 26063) और फायरमैन (जॉब ट्रेनी) 220 (पोस्ट कोड 26064); अग्निशमन सेवाएँ, हिमाचल प्रदेश (विज्ञापन 17/2026)\n'
            'योग्यता: सब फायर ऑफिसर – विज्ञान में स्नातक या किसी भी ट्रेड में B.E.; फायरमैन – हिमाचल होम गार्ड्स का सदस्य या पूर्व सैनिक, 12वीं पास (या आर्मी फर्स्ट क्लास सर्टिफिकेट), होम गार्ड्स का बेसिक कोर्स और एलिमेंट्री फायर कोर्स\n'
            'शारीरिक मानक: ऊँचाई 165 सेमी, छाती 80–85 सेमी, वज़न 52 किग्रा, बिना चश्मे के 6/6 दृष्टि\n'
            'आयु (1 जनवरी 2026 को): 18–45 वर्ष; हिमाचल के SC, ST, OBC, दिव्यांग, सरकारी कर्मचारी व पूर्व सैनिकों को 5 वर्ष छूट\n'
            'वेतन: निश्चित राशि – सब फायर ऑफिसर ₹22,860, फायरमैन ₹21,500 प्रति माह (जॉब ट्रेनी)\n'
            'चयन: 120 अंकों की CBT/लिखित परीक्षा (1.5 घंटे), फिर शारीरिक मानक और दक्षता परीक्षा\n'
            'शुल्क: सभी वर्गों के लिए ₹800\n'
            'आवेदन: 21 दिसंबर 2026 (सुबह 10 बजे) से 15 जनवरी 2027 (रात 11:59) तक hprca.hp.gov.in पर, पहले OTR पंजीकरण ज़रूरी'
        ),
        'location': ('', 'Hamirpur', 'Himachal Pradesh', '177001'),
        'qualification': '12th',
        'state': 'Himachal Pradesh',
        'title': 'HPRCA Fireman and Sub Fire Officer Recruitment 2026 (232 Posts, Advt 17/2026)',
        'organization': 'hprca',
        'category': 'state-psc',
        'vacancies': 232,
        'application_start_date': datetime.date(2026, 12, 21),
        'application_end_date': datetime.date(2027, 1, 15),
        'exam_date': None,
        'max_age': 45,
        'min_age': 18,
        'salary_min': Decimal('21500'),
        'salary_max': Decimal('22860'),
        'application_fee': Decimal('800'),
        'application_link': 'https://hprca.hp.gov.in',
        'meta_description': (
            'HPRCA Advt 17/2026: 220 Fireman and 12 Sub Fire Officer job-trainee posts in HP Fire Services, '
            'Rs 21,500-22,860. Apply 21 Dec to 15 Jan 2027.'
        ),
        'eligibility': (
            'Sub Fire Officer (post code 26063): a graduate degree in science, or a B.E. degree in any trade, from a '
            'recognised university.\n\n'
            'Fireman (post code 26064): you must be a member of the Himachal Home Guards or an ex-serviceman; have passed '
            'Class 12 (10+2) or hold the Army 1st Class Certificate; and have passed the basic training course of the '
            'Himachal Home Guards and the Elementary Fire Course of the HP Fire Service Department. An ex-serviceman '
            'sponsored by the Ex-Servicemen Employment Cell who has not done the fire course must pass it within a year '
            'of appointment.\n\n'
            'Physical standards for both posts: height 165 cm, chest 80 cm (85 cm expanded), weight 52 kg, eyesight '
            '6/6 without glasses. Knowledge of the customs, ways and dialects of Himachal Pradesh is desirable.\n\n'
            'Age on 1 January 2026: 18 to 45 years. Five years of relaxation for Himachal domiciles of the SC, ST, OBC '
            'and PwD categories, Himachal government employees and Himachal ex-servicemen. You must have passed Class 10 '
            'and 12 from a school in Himachal Pradesh, unless you are a bona fide Himachali. Reserved-category candidates '
            'from other states are treated as General.'
        ),
        'description': (
            'Himachal Pradesh Rajya Chayan Aayog (HPRCA), Hamirpur, is recruiting for the Director General cum Director, '
            'Fire Services, Himachal Pradesh, through Advertisement No. 17/2026 dated 16 December 2026. Both posts are '
            'on a job-trainee basis under the state Job Trainee Scheme 2025, at a fixed monthly amount.\n\n'
            'Posts: Sub Fire Officer (Job Trainee), post code 26063, 12 posts (General 7, EWS 1, SC 2, OBC 2), Rs 22,860 '
            'a month. Fireman (Job Trainee), post code 26064, 220 posts (General 90, EWS 27, General WFF 4, SC 39, SC BPL '
            '9, SC WFF 1, ST 7, ST BPL 1, OBC 32, OBC BPL 8, OBC WFF 2), Rs 21,500 a month. The number of posts may go up '
            'or down. Selected Sub Fire Officers do the Basic Fire Fighting Course at the State Fire Training Centre and '
            'then the Sub Fire Officer Course at the National Fire Service College, Nagpur.\n\n'
            'Selection: a computer-based or written screening test of 120 multiple-choice questions, one mark each, in '
            '1 hour 30 minutes. It covers the subjects of the required qualification, general knowledge with Himachal '
            'Pradesh GK and current affairs, and everyday science, logical reasoning, social science, and general '
            'English and Hindi at Class 10 level. You need at least 45% (40% for SC, ST, OBC and Wards of Freedom '
            'Fighters); multi-shift scores are normalised. The physical standards and physical efficiency test come '
            'after the CBT. Physical test for Sub Fire Officer: 100 m in 15 seconds, high jump 120 cm, broad jump 3.60 m '
            'and 800 m in 3 minutes. For Fireman: 100 m carrying a 50 kg sandbag in 1 minute and climbing a rope up to '
            '12 feet.\n\n'
            'Fee: Rs 800 for every category (Rs 100 exam fee plus Rs 700 processing fee), paid online. It is not '
            'refunded.\n\n'
            'How to apply: register first on the One Time Registration (OTR) portal, then fill in the online application '
            'on hprca.hp.gov.in from 21 December 2026 (10:00 am) to 15 January 2027 (11:59 pm). Enter your details as in '
            'your Class 10 certificate and upload a recent photo and signature (JPG or PNG, up to 1 MB each). A four-day '
            'correction window opens after the closing date, for a fee. Category, BPL and EWS certificates must be valid '
            'on the closing date and on the day of document verification.'
        ),
    },
    {
        'source': (
            'PGIMER Chandigarh Advertisement No. PGI/RC/057/2026/3502 dated 11.12.2026: recruitment notice and '
            '33-page detailed guidelines for 47 Group B and C posts, from the PGIMER recruitment portal'
        ),
        'slug': 'pgimer-group-b-c-47-posts-3502-2026',
        'watch_words': 'PGI/RC/057/2026/3502\nGroup B\nMasalchi',
        'summary_hi': (
            'पद: कुल 47 – हिंदी अनुवादक 1, ऑडिटरी वर्बल थेरेपिस्ट 1, जूनियर टेक्नीशियन (टेलीमेडिसिन) 1, फार्मासिस्ट ग्रेड-II 9, प्रोजेक्शनिस्ट 1, डाटा एंट्री ऑपरेटर ग्रेड-A 3, स्टाफ कार ड्राइवर 1, फोटोग्राफिक असिस्टेंट 1, डेंटल ऑपरेटिंग रूम असिस्टेंट 3, मसालची/बेयरर 19, सिक्योरिटी गार्ड 7 (विज्ञापन PGI/RC/057/2026/3502)\n'
            'योग्यता: पद के अनुसार 10वीं से स्नातकोत्तर तक – जैसे मसालची व सिक्योरिटी गार्ड के लिए 10वीं, DEO के लिए 12वीं और 8000 की-डिप्रेशन प्रति घंटा, फार्मासिस्ट के लिए D.Pharm और पंजीकरण\n'
            'आयु (30 जनवरी 2027 को): सभी पदों के लिए 18–30 वर्ष; SC/ST 5, OBC 3, दिव्यांग 10 वर्ष छूट\n'
            'वेतन: लेवल-1 (₹18,000) से लेवल-6 (₹35,400–1,12,400) तक, पद के अनुसार\n'
            'चयन: 100 प्रश्नों का CBT (100 मिनट, केवल अंग्रेज़ी में), गलत उत्तर पर 0.25 अंक कटेगा; DEO, ड्राइवर और गार्ड के लिए स्किल/शारीरिक परीक्षा; कोई इंटरव्यू नहीं\n'
            'शुल्क: सामान्य/OBC/EWS ₹1,500; SC/ST ₹800; दिव्यांग शुल्क मुक्त\n'
            'आवेदन: 14 दिसंबर 2026 से 30 जनवरी 2027 तक pgimer.edu.in (होम पेज पर Recruitment लिंक) से ऑनलाइन'
        ),
        'location': ('Sector 12', 'Chandigarh', 'Chandigarh', '160012'),
        'qualification': '10th',
        'state': 'Chandigarh',
        'title': 'PGIMER Chandigarh Group B and C Recruitment 2026: 47 Posts, Advt PGI/RC/057/2026/3502',
        'organization': 'pgimer',
        'category': 'medical',
        'vacancies': 47,
        'application_start_date': datetime.date(2026, 12, 14),
        'application_end_date': datetime.date(2027, 1, 30),
        'exam_date': None,
        'max_age': 30,
        'min_age': 18,
        'salary_min': Decimal('18000'),
        'salary_max': Decimal('112400'),
        'application_fee': Decimal('1500'),
        'application_link': 'https://pgimer.edu.in',
        'meta_description': (
            'PGIMER Chandigarh 2026: 47 Group B and C posts incl. Masalchi, Pharmacist, Security Guard and DEO. '
            'Age 18-30, CBT, no interview. Apply by 30 Jan 2027.'
        ),
        'eligibility': (
            'Age for every post: 18 to 30 years on 30 January 2027, the last date. Relaxation: SC/ST 5 years, OBC 3, '
            'PwBD 10 (15 with SC/ST, 13 with OBC, up to 56 at most), central government civilian employees with 3 years '
            'of regular service 5 to 10 years by category (up to 40, 43 or 45), permanent PGIMER employees 10 years, '
            'ex-servicemen as per rules (for Group C, military service plus 3 years), widows and divorced or judicially '
            'separated women up to 35 (OBC 38, SC/ST 40), and others listed in the notice. Reserved candidates who use '
            'an age relaxation are not considered for unreserved posts.\n\n'
            'Qualifications by post:\n'
            'Hindi Translator: a Master\'s degree in Hindi or English with the other language at degree level (or the '
            'other combinations in the notice), or a Bachelor\'s degree with both languages plus a translation diploma '
            'or two years of Hindi-English translation work in government.\n'
            'Auditory Verbal Therapist: a Bachelor\'s degree in Speech and Hearing or in Audiology and Speech Language '
            'Pathology.\n'
            'Junior Technician (Telemedicine): a Bachelor\'s degree in Computer Science.\n'
            'Pharmacist Grade-II: Class 10, a Diploma in Pharmacy, and registration under the Pharmacy Act, 1948.\n'
            'Projectionist: Class 12 with sound Hindi and experience handling and repairing projectors.\n'
            'Data Entry Operator Grade A: Class 12 and a data-entry speed of at least 8,000 key depressions an hour.\n'
            'Staff Car Driver (Ordinary Grade): Class 10, a heavy-vehicle driving licence, knowledge of motor mechanism '
            'and three years of driving experience including heavy vehicles.\n'
            'Photographic Assistant: Class 10 with an ITI certificate in the trade, or one year of dark-room work.\n'
            'Dental Operating Room Assistant Grade-III: Class 10 with science and five years of experience in the job.\n'
            'Masalchi/Bearer Grade-II: Class 10.\n'
            'Security Guard Grade-II: Class 10 (relaxable for some ex-servicemen); men 167 cm tall with an 80 cm chest, '
            'women 155 cm (162 cm and 76 cm chest for hill-area residents); and a physical efficiency test.'
        ),
        'description': (
            'The Postgraduate Institute of Medical Education and Research (PGIMER), Chandigarh, is filling 47 Group B '
            'and C posts by direct recruitment through Advertisement No. PGI/RC/057/2026/3502 dated 11 December 2026.\n\n'
            'Posts, pay level and number: Hindi Translator (Group B, Level 6, Rs 35,400 to Rs 1,12,400) 1 UR; Auditory '
            'Verbal Therapist (Group B, Level 6) 1 UR; Junior Technician (Telemedicine) (Level 5, Rs 29,200 to '
            'Rs 92,300) 1 UR; Pharmacist Grade-II (Level 5) 9 (UR 6, SC 1, ST 1, OBC 1); Projectionist (Level 5) 1 UR; '
            'Data Entry Operator Grade A (Level 4, Rs 25,500 to Rs 81,100) 3 (UR 2, ST 1); Staff Car Driver Ordinary '
            'Grade (Level 2, Rs 19,900 to Rs 63,200) 1 OBC; Photographic Assistant (Level 2) 1 UR; Dental Operating '
            'Room Assistant Grade-III (Level 2) 3 (SC 1, OBC 1, EWS 1); Masalchi/Bearer Grade-II (Level 1, Rs 18,000 '
            'to Rs 56,900) 19 (UR 8, SC 5, OBC 3, EWS 3); Security Guard Grade-II (Level 1) 7 (UR 3, SC 1, ST 1, OBC 2). '
            'Some posts include backlog and PwBD vacancies, listed in the notice. Numbers may change.\n\n'
            'Selection: a computer-based test of 100 multiple-choice questions in 100 minutes, in English only, one '
            'mark each, with 0.25 marks cut for each wrong answer. The questions follow the qualification of the post. '
            'You need 40% (General and EWS) or 35% (SC, ST and OBC); reserved candidates on unreserved posts need 40%. '
            'Three candidates per post are shortlisted (five where a skill test applies) for scrutiny of documents. '
            'Data Entry Operators take a speed test, drivers a trade test, and Security Guards a physical efficiency '
            'test (long jump, high jump, 100 m, 792 m race and obstacles for men; qualifying marks 25 for men and 15 '
            'for women). There is no interview: final merit is by CBT marks, after document verification. Exam cities: '
            'Amritsar, Bengaluru, Bhopal, Chandigarh/Mohali, Dehradun, Delhi/NCR, Hyderabad, Jaipur, Jammu, Kolkata, '
            'Lucknow, Patna and Shimla, given first come first served.\n\n'
            'Fee: Rs 1,500 for General, OBC and EWS; Rs 800 for SC and ST; no fee for PwBD; plus transaction charges. '
            'Pay online by card or net banking (PGIMER asks applicants to avoid UPI). Apply and pay separately for each '
            'post.\n\n'
            'How to apply: online from 14 December 2026 to 30 January 2027 through the Recruitment link on the '
            'pgimer.edu.in home page. Register with your correct name, date of birth, mobile number and email (these '
            'cannot be changed later), then log in to complete the form and upload your certificates. OBC (non-creamy '
            'layer) and EWS certificates must be issued between 1 April 2026 and 30 January 2027. All notices, admit '
            'cards and results appear only on pgimer.edu.in. Recruitment cell: 0172-2755579.'
        ),
    },
    {
        'source': (
            'Goa Staff Selection Commission Advertisement No. 5 of Year 2026 dated 14.12.2026 (detailed, 44 pages, '
            'No. 1/198/2026-GSSC) and its brief advertisement, from gssc.goa.gov.in'
        ),
        'slug': 'goa-gssc-group-c-676-posts-advt-5-2026',
        'watch_words': 'Advertisement No. 5 of Year 2026\nMulti Tasking Staff\nLight Vehicle Driver',
        'summary_hi': (
            'पद: कुल 676 ग्रुप-C पद, गोवा सरकार के विभागों में – मल्टी टास्किंग स्टाफ 507, लाइट व्हीकल ड्राइवर 52, सेलर 42, मिल्कमैन 23, मेस सर्वेंट 8, हैवी व्हीकल ड्राइवर 5, पुलिस कांस्टेबल (बैंड) 5 और 19 अन्य पद (विज्ञापन 5/2026)\n'
            'योग्यता: 10वीं पास या संबंधित ट्रेड में ITI, साथ में कोंकणी का ज्ञान; MTS के लिए कम से कम 1 वर्ष का अनुभव (अप्रेंटिस, सरकारी या निजी संस्था); ड्राइवर के लिए संबंधित ड्राइविंग लाइसेंस\n'
            'ज़रूरी: गोवा का 15 वर्ष का निवास प्रमाण पत्र और गोवा एम्प्लॉयमेंट एक्सचेंज में पंजीकरण\n'
            'आयु: अधिकतम 45 वर्ष; SC/ST 5, OBC 3, दिव्यांग 10 वर्ष छूट (अधिकतम 56)\n'
            'वेतन: लेवल-1 (MTS आदि) और लेवल-2 (ड्राइवर, सेलर आदि)\n'
            'चयन: दो चरण का CBT (CBT-I केवल छंटनी; कोंकणी में 10 में से 4 अंक ज़रूरी), कुछ पदों पर स्किल टेस्ट और कंप्यूटर प्रोफिशिएंसी टेस्ट; कोई नेगेटिव मार्किंग नहीं\n'
            'शुल्क: UR ₹200, OBC व EWS ₹100, SC/ST ₹50, दिव्यांग शुल्क नहीं\n'
            'अंतिम तिथि: 4 जनवरी 2027 (gssc.goa.gov.in पर ऑनलाइन)'
        ),
        'location': ('6th Floor, SPACES Building, Patto Plaza', 'Panaji', 'Goa', '403001'),
        'qualification': '10th',
        'state': 'Goa',
        'title': 'Goa GSSC Recruitment 2026: 676 Group C Posts incl. 507 MTS and 52 Drivers, Advt 5/2026',
        'organization': 'goa-gssc',
        'category': 'state-psc',
        'vacancies': 676,
        'application_start_date': datetime.date(2026, 12, 14),
        'application_end_date': datetime.date(2027, 1, 4),
        'exam_date': None,
        'max_age': 45,
        'min_age': None,
        'salary_min': Decimal('18000'),
        'salary_max': Decimal('63200'),
        'application_fee': Decimal('200'),
        'application_link': 'https://gssc.goa.gov.in',
        'meta_description': (
            'Goa GSSC Advt 5/2026: 676 Group C posts incl. 507 MTS, 52 LMV drivers and 42 sailors for 10th pass Goa '
            'residents. Apply online by 4 Jan 2027.'
        ),
        'eligibility': (
            'For all posts: you must hold a valid certificate of 15 years of residence in Goa issued by the competent '
            'authority, be registered with the Employment Exchange, Goa, and know Konkani (Marathi is desirable). The '
            'Konkani test in the exam is compulsory.\n\n'
            'Education: Class 10 (Secondary School Certificate) from a recognised board, or an ITI course in the '
            'relevant trade (accepted only for posts related to technical work), plus the post-wise requirements. For '
            'example: Multi Tasking Staff needs at least one year of work experience as an apprentice under the '
            'Apprentices Act or in a government, semi-government, educational or private establishment of the kinds '
            'listed in the notice (candidates with disabilities are exempt from the experience). Light Vehicle Driver '
            'and Heavy Vehicle Driver need a driving licence for that class of vehicle. Sailor needs the Maritime '
            'School New Entrants Course (Deck or Engine), swimming and good eyesight and hearing. Dhobi needs three '
            'years in a licensed laundry and Assistant Cook two years in a hotel or restaurant. Check your post in the '
            'detailed advertisement.\n\n'
            'Age: not more than 45 years on 4 January 2027, the last date. Relaxation: up to 5 years for government '
            'servants; SC/ST 5 years, OBC 3, PwD 10 (15 for SC/ST, 13 for OBC), ex-servicemen as per rules, with 56 '
            'years as the upper limit for everyone. OBC candidates without a valid Goa OBC certificate (including the '
            'creamy layer) must apply as UR.'
        ),
        'description': (
            'The Goa Staff Selection Commission (GSSC), Panaji, is recruiting for 676 Group C posts in departments of '
            'the Government of Goa through Advertisement No. 5 of 2026, dated 14 December 2026.\n\n'
            'Posts: Multi Tasking Staff 507 in 47 departments (UR 273, ST 61, SC 11, OBC 122, EWS 40; 31 for PwD, 19 '
            'for ex-servicemen and 5 for meritorious sportspersons); Light Vehicle Driver 52 (UR 29, ST 4, OBC 15, EWS '
            '4; 3 for ex-servicemen); Sailor 42 in the River Navigation Department (UR 24, ST 6, OBC 12); Milkman 23; '
            'Mess Servant 8; Heavy Vehicle Driver 5; Police Constable (Band) 5; Barber 4; Dhobi 3; Police Constable '
            '(Cook Helper) 3; Ahya 3; Police Constable (Sweeper) 2; Library Attendant (Art and Culture) 2; Field Worker '
            '2; Bailiff 2; Court Master 2; Field Khalasis 2; and one post each of Motorcycle Rider, Ticket Collector, '
            'Assistant Cook (Lok Bhavan), Library Attendant (Museums), Field Assistant, Maid Servant, Waiter, Assistant '
            'Dhobi-cum-Helper and Assistant Cook (Women and Child Development). The numbers may change under the Goa '
            '(Contractual Employees Regularization in Service) Rules, 2026.\n\n'
            'Pay: Level 1 for Multi Tasking Staff, Milkman, Mess Servant, Ahya, Library Attendant, Field Worker, '
            'Bailiff, Court Master, Field Assistant, Field Khalasis and the other Level-1 posts; Level 2 for the '
            'drivers, Sailor, Police Constables, Barber, Dhobi, Motorcycle Rider, Ticket Collector and Assistant Cook '
            '(Lok Bhavan).\n\n'
            'Selection: a two-tier computer-based test with no negative marking. CBT-I is common to all 26 posts and '
            'only screens candidates (English 20, numerical ability 10, reasoning 20 and Konkani 10 marks; 60 marks, '
            '75 minutes). You must get at least 4 of the 10 Konkani marks to be considered. Five times the number of '
            'posts in each category go on to CBT-II, which has a post-specific part (for drivers, traffic rules and '
            'vehicle maintenance), and merit is decided by CBT-II. Passing marks are 45% for UR, 40% for OBC and 35% '
            'for SC, ST and PwD. Some posts also have a qualifying skill test (instrument test for the band, cooking '
            'test for cooks and cook helpers, milking test for milkmen) or a computer proficiency test. Selected '
            'candidates are allotted departments in order of merit.\n\n'
            'Fee: UR Rs 200, OBC and EWS Rs 100, SC and ST Rs 50, PwD nil, paid online (net banking, card or UPI). '
            'Apply and pay separately for each post, but you sit only one CBT-I for all of them.\n\n'
            'How to apply: online only at gssc.goa.gov.in by 4 January 2027, after reading the Commission\'s '
            'instructions. Keep your residence certificate, employment exchange card, birth certificate, caste, EWS, '
            'disability, ex-servicemen and experience certificates ready, and upload a recent passport-size photo. '
            'Exam dates will be announced on the website and in local newspapers.'
        ),
    },
    {
        'source': (
            'Goa Staff Selection Commission Advertisement No. 6 of Year 2026 dated 15.12.2026 (detailed, 8 pages, '
            'No. 1/200/2026-GSSC) and its brief advertisement, from gssc.goa.gov.in'
        ),
        'slug': 'goa-gssc-fso-veterinary-assistant-advt-6-2026',
        'watch_words': 'Advertisement No. 6 of Year 2026\nFood Safety Officer\nVeterinary Assistant',
        'summary_hi': (
            'पद: फूड सेफ्टी ऑफिसर 5 (UR 2, ST 1, OBC 2; खाद्य एवं औषधि प्रशासन निदेशालय, लेवल-5) और वेटरनरी असिस्टेंट 27 (UR 13, ST 4, SC 1, OBC 7, EWS 2; पशुपालन विभाग, लेवल-4) (विज्ञापन 6/2026)\n'
            'योग्यता: फूड सेफ्टी ऑफिसर – फूड/डेयरी/ऑयल टेक्नोलॉजी, बायोटेक्नोलॉजी, कृषि या पशु चिकित्सा विज्ञान, बायोकेमिस्ट्री या माइक्रोबायोलॉजी में डिग्री, या केमिस्ट्री में मास्टर्स, या मेडिसिन की डिग्री; वेटरनरी असिस्टेंट – 12वीं या डिप्लोमा और स्टॉक असिस्टेंट/स्टॉकमैन ट्रेनिंग कोर्स; दोनों के लिए कोंकणी का ज्ञान\n'
            'आयु: अधिकतम 45 वर्ष; SC/ST 5, OBC 3, दिव्यांग 10 वर्ष छूट\n'
            'चयन: दो चरण का CBT (CBT-I केवल छंटनी, कोंकणी में 10 में से 4 अंक ज़रूरी); वेटरनरी असिस्टेंट के लिए कंप्यूटर प्रोफिशिएंसी टेस्ट भी\n'
            'शुल्क: UR ₹400, OBC व EWS ₹200, SC/ST ₹100, दिव्यांग शुल्क नहीं\n'
            'अंतिम तिथि: 5 जनवरी 2027 (gssc.goa.gov.in पर ऑनलाइन)'
        ),
        'location': ('6th Floor, SPACES Building, Patto Plaza', 'Panaji', 'Goa', '403001'),
        'qualification': '12th',
        'state': 'Goa',
        'title': 'Goa GSSC Food Safety Officer and Veterinary Assistant Recruitment 2026 (32 Posts, Advt 6/2026)',
        'organization': 'goa-gssc',
        'category': 'state-psc',
        'vacancies': 32,
        'application_start_date': datetime.date(2026, 12, 15),
        'application_end_date': datetime.date(2027, 1, 5),
        'exam_date': None,
        'max_age': 45,
        'min_age': None,
        'salary_min': Decimal('25500'),
        'salary_max': Decimal('92300'),
        'application_fee': Decimal('400'),
        'application_link': 'https://gssc.goa.gov.in',
        'meta_description': (
            'Goa GSSC Advt 6/2026: 5 Food Safety Officer (Level 5) and 27 Veterinary Assistant (Level 4) posts, '
            'Konkani needed. Apply online by 5 Jan 2027.'
        ),
        'eligibility': (
            'Food Safety Officer (5 posts): a degree in Food Technology, Dairy Technology, Biotechnology, Oil '
            'Technology, Agricultural Science, Veterinary Science, Biochemistry or Microbiology, or a Master\'s degree in '
            'Chemistry, or a degree in Medicine, from a recognised university, or another qualification notified by the '
            'central government. Selected candidates must complete the training laid down by the Food Authority.\n\n'
            'Veterinary Assistant (27 posts): the Higher Secondary School Certificate (Class 12), or an AICTE-approved '
            'diploma from a state board of technical education, plus a training course certificate for Stock '
            'Assistant or Stockman from a recognised institute.\n\n'
            'For both: knowledge of Konkani (Marathi desirable), a valid 15-year residence certificate for Goa and '
            'registration with the Employment Exchange, Goa.\n\n'
            'Age: not more than 45 years on 5 January 2027. Relaxation: up to 5 years for government servants; SC/ST '
            '5 years, OBC 3, PwD 10 (15 for SC/ST, 13 for OBC), ex-servicemen as per rules, subject to 56 years at most.'
        ),
        'description': (
            'The Goa Staff Selection Commission (GSSC) is recruiting for two Group C posts through Advertisement No. 6 '
            'of 2026, dated 15 December 2026.\n\n'
            'Posts: Food Safety Officer, Directorate of Food and Drugs Administration, 5 posts (UR 2, ST 1, OBC 2), Pay '
            'Level 5. Veterinary Assistant, Department of Animal Husbandry and Veterinary Services, 27 posts (UR 13, ST '
            '4, SC 1, OBC 7, EWS 2, of which 1 is for a candidate with a locomotor disability), Pay Level 4. The numbers '
            'may change under the Goa (Contractual Employees Regularization in Service) Rules, 2026.\n\n'
            'Selection: a separate two-tier computer-based test for each post, with no negative marking. CBT-I '
            '(60 marks, 75 minutes) is for screening only: English and comprehension 20, numerical ability 10, '
            'reasoning 20 and Konkani 10; you need at least 4 of the 10 Konkani marks. CBT-II (80 marks, 100 minutes) '
            'has English 20, numerical ability 10, reasoning 10 and a 40-mark subject test (for Food Safety Officer: '
            'food safety standards and law, food technology, microbiology, chemistry and nutrition, food analysis, '
            'processing and packaging). Fifteen times the posts are called to CBT-II for Food Safety Officer and five '
            'times for Veterinary Assistant. Veterinary Assistants then take a qualifying computer proficiency test '
            '(MS Word typing and a table; 12.5 of 25 marks to pass). Merit is by CBT-II marks. Passing marks are 45% '
            'for UR, 40% for OBC and 35% for SC, ST and PwD.\n\n'
            'Fee: UR Rs 400, OBC and EWS Rs 200, SC and ST Rs 100, PwD nil, paid online (net banking, card or UPI).\n\n'
            'How to apply: online only at gssc.goa.gov.in by 5 January 2027. (The brief advertisement prints the last '
            'date as 05/01/2026, an evident misprint; the detailed advertisement gives 05/01/2027.) Exam dates will be '
            'announced on the website and in local newspapers.'
        ),
    },
    {
        'source': (
            'DRDO ARDE Pune Advertisement No. ARDE/HRD/NATS/2027/01 (graduate and diploma apprentices, 5 pages) and '
            'ARDE/HRD/NAPS/2027/01 (ITI apprentices, 5 pages), both published 09.12.2026 on drdo.gov.in'
        ),
        'slug': 'drdo-arde-pune-apprentice-105-2027',
        'watch_words': 'ARDE/HRD/NATS/2027/01\nARDE/HRD/NAPS/2027/01\nWMHPUC000042\nE05202702691',
        'summary_hi': (
            'सीटें: कुल 105 अप्रेंटिस – ग्रेजुएट 30 (कंप्यूटर 4, इलेक्ट्रिकल 1, मैकेनिकल 9, इंस्ट्रूमेंटेशन 2, ENTC 10, मेटलर्जी 2, लाइब्रेरी साइंस 1, मास कम्युनिकेशन 1), डिप्लोमा 8 (इलेक्ट्रिकल 1, मैकेनिकल 6, ENTC 1), ITI 67 (COPA 19, फिटर 12, मशीनिस्ट 8, टर्नर 7, इलेक्ट्रीशियन 4 और अन्य ट्रेड); DRDO की प्रयोगशाला ARDE, पुणे\n'
            'योग्यता: ग्रेजुएट – पिछले 5 वर्षों में संबंधित शाखा में B.E./B.Tech (या B.Lib.I.Sc., BMCJ); डिप्लोमा – पिछले 5 वर्षों में इंजीनियरिंग डिप्लोमा; ITI – संबंधित ट्रेड में NCVT/SCVT प्रमाण पत्र; केवल नियमित कोर्स\n'
            'आयु: अंतिम तिथि को कम से कम 18 वर्ष\n'
            'स्टाइपेंड: ग्रेजुएट ₹15,000, डिप्लोमा ₹14,000, ITI ₹13,000 प्रति माह; प्रशिक्षण 12 महीने\n'
            'चयन: पुणे में इंटरव्यू और/या लिखित परीक्षा (ग्रेजुएट, डिप्लोमा) या ट्रेड टेस्ट (ITI)\n'
            'आवेदन: ग्रेजुएट/डिप्लोमा – nats.education.gov.in पर (स्थापना कोड WMHPUC000042); ITI – apprenticeshipindia.gov.in पर (कोड E05202702691); 10 दिसंबर 2026 से 1 जनवरी 2027 तक'
        ),
        'location': ('Dr. Homi Bhabha Marg, Pashan', 'Pune', 'Maharashtra', '411021'),
        'qualification': '10th',
        'state': 'Maharashtra',
        'title': 'DRDO ARDE Pune Apprentice 2026-27: 105 Slots for B.E., Diploma and ITI Holders',
        'organization': 'drdo-arde',
        'category': 'defence',
        'vacancies': 105,
        'application_start_date': datetime.date(2026, 12, 10),
        'application_end_date': datetime.date(2027, 1, 1),
        'exam_date': None,
        'max_age': None,
        'min_age': 18,
        'salary_min': Decimal('13000'),
        'salary_max': Decimal('15000'),
        'application_fee': None,
        'application_link': 'https://nats.education.gov.in',
        'meta_description': (
            'DRDO ARDE Pune apprentices 2026-27: 30 graduate, 8 diploma and 67 ITI seats, stipend Rs 13,000-15,000. '
            'Apply on NATS or NAPS by 1 Jan 2027.'
        ),
        'eligibility': (
            'Graduate apprentices (30): a B.E. or B.Tech in the listed branch, or a Bachelor of Library and Information '
            'Science (Library Science) or Bachelor of Mass Communication and Journalism (Mass Communication), from a '
            'recognised Indian university.\n\n'
            'Diploma apprentices (8): a diploma in engineering in the listed branch from a state board of technical '
            'education or a recognised Indian university.\n\n'
            'For graduates and diploma holders: you must have passed in the last five years, through a regular (not '
            'part-time) course. Anyone who has already finished apprenticeship training with the same qualification is '
            'not eligible.\n\n'
            'ITI apprentices (67): an ITI in the trade with an NCVT or SCVT certificate, done as a regular course. If '
            'you have already done one apprenticeship, you may apply only if at least a year has passed since you '
            'finished it and the new one is in a different trade (two at most); the government DBT share is paid only '
            'for first-time training.\n\n'
            'Age: at least 18 years on 1 January 2027, the last date. Any relaxation follows the Apprentices Act, 1961 '
            'and the NATS/NAPS rules. Only Indian nationals can apply.'
        ),
        'description': (
            'The Armament Research and Development Establishment (ARDE), Pune, a DRDO laboratory that designs weapon '
            'systems for the armed forces, is taking apprentices for one year of training under the Apprentices Act, '
            '1961. There are two advertisements, both published on 9 December 2026. This is training, not a job: '
            'ARDE does not offer employment afterwards.\n\n'
            'Graduate apprentices, Advt ARDE/HRD/NATS/2027/01: 30 seats. Computer Engineering 4, Electrical 1, '
            'Mechanical 9, Instrumentation 2, Electronics and Telecommunication (ENTC) 10, Metallurgy 2, Library '
            'Science 1 and Mass Communication 1. Stipend Rs 15,000 a month.\n\n'
            'Diploma apprentices, same advertisement: 8 seats. Electrical 1, Mechanical 6 and ENTC 1. Stipend Rs 14,000 '
            'a month.\n\n'
            'ITI apprentices, Advt ARDE/HRD/NAPS/2027/01: 67 seats. COPA 19, Fitter 12, Machinist 8, Turner 7, '
            'Electrician 4, Draughtsman (Mechanical) 3, Mechanic Machine Tool Maintenance 2, Mechanic Motor Vehicle 2, '
            'Photographer 2, Welder 2, Carpenter 2, and one each of Machinist Grinder, Refrigeration and Air '
            'Conditioning, DTPO and Electroplater. Stipend Rs 13,000 a month.\n\n'
            'The seat numbers are indicative and may go up or down. Reservation for SC, ST, OBC and PwD follows the '
            'apprenticeship rules. Any DBT amount on top of the stipend is paid through the regional Board of '
            'Apprenticeship Training.\n\n'
            'Selection: shortlisted graduates and diploma holders attend an interview and/or written test at Pune; ITI '
            'candidates take a trade test at Pune. Selected candidates get an offer letter by email and must accept it '
            'within 3 days and join within 15 days, with a medical fitness certificate; police verification must be '
            'done within 30 days. No travel, boarding or lodging costs are paid.\n\n'
            'How to apply, 10 December 2026 to 1 January 2027 (no fee): graduates and diploma holders register on the '
            'NATS 2.0 portal (nats.education.gov.in) and apply to "Armament Research and Development Establishment", '
            'establishment ID WMHPUC000042. ITI holders register on apprenticeshipindia.gov.in and apply to the same '
            'establishment, code E05202702691. Applications by email or post are not accepted. ARDE has handed the '
            'selection process to an agency, Majestic Solutions India Pvt Ltd, Chakan, Pune (sshinde9@ymail.com; '
            '8855055686, 7559440853, 9922963496), and asks candidates to contact the agency, not ARDE.'
        ),
    },
    {
        'source': (
            'DRDO CHESS Hyderabad advertisement No. CHESS/75/75500/APPR/Advt-4/2026 dated 01.12.2026 (engagement of '
            'graduate and diploma apprentices, 3 pages), listed on drdo.gov.in on 10.12.2026 with end date 31.12.2026'
        ),
        'slug': 'drdo-chess-hyderabad-apprentice-25-2026',
        'watch_words': 'CHESS/75/75500/APPR/Advt-4/2026\nCHESS',
        'summary_hi': (
            'सीटें: कुल 25 अप्रेंटिस – ग्रेजुएट (B.E./B.Tech) 10: कंप्यूटर साइंस/IT 2, इलेक्ट्रॉनिक्स 3, मैकेनिकल 3, केमिकल 2; डिप्लोमा 15: कंप्यूटर/IT 5, इलेक्ट्रॉनिक्स 4, मैकेनिकल 5, केमिकल 1; DRDO की प्रयोगशाला CHESS, हैदराबाद\n'
            'योग्यता: संबंधित शाखा में नियमित B.E./B.Tech या डिप्लोमा, 2022 से 2026 के बीच पास; स्नातकोत्तर और 1 वर्ष या अधिक अनुभव/प्रशिक्षण वाले पात्र नहीं\n'
            'स्टाइपेंड: ग्रेजुएट ₹12,300, डिप्लोमा ₹10,900 प्रति माह; प्रशिक्षण 12 महीने\n'
            'चयन: कोई परीक्षा नहीं – योग्यता परीक्षा के प्रतिशत अंकों से\n'
            'आवेदन: पहले nats.education.gov.in पर पंजीकरण, फिर Annexure-A फॉर्म भरकर दस्तावेज़ों के साथ स्पीड पोस्ट से निदेशक, CHESS, RCI कैंपस, विज्ञानकंचा, हैदराबाद-500069 को; केवल ऑफलाइन\n'
            'अंतिम तिथि: एम्प्लॉयमेंट न्यूज़ में विज्ञापन से 21 दिन; DRDO वेबसाइट पर अंतिम तिथि 31 दिसंबर 2026'
        ),
        'location': ('RCI Campus, PO Vignyana Kancha', 'Hyderabad', 'Telangana', '500069'),
        'qualification': '12th',
        'state': 'Telangana',
        'title': 'DRDO CHESS Hyderabad Apprentice 2026: 25 Slots for B.E./B.Tech and Diploma Engineers',
        'organization': 'drdo-chess',
        'category': 'defence',
        'vacancies': 25,
        'application_start_date': datetime.date(2026, 12, 10),
        'application_end_date': datetime.date(2026, 12, 31),
        'exam_date': None,
        'max_age': None,
        'min_age': None,
        'salary_min': Decimal('10900'),
        'salary_max': Decimal('12300'),
        'application_fee': None,
        'application_link': 'https://nats.education.gov.in',
        'meta_description': (
            'DRDO CHESS Hyderabad apprentices: 10 B.E./B.Tech and 15 diploma seats (2022-2026 pass-outs), stipend '
            'Rs 10,900-12,300, merit-based. Post by 31 Dec.'
        ),
        'eligibility': (
            'Graduate apprentices: a regular B.E. or B.Tech in one of the listed branches. Computer group: Computer '
            'Science and Engineering, Communication and Computer Engineering, Computer Science and IT, Computer Science '
            'and Systems Engineering, Computer Technology and IT, Information and Communication Technology, Information '
            'Science and Engineering. Electronics group: Electronics, Electronics and Telecommunication, Instrumentation, '
            'Electrical and Electronics, Electronics and Communication, Electronics and Instrumentation, Applied '
            'Electronics and Instrumentation, Control, Electronics and Computer, Embedded Systems. Mechanical group: '
            'Mechanical, Manufacturing, Manufacturing Process and Automation, Marine, Material Science, Mechanical and '
            'Production, Mechanical (Refrigeration and Air-Conditioning), Mechatronics. Chemical group: Chemical '
            'Engineering or Chemical Technology.\n\n'
            'Technician (diploma) apprentices: a regular diploma in Computer Science, IT or Communication; Electronics, '
            'Telecommunication, Instrumentation, Electrical and Electronics or Electronics and Communication; '
            'Mechanical, Manufacturing or Production; or Chemical Engineering or Chemical Technology.\n\n'
            'For both: you must have passed in 2022, 2023, 2024, 2025 or 2026 as a regular candidate. Post-graduates '
            'cannot apply, and neither can anyone with one year or more of training or job experience after the '
            'qualification. You must be registered on the NATS 2.0 portal. Reservation for SC, ST and OBC follows the '
            'apprenticeship rules.'
        ),
        'description': (
            'The Centre for High Energy Systems and Sciences (CHESS), a DRDO laboratory in Hyderabad, is engaging '
            'apprentices for one year under the Apprentices Act, 1961, through advertisement No. '
            'CHESS/75/75500/APPR/Advt-4/2026 dated 1 December 2026. Training does not give any right to a job in '
            'DRDO.\n\n'
            'Seats: 25 in all. Graduate (degree) apprentices 10: computer science and IT branches 2, electronics '
            'branches 3, mechanical branches 3 and chemical 2; stipend Rs 12,300 a month. Technician (diploma) '
            'apprentices 15: computer science and IT 5, electronics 4, mechanical 5 and chemical 1; stipend Rs 10,900 a '
            'month. CHESS may change the number of seats.\n\n'
            'Selection: no exam. Candidates are chosen on the percentage of marks in the qualifying degree or diploma. '
            'Selected candidates must bring a medical fitness certificate and their original documents when they join; '
            'credentials are checked before the apprenticeship contract is made. No travel allowance, accommodation or '
            'transport is provided.\n\n'
            'How to apply (offline only): first register on the NATS 2.0 portal (nats.education.gov.in); applications '
            'from unregistered candidates are rejected. Then download the application form (Annexure-A) from the CHESS '
            'notice on drdo.gov.in, type it out, and send it by speed post with self-attested copies of your '
            'qualification, proof of birth and caste certificate, in an envelope marked "Applications for the Vacancy '
            'of Apprenticeship", to: The Director, Centre for High Energy Systems and Sciences (CHESS), DRDO, RCI '
            'Campus, PO Vignyana Kancha, Hyderabad 500069. Applications by email are not accepted. The notice sets the '
            'last date as 21 days from its publication in Employment News; the DRDO vacancies page lists 31 December '
            '2026 as the end date, so post your form well before then.'
        ),
    },
    {
        'source': (
            'Bank of Maharashtra notification AX1/HRM/Generalist Officer/Phase II/2026-27 dated 15.12.2026 '
            '"Recruitment of Generalist Officers in Scale II - Project 2026-27" (23 pages) and the corrigendum of '
            '15.12.2026 on exam centres, both from bankofmaharashtra.bank.in/current-openings'
        ),
        'slug': 'bank-of-maharashtra-generalist-officer-ii-2026',
        'watch_words': 'Generalist Officer\nbomgeooct26',
        'summary_hi': (
            'पद: जनरलिस्ट ऑफिसर स्केल II, कुल 500 स्थायी पद (SC 75, ST 37, OBC 135, EWS 50, सामान्य 203; इनमें 20 दिव्यांग)\n'
            'योग्यता: किसी भी विषय में स्नातक/इंटीग्रेटेड डुअल डिग्री या चार्टर्ड अकाउंटेंट, और किसी शेड्यूल्ड सरकारी या निजी बैंक में ऑफिसर के रूप में योग्यता के बाद कम से कम 3 वर्ष का स्थायी पूर्णकालिक अनुभव (संविदा अनुभव मान्य नहीं)\n'
            'आयु (31 अक्टूबर 2026 को): 22 से 35 वर्ष; SC/ST 5, OBC (NCL) 3, दिव्यांग 10 से 15 वर्ष की छूट\n'
            'वेतन (मूल): ₹64,820–93,960 और DA, HRA आदि भत्ते; 6 महीने की परिवीक्षा, 2 वर्ष का ₹3 लाख का बॉन्ड\n'
            'चयन: ऑनलाइन परीक्षा (150 प्रश्न, 150 अंक, 2 घंटे, 0.25 नकारात्मक अंक), फिर 1:3 के अनुपात में साक्षात्कार; अंतिम मेरिट 75:25\n'
            'शुल्क: सामान्य, EWS, OBC ₹1,180; SC, ST, दिव्यांग ₹118 (GST सहित)\n'
            'आवेदन: 16 से 31 दिसंबर 2026 तक केवल ऑनलाइन (bankofmaharashtra.bank.in > Current Openings)'
        ),
        'location': ('Montclaire, 134/1, Baner-Pashan Link Road, Pashan', 'Pune', 'Maharashtra', '411021'),
        'qualification': 'graduate',
        'state': '',
        'title': 'Bank of Maharashtra Generalist Officer Scale II Recruitment 2026 (500 Posts)',
        'organization': 'bank-of-maharashtra',
        'category': 'bank',
        'vacancies': 500,
        'application_start_date': datetime.date(2026, 12, 16),
        'application_end_date': datetime.date(2026, 12, 31),
        'exam_date': None,
        'max_age': 35,
        'min_age': 22,
        'salary_min': Decimal('64820'),
        'salary_max': Decimal('93960'),
        'application_fee': Decimal('1180'),
        'application_link': 'https://ibpsreg.ibps.in/bomgeooct26/',
        'meta_description': (
            'Bank of Maharashtra 2026: 500 Generalist Officer Scale II posts for graduates with 3 years of bank '
            'officer experience. Age 22-35. Apply online by 31 Dec 2026.'
        ),
        'eligibility': (
            'All conditions are counted on 31 October 2026.\n\n'
            'Education: a bachelor\'s degree or integrated dual degree in any subject from a university or institute '
            'recognised by the Government of India or its regulators, or Chartered Accountant. CMA, CFA or ICWA is '
            'desirable but not required. Enter your graduation percentage to two decimals; if you got a CGPA, convert '
            'it to a percentage and keep the university\'s conversion certificate for the interview. Percentages are '
            'not rounded up (59.99% counts as less than 60%).\n\n'
            'Experience: at least 3 years of work as an officer in a scheduled public sector or scheduled private '
            'sector bank, after getting the qualifying degree. Only full-time experience as a permanent employee '
            'counts; contract service does not, and a gap in service can lead to cancellation. Experience in credit '
            'or as a branch head or in-charge is preferred.\n\n'
            'Age: 22 to 35 years. Upper age relaxation: SC/ST 5 years, OBC (non-creamy layer) 3 years, PwBD 10 years '
            '(OBC 13, SC/ST 15), 5 years for ex-servicemen and commissioned officers (including ECOs and SSCOs) with 5 '
            'years of military service, and 5 years for persons affected by the 1984 riots.\n\n'
            'Nationality: Indian citizen, or a subject of Nepal or Bhutan, or another category listed in the notice '
            'with a Government of India eligibility certificate. Candidates with an adverse character report, or who '
            'were found guilty in a departmental inquiry, cannot apply.'
        ),
        'description': (
            'Bank of Maharashtra, a public sector bank, is recruiting 500 Generalist Officers in Middle Management '
            'Scale II under its notification AX1/HRM/Generalist Officer/Phase II/2026-27 dated 15 December 2026. '
            'These are permanent posts for experienced bankers: selected officers work in branches as Branch Manager '
            'or officer and can be posted anywhere in India. The work covers branch operations and customer service, '
            'appraising and monitoring retail, agriculture and MSME loans, recovery, KYC and AML compliance, reports, '
            'and bringing in deposits and new customers.\n\n'
            'Posts by category: SC 75, ST 37, OBC 135, EWS 50 and UR 203 (total 500), including 5 posts each for '
            'orthopedically challenged, visually impaired, hearing impaired and intellectual or multiple disability '
            'candidates. The bank says the number is provisional and may change.\n\n'
            'Pay: Scale II basic pay of Rs 64,820 rising to Rs 93,960 (64820-2340/1-67160-2680/10-93960), plus DA, HRA '
            'or lease rent, CCA, medical and other allowances as per bank rules. Probation is 6 months, and selected '
            'candidates sign a bond of Rs 3 lakh to serve at least 2 years.\n\n'
            'Selection: an online test, screening of documents, and an interview. The online test has 150 questions '
            'for 150 marks in 2 hours, with separate timing for each section: English Language 20 questions (20 '
            'minutes), Quantitative Aptitude 20 (20 minutes), Reasoning Ability 20 (20 minutes) and Professional '
            'Knowledge 90 on banking and management (60 minutes). A quarter of the marks for a question is cut for each '
            'wrong answer; blank answers lose nothing. About three candidates per post are called for a 100-mark '
            'interview. The test and interview are weighted 75:25 in the final merit list. The minimum mark in each is '
            '50% for UR and EWS and 45% for SC, ST, OBC and PwBD. If few people apply, the bank may skip the online '
            'test and select through interview only.\n\n'
            'Exam centres: a corrigendum dated 15 December 2026 revised the centre list. It now includes Guntur/'
            'Vijayawada, Visakhapatnam and Kurnool (Andhra Pradesh), Shimla and Bilaspur (Himachal Pradesh), Dehradun '
            'and Haldwani (Uttarakhand), Mapusa (Goa), and centres in Assam, Bihar, Chandigarh, Chhattisgarh, Delhi '
            'NCR, Gujarat, Jharkhand, Karnataka, Kerala, Madhya Pradesh, Maharashtra (ten cities), Odisha, Rajasthan, '
            'Tamil Nadu, Telangana, Uttar Pradesh and West Bengal. The bank may allot any centre; change requests are '
            'not accepted.\n\n'
            'Fee (non-refundable, online only): Rs 1,000 plus GST = Rs 1,180 for UR, EWS and OBC; Rs 100 plus GST = Rs '
            '118 for SC, ST and PwBD.\n\n'
            'How to apply: go to bankofmaharashtra.bank.in/current-openings and open the "Application Link" under '
            '"Recruitment of Generalist Officers in Scale II ~ Project 2026-27". Register, then upload your photo, '
            'signature, left thumb impression and a handwritten declaration (in English, not in capital letters), '
            'along with a short resume, ID and address proof, date of birth proof and the other documents the notice '
            'lists, and pay the fee. Apply only once. Online application and fee payment are open from 16 December '
            'to 31 December 2026; the exam or interview date will be announced later. For help, email '
            'bomrpcell@bankofmaharashtra.bank.in with "Recruitment of Generalist Officers in Scale II in Bank of '
            'Maharashtra 2026-27" in the subject.'
        ),
    },
    {
        'source': (
            'CGSSB detailed advertisement (Vistrit Vigyapan) for Group-1 Class III Engineering Service, exam code '
            'G10027 (18 pages), press note No. SSB/Exam F-20/2026/4941 dated 15.12.2026 and short advertisement No. '
            'SSB/Exam/2026/2342 dated 23.11.2026, all from cgssb.cgstate.gov.in'
        ),
        'slug': 'cgssb-sub-engineer-g10027-2026',
        'watch_words': 'G10027\nउप अभियंता',
        'summary_hi': (
            'पद: उप अभियंता, कुल 215 – सिविल 197, विद्युत 17, विद्युत/यांत्रिकी 1 (परीक्षा कोड G10027); जल संसाधन विभाग में सबसे अधिक 100 पद\n'
            'योग्यता: संबंधित शाखा (सिविल/इलेक्ट्रिकल/मैकेनिकल) में तीन वर्षीय डिप्लोमा या B.E./B.Tech, आवेदन की अंतिम तिथि तक\n'
            'आयु (1 जनवरी 2026 को): न्यूनतम 21 वर्ष; अधिकतम 30 वर्ष, छत्तीसगढ़ के मूल निवासियों के लिए 35 और 31.12.2028 तक 5 वर्ष अतिरिक्त छूट; SC/ST/OBC 5 वर्ष, राज्य की महिलाओं को 10 वर्ष; सभी छूट मिलाकर अधिकतम 45 वर्ष\n'
            'वेतन: लेवल-8 (वेतन बैंड ₹9,300–34,800, ग्रेड पे ₹4,200); कुछ पद लेवल-10 (ग्रेड पे ₹4,400)\n'
            'परीक्षा: 14 मार्च 2027, सुबह 10:00 से 12:15, 5 संभागीय मुख्यालयों में; हर गलत उत्तर पर 1/4 अंक कटेगा; न्यूनतम अंक अनारक्षित 33%, आरक्षित व दिव्यांग 23%\n'
            'शुल्क: सामान्य ₹350, OBC ₹250, SC/ST/दिव्यांग ₹200; परीक्षा देने वाले छत्तीसगढ़ के मूल निवासियों को शुल्क वापस\n'
            'आवेदन: 15 दिसंबर 2026 से 8 जनवरी 2027 शाम 5 बजे तक (cgssb.cgstate.gov.in); सुधार 9–11 जनवरी 2027'
        ),
        'location': ('North Block, Sector-19, Atal Nagar', 'Nava Raipur', 'Chhattisgarh', '492002'),
        'qualification': '12th',
        'state': 'Chhattisgarh',
        'title': 'CGSSB Sub Engineer Recruitment 2026 (215 Posts, Civil and Electrical, Exam G10027)',
        'organization': 'cgssb',
        'category': 'engineering',
        'vacancies': 215,
        'application_start_date': datetime.date(2026, 12, 15),
        'application_end_date': datetime.date(2027, 1, 8),
        'exam_date': datetime.date(2027, 3, 14),
        'max_age': 30,
        'min_age': 21,
        'salary_min': None,
        'salary_max': None,
        'application_fee': Decimal('350'),
        'application_link': 'https://cgssb.cgstate.gov.in/Post?PostID=G10027ONLINE',
        'meta_description': (
            'Chhattisgarh CGSSB Sub Engineer 2026: 215 civil and electrical posts for diploma or B.E. holders. '
            'Apply 15 Dec to 8 Jan 2027; exam 14 March 2027.'
        ),
        'eligibility': (
            'Education (by the last date of application): Sub Engineer (Civil) needs a three-year diploma or a B.E./'
            'B.Tech in Civil Engineering; Sub Engineer (Electrical) needs a three-year diploma or B.E./B.Tech in '
            'Electrical Engineering; Sub Engineer (Electrical/Mechanical) needs a three-year diploma or B.E./B.Tech '
            'in Electrical or Mechanical Engineering, all from a recognised institute.\n\n'
            'Age, counted on 1 January 2026: at least 21 years. The upper limit is 30 years, or 35 for local '
            'residents of Chhattisgarh. Until 31 December 2028, local residents (educated unemployed) get 5 more '
            'years on top of that. SC, ST and OBC candidates get 5 years, local women 10 years, and serving state '
            'government, corporation and board employees, contract staff and Home Guards may apply up to 45. Whatever '
            'combination of relaxations applies, no one can be older than 45.\n\n'
            'You are not eligible if you have more than one living spouse (or married a person who has one), were '
            'convicted of a crime against women, or married before the legal minimum age. Only candidates with a '
            'permanent benchmark disability certificate get the PwBD reservation.'
        ),
        'description': (
            'The Chhattisgarh Staff Selection Board (CGSSB, which has taken over from CG Vyapam under the Chhattisgarh '
            'Staff Selection Board Act 2026) is holding a written exam, code G10027, for 215 Sub Engineer posts in '
            'Group-1 Class III Engineering Service of the state government: Sub Engineer (Civil) 197, Sub Engineer '
            '(Electrical) 17 and Sub Engineer (Electrical/Mechanical) 1. All posts are state-level.\n\n'
            'Where the posts are: the Water Resources Department (Engineer-in-Chief office) has the largest share, '
            '100 civil posts. Other civil posts are in the Chhattisgarh State Agricultural Marketing (Mandi) Board '
            '(17 current and 7 backlog), the State Industrial Development Corporation, municipal corporations, '
            'Panchayat and Rural Development, the Tribal and Scheduled Caste Development Department, the State '
            'Warehousing Corporation, the Raipur Development Authority and Town and Country Planning. Electrical posts '
            'are with the Chief Electrical Inspector (13), Rural Engineering Service (3) and the Industrial '
            'Development Corporation (1). Each department and post has its own code (A01 to A09, B01 to B03, C01); '
            'you must list the codes you want in order of preference when you apply, and this order cannot be '
            'changed later.\n\n'
            'Pay: most posts are at Level 8 (pay band Rs 9,300 to 34,800 with grade pay Rs 4,200); the posts in the '
            'State Industrial Development Corporation are at Level 10 (grade pay Rs 4,400).\n\n'
            'Selection: a single written exam of multiple-choice questions on 14 March 2027, from 10:00 am to 12:15 '
            'pm, at the five divisional headquarters. Each right answer gets 1 mark and a quarter mark is cut for '
            'each wrong one; marks for any deleted question go to everyone. The minimum qualifying mark is 33% for '
            'unreserved candidates and 23% for reserved and PwBD candidates. Ties are broken by age (older first), '
            'then by marks in each part of the syllabus in order. CGSSB then publishes a final allotment list '
            '("List-B") post- and department-wise, based on marks, your preferences and reservation; there is no '
            'waiting list. Selected candidates must complete Aadhaar authentication and upload their documents within '
            '15 days, and the department then checks documents and medical fitness before issuing appointment '
            'letters. The selection is subject to the final order of the Supreme Court in SLP(C) No. 19668/2022.\n\n'
            'Fee (online): Rs 350 for general, Rs 250 for OBC, Rs 200 for SC, ST and PwBD candidates. Local '
            'residents of Chhattisgarh who sit the exam get the fee refunded to the same bank account it was paid '
            'from.\n\n'
            'How to apply: first create or update your profile on the CGSSB profile portal, then fill the online '
            'application for exam G10027 at cgssb.cgstate.gov.in from 15 December 2026 to 8 January 2027 (5:00 pm). '
            'Mistakes can be corrected from 9 to 11 January 2027 (5:00 pm). Admit cards are expected on 5 March 2027. '
            'The syllabus for each branch, exam instructions and the list of documents needed for each post are on '
            'the same exam page. Helpline: 0771-2972780.'
        ),
    },
    {
        'source': (
            'HPRCA Advertisement No. 16/2026 dated 16.12.2026 (Clerk LDR, Post Code 26062, 11 pages) and its '
            'corrigendum HPRCA-H(3)-PC-91/2026 dated 19.12.2026, both from hprca.hp.gov.in/advertisements'
        ),
        'slug': 'hprca-clerk-ldr-26062-advt-16-2026',
        'watch_words': '16/2026\n26062',
        'summary_hi': (
            'पद: क्लर्क (LDR – सीमित सीधी भर्ती), नियमित आधार पर, सचिवालय प्रशासन विभाग; कुल 17 (सामान्य 13, SC 4), पोस्ट कोड 26062\n'
            'कौन आवेदन कर सकता है: केवल हिमाचल प्रदेश सरकार के विभागों के नियमित श्रेणी-IV (Class-IV) कर्मचारी जिनकी 5 वर्ष की सेवा हो (या नियमित सेवा के साथ दैनिक वेतन/अनुबंध की लगातार सेवा मिलाकर 5 वर्ष); विधानसभा, हाईकोर्ट, लोक सेवा आयोग, बोर्ड-निगम आदि के कर्मचारी पात्र नहीं\n'
            'योग्यता: स्नातक, कंप्यूटर पर अंग्रेज़ी टाइपिंग 30 या हिंदी टाइपिंग 25 शब्द प्रति मिनट, वर्ड प्रोसेसिंग का ज्ञान\n'
            'आयु: 18 से 45 वर्ष (1 जनवरी 2026 को); 19 दिसंबर के शुद्धिपत्र के अनुसार पहले से सरकारी सेवा में कार्यरत उम्मीदवारों पर ऊपरी आयु सीमा लागू नहीं\n'
            'वेतन: HP पे मैट्रिक्स लेवल-3 और ₹800 सचिवालय वेतन\n'
            'चयन: 120 अंकों की CBT/लिखित परीक्षा (1.5 घंटे), फिर क्वालिफाइंग टाइपिंग टेस्ट\n'
            'शुल्क: सभी वर्गों के लिए ₹800\n'
            'आवेदन: 21 दिसंबर 2026 से 15 जनवरी 2027 रात 11:59 बजे तक (hprca.hp.gov.in, पहले OTR पंजीकरण)'
        ),
        'location': ('', 'Hamirpur', 'Himachal Pradesh', '177001'),
        'qualification': 'graduate',
        'state': 'Himachal Pradesh',
        'title': 'HPRCA Clerk LDR Recruitment 2026 (17 Posts, Advt 16/2026, for HP Class-IV Employees)',
        'organization': 'hprca',
        'category': 'state-psc',
        'vacancies': 17,
        'application_start_date': datetime.date(2026, 12, 21),
        'application_end_date': datetime.date(2027, 1, 15),
        'exam_date': None,
        'max_age': 45,
        'min_age': 18,
        'salary_min': None,
        'salary_max': None,
        'application_fee': Decimal('800'),
        'application_link': 'https://hprca.hp.gov.in',
        'meta_description': (
            'HPRCA Clerk LDR 2026: 17 Secretariat Clerk posts only for regular Class-IV employees of HP government '
            'departments. Apply 21 Dec to 15 Jan 2027.'
        ),
        'eligibility': (
            'This is a Limited Direct Recruitment (LDR): it is not open to the general public. Eligibility is counted '
            'on the closing date, 15 January 2027.\n\n'
            'Service: you must be a regular Class-IV employee of a Himachal Pradesh government department with five '
            'years of service, or five years of regular service combined with continuous service on daily wages or '
            'on contract (as amended by the corrigendum of 19 December 2026). Employees of the HP Vidhan Sabha, the '
            'High Court and its subordinate offices, the HP Administrative Tribunal, the HP Public Service '
            'Commission, and boards, corporations and autonomous bodies cannot apply.\n\n'
            'Education and skills: a bachelor\'s degree from a recognised university; a typing speed on a computer '
            'of at least 30 words per minute in English or 25 in Hindi; knowledge of word processing; and anything '
            'else required by the Clerk recruitment and promotion rules of the Secretariat Administration Services. '
            'Knowledge of the customs and dialects of Himachal Pradesh is desirable. You must have passed '
            'matriculation and 10+2 from a school in Himachal Pradesh unless you are a bona fide Himachali.\n\n'
            'Age: 18 to 45 years on 1 January 2026. The corrigendum adds that the upper age limit does not apply to '
            'candidates already in government service, including those appointed on ad hoc or contract basis, '
            'unless they were already over-age when they were first appointed.'
        ),
        'description': (
            'The Himachal Pradesh Rajya Chayan Aayog (HPRCA), Hamirpur, has advertised 17 regular posts of Clerk in '
            'the Secretariat Administration Department under Advertisement No. 16/2026 (Post Code 26062). These '
            'posts are filled by Limited Direct Recruitment, a channel that lets serving Class-IV staff of HP '
            'government departments move up to a clerical post. Of the 17 posts, 13 are general (unreserved) and 4 '
            'are for Scheduled Caste (unreserved) candidates. HPRCA says the number may change, and similar '
            'requisitions received up to 31 March 2027 or the exam date may be added.\n\n'
            'Pay: Level 3 of the pay matrix under the HP Civil Services (Revised Pay) Rules, 2022, plus a Secretariat '
            'pay of Rs 800 a month.\n\n'
            'Selection: a computer-based or written screening test of 120 multiple-choice questions (1 mark each) '
            'in one and a half hours, followed by a typing test that only needs to be passed. The test covers the '
            'subjects of the qualifying degree, general knowledge including Himachal Pradesh and current affairs, '
            'everyday science, reasoning, social science, general English and Hindi of matric standard, and word '
            'processing on a computer. The minimum mark is 45% for general and 40% for SC, ST, OBC and wards of '
            'freedom fighters; HPRCA may lower these by up to 5 points if too few qualify. Because fewer than 30 posts '
            'are advertised, five candidates per post are shortlisted for the typing test by merit. A category-wise '
            'waiting list is kept for one year.\n\n'
            'Fee: Rs 800 for every category (Rs 100 exam fee plus Rs 700 processing fee), paid online. A four-day '
            'correction window opens after the closing date, with a Rs 100 fee.\n\n'
            'How to apply: register on HPRCA\'s One Time Registration (OTR) portal, then fill the Online Recruitment '
            'Application at hprca.hp.gov.in from 21 December 2026 (10:00 am) to 15 January 2027 (11:59 pm). Keep a '
            'printout of the form; you will need it with your original certificates at document verification. '
            'Reservation benefits apply only to bona fide residents of Himachal Pradesh.'
        ),
    },
    {
        'source': (
            'RLBCAU Jhansi Advertisement No. RLBCAU/09/2026 dated 17.11.2026 "Recruitment Notice for Various '
            'Positions" (31 pages), official PDF from rlbcau.ac.in (Recruitment > Regular)'
        ),
        'slug': 'rlbcau-jhansi-faculty-82-posts-09-2026',
        'watch_words': 'RLBCAU/09/2026',
        'summary_hi': (
            'पद: कुल 82 नियमित पद – प्रोफेसर 33, एसोसिएट प्रोफेसर 27, असिस्टेंट प्रोफेसर 21 और कंप्ट्रोलर 1; कृषि, पशु चिकित्सा, मत्स्य, वानिकी और बागवानी विषयों में (रानी लक्ष्मी बाई केंद्रीय कृषि विश्वविद्यालय, झांसी)\n'
            'योग्यता (असिस्टेंट प्रोफेसर): संबंधित विषय में कम से कम 60% अंकों के साथ मास्टर डिग्री और ICAR-ASRB/UGC-CSIR NET, या संबंधित विषय में PhD और NAAS रेटिंग 4.0 से अधिक वाली पत्रिकाओं में 2 शोध पत्र; पशु चिकित्सा विषयों के लिए B.V.Sc & A.H. (55%) और पशु चिकित्सा परिषद में पंजीकरण भी\n'
            'योग्यता (प्रोफेसर/एसोसिएट प्रोफेसर): PhD और क्रमशः 10 वर्ष/8 वर्ष का अनुभव तथा प्रकाशन\n'
            'आयु (अंतिम तिथि को, "preferably"): असिस्टेंट प्रोफेसर 40, एसोसिएट प्रोफेसर 47, प्रोफेसर 57 वर्ष से कम; आरक्षित वर्गों को नियमानुसार छूट\n'
            'वेतन: 7वें वेतन आयोग का अकादमिक लेवल – असिस्टेंट प्रोफेसर 10A, एसोसिएट प्रोफेसर 13A, प्रोफेसर 14\n'
            'चयन: स्कोर कार्ड से स्क्रीनिंग (इंटरव्यू के लिए कम से कम 60%), फिर साक्षात्कार; भार प्रोफेसर/एसोसिएट 70:30, असिस्टेंट प्रोफेसर 80:20\n'
            'शुल्क: ₹1,000; SC/ST/दिव्यांग ₹500; महिलाएँ निःशुल्क; हर पद के लिए अलग आवेदन\n'
            'अंतिम तिथि: ऑनलाइन 24 दिसंबर 2026 शाम 5 बजे तक; हस्ताक्षरित प्रिंटआउट डाक से 31 दिसंबर 2026 तक रजिस्ट्रार, RLBCAU, ग्वालियर रोड, झांसी-284003 पहुँचना चाहिए'
        ),
        'location': ('Gwalior Road', 'Jhansi', 'Uttar Pradesh', '284003'),
        'qualification': 'pg',
        'state': 'Uttar Pradesh',
        'title': 'RLBCAU Jhansi Professor, Assistant Professor Recruitment 2026 (82 Posts, Advt 09/2026)',
        'organization': 'rlbcau',
        'category': 'teaching',
        'vacancies': 82,
        'application_start_date': datetime.date(2026, 11, 18),
        'application_end_date': datetime.date(2026, 12, 24),
        'exam_date': None,
        'max_age': 40,
        'min_age': None,
        'salary_min': None,
        'salary_max': None,
        'application_fee': Decimal('1000'),
        'application_link': 'https://rlbcaurec.samarth.edu.in/',
        'meta_description': (
            'RLBCAU Jhansi 2026: 82 regular Professor, Associate Professor and Assistant Professor posts in '
            'agriculture and veterinary science. Apply online by 24 Dec 2026.'
        ),
        'eligibility': (
            'Age is counted on the last date of the advertisement. The limits are "preferable" rather than strict, '
            'and SC, ST, OBC and PwBD candidates get relaxation as per UGC and Government of India rules.\n\n'
            'Assistant Professor (Academic Level 10A, preferably under 40): a master\'s degree in the relevant '
            'subject with at least 60% marks (or equivalent grade) and the National Eligibility Test (NET) of '
            'ICAR-ASRB or UGC-CSIR; or a doctorate in the relevant subject with two research papers in journals with '
            'a NAAS rating above 4.0. For veterinary subjects you also need a recognised veterinary qualification, '
            'registration with a State Veterinary Council or the Veterinary Council of India, and a B.V.Sc. & A.H. '
            'with at least 55%.\n\n'
            'Associate Professor (Academic Level 13A, preferably under 47): a doctorate in the relevant subject, 8 '
            'years of experience as a scientist, lecturer or extension specialist (or equivalent in PB-3), and '
            'published work. Veterinary subjects also need the veterinary registration, B.V.Sc. & A.H. (55%) and a '
            'veterinary master\'s (55%).\n\n'
            'Professor (Level 14, preferably under 57): a doctorate, 10 years of experience of which 8 years in '
            'PB-3 and 2 years as Associate Professor or Senior Scientist (or equivalent in PB-4), and at least 10 '
            'publications. Veterinary subjects carry the same added requirements as above.\n\n'
            'Comptroller (Level 14): a master\'s degree with 55% and 15 years of experience as described in the '
            'notice; it can be filled by direct recruitment, deputation or contract.'
        ),
        'description': (
            'Rani Lakshmi Bai Central Agricultural University (RLBCAU), Jhansi, a central university set up by an '
            'Act of Parliament in 2014, has advertised 82 regular posts under Advertisement No. RLBCAU/09/2026 '
            'dated 17 November 2026: 33 Professors, 27 Associate Professors, 21 Assistant Professors and one '
            'Comptroller.\n\n'
            'Subjects: the posts cover agricultural economics, engineering and extension, agronomy, entomology, '
            'plant pathology, genetics and plant breeding, soil science, fruit science, floriculture, plantation '
            'and spice crops, post-harvest management, molecular biology, forestry (forest biology, products, '
            'protection and resource management), fisheries and aquaculture, and a large group of veterinary '
            'subjects such as animal nutrition, livestock production and products, veterinary medicine, surgery, '
            'pathology, parasitology, pharmacology, public health and extension. Each subject and level has its '
            'own post code (P-1 to P-33, ASP-1 to ASP-27, AP-1 to AP-21, C-1), and a few posts are reserved for '
            'PwBD candidates. Reservation: Professor 14 UR, 9 OBC, 5 SC, 2 ST, 3 EWS; Associate Professor 10 UR, 6 '
            'OBC, 5 SC, 2 ST, 4 EWS; Assistant Professor 6 UR, 5 OBC, 4 SC, 3 ST, 3 EWS. Some posts are backlog '
            'vacancies or re-advertised.\n\n'
            'Pay: 7th Pay Commission academic pay levels: Level 10A for Assistant Professor, 13A for Associate '
            'Professor and 14 for Professor and Comptroller.\n\n'
            'Selection: applications are screened with a score card for each post (degrees, experience, '
            'publications and so on). Only candidates with at least 60% in screening are called for interview, '
            'about three per post, and call letters are sent by email only. The final result weights screening and '
            'interview 70:30 for Professor and Associate Professor, and 80:20 for Assistant Professor.\n\n'
            'Fee: Rs 1,000 per post; Rs 500 for SC, ST and PwBD; women pay nothing, and there is no fee for the '
            'Comptroller post. Pay online only; the fee is not refunded.\n\n'
            'How to apply: apply online through the university website (Samarth portal), with a separate form and '
            'fee for each post, from 18 November to 24 December 2026 (5:00 pm). Then send a signed printout of the '
            'application with all the enclosures you uploaded, by Indian Post, to the Registrar, Rani Lakshmi Bai '
            'Central Agricultural University, Gwalior Road, Jhansi 284003, so that it reaches by 31 December 2026. '
            'Write "Application for the post of ..." and the post code on the envelope, or the form will be '
            'rejected. Candidates in government or public sector service must apply through proper channel and '
            'upload a no-objection certificate with the online form.'
        ),
    },
    {
        'source': (
            'HPRCA Advertisement No. 20/2026 dated 19.12.2026 (Assistant Forest Guards, Post Code 26084, 14 pages), '
            'from hprca.hp.gov.in/advertisements'
        ),
        'slug': 'hprca-assistant-forest-guard-468-advt-20-2026',
        'watch_words': '20/2026\n26084',
        'summary_hi': (
            'पद: सहायक वन रक्षक (Assistant Forest Guard), कुल 468 पद, 13 वन वृत्तों (Forest Circle) में – सबसे अधिक मंडी 64, शिमला 51, नाहन 50; इनमें वन मित्रों के लिए अलग कोटा\n'
            'नियुक्ति: नियमित नहीं – वन विभाग की योजना के तहत लगभग 5 वर्ष के लिए, ₹16,000 प्रति माह निश्चित मानदेय\n'
            'योग्यता: 12वीं पास; हिमाचल का मूल निवासी (बोनाफाइड) और संबंधित वन वृत्त का स्थायी निवासी\n'
            'आयु (1 जनवरी 2026 को): 18 से 35 वर्ष; हिमाचल के SC/ST/OBC/दिव्यांग, सरकारी कर्मचारी और पूर्व सैनिकों को 5 वर्ष की छूट\n'
            'शारीरिक मानक: पुरुष ऊँचाई 165 सेमी, छाती 79 सेमी (+5); महिला ऊँचाई 150 सेमी, छाती 74 सेमी (+5); ST को छूट\n'
            'शारीरिक परीक्षा (क्वालिफाइंग): पुरुष 1.6 किमी 6 मिनट 15 सेकंड में, 6 पुल-अप, 9 फुट खाई; महिला 1.6 किमी 8 मिनट में, 9 फुट लंबी कूद, ज़िग-ज़ैग बैलेंस; वन मित्रों को छूट\n'
            'चयन: पहले शारीरिक परीक्षा, फिर 120 प्रश्नों की लिखित/CBT परीक्षा; हर वृत्त की अलग मेरिट सूची\n'
            'शुल्क: सभी वर्ग ₹800\n'
            'आवेदन: 26 दिसंबर 2026 से 27 जनवरी 2027 रात 11:59 बजे तक (hprca.hp.gov.in, पहले OTR पंजीकरण)'
        ),
        'location': ('', 'Hamirpur', 'Himachal Pradesh', '177001'),
        'qualification': '12th',
        'state': 'Himachal Pradesh',
        'title': 'HP Assistant Forest Guard Recruitment 2026 (468 Posts, HPRCA Advt 20/2026)',
        'organization': 'hprca',
        'category': 'state-psc',
        'vacancies': 468,
        'application_start_date': datetime.date(2026, 12, 26),
        'application_end_date': datetime.date(2027, 1, 27),
        'exam_date': None,
        'max_age': 35,
        'min_age': 18,
        'salary_min': Decimal('16000'),
        'salary_max': Decimal('16000'),
        'application_fee': Decimal('800'),
        'application_link': 'https://hprca.hp.gov.in',
        'meta_description': (
            'HP Assistant Forest Guard 2026: 468 posts in 13 forest circles for 12th pass Himachalis, Rs 16,000 a '
            'month. Apply 26 Dec 2026 to 27 Jan 2027.'
        ),
        'eligibility': (
            'Eligibility is counted on the closing date, 27 January 2027 (age on 1 January 2026).\n\n'
            'Education: 10+2 from a recognised board or university.\n\n'
            'Residence: you must be a bona fide Himachali and a permanent resident of the forest circle you apply '
            'for. You must also be physically fit and must never have been involved in a criminal act.\n\n'
            'Age: 18 to 35 years. Upper age relaxation of up to 5 years for SC, ST, OBC and PwBD candidates who are '
            'domiciles of Himachal Pradesh, for HP government employees and for HP ex-servicemen.\n\n'
            'Physical standards: men at least 165 cm tall with a chest of 79 cm unexpanded and 5 cm expansion; women '
            'at least 150 cm with a chest of 74 cm and 5 cm expansion. Scheduled Tribe candidates get up to 5 cm off '
            'the height and 4 cm off the chest. Serving Van Mitras are exempt from the physical standards and the '
            'physical test because they passed them when they were engaged.'
        ),
        'description': (
            'The Himachal Pradesh Rajya Chayan Aayog (HPRCA), Hamirpur, has advertised 468 posts of Assistant Forest '
            'Guard in the HP Forest Department under Advertisement No. 20/2026 (Post Code 26084). This is not a '
            'regular government post: selected candidates are engaged circle-wise for a tentative period of five '
            'years on a fixed honorarium of Rs 16,000 a month, under the Forest Department\'s scheme for engaging '
            'Assistant Forest Guards (notification of 27 October 2026, amended on 9 December 2026).\n\n'
            'Posts by forest circle: Mandi 64, Shimla 51, Nahan 50, Dharamshala 45, Hamirpur 44, Chamba 43, Rampur '
            '37, Kullu 34, Bilaspur 28, Solan 27, Wildlife Shimla 20, Wildlife Dharamshala 15 and Great Himalayan '
            'National Park (Shamshi) 10. In every circle roughly half of the posts are kept for Van Mitras, and the '
            'rest are open to other eligible candidates; each circle has its own category-wise break-up in the '
            'notice.\n\n'
            'Selection: first a physical standards and efficiency test, held circle-wise by Forest Department '
            'committees, which you only need to pass. Men must run 1.6 km in 6 minutes 15 seconds, do 6 pull-ups and '
            'clear a 9-foot ditch; women must run 1.6 km in 8 minutes, long-jump 9 feet and complete a zig-zag '
            'balance. Then a computer-based or written screening test of 120 one-mark multiple-choice questions in '
            'one and a half hours, scaled to 100, on general knowledge (including Himachal Pradesh), current affairs, '
            'everyday science, reasoning, social science, and English and Hindi of matric standard. The results go '
            'to the Principal Chief Conservator of Forests, and a separate merit list is made for each forest '
            'circle.\n\n'
            'Fee: Rs 800 for every category (Rs 100 exam fee plus Rs 700 processing fee), online only. A four-day '
            'correction window follows the closing date, with a Rs 100 fee.\n\n'
            'How to apply: register on HPRCA\'s One Time Registration (OTR) portal, then fill the Online Recruitment '
            'Application at hprca.hp.gov.in from 26 December 2026 (10:00 am) to 27 January 2027 (11:59 pm). '
            'Reservation benefits apply only to bona fide residents of Himachal Pradesh. Help: 01972-222204 or '
            'hp-rca@hp.gov.in on working days, 10 am to 5 pm.'
        ),
    },
    {
        'source': (
            'HPRCA Advertisement No. 19/2026 dated 17.12.2026 (Junior Coaches, Job Trainee, Post Codes 26070 to 26083, '
            '20 pages), from hprca.hp.gov.in/advertisements'
        ),
        'slug': 'hprca-junior-coach-job-trainee-advt-19-2026',
        'watch_words': '19/2026\nJunior Coach',
        'summary_hi': (
            'पद: जूनियर कोच (जॉब ट्रेनी), युवा सेवा एवं खेल विभाग, हिमाचल प्रदेश; कुल 14 पद, हर खेल में 1 – जिम फिटनेस (पुरुष, महिला), तैराकी (पुरुष, महिला), कुश्ती, टेबल टेनिस, बॉक्सिंग, कबड्डी, बैडमिंटन, वॉलीबॉल, लॉन टेनिस, जूडो, बास्केटबॉल, हॉकी\n'
            'नियुक्ति: जॉब ट्रेनी स्कीम-2025 के तहत, ₹23,000 प्रति माह निश्चित राशि\n'
            'योग्यता: स्नातक और संबंधित खेल में SAI संस्थान से एक वर्ष का कोचिंग डिप्लोमा (जिम फिटनेस के लिए SAI या UGC मान्य विश्वविद्यालय से स्ट्रेंथ कंडीशनिंग व फिटनेस डिप्लोमा); 10वीं और 12वीं हिमाचल के स्कूल से, यदि बोनाफाइड हिमाचली नहीं हैं\n'
            'आयु (1 जनवरी 2026 को): 18 से 45 वर्ष; हिमाचल के आरक्षित वर्गों को 5 वर्ष की छूट\n'
            'चयन: 120 अंकों की CBT/लिखित परीक्षा (1.5 घंटे)\n'
            'शुल्क: सभी वर्ग ₹800 (हर पद के लिए)\n'
            'आवेदन: 22 दिसंबर 2026 से 18 जनवरी 2027 रात 11:59 बजे तक (hprca.hp.gov.in)'
        ),
        'location': ('', 'Hamirpur', 'Himachal Pradesh', '177001'),
        'qualification': 'graduate',
        'state': 'Himachal Pradesh',
        'title': 'HPRCA Junior Coach (Job Trainee) Recruitment 2026 (14 Posts, Advt 19/2026)',
        'organization': 'hprca',
        'category': 'state-psc',
        'vacancies': 14,
        'application_start_date': datetime.date(2026, 12, 22),
        'application_end_date': datetime.date(2027, 1, 18),
        'exam_date': None,
        'max_age': 45,
        'min_age': 18,
        'salary_min': Decimal('23000'),
        'salary_max': Decimal('23000'),
        'application_fee': Decimal('800'),
        'application_link': 'https://hprca.hp.gov.in',
        'meta_description': (
            'HPRCA Junior Coach 2026: 14 Job Trainee posts in 12 sports for graduates with a SAI coaching diploma, '
            'Rs 23,000 a month. Apply 22 Dec to 18 Jan 2027.'
        ),
        'eligibility': (
            'Eligibility is counted on the closing date, 18 January 2027 (age on 1 January 2026).\n\n'
            'Education: a bachelor\'s degree from a recognised or deemed university, and a one-year diploma in '
            'coaching in the sport concerned from an institution run by the Sports Authority of India (SAI). For the '
            'two Gym Fitness posts the diploma must be in Strength Conditioning and Fitness, from SAI or a '
            'UGC-recognised university. Outstanding sportspersons who have done well at state or national level are '
            'preferred. If you are not a bona fide Himachali, you must have passed matriculation and 10+2 from a '
            'school in Himachal Pradesh.\n\n'
            'Age: 18 to 45 years. Upper age relaxation of up to 5 years for SC, ST, OBC and PwBD candidates who are '
            'domiciles of Himachal Pradesh, for HP government employees and for HP ex-servicemen.'
        ),
        'description': (
            'The Himachal Pradesh Rajya Chayan Aayog (HPRCA), Hamirpur, has advertised 14 posts of Junior Coach '
            '(Job Trainee) for the Directorate of Youth Services and Sports, Himachal Pradesh, under Advertisement '
            'No. 19/2026. Selected candidates are engaged as Job Trainees under the state\'s Job Trainee Scheme 2025 '
            'on a consolidated fixed amount of Rs 23,000 a month.\n\n'
            'Posts (one each, with its post code and category): Gym Fitness Male 26070 (UR), Gym Fitness Female '
            '26071 (UR), Swimming Male 26072 (UR), Swimming Female 26073 (SC), Wrestling 26074 (OBC), Table Tennis '
            '26075 (UR), Boxing 26076 (EWS), Kabaddi 26077 (SC), Badminton 26078 (UR), Volleyball 26079 (OBC), Lawn '
            'Tennis 26080 (UR), Judo 26081 (UR), Basketball 26082 (UR) and Hockey 26083 (OBC). Apply separately for '
            'each post you want.\n\n'
            'Selection: a computer-based or written screening test of 120 one-mark multiple-choice questions in one '
            'and a half hours, covering the subject of the qualification (coaching in your sport) plus general '
            'knowledge including Himachal Pradesh, current affairs, everyday science, reasoning, social science, and '
            'English and Hindi of matric standard.\n\n'
            'Fee: Rs 800 for every category (Rs 100 exam fee plus Rs 700 processing fee), online only. A four-day '
            'correction window follows the closing date, with a Rs 100 fee.\n\n'
            'How to apply: register on HPRCA\'s One Time Registration (OTR) portal, then fill the Online Recruitment '
            'Application at hprca.hp.gov.in from 22 December 2026 (10:00 am) to 18 January 2027 (11:59 pm). '
            'Reservation benefits apply only to bona fide residents of Himachal Pradesh.'
        ),
    },
    {
        'source': (
            'TNPSC Notification No. 14/2026 (Advertisement No. 750) dated 04.12.2026, Combined Technical Services '
            'Examination (Non-Interview Posts) - II, 77 pages, from the TNPSC Exam Dashboard on tnpsc.gov.in'
        ),
        'slug': 'tnpsc-cts-non-interview-ii-14-2026',
        'watch_words': '14/2026\nNon - Interview Posts - II\nNon-Interview Posts - II',
        'summary_hi': (
            'भर्ती: TNPSC संयुक्त तकनीकी सेवा परीक्षा (नॉन-इंटरव्यू पद) - II, अधिसूचना संख्या 14/2026, कुल 1,166 पद\n'
            'मुख्य पद: TNPDCL (बिजली वितरण निगम) में असिस्टेंट इंजीनियर इलेक्ट्रिकल 539, मैकेनिकल 206, सिविल 108 और टेस्टर केमिकल 92; ग्रेटर चेन्नई कॉर्पोरेशन में AE सिविल 96\n'
            'योग्यता: संबंधित शाखा में B.E./B.Tech; टेस्टर के लिए B.Sc. रसायन; कुछ पदों के लिए CA/CMA, MBA/MSW या मत्स्य विज्ञान; कई पदों के लिए तमिल का पर्याप्त ज्ञान ज़रूरी\n'
            'आयु (1 जुलाई 2026 को): न्यूनतम 21 वर्ष; TNPDCL के AE पदों पर सामान्य वर्ग के लिए अधिकतम 35 वर्ष (BC/MBC 37, SC/ST 40); बाकी पदों पर आरक्षित वर्गों के लिए कोई ऊपरी सीमा नहीं\n'
            'परीक्षा: पेपर I (तमिल पात्रता परीक्षा, सामान्य अध्ययन, अभियोग्यता; OMR) और पेपर II (विषय पेपर, 300 अंक, CBT); मेरिट 450 अंकों पर; तिथि बाद में घोषित होगी\n'
            'शुल्क: एकमुश्त पंजीकरण ₹150 और परीक्षा शुल्क ₹100 (हर अतिरिक्त विषय पेपर पर ₹100); कुछ वर्गों को छूट\n'
            'आवेदन: 8 दिसंबर 2026 से 6 जनवरी 2027 रात 11:59 बजे तक (tnpscexams.in); सुधार 10–12 जनवरी 2027'
        ),
        'location': ('TNPSC Road, V.O.C. Nagar, Park Town', 'Chennai', 'Tamil Nadu', '600003'),
        'qualification': 'graduate',
        'state': 'Tamil Nadu',
        'title': 'TNPSC Combined Technical Services (Non-Interview Posts) II Recruitment 2026 (1,166 Posts, Notification 14/2026)',
        'organization': 'tnpsc',
        'category': 'engineering',
        'vacancies': 1166,
        'application_start_date': datetime.date(2026, 12, 8),
        'application_end_date': datetime.date(2027, 1, 6),
        'exam_date': None,
        'max_age': None,
        'min_age': 21,
        'salary_min': None,
        'salary_max': None,
        'application_fee': Decimal('100'),
        'application_link': 'https://www.tnpscexams.in',
        'meta_description': (
            'TNPSC CTS Non-Interview Posts II 2026: 1,166 posts, mostly Assistant Engineer in TNPDCL and Chennai '
            'Corporation. Apply 8 Dec to 6 Jan 2027.'
        ),
        'eligibility': (
            'Education, post by post: Assistant Engineer (Civil, Mechanical or Electrical) needs a degree (B.E./'
            'B.Tech) in that branch; the Electrical post in the Small Industries Development Corporation also needs '
            'the Electrical Inspectorate "C" certificate (or must get it before probation ends). Tester (Chemical) '
            'needs a B.Sc. in Chemistry. Assistant Accounts Officer needs a degree and must have passed the final '
            'CA or Cost Accountant (CMA) exam. Executive (P&A) needs an MSW, MBA, M.A. Sociology or a master\'s in '
            'personnel management and industrial relations. Deputy Manager (Fisheries) needs a B.F.Sc. or an M.Sc. '
            'in Zoology, Marine Biology, Coastal Aquaculture, Mariculture, Oceanography or a similar subject. For '
            'the posts in the Tamil Nadu Power Distribution Corporation (TNPDCL) and for Assistant Accounts Officer '
            'you must have adequate knowledge of Tamil when the notification was issued; for the TNPDCL engineer '
            'posts, those who did apprenticeship training with the electricity board get preference when marks are '
            'equal. Everyone also sits the Tamil Eligibility Test in Paper I.\n\n'
            'Age, counted on 1 July 2026: at least 21. For the three TNPDCL Assistant Engineer posts (codes 3266, '
            '3267 and 3268) the upper limit is 35 for "Others", 37 for BC, BCM, MBC and DC candidates and 40 for '
            'SC, SC(A) and ST candidates, with further concessions for persons with benchmark disability and '
            'ex-servicemen. For all the other posts, and for the reserved communities in most of them, there is no '
            'maximum age, which TNPSC explains as not having completed 60 years. Check the age table in the '
            'notification against your own post and community.'
        ),
        'description': (
            'The Tamil Nadu Public Service Commission (TNPSC) has issued Notification No. 14/2026 (Advertisement '
            'No. 750) dated 4 December 2026 for the Combined Technical Services Examination (Non-Interview Posts) - '
            'II. It covers 1,166 vacancies in 16 posts across Tamil Nadu state corporations, boards and the Greater '
            'Chennai Corporation. There is no interview: selection is by written exam and certificate verification.\n\n'
            'Biggest openings: Tamil Nadu Power Distribution Corporation Limited (TNPDCL) has Assistant Engineer '
            '(Electrical) 539, Assistant Engineer (Mechanical) 206 and Assistant Engineer (Civil) 108, all at Level '
            '1 (Rs 39,800 to 1,26,500), plus Tester (Chemical) 92 at Level 5 (Rs 21,100 to 67,100) and Assistant '
            'Accounts Officer 3 at Level 2 (Rs 56,300 to 1,78,000). The Greater Chennai Corporation has Assistant '
            'Engineer (Civil) 96, (Electrical) 15 and (Mechanical) 11. The Tamil Nadu Water Supply and Drainage '
            'Board has Assistant Engineer (Civil) 39, (Mechanical) 10 and Assistant Hydro Geologist 5.\n\n'
            'Smaller posts: Assistant Engineer (Civil) 26 in the Adi Dravidar Housing and Development Corporation, '
            'Deputy Manager (Fisheries) 11 in the Fisheries Development Corporation, Technical Executive '
            '(Mechanical) 3 and Executive (P&A) 1 in Tamil Nadu Cements Corporation, and Assistant Engineer '
            '(Electrical) 1 in the Small Industries Development Corporation. The vacancy numbers are tentative, and '
            'TNPSC will announce the community-wise break-up later.\n\n'
            'Exam: Paper I (OMR, 3 hours) has Part A, the Tamil Eligibility Test (SSLC standard, 100 questions, 150 '
            'marks, qualifying only with a minimum of 60), and Parts B and C, General Studies (degree standard, 75 '
            'questions) and Aptitude and Mental Ability (SSLC standard, 25 questions), together 150 marks. Paper II '
            'is the subject paper (degree or PG standard, 200 questions, 300 marks, 3 hours, computer based) in '
            'Chemistry, Civil, Electrical and Electronics or Mechanical Engineering, Financial and Cost Accountancy, '
            'Fisheries Science and Zoology, Geology, or Personnel Management and Social Work, depending on the post. '
            'Ranking is on the 450 marks of Parts B and C plus Paper II; the minimum total is 135 for the reserved '
            'communities and 180 for "Others", and you must sit both papers. The exam dates will be announced on '
            'tnpsc.gov.in.\n\n'
            'After the exam: TNPSC calls candidates for onscreen certificate verification (1:3 for general and 1:2 '
            'for reserved categories), then physical certificate verification and counselling where it applies. '
            'Ties are broken by higher qualification, then age, then the earlier application.\n\n'
            'Fee: a one-time registration (OTR) fee of Rs 150 if you are not registered yet, and an exam fee of Rs '
            '100 plus Rs 100 for each extra subject paper. Some categories get free chances or full exemption '
            '(Annexure II of the notification).\n\n'
            'How to apply: register on the OTR platform and apply at tnpscexams.in from 8 December 2026 to 6 '
            'January 2027 (11:59 pm), choosing only the subject papers you are qualified for. You can edit the '
            'application from 10 to 12 January 2027. Helpline: toll-free 1800 419 0958 on working days.'
        ),
    },
    {
        'source': (
            'IPPB Advertisement No. IPPB/CO/HR/RECT/2026-27/03 dated 15.12.2026 (30 pages, with Annexure-I list of '
            'Banking Outlets and Annexure-II equivalency certificate), from ippbonline.bank.in > Careers > Current '
            'Openings'
        ),
        'slug': 'ippb-am-ja-deputation-285-posts-2026-27-03',
        'watch_words': '2026-27/03\nDeputation/Foreign Service',
        'summary_hi': (
            'भर्ती: इंडिया पोस्ट पेमेंट्स बैंक (IPPB), विज्ञापन संख्या IPPB/CO/HR/RECT/2026-27/03 (15 दिसंबर 2026), कुल 285 पद – असिस्टेंट मैनेजर (स्केल-I) 109, जूनियर एसोसिएट 176\n'
            'कौन आवेदन कर सकता है: केवल केंद्र/राज्य सरकार, PSU और स्वायत्त निकायों के नियमित कर्मचारी, प्रतिनियुक्ति (डेप्युटेशन) पर; नए उम्मीदवार पात्र नहीं\n'
            'योग्यता: किसी भी विषय में स्नातक; जूनियर एसोसिएट के लिए पे लेवल 4, 5 या 6; असिस्टेंट मैनेजर के लिए लेवल 7 (5 वर्ष अनुभव) या लेवल 8 (3 वर्ष)\n'
            'आयु (1 अक्टूबर 2026 को): जूनियर एसोसिएट 20–32 वर्ष, असिस्टेंट मैनेजर 20–35 वर्ष\n'
            'अवधि: 3 वर्ष, अधिकतम 5 वर्ष तक; IPPB में स्थायी समायोजन नहीं\n'
            'चयन: आवेदनों की छंटनी और 100 अंकों का साक्षात्कार; हर बैंकिंग आउटलेट के लिए अलग मेरिट\n'
            'शुल्क: ₹750; आवेदन: 21 दिसंबर 2026 से 10 जनवरी 2027 तक ippbonline.bank.in पर'
        ),
        'location': ('Speed Post Center, Bhai Vir Singh Marg, Gole Market', 'New Delhi', 'Delhi', '110001'),
        'qualification': 'graduate',
        'title': 'IPPB Assistant Manager and Junior Associate Recruitment 2026 on Deputation (285 Posts)',
        'organization': 'ippb',
        'category': 'bank',
        'vacancies': 285,
        'application_start_date': datetime.date(2026, 12, 21),
        'application_end_date': datetime.date(2027, 1, 10),
        'exam_date': None,
        'max_age': 35,
        'min_age': 20,
        'salary_min': None,
        'salary_max': None,
        'application_fee': Decimal('750'),
        'application_link': 'https://ippbonline.bank.in/web/ippb/current-openings',
        'meta_description': (
            'IPPB 2026: 109 Assistant Manager and 176 Junior Associate posts on deputation for serving government '
            'and PSU staff. Apply 21 Dec to 10 Jan 2027.'
        ),
        'eligibility': (
            'Who can apply: only regular employees of the Central or State Government, central or state public '
            'sector undertakings and autonomous bodies, who would join IPPB on deputation (foreign service). '
            'Freshers and private-sector candidates cannot apply. The cut-off date for age, education and '
            'experience is 1 October 2026.\n\n'
            'Junior Associate (176 posts): a graduate degree in any discipline, age 20 to 32, and currently in pay '
            'Level 4, 5 or 6 (CDA scale) or W-4, W-5 or W-6 (IDA scale, workmen category). Department of Posts '
            'employees in CDA Level 4 may apply for this post only.\n\n'
            'Assistant Manager, Scale I (109 posts): a graduate degree in any discipline, age 20 to 35, and '
            'currently in Level 7 with 5 years of experience or Level 8 with 3 years (CDA), or E-0 or E-1 with 3 '
            'years (IDA). Department of Posts employees cannot apply for this post.\n\n'
            'If your organisation uses a different pay scale, you must attach the equivalency certificate in '
            'Annexure-II, signed by the competent authority. Give your marks percentage exactly as on the mark '
            'sheet, without rounding off.'
        ),
        'description': (
            'India Post Payments Bank (IPPB), the bank owned by the Department of Posts, has issued Advertisement '
            'No. IPPB/CO/HR/RECT/2026-27/03 dated 15 December 2026 for 285 posts on deputation: 109 Assistant '
            'Managers (Scale I) and 176 Junior Associates (no scale). These are sales and business-development '
            'jobs at IPPB Banking Outlets across the country, filled from serving government and PSU staff.\n\n'
            'The work: Junior Associates sell the bank\'s products, sign up and activate business correspondents, '
            'organise financial literacy camps and melas, and work with head, sub and branch post offices to bring '
            'in accounts and leads, against monthly targets. Assistant Managers manage MIS for their area, visit '
            'post offices and access points, train postal staff, help end users with devices and onboarding, do '
            'pre-audits and handle customer complaints.\n\n'
            'Posting: the vacancies are spread over the Banking Outlets listed in Annexure-I. You choose one '
            'Banking Outlet in the application and are judged only for that one; if you qualify but miss the merit '
            'list there, IPPB may offer another outlet in the same circle. No transfer is allowed during the '
            'deputation.\n\n'
            'Pay and tenure: you may take either the pay of the IPPB post or your parent-cadre basic pay plus '
            'deputation allowance, and must choose within a month of joining. Deputation is for 3 years, '
            'extendable year by year up to 5 years, with a yearly performance review; there is no permanent '
            'absorption in IPPB, and a 2-year cooling-off period applies afterwards. Leave, pension and gratuity '
            'stay as per your parent organisation.\n\n'
            'Selection: a screening committee shortlists applications on qualification, experience and profile, '
            'and shortlisted candidates face a 100-mark interview (online or offline). For each Banking Outlet the '
            'top scorer is selected and the second is kept on the waiting list; equal marks are settled by age, '
            'older first. Bring a No Objection Certificate from your employer to the interview; IPPB will also ask '
            'for a vigilance clearance and a statement of penalties for the last five years.\n\n'
            'Fee and how to apply: Rs 750 (non-refundable), paid online. Apply only online through the Current '
            'Openings page of ippbonline.bank.in from 21 December 2026 to 10 January 2027. Only one application '
            'per candidate is allowed.'
        ),
    },
    {
        'source': (
            'Kerala PSC Extraordinary Gazette dated 16.12.2026 (Category Nos. 221/2026 to 253/2026), notification '
            'for Category No. 227/2026 (11 pages), from keralapsc.gov.in > Notifications'
        ),
        'slug': 'kerala-psc-police-constable-apb-227-2026',
        'watch_words': '227/2026\nArmed Police Battalion',
        'summary_hi': (
            'पद: पुलिस कांस्टेबल (ट्रेनी), आर्म्ड पुलिस बटालियन, केरल पुलिस; केरल PSC कैटेगरी नंबर 227/2026 (16 दिसंबर 2026 का गज़ट)\n'
            'रिक्तियाँ: संभावित (anticipated); 7 बटालियनों (SAP, KAP I–V, MSP) के लिए अलग-अलग रैंक सूची\n'
            'कौन आवेदन कर सकता है: केवल पुरुष; महिलाएं और दिव्यांग पात्र नहीं; केवल एक बटालियन के लिए आवेदन\n'
            'योग्यता: 12वीं (प्लस टू) पास; ऊंचाई कम से कम 168 सेमी, सीना 81 सेमी (5 सेमी फुलाव); SC/ST के लिए 160 और 76 सेमी\n'
            'आयु: 18–30 वर्ष (जन्म 02.01.1996 से 01.01.2008 के बीच); OBC 33, SC/ST 35, पूर्व सैनिक 45 वर्ष तक\n'
            'वेतन: ₹31,100–66,800\n'
            'शारीरिक परीक्षा: 8 में से कोई 5 इवेंट पास करने होंगे (जैसे 100 मीटर 14 सेकंड, 1500 मीटर 5 मिनट 44 सेकंड)\n'
            'शुल्क: नहीं; आवेदन: keralapsc.gov.in पर वन टाइम रजिस्ट्रेशन से, अंतिम तिथि 20 जनवरी 2027 रात 12 बजे तक'
        ),
        'location': ('Pattom Palace P.O.', 'Thiruvananthapuram', 'Kerala', '695004'),
        'qualification': '12th',
        'state': 'Kerala',
        'title': 'Kerala PSC Police Constable (Armed Police Battalion) Recruitment 2026, Category 227/2026',
        'organization': 'kerala-psc',
        'category': 'police',
        'vacancies': 0,
        'application_start_date': datetime.date(2026, 12, 16),
        'application_end_date': datetime.date(2027, 1, 20),
        'exam_date': None,
        'max_age': 30,
        'min_age': 18,
        'salary_min': Decimal('31100'),
        'salary_max': Decimal('66800'),
        'application_fee': Decimal('0'),
        'application_link': 'https://thulasi.psc.kerala.gov.in/thulasi/',
        'meta_description': (
            'Kerala PSC Police Constable (Armed Police Battalion) Cat 227/2026: 12th pass men, age 18-30, no fee. '
            'Apply by 20 Jan 2027.'
        ),
        'eligibility': (
            'Who can apply: men only. Women and differently abled candidates are not eligible for this post.\n\n'
            'Education: a pass in HSE (Plus Two) or an equivalent. Higher qualifications and qualifications the '
            'government has declared equivalent are accepted. Scheduled Caste and Scheduled Tribe candidates who '
            'failed Plus Two may be considered if not enough qualified SC/ST candidates are available for their '
            'quota.\n\n'
            'Age: 18 to 30, that is, born between 2 January 1996 and 1 January 2008 (both dates included). The '
            'upper limit goes up to 33 for OBC, 35 for SC/ST and 45 for ex-servicemen; no other age relaxation in '
            'the General Conditions applies to this post.\n\n'
            'Physical standards: height at least 168 cm and chest at least 81 cm with 5 cm expansion (160 cm and 76 '
            'cm for SC/ST candidates, with the same 5 cm expansion). Eyesight without glasses must be 6/6 distant '
            'and 0.5 near vision in each eye, with a full field of vision; colour blindness, squint, knock-knee, '
            'flat foot, varicose veins, bow legs and defective speech or hearing disqualify. You will need a '
            'medical certificate in the set form from a government doctor not below Assistant Surgeon rank.'
        ),
        'description': (
            'The Kerala Public Service Commission has notified Police Constable (Trainee) in the Armed Police '
            'Battalions of the Kerala Police under Category No. 227/2026, in its Extraordinary Gazette of 16 '
            'December 2026. The vacancies are "anticipated", so no number is given: the ranked lists will be used '
            'for vacancies reported while they are in force, for one year from finalisation.\n\n'
            'Battalion-wise selection: you may apply for only one of the seven battalions, and each has its own '
            'ranked list. SAP covers Thiruvananthapuram; KAP III Kollam, Alappuzha and Pathanamthitta; KAP V '
            'Kottayam and Idukki; KAP I Ernakulam; KAP II Thrissur and Palakkad; MSP Malappuram and Kozhikode; and '
            'KAP IV Kannur, Wayanad and Kasaragod. Once appointed, you can be transferred only to the District Armed '
            'Reserve linked to your battalion.\n\n'
            'Pay: Rs 31,100 to 66,800.\n\n'
            'Physical efficiency test: you must pass any five of eight National Physical Efficiency (One Star) '
            'events: 100 m run in 14 seconds, high jump 132.20 cm, long jump 457.20 cm, shot put (7.264 kg) 609.60 '
            'cm, cricket ball throw 6,096 cm, rope climbing with hands only 365.80 cm, 8 pull-ups, and 1,500 m in 5 '
            'minutes 44 seconds. Height and chest are measured first, and those who fall short are not allowed into '
            'the test. If you are injured during the test, you get no second chance.\n\n'
            'Extra marks: NCC A, B and C certificate holders get weightage of 2%, 3% and 5%, Student Police Cadet '
            '(SPC) certificate holders also get weightage, and meritorious sports persons get extra marks under the '
            'General Conditions.\n\n'
            'Written test: if the Commission holds a written, OMR or online test, you must submit a confirmation '
            'from your One Time Registration profile within the period shown in the exam calendar. Only those who '
            'confirm can download the admission ticket, in the last 15 days before the test, and applications '
            'without confirmation are rejected.\n\n'
            'How to apply: register under One Time Registration on keralapsc.gov.in (Thulasi profile), then click '
            '"Apply Now" against Category 227/2026. There is no application fee. A new profile needs a photo taken '
            'within six months with your name and the date printed below it. Apply by Wednesday 20 January 2027, 12 '
            'midnight. Your application cannot be changed after submission, so check your profile first.\n\n'
            'Other posts in the same gazette (Category 221 to 253/2026, same last date): Junior Chemist in the '
            'Ground Water Department, Junior Overseer (Civil) in the Kerala Livestock Development Board (4 posts, '
            'civil diploma), Woman Police Constable (Women Police Battalion, a special recruitment for SCCC '
            'candidates), Assistant Professor posts in Collegiate and Medical Education, and posts in co-operative '
            'federations such as RUBBERMARK, MILMA, MATSYAFED, MARKETFED and HANTEX. Most of these are special '
            'recruitments for particular communities (NCA), so read the notification for your category on '
            'keralapsc.gov.in before applying.'
        ),
    },
    {
        'source': 'UPSC Advertisement No. 16/2026, published 26 Dec 2026 (official PDF on upsc.gov.in)',
        'slug': 'upsc-advt-16-2026-jso-psychology-vet-officer',
        'watch_words': '16/2026\nJunior Scientific Officer (Psychology)\nVeterinary Officer Government of NCT of Delhi',
        'summary_hi': (
            'पद: कुल 17 – जूनियर साइंटिफिक ऑफिसर (मनोविज्ञान), रेलवे बोर्ड 3; पशु चिकित्सा अधिकारी, दिल्ली सरकार का विकास विभाग 14 (विज्ञापन 16/2026)\n'
            'योग्यता: JSO – मनोविज्ञान में मास्टर्स और 2 वर्ष का अनुभव; पशु चिकित्सा अधिकारी – भारतीय पशु चिकित्सा परिषद अधिनियम 1984 के तहत मान्य पशु चिकित्सा डिग्री और पंजीकरण\n'
            'आयु: JSO – UR 30 वर्ष; पशु चिकित्सा अधिकारी – UR/EWS 35, SC 40 वर्ष; दिव्यांग को 10 वर्ष तक अतिरिक्त छूट\n'
            'वेतन: JSO – लेवल-8; पशु चिकित्सा अधिकारी – लेवल-10 और NPA\n'
            'चयन: आवेदन के आधार पर शॉर्टलिस्ट, फिर साक्षात्कार (भर्ती परीक्षा भी हो सकती है)\n'
            'शुल्क: ₹25; महिलाएँ, SC, ST और दिव्यांग निःशुल्क\n'
            'आवेदन: 14 जनवरी 2027 से 3 फरवरी 2027, शाम 6 बजे तक (upsconline.nic.in)'
        ),
        'location': ('Dholpur House, Shahjahan Road', 'New Delhi', 'Delhi', '110069'),
        'qualification': 'graduate',
        'title': 'UPSC JSO Psychology and Veterinary Officer Recruitment 2026 (17 Posts, Advt 16/2026)',
        'organization': 'upsc',
        'category': 'medical',
        'vacancies': 17,
        'application_start_date': datetime.date(2027, 1, 14),
        'application_end_date': datetime.date(2027, 2, 3),
        'exam_date': None,
        'max_age': 40,
        'min_age': None,
        'salary_min': Decimal('47600'),
        'salary_max': Decimal('177500'),
        'application_fee': Decimal('25'),
        'application_link': 'https://upsconline.nic.in',
        'meta_description': (
            'UPSC Advt 16/2026: 3 JSO (Psychology) and 14 Veterinary Officer (Delhi) posts. '
            'Apply online 14 Jan to 3 Feb 2027, 6 pm. Fee Rs 25.'
        ),
        'eligibility': (
            'Junior Scientific Officer (Psychology), 3 posts: a Master\'s degree in Psychology from a recognised '
            'university or equivalent, plus two years\' practical experience in psychology or in administering '
            'intelligence, aptitude and personality tests, including occupational counselling and selecting '
            'candidates for job allocation, in central or state government, the HR departments of research '
            'institutions, semi-government organisations or academic institutions. Desirable: two years\' '
            'experience in accident research in similar bodies.\n\n'
            'Veterinary Officer, 14 posts: a recognised veterinary qualification from an institution listed in the '
            'First or Second Schedule to the Indian Veterinary Council Act, 1984 (in India or abroad), and '
            'registration with a State Veterinary Council or the Veterinary Council of India. Desirable: at least '
            'six months\' professional experience handling dairy, cattle or poultry work.\n\n'
            'Upper age limit: 30 years for the JSO post; 35 years for unreserved and EWS candidates and 40 for SC '
            'candidates for the Veterinary Officer post. Candidates with benchmark disabilities get up to 10 more '
            'years. UPSC may relax the qualifications for otherwise well-qualified candidates, with reasons '
            'recorded in writing. Eligibility in every respect is judged on the closing date, 3 February 2027.'
        ),
        'description': (
            'The Union Public Service Commission has advertised 17 Group A and Group B gazetted posts under '
            'Advertisement No. 16/2026. The vacancies were published on 26 December 2026, but the online '
            'application window opens only on 14 January 2027.\n\n'
            'The posts:\n'
            '1. Junior Scientific Officer (Psychology), Railway Board, Ministry of Railways: 3 vacancies '
            '(all unreserved, one of them reserved for a candidate with a benchmark disability, specifically '
            'deaf or hard of hearing). Level 8 of the 7th Pay Commission pay matrix (Rs 47,600 to 1,51,100 '
            'basic). A Railway Service Group B gazetted, non-ministerial post. Probation is two years. '
            'Headquarters are in New Delhi, and officers can be posted anywhere in India. The duties include '
            'psychological aptitude tests, case studies of railway staff involved in accidents and research on '
            'human factors in accidents. The post falls under the New Pension Scheme.\n'
            '2. Veterinary Officer, Development Department, Government of NCT of Delhi: 14 vacancies (UR 9, '
            'EWS 2, SC 3). Level 10 of the pay matrix (Rs 56,100 to 1,77,500 basic) plus non-practising '
            'allowance; private practice of any kind, including consultation and laboratory practice, is not '
            'allowed. A permanent General Central Service Group A gazetted, non-ministerial post, with one year '
            'of probation, based in Delhi. The work covers treating sick livestock and companion animals, '
            'vaccination against contagious diseases, veterinary aid in natural calamities, health certificates '
            'for insured cattle, post-mortems in medico-legal cases, state schemes and animal husbandry '
            'extension work. This post is not reserved for, but is suitable for, candidates with benchmark '
            'disabilities.\n\n'
            'Selection: UPSC usually shortlists candidates on the information in the online application and '
            'calls them for an interview, and may hold a Recruitment Test first. Shortlisting can use the '
            'desirable qualifications or more experience than the minimum, so enter every qualification and '
            'upload experience certificates in the prescribed format. The minimum interview score is 50 out of '
            '100 for unreserved, 45 for OBC and 40 for SC, ST and disabled candidates.\n\n'
            'Fee: Rs 25, paid online by card, UPI or net banking. Women, SC, ST and disabled candidates pay no '
            'fee, and the fee is not refunded. Applications cannot be withdrawn after submission.\n\n'
            'Important dates: apply on upsconline.nic.in from 14 January 2027 until 6 pm on 3 February 2027. '
            'Interview dates will be announced separately. Register on the portal and prepare your documents '
            'before the window opens.'
        ),
    },
    {
        'source': (
            'Indian Coast Guard advertisement "Assistant Commandant - General Duty and Technical for 2028 Course '
            '(Permanent Appointment)", Employment News 12-18 Dec 2026 (applications 14 Dec to 27 Dec 2026), '
            'portal joinindiancoastguard.cdac.in'
        ),
        'slug': 'indian-coast-guard-assistant-commandant-2028-pa',
        'watch_words': 'Assistant Commandant 2028\nCGCAT-2028\nCGCAT 2028\nCoast Guard Assistant Commandant 01/2028',
        'summary_hi': (
            'पद: असिस्टेंट कमांडेंट (ग्रुप A राजपत्रित), 2028 कोर्स, स्थायी नियुक्ति – कुल 119 (जनरल ड्यूटी 98, टेक्निकल 21; '
            'पुरुष 84, महिला 35); रिक्तियाँ अनुमानित हैं\n'
            'योग्यता: जनरल ड्यूटी – 12वीं तक गणित और भौतिकी के साथ किसी मान्यता प्राप्त विश्वविद्यालय की डिग्री; '
            'टेक्निकल – नौसेना वास्तुकला, मैकेनिकल, मरीन, इलेक्ट्रिकल, इलेक्ट्रॉनिक्स आदि में इंजीनियरिंग डिग्री\n'
            'आयु: 21–25 वर्ष (1 जुलाई 2027 को), यानी जन्म 2 जुलाई 2002 से 1 जुलाई 2006 के बीच; SC/ST को 5 और OBC (NCL) को 3 वर्ष की छूट\n'
            'वेतन: पे लेवल 10, ₹56,100 से शुरू\n'
            'चयन: CGCAT (ऑनलाइन परीक्षा, अनुमानित तारीख 16 जनवरी 2027), फिर PSB, FSB और मेडिकल\n'
            'शुल्क: ₹550; SC/ST को छूट\n'
            'आवेदन: 14 दिसंबर 2026 से 27 दिसंबर 2026, रात 11:30 बजे तक (joinindiancoastguard.cdac.in)'
        ),
        'location': ('Coast Guard Headquarters, Directorate of Recruitment', 'Noida', 'Uttar Pradesh', ''),
        'qualification': 'graduate',
        'title': 'Indian Coast Guard Assistant Commandant 2028 Recruitment (119 Posts, Apply by 27 Dec)',
        'organization': 'coast-guard',
        'category': 'defence',
        'vacancies': 119,
        'application_start_date': datetime.date(2026, 12, 14),
        'application_end_date': datetime.date(2026, 12, 27),
        'exam_date': datetime.date(2027, 1, 16),
        'max_age': 25,
        'min_age': 21,
        'salary_min': Decimal('56100'),
        'salary_max': None,
        'application_fee': Decimal('550'),
        'application_link': 'https://joinindiancoastguard.cdac.in',
        'meta_description': (
            'Indian Coast Guard Assistant Commandant 2028 (GD and Technical): 119 posts. Apply online till '
            '27 Dec 2026, 11:30 pm. Fee Rs 550. CGCAT on 16 Jan 2027.'
        ),
        'eligibility': (
            'General Duty (men and women): a degree from a recognised university, with Mathematics and Physics as '
            'subjects up to Intermediate or Class 12 of the 10+2+3 scheme (or equivalent).\n\n'
            'Technical (men and women): a degree in Naval Architecture, Mechanical, Marine, Automotive, Mechatronics, '
            'Industrial and Production, Metallurgy, Design, Aeronautical, Aerospace, Electrical, Electronics, '
            'Telecommunication, Instrumentation and Control, Electronics and Communication, Power Engineering or '
            'Power Electronics, or an equivalent qualification in these disciplines recognised by the Institution of '
            'Engineers (India) as exempting Sections A and B of its associate membership examination.\n\n'
            'Age: 21 to 25 years on 1 July 2027, that is, born between 2 July 2002 and 1 July 2006, both dates '
            'inclusive. Five years of relaxation for serving Coast Guard personnel or equivalent personnel of the '
            'Army, Navy and Air Force. SC and ST candidates get five more years and OBC (non-creamy layer) '
            'candidates three, but only where posts are reserved for them.\n\n'
            'Final-year students may apply, but must submit proof of passing the degree before 31 October 2027, and '
            'no extension is given. Candidates with an integrated post-graduate degree can apply with a certificate '
            'from the institution showing they are eligible for the award of the graduation degree.\n\n'
            'Not eligible: anyone withdrawn on disciplinary grounds from another service training academy or '
            'government training institution, anyone arrested, convicted, prosecuted or with a criminal case '
            'pending when applying, and anyone debarred from public service examinations. Date of birth and gender '
            'cannot be changed at any later stage.'
        ),
        'description': (
            'The Indian Coast Guard, an armed force of the Union under the Ministry of Defence, has invited online '
            'applications from men and women for Assistant Commandant (Group A gazetted officer) in the General '
            'Duty and Technical branches, for the 2028 course, on Permanent Appointment. Applications close on '
            '27 December 2026 at 11:30 pm, so apply without waiting for the last day.\n\n'
            'Vacancies (tentative and subject to change): General Duty 98 (69 men, 29 women) and Technical 21 '
            '(15 men, 6 women), a total of 119. Reservation follows the latest Government of India orders.\n\n'
            'Pay: Assistant Commandant is Pay Level 10, starting at Rs 56,100 a month. The notice lists later '
            'ranks up to Director General (Level 16, Rs 2,05,400).\n\n'
            'Selection has five stages and clearing the first four is compulsory:\n'
            '1. Stage I, CGCAT: a computer-based online test in English at centres across India, tentatively on '
            '16 January 2027. It has 100 multiple-choice questions, 25 each in English, Reasoning and Numerical '
            'Ability, General Science and Mathematical Aptitude, and General Knowledge. Each correct answer gives '
            '4 marks and each wrong answer costs 1 mark. The time allowed is 2 hours.\n'
            '2. Stage II, Preliminary Selection Board (PSB), tentatively February 2027. It is qualifying only.\n'
            '3. Stage III, Final Selection Board (FSB), tentatively March to September 2027.\n'
            '4. Stage IV, medical examination, tentatively April to October 2027.\n'
            '5. Stage V, induction, tentatively December 2027.\n'
            'The final all-India merit list uses the marks from Stage I and Stage III and the vacancies in each '
            'branch. A candidate eligible for both branches can apply to both and give first and second '
            'preferences; shortlisting for Stage II uses the first preference only.\n\n'
            'Medical standards: minimum height 157 cm for men and 152 cm for women, with a relaxation of up to '
            '5 cm for Gorkhas and for candidates from Assam, Nagaland, Mizoram, Meghalaya, Arunachal Pradesh, '
            'Manipur, Tripura, Garhwal, Sikkim and the local tribes of the Andaman and Nicobar Islands, and up to '
            '2 cm for Lakshadweep. Weight is judged by the height and age chart on the portal.\n\n'
            'Fee: Rs 550, paid by net banking, card or UPI. SC and ST candidates pay nothing. The fee is not '
            'refunded. If you submit more than one application, only the latest is kept and the earlier fees are '
            'not returned.\n\n'
            'How to apply: register on joinindiancoastguard.cdac.in with an email ID and mobile number that stay '
            'valid until at least 31 January 2028. Upload a photo (100 to 200 KB), a signature (80 to 150 KB) and '
            'the other required documents as JPEG files of 100 KB to 5 MB each, and live image capture is part '
            'of registration. Choose three examination cities. The remaining documents are uploaded only if you '
            'are shortlisted for Stage II. For queries write to dte-rectofficer@indiancoastguard.nic.in. '
            'The Coast Guard warns that selection is on merit only and that candidates should not pay agents.'
        ),
    },
    {
        'source': (
            'Indian Coast Guard Assistant Commandant 2028 course, Short Service Appointment (Employment News 12-18 Dec '
            '2026; applications 14 to 27 Dec 2026, joinindiancoastguard.cdac.in). NOT checked against the SSA PDF: only '
            'facts on which several reports agree are given'
        ),
        'slug': 'indian-coast-guard-assistant-commandant-2028-ssa',
        'watch_words': 'Assistant Commandant Short Service Appointment\nCoast Guard SSA 2028\nCGCAT-2028 SSA',
        'summary_hi': (
            'पद: असिस्टेंट कमांडेंट (ग्रुप A राजपत्रित), 2028 कोर्स, शॉर्ट सर्विस अपॉइंटमेंट (SSA) – कुल 51 पद (अनुमानित)\n'
            'आवेदन: 14 दिसंबर 2026 से 27 दिसंबर 2026, रात 11:30 बजे तक (joinindiancoastguard.cdac.in)\n'
            'योग्यता, आयु, शुल्क और चयन के नियम: आवेदन से पहले तटरक्षक की आधिकारिक अधिसूचना (एम्प्लॉयमेंट न्यूज़ 12–18 दिसंबर 2026) '
            'ज़रूर देखें; इस पृष्ठ पर इनकी पुष्टि नहीं की गई है'
        ),
        'location': ('Coast Guard Headquarters, Directorate of Recruitment', 'Noida', 'Uttar Pradesh', ''),
        'qualification': 'graduate',
        'title': 'Indian Coast Guard Assistant Commandant 2028 SSA Recruitment (51 Posts, Apply by 27 Dec)',
        'organization': 'coast-guard',
        'category': 'defence',
        'vacancies': 51,
        'application_start_date': datetime.date(2026, 12, 14),
        'application_end_date': datetime.date(2026, 12, 27),
        'exam_date': None,
        'max_age': None,
        'min_age': None,
        'salary_min': None,
        'salary_max': None,
        'application_fee': None,
        'application_link': 'https://joinindiancoastguard.cdac.in',
        'meta_description': (
            'Indian Coast Guard Assistant Commandant 2028 Short Service Appointment: about 51 posts. '
            'Apply online 14 to 27 Dec 2026, 11:30 pm. Check the official notice.'
        ),
        'eligibility': (
            'Eligibility, age limit and the fee for the Short Service Appointment (SSA) posts are not confirmed on '
            'this page, because the SSA advertisement itself was not available when it was written. Read the '
            'official SSA advertisement in Employment News (12 to 18 December 2026) or on joinindiancoastguard.cdac.in '
            'before you apply.\n\n'
            'For comparison, the Permanent Appointment advertisement for the same course asks for a degree with '
            'Mathematics and Physics up to Class 12 for General Duty, and an engineering degree for Technical. It '
            'sets the age at 21 to 25 years on 1 July 2027. Do not assume the SSA rules are the same.'
        ),
        'description': (
            'The Indian Coast Guard has invited online applications for Assistant Commandant (Group A gazetted '
            'officer) on Short Service Appointment for the 2028 course. Reports on the notice put the number of SSA '
            'vacancies at 51 (tentative), which together with 119 Permanent Appointment posts makes 170 for the '
            'course. The split of the 51 posts by branch or gender is reported differently in different places, so '
            'it is not given here.\n\n'
            'Applications are online only, from 14 December 2026 (11:00 am) to 27 December 2026 (11:30 pm), on '
            'joinindiancoastguard.cdac.in. The portal asks you to register with an email ID and mobile number.\n\n'
            'Note on this page: it was written from reports on the notice, not from the SSA advertisement itself. '
            'The age limit, qualifications, fee, tenure and selection stages are therefore left out on purpose. '
            'Open the official advertisement before applying. Our page for the Permanent Appointment posts of the '
            'same course lists the selection stages (CGCAT, PSB, FSB, medical, induction) that apply to that entry.\n\n'
            'The last day is 27 December 2026, so check the notice and apply early.'
        ),
    },
    {
        'source': (
            'MPSC Latest Updates list on mpsc.gov.in (page last updated 24-12-2026): "Advt. No. 013/2026 Civil Judge '
            'Junior Division and Judicial Magistrate First Class Preliminary Examination 2024 - Regarding Admission '
            'Certificate". The notice text itself was NOT read: 286 posts and the 3 Jan 2027 exam date are from '
            'several coaching and news sites, not from MPSC'
        ),
        'slug': 'mpsc-civil-judge-jmfc-prelims-admit-card-2026',
        'watch_words': 'Civil Judge Junior Division and Judicial Magistrate First Class\nMPSC Civil Judge admit card\nAdvt. No. 013/2026',
        'summary_hi': (
            'पद: सिविल जज (जूनियर डिवीज़न) एवं न्यायिक मजिस्ट्रेट प्रथम श्रेणी (JMFC), विज्ञापन क्र. 013/2026 – प्रारंभिक परीक्षा\n'
            'प्रवेश पत्र (Admission Certificate): MPSC की वेबसाइट पर सूचना जारी (24 दिसंबर 2026 तक अपडेट); '
            'उम्मीदवार अपने MPSC खाते में लॉगिन करके mpsconline.gov.in से डाउनलोड करें\n'
            'परीक्षा तिथि: कई रिपोर्टों में 3 जनवरी 2027 बताई गई है – आधिकारिक सूचना से पुष्टि करें\n'
            'पदों की संख्या: लगभग 286 (रिपोर्टों के अनुसार), योग्यता और आयु की पुष्टि इस पृष्ठ पर नहीं की गई है'
        ),
        'qualification': 'graduate',
        'state': 'Maharashtra',
        'title': 'MPSC Civil Judge (Junior Division) and JMFC Prelims Admit Card 2026-27 (Advt 013/2026)',
        'organization': 'mpsc',
        'category': 'state-psc',
        'vacancies': 286,
        'application_start_date': datetime.date(2026, 4, 30),
        'application_end_date': datetime.date(2026, 11, 9),
        'exam_date': datetime.date(2027, 1, 3),
        'max_age': None,
        'min_age': None,
        'salary_min': None,
        'salary_max': None,
        'application_fee': None,
        'application_link': 'https://mpsc.gov.in',
        'update_date': datetime.date(2026, 12, 26),
        'update_note': (
            'MPSC has posted a notice on admission certificates for the Civil Judge (Junior Division) and JMFC '
            'Preliminary Examination, Advt. No. 013/2026, on its Latest Updates list. Download it from your own MPSC '
            'account. Check the official notice for the exam date and reporting rules.'
        ),
        'meta_description': (
            'MPSC Civil Judge and JMFC prelims admit card, Advt 013/2026: notice out on mpsc.gov.in. '
            'Exam reported for 3 Jan 2027; check the notice.'
        ),
        'eligibility': (
            'This page is about the admit card, not the application. Eligibility, age limit and fee for Advt. No. '
            '013/2026 are not confirmed here, because reports disagree on them and the advertisement was not '
            'available when this was written. Read the advertisement and any corrigendum on mpsc.gov.in.'
        ),
        'description': (
            'The Maharashtra Public Service Commission (MPSC) has put out a notice titled "Advt. No. 013/2026 Civil '
            'Judge Junior Division and Judicial Magistrate First Class Preliminary Examination 2024 - Regarding '
            'Admission Certificate" on the Latest Updates list of its website, mpsc.gov.in. The official title '
            'still says "Preliminary Examination 2024".\n\n'
            'How to get the admission certificate: it is not sent by post. Reports say you log in to your own account '
            'on the MPSC online portal (mpsconline.gov.in) with your registered user ID and password and download '
            'it there. Check the notice for what to carry to the exam hall.\n\n'
            'Exam date: several coaching and news sites report the preliminary examination for Sunday, 3 January '
            '2027, and the recruitment at about 286 posts. We have not read the MPSC notice itself, so confirm the '
            'date, reporting time and centre rules in the official notice before you travel.\n\n'
            'Careful: download only from mpsc.gov.in or mpsconline.gov.in, and do not pay anyone for an admission certificate.'
            'admission certificate.'
        ),
    },
]


class Command(BaseCommand):
    help = 'Add job posts written from verified official notifications'

    def handle(self, *args, **options):
        names = {o['slug']: o['name'] for o in ORGANIZATIONS}
        for org in ORGANIZATIONS:
            # Names are unique too: if the body already exists under another slug, reuse it
            # instead of creating a clash that would stop the deploy
            if not Organization.objects.filter(slug=org['slug']).exists() and \
                    Organization.objects.filter(name__iexact=org['name']).exists():
                continue
            Organization.objects.get_or_create(slug=org['slug'], defaults=org)

        LIMITS = {f.name: f.max_length for f in JobPosting._meta.fields if f.max_length}
        LOCATION_FIELDS = ('location_street', 'location_city', 'location_region', 'location_postal_code')
        for data in VERIFIED_JOBS:
            # Postgres rejects over-long values and would stop the deploy; SQLite does not check
            too_long = [k for k, v in data.items() if isinstance(v, str) and LIMITS.get(k) and len(v) > LIMITS[k]]
            loc = data.get('location') or ()
            too_long += [n for n, v in zip(LOCATION_FIELDS, loc) if v and len(v) > LIMITS[n]]
            if too_long:
                self.stderr.write(f"  Skipped {data['slug']}: too long for the database: {', '.join(too_long)}")
                continue
            org = (Organization.objects.filter(slug=data['organization']).first()
                   or Organization.objects.get(name__iexact=names[data['organization']]))
            category = ExamCategory.objects.filter(slug=data['category']).first()
            end = data['application_end_date']
            extra = {}
            if data.get('location'):
                (extra['location_street'], extra['location_city'],
                 extra['location_region'], extra['location_postal_code']) = data['location']
            if data.get('qualification'):
                extra['qualification_level'], _ = QualificationLevel.objects.get_or_create(level=data['qualification'])
            # State recruitments get their state (created if missing); everything else is central
            extra['state'] = get_state(data['state']) if data.get('state') else None
            obj, created = upsert(JobPosting, 
                slug=data['slug'],
                defaults={
                    **extra,
                    'title': data['title'],
                    'organization': org,
                    'exam_category': category,
                    'year': 2026,
                    'vacancies': data['vacancies'],
                    'application_start_date': data['application_start_date'],
                    'application_end_date': end,
                    'exam_date': data['exam_date'],
                    'min_age': data['min_age'],
                    'max_age': data['max_age'],
                    'salary_min': data['salary_min'],
                    'salary_max': data['salary_max'],
                    'application_fee': data['application_fee'],
                    'application_link': data['application_link'],
                    'eligibility': data['eligibility'],
                    'description': data['description'],
                    'meta_description': data['meta_description'],
                    'source_notice': data.get('source', '')[:300],
                    'update_note': data.get('update_note', ''),
                    'update_date': data.get('update_date'),
                    'summary_hi': data.get('summary_hi', ''),
                    'status': 'Active' if end >= datetime.date.today() else 'Closed',
                    # only when the entry gives them, so words typed in the admin are not wiped
                    **({'watch_words': data['watch_words']} if data.get('watch_words') else {}),
                },
            )
            self.stdout.write(f"  {'Created' if created else 'Updated'}: {obj.title[:60]} ({obj.status})")
            if created:
                # New post: tell Google and Bing now (runs on deploy, so only
                # for posts that did not exist before)
                result = notify_jobs([obj], background=False)
                if result:
                    self.stdout.write(f'    search ping: {result}')

        # Jobs added by hand in the admin before qualification tags existed
        graduate, _ = QualificationLevel.objects.get_or_create(level='graduate')
        JobPosting.objects.filter(
            title__icontains='DVC Executive Trainee', qualification_level__isnull=True
        ).update(qualification_level=graduate)
        # DVC was added in the admin; office address from its notice (DVC Towers, Kolkata)
        JobPosting.objects.filter(title__icontains='DVC Executive Trainee', location_city='').update(
            location_street='DVC Towers, VIP Road', location_city='Kolkata',
            location_region='West Bengal', location_postal_code='700054',
        )

        self.stdout.write(self.style.SUCCESS(f'\nDone. {len(VERIFIED_JOBS)} verified jobs.'))
