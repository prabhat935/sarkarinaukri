"""
Results and admit cards written for this site from the conducting body's
official notices. Every fact was checked against the notice named in the
`source` comment; the wording is our own. Each entry has a real write-up, so
it shows in the site's lists, menu and sitemap (see content.models.substantive).
"""
import datetime

from django.core.management.base import BaseCommand

from content.models import AdmitCard, ExamCategory, ExamResult, Organization
from content.seeding import upsert
from content.search_ping import SITE_URL, notify


RESULTS = [
    {
        # Source: hpsc.gov.in Result dated 22-12-2026, Deputy Secretary: posts in FSL Madhuban, Karnal, roll numbers
        # recommended: Assistant Director (DNA) Advt 07/2025: 10010; Assistant Director (Lie-Detection) Advt 08/2025:
        # 10516; SSO (Scene of Crime) Advt 12/2025: 30606, 30666, 30722, 31015, 31105, 31152; SSO (Documents) Advt
        # 13/2025: 40023, 40085; SSO (Physics) Advt 14/2025: 40673, 40713
        'slug': 'hpsc-fsl-madhuban-karnal-final-result-2026',
        'exam_name': 'HPSC FSL Madhuban Karnal Final Result 2026: Assistant Director (DNA, Lie-Detection) and Senior Scientific Officer',
        'organization': 'hpsc',
        'category': 'state-psc',
        'exam_year': 2026,
        'result_date': datetime.date(2026, 12, 22),
        'total_posts': None,
        'result_pdf_link': 'https://hpsc.gov.in',
        'meta_description': (
            'HPSC final result 22 Dec 2026: 12 roll numbers recommended for Assistant Director and Senior '
            'Scientific Officer posts at FSL Madhuban, Karnal.'
        ),
        'description': (
            'The Haryana Public Service Commission (HPSC), Panchkula, has finalised the result for five types of '
            'posts in the Forensic Science Laboratory (FSL), Madhuban, Karnal, in a result dated 22 December 2026. '
            'The candidates with the roll numbers below, in ascending order, have been recommended for appointment.\n\n'
            '- Assistant Director (DNA), Advt No. 07/2025: 10010\n'
            '- Assistant Director (Lie-Detection), Advt No. 08/2025: 10516\n'
            '- Senior Scientific Officer (Scene of Crime), Advt No. 12/2025: 30606, 30666, 30722, 31015, 31105 and '
            '31152\n'
            '- Senior Scientific Officer (Documents), Advt No. 13/2025: 40023 and 40085\n'
            '- Senior Scientific Officer (Physics), Advt No. 14/2025: 40673 and 40713\n\n'
            'In all, 12 candidates are recommended. Check your roll number against the list in the Results section '
            'of hpsc.gov.in (the PDF of 22 December 2026). The appointment itself is made by the department after '
            'the Commission\'s recommendation.\n\n'
            'Separate recruitments: the Senior Scientific Officer (Toxicology) and (NDPS) posts at the same laboratory '
            '(Advt No. 15/2025 and 16/2025) are at the interview stage; see our page on their interview schedule.'
        ),
        'summary_hi': (
            'आयोग: हरियाणा लोक सेवा आयोग (HPSC), पंचकूला\n'
            'परिणाम: एफएसएल मधुबन, करनाल के पदों का अंतिम परिणाम, 22 दिसंबर 2026\n'
            'सिफारिश: सहायक निदेशक (डीएनए) 1, सहायक निदेशक (लाई-डिटेक्शन) 1, वरिष्ठ वैज्ञानिक अधिकारी (घटनास्थल) 6, (दस्तावेज़) 2, (भौतिकी) 2 – कुल 12 अनुक्रमांक\n'
            'विज्ञापन: 07, 08, 12, 13, 14 / 2025\n'
            'कैसे देखें: hpsc.gov.in के परिणाम अनुभाग में PDF'
        ),
    },
    {
        # Source: hpsc.gov.in Result dated 22-12-2026 (Subject Knowledge Test, SSO Toxicology Advt 15/2025: 8 roll
        # numbers qualified) and Announcement dated 25.12.2026 (interview 04.01.2027 at 09:00 AM at the Commission's
        # office for SSO Toxicology Advt 15/2025 and SSO NDPS Advt 16/2025; roll nos 50001, 50026, 60001, 60037,
        # 60065, 60072, 60112, 60115 and 60526)
        'slug': 'hpsc-sso-toxicology-ndps-interview-4-jan-2027',
        'exam_name': 'HPSC Senior Scientific Officer Toxicology and NDPS Interview on 4 January 2027',
        'organization': 'hpsc',
        'category': 'state-psc',
        'exam_year': 2026,
        'result_date': datetime.date(2026, 12, 25),
        'total_posts': None,
        'result_pdf_link': 'https://hpsc.gov.in',
        'meta_description': (
            'HPSC SSO (Toxicology, Advt 15/2025) and SSO (NDPS, Advt 16/2025): 9 roll numbers called for the '
            'interview on 4 Jan 2027, 9 am, Panchkula.'
        ),
        'description': (
            'The Haryana Public Service Commission (HPSC) announced on 25 December 2026 that the interview (viva '
            'voce) for the posts of Senior Scientific Officer (Toxicology), Advt No. 15/2025, and Senior Scientific '
            'Officer (NDPS), Advt No. 16/2025, in the FSL Madhuban, Karnal, will be held on 4 January 2027 at 9:00 am '
            'at the Commission\'s office, Bays 1-10, Block-B, Sector 4, Panchkula.\n\n'
            'Who is called: Senior Scientific Officer (Toxicology): roll numbers 50001, 50026, 60001, 60037, 60065, '
            '60072, 60112 and 60115. Senior Scientific Officer (NDPS): roll number 60526. These are provisional calls, '
            'subject to checking the eligibility as per the advertisement; the Commission can reject a candidature '
            'at any stage.\n\n'
            'How they qualified: the eight Toxicology roll numbers were declared qualified for the interview in the '
            'result of the Subject Knowledge Test dated 22 December 2026, which is itself subject to the final '
            'outcome of any litigation pending in the High Court.\n\n'
            'What to bring: one photograph and all original documents with a set of photocopies of what you '
            'claimed in the application about the essential qualification and experience. The interview letter is '
            'sent to the email ID given in the application form.'
        ),
        'summary_hi': (
            'आयोग: हरियाणा लोक सेवा आयोग (HPSC), पंचकूला\n'
            'पद: वरिष्ठ वैज्ञानिक अधिकारी (टॉक्सिकोलॉजी) विज्ञापन 15/2025 और (एनडीपीएस) विज्ञापन 16/2025, एफएसएल मधुबन, करनाल\n'
            'साक्षात्कार: 4 जनवरी 2027, सुबह 9 बजे, आयोग कार्यालय, पंचकूला\n'
            'बुलाए गए अनुक्रमांक: टॉक्सिकोलॉजी 50001, 50026, 60001, 60037, 60065, 60072, 60112, 60115; एनडीपीएस 60526\n'
            'साथ लाएँ: एक फोटो, मूल दस्तावेज़ और फोटोकॉपी का सेट\n'
            'सूचना: 25 दिसंबर 2026; साक्षात्कार पत्र ईमेल पर'
        ),
    },
    {
        # Source: dsssb.delhi.gov.in Result Notice No. 216 dated 17.12.2026 (4 pages), Translator (Hindi), post code
        # 07/24, Legislative Assembly Secretariat, advertisement 04/24; Tier-II CBT 02.07.2026, 78 candidates;
        # 10 asked for e-dossier 09.10.2026-23.10.2026, 9 uploaded; 2 vacancies (OBC 1, SC 1); Rejection Notice 215
        'slug': 'dsssb-translator-hindi-07-24-result-2026',
        'exam_name': 'DSSSB Translator (Hindi) Final Result (Post Code 07/24): Legislative Assembly Secretariat',
        'organization': 'dsssb',
        'category': 'state-psc',
        'exam_year': 2026,
        'result_date': datetime.date(2026, 12, 17),
        'total_posts': 2,
        'result_pdf_link': 'https://dsssb.delhi.gov.in/sites/default/files/DSSSB/circulars-orders/216.pdf',
        'meta_description': (
            'DSSSB Translator (Hindi) result, post code 07/24 (Notice 216, 17 Dec 2026): 2 candidates provisionally '
            'nominated, Legislative Assembly Secretariat.'
        ),
        'description': (
            'The Delhi Subordinate Services Selection Board (DSSSB) issued Result Notice No. 216 on 17 December 2026 '
            'for the post of Translator (Hindi), post code 07/24, in the Legislative Assembly Secretariat of Delhi. '
            'The post was advertised in Advertisement No. 04/24 (with corrigenda of 29 November 2024 and 8 July '
            '2025 and an addendum of 2 September 2025) for 2 vacancies, one for OBC and one for SC.\n\n'
            'How the result was made: the Tier-II online exam was held on 2 July 2026, and 78 candidates appeared. '
            'Ten candidates were asked to upload e-dossiers between 9 and 23 October 2026; nine did so, and the '
            'candidature of the one who did not was rejected under Rejection Notice No. 215 of the same date. The '
            'result is based on the marks in the exam and on the claims made in the online application. The Board '
            'has not scrutinised documents at this stage, so the user department will check eligibility as on the '
            'cut-off date of 13 March 2024 before issuing an offer of appointment.\n\n'
            'Nominated: two candidates are provisionally nominated, one in the OBC category (Tier-II roll number '
            '240072209000013) and one in the SC category (roll number 240072210000030), subject to meeting all '
            'conditions of eligibility and the correctness of the information in the application and e-dossier.'
        ),
        'summary_hi': (
            'बोर्ड: दिल्ली अधीनस्थ सेवा चयन बोर्ड (DSSSB)\n'
            'पद: अनुवादक (हिंदी), पोस्ट कोड 07/24, दिल्ली विधानसभा सचिवालय; विज्ञापन 04/24; 2 पद (OBC 1, SC 1)\n'
            'परिणाम: परिणाम नोटिस 216, 17 दिसंबर 2026\n'
            'परीक्षा: टियर-II ऑनलाइन, 2 जुलाई 2026; 78 उपस्थित\n'
            'अनंतिम रूप से नामित: OBC – 240072209000013; SC – 240072210000030\n'
            'ई-डॉजियर: 10 बुलाए गए, 9 ने अपलोड किया, 1 की अभ्यर्थिता निरस्त (नोटिस 215)'
        ),
    },
    {
        # Source: dsssb.delhi.gov.in Notice No. 396 dated 23.12.2026 (3 pages), Programmer, post code 29/25, Delhi
        # Urban Shelter Improvement Board, Advt 02/25 dated 31.07.2025, 2 vacancies UR; Tier-I 15.07.2026, 239 appeared,
        # 8 shortlisted for e-dossier, cut-off 184.56 of 300; e-dossier window 30.12.2026 to 13.01.2027 (15 days)
        'slug': 'dsssb-programmer-29-25-edossier-notice-2026',
        'exam_name': 'DSSSB Programmer (Post Code 29/25) Result: 8 Shortlisted for E-Dossier, DUSIB',
        'organization': 'dsssb',
        'category': 'state-psc',
        'exam_year': 2026,
        'result_date': datetime.date(2026, 12, 23),
        'total_posts': 2,
        'result_pdf_link': 'https://dsssb.delhi.gov.in/sites/default/files/DSSSB/circulars-orders/result231226.pdf',
        'meta_description': (
            'DSSSB Programmer post code 29/25 (Notice 396, 23 Dec 2026): 8 shortlisted for e-dossier, cut-off 184.56 '
            'of 300. Upload documents 30 Dec to 13 Jan.'
        ),
        'description': (
            'The Delhi Subordinate Services Selection Board (DSSSB) released the Tier-I marks and the e-dossier '
            'shortlist for the post of Programmer, post code 29/25, in the Delhi Urban Shelter Improvement Board '
            '(DUSIB) in Notice No. 396 dated 23 December 2026. The post was advertised in Advertisement No. 02/25 '
            'of 31 July 2025 for 2 vacancies, both unreserved.\n\n'
            'The exam: the Tier-I online exam was held on 15 July 2026 and 239 candidates appeared. You can see your '
            'marks by logging in to your OARS account at dsssbonline.nic.in. The advertisement says there is a minimum '
            'qualifying mark only in the domain-specific Section B; the combined marks of Sections A and B are used for '
            'the final merit list.\n\n'
            'Shortlist: 8 candidates who scored at least 184.56 out of 300 are provisionally shortlisted to upload '
            'their e-dossier. The e-dossier link in OARS is open for 15 days, from 30 December 2026 to 13 January '
            '2027, and the notice says candidates who do not upload their documents in that time will be rejected '
            'with no further chance. You will also get an SMS and an email. If a technical glitch stops you, report it '
            'with screenshots to the DSSSB helpdesk within 48 hours after the window closes; a genuine case gets three '
            'more days.\n\n'
            'Documents: educational certificates and mark sheets, caste certificate, proof of experience, government '
            'servant or ex-serviceman proof and the admit card, as applicable. You must have met every essential '
            'qualification by the closing date of the application, 16 September 2025. Being asked to upload documents '
            'gives no right to selection; the final selection is on merit.'
        ),
        'summary_hi': (
            'बोर्ड: दिल्ली अधीनस्थ सेवा चयन बोर्ड (DSSSB)\n'
            'पद: प्रोग्रामर, पोस्ट कोड 29/25, दिल्ली शहरी आश्रय सुधार बोर्ड (DUSIB); विज्ञापन 02/25; 2 पद (अनारक्षित)\n'
            'टियर-I परीक्षा: 15 जुलाई 2026; 239 उपस्थित\n'
            'ई-डॉजियर हेतु शॉर्टलिस्ट: 8 अभ्यर्थी; न्यूनतम अंक 184.56 (300 में से)\n'
            'ई-डॉजियर अपलोड: 30 दिसंबर 2026 से 13 जनवरी 2027 (OARS पर)\n'
            'सूचना: नोटिस 396, 23 दिसंबर 2026'
        ),
    },
    {
        # Source: dsssb.delhi.gov.in Notice dated 21.12.2026, Stenographer Grade-I, post code 17/26, DPCC, advertisement
        # 02/26 dated 25.02.2026, closing 28.03.2026, 3 vacancies UR; one-tier exam 01.09.2026, 49 appeared, 29
        # shortlisted for skill test, cut-off 87.00 of 200
        'slug': 'dsssb-stenographer-17-26-skill-test-list',
        'exam_name': 'DSSSB Stenographer Grade-I (Post Code 17/26) Result: 29 Shortlisted for Skill Test, DPCC',
        'organization': 'dsssb',
        'category': 'state-psc',
        'exam_year': 2026,
        'result_date': datetime.date(2026, 12, 21),
        'total_posts': 3,
        'result_pdf_link': 'https://dsssb.delhi.gov.in/sites/default/files/DSSSB/circulars-orders/docs_0001_3.pdf',
        'meta_description': (
            'DSSSB Stenographer Grade-I post code 17/26 (DPCC), notice of 21 Dec 2026: 29 shortlisted for the skill '
            'test, cut-off 87 out of 200.'
        ),
        'description': (
            'The Delhi Subordinate Services Selection Board (DSSSB) released the marks and the skill-test '
            'shortlist for Stenographer, Grade-I, post code 17/26, in the Delhi Pollution Control Committee (DPCC), '
            'in a notice dated 21 December 2026. The post was advertised in the vacancy notice (Advertisement No. '
            '02/26) of 25 February 2026, with a closing date of 28 March 2026, for 3 vacancies, all unreserved.\n\n'
            'The exam: the one-tier (general) online written exam, an objective test of 200 marks, was held on 1 '
            'September 2026 and 49 candidates appeared. The prorated marks have been uploaded, and you can view them '
            'by logging in to your OARS account at dsssbonline.nic.in.\n\n'
            'Shortlist: 29 candidates have been provisionally shortlisted for the skill test. The marks of the last '
            'shortlisted candidate were 87.00 out of 200. Those who qualify will be called for the skill test '
            'separately.\n\n'
            'Please note: only candidates who declared themselves OBC (Delhi) in the online form have been considered '
            'in the OBC category. Documents have not been called at this stage, so the Board has not checked '
            'eligibility yet, and being shortlisted gives no right over the post. The list is subject to the outcome of '
            'any pending court cases.'
        ),
        'summary_hi': (
            'बोर्ड: दिल्ली अधीनस्थ सेवा चयन बोर्ड (DSSSB)\n'
            'पद: आशुलिपिक ग्रेड-I, पोस्ट कोड 17/26, दिल्ली प्रदूषण नियंत्रण समिति (DPCC); विज्ञापन 02/26; 3 पद (अनारक्षित)\n'
            'परीक्षा: एक-स्तरीय ऑनलाइन, 1 सितंबर 2026; 49 उपस्थित\n'
            'स्किल टेस्ट हेतु शॉर्टलिस्ट: 29 अभ्यर्थी; अंतिम शॉर्टलिस्ट अंक 87.00 (200 में से)\n'
            'सूचना: 21 दिसंबर 2026; स्किल टेस्ट की तिथि अलग से'
        ),
    },
    {
        # Source: sssc.uk.gov.in notice (Sankhya 2091/2026-27, 03 December 2026, signed by the Secretary):
        # written exam for Advt 79 dated 21 July 2026 (accountant, assistant accountant, office assistant-III and
        # other Group C posts, 379 posts) fixed for 17 January 2027
        'slug': 'uksssc-advt-79-accounts-exam-date-2027',
        'exam_name': 'UKSSSC Accountant, Assistant Accountant, Office Assistant-III Exam Date 2027: 17 January (Advt 79)',
        'organization': 'uksssc',
        'category': 'state-psc',
        'exam_year': 2026,
        'result_date': datetime.date(2026, 12, 3),
        'total_posts': 379,
        'result_pdf_link': 'https://sssc.uk.gov.in/recruitment-notification/',
        'meta_description': (
            'UKSSSC Accountant, Assistant Accountant, Office Assistant-III (Advt 79, 379 posts) written exam on 17 '
            'Jan 2027. Notice dated 3 Dec 2026.'
        ),
        'description': (
            'The Uttarakhand Subordinate Service Selection Commission (UKSSSC) has fixed 17 January 2027 as the '
            'date of the written competitive exam for the posts advertised under Advertisement No. 79 of 21 July '
            '2026: Accountant, Assistant Accountant, Office Assistant-III and other Group C posts in various '
            'departments of Uttarakhand, 379 posts in all. The notice, number 2091/2026-27, is dated 3 December '
            '2026 and signed by the Commission\'s Secretary.\n\n'
            'The notice gives only the date. The exam time, the exam centres and the admit card will be announced '
            'on the Commission\'s website, sssc.uk.gov.in, so keep checking its recruitment and notification '
            'page.'
        ),
        'summary_hi': (
            'आयोग: उत्तराखण्ड अधीनस्थ सेवा चयन आयोग (UKSSSC)\n'
            'विज्ञापन: संख्या 79 (21 जुलाई 2026) – लेखाकार, सहायक लेखाकार, कार्यालय सहायक-तृतीय व अन्य समूह-ग; कुल 379 पद\n'
            'लिखित प्रतियोगी परीक्षा: 17 जनवरी 2027\n'
            'सूचना: संख्या 2091/2026-27, 3 दिसंबर 2026\n'
            'समय, केंद्र और प्रवेश-पत्र: आयोग की वेबसाइट पर बाद में'
        ),
    },
    {
        # Source: sssc.uk.gov.in notice Patrank-Pariksha 393/2026-27 dated 22.12.2026, Secretary: result of Advt
        # 74/UKSSSC/2025 dated 03.12.2025, Assistant Boring Technician (Minor Irrigation Dept, Uttarakhand), 27
        # vacancies; written exam 27.09.2026; provisional merit list for document scrutiny 18.10.2026; scrutiny 17 and
        # 18.11.2026; order of merit for the selection recommendation sent to the appointing department
        'slug': 'uksssc-boring-technician-advt-74-result-2026',
        'exam_name': 'UKSSSC Assistant Boring Technician (Advt 74) Selection Recommendation List 2026',
        'organization': 'uksssc',
        'category': 'state-psc',
        'exam_year': 2026,
        'result_date': datetime.date(2026, 12, 22),
        'total_posts': 27,
        'result_pdf_link': 'https://sssc.uk.gov.in/recruitment-notification/',
        'meta_description': (
            'UKSSSC Assistant Boring Technician (Advt 74/2025, Minor Irrigation, 27 posts): selection '
            'recommendation list published 22 Dec 2026 after document scrutiny.'
        ),
        'description': (
            'The Uttarakhand Subordinate Service Selection Commission (UKSSSC) has published the provisional order '
            'of merit, the list of selection recommendations, for Assistant Boring Technician in the Minor '
            'Irrigation Department of Uttarakhand, under Advertisement No. 74/UKSSSC/2025 of 3 December 2025, for 27 '
            'vacancies. The notice, number 393/2026-27, is dated 22 December 2026 and signed by the Secretary.\n\n'
            'The process: the written competitive exam was held on 27 September 2026. The provisional merit list for '
            'document scrutiny was published on 18 October 2026, and the candidates\' documents were scrutinised at '
            'the Commission\'s office on 17 and 18 November 2026, under a notice of 9 November 2026.\n\n'
            'The result: on the basis of the exam marks and the document scrutiny, the Commission has put the '
            'provisional order of merit for the recommendation of selection on its website, sssc.uk.gov.in, and is '
            'sending it to the appointing department. Appointment letters come from the department.'
        ),
        'summary_hi': (
            'आयोग: उत्तराखण्ड अधीनस्थ सेवा चयन आयोग (UKSSSC)\n'
            'पद: सहायक बोरिंग टैक्नीशियन (लघु सिंचाई विभाग), विज्ञापन 74/2025 (3 दिसंबर 2025); 27 पद\n'
            'लिखित परीक्षा: 27 सितंबर 2026; अभिलेख सन्निरीक्षा 17–18 नवंबर 2026\n'
            'परिणाम: चयन संस्तुति की औपबंधिक श्रेष्ठता सूची 22 दिसंबर 2026 को आयोग की वेबसाइट पर\n'
            'आगे: सूची नियोक्ता विभाग को भेजी जा रही है; नियुक्ति विभाग करेगा'
        ),
    },
    {
        # Source: mppsc.mp.gov.in notice No. 13352/40/2026/Anu-10 dated 24.12.2026 (6 pages): shortlist for interview
        # of the Assistant Director Farmer Welfare and Agriculture Development (Field and Extension) Exam 2025, written
        # exam held 22.11.2026 12-3 pm at Indore, Advt 35/2025; 71 posts after the High Court order of 09.10.2026
        # (Part A 48 + Part B 23); 256 roll numbers shortlisted
        'slug': 'mppsc-assistant-director-farmer-welfare-2025-interview-list',
        'exam_name': 'MPPSC Assistant Director Farmer Welfare and Agriculture Development Exam 2025: 256 Shortlisted for Interview',
        'organization': 'mppsc',
        'category': 'state-psc',
        'exam_year': 2025,
        'result_date': datetime.date(2026, 12, 24),
        'total_posts': 71,
        'result_pdf_link': 'https://mppsc.mp.gov.in',
        'meta_description': (
            'MPPSC Assistant Director (Farmer Welfare) 2025 written result: 256 roll numbers shortlisted for the '
            'interview, for 71 posts. List of 24 Dec 2026.'
        ),
        'description': (
            'The Madhya Pradesh Public Service Commission (MPPSC), Indore, published on 24 December 2026 the '
            'roll-number-wise list of candidates provisionally shortlisted for the interview in the Assistant '
            'Director, Farmer Welfare and Agriculture Development Department (Field and Extension) Examination 2025. '
            'The notice is No. 13352/40/2026/Anu-10.\n\n'
            'About the exam: the recruitment was advertised under Advertisement No. 35/2025, with corrigenda dated '
            '1 April 2026 and 15 October 2026, and online applications closed on 24 May 2026. The written exam was '
            'held on Sunday 22 November 2026 in one session from 12:00 noon to 3:00 pm at the Indore centre.\n\n'
            'Posts: after the final order of the Madhya Pradesh High Court, Jabalpur, of 9 October 2026 in '
            'petition 5901/2019 and a letter of the General Administration Department of 17 December 2026, the posts '
            'stand at 71. Part A has 48 posts (SC 14, ST 10, OBC 24) and Part B has 23 posts. '
            'Overall the 71 posts are 23 unreserved, 14 SC, 10 ST and 24 OBC, with 25 reserved for women and 4 for '
            'persons with disabilities.\n\n'
            'The list: 256 candidates, three times the number of posts plus those tied on the last marks, have been '
            'shortlisted by roll number. Check your roll number in the list on mppsc.mp.gov.in. The list is '
            'provisional, and shortlisting does not by itself guarantee selection.\n\n'
            'What next: the interview dates and the instructions for the documents will be announced separately on '
            'the Commission\'s website. Keep your original certificates ready.'
        ),
        'summary_hi': (
            'परीक्षा: मप्र लोक सेवा आयोग – सहायक संचालक किसान कल्याण तथा कृषि विकास (क्षेत्र एवं विस्तार) परीक्षा-2025\n'
            'लिखित परीक्षा: 22 नवंबर 2026, इंदौर (दोपहर 12 से 3 बजे)\n'
            'परिणाम: साक्षात्कार हेतु लघुसूचीकृत 256 अभ्यर्थियों की अनुक्रमांकवार सूची, 24 दिसंबर 2026\n'
            'पद: 71 (अनारक्षित 23, SC 14, ST 10, OBC 24; महिलाओं हेतु 25, दिव्यांग 4) – उच्च न्यायालय के 9 अक्टूबर 2026 के आदेश के बाद\n'
            'विज्ञापन: 35/2025\n'
            'आगे: साक्षात्कार की तिथि आयोग की वेबसाइट पर अलग से'
        ),
    },
    {
        # Source: mppsc.mp.gov.in selection list No. 13341/34/2026/Chayan dated 24.12.2026 (6 pages): Assistant
        # Director / Veterinary Assistant Surgeon / Veterinary Extension Officer Exam 2026, Advt 04/2026 dated
        # 10.03.2026; Part A 70 posts (22 UR, 13 SC, 16 ST, 11 OBC, 8 EWS), Part B 10 posts; main list headed 80
        'slug': 'mppsc-veterinary-assistant-surgeon-2026-selection-list',
        'exam_name': 'MPPSC Assistant Director, Veterinary Assistant Surgeon and Extension Officer 2026: Selection List for 80 Posts',
        'organization': 'mppsc',
        'category': 'state-psc',
        'exam_year': 2026,
        'result_date': datetime.date(2026, 12, 24),
        'total_posts': 80,
        'result_pdf_link': 'https://mppsc.mp.gov.in',
        'meta_description': (
            'MPPSC Assistant Director / Veterinary Assistant Surgeon / Veterinary Extension Officer 2026 final '
            'selection list for 80 posts, out 24 Dec 2026.'
        ),
        'description': (
            'The Madhya Pradesh Public Service Commission (MPPSC) published on 24 December 2026 the selection list '
            'for the Assistant Director / Veterinary Assistant Surgeon / Veterinary Extension Officer Examination '
            '2026, for posts in the Animal Husbandry and Dairy Department of Madhya Pradesh (notice No. '
            '13341/34/2026/Chayan).\n\n'
            'The recruitment was advertised in Advertisement No. 04/2026 of 10 March 2026. Part A of the posts has '
            '70 posts: 22 unreserved, 13 SC, 16 ST, 11 OBC and 8 EWS, of which 8, 5, 6, 4 and 3 are reserved for '
            'women, with no posts for persons with disabilities. Part B has 10 posts. After the High Court order of '
            '9 October 2026 in petition 5901/2019 and the General Administration Department letter of 17 December '
            '2026, the main list is drawn up for 80 posts: 32 unreserved, 13 SC, 16 ST, 11 OBC and 8 EWS, with 11, 5, 6, '
            '4 and 3 of them reserved for women.\n\n'
            'How the list was made: the Commission selected candidates in merit order by the total of their '
            'marks in the written exam and the interview. The main list gives, serial by serial, the roll number, '
            'name, gender, the seat they were selected against (unreserved, unreserved female and so on) and '
            'their category (UNR, EWS, OBC, SC, ST). Appointments will be '
            'made by the Animal Husbandry and Dairy Department.\n\n'
            'Where to see it: the selection list is in the results section of mppsc.mp.gov.in, dated 24 December '
            '2026, and the Commission has also put up a separate list of the marks obtained.'
        ),
        'summary_hi': (
            'परीक्षा: मप्र लोक सेवा आयोग – सहायक संचालक/पशु चिकित्सा सहायक शल्यज्ञ/पशु चिकित्सा विस्तार अधिकारी परीक्षा-2026 (पशुपालन एवं डेयरी विभाग)\n'
            'परिणाम: चयन सूची 24 दिसंबर 2026 को जारी\n'
            'पद: भाग-ए 70 (अनारक्षित 22, SC 13, ST 16, OBC 11, EWS 8) और भाग-बी 10; मुख्य सूची कुल 80 पदों की\n'
            'विज्ञापन: 04/2026 (10 मार्च 2026)\n'
            'सूची में: अनुक्रमांक, नाम, लिंग, सीट और श्रेणी\n'
            'आगे: नियुक्ति पशुपालन एवं डेयरी विभाग द्वारा'
        ),
    },
    {
        # Source: bpsc.bihar.gov.in notices - "Document Verification Program: Integrated 71st Combined Competitive
        # Examination" dated 18.11.2026 (10 pages; main result published 06.11.2026, CCE-3185 + FAO-207 = 3392
        # successful; DV 01.12.2026 to 28.12.2026, two sessions daily at 10 am and 2 pm, by roll number) and the
        # Important Notice dated 07.12.2026 on the disability test of 43 DD, 42 VI and 61 OH candidates at IGIMS Patna
        'slug': 'bpsc-71st-cce-mains-result-document-verification-2026',
        'exam_name': 'BPSC 71st Combined Competitive Exam (Mains) Result 2026: 3,392 Pass, Document Verification 1 to 28 Dec',
        'organization': 'bpsc',
        'category': 'state-psc',
        'exam_year': 2026,
        'result_date': datetime.date(2026, 11, 6),
        'total_posts': None,
        'result_pdf_link': 'https://bpsc.bihar.gov.in',
        'meta_description': (
            'BPSC 71st CCE Mains result (6 Nov 2026): 3,392 passed. Document verification 1-28 Dec in Patna, then '
            'interview. Documents to carry and PwD medical dates.'
        ),
        'description': (
            'The Bihar Public Service Commission (BPSC) published the result of the Integrated 71st Combined '
            '(Main/Written) Competitive Examination on 6 November 2026. In all 3,392 candidates were declared '
            'successful: 3,185 for the Combined Competitive Examination (CCE) posts and 207 for the Finance '
            'Accounts Officer (FAO) posts.\n\n'
            'Document verification: in a notice dated 18 November 2026 the Commission called all the successful '
            'candidates to its office in Patna (15, Nehru Path, Bailey Road) for document verification, from 1 '
            'December to 28 December 2026. Each day has two sessions, a first at 10:00 am and a second at 2:00 pm, '
            'and the notice lists the roll numbers for each session day by day (for example, 1 December from '
            'roll number 100079 in the first session and 110505 in the second). Find your roll number in the '
            'notice and report on your date and session, at least one hour before it starts.\n\n'
            'What to carry: original certificates and mark sheets with self-attested photocopies, including the '
            'caste certificate (SC, ST, EBC or backward class) in the format issued by the Bihar government, a '
            'non-creamy layer certificate for backward class candidates, the EWS certificate for the relevant year '
            'if you claim EWS, the permanent residence certificate, certificates for disability, ex-servicemen, '
            'freedom fighter\'s family or government-service claims, a no-objection certificate if you work for '
            'the government or a public sector body, two recent passport-size photographs and a photo identity '
            'card with one photocopy. Electronic gadgets such as mobile phones and Bluetooth devices are not allowed '
            'inside the Commission\'s premises.\n\n'
            'Important: being called for verification does not by itself make your candidature final. If a claim '
            'cannot be proved by the original document, the Commission can cancel the candidature.\n\n'
            'Candidates with disabilities: in a notice dated 7 December 2026 the Commission listed 146 successful '
            'candidates (43 hearing-impaired, 42 visually impaired and 61 with locomotor disability) who must '
            'take a disability test at IGIMS, Sheikhpura, Bailey Road, Patna. They were to report at the OPD at '
            '9:00 am on dates between 10 and 23 December 2026, and then meet the Medical Superintendent, IGIMS, '
            'with the complete report on 24 December 2026 at 10:00 am before the medical board.\n\n'
            'What next: after document verification the Commission will hold interviews, and the dates will be '
            'announced on bpsc.bihar.gov.in.'
        ),
        'summary_hi': (
            'परीक्षा: बिहार लोक सेवा आयोग (BPSC) एकीकृत 71वीं संयुक्त (मुख्य/लिखित) प्रतियोगिता परीक्षा\n'
            'परिणाम: 6 नवंबर 2026 को घोषित; कुल 3,392 सफल (CCE 3,185 और FAO 207)\n'
            'दस्तावेज़ सत्यापन: 1 दिसंबर से 28 दिसंबर 2026, पटना में आयोग कार्यालय; दो पालियाँ – सुबह 10 बजे और दोपहर 2 बजे, अनुक्रमांक के अनुसार तिथि\n'
            'साथ ले जाएँ: मूल प्रमाण पत्र व स्व-सत्यापित प्रतियाँ, जाति/नॉन-क्रीमीलेयर/EWS/निवास प्रमाण पत्र, एनओसी (सरकारी सेवा में हों तो), दो फोटो, फोटो पहचान पत्र\n'
            'दिव्यांग अभ्यर्थी: 146 (43 मूक-बधिर, 42 दृष्टिबाधित, 61 चलन्त) की जाँच IGIMS पटना में 10–23 दिसंबर; रिपोर्ट के साथ 24 दिसंबर को सुबह 10 बजे\n'
            'आगे: दस्तावेज़ सत्यापन के बाद साक्षात्कार; तिथि bpsc.bihar.gov.in पर'
        ),
    },
    {
        # Source: bpsc.bihar.gov.in Important Notice dated 22.12.2026 signed by the Controller of Examinations:
        # Integrated 72nd Combined (Preliminary) Competitive Examination on 17.01.2027, 12:00 noon to 02:00 pm,
        # in district centres within Bihar
        'slug': 'bpsc-72nd-prelims-exam-date-2027',
        'exam_name': 'BPSC 72nd Combined Prelims Exam Date 2027: 17 January',
        'organization': 'bpsc',
        'category': 'state-psc',
        'exam_year': 2026,
        'result_date': datetime.date(2026, 12, 22),
        'total_posts': None,
        'result_pdf_link': 'https://bpsc.bihar.gov.in',
        'meta_description': (
            'BPSC 72nd Combined (Preliminary) exam on 17 Jan 2027, 12 noon to 2 pm, at district centres in Bihar. '
            'Notice dated 22 Dec 2026.'
        ),
        'description': (
            'The Bihar Public Service Commission (BPSC) has announced, in an important notice of 22 December 2026 '
            'signed by its Controller of Examinations, that the Integrated 72nd Combined (Preliminary) '
            'Competitive Examination will be held on Sunday 17 January 2027 from 12:00 noon to 2:00 pm. The exam '
            'will be held at centres in districts within Bihar.\n\n'
            'The notice gives only the date, the time and the fact that the centres are in Bihar\'s districts. The '
            'admit card and the list of centres are not out yet; watch bpsc.bihar.gov.in. When the admit card '
            'is released, you will download it with your registration details, and you should carry it with an '
            'original photo identity card.\n\n'
            'This notice concerns only the exam date; applications for this exam have closed.'
        ),
        'summary_hi': (
            'परीक्षा: बिहार लोक सेवा आयोग एकीकृत 72वीं संयुक्त (प्रारंभिक) प्रतियोगिता परीक्षा\n'
            'तिथि: 17 जनवरी 2027 (रविवार), दोपहर 12:00 से 2:00 बजे तक\n'
            'केंद्र: बिहार के जिलों में\n'
            'सूचना: परीक्षा नियंत्रक, 22 दिसंबर 2026\n'
            'प्रवेश-पत्र: अभी जारी नहीं; bpsc.bihar.gov.in देखते रहें'
        ),
    },
    {
        # Source: psc.uk.gov.in/candidate-corner/results, UKPSC notices dated 10.12.2026 signed by the Secretary:
        # No. 137/04/Adhinasth Shiksha Pravakta/G-2/2026-27 (press note) and No. 136/... (document verification list,
        # 2 pages: Lecturer Hindi general branch TOTAL = 247, women branch TOTAL = 36, note on 7 pending writ petitions)
        'slug': 'ukpsc-lecturer-hindi-2025-dv-list',
        'exam_name': 'UKPSC Lecturer (Pravakta) Hindi Group C Exam 2025: Document Verification List',
        'organization': 'ukpsc',
        'category': 'teaching',
        'exam_year': 2025,
        'result_date': datetime.date(2026, 12, 10),
        'total_posts': None,
        'result_pdf_link': 'https://psc.uk.gov.in/candidate-corner/results',
        'meta_description': (
            'UKPSC Lecturer Hindi (general and women branch) 2025: 247 and 36 roll numbers called for document '
            'verification on 10 Dec 2026.'
        ),
        'description': (
            'The Uttarakhand Public Service Commission (UKPSC), Haridwar, has issued the document verification list '
            'for Lecturer (Pravakta) Hindi in the Uttarakhand Special Subordinate Education (Lecturer Cadre, Group '
            'C) Service (General Branch and Women Branch) Exam 2025. The list and a press note are dated 10 December '
            '2026 and are in the Results section of psc.uk.gov.in.\n\n'
            'About the exam: the recruitment was advertised under advertisement A-3/S-1/DR(L.I.C)/2025 dated 30 '
            'December 2025, with corrigenda dated 31 December 2025 and 24 September 2026. The written (objective) '
            'exam for Lecturer Hindi was held in two sessions on 30 May 2026.\n\n'
            'Who is on the list: candidates were taken in order of merit from the total of their marks in the '
            'written papers, three times the number of vacancies, and five times for vacancies for persons with '
            'disabilities. The list gives roll numbers only, in roll number order, and is provisional.\n'
            'Lecturer Hindi (General Branch): 247 roll numbers.\n'
            'Lecturer Hindi (Women Branch): 36 roll numbers.\n\n'
            'What happens next: the claims made in each candidate\'s online application will be checked against the '
            'original documents. If a claim cannot be confirmed from the certificates, the candidature will be '
            'cancelled under the rules. The Commission will publish the dates and detailed instructions for document '
            'verification separately on its website. The final answer key and cut-off marks will be released only '
            'after the final selection result, and marks will be given under the RTI Act only after that.\n\n'
            'Court cases: the list is subject to the final decision of the Uttarakhand High Court, Nainital, in seven '
            'pending writ petitions (Nos. 2316, 2073, 2084, 2113, 2093 and 2109 (S/S) of 2024 and 44 (M/B) of '
            '2025).'
        ),
        'summary_hi': (
            'परीक्षा: UKPSC उत्तराखंड विशेष अधीनस्थ शिक्षा (प्रवक्ता संवर्ग समूह-ग) सेवा (सामान्य एवं महिला शाखा) '
            'परीक्षा 2025, प्रवक्ता हिंदी\n'
            'लिखित परीक्षा: 30 मई 2026 (दो सत्र)\n'
            'अभिलेख सत्यापन सूची (10 दिसंबर 2026): सामान्य शाखा 247, महिला शाखा 36 अनुक्रमांक\n'
            'आधार: रिक्तियों के तीन गुना (दिव्यांग रिक्तियों के पांच गुना) अभ्यर्थी, मेरिट के अनुसार\n'
            'आगे: अभिलेख सत्यापन की तिथि आयोग की वेबसाइट पर अलग से जारी होगी\n'
            'अंतिम उत्तर कुंजी और कट-ऑफ: अंतिम चयन परिणाम के बाद'
        ),
    },
    {
        # Source: psc.uk.gov.in/candidate-corner/results, three UKPSC notices dated 10.12.2026 signed by the Secretary:
        # No. 65/36/AGO(RO/ARO-2024)/G-1/2025-26 (selection result, 4 RO and 3 ARO with roll numbers and categories),
        # No. 66/... (press note: written exam 31.01.2026, marks list on the website) and No. 67/... (cut-off marks)
        'slug': 'ukpsc-ro-aro-advocate-general-office-2024-result',
        'exam_name': 'UKPSC RO / ARO (Advocate General Office, Nainital) Exam 2024 Final Result',
        'organization': 'ukpsc',
        'category': 'state-psc',
        'exam_year': 2024,
        'result_date': datetime.date(2026, 12, 10),
        'total_posts': None,
        'result_pdf_link': 'https://psc.uk.gov.in/candidate-corner/results',
        'meta_description': (
            'UKPSC Review Officer and Assistant Review Officer (Advocate General Office, Nainital) 2024 final '
            'result: 7 selected, cut-off marks.'
        ),
        'description': (
            'The Uttarakhand Public Service Commission (UKPSC), Haridwar, has declared the final selection result of '
            'the Review Officer / Assistant Review Officer Exam 2024 for the office of the Advocate General, '
            'Nainital, on 10 December 2026. The posts were advertised under advertisement A-2/E-2/DR/AGO(RO/ARO)/'
            '2024-25 dated 6 September 2024.\n\n'
            'How the selection was made: the main (written) exam was held on 31 January 2026. Candidates were then '
            'selected on merit, after the Hindi and English typing test and document verification.\n\n'
            'Selected candidates:\n'
            'Review Officer (4): roll numbers 503977 and 500556 (unreserved), 502227 and 503387 (Scheduled Caste).\n'
            'Assistant Review Officer (3): roll numbers 502286 and 501298 (unreserved) and 504442 (Scheduled '
            'Caste).\n\n'
            'Cut-off marks (marks of the last selected candidate):\n'
            'Review Officer: unreserved 273, Scheduled Caste 237.\n'
            'Assistant Review Officer: unreserved 232, Scheduled Caste 189.\n\n'
            'The Commission has also put up a roll-number-wise list of written exam marks with the typing test '
            'qualified or not qualified status for every candidate who appeared. All three PDFs are in the Results '
            'section of psc.uk.gov.in.'
        ),
        'summary_hi': (
            'परीक्षा: UKPSC समीक्षा अधिकारी / सहायक समीक्षा अधिकारी परीक्षा 2024, महाधिवक्ता कार्यालय, नैनीताल\n'
            'मुख्य/लिखित परीक्षा: 31 जनवरी 2026; अंतिम परिणाम: 10 दिसंबर 2026\n'
            'चयन: मेरिट, हिंदी/अंग्रेजी टंकण परीक्षा और अभिलेख सत्यापन के आधार पर\n'
            'चयनित: समीक्षा अधिकारी 4, सहायक समीक्षा अधिकारी 3\n'
            'कट-ऑफ: समीक्षा अधिकारी अनारक्षित 273, अनुसूचित जाति 237; सहायक समीक्षा अधिकारी अनारक्षित 232, '
            'अनुसूचित जाति 189\n'
            'अंक सूची: psc.uk.gov.in के Results सेक्शन में'
        ),
    },
    {
        # Source: rssb.rajasthan.gov.in/results (Exam Name: UPPER PRIMARY SCHOOL TEACHER), order F.14(162)RSSB/
        # ARTHANA/SAN.SHI.VI./ADHY/BHARTI/2024 Part File(3) of 09.12.2026 "Final Recommendation and Cut-Off Marks
        # (Math-SCI)" (8 pages, RajKaj 25804858) and Part File order of 10.12.2026 "Final Recommendation and Cut Off
        # Marks (ENGLISH)" (2 pages, RajKaj 25826171). The Hindi final recommendation PDF listed on 09.12.2026
        # returned 404 on the RSSB server, so Hindi figures are not given here.
        'slug': 'rssb-sanskrit-upper-primary-teacher-2025-result',
        'exam_name': 'RSSB Upper Primary Teacher (Sanskrit Education) Level-2 2025 Final Result and Cut-off',
        'organization': 'rssb',
        'category': 'teaching',
        'exam_year': 2025,
        'result_date': datetime.date(2026, 12, 9),
        'total_posts': 2123,
        'result_pdf_link': 'https://rssb.rajasthan.gov.in/storage/result_item/1796810591.pdf',
        'meta_description': (
            'RSSB Upper Primary Teacher (Sanskrit Education) 2025 final result: 946 selected in Maths-Science, '
            'category cut-offs, English update.'
        ),
        'description': (
            'The Rajasthan Staff Selection Board (RSSB), Jaipur, has started issuing the final results of the '
            'Upper Primary School Teacher (Sanskrit Education) Level-2 (classes 6 to 8) Direct Recruitment 2025. '
            'This is the teacher recruitment for the Sanskrit Education Department of Rajasthan. The Board '
            'published the Maths-Science and Hindi final recommendations on 9 December 2026 and an English update on '
            '10 December 2026, in the Result section of rssb.rajasthan.gov.in (choose Exam Name "UPPER PRIMARY '
            'SCHOOL TEACHER").\n\n'
            'About the recruitment: 2,123 posts in five subjects under advertisement 09/2025 dated 6 November 2025, '
            'amended on 7 November 2025 and 19 May 2026.\n\n'
            'Maths-Science final result: the written exam for this subject was held on 18 January 2026, with 970 '
            'posts in the non-scheduled area and 74 in the scheduled area. On 4 June 2026 about two times as many '
            'candidates were shortlisted for document verification. Based on the department\'s verification '
            'report, the Board has now finally selected 946 candidates, 877 in the non-scheduled area and 69 in the '
            'scheduled area, and sent their names to the Sanskrit Education Department for appointment. The '
            'results of 53 candidates (51 non-scheduled, 2 scheduled) have been kept provisional; the Board will '
            'publish their details separately.\n\n'
            'Maths-Science cut-off marks, non-scheduled area: General 221.8404, OBC 218.8357, EWS 214.4977 (female '
            '214.0563), MBC 212.2817 (female 202.6009), SC 202.939 (female 201.0516), ST 195.5962. General widow '
            '131.7746, divorcee 194.6009, ex-serviceman 111.2113. Persons with disabilities: locomotor/cerebral palsy '
            '181.5869, blind/low vision 146.6761, intellectual and multiple disabilities 111.7746, hearing impaired '
            '108.5446; sportsperson 179.8122.\n\n'
            'Maths-Science cut-off marks, scheduled area: General 205.831 (female 203.3803), SC 199.3803, ST '
            '173.5869 (female 163.5775); locomotor/cerebral palsy 131.784, blind/low vision 129.2207.\n\n'
            'English update (10 December 2026): after the English result of 1 December 2026, the Board finally '
            'selected two more scheduled-area candidates and withdrew the recommendation of two others. The revised '
            'scheduled-area cut-off is General 164.4218 and ST 130.9388; all other English cut-offs stay the same.\n\n'
            'To check your name, open the PDF for your subject and area and look for your roll number. The Board '
            'asks candidates to keep checking rssb.rajasthan.gov.in for further updates.'
        ),
        'summary_hi': (
            'भर्ती: RSSB उच्च प्राथमिक विद्यालय अध्यापक (संस्कृत शिक्षा) लेवल-2, कक्षा 6 से 8, सीधी भर्ती 2025, '
            'विज्ञापन 09/2025, 5 विषयों में कुल 2123 पद\n'
            'गणित-विज्ञान अंतिम परिणाम (9 दिसंबर 2026): कुल 946 चयनित (गैर अनुसूचित क्षेत्र 877, अनुसूचित क्षेत्र 69)\n'
            'कट-ऑफ (गैर अनुसूचित, गणित-विज्ञान): सामान्य 221.8404, OBC 218.8357, EWS 214.4977, MBC 212.2817, '
            'SC 202.939, ST 195.5962\n'
            'कट-ऑफ (अनुसूचित क्षेत्र, गणित-विज्ञान): सामान्य 205.831, SC 199.3803, ST 173.5869\n'
            'प्रोविजनल: 53 अभ्यर्थियों का परिणाम रोका गया\n'
            'अंग्रेजी (10 दिसंबर): अनुसूचित क्षेत्र में 2 और चयनित, संशोधित कट-ऑफ सामान्य 164.4218, ST 130.9388'
        ),
    },
    {
        # Source: UPSSSC notice No. 293/07/Computer Anubhag (Barah)/2025-26/11-Pariksha/2024 dated 01.12.2026 signed
        # by the Secretary (41-page PDF on upsssc.gov.in Notifications/Advertisements: 2-page notice with category
        # tables, 38-page roll number list, cut-off page No. 1453/Gopan/1/6/2025/2026 dated 01.12.2026)
        'slug': 'upsssc-female-health-worker-2024-final-result',
        'exam_name': 'UPSSSC Female Health Worker (ANM) Final Result: 5,261 Selected, Cut-off',
        'organization': 'upsssc',
        'category': 'medical',
        'exam_year': 2024,
        'result_date': datetime.date(2026, 12, 1),
        'total_posts': 5272,
        'result_pdf_link': 'https://upsssc.gov.in/AllNotifications.aspx',
        'meta_description': (
            'UPSSSC Swasthya Karyakarta (Mahila) final result: 5,261 selected for 5,272 posts, category-wise '
            'cut-off marks and selection numbers.'
        ),
        'description': (
            'The Uttar Pradesh Subordinate Services Selection Commission (UPSSSC, Lucknow) has declared the final '
            'selection result of the Female Health Worker (Swasthya Karyakarta Mahila) Main Exam under '
            'Advertisement 11-Exam/2024, based on PET 2023. The notice is dated 1 December 2026 and is signed by '
            'the Commission\'s Secretary. The PDF on upsssc.gov.in (Notifications/Advertisements) has the notice, a '
            '38-page list of selected roll numbers and a one-page cut-off table.\n\n'
            'About the recruitment: 5,272 posts under the Directorate General of Family Welfare, Uttar Pradesh: '
            '4,892 under general selection and 380 under special selection. Applications closed on 27 November '
            '2024 and the written exam was held on 11 January 2026. Selection was by merit on the written marks, '
            'with bonus (adhimani) marks added where they applied, after eligibility and record checks.\n\n'
            'Selected: 5,261 candidates in all, 4,881 against the 4,892 general selection posts and 380 against the '
            '380 special selection posts. In general selection, 10 ST posts went unfilled for lack of candidates '
            'and were carried forward, and 1 SC post has been kept vacant under a High Court order.\n\n'
            'General selection by category (posts / selected): Unreserved 2,399 / 2,399; SC 435 / 434; ST 10 / 0; '
            'OBC 1,559 / 1,559; EWS 489 / 489. Horizontal reservation: 29 dependants of freedom fighters were '
            'selected against 97 posts; no ex-servicemen (244 posts) or outstanding sportspersons (97 posts) were '
            'available, so those posts went to other candidates in merit order. All posts are for women.\n\n'
            'Special selection: 380 posts were reserved for ST candidates, but only 133 ST candidates were '
            'available. Under the UP reservation law, the remaining 247 posts went to SC candidates in merit '
            'order.\n\n'
            'Cut-off marks, general selection (marks of the last selected candidate): Unreserved 66.25, SC 62.00, '
            'OBC 61.25, EWS 60.00; no ST candidate available; dependants of freedom fighters 33.75.\n'
            'Cut-off marks, special selection: ST 31.75; SC (against the remaining ST posts) 60.25; dependants of '
            'freedom fighters 42.50.\n\n'
            'Some candidates were included provisionally for various reasons; their final selection depends on '
            'the Commission or the Family Welfare department. The whole result is also subject to orders in writ '
            'petitions and special appeals pending in the High Court, and to any future cases.\n\n'
            'To check your name, open the 1 December 2026 Swasthya Karyakarta (Mahila) notice in the '
            'Notifications/Advertisements section of upsssc.gov.in and search the list for your roll number.'
        ),
        'summary_hi': (
            'भर्ती: UPSSSC स्वास्थ्य कार्यकर्ता (महिला) मुख्य परीक्षा, विज्ञापन 11-परीक्षा/2024 (PET 2023), '
            'परिवार कल्याण महानिदेशालय उत्तर प्रदेश\n'
            'पद: कुल 5272 (सामान्य चयन 4892, विशेष चयन 380)\n'
            'लिखित परीक्षा: 11 जनवरी 2026; अंतिम परिणाम: 1 दिसंबर 2026\n'
            'चयनित: कुल 5261 (सामान्य चयन 4881, विशेष चयन 380)\n'
            'कट-ऑफ (सामान्य चयन): अनारक्षित 66.25, अनुसूचित जाति 62.00, OBC 61.25, EWS 60.00\n'
            'कट-ऑफ (विशेष चयन): अनुसूचित जनजाति 31.75, अनुसूचित जाति 60.25\n'
            'विशेष चयन: ST के 133 उम्मीदवार ही उपलब्ध, शेष 247 पदों पर SC उम्मीदवार चयनित\n'
            'अपना नाम: upsssc.gov.in पर 1 दिसंबर 2026 की सूचना में रोल नंबर देखें'
        ),
    },
    {
        # Source: rssb.rajasthan.gov.in/results (Exam Name: Forester), 08.12.2026 - "Information Regarding Online
        # Scrutiny form of Provisionally Selected Candidates For Document Verification And Cut Off Marks" (3 pages,
        # F29(84)/RSSB/Result_Cell/Forester/2026, cut-off tables, scrutiny portal 10-14.12.2026) and "List of
        # Provisionally Selected Candidate's for Document Verification" (15 pages, 608 rows, top 91.3333); Forest
        # Department office order F15(05)2026/17204 (DV 17-18.12.2026, 9.30 am, RWFTI Jaipur, documents to bring)
        'slug': 'rssb-forester-2026-dv-list-cut-off',
        'exam_name': 'RSSB Forester 2026 Result: Document Verification List and Cut-off',
        'organization': 'rssb',
        'category': 'state-psc',
        'exam_year': 2026,
        'result_date': datetime.date(2026, 12, 8),
        'total_posts': 259,
        'result_pdf_link': 'https://rssb.rajasthan.gov.in/storage/result_item/1796732365.pdf',
        'meta_description': (
            'RSSB Forester 2026: 608 shortlisted for document verification on 17-18 Dec 2026, scrutiny form '
            '10-14 Dec, category-wise cut-off marks.'
        ),
        'description': (
            'The Rajasthan Staff Selection Board (RSSB), Jaipur, has published the list of candidates provisionally '
            'shortlisted for eligibility checking and document verification in the Forester (Vanpal) Direct '
            'Recruitment 2026, together with the cut-off marks. Both PDFs were released on 8 December 2026 and are '
            'in the Result section of rssb.rajasthan.gov.in (choose Exam Name "Forester").\n\n'
            'About the recruitment: 259 Forester posts in the Rajasthan Forest Department, 213 in the non-scheduled '
            'area (NTSP) and 46 in the scheduled area (TSP), under advertisement 01/2026 dated 5 January 2026. Only '
            'candidates who had qualified in the Common Eligibility Test (Senior Secondary level) 2024 could apply. '
            'The written exam was held on 28 June 2026 (morning shift) and the merit-wise result came out on 14 '
            'August 2026, when about five times the posts in each category were called for the physical '
            'measurement and efficiency test.\n\n'
            'Who is in the new list: from the candidates the Forest Department declared qualified in the physical '
            'tests, about two times the posts in each category in the non-scheduled area, and all qualified '
            'candidates in the scheduled area, have been shortlisted. The list has 608 names in merit order with '
            'rank, application number, roll number, category and marks. The highest marks in the list are '
            '91.3333.\n\n'
            'Cut-off marks, non-scheduled area (general / female): General 80.0000 / 74.3333; OBC 79.0000 / '
            '73.3333; MBC 78.3333 / 67.6667; EWS 77.6667 / 68.0000; SC 71.3333 / 64.3333; ST 69.0000 / 62.6667. '
            'General widow 41.6667, divorcee 62.0000, ex-serviceman 57.0000; acid attack victim 30.3333.\n\n'
            'Cut-off marks, scheduled area (general / female): General 69.6667 / 59.6667; SC 64.0000 / 52.3333; ST '
            '57.0000 / 51.0000.\n\n'
            'Step 1, detailed form cum scrutiny form (10 to 14 December 2026): log in with your SSO ID, open the '
            'Recruitment Portal, go to My Recruitment, then Detailed Form cum Scrutiny, and click Apply Now against '
            'Forester 2026. The document verification fee is also paid online. Print two copies of the completed '
            'form and a copy of the fee receipt.\n\n'
            'Step 2, document verification (17 and 18 December 2026, from 9.30 am): at the Rajasthan Forestry and '
            'Wildlife Training Institute (RWFTI), opposite Jawahar Kala Kendra, JLN Marg, Jaipur. The Forest '
            'Department\'s order lists which roll numbers come on which day. Bring the two printed copies of the '
            'detailed form, the fee receipt, original certificates (education, age, caste, domicile, character, '
            'special qualification, marriage, sports, nationality and in-service, as they apply to you), two '
            'self-attested copies of each, a photo identity card and two passport-size colour photos.\n\n'
            'Being on this list is not final selection. The Board can remove a candidate at any stage if wrong '
            'information or unfair means comes to light.'
        ),
        'summary_hi': (
            'भर्ती: RSSB वनपाल (Forester) सीधी भर्ती 2026, वन विभाग राजस्थान, कुल 259 पद (गैर अनुसूचित 213, '
            'अनुसूचित 46), विज्ञापन 01/2026\n'
            'सूची: 8 दिसंबर 2026 को दस्तावेज सत्यापन के लिए 608 उम्मीदवारों की अस्थायी सूची और कट-ऑफ\n'
            'कट-ऑफ (गैर अनुसूचित क्षेत्र): सामान्य 80.0000, OBC 79.0000, MBC 78.3333, EWS 77.6667, SC 71.3333, '
            'ST 69.0000\n'
            'कट-ऑफ (अनुसूचित क्षेत्र): सामान्य 69.6667, SC 64.0000, ST 57.0000\n'
            'विस्तृत आवेदन सह संवीक्षा प्रपत्र: 10 से 14 दिसंबर 2026, SSO ID से Recruitment Portal पर\n'
            'दस्तावेज सत्यापन: 17 और 18 दिसंबर 2026, सुबह 9:30 बजे, RWFTI, जवाहर कला केंद्र के सामने, '
            'JLN मार्ग, जयपुर\n'
            'साथ लाएं: विस्तृत आवेदन की 2 प्रतियां, शुल्क रसीद, मूल प्रमाण पत्र और उनकी 2 स्वप्रमाणित प्रतियां, '
            'फोटो पहचान पत्र, 2 रंगीन फोटो'
        ),
    },
    {
        # Source: rssb.rajasthan.gov.in/results (Exam Name: Jamadar Grade II), 08.12.2026 - "Information Regarding
        # Online Scrutiny form of Provisionally Selected Candidates For Document Verification" (2 pages,
        # F29(37)/RSSB/Result_Cell/JAMADAR_GR_II/2025; 89 posts, advt 07/2025, exam 27.12.2025, scrutiny portal
        # 10-14.12.2026) and "List of Provisionally Selected Candidate's for Document Verification" (3 pages, 89 rows)
        'slug': 'rssb-jamadar-grade-2-2025-dv-list',
        'exam_name': 'RSSB Jamadar Grade II 2025 Result: Document Verification List',
        'organization': 'rssb',
        'category': 'state-psc',
        'exam_year': 2025,
        'result_date': datetime.date(2026, 12, 8),
        'total_posts': 89,
        'result_pdf_link': 'https://rssb.rajasthan.gov.in/storage/result_item/1796731971.pdf',
        'meta_description': (
            'RSSB Jamadar Grade II 2025 (Excise Department, 89 posts): document verification list out 8 Dec '
            '2026. Fill the scrutiny form from 10 to 14 Dec.'
        ),
        'description': (
            'The Rajasthan Staff Selection Board (RSSB), Jaipur, has published the list of candidates provisionally '
            'shortlisted for eligibility checking and document verification in the Jamadar Grade II Direct '
            'Recruitment 2025. The list and the notice with it were released on 8 December 2026 in the Result '
            'section of rssb.rajasthan.gov.in (choose Exam Name "Jamadar Grade II").\n\n'
            'About the recruitment: 89 posts of Jamadar Grade II in the preventive branch of the Rajasthan Excise '
            'Department, Udaipur, 80 in the non-scheduled area and 9 in the scheduled area. The advertisement, '
            'number 07/2025, was issued on 16 October 2025 and amended on 25 November and 22 December 2025. The '
            'written exam was held on 27 December 2025 (11 am to 1 pm). The merit-wise result came out on 17 '
            'February 2026, when about three times the posts in each category were called for the physical '
            'fitness and physical efficiency test.\n\n'
            'Who is in the new list: all candidates the Excise Department declared qualified in the physical tests '
            'have been provisionally shortlisted for document verification. The list has 89 names in merit order '
            'with rank, application number, roll number, category, whether scheduled area, and marks. The highest '
            'marks in the list are 80.8081.\n\n'
            'What to do now: fill the online detailed application cum scrutiny form between 10 and 14 December '
            '2026. Log in with your SSO ID and open the Recruitment Portal; the form is under My Recruitment. The '
            'date and place of document verification will be announced separately, so keep checking '
            'rssb.rajasthan.gov.in.\n\n'
            'Being on this list is not final selection. The Board can remove a candidate at any stage if wrong '
            'information or unfair means comes to light.'
        ),
        'summary_hi': (
            'भर्ती: RSSB जमादार ग्रेड-II सीधी भर्ती 2025, आबकारी विभाग राजस्थान, कुल 89 पद (गैर अनुसूचित 80, '
            'अनुसूचित 9), विज्ञापन 07/2025\n'
            'परीक्षा: 27 दिसंबर 2025; वरीयतानुसार परिणाम 17 फरवरी 2026\n'
            'सूची: 8 दिसंबर 2026 को दस्तावेज सत्यापन के लिए 89 उम्मीदवारों की अस्थायी सूची\n'
            'उच्चतम अंक: 80.8081\n'
            'विस्तृत आवेदन सह संवीक्षा प्रपत्र: 10 से 14 दिसंबर 2026, SSO ID से Recruitment Portal पर\n'
            'दस्तावेज सत्यापन की तारीख: बोर्ड की वेबसाइट पर अलग से जारी होगी'
        ),
    },
    {
        # Source: aiimsexams.ac.in Results - "Result of Online Seat Allocation of NORCET-11", Result Notification No.
        # 317/2026 dated 02.12.2026 (36 pages, 2,131 allocations counted: UR 459, OBC 870, EWS 292, SC 351, ST 159;
        # general rules 1-19 on pp.34-36), issued in supersession of No. 314/2026 dated 01.12.2026
        'slug': 'aiims-norcet-11-seat-allocation-result',
        'exam_name': 'AIIMS NORCET-11 Seat Allocation Result: Nursing Officer Institute Allotment',
        'organization': 'aiims',
        'category': 'medical',
        'exam_year': 2026,
        'result_date': datetime.date(2026, 12, 2),
        'total_posts': None,
        'result_pdf_link': 'https://www.aiimsexams.ac.in/landingpage/result',
        'meta_description': (
            'AIIMS NORCET-11 seat allocation: 2,131 Nursing Officer candidates allotted to AIIMS and other '
            'hospitals. Acceptance window, documents, rules.'
        ),
        'description': (
            'AIIMS New Delhi has announced the provisional seat (institute) allocation for the Nursing Officer '
            'Recruitment Common Eligibility Test, NORCET-11, in Result Notification No. 317/2026 dated 2 December '
            '2026. It replaces notification No. 314/2026 of 1 December 2026, in view of a corrigendum on the '
            'reservation of vacancies. The allocation is based on each candidate\'s NORCET-11 Stage-II rank and the '
            'choices they filled online from 30 October to 6 November 2026, after the qualified list of 9 October '
            '2026 (notice No. 287/2026).\n\n'
            'The list: a 36-page PDF, in order of overall rank, giving roll number, category, gender, PwBD status, '
            'rank, the allotted institute or hospital, and remarks such as "On Merit" or "On PWBD seat". By our count '
            'it allocates 2,131 candidates: UR 459, OBC 870, EWS 292, SC 351 and ST 159. Allotted institutes include '
            'AIIMS Madurai, Rewari, Avantipora, Kalyani, Raipur, Bathinda, Bilaspur, Raebareli and Nagpur, JIPMER '
            'Puducherry, CAPFIMS Maidangarhi, Dr RML Hospital, SJH Hospital, ESIC New Delhi and AIIMS '
            'Vijaypur, Jammu.\n\n'
            'Acceptance window: every allotted candidate had to log in through My Page on the NORCET portal, accept '
            'the allotment and upload coloured scans of the required documents as an e-dossier between 3 December '
            'and 12 December 2026 (5 pm). AIIMS says a candidate who did not accept within that time is treated as '
            'having refused, and the candidature is cancelled. There will be no further round of allocation and no '
            'waiting list.\n\n'
            'Documents for the e-dossier: proof of date of birth or class 10 certificate; the essential '
            'qualification with proof of the result date; registration as a Grade "A" nurse or midwife with a State '
            'or Indian Nursing Council; for GNM diploma holders, an experience certificate showing the number of beds '
            'and the duration; an NOC if working in a Central or State government body, public sector bank or PSU; '
            'a PwBD certificate where claimed; a government photo ID; Standard Declaration (Form A); and an address '
            'proof.\n\n'
            'What happens next: each institute verifies documents, online or offline as it chooses, and then '
            'issues appointment letters. Institutes may start verification straight away and will give reporting '
            'dates directly to candidates. A candidate who does not report within the time an institute sets loses '
            'the seat. Category certificates must be valid in the format of the NORCET-11 advertisement, or the '
            'candidature is cancelled. Being on the list is not a right to employment, and AIIMS sends further '
            'messages only by email and SMS to the registered contacts.'
        ),
        'summary_hi': (
            'परीक्षा: AIIMS नर्सिंग ऑफिसर भर्ती कॉमन एलिजिबिलिटी टेस्ट NORCET-11\n'
            'परिणाम: संस्थान आवंटन (सीट अलॉटमेंट), अधिसूचना 317/2026, दिनांक 2 दिसंबर 2026\n'
            'आवंटित उम्मीदवार: हमारी गिनती में 2,131 (UR 459, OBC 870, EWS 292, SC 351, ST 159)\n'
            'आधार: स्टेज-II रैंक और 30 अक्टूबर से 6 नवंबर 2026 तक भरी गई पसंद\n'
            'स्वीकृति: 3 से 12 दिसंबर 2026 (शाम 5 बजे) तक My Page पर स्वीकार करना और दस्तावेज अपलोड करना था\n'
            'ध्यान दें: आगे कोई और आवंटन राउंड या प्रतीक्षा सूची नहीं होगी\n'
            'आगे: आवंटित संस्थान दस्तावेज सत्यापन करके नियुक्ति पत्र देंगे; रिपोर्टिंग की तारीख संस्थान बताएगा'
        ),
    },
    {
        # Source: kvsangathan.nic.in recruitment page and navodaya.gov.in notices - select panels under Recruitment
        # Notification No. 01/2025: PGT (Physics, Chemistry, Biology) KVS & NVS, notice F.No. 11053/16/2026/KVS(HQ)/RPS
        # dated 11.12.2026 (29 pages); Principal KVS & NVS, F.No. 11053/04/2026/KVS(HQ)/RPS/2128 dated 11.12.2026
        # (8 pages); Vice Principal KVS (uploaded 11.12.2026); Assistant Commissioner KVS & NVS (07.12.2026); PGT
        # (Biotechnology) KVS (05.12.2026); Finance Officer KVS (04.12.2026); NVS PGT (regional languages) 05.12.2026;
        # NVS Tier-II result notices 28.08, 05.09 and 14.09.2026. Each panel is split by organisation and category.
        # Added 19.12.2026: TGT (Library)/Librarian KVS & NVS and TGT (Sanskrit) KVS panel, File No.
        # 11053/17/2026/KVS(HQ)/RPS dated 18.12.2026 (22 pages); KVS notification F.No. 11-E-II038/1/2026-Estt-II
        # dated 18.12.2026 on preferences via on-boarding.kvs.gov.in
        # Added 20.12.2026: KVS File No. 11053/14/2026/KVS(HQ)/RPS dated 19.12.2026 for TGT (Special Educator) KVS & NVS
        # (23 pages) and PRT (Special Educator) KVS (12 pages); NVS F.No. 2-5/2023-NVS (Estt.I)/Teaching dated 19.12.2026
        # for TGT (Social Studies) /10931 (12 pages), TGT (Art Education/Art) /10930 (8 pages) and PGT (Computer
        # Science) /10933 (8 pages), all KVS & NVS
        # Added 22.12.2026: KVS File No. 11053/12/2026/KVS(HQ)/RPS dated 21.12.2026 for Primary Teacher, KVS (63 pages);
        # 11053/15/2026/KVS(HQ)/RPS dated 21.12.2026 for Primary Teacher (Music), KVS (6 pages); 11054/06/2026/KVS(HQ)/RPS
        # dated 21.12.2026 for Assistant Section Officer, KVS (4 pages, posted 22.12.2026). All signed by Additional
        # Commissioner (Administration).
        # Added 23.12.2026: KVS File No. 11054/02/2026/KVS(HQ)/RPS dated 21.12.2026, Stenographer Grade-II, KVS (54
        # names: UR 19, EWS 3, OBC 20, SC 9, ST 3; posted 22.12.2026); NVS F.No. 2-5/2023-NVS (Estt.I)/Teaching (TGT PHE &
        # PE)/10946 dated 21.12.2026: TGT (Physical and Health Education) KVS (167: UR 69, EWS 16, OBC 45, SC 25, ST 12),
        # TGT (PE-Male) NVS (123: UR 52, EWS 12, OBC 32, SC 18, ST 9), TGT (PE-Female) NVS (128: UR 54, EWS 12, OBC 34,
        # SC 19, ST 9), 11 pages; counts from the last serial number in each list.
        'slug': 'kvs-nvs-recruitment-01-2025-select-panels',
        'exam_name': 'KVS and NVS Recruitment 01/2025 Final Result: Select Panels for Principal, PGT, TGT and PRT Posts',
        'organization': 'kvs',
        'category': 'teaching',
        'exam_year': 2025,
        'result_date': datetime.date(2026, 12, 21),
        'total_posts': None,
        'result_pdf_link': 'https://kvsangathan.nic.in/en/recruitment/',
        'meta_description': (
            'KVS NVS 01/2025 select panels: TGT Physical Education, Stenographer, Primary Teacher, PRT Music, ASO '
            '(21 Dec) and more.'
        ),
        'description': (
            'Kendriya Vidyalaya Sangathan (KVS) and Navodaya Vidyalaya Samiti (NVS) are publishing the final select '
            'panels of their joint direct recruitment under Recruitment Notification No. 01/2025, post by post. '
            'Each panel is a PDF on the KVS recruitment page (kvsangathan.nic.in), and NVS posts the same notices '
            'on navodaya.gov.in. The panels list Tier-2 roll number and name, grouped first by organisation (KVS or '
            'NVS) and then by category (UR, OBC, EWS, SC, ST), with a column for horizontal reservation where it '
            'applies.\n\n'
            'Panels published in December 2026:\n'
            'Trained Graduate Teacher (Physical and Health Education), KVS, and TGT (Physical Education, Male and '
            'Female), NVS: NVS notice dated 21 December 2026, an 11-page panel. It lists 167 names for KVS TGT (PHE) '
            '(UR 69, EWS 16, OBC 45, SC 25, ST 12), 123 for NVS TGT (PE-Male) and 128 for NVS TGT (PE-Female).\n'
            'Stenographer Grade-II, KVS: KVS notice File No. 11054/02/2026/KVS(HQ)/RPS dated 21 December 2026, posted '
            'on 22 December. The panel has 54 names: UR 19, EWS 3, OBC 20, SC 9 and ST 3.\n'
            'Primary Teacher, KVS: KVS notice File No. 11053/12/2026/KVS(HQ)/RPS dated 21 December 2026, a 63-page '
            'panel.\n'
            'Primary Teacher (Music), KVS: KVS notice File No. 11053/15/2026/KVS(HQ)/RPS dated 21 December 2026, a '
            '6-page panel.\n'
            'Assistant Section Officer, KVS: KVS notice File No. 11054/06/2026/KVS(HQ)/RPS dated 21 December 2026, a '
            '4-page panel, posted on 22 December 2026.\n'
            'Post Graduate Teacher (Computer Science), KVS and NVS: NVS notice dated 19 December 2026, an 8-page '
            'panel.\n'
            'Trained Graduate Teacher (Social Studies), KVS and NVS: NVS notice dated 19 December 2026, a 12-page '
            'panel.\n'
            'Trained Graduate Teacher (Art Education / Art), KVS and NVS: NVS notice dated 19 December 2026, an '
            '8-page panel.\n'
            'Trained Graduate Teacher (Special Educator), KVS and NVS: KVS notice File No. 11053/14/2026/KVS(HQ)/RPS '
            'dated 19 December 2026, a 23-page panel.\n'
            'Primary Teacher (Special Educator), KVS only: KVS notice of the same file number and date, a 12-page '
            'panel.\n'
            'Trained Graduate Teacher (Library) / Librarian, KVS and NVS, and TGT (Sanskrit), KVS: notice File No. '
            '11053/17/2026/KVS(HQ)/RPS dated 18 December 2026, a 22-page panel.\n'
            'Post Graduate Teacher (Physics, Chemistry, Biology), KVS and NVS: notice dated 11 December 2026, a '
            '29-page panel.\n'
            'Principal, KVS and NVS: notice dated 11 December 2026, an 8-page panel.\n'
            'Vice Principal, KVS: posted on 11 December 2026.\n'
            'Assistant Commissioner, KVS and NVS: posted on 7 December 2026.\n'
            'PGT (Biotechnology), KVS: posted on 5 December 2026.\n'
            'PGT in regional languages (such as Assamese, Bangla and Garo), NVS: posted on 5 December 2026.\n'
            'Finance Officer, KVS: posted on 4 December 2026.\n\n'
            'What the notices say: selected candidates should check their email and the KVS, NVS and CBSE websites '
            'regularly for further updates. The selection is provisional and subject to the final outcome of any '
            'court cases on the subject pending before any court in India. KVS notices are signed by the '
            'Additional Commissioner (Administration), KVS headquarters, New Delhi, and NVS notices by the Assistant '
            'Commissioner (Establishment-I), NVS headquarters, Noida; the NVS notices ask candidates to keep '
            'checking their email and the NVS website.\n\n'
            'Choosing your school (KVS): a KVS notification of 18 December 2026 says that, as results are '
            'declared, candidates selected for KVS who had already given their preferred KVS Regions must now give '
            'their preferences for a Kendriya Vidyalaya or Regional Office inside those Regions. This is done only '
            'on the KVS On-Boarding Portal, on-boarding.kvs.gov.in; the last date is shown after you register '
            'there. Preferences sent by e-mail, post or by hand are not accepted, no extension is given, and anyone '
            'who misses the date may be placed wherever KVS decides. Preferences cannot be changed later, and they '
            'do not guarantee a particular school: postings depend on clear vacancies.\n\n'
            'Earlier stages: NVS published Tier-II exam results under the same notification on 28 August 2026, on 5 '
            'September 2026 (PGT Hindi, TGT Hindi and Principal) and on 14 September 2026 (Junior Secretariat '
            'Assistant).\n\n'
            'How to check: open the KVS recruitment page, find the panel for your post and search the PDF for your '
            'Tier-2 roll number. Make sure you look under the right organisation (KVS or NVS), because the two '
            'lists are separate.'
        ),
        'summary_hi': (
            'भर्ती: केंद्रीय विद्यालय संगठन (KVS) और नवोदय विद्यालय समिति (NVS), भर्ती अधिसूचना 01/2025\n'
            'परिणाम: पद-वार अंतिम चयन पैनल दिसंबर 2026 में जारी हो रहे हैं\n'
            'नए पैनल (21 दिसंबर 2026): TGT (शारीरिक एवं स्वास्थ्य शिक्षा) KVS - 167 नाम; NVS TGT (शारीरिक शिक्षा पुरुष 123, महिला 128); आशुलिपिक ग्रेड-II KVS - 54 नाम; प्राथमिक शिक्षक, PRT (संगीत), ASO - KVS\n'
            'पैनल (19 दिसंबर 2026): PGT (कंप्यूटर विज्ञान), TGT (सामाजिक अध्ययन), TGT (कला शिक्षा/कला), TGT (विशेष शिक्षक) - KVS और NVS; प्राथमिक शिक्षक (विशेष शिक्षक) - केवल KVS\n'
            'पैनल (18 दिसंबर 2026): TGT (पुस्तकालय)/पुस्तकालयाध्यक्ष (KVS और NVS) तथा TGT (संस्कृत) (KVS)\n'
            'स्कूल की पसंद: KVS में चयनित उम्मीदवार on-boarding.kvs.gov.in पर विद्यालय/क्षेत्रीय कार्यालय की पसंद भरें; अंतिम तिथि पंजीकरण के बाद पोर्टल पर\n'
            'जारी पैनल: प्राचार्य और PGT (भौतिकी, रसायन, जीव विज्ञान) 11 दिसंबर; उप प्राचार्य 11 दिसंबर; सहायक आयुक्त 7 दिसंबर\n'
            'अन्य: PGT (बायोटेक्नोलॉजी) 5 दिसंबर, NVS PGT (क्षेत्रीय भाषाएँ) 5 दिसंबर, वित्त अधिकारी 4 दिसंबर\n'
            'सूची में: टियर-2 रोल नंबर और नाम, KVS और NVS अलग-अलग, श्रेणी-वार\n'
            'शर्त: चयन अनंतिम है और अदालत में लंबित मामलों के अंतिम निर्णय के अधीन है\n'
            'आगे: चयनित उम्मीदवार अपना ई-मेल और KVS, NVS, CBSE वेबसाइट देखते रहें'
        ),
    },
    {
        # Source: UPPRPB notice No. PRPB-B (Aarakshi PAC evam anya sanvarg) 07/2025 dated 16.11.2026, "Uttar Pradesh
        # Police mein Aarakshi Nagrik Police evam samakaksh padon par seedhi bharti-2025 ... prasamanyikrit ank
        # prakashan", on uppbpb.gov.in; score link upcons2025.com from the same home page
        'slug': 'up-police-constable-2025-normalised-score',
        'exam_name': 'UP Police Constable 2025 Normalised Score Card (32,679 Posts)',
        'organization': 'upprb',
        'category': 'police',
        'exam_year': 2025,
        'result_date': datetime.date(2026, 11, 16),
        'total_posts': 32679,
        'result_pdf_link': 'https://uppbpb.gov.in/',
        'meta_description': (
            'UP Police Constable 2025 normalised marks: link open 16 November to 15 December 2026. How to get your '
            'score by email, and what the notice says.'
        ),
        'description': (
            'The Uttar Pradesh Police Recruitment and Promotion Board (UPPRPB, Lucknow) has opened a link for '
            'candidates to get their normalised marks (prasamanyikrit ank) in the direct recruitment of Constable '
            '(Civil Police) and equivalent posts 2025. The recruitment filled 32,679 posts under the advertisement '
            'of 31 December 2025, and the Board declared the final selection result on its website on 14 October '
            '2026.\n\n'
            'Last date: the link is open from 16 November 2026 to 15 December 2026 only. The Board says the '
            'facility ends on its own after that. In special circumstances, if a candidate applies, the Board may '
            'send the normalised marks by email.\n\n'
            'How to get your score: open the link "normalised marks for Constable 2025" on the home page of '
            'uppbpb.gov.in (it leads to upcons2025.com). Log in with your registration number and date of birth. '
            'After logging in, click the tab "Click here for normalised Score". The score is then sent to the '
            'email address you registered with, not shown on screen, so make sure that email account is active.\n\n'
            'Problems: if you have a technical difficulty seeing your score, use the helpdesk number given on the '
            'portal.\n\n'
            'What the Board says about the marks: although care was taken in preparing and uploading them, the '
            'Board is not responsible for any technical error, and no candidate gets any benefit or right from a '
            'wrong entry. Requests under the Right to Information Act, 2005 about the information in this notice '
            'will not be accepted or considered separately.\n\n'
            'The notice, dated 16 November 2026, is signed by the Additional Secretary (Recruitment) of the Board. '
            'This is the 2025 recruitment. The Board\'s new UP Police Constable 2026 recruitment (2,954 posts) and SI '
            '2026 recruitment (1,668 posts) are separate and are open for applications now.'
        ),
        'summary_hi': (
            'भर्ती: उत्तर प्रदेश पुलिस आरक्षी नागरिक पुलिस एवं समकक्ष पद सीधी भर्ती-2025, कुल 32,679 पद\n'
            'अंतिम परिणाम: 14 अक्टूबर 2026 को घोषित\n'
            'प्रसामान्यीकृत अंक: लिंक 16 नवंबर से 15 दिसंबर 2026 तक खुला\n'
            'तरीका: uppbpb.gov.in पर लिंक, पंजीकरण संख्या और जन्मतिथि से लॉगिन\n'
            'अंक कहाँ मिलेंगे: "Click here for normalised Score" पर क्लिक करने पर पंजीकृत ई-मेल पर\n'
            'समस्या: पोर्टल पर दिए हेल्पडेस्क नंबर पर संपर्क करें\n'
            'ध्यान दें: 15 दिसंबर के बाद लिंक अपने आप बंद हो जाएगा'
        ),
    },
    {
        # Source: upessc.up.gov.in/Home/news - "antim chayan parinam" (Principal Exam 2026, Advt No. 02/2026 selection
        # list, 4 pages, 110 names, panel under Rule 30(10) of the UPESSC Rules 2023; PDF created 20.11.2026) and
        # "cutoff" (Male 243.00, Female 243.00); detailed advertisement 02/2026 (dates p.2, 111 posts para 2.1)
        'slug': 'upessc-principal-advt-02-2026-final-result',
        'exam_name': 'UPESSC Principal (Degree College) Exam 2026 Final Result, Advt 02/2026',
        'organization': 'upessc',
        'category': 'teaching',
        'exam_year': 2026,
        'result_date': datetime.date(2026, 11, 20),
        'total_posts': 111,
        'result_pdf_link': 'https://upessc.up.gov.in/Home/news',
        'meta_description': (
            'UPESSC Principal exam 2026 (Advt 02/2026) final selection list: 110 candidates selected for aided degree '
            'colleges, cut-off 243 marks.'
        ),
        'description': (
            'The Uttar Pradesh Education Service Selection Commission (UPESSC, Prayagraj) has published the final '
            'selection list for its Principal (Pracharya) Selection Exam 2026 under Advertisement No. 02/2026. The '
            'recruitment was for 111 posts of principal in non-government aided co-education and women\'s degree '
            'colleges (mahavidyalayas) of Uttar Pradesh, covering both postgraduate and undergraduate colleges.\n\n'
            'The result: the selection list (chayan suchi) names 110 candidates, with registration number, roll '
            'number and name for each. The Commission says the panel is drawn up under Rule 30(10) of the Uttar '
            'Pradesh Education Service Selection Commission Rules, 2023. One candidate, serial number 102, is marked '
            '"Provisional". The list is on the UPESSC news page under "antim chayan parinam" (final selection '
            'result). The PDF was created on 20 November 2026.\n\n'
            'Cut-off: the Commission\'s cut-off sheet gives 243.00 marks for men and 243.00 for women.\n\n'
            'Recruitment timeline (from the advertisement): published 21 July 2026; online registration (OTR) and '
            'applications from 21 July; last date for paying the fee 20 August 2026 and for correcting the form 23 '
            'August; written exam 24 September 2026. The advertisement also set out an Academic Performance '
            'Indicator (API) format and an interview, at which candidates give their order of preference for '
            'colleges.\n\n'
            'Selected candidates should watch the UPESSC website for further notices about their college '
            'allotment.\n\n'
            'Other UPESSC principal recruitments: this result is only for degree college principals. The separate '
            'Principal recruitment for aided intermediate colleges (Advt 08/2026, 1,475 posts) and the Headmaster '
            'recruitment for aided high schools (Advt 09/2026, 1,172 posts) closed for applications on 22 November '
            '2026, with the exam fixed for 7 January 2027.'
        ),
        'summary_hi': (
            'भर्ती: उ0प्र0 शिक्षा सेवा चयन आयोग, प्राचार्य (Principal) चयन परीक्षा 2026, विज्ञापन 02/2026\n'
            'पद: अशासकीय अनुदानित सह-शिक्षा और महिला महाविद्यालयों में प्राचार्य के 111 पद\n'
            'परिणाम: अंतिम चयन सूची में 110 उम्मीदवार (एक का चयन अनंतिम)\n'
            'कट-ऑफ: पुरुष 243.00, महिला 243.00\n'
            'परीक्षा: लिखित परीक्षा 24 सितंबर 2026; इसके बाद API और साक्षात्कार\n'
            'सूची कहाँ: UPESSC वेबसाइट के न्यूज़ पेज पर "अंतिम चयन परिणाम"\n'
            'अन्य: इंटर कॉलेज प्रधानाचार्य (08/2026) और हाई स्कूल प्रधानाध्यापक (09/2026) की परीक्षा 7 जनवरी 2027'
        ),
    },
    {
        # Source: rpsc.rajasthan.gov.in home page - "Result Preamble and Cutoff Marks (Main List)" and "(Reserve
        # List) for Assistant Agriculture Engineer - 2025" dated 02.12.2026 (TOTAL CANDIDATES 281 and 132, cut-off
        # tables, signed by the RPSC Secretary); "Main Merit List for Assistant Agriculture Engineer - 2025" dated
        # 10.12.2026 (merit no., roll no., category, name, written marks); final answer key and marks, 10.12.2026
        # (Final Answer Key PDF /Static/AnswerKeys/5E5D728E-...: Agriculture Engineering, exam 19-04-2026, Q 1-150,
        # Q13 and Q66 marked * deleted)
        'slug': 'rpsc-assistant-agriculture-engineer-2025-result',
        'exam_name': 'RPSC Assistant Agriculture Engineer 2025 Result: Merit List with Marks and Cut-off',
        'organization': 'rpsc',
        'category': 'state-psc',
        'exam_year': 2025,
        'result_date': datetime.date(2026, 12, 10),
        'total_posts': None,
        'result_pdf_link': 'https://rpsc.rajasthan.gov.in/',
        'meta_description': (
            'RPSC Assistant Agriculture Engineer 2025: 281 in the main list, 132 in the reserve list, category '
            'cut-offs and the merit list with marks.'
        ),
        'description': (
            'The Rajasthan Public Service Commission (RPSC, Ajmer) has declared the final result of the Assistant '
            'Agriculture Engineer (Agriculture Department) Competitive Exam 2025. The result preamble and cut-off '
            'marks were published on 2 December 2026, and on 10 December 2026 the Commission added the main merit '
            'list with each candidate\'s written marks, the final answer key and a link to check marks. All of them '
            'are on the RPSC home page, rpsc.rajasthan.gov.in.\n\n'
            'How the result was made: candidates in the provisional list for eligibility checking issued on 7 July '
            '2026 had their eligibility and documents verified by the Agriculture Department. After that, the '
            'Commission declared 281 candidates successful in the main list against the advertised posts, each '
            'with a merit number. Roll numbers marked (P) are provisional. A separate reserve list has 132 '
            'candidates, with R merit numbers; the Commission may recommend them for appointment if the department '
            'asks for them within its set time.\n\n'
            'Top of the merit list (written marks): merit 1 roll number 1792340 with 132.77, merit 2 roll 1790785 '
            'and merit 3 roll 1789946 with 132.43 each, merit 4 roll 1791346 with 131.08.\n\n'
            'Main list cut-off marks: General (UR) 113.51, UR women 100.34; OBC 99.32, OBC women 68.92; EWS 90.54, '
            'EWS women 34.12; SC 66.55, SC women 30.41; ST 34.46; MBC 2.03. For persons with disabilities: blind '
            'and low vision 62.84, locomotor disability and cerebral palsy 18.58. No ex-servicemen or widow (WD) '
            'cut-off was set (N.A.).\n\n'
            'Reserve list cut-off marks: General (UR) 105.74, UR women 91.89; OBC 91.89, OBC women 49.66; EWS 61.49, '
            'EWS women 25.68; SC 48.65, SC women 4.05; ST 10.81, ST women 0.34; locomotor disability and cerebral '
            'palsy 8.78.\n\n'
            'Each cut-off in the RPSC table also shows the date of birth of the last candidate selected at that '
            'mark.\n\n'
            'Final answer key: published on 10 December 2026 for the Agriculture Engineering paper held on 19 April '
            '2026. It gives the correct option for all 150 questions, numbered as in the question paper uploaded on '
            'the RPSC website. Two questions, numbers 13 and 66, were deleted. Use the key to check your own answers '
            'against the marks shown for you.\n\n'
            'Your own marks: use the "Marks for Assistant Agriculture Engineer - 2025" link on the RPSC home page, '
            'which opens the Commission\'s marks search. Selected candidates will hear about appointment from the '
            'Agriculture Department of Rajasthan.'
        ),
        'summary_hi': (
            'परीक्षा: RPSC सहायक कृषि अभियंता (कृषि विभाग) प्रतियोगी परीक्षा 2025\n'
            'परिणाम: 2 दिसंबर 2026 को अंतिम परिणाम और कट-ऑफ; 10 दिसंबर को अंकों सहित मेरिट सूची\n'
            'मुख्य सूची: 281 उम्मीदवार; आरक्षित सूची: 132 उम्मीदवार\n'
            'टॉप अंक: मेरिट 1 को 132.77, मेरिट 2 और 3 को 132.43\n'
            'मुख्य सूची कट-ऑफ: सामान्य 113.51, सामान्य महिला 100.34, OBC 99.32, EWS 90.54, SC 66.55, ST 34.46\n'
            'आरक्षित सूची कट-ऑफ: सामान्य 105.74, OBC 91.89, EWS 61.49, SC 48.65\n'
            'प्रक्रिया: 7 जुलाई 2026 की सूची के उम्मीदवारों का दस्तावेज सत्यापन कृषि विभाग ने किया\n'
            'अंतिम उत्तर कुंजी: 10 दिसंबर 2026 (परीक्षा 19 अप्रैल 2026, 150 प्रश्न, प्रश्न 13 और 66 हटाए गए)\n'
            'अपने अंक: RPSC होम पेज पर "Marks for Assistant Agriculture Engineer - 2025" लिंक'
        ),
    },
    {
        # Source: indianbank.bank.in/en/career, "Recruitment of Specialist Officers 2026" - List of Provisionally
        # Selected Candidates (2 pages, Chennai, 29.10.2026, Deputy General Manager HRM; 129 registration numbers
        # counted across 31 post codes); score notice for the online exam of 31.05.2026; detailed advertisement
        # dated 08.04.2026 (registration 08.04-28.04.2026, pay scales, selection procedure p.32)
        'slug': 'indian-bank-specialist-officer-2026-final-result',
        'exam_name': 'Indian Bank Specialist Officer (SO) 2026 Final Result: Provisionally Selected List',
        'organization': 'indian-bank',
        'category': 'bank',
        'exam_year': 2026,
        'result_date': datetime.date(2026, 10, 29),
        'total_posts': None,
        'result_pdf_link': 'https://indianbank.bank.in/en/career',
        'meta_description': (
            'Indian Bank SO 2026 final result: 129 candidates provisionally selected across 31 specialist posts. '
            'Post-wise selections, pay scales and next steps.'
        ),
        'description': (
            'Indian Bank (head office Chennai) has published the list of provisionally selected candidates for its '
            'Recruitment of Specialist Officers 2026, advertised on 8 April 2026 with online registration from 8 to '
            '28 April 2026. The list is dated 29 October 2026 and signed by the Deputy General Manager (HRM). It '
            'gives registration numbers, not names, post by post. By our count 129 candidates were selected across '
            'the 31 post codes. The online examination was held on 31 May 2026, followed by interviews.\n\n'
            'Selections by post (number of registration numbers in the list): Manager-DC Operations 4; '
            'Manager-DBA 5; Manager-Network Operations 3; Manager-Application Developer 3; Manager-API Developer 3; '
            'Manager-Data Analyst 3; Manager-Chartered Accountant 10; Senior Manager-Credit 5; Manager-Credit 18; '
            'Senior Manager-Finance 1; Senior Manager-Financial Analyst 5; Manager-Financial Analyst 18; Senior '
            'Manager-Model Validator 1; Senior Manager-IT Risk Management 1; Senior Manager-Data Analyst 1; Senior '
            'Manager-Risk Management 6; Senior Manager-Forex Dealer 3; Senior Manager-Domestic Dealer (Equity/MFs) '
            '1; Senior Manager-Domestic Dealer (SLR) 1; Manager-Wealth Management 5; Manager-HR 10; '
            'Manager-Marketing 9; Assistant Manager-Security 9; Assistant Manager-Civil Engineer 4.\n\n'
            'No one was selected (NIL) for Manager-Information Security Operations, Manager-Finance, Senior '
            'Manager-Climate Risk, Senior Manager-Forex Dealer (Cross-Currency), Senior Manager-Domestic Dealer '
            '(Rupee Derivatives), Senior Manager-Domestic Dealer (NSLR) and Assistant Manager-Architect.\n\n'
            'What to do if selected: the bank asks provisionally selected candidates to check their registered '
            'email ID for further details. It says the notice is the only intimation to everyone who took part, '
            'and no separate letter goes to candidates who were not selected. Indian Bank may correct inadvertent '
            'errors found later.\n\n'
            'How the selection worked (advertisement, page 32): an online test of 120 questions for 180 marks in '
            'two hours (English 20 marks, Professional Knowledge 120 marks, Reasoning 20, Quantitative Aptitude '
            '20), with a quarter mark cut for each wrong answer. Candidates were called for a 100-mark interview at '
            'about 3 times the vacancies for unreserved and 5 times for reserved categories. The minimum to qualify '
            'in the test and the interview is 40% for UR and EWS and 35% for SC, ST, OBC and PwBD, and the final '
            'merit uses the test and interview in the ratio 80:20.\n\n'
            'Pay scales (advertisement): Scale I (Assistant Manager posts) Rs 48,480 to 85,920; Scale II (Manager '
            'posts) Rs 64,820 to 93,960; Scale III (Senior Manager posts) Rs 85,920 to 1,05,280.\n\n'
            'Candidates who were not shortlisted for interview can see their online exam score through the link '
            'Indian Bank has posted with the same recruitment on its career page.'
        ),
        'summary_hi': (
            'भर्ती: इंडियन बैंक स्पेशलिस्ट ऑफिसर (SO) 2026, विज्ञापन 8 अप्रैल 2026\n'
            'परिणाम: अस्थायी रूप से चयनित उम्मीदवारों की सूची, दिनांक 29 अक्टूबर 2026\n'
            'चयनित: हमारी गिनती में 31 पोस्ट कोड में कुल 129 रजिस्ट्रेशन नंबर\n'
            'सबसे अधिक: मैनेजर-क्रेडिट 18, मैनेजर-फाइनेंशियल एनालिस्ट 18, मैनेजर-CA 10, मैनेजर-HR 10\n'
            'NIL: 7 पदों पर कोई चयन नहीं (जैसे मैनेजर-फाइनेंस, असिस्टेंट मैनेजर-आर्किटेक्ट)\n'
            'चयन प्रक्रिया: ऑनलाइन परीक्षा (31 मई 2026, 180 अंक) + 100 अंक का इंटरव्यू, अनुपात 80:20\n'
            'आगे: चयनित उम्मीदवार अपना रजिस्टर्ड ईमेल देखें; अलग से पत्र नहीं भेजा जाएगा\n'
            'वेतनमान: स्केल I ₹48,480 से, स्केल II ₹64,820 से, स्केल III ₹85,920 से शुरू'
        ),
    },
    {
        # Source: sbi.bank.in/web/careers/recruitment-results - "Candidates provisionally selected in second wait
        # list" (Junior_Associates-WL-2-2025, dated 25.11.2026, 335 roll numbers) and first wait list (WL-1-2025,
        # dated 18.06.2026, 2,106 roll numbers), Advt CRPD/CR/2025-26/06; detailed advertisement JA 2025
        # (vacancy table total, pay clause 6, emoluments clause 7, local language test)
        'slug': 'sbi-clerk-2025-second-wait-list',
        'exam_name': 'SBI Clerk (Junior Associates) 2025 Second Wait List',
        'organization': 'sbi',
        'category': 'bank',
        'exam_year': 2025,
        'result_date': datetime.date(2026, 11, 25),
        'total_posts': None,
        'result_pdf_link': 'https://sbi.bank.in/web/careers/recruitment-results',
        'meta_description': (
            'SBI Clerk (Junior Associates) 2025 second wait list: 335 roll numbers selected against non-joining and '
            'resignation, dated 25 November 2026.'
        ),
        'description': (
            'State Bank of India has released a second wait list for its Junior Associates (Customer Support and '
            'Sales) recruitment, Advertisement No. CRPD/CR/2025-26/06, whose main examination was held on 21 '
            'November 2025. The list, dated 25 November 2026 and signed by the General Manager of the Central '
            'Recruitment and Promotion Department in Mumbai, gives the roll numbers of candidates now selected '
            'provisionally from the waiting list to fill places left by candidates who did not join or who resigned. '
            'By our count it has 335 roll numbers. It is on the SBI careers site under Recruitment Results, as '
            '"Candidates provisionally selected in second wait list".\n\n'
            'This is the second such list for this recruitment. The first wait list, dated 18 June 2026, had 2,106 '
            'roll numbers by our count. The main exam result itself was published earlier in 2026.\n\n'
            'SBI says the selection is provisional and depends on three things: qualifying the proficiency test in '
            'the local language of the state, meeting the eligibility criteria and conditions of the advertisement '
            'dated 6 August 2025, and the information you gave at registration being correct. Selected candidates '
            'should wait for further instructions from the SBI Local Head Office of their state.\n\n'
            'About the language test: under the advertisement, a candidate who has studied the opted local language '
            'in class 10 or 12 and produces that mark sheet or certificate does not take the test. Everyone else '
            'takes it after provisional selection but before joining, and a candidate who fails it is not offered '
            'appointment.\n\n'
            'About the job: the advertisement listed 5,180 regular vacancies across states, plus backlog vacancies. '
            'The starting basic pay is Rs 26,730 (Rs 24,050 plus two advance increments for graduates) in the scale '
            '24050-1340/3-28070-1650/3-33020-2000/4-41020-2340/7-57400-4400/1-61800-2680/1-64480, and total starting '
            'emoluments in a metro such as Mumbai are about Rs 46,000 a month including DA and allowances. New '
            'Junior Associates are on probation for at least six months and must complete the e-lessons the bank '
            'prescribes to be confirmed.\n\n'
            'Note: this list is for the 2025 recruitment. The SBI Junior Associates 2026 recruitment is a separate '
            'process with its own mains exam and call letters.'
        ),
        'summary_hi': (
            'भर्ती: SBI जूनियर एसोसिएट (क्लर्क) 2025, विज्ञापन CRPD/CR/2025-26/06\n'
            'सूची: दूसरी प्रतीक्षा सूची, दिनांक 25 नवंबर 2026; हमारी गिनती में 335 रोल नंबर\n'
            'कारण: जॉइन न करने और इस्तीफे से खाली हुई जगहों के लिए\n'
            'पहली प्रतीक्षा सूची: 18 जून 2026, 2,106 रोल नंबर\n'
            'शर्तें: स्थानीय भाषा परीक्षा पास करना, विज्ञापन की पात्रता और पंजीकरण की जानकारी सही होना\n'
            'भाषा परीक्षा: 10वीं या 12वीं में वह भाषा पढ़ी हो तो छूट\n'
            'आगे: अपने राज्य के SBI लोकल हेड ऑफिस के निर्देशों की प्रतीक्षा करें\n'
            'वेतन: शुरुआती मूल वेतन ₹26,730; मुंबई जैसे मेट्रो में कुल लगभग ₹46,000 प्रति माह'
        ),
    },
    {
        # Source: nationalinsurance.nic.co.in/recruitment - "Notice - Publication of Result of Phase I Examination -
        # (Administrative Officers 2026-27)" and "LIST OF ROLL NUMBERS OF PROVISIONALLY SHORTLISTED CANDIDATES FOR
        # PHASE II (MAIN) EXAMINATION" (23 pages, 5,581 roll numbers), both dated 09.12.2026; detailed
        # advertisement for 321 AOs (Scale I) 2026-27 dated 07.10.2026 (vacancy table, exam pattern, pay);
        # same page, 14.12.2026: "Click here to download Call Letter and Information Handout for Phase - II
        # (Main Examination)" (link to the IBPS login)
        'slug': 'nicl-ao-2026-27-phase-1-result',
        'exam_name': 'NICL AO (Scale I) 2026-27 Phase I Result: Shortlist for Main Exam',
        'organization': 'nicl',
        'category': 'insurance',
        'exam_year': 2026,
        'result_date': datetime.date(2026, 12, 9),
        'total_posts': 321,
        'result_pdf_link': 'https://nationalinsurance.nic.co.in/recruitment',
        'meta_description': (
            'NICL AO 2026-27: 5,581 shortlisted in Phase I; main exam call letter out 14 Dec for the 22 December '
            'exam. Posts, main exam pattern, next steps.'
        ),
        'description': (
            'National Insurance Company Limited (NICL, head office Kolkata) published the result of the Phase I '
            '(preliminary) examination for its recruitment of 321 Administrative Officers (Generalists and '
            'Specialists) in Scale I on 9 December 2026. The result is a list of roll numbers of candidates '
            'provisionally shortlisted for the Phase II (Main) examination. The preliminary exam was held online on '
            '17 November 2026 at centres across the country. By our count the list, 23 pages long, has 5,581 roll '
            'numbers. Find yours in the PDF "List of Roll Numbers of Provisionally Shortlisted Candidates for Phase '
            'II (Main) Examination" in the Recruitment section of nationalinsurance.nic.co.in.\n\n'
            'Main exam call letter (update of 14 December 2026): NICL has put up the link "Click here to download '
            'Call Letter and Information Handout for Phase - II (Main Examination)" on its Recruitment page. Log in '
            'with your registration details to download the call letter, which shows your exam date and venue, and '
            'read the information handout before the exam.\n\n'
            'Main exam date: Tuesday 22 December 2026. The cut-offs used for shortlisting will be '
            'published on the website in due course, and candidates will get their marks only after the final '
            'selection list is out.\n\n'
            'NICL asks shortlisted candidates to make sure, before the main exam, that they meet the age, '
            'qualification and caste (category) requirements, because a candidate found ineligible can have the '
            'candidature cancelled at any stage, even later. NICL may also correct errors in the list.\n\n'
            'Posts (advertisement of 7 October 2026): Generalist 200 (UR 80, OBC 55, SC 30, ST 15, EWS 20). '
            'Specialists 121: Finance (CA and CMA) 20, Legal 20, Information Technology 10 plus 1 backlog, '
            'Automobile Engineers 20, Risk Engineers 28, Company Secretaries 2 and Agriculture 20. Starting basic '
            'pay is Rs 82,485 in the scale 82485-4050(14)-139185-4390(4)-156745, with total emoluments of about Rs '
            '1,14,000 a month in metropolitan cities.\n\n'
            'Main exam pattern: an online objective test of 250 marks in 3 hours, then straight after it an online '
            'descriptive English test of 30 marks in 30 minutes (essay 10, precis 10, comprehension 10), typed on '
            'the computer. Generalists have five sections of 50 questions each: Reasoning (40 min), General '
            'Awareness (30 min), Quantitative Aptitude (40 min), English Language (40 min) and Computer Knowledge (30 '
            'min). Specialists have the same five sections with 40 questions each, plus a 50-mark test of '
            'professional knowledge in their discipline (35 min). A quarter of the marks of a question is deducted '
            'for each wrong answer; a blank question loses nothing.\n\n'
            'The descriptive test is qualifying only: it is marked only for those who clear the sectional minimums '
            'in the objective test, and its marks do not count for the interview shortlist or the final merit. '
            'Candidates are called for interview on their main exam marks, and the final merit list is made from '
            'the online test and interview marks together. NICL may also keep a waiting list of up to half the '
            'number of vacancies.'
        ),
        'summary_hi': (
            'भर्ती: नेशनल इंश्योरेंस कंपनी लिमिटेड (NICL) प्रशासनिक अधिकारी (स्केल I) 2026-27, कुल 321 पद\n'
            'परिणाम: चरण I (प्रारंभिक) परीक्षा का परिणाम 9 दिसंबर 2026 को जारी\n'
            'प्रारंभिक परीक्षा: 17 नवंबर 2026 (ऑनलाइन)\n'
            'शॉर्टलिस्ट: मुख्य परीक्षा के लिए 5,581 रोल नंबर (23 पेज की PDF, हमारी गिनती)\n'
            'मुख्य परीक्षा: 22 दिसंबर 2026\n'
            'कॉल लेटर: 14 दिसंबर 2026 को जारी; nationalinsurance.nic.co.in के Recruitment पेज से कॉल लेटर और इन्फॉर्मेशन हैंडआउट डाउनलोड करें\n'
            'पद: जनरलिस्ट 200, स्पेशलिस्ट 121 (फाइनेंस, लीगल, IT, ऑटोमोबाइल, रिस्क इंजीनियर, CS, कृषि)\n'
            'मुख्य परीक्षा: 250 अंक का वस्तुनिष्ठ टेस्ट (3 घंटे) + 30 अंक का अंग्रेजी वर्णनात्मक टेस्ट (केवल क्वालिफाइंग)\n'
            'कट-ऑफ और अंक: कट-ऑफ बाद में वेबसाइट पर; अंक अंतिम चयन सूची के बाद मिलेंगे\n'
            'वेतन: शुरुआती मूल वेतन ₹82,485; महानगर में कुल लगभग ₹1,14,000 प्रति माह'
        ),
    },
    {
        # Source: rpsc.rajasthan.gov.in home page, subject main lists for "Assistant Professor (College
        # Education Department) Competitive Exam 2025" dated 30.11.2026 (Economics, plus court-order preamble
        # 10.12.2026), 08.12.2026 (Physics, Business Admin, Botany), 09.12.2026 (Political Science, Public
        # Administration), 10.12.2026 (Law, Sociology, Maths), 11.12.2026 (EAFM, Psychology, Drawing) and
        # 14.12.2026 (Chemistry: 88, interviews 02-20.11.2026; English: 39, interviews 07-09.09.2026),
        # each with roll numbers, TOTAL CANDIDATES and a CUT OFF MARKS table, signed by the RPSC Secretary;
        # 14.12.2026 reserve lists (Chemistry 67, English 12) and 16.12.2026 Urdu main list (10, interviews
        # 29-30.10.2026, written result 12.08.2026) and reserve list (7), subject to HC Jaipur S.B. Civil Writ
        # 18018/2026 (interim order 26.11.2026), 3 Urdu results in sealed cover
        'slug': 'rpsc-assistant-professor-2025-result',
        'exam_name': 'RPSC Assistant Professor (College Education) 2025 Result: Main List and Cut-off',
        'organization': 'rpsc',
        'category': 'state-psc',
        'exam_year': 2025,
        'result_date': datetime.date(2026, 12, 16),
        'total_posts': None,
        'result_pdf_link': 'https://rpsc.rajasthan.gov.in/',
        'meta_description': (
            'RPSC Assistant Professor 2025 result: main lists for 15 subjects, now with Urdu (16 Dec 2026), '
            'reserve lists and category-wise cut-off marks.'
        ),
        'description': (
            'The Rajasthan Public Service Commission (RPSC), Ajmer, has declared the final result of the '
            'Assistant Professor (College Education Department) Competitive Exam 2025 for 15 subjects so far. For '
            'each subject, candidates who had passed the objective written exam were interviewed, and the main '
            'list now shows the roll numbers of those selected, in merit order (M-1, M-2 and so on), with the '
            'cut-off marks of the last selected candidate in each category.\n\n'
            'Subjects and number of candidates in the main list: Chemistry 88, Botany 58, English 39, Maths 38, '
            'Political Science 37, Sociology 26, Economics 21, Physics 21, EAFM 13, Drawing 13, Public '
            'Administration 9, Urdu 10, Psychology 8, Business Administration 6 and Law 5. That is 392 candidates in '
            'all. Economics came first on 30 November 2026; the others followed between 8 and 14 December, and '
            'Urdu is the latest, on 16 December 2026 (interviews held on 29 and 30 October).\n\n'
            'Cut-off marks (general category; GW is women general where it differs):\n'
            'Urdu (new, 16 Dec): UR 129.26 (GW 105.26), OBC 118.26, EWS 99.65, MBC N.A.\n'
            'Chemistry: UR 119.98, OBC 111.74, SC 104.66 (GW 103.70), MBC 95.02, ST 82.16.\n'
            'English: UR 112.86, SC 98.23, OBC 94.97, MBC 89.18; ex-serviceman UR 75.05.\n'
            'Maths: UR 134.41 (GW 133.19), SC 132.04, OBC 125.19 (GW 124.76), EWS 108.88, ST 108.43, MBC 105.14.\n'
            'Botany: UR 115.48, OBC 101.92, EWS 96.81, SC 93.68, ST 89.99, MBC N.A.\n'
            'Political Science: UR 102.38 (GW 90.93), EWS 96.75, MBC 89.21, OBC 87.52, SC 83.12, ST 81.35; '
            'ex-serviceman UR 99.19.\n'
            'Sociology: UR 119.46, EWS 115.80, OBC 108.53, SC 103.31, ST 84.00, MBC N.A.\n'
            'Economics: UR 94.86, EWS 88.83, ST 87.35, OBC 86.79, SC 82.11, MBC N.A.\n'
            'Physics: UR 110.13 (GW 109.95), OBC 100.45, MBC 91.83, EWS 86.17.\n'
            'EAFM: OBC 113.97, EWS 111.05, UR 110.54, SC 94.64, ST and MBC N.A.\n'
            'Drawing: UR 138.07, ST 129.37, OBC 102.64, SC 100.89, EWS 97.03, MBC N.A.\n'
            'Public Administration: UR 123.00, ST (women) 115.67, OBC 108.85, EWS 104.17, SC 103.37, MBC N.A.\n'
            'Psychology: UR 123.26, EWS 119.94, OBC 105.91, ST 105.63.\n'
            'Business Administration: OBC 132.23, SC 92.58, ST, MBC and EWS N.A.\n'
            'Law: UR 93.60; all other categories N.A.\n\n'
            'Reserve lists: RPSC also publishes a reserve list (merit numbers R-1, R-2 and so on) for each subject. '
            'Candidates on it may be recommended for appointment if the College Education Department asks for '
            'more names within its set time. The latest: Chemistry 67 candidates (cut-off UR 105.67, SC 98.76, '
            'EWS 94.56, OBC 86.24, ST 79.60), English 12 (UR 95.51, SC 90.12, OBC 88.85) and Urdu 7 (UR 102.74, '
            'OBC 89.25).\n\n'
            'The Chemistry, English and Urdu results are subject to the final decision in a writ petition before '
            'the Rajasthan High Court, Jaipur (S.B. Civil Writ 18018/2026, interim order of 26 November 2026). '
            'Three Urdu results are kept in a sealed cover because the matter is before a court.\n\n'
            'N.A. means no candidate in that category reached the minimum qualifying marks under the service '
            'rules. In Law, so few candidates qualified that no reserve list could be made. In EAFM, candidates '
            'who took an age or other relaxation (other than in fee) were counted in their own category, as the '
            'state circular of 26 July 2017 requires. Some '
            'results, including EAFM and Psychology, are subject to the final order in a High Court writ petition, '
            'and one EAFM result is kept in a sealed cover. A "(P)" next to a roll number means a provisional '
            'selection.\n\n'
            'To check: open rpsc.rajasthan.gov.in, find "Assistant Professor (College Education Department) - 2025" '
            'with your subject in the latest news, and search the PDF for your roll number. Appointment and '
            'posting will be done by the College Education Department, Rajasthan, not by RPSC.'
        ),
        'summary_hi': (
            'परीक्षा: सहायक आचार्य (कॉलेज शिक्षा विभाग) प्रतियोगी परीक्षा 2025, राजस्थान लोक सेवा आयोग, अजमेर\n'
            'परिणाम: लिखित परीक्षा और साक्षात्कार के बाद 14 विषयों की मुख्य सूची 30 नवंबर से 14 दिसंबर 2026 के बीच जारी\n'
            'नया (16 दिसंबर): उर्दू मुख्य सूची 10 (कट-ऑफ सामान्य 129.26, OBC 118.26, EWS 99.65), आरक्षित सूची 7\n'
            '14 दिसंबर: रसायन विज्ञान 88 (कट-ऑफ सामान्य 119.98, OBC 111.74, SC 104.66), अंग्रेज़ी 39 (सामान्य 112.86, SC 98.23, OBC 94.97); आरक्षित सूची रसायन 67, अंग्रेज़ी 12\n'
            'चयनित: रसायन विज्ञान 88, वनस्पति विज्ञान 58, अंग्रेज़ी 39, गणित 38, राजनीति विज्ञान 37, समाजशास्त्र 26, अर्थशास्त्र 21, भौतिकी 21, EAFM 13, चित्रकला 13, उर्दू 10, लोक प्रशासन 9, मनोविज्ञान 8, व्यवसाय प्रशासन 6, विधि 5 (कुल 392)\n'
            'गणित कट-ऑफ: सामान्य 134.41, SC 132.04, OBC 125.19, EWS 108.88, ST 108.43, MBC 105.14\n'
            'वनस्पति विज्ञान कट-ऑफ: सामान्य 115.48, OBC 101.92, EWS 96.81, SC 93.68, ST 89.99\n'
            'राजनीति विज्ञान कट-ऑफ: सामान्य 102.38, EWS 96.75, MBC 89.21, OBC 87.52, SC 83.12, ST 81.35\n'
            'N.A. का अर्थ: उस वर्ग में कोई अभ्यर्थी सेवा नियमों के न्यूनतम योग्यता अंक तक नहीं पहुँचा\n'
            'कैसे देखें: rpsc.rajasthan.gov.in पर अपने विषय की मुख्य सूची PDF खोलें और रोल नंबर खोजें\n'
            'नियुक्ति: नियुक्ति और पदस्थापन कॉलेज शिक्षा विभाग, राजस्थान करेगा, आयोग नहीं'
        ),
    },
    {
        # Source: nabard.org Career Notices: "Development Assistant - Provisional Select List" and "Provisional
        # Wait List" (and the same for DA (Hindi)), files dated 29.06.2026; "Development Assistant - 2026 -
        # Preliminary / Mains Examination Cut-off" and the DA (Hindi) cut-off tables, files dated 22-23.10.2026;
        # Information Handout - Development Assistant 2026 (main exam pattern); "Preliminary & Mains
        # Examination Marks" scorecard link on ibpsreg.ibps.in
        'slug': 'nabard-development-assistant-2026-result',
        'exam_name': 'NABARD Development Assistant 2026 Result: Select List and Cut-off',
        'organization': 'nabard',
        'category': 'bank',
        'exam_year': 2026,
        'result_date': datetime.date(2026, 6, 29),
        'total_posts': None,
        'result_pdf_link': 'https://www.nabard.org/',
        'meta_description': (
            'NABARD Development Assistant and DA (Hindi) 2026: provisional select and wait lists, state-wise '
            'prelims and mains cut-off, and marks.'
        ),
        'description': (
            'NABARD (National Bank for Agriculture and Rural Development) has published the final result of its '
            'Development Assistant and Development Assistant (Hindi) recruitment 2026 (Group B). The provisional '
            'select list and wait list give the roll numbers of selected candidates for each regional office. '
            'NABARD has since added state-wise cut-off tables for both phases, and candidates can now see their '
            'own preliminary and main exam marks through the scorecard link on the NABARD careers page.\n\n'
            'Exam dates: the preliminary exam was held on 21 February 2026 and the main exam on 12 April 2026. The '
            'main exam had four objective tests (Reasoning 30, Quantitative Aptitude 30, General Awareness 50, '
            'Computer Knowledge 40) and a descriptive English paper of 50 marks, 200 marks in all, in 135 '
            'minutes. A quarter of the marks of a question was cut for each wrong answer.\n\n'
            'Main exam cut-off (marks out of 200, select list) for some regional offices: Uttar Pradesh EWS '
            '144.75, SC 126.00; Rajasthan ST 140.75, EWS 136.00; Madhya Pradesh UR 152.00, SC 131.50, ST 118.75; '
            'Maharashtra (with Head Office Mumbai) UR 144.25, OBC 143.50, EWS 135.50, SC 131.50, ST 113.00; '
            'Gujarat UR 141.25, OBC 137.50, ST 133.25, EWS 132.50; Tamil Nadu OBC 158.75, UR 136.00; West '
            'Bengal UR 145.75, OBC 139.75, EWS 138.25, SC 128.50; Goa UR 154.00; Chhattisgarh UR 146.75, EWS '
            '126.00, ST 113.75; Bihar OBC 137.25. PwBD cut-offs (all offices together): category A 159.00, B '
            '81.75, C 134.00, D&E 115.75; ex-servicemen 129.75. In some offices UR or OBC posts were filled '
            'from the PwBD and ex-servicemen lists, so the table shows no general cut-off there.\n\n'
            'Main exam sectional cut-offs: Reasoning 16.25, Quantitative Aptitude 16.75, General Awareness 11.75 '
            'and Computer Knowledge 21.75 for UR and EWS; 13.75, 14.50, 8.50 and 19.75 for SC, ST, OBC, PwBD and '
            'ex-servicemen.\n\n'
            'Preliminary exam cut-off (marks out of 100): UR 89.75 in Uttar Pradesh, 89.25 in New Delhi, 88.75 in '
            'West Bengal, 88.00 in Rajasthan and 87.00 in Madhya Pradesh, Haryana and Kerala. Sectional cut-offs: '
            'English 15.75, Numerical Ability 17.50, Reasoning 16.00 for UR and EWS; 11.50, 13.00 and 11.25 for '
            'the reserved categories.\n\n'
            'Development Assistant (Hindi): vacancies were only in Andhra Pradesh, Maharashtra and Tamil Nadu, and '
            'one candidate was selected in each. Main exam select cut-off: Andhra Pradesh UR 119.00, Maharashtra '
            'OBC 114.75, Tamil Nadu UR 102.25.\n\n'
            'Where a wait-list cut-off has a star, every candidate who qualified was placed on the wait list, so '
            'it cannot be extended. NABARD says the lists are provisional and it may correct errors. Selected '
            'candidates are contacted by NABARD for the next steps before joining; check the careers page at '
            'nabard.org and your registered email.'
        ),
        'summary_hi': (
            'भर्ती: नाबार्ड डेवलपमेंट असिस्टेंट और डेवलपमेंट असिस्टेंट (हिंदी) 2026, ग्रुप B\n'
            'परीक्षा: प्रारंभिक 21 फरवरी 2026, मुख्य 12 अप्रैल 2026\n'
            'परिणाम: क्षेत्रीय कार्यालय-वार अस्थायी चयन सूची और प्रतीक्षा सूची (रोल नंबर) जारी\n'
            'कट-ऑफ: दोनों चरणों की राज्य-वार कट-ऑफ जारी; मुख्य परीक्षा 200 अंक की थी\n'
            'उदाहरण (मुख्य, चयन): मध्य प्रदेश सामान्य 152.00, महाराष्ट्र सामान्य 144.25, उत्तर प्रदेश EWS 144.75, राजस्थान ST 140.75\n'
            'प्रारंभिक कट-ऑफ (100 में से, सामान्य): उत्तर प्रदेश 89.75, नई दिल्ली 89.25, राजस्थान 88.00\n'
            'DA (हिंदी): केवल आंध्र प्रदेश, महाराष्ट्र और तमिलनाडु में पद; प्रत्येक में एक चयन\n'
            'अंक: प्रारंभिक और मुख्य परीक्षा के अपने अंक नाबार्ड करियर पेज के स्कोरकार्ड लिंक से देखें\n'
            'आगे: सूची अस्थायी है; आगे की सूचना नाबार्ड ईमेल और nabard.org पर देगा'
        ),
    },
    {
        # Source: ibps.in/index.php/specialist-officers-xvi/ ("Result Status of Online Main Examination for
        # CRP-SPL-XVI", 08 Dec 2026); Detailed Notification CRP SPL-XVI (30.06.2026): schedule p.1, age clause,
        # main exam structure pp.16-17, penalty clause E, cut-off clause F, interview clause I;
        # Annexure I updated vacancies as on 20.07.2026
        'slug': 'ibps-so-spl-xvi-mains-result-2026',
        'exam_name': 'IBPS SO Mains Result (CRP SPL-XVI): IT Officer, AFO, Law, HR, Rajbhasha',
        'organization': 'ibps',
        'category': 'bank',
        'exam_year': 2026,
        'result_date': datetime.date(2026, 12, 8),
        'total_posts': 1109,
        'result_pdf_link': 'https://www.ibps.in/index.php/specialist-officers-xvi/',
        'meta_description': (
            'IBPS SO mains result 2026 out (8 Dec): IT Officer, Agriculture Field Officer, Law, HR, Marketing, '
            'Rajbhasha. How to check, interview, 1,035 posts.'
        ),
        'description': (
            'IBPS published the result status of the Online Main Examination for the Common Recruitment Process '
            'for Specialist Officers (CRP SPL-XVI) on 8 December 2026. These are Scale-I officer posts in public '
            'sector banks for 2027-28: IT Officer, Agricultural Field Officer, Law Officer, HR/Personnel Officer, '
            'Marketing Officer and Rajbhasha Adhikari.\n\n'
            'How to check: open the CRP SPL-XVI page on ibps.in and click "Result Status of Online Main '
            'Examination for CRP-SPL-XVI", then log in with the details the page asks for. The result tells you '
            'whether you are shortlisted for the interview.\n\n'
            'Update, 14 and 15 December 2026: IBPS has opened a link on the CRP SPL-XVI page for provisionally '
            'shortlisted candidates to upload their documents for the interview (14 December), and has released '
            'the Scores of the Online Main Examination (15 December), which you can see by logging in from the same '
            'page. IBPS also posted a new notice titled "Notification under CRP-SPL-XVI" on 15 December; read it on '
            'the same page.\n\n'
            'How the shortlist was made: you had to reach the minimum score in every test of the Main exam and '
            'also score high enough in Professional Knowledge, with cut-offs set according to the vacancies. For '
            'IT Officer, Agricultural Field Officer, HR/Personnel Officer and Marketing Officer the Main exam had '
            'English Language (30 marks), Reasoning (40), Quantitative Aptitude (30) and Professional Knowledge '
            '(100 marks, 50 questions). For Law Officer and Rajbhasha Adhikari, General Awareness with special '
            'reference to banking (30 marks) replaced Quantitative Aptitude. Each post also had a 25-mark '
            'descriptive paper, making 225 marks in 155 minutes. A quarter of the marks for a question was '
            'deducted for each wrong answer.\n\n'
            'Interview: shortlisted candidates face a 100-mark interview held by the participating banks and '
            'coordinated by nodal banks with IBPS. The minimum is 40% (35% for SC, ST, OBC and PwBD candidates). '
            'The final score weights the Main exam and the interview 80:20, and provisional allotment to banks '
            'follows. The notification\'s tentative schedule had interviews in November or December 2026 and '
            'allotment in January 2027; the result came later than that plan, so watch the CRP SPL-XVI page for '
            'the interview call letters.\n\n'
            'Vacancies (indicative, updated 20 July 2026), 1,035 in total: IT Officer 376, Agricultural Field '
            'Officer 370, Law Officer 125, Rajbhasha Adhikari 94, HR/Personnel Officer 60 and Marketing Officer '
            '10. For example, Indian Bank has 180 Agricultural Field Officer posts and Bank of India 110 IT Officer '
            'posts. UCO Bank and Union Bank of India had not reported their numbers, so the final count can '
            'change.\n\n'
            'Update, 24 December 2026: in a corrigendum IBPS raised the indicative vacancies to 1,109: Agricultural '
            'Field Officer 436, IT Officer 376, Law Officer 125, Rajbhasha Adhikari 102 (including 8 from UCO Bank), '
            'HR/Personnel Officer 60 and Marketing Officer 10. Union Bank of India has still not reported. '
            'Provisional allotment will follow the actual vacancies the banks report.\n\n'
            'Before the interview, keep ready the documents the notification lists for your post and category. '
            'Age was counted on 1 July 2026 (20 to 30 years, with '
            'the usual relaxations), and certificates must match the details you filled in. Our document '
            'verification checklist explains what is usually checked.'
        ),
        'summary_hi': (
            'परिणाम: IBPS विशेषज्ञ अधिकारी (CRP SPL-XVI) मुख्य परीक्षा का परिणाम 8 दिसंबर 2026 को जारी\n'
            'पद: IT अधिकारी, कृषि क्षेत्र अधिकारी, विधि अधिकारी, HR/कार्मिक अधिकारी, विपणन अधिकारी, राजभाषा अधिकारी (स्केल-I)\n'
            'कैसे देखें: ibps.in पर CRP SPL-XVI पेज खोलें और "Result Status of Online Main Examination" पर लॉगिन करें\n'
            'साक्षात्कार: 100 अंक; न्यूनतम 40% (SC, ST, OBC व दिव्यांग 35%); अंतिम मेरिट में मुख्य परीक्षा और साक्षात्कार 80:20\n'
            'रिक्तियाँ: कुल 1,035 – IT अधिकारी 376, कृषि क्षेत्र अधिकारी 370, विधि अधिकारी 125, राजभाषा अधिकारी 94, HR 60, विपणन 10\n'
            'नया: 14 दिसंबर को साक्षात्कार के लिए दस्तावेज़ अपलोड लिंक, 15 दिसंबर को मुख्य परीक्षा के अंक (स्कोर) जारी\n'
            'आगे क्या: साक्षात्कार कॉल लेटर इसी पेज पर आएँगे; दस्तावेज़ पहले से तैयार रखें'
        ),
    },
    {
        # Source: ibps.in/index.php/rural-bank-xv/ ("Result Status of Online Preliminary Examination for
        # CRP-RRBs-XV-Officer Scale-I", 11 Dec 2026) and Notification for CRP RRBs XV (revised, 01.09.2026):
        # schedule p.1, age clause B.II, exam structure pp.20-22, penalty clause E, interview clause J,
        # Annexure I Officer Scale I vacancies (indicative)
        'slug': 'ibps-rrb-po-officer-scale-1-prelims-result-2026',
        'exam_name': 'IBPS RRB PO (Officer Scale-I) CRP RRBs-XV Prelims Result',
        'organization': 'ibps',
        'category': 'bank',
        'exam_year': 2026,
        'result_date': datetime.date(2026, 12, 11),
        'total_posts': 4256,
        'result_pdf_link': 'https://www.ibps.in/index.php/rural-bank-xv/',
        'meta_description': (
            'IBPS RRB PO 2026: prelims result 11 Dec, Mains call letter 15 Dec, scores 18 Dec. Mains pattern, interview '
            'and 4,256 vacancies by state.'
        ),
        'description': (
            'IBPS published the result status of the Online Preliminary Examination for Officer Scale-I '
            '(Assistant Manager, often called RRB PO) under the Common Recruitment Process for Regional Rural '
            'Banks (CRP RRBs-XV) on 11 December 2026. If you were searching for the result date, it has already '
            'been declared.\n\n'
            'Update, 15 December 2026: IBPS has released the Online Main Exam Call Letter for Officer Scale-I, '
            'along with the Information Handout for the Main exam in English and Hindi and a mock test, on the CRP '
            'RRBs-XV page of ibps.in. If you qualified in the prelims, download the call letter from that page; '
            'your Main exam date, time and venue are printed on it. The same day IBPS also released the Online Exam '
            'Call Letters for Officer Scale-II and Scale-III, which have a single exam with no prelims.\n\n'
            'Update, 18 December 2026: IBPS has released the Scores of the Online Preliminary Examination for '
            'Officer Scale-I on the same page. Log in with the same details to see your marks in Reasoning and '
            'Quantitative Aptitude.\n\n'
            'How to check: open the CRP RRBs-XV page on ibps.in and click "Result Status of Online Preliminary '
            'Examination for CRP-RRBs-XV-Officer Scale-I". Log in with the details the page asks for (registration or roll '
            'number with password or date of birth). The result shows whether you qualified for the Main exam. The prelims had '
            'two tests, Reasoning and Quantitative Aptitude, of 40 questions and 40 marks each in 45 minutes, and '
            'you had to clear the cut-off in both, so a strong total alone was not enough.\n\n'
            'What comes next: the notification\'s tentative schedule puts the Main exam call letters and the Main '
            'exam in December 2026 or January 2027, the Main result and interview call letters in January 2027, '
            'interviews in January or February 2027, and provisional allotment in February or March 2027. IBPS '
            'announces exact dates on its website.\n\n'
            'Main exam pattern for Officer Scale-I: 200 questions for 200 marks in 120 minutes. Reasoning 40 '
            'questions (50 marks, 30 minutes), Computer Knowledge 40 (20 marks, 15 minutes), General Awareness 40 '
            '(40 marks, 15 minutes), English or Hindi Language 40 (40 marks, 30 minutes; you choose one), and '
            'Quantitative Aptitude 40 (50 marks, 30 minutes). A quarter of the marks for a question is deducted '
            'for each wrong answer; a blank costs nothing.\n\n'
            'Interview and final merit: those shortlisted after the Main exam face a 100-mark interview '
            'coordinated by the nodal Regional Rural Bank with NABARD and IBPS. The minimum is 40% (35% for SC, ST, '
            'OBC and PwBD candidates). The final score weights the Main exam and interview 80:20.\n\n'
            'Vacancies: the notification lists 4,256 indicative Officer Scale-I vacancies across 26 Regional Rural '
            'Banks, for example Gujarat Gramin Bank 600, Uttar Pradesh Gramin Bank 425, Andhra Pradesh Grameena Bank '
            '400, Bihar Gramin Bank 394, Odisha Grameen Bank 375, Karnataka Grameena Bank 300, Madhya Pradesh Gramin '
            'Bank 252 and Rajasthan Gramin Bank 250. Tripura had not reported its numbers, and the actual numbers '
            'depend on what the banks finally report.\n\n'
            'Eligibility reminder: a bachelor\'s degree in any discipline, proficiency in the local language of the '
            'state you applied for, and age above 18 and below 30 on 1 September 2026 (born between 2 September '
            '1996 and 1 September 2008). Keep your prelims call letter, stamped at the centre, because you must '
            'bring it with the Main exam call letter.'
        ),
        'summary_hi': (
            'परिणाम: IBPS RRB अधिकारी स्केल-I (असिस्टेंट मैनेजर) प्रारंभिक परीक्षा का परिणाम 11 दिसंबर 2026 को जारी\n'
            'नया (15 दिसंबर 2026): स्केल-I मुख्य परीक्षा का कॉल लेटर, सूचना पुस्तिका और मॉक टेस्ट ibps.in के CRP RRBs-XV पेज पर; स्केल-II और III के कॉल लेटर भी जारी\n'
            'स्कोर (18 दिसंबर 2026): प्रारंभिक परीक्षा के अंक भी उसी पेज पर लॉगिन से देखें\n'
            'कैसे देखें: ibps.in पर CRP RRBs-XV पेज खोलें, पंजीकरण/रोल नंबर और पासवर्ड/जन्मतिथि से लॉगिन करें\n'
            'मुख्य परीक्षा: 200 प्रश्न, 200 अंक, 120 मिनट; तर्कशक्ति 50, कंप्यूटर 20, सामान्य जागरूकता 40, अंग्रेज़ी या हिंदी 40, संख्यात्मक अभियोग्यता 50 अंक\n'
            'नकारात्मक अंकन: हर गलत उत्तर पर उस प्रश्न के 1/4 अंक कटेंगे\n'
            'साक्षात्कार: 100 अंक; अंतिम मेरिट में मुख्य परीक्षा और साक्षात्कार का अनुपात 80:20\n'
            'संभावित तिथियाँ: मुख्य परीक्षा दिसंबर 2026/जनवरी 2027, साक्षात्कार जनवरी/फरवरी 2027\n'
            'रिक्तियाँ: 4,256 (संकेतात्मक); उत्तर प्रदेश ग्रामीण बैंक 425, बिहार ग्रामीण बैंक 394, मध्य प्रदेश ग्रामीण बैंक 252, राजस्थान ग्रामीण बैंक 250'
        ),
    },
    {
        # Source: ibps.in > CRP PO/MTs-XVI page ("Result Status of Online Main Examination", 20 Nov 2026)
        # and Detailed Notification CRP-PO/MTs-XVI (30.06.2026), Annexure I updated 27.08.2026
        'slug': 'ibps-po-mt-xvi-mains-result-2026',
        'exam_name': 'IBPS PO/MT-XVI Mains',
        'organization': 'ibps',
        'category': 'bank',
        'exam_year': 2026,
        'result_date': datetime.date(2026, 11, 20),
        'total_posts': 8302,
        'result_pdf_link': 'https://www.ibps.in/index.php/management-trainees-xvi/',
        'meta_description': (
            'IBPS PO/MT-XVI Mains result 2026 is out (20 Nov). How to check it, what the Personality Test and '
            'interview involve, and how the 80:20 final merit works.'
        ),
        'description': (
            'IBPS published the result status of the Online Main Examination for the Common Recruitment '
            'Process for Probationary Officers / Management Trainees (CRP PO/MTs-XVI) on 20 November 2026. '
            'This recruitment fills 7,565 PO/MT posts for 2027-28 in ten public sector banks, as per the '
            'vacancy table updated on 27 August 2026: Bank of Baroda 1,900, Canara Bank 1,500, Bank of '
            'Maharashtra 1,100, Indian Bank 650, Indian Overseas Bank 550, Punjab National Bank 504, Bank of '
            'India 500, Central Bank of India 500, UCO Bank 200 and Punjab & Sind Bank 161. Union Bank of '
            'India had not reported its vacancies.\n\n'
            'Update, 24 December 2026: in a corrigendum IBPS raised the indicative vacancies to 8,302: Bank of '
            'Baroda 1,900, Canara Bank 1,500, Bank of Maharashtra 1,100, Punjab National Bank 1,046, Bank of India '
            '695, Indian Bank 650, Indian Overseas Bank 550, Central Bank of India 500, UCO Bank 200 and Punjab & '
            'Sind Bank 161 (SC 1,294, ST 645, OBC 2,295, EWS 827, unreserved 3,241). Union Bank of India has still '
            'not reported. IBPS says these numbers are indicative and provisional allotment will follow the actual '
            'vacancies the banks report; all other terms of the notification are unchanged.\n\n'
            'How to check: open the CRP PO/MTs-XVI page on ibps.in, click "Result Status of Online Main '
            'Examination for CRP-PO/MTs-XVI", and log in with your registration number or roll number and '
            'your password or date of birth. The page tells you whether you have been shortlisted. IBPS does '
            'not share Main exam scores with shortlisted candidates until the interview process is over.\n\n'
            'What happens next: shortlisted candidates first take a Personality Test (a self-report '
            'questionnaire). It is not scored for selection, but you must take it to be allowed into the '
            'interview, and your profile is placed before the interview panel. The interview is conducted by '
            'the participating banks and coordinated by a nodal bank in each state or region; call letters '
            'are downloaded from ibps.in and the date, centre and time cannot be changed. The interview is '
            'out of 100 marks, and you need at least 40 (35 for SC, ST, OBC and PwBD candidates).\n\n'
            'Final merit: the Main exam and the interview are combined in an 80:20 ratio. Preliminary marks '
            'do not count. IBPS planned interviews for November-December 2026 and provisional allotment to '
            'banks for January 2027.\n\n'
            'Preparing for the interview: keep the originals and photocopies of your certificates ready, '
            'including an OBC Non-Creamy Layer or EWS certificate in the central government format if you '
            'claim one, as these are checked at the interview. Read up on the banks you may be allotted, '
            'basic banking terms and current financial news; our guide to the IBPS PO and SBI PO '
            'selection process covers the stages in more detail.'
        ),
    },
    {
        # Source: DSSSB Result Notice No. 394 dated 09.12.2026 (dsssb.delhi.gov.in circulars-orders/notice_no_394.pdf)
        'slug': 'dsssb-lab-technician-814-24-result-2026',
        'exam_name': 'DSSSB Lab Technician (Post Code 814/24) Final Result',
        'organization': 'dsssb',
        'category': 'medical',
        'exam_year': 2026,
        'result_date': datetime.date(2026, 12, 9),
        'total_posts': 55,
        'result_pdf_link': 'https://dsssb.delhi.gov.in/sites/default/files/DSSSB/circulars-orders/notice_no_394.pdf',
        'meta_description': (
            'DSSSB Lab Technician result (post code 814/24, Result Notice 394, 9 Dec 2026): 42 candidates '
            'nominated for Delhi H&FW, NDMC and Drugs Control. Cut-offs inside.'
        ),
        'description': (
            'The Delhi Subordinate Services Selection Board (DSSSB) published Result Notice No. 394 on 9 December '
            '2026 for post code 814/24: Lab Technician (Group III) (Cardiology etc.) and Lab Technician (Group IV) '
            '(Biochemistry etc.) in the Health & Family Welfare department, Lab Technician in NDMC, and Laboratory '
            'Technician in the Drugs Control Department. These posts were advertised in Advertisement 06/2024 of 5 '
            'March 2024 with 55 vacancies: 38 for Group III and 6 for Group IV in Health & Family Welfare, 10 in '
            'NDMC and 1 in Drugs Control.\n\n'
            'How the result was made: 1,883 candidates took the online Tier I exam on 22 June 2025. Their marks '
            'were published with Notice No. 313 of 5 February 2026, and 152 qualified candidates were asked to '
            'upload documents in the e-dossier and give their post preferences in OARS between 10 and 24 February '
            '2026. Posts and departments were allotted on merit-cum-preference, and DSSSB says an allotment cannot '
            'be changed.\n\n'
            'Who was selected: 42 candidates are provisionally nominated, by roll number, in the notice. Lab '
            'Technician Group III (H&FW): 30 (UR 9, UR ex-serviceman 1, UR PwBD 1, EWS 3, OBC 9, SC 5, ST 3). '
            'Group IV (H&FW): 3 (UR 1, ST 2). NDMC: 7 (EWS 1, OBC 4, SC 1, ST 1). Drugs Control: 1 (UR). The '
            'recruitment for this post code is now closed, there is no waiting list, and unfilled vacancies are '
            'carried forward by the departments.\n\n'
            'Cut-off marks of the last selected candidate: Group III (H&FW) - UR 122.66, EWS 108.50, OBC 103.43, '
            'SC 112.26, ST 84.59, PwBD (category c) 70.97, ex-servicemen 109.24. Group IV (H&FW) - UR 158.16, ST '
            '78.74. NDMC - EWS 125.22, OBC 122.08, SC 142.53, ST 78.26. Drugs Control - UR 160.64.\n\n'
            'What happens next: DSSSB has not checked the e-dossier documents. Each department will verify '
            'eligibility as on the cut-off date of 19 April 2024 (qualification, age, experience), caste, OBC '
            '(Delhi) non-creamy layer, EWS and disability certificates, and identity, before issuing offers of '
            'appointment. Being named in the result does not by itself give a right to the post. To check: open '
            'the result notice PDF and search for your roll number.'
        ),
    },
    {
        # Source: DSSSB Revised Provisional Result Notice No. 1077 dated 11.12.2026
        # (dsssb.delhi.gov.in circulars-orders/revised_801_23_compressed.pdf)
        'slug': 'dsssb-welfare-probation-officer-801-23-result',
        'exam_name': 'DSSSB Welfare Officer / Probation Officer (Post Code 801/23) Revised Result',
        'organization': 'dsssb',
        'category': 'state-psc',
        'exam_year': 2026,
        'result_date': datetime.date(2026, 12, 11),
        'total_posts': 80,
        'result_pdf_link': 'https://dsssb.delhi.gov.in/sites/default/files/DSSSB/circulars-orders/revised_801_23_compressed.pdf',
        'meta_description': (
            'DSSSB Welfare Officer, Probation Officer, Prison Welfare Officer revised result (801/23, notice '
            '1077, 11 Dec 2026): 63 nominated, cut-off marks inside.'
        ),
        'description': (
            'The Delhi Subordinate Services Selection Board (DSSSB) issued Revised Provisional Result Notice No. '
            '1077 on 11 December 2026 for post code 801/23: Welfare Officer / Probation Officer / Prison Welfare '
            'Officer in the Department of Women & Child Development and in the Department of Social Welfare, '
            'Delhi. It replaces the earlier result notice No. 1074 of 9 November 2026, so candidates should check '
            'the revised list even if they looked at the first one.\n\n'
            'The posts were advertised in Advertisement 04/23 of 20 November 2023 with 80 vacancies: 43 in Women '
            '& Child Development and 37 in Social Welfare. Because of Central Administrative Tribunal cases, 15 '
            'vacancies in Women & Child Development and 1 in Social Welfare are being held back on the '
            'departments\' request until those cases are decided.\n\n'
            'How the result was made: the online Tier I exam was held on 11 and 12 July 2025 and 3,348 candidates '
            'took it. 172 were shortlisted on merit to upload e-dossiers between 2 and 16 September 2026, and posts '
            'were allotted on merit-cum-preference. Allotments cannot be changed.\n\n'
            'Who was selected: 63 candidates are provisionally nominated by roll number. Women & Child '
            'Development: 27 (UR 9 including one PwBD (a) and one PwBD (b), EWS 3, OBC 10, SC 2, ST 3; no suitable '
            'PwBD (d&e) candidate). Social Welfare: 36 (UR 16, EWS 10, OBC 8, SC 2). The process is provisionally '
            'closed, the result depends on any pending court cases, and there is no waiting list.\n\n'
            'Cut-off marks of the last nominated candidate: Women & Child Development - UR 225.06, EWS 218.64, '
            'OBC 192.31, SC 204.49, ST 165.38, PwBD (a) 201.12, PwBD (b) 166.25. Social Welfare - UR 218.05, EWS '
            '197.90, OBC 183.74, SC 211.53.\n\n'
            'What happens next: DSSSB has not checked the uploaded documents. The departments will verify '
            'eligibility as on the cut-off date of 15 September 2023, along with caste, OBC (Delhi), EWS and '
            'disability certificates, experience and identity, before issuing offers of appointment. To check: '
            'open the result notice PDF and search for your roll number.'
        ),
    },
    {
        # Source: rpsc.rajasthan.gov.in home page "Main Merit List for School Lecturer (School Edu.) - 2025 (<subject>)"
        # dated 08/12/2026 (24 subjects), and the subject "Result Preamble and Cutoff Marks" PDFs:
        # Maths 25.11.2026, English 26.11.2026, Hindi 02.12.2026 (signed by the RPSC Secretary)
        'slug': 'rpsc-school-lecturer-2025-merit-list',
        'exam_name': 'RPSC School Lecturer (1st Grade) 2025 Result: Merit List and Cut-off',
        'organization': 'rpsc',
        'category': 'state-psc',
        'exam_year': 2025,
        'result_date': datetime.date(2026, 12, 8),
        'total_posts': None,
        'result_pdf_link': 'https://rpsc.rajasthan.gov.in/',
        'meta_description': (
            'RPSC School Lecturer 2025 result: main merit lists for 24 subjects out on 8 Dec 2026. Hindi 814, '
            'English 344 selected. Cut-off marks by category.'
        ),
        'description': (
            'The Rajasthan Public Service Commission (RPSC), Ajmer, has published the main merit lists for the '
            'School Lecturer (School Education) Competitive Exam 2025 on 8 December 2026. This is the Pradhyapak '
            'exam that many candidates call the 1st Grade Teacher exam, held for the Secondary Education '
            'Department of Rajasthan. Each subject has its own list showing merit number, roll number, '
            'category, name and total marks.\n\n'
            'Subjects with a main merit list on 8 December: Agriculture, Biology, Chemistry, Commerce, Drawing, '
            'Economics, English, Geography, Hindi, History, Home Science, Maths, Music, Physical Education, '
            'Physics, Political Science, Public Administration, Rajasthani, Sanskrit, Sociology, Urdu, and Coach '
            '(Basketball), Coach (Handball) and Coach (Kabaddi). RPSC also put up subject-wise marks the same day, '
            'including for Punjabi and Coach (Athletics, Table Tennis and Volleyball).\n\n'
            'How the result was made: candidates provisionally placed in each subject\'s list for eligibility '
            'checking (for example Hindi on 7 August 2026, English on 10 August and Maths on 3 September) had '
            'their eligibility and documents checked by the department. After that, RPSC issued a result '
            'preamble with cut-off marks for each subject between 25 November and 2 December 2026, and then the '
            'named merit lists on 8 December. Some subjects, such as Hindi, English, Maths, History, Chemistry '
            'and Geography, also have a separate reserve list.\n\n'
            'Hindi: 814 candidates in the main list. Cut-off marks (general and women general share one cut-off): '
            'UR 257.07, OBC 241.03, SC 198.11, MBC 188.97, EWS 189.00, ST 164.78. Widow UR 254.04, divorcee UR '
            '212.94, ex-serviceman UR 146.56. The top score in the Hindi list is 305.92.\n\n'
            'English: 344 candidates in the main list. Cut-off: UR 244.21, OBC 220.69, EWS 206.26, MBC 183.76, ST '
            '163.49, SC 159.48. Widow UR 263.89, divorcee UR 210.10, ex-serviceman UR 193.18 and OBC 172.21.\n\n'
            'Maths: 14 candidates in the main list. Cut-off: UR 237.88, SC 237.00, EWS 233.14, OBC 221.12, MBC '
            '220.45, ST 166.09.\n\n'
            'Where a category shows N.A., no candidate reached the minimum qualifying marks under the service '
            'rules. A few results are kept in a sealed cover because of High Court cases. To check your name: open '
            'rpsc.rajasthan.gov.in, find "Main Merit List for School Lecturer (School Edu.) - 2025" with your '
            'subject in the latest news, and search the PDF for your roll number. Appointment and posting are '
            'done by the Secondary Education Department, not by RPSC.'
        ),
        'summary_hi': (
            'परीक्षा: प्राध्यापक (स्कूल शिक्षा) प्रतियोगी परीक्षा 2025, राजस्थान लोक सेवा आयोग, अजमेर\n'
            'मुख्य मेरिट सूची: 8 दिसंबर 2026 को 24 विषयों की सूची जारी, जिसमें मेरिट क्रमांक, रोल नंबर, वर्ग, नाम और कुल अंक हैं\n'
            'परिणाम व कट-ऑफ: विषयवार परिणाम और कट-ऑफ 25 नवंबर से 2 दिसंबर 2026 के बीच जारी\n'
            'हिंदी: मुख्य सूची में 814 अभ्यर्थी; कट-ऑफ सामान्य 257.07, OBC 241.03, SC 198.11, MBC 188.97, EWS 189.00, ST 164.78\n'
            'अंग्रेज़ी: मुख्य सूची में 344 अभ्यर्थी; कट-ऑफ सामान्य 244.21, OBC 220.69, EWS 206.26, MBC 183.76, ST 163.49, SC 159.48\n'
            'गणित: मुख्य सूची में 14 अभ्यर्थी; कट-ऑफ सामान्य 237.88, SC 237.00, EWS 233.14, OBC 221.12, MBC 220.45, ST 166.09\n'
            'N.A. का अर्थ: उस वर्ग में कोई अभ्यर्थी सेवा नियमों के न्यूनतम योग्यता अंक तक नहीं पहुँचा\n'
            'कैसे देखें: rpsc.rajasthan.gov.in पर अपने विषय की "Main Merit List" PDF खोलें और रोल नंबर खोजें\n'
            'नियुक्ति: नियुक्ति और पदस्थापन माध्यमिक शिक्षा विभाग करेगा, आयोग नहीं'
        ),
    },
    {
        # Source: UPESSC Advertisement No. 05/2026 dated 15.09.2026 (detailed advertisement, 23 pages, Hindi:
        # posts 11508 + 897 (473 boys / 424 girls schools), age, Level-6 pay, exam scheme 120 MCQ / 360 marks /
        # 2 hours / +3 -1 / Hindi and English / normalisation, merit and tie rules, exam date 03 and 04 Dec 2026),
        # UPESSC notice of the same advt (schedule), and the Question Challenge page linked from upessc.up.gov.in
        # ("05/2026 सहायक अध्यापक Qs. Objection", www.upessc.net): window 04 Dec 2026 8 PM to 11 Dec 2026 11:59 PM, closed
        'slug': 'upessc-assistant-teacher-urban-2026-answer-key',
        'exam_name': 'UPESSC Assistant Teacher Answer Key 2026: Objection Window Closed (Urban, Advt 05/2026)',
        'organization': 'upessc',
        'category': 'teaching',
        'exam_year': 2026,
        'result_date': datetime.date(2026, 12, 4),
        'total_posts': 12405,
        'result_pdf_link': 'https://upessc.up.gov.in/',
        'meta_description': (
            'UPESSC Assistant Teacher (Urban) and aided primary exam of 3-4 Dec 2026: question objections closed '
            'on 11 Dec. Exam pattern, marking and what comes next.'
        ),
        'description': (
            'The Uttar Pradesh Education Service Selection Commission (UPESSC), Prayagraj, held the written exam '
            'for Advertisement No. 05/2026 on 3 and 4 December 2026. The advertisement covers 11,508 posts of '
            'Assistant Teacher (Urban) in primary schools of the Basic Education Department and 897 posts of '
            'Assistant Teacher in primary sections attached to non-government aided schools of the Secondary '
            'Education Department (473 in boys\' schools and 424 in girls\' schools), 12,405 posts in all.\n\n'
            'Answer key and objections: after the exam UPESSC opened an online Question Challenge process for '
            'this advertisement, linked from its home page as "05/2026 सहायक अध्यापक Qs. Objection". Candidates '
            'could submit objections against questions from 8 pm on 4 December until 11:59 pm on 11 December 2026. '
            'That window is now closed, as the Commission\'s challenge page states.\n\n'
            'How the paper is marked (from the advertisement): one written exam of 120 multiple choice questions '
            'for 360 marks in 2 hours, in Hindi and English. Each correct answer gets 3 marks and each wrong or '
            'multiple answer loses 1 mark. The advertisement says that if the exam is held in more than one shift, '
            'marks are normalised as set out in the Commission\'s notice of 26 February 2026, and only normalised '
            'marks then count for selection.\n\n'
            'Working out your likely score: for each question, add 3 if your answer matches the key, take away 1 if '
            'it does not, and count 0 for questions left blank. Your final marks can still change through '
            'normalisation and any changes made to the key after the objections.\n\n'
            'How the merit list is made: selection is by merit in the written exam alone. If two candidates have '
            'the same marks, the one with the higher graduation percentage ranks first, then the higher '
            'percentage in the teacher training qualification, and then the older candidate. The cut-off and '
            'candidates\' marks will be put on the website only after the selection process is complete.\n\n'
            'About the posts: pay is Level-6, Rs 35,400 to 1,12,400. For Assistant Teacher (Urban) the age limit '
            'was 21 to 40 years on 1 July 2026, with 5 years\' relaxation for SC, ST and OBC candidates of Uttar '
            'Pradesh and 15 years for candidates with disabilities. Keep watching upessc.up.gov.in for the final '
            'answer key and the result.'
        ),
        'summary_hi': (
            'परीक्षा: UPESSC विज्ञापन 05/2026, सहायक अध्यापक प्राथमिक शहरी (URBAN) और सहायक अध्यापक संबद्ध प्राइमरी (अशासकीय सहायता प्राप्त विद्यालय)\n'
            'पद: शहरी 11,508; संबद्ध प्राइमरी 897 (बालक 473, बालिका 424); कुल 12,405\n'
            'परीक्षा तिथि: 3 और 4 दिसंबर 2026\n'
            'आपत्ति: प्रश्नों पर आपत्ति 4 दिसंबर रात 8 बजे से 11 दिसंबर 2026 रात 11:59 तक, अब विंडो बंद\n'
            'परीक्षा पैटर्न: 120 बहुविकल्पीय प्रश्न, 360 अंक, 2 घंटे; सही उत्तर +3, गलत उत्तर -1\n'
            'चयन: केवल लिखित परीक्षा की मेरिट से; एक से अधिक पाली होने पर अंकों का नॉर्मलाइजेशन (विज्ञापन के अनुसार)\n'
            'बराबर अंक पर: पहले स्नातक प्रतिशत, फिर प्रशिक्षण योग्यता प्रतिशत, फिर अधिक आयु\n'
            'वेतन: लेवल-6, ₹35,400 से ₹1,12,400\n'
            'आगे: अंतिम उत्तर कुंजी और परिणाम upessc.up.gov.in पर'
        ),
    },
    {
        # Source: UPPSC notice (विज्ञप्ति) No. 01/65/अति-5/2026-2027, Prayagraj, dated 12.12.2026, signed by the
        # Controller of Examinations (scanned, Hindi; downloaded by the site owner from uppsc.up.nic.in "What's
        # New"): exam 06.12.2026 in two sessions; scanned GS-I booklet barcode 3275233 and GS-II booklet barcode
        # 4275313 with answers highlighted, on the website until 19.12.2026; objections GS-I Q1-150 and GS-II
        # Q1-100 in the prescribed format with evidence, one sealed envelope to Pariksha Niyantrak, Atigopan-5
        # Anubhag, UPPSC, Prayagraj-211018, by post or at the counter, by 19.12.2026 5:00 PM
        'slug': 'uppsc-pcs-prelims-2026-answer-key',
        'exam_name': 'UPPSC PCS Prelims Answer Key 2026: Objections till 19 December (Advt A-1/E-1/2026)',
        'organization': 'uppsc',
        'category': 'state-psc',
        'exam_year': 2026,
        'result_date': datetime.date(2026, 12, 12),
        'total_posts': None,
        'result_pdf_link': 'https://uppsc.up.nic.in/',
        'meta_description': (
            'UPPSC PCS Pre 2026 answer key (exam 6 Dec) is on uppsc.up.nic.in till 19 Dec. How to match answers '
            'and send objections by post by 19 Dec, 5 pm.'
        ),
        'description': (
            'The Uttar Pradesh Public Service Commission (UPPSC) has published the answer key of the Combined '
            'State / Upper Subordinate Services (Pre) Examination 2026, held on 6 December 2026 in two sessions. '
            'The notice is dated 12 December 2026 and is signed by the Controller of Examinations. This is the PCS '
            'prelims of Advertisement No. A-1/E-1/2026.\n\n'
            'What has been published: UPPSC has not put up a simple table of answers. Instead it has scanned one '
            'question booklet of each paper and marked the correct option under every question with a highlight '
            'and a rectangular underline. For General Studies Paper I the scanned booklet has barcode number '
            '3275233, and for General Studies Paper II it has barcode number 4275313. Both stay on '
            'uppsc.up.nic.in until 19 December 2026.\n\n'
            'How to match your answers: your own booklet may have a different barcode and a different order of '
            'questions. So find each of your questions in the scanned booklet, read the highlighted option there, '
            'and compare it with the answer you marked. Do this for both papers.\n\n'
            'How to send an objection: if you think an answer is wrong, you can send a representation with '
            'evidence by 5:00 pm on 19 December 2026. Use the format printed on the notice. It asks for your name, '
            'roll number, the name of the exam and the paper, and then a table with the question number and '
            'question as in the scanned booklet, the Commission\'s answer (option and text), your proposed answer '
            '(option and text), and the evidence. Write the full question and the options a, b, c and d.\n'
            'Paper I objections cover questions 1 to 150 and Paper II objections cover questions 1 to 100. Fill a '
            'separate format for each paper, attach the evidence for each question with it, and put both in one '
            'sealed envelope addressed to the Pariksha Niyantrak (Controller of Examinations), Atigopan-5 Anubhag, '
            'Uttar Pradesh Public Service Commission, Prayagraj-211018. Send it by post or hand it in at the '
            'Commission\'s counter on any working day, so that it reaches by 19 December, 5:00 pm.\n\n'
            'Objections that will be rejected: those without evidence, with evidence that cannot be read or is not '
            'relevant, and those that quote question numbers from a booklet with a barcode other than 3275233 '
            '(Paper I) or 4275313 (Paper II). Anything received after 5 pm on 19 December will not be accepted. '
            'Online or email objections are not mentioned in the notice, so use post or the counter only.'
        ),
        'summary_hi': (
            'परीक्षा: सम्मिलित राज्य/प्रवर अधीनस्थ सेवा (प्रारंभिक) परीक्षा 2026 (PCS Pre), 6 दिसंबर 2026, दो सत्र\n'
            'उत्तर कुंजी: सामान्य अध्ययन प्रथम (बार कोड 3275233) और द्वितीय (बार कोड 4275313) की स्कैन प्रश्न-पुस्तिका पर सही उत्तर हाइलाइट\n'
            'कहाँ: uppsc.up.nic.in पर 19 दिसंबर 2026 तक\n'
            'आपत्ति: निर्धारित प्रारूप में साक्ष्य सहित; प्रथम प्रश्नपत्र प्रश्न 1-150, द्वितीय प्रश्नपत्र प्रश्न 1-100, अलग-अलग प्रत्यावेदन\n'
            'कैसे भेजें: एक बंद लिफाफे में परीक्षा नियंत्रक, अतिगोपन-5 अनुभाग, उ0प्र0 लोक सेवा आयोग, प्रयागराज-211018; डाक से या आयोग के काउंटर पर\n'
            'अंतिम तिथि: 19 दिसंबर 2026, शाम 5:00 बजे तक\n'
            'ध्यान दें: बिना साक्ष्य या दूसरी बार कोड संख्या के आधार पर भेजी आपत्ति पर विचार नहीं होगा'
        ),
    },
    {
        # Source: Allahabad High Court public notices on www.allahabadhighcourt.in > Recruitment, all for Adv No.
        # 02/REVIEW OFFICER/ASSISTANT REVIEW OFFICER/COMPUTER ASSISTANT/2026 dated 01.06.2026, signed by the
        # Registrar General: 27.11.2026 (CBT by TCS instead of OMR, Z-score normalisation, city slip), 04.12.2026
        # (exam 8-10 Dec in 14 UP cities, admit card) and 14.12.2026 (objection window 14 Dec 11:00 AM to 16 Dec
        # 11:55 PM on the digialm link, no fee: Rs 500 per objection clause deleted; helpdesk 9986638901)
        'slug': 'allahabad-hc-ro-aro-2026-answer-key',
        'exam_name': 'Allahabad High Court RO, ARO, Computer Assistant Answer Key 2026: Objection Window Closed',
        'organization': 'allahabad-high-court',
        'category': 'state-psc',
        'exam_year': 2026,
        'result_date': datetime.date(2026, 12, 14),
        'total_posts': None,
        'result_pdf_link': 'https://www.allahabadhighcourt.in/calendar/itemWiseList.jsp?group=7',
        'meta_description': (
            'Allahabad HC RO/ARO/Computer Assistant Stage-I (8-10 Dec 2026): objection window closed 16 Dec. '
            'Exam details, normalisation and what is next.'
        ),
        'description': (
            'Update of 17 December 2026: the objection window closed at 11:55 pm on 16 December. The High Court '
            'will decide the objections and then publish the Stage-I result on www.allahabadhighcourt.in.\n\n'
            'The High Court of Judicature at Allahabad opened the objection window for the Stage-I exam of its '
            'Review Officer / Assistant Review Officer / Computer Assistant Recruitment Examination 2026 '
            '(Advertisement No. 02/2026 dated 1 June 2026). The public notice is dated 14 December 2026 and signed by '
            'the Registrar General.\n\n'
            'About the exam: Stage-I (Preliminary Examination - General Studies) was held on 8, 9 and 10 December '
            '2026 in several shifts at centres in 14 cities of Uttar Pradesh: Agra, Aligarh, Bareilly, Ghaziabad, '
            'Gorakhpur, Jhansi, Kanpur, Lucknow, Meerut, Moradabad, Muzaffarnagar, Noida, Prayagraj and Varanasi. '
            'It was conducted by Tata Consultancy Services as a computer based test, not on OMR sheets '
            'as the advertisement first said.\n\n'
            'Objection dates: the window was open from 11:00 am on 14 December to 11:55 pm on 16 December 2026, '
            'through the objection form link given in the High Court\'s notice only.\n\n'
            'No fee: the High Court had dropped the clause that required Rs 500 for each objection, so objections '
            'were free of charge.\n\n'
            'Marks and normalisation: because the exam ran in several shifts, the High Court will normalise scores '
            'using the Z-score method it published on 27 November 2026, so your final Stage-I marks may differ from '
            'the raw score you work out from the key.\n\n'
            'Help: helpdesk 9986638901, email allahabadhighcourt.helpdesk@gmail.com. The High Court asks candidates '
            'to rely only on www.allahabadhighcourt.in for updates on the result and the next stage.'
        ),
        'summary_hi': (
            'परीक्षा: इलाहाबाद हाईकोर्ट समीक्षा अधिकारी / सहायक समीक्षा अधिकारी / कंप्यूटर सहायक भर्ती परीक्षा 2026 (विज्ञापन 02/2026), चरण-I\n'
            'परीक्षा तिथि: 8, 9 और 10 दिसंबर 2026, कई पालियों में, कंप्यूटर आधारित (CBT), उत्तर प्रदेश के 14 शहरों में\n'
            'आपत्ति: 14 दिसंबर सुबह 11 बजे से 16 दिसंबर 2026 रात 11:55 बजे तक थी; अब विंडो बंद, आगे चरण-I परिणाम\n'
            'शुल्क: आपत्ति निःशुल्क थी; प्रति आपत्ति ₹500 वाला नियम हटा दिया गया था\n'
            'अंक: कई पालियों के कारण Z-score नॉर्मलाइजेशन होगा\n'
            'सहायता: 9986638901, allahabadhighcourt.helpdesk@gmail.com'
        ),
    },
    {
        # Source: gate2027.iitm.ac.in (organising institute IIT Madras) - "Important Dates" page (city allotment
        # 4 Jan 2027, admit card TBA, exams 6-7, 13-14, 20-21 Feb 2027, results 19 Mar 2027, all liable to
        # change), "GATE 2027 Paper Schedule" page (tentative, FN 9:30-12:30, AN 2:30-5:30) and home page
        # notifications (registration closed, new paper Robotics and Automation (RA), DigiLocker), read 15.12.2026
        'slug': 'gate-2027-exam-date-paper-schedule',
        'exam_name': 'GATE 2027 Exam Date and Paper Schedule: 6 to 21 February 2027',
        'organization': 'iit-madras',
        'category': 'engineering',
        'exam_year': 2027,
        'result_date': datetime.date(2027, 3, 19),
        'total_posts': None,
        'result_pdf_link': 'https://gate2027.iitm.ac.in/examination_schedule',
        'meta_description': (
            'GATE 2027 by IIT Madras: exams on 6-7, 13-14 and 20-21 Feb 2027. Paper-wise schedule, shift timings, '
            'exam city slip 4 Jan, result 19 March.'
        ),
        'description': (
            'IIT Madras, the organising institute for GATE 2027 (Graduate Aptitude Test in Engineering), has '
            'published the exam dates and a tentative paper-wise schedule on gate2027.iitm.ac.in. Registration, '
            'including the late-fee and special windows, is closed, and the application correction window ran from '
            '10 to 14 November 2026.\n\n'
            'Exam dates: Saturday 6 and Sunday 7 February, Saturday 13 and Sunday 14 February, and Saturday 20 and '
            'Sunday 21 February 2027. There are two sessions a day: forenoon 9:30 am to 12:30 pm and afternoon 2:30 '
            'pm to 5:30 pm.\n\n'
            'Paper schedule (tentative):\n'
            '6 February: forenoon CS1, MT; afternoon CS2, ES.\n'
            '7 February: forenoon CS3, GG, RA; afternoon AG, BM, EE, GE, MN, XH.\n'
            '13 February: forenoon EC1, ST, XE, XL; afternoon EC2, ME.\n'
            '14 February: forenoon AE, AR, DA1, EY, IN, PE; afternoon CH, DA2, PI.\n'
            '20 February: forenoon CE1; afternoon CE2.\n'
            '21 February: forenoon BT, MA; afternoon CY, NM, PH.\n'
            'Computer Science (CS), Electronics (EC), Civil (CE) and Data Science (DA) are split across two or three '
            'sessions; your session is shown on your admit card.\n\n'
            'What is new for 2027: a new paper, Robotics and Automation (RA), has been added; the syllabi of the '
            'papers have been revised; and the sectional paper codes of XE, XH and XL have changed. Check the '
            'updated syllabus for your paper on the official site.\n\n'
            'Next dates: the exam city allotment will be announced on 4 January 2027. The admit card date is yet to '
            'be announced. Results are due on 19 March 2027. IIT Madras says all dates are liable to change.\n\n'
            'DigiLocker: GATE 2027 says all future communication will be through the DigiLocker account used to '
            'apply, so do not delete it. Helpdesk: helpdesk@gate.iitm.ac.in, 044-2257 8200.\n\n'
            'Why it matters for jobs: besides M.Tech and PhD admissions, many public sector undertakings use GATE '
            'scores to shortlist engineers, so check each PSU\'s own notice for the GATE paper and year it accepts.'
        ),
        'summary_hi': (
            'परीक्षा: GATE 2027 (ग्रेजुएट एप्टीट्यूड टेस्ट इन इंजीनियरिंग), आयोजक IIT मद्रास\n'
            'परीक्षा तिथियाँ: 6-7, 13-14 और 20-21 फरवरी 2027\n'
            'पालियाँ: सुबह 9:30 से 12:30 और दोपहर 2:30 से 5:30\n'
            'नया पेपर: रोबोटिक्स एंड ऑटोमेशन (RA); सिलेबस संशोधित\n'
            'परीक्षा शहर: 4 जनवरी 2027 को; एडमिट कार्ड की तिथि बाद में\n'
            'परिणाम: 19 मार्च 2027\n'
            'ध्यान दें: पेपर शेड्यूल अस्थायी है; सभी तिथियाँ बदल सकती हैं, gate2027.iitm.ac.in देखें'
        ),
    },
    {
        # Source: isro.gov.in/URSCRecruitment13.html - "Notice" (NoticeforCBT_17122026.pdf, bilingual, 1 page) for
        # Advt No. URSC:04:2026 dated 24.10.2026: CBT on 31 Dec 2026 (Thursday), city and shift by e-mail
        # shortly, admit card in due course; bilingual advertisement (URSClAdvt2410_24102026.pdf, 21 pages):
        # dates, pay, written test pattern, skill-test ratios, skill test in Bengaluru only; application last
        # date extended to 20.11.2026 5 pm (page remark), eligibility date unchanged 13.11.2026
        'slug': 'isro-ursc-technician-b-driver-cbt-2026',
        'exam_name': 'ISRO URSC Technician-B and Driver Exam Date 2026: CBT on 31 December',
        'organization': 'isro',
        'category': 'engineering',
        'exam_year': 2026,
        'result_date': datetime.date(2026, 12, 17),
        'total_posts': None,
        'result_pdf_link': 'https://www.isro.gov.in/URSCRecruitment13.html',
        'meta_description': (
            'ISRO URSC Technician-B and Driver CBT on 31 Dec 2026 (Advt URSC:04:2026). City and admit card by e-mail. '
            'Exam pattern, skill test, pay.'
        ),
        'description': (
            'The U R Rao Satellite Centre (URSC), the ISRO centre in Bengaluru that builds satellites, will hold '
            'the computer based test (CBT) for its Technician-B, Heavy Vehicle Driver-A, Light Vehicle Driver-A '
            'and Staff Car Driver-A recruitment on Thursday 31 December 2026. The recruitment was advertised '
            'under Advertisement No. URSC:04:2026 dated 24 October 2026; online applications closed on 20 '
            'November 2026 after URSC extended the last date because of a payment gateway glitch.\n\n'
            'Exam city and shift: URSC says the exam city and shift allotted to each candidate will be sent '
            'shortly to the e-mail ID given in the application. The admit card, with the exam centre, will also '
            'be sent by e-mail in due course; the advertisement says no hard copy is posted. Check your inbox and '
            'spam folder, and the ISRO and URSC websites (www.isro.gov.in, www.ursc.gov.in), regularly.\n\n'
            'Technician-B written test: 80 multiple-choice questions in 1 hour 30 minutes on the syllabus of '
            'your ITI trade, with one mark for each correct answer and 0.33 marks deducted for each wrong '
            'answer. Candidates are called for a trade skill test in the ratio of 1:5 (at least 10 candidates) '
            'based on the written test. If scores tie, a candidate with a valid NAC score gets preference.\n\n'
            'Driver written test: 100 multiple-choice questions in 2 hours in four parts: Part A on driving and '
            'motor vehicle rules (traffic rules, signs, insurance, offences and accident claims), Part B '
            'elementary English of class 8 level (15 questions), Part C arithmetic of class 10 level (15 '
            'questions) and Part D general knowledge (20 questions). One mark for each correct answer and 0.25 '
            'deducted for each wrong one. You need 50% in Part A and 50% in Parts B, C and D together to pass '
            '(25% lower for reserved categories where the post is reserved). Qualified candidates are called '
            'for a driving test in the ratio of 1:10.\n\n'
            'Skill test: held only in Bengaluru. Outstation candidates called for it get second class or sleeper '
            'train fare (or non-AC bus fare) by the shortest route on proof of travel. The skill test is '
            'qualifying, with no relaxation of marks for any category.\n\n'
            'Pay: Technician-B starts at Rs 21,700 a month basic (pay level 3) and the driver posts at Rs 19,900 '
            '(level 2), plus allowances. The posts are temporary but likely to continue.\n\n'
            'On exam day carry the admit card sent to your e-mail and an original photo ID. For the skill test, '
            'bring original certificates (ITI/NTC/NAC, driving licence and experience certificates, caste or EWS '
            'certificate); government employees need a No Objection Certificate from their employer.'
        ),
        'summary_hi': (
            'परीक्षा: इसरो यू आर राव उपग्रह केंद्र (URSC), बेंगलूरु – तकनीशियन-बी, भारी वाहन चालक-ए, हल्का वाहन चालक-ए, स्टाफ कार चालक-ए (विज्ञापन URSC:04:2026)\n'
            'CBT तिथि: 31 दिसंबर 2026 (गुरुवार)\n'
            'परीक्षा शहर व पाली: जल्द ही पंजीकृत ई-मेल पर; एडमिट कार्ड भी ई-मेल से आएगा\n'
            'तकनीशियन-बी: 80 प्रश्न, 1.5 घंटे, गलत उत्तर पर 0.33 अंक कटेंगे; स्किल टेस्ट 1:5 अनुपात में\n'
            'चालक पद: 100 प्रश्न, 2 घंटे, गलत उत्तर पर 0.25 अंक कटेंगे; ड्राइविंग टेस्ट 1:10 अनुपात में\n'
            'स्किल टेस्ट: केवल बेंगलूरु में\n'
            'वेतन: तकनीशियन-बी ₹21,700 (लेवल 3), चालक ₹19,900 (लेवल 2) मूल वेतन + भत्ते'
        ),
    },
    {
        # Source: ibps.in/index.php/clerical-cadre-xvi/ - "17 Dec 2026 Result Status of Online Preliminary
        # Examination for CRP-CSA-XVI" (login link); Notification for CRP-CSA-XVI dated 01.08.2026 (age, exam
        # pattern, penalty, tentative schedule: Main December 2026, provisional allotment March 2027);
        # Corrigendum and Annexure I updated vacancies as on 23.12.2026 (state totals summed by us: 14,353)
        'slug': 'ibps-clerk-csa-xvi-prelims-result-2026',
        'exam_name': 'IBPS Clerk (CRP CSA-XVI) Prelims Result 2026 and Mains Call Letter',
        'organization': 'ibps',
        'category': 'bank',
        'exam_year': 2026,
        'result_date': datetime.date(2026, 12, 17),
        'total_posts': 14353,
        'result_pdf_link': 'https://www.ibps.in/index.php/clerical-cadre-xvi/',
        'meta_description': (
            'IBPS Clerk CSA-XVI: prelims result 17 Dec, Mains call letter 19 Dec, scores 23 Dec 2026. Mains pattern '
            'and about 14,353 vacancies.'
        ),
        'description': (
            'The Institute of Banking Personnel Selection (IBPS) published the result of the online preliminary '
            'examination of CRP CSA-XVI, its common recruitment of Customer Service Associates (clerks) for the '
            'public sector banks for the vacancy year 2027-28, on 17 December 2026. The result is shown as a '
            'result status: log in through the link "Result Status of Online Preliminary Examination for '
            'CRP-CSA-XVI" on the CRP CSA-XVI page of ibps.in with your registration details, and the page tells '
            'you whether you are shortlisted for the Main examination.\n\n'
            'Update, 19 December 2026: IBPS has released the Online Main Exam Call Letter for CRP CSA-XVI, with the '
            'Information Handout for the Main exam in English and Hindi, on the same CRP CSA-XVI page. If you were '
            'shortlisted, log in there to download the call letter; your Main exam date, time and venue are printed '
            'on it. The notification of 1 August 2026 had given December 2026 for the Main exam, and provisional '
            'allotment to banks is planned for March 2027.\n\n'
            'Question languages: according to the handout, General English is in English only, and the other three '
            'tests are in English plus the languages listed for the state or UT you applied for. For example, Bihar, '
            'Delhi, Haryana, Madhya Pradesh, Rajasthan and Uttarakhand get English and Hindi; Uttar Pradesh gets '
            'English, Hindi and Urdu; Maharashtra English, Hindi, Marathi and Konkani; West Bengal English, Hindi '
            'and Bengali. If the English and translated versions differ, the English version counts.\n\n'
            'Main exam pattern (160 questions, 200 marks, 2 hours 5 minutes, each test separately timed): '
            'General/Financial Awareness 40 questions, 50 marks, 20 minutes; General English 40 questions, 40 '
            'marks, 35 minutes; Reasoning Ability 40 questions, 60 marks, 35 minutes; Quantitative Aptitude 40 '
            'questions, 50 marks, 35 minutes. A quarter of the marks of a question is deducted for each wrong '
            'answer; a blank answer loses nothing. You need a minimum score in each test and in total, and the '
            'cut-offs are fixed state by state according to the vacancies.\n\n'
            'Only the Main exam counts for merit: the prelims (English 30, Numerical Ability 35 and Reasoning 35 '
            'questions, 100 marks in one hour) is qualifying, and final merit and allotment are based on the '
            'marks of the Main examination alone, on merit-cum-preference. IBPS says Main scores will not be '
            'shared before provisional allotment is complete. Candidates must also be proficient in the official '
            'language of the state they applied for; the allotted bank can hold a local language test.\n\n'
            'Earlier vacancies: on 29 September 2026 IBPS listed about 11,663 posts, without Union Bank of India. '
            'The 23 December update, described below, replaced that list.\n\n'
            'Update, 23 December 2026: IBPS has released the Scores of the Online Preliminary Examination for CRP '
            'CSA-XVI; log in from the CRP CSA-XVI page to see yours. The prelims is qualifying only, so these scores '
            'do not count in the final merit.\n\n'
            'Vacancies raised, 23 December 2026: in a corrigendum IBPS updated Annexure I, so the indicative '
            'vacancies are now higher than in the 29 September list. Adding up the state and UT totals in the new '
            'Annexure I gives about 14,353 posts, and Union Bank of India now reports numbers. The largest are '
            'Uttar Pradesh 2,299, Karnataka 1,649, Maharashtra 1,303, West Bengal 1,121, Gujarat 957, Madhya '
            'Pradesh 836, Tamil Nadu 754, Bihar 655, Punjab 554, Rajasthan 517, Delhi 453, Odisha 441 and Haryana '
            '235; Uttarakhand has 168. IBPS says the numbers are indicative and provisional allotment will follow '
            'the actual vacancies the banks report; all other terms of the 1 August notification are unchanged.\n\n'
            'Eligibility reminder: age 20 to 28 years on 1 August 2026 (born between 2 August 1998 and 1 August '
            '2006), with the usual relaxation for reserved categories, and a graduate degree.'
        ),
        'summary_hi': (
            'परीक्षा: IBPS क्लर्क (CRP CSA-XVI), सार्वजनिक क्षेत्र के बैंकों में ग्राहक सेवा सहयोगी, रिक्ति वर्ष 2027-28\n'
            'परिणाम: प्रारंभिक परीक्षा का रिजल्ट स्टेटस 17 दिसंबर 2026 को जारी\n'
            'कैसे देखें: ibps.in पर CRP CSA-XVI पेज के "Result Status" लिंक से अपने रजिस्ट्रेशन विवरण डालकर\n'
            'मुख्य परीक्षा कॉल लेटर: 19 दिसंबर 2026 को जारी; परीक्षा की तिथि, समय और केंद्र कॉल लेटर पर छपे हैं\n'
            'भाषा: सामान्य अंग्रेज़ी केवल अंग्रेज़ी में; बाकी परीक्षण अंग्रेज़ी और राज्य की भाषा में (जैसे बिहार, राजस्थान: अंग्रेज़ी और हिंदी)\n'
            'मुख्य परीक्षा पैटर्न: 160 प्रश्न, 200 अंक, 2 घंटे 5 मिनट; गलत उत्तर पर 1/4 अंक कटेंगे\n'
            'मेरिट: केवल मुख्य परीक्षा के अंकों से; प्रारंभिक परीक्षा केवल क्वालिफाइंग\n'
            'प्रारंभिक परीक्षा के स्कोर: 23 दिसंबर 2026 को जारी (लॉगिन से देखें)\n'
            'रिक्तियाँ: 23 दिसंबर 2026 की संशोधित सूची में लगभग 14,353 (हमारी गिनती); उत्तर प्रदेश 2,299, बिहार 655, राजस्थान 517, मध्य प्रदेश 836'
        ),
    },
    {
        # Source: rpsc.rajasthan.gov.in - Press Note dated 16-12-2026 on exam district information and admit card for
        # Assistant Prosecution Officer Comp. (Mains) Exam 2026 (Home Dept, Prosecution): Paper I Law 27-12-2026
        # 10 am-1 pm, Paper II Language 3:30-5:30 pm; district info on SSO portal from 20-12-2026; admit card
        # 24-12-2026; entry closes 60 minutes before each session
        'slug': 'rpsc-apo-mains-2026-exam-date',
        'exam_name': 'RPSC APO Mains Exam Date 2026: 27 December, Admit Card on 24 December',
        'organization': 'rpsc',
        'category': 'state-psc',
        'exam_year': 2026,
        'result_date': datetime.date(2026, 12, 16),
        'total_posts': None,
        'result_pdf_link': 'https://rpsc.rajasthan.gov.in',
        'meta_description': (
            'RPSC Assistant Prosecution Officer Mains 2026 on 27 Dec: Law paper 10 am, Language paper 3:30 pm. '
            'Exam district from 20 Dec, admit card 24 Dec.'
        ),
        'description': (
            'The Rajasthan Public Service Commission (RPSC), Ajmer, will hold the main examination of the Assistant '
            'Prosecution Officer Competitive Examination 2026 (Home Department, Prosecution) on Sunday 27 December '
            '2026, according to its press note of 16 December 2026.\n\n'
            'Timetable: Paper I (Law) from 10:00 am to 1:00 pm, and Paper II (Language) from 3:30 pm to 5:30 pm, on '
            'the same day.\n\n'
            'Exam district and admit card: candidates can see the exam district allotted to them from 20 December '
            '2026 by logging in to the SSO portal (sso.rajasthan.gov.in). Admit cards will be uploaded on 24 '
            'December 2026 on the RPSC website and the SSO portal.\n\n'
            'Reporting: entry to the exam centre closes 60 minutes before each session starts, so for Paper I you '
            'must be inside by 9:00 am and for Paper II by 2:30 pm. Carry the admit card and an original photo '
            'identity card, and read the instructions printed on the admit card.'
        ),
        'summary_hi': (
            'परीक्षा: RPSC सहायक अभियोजन अधिकारी (APO) प्रतियोगी (मुख्य) परीक्षा 2026, गृह विभाग (अभियोजन)\n'
            'तिथि: 27 दिसंबर 2026\n'
            'समय: प्रश्न-पत्र I (विधि) सुबह 10 से 1 बजे; प्रश्न-पत्र II (भाषा) दोपहर 3:30 से 5:30 बजे\n'
            'परीक्षा जिला: 20 दिसंबर 2026 से SSO पोर्टल पर\n'
            'प्रवेश-पत्र: 24 दिसंबर 2026 को RPSC वेबसाइट और SSO पोर्टल पर\n'
            'प्रवेश: हर सत्र शुरू होने से 60 मिनट पहले तक ही'
        ),
    },
    {
        # Source: rpsc.rajasthan.gov.in - Press Note dated 06-12-2026 on online objections to the model answer key of
        # Raj. State and Sub. Services Comb. Comp. (Pre.) Exam 2026 (GK and GS), held 06-12-2026: objections
        # 07-12-2026 to 09-12-2026 midnight on the Recruitment Portal via SSO, Rs 100 per question plus service
        # charge, with proof from standard books, only once; helpline recruitmenthelpdesk@rajasthan.gov.in
        'slug': 'rpsc-ras-pre-2026-answer-key',
        'superseded_by': 'rpsc-ras-pre-2026-result',
        'exam_name': 'RPSC RAS Pre 2026 Answer Key: Objection Window Closed',
        'organization': 'rpsc',
        'category': 'state-psc',
        'exam_year': 2026,
        'result_date': datetime.date(2026, 12, 6),
        'total_posts': None,
        'result_pdf_link': 'https://rpsc.rajasthan.gov.in',
        'meta_description': (
            'RPSC RAS/RTS Pre 2026 (6 Dec) model answer key: objections ran 7 to 9 Dec at Rs 100 per question. '
            'What happens next.'
        ),
        'description': (
            'The Rajasthan Public Service Commission (RPSC) held the Rajasthan State and Subordinate Services '
            'Combined Competitive (Preliminary) Examination 2026, the RAS/RTS prelims, on 6 December 2026 and put the '
            'model answer key of the General Knowledge and General Science paper on its website the same day, along '
            'with the question paper.\n\n'
            'Objections (now closed): candidates could object online from 7 December to midnight on 9 December 2026, '
            'by logging in to the SSO portal, choosing the Recruitment Portal and using the "Question Objection" '
            'link. The fee was Rs 100 per question plus service charge, payable at an e-Mitra kiosk or through the '
            'portal\'s payment gateway, and not refundable. Objections had to follow the question order of the '
            'model question paper on the website and be backed by proof from standard, authentic books; objections '
            'without proof, sent any other way, or by people who did not take the exam were not to be considered, '
            'and each candidate could object only once.\n\n'
            'What next: after deciding the objections, RPSC publishes the final answer key and then the prelims '
            'result. Watch the RPSC website (rpsc.rajasthan.gov.in) for both.'
        ),
        'summary_hi': (
            'परीक्षा: राजस्थान राज्य एवं अधीनस्थ सेवाएं संयुक्त प्रतियोगी (प्रारंभिक) परीक्षा 2026 (RAS/RTS प्री), 6 दिसंबर 2026\n'
            'मॉडल उत्तर कुंजी: 6 दिसंबर 2026 को RPSC वेबसाइट पर, प्रश्न-पत्र सहित\n'
            'आपत्ति: 7 से 9 दिसंबर 2026 रात 12 बजे तक थी (अब बंद); SSO पोर्टल के Recruitment Portal से\n'
            'शुल्क: प्रति प्रश्न ₹100 + सेवा शुल्क; मानक पुस्तकों का प्रमाण जरूरी था\n'
            'आगे: आपत्तियों के निस्तारण के बाद अंतिम उत्तर कुंजी और प्री परिणाम RPSC वेबसाइट पर'
        ),
    },
    {
        # Source: bseh.org.in - Circular 25 (press note, 18.11.2026): HTET-2026 on 26.12.2026 (Sat) and 27.12.2026
        # (Sun), apply 18.11-27.11.2026, correction 28-29.11 (no change of level, category, home state, PH later),
        # one registration may cover several levels, more than one registration cancels; Circular 26 (25.11.2026):
        # same exam dates, fee by 27.11; Circular 27 (16.12.2026): candidates with more than one application for the
        # same level must email the proforma to assplexam@bseh.org.in by 18.12.2026 or both applications are
        # cancelled; Circular 28 (16.12.2026): Special HTET-2027 only for in-service teachers of Haryana govt
        # schools, exam 10.01.2027 (Sun), apply 18.12-21.12.2026 23:59, correction till 22.12.2026 23:59.
        'slug': 'htet-2026-exam-date-special-htet-2027',
        'exam_name': 'HTET 2026 Exam Date: 26 and 27 December; Special HTET for Govt Teachers on 10 January 2027',
        'organization': 'bseh',
        'category': 'teaching',
        'exam_year': 2026,
        'result_date': datetime.date(2026, 12, 16),
        'total_posts': None,
        'result_pdf_link': 'https://bseh.org.in',
        'meta_description': (
            'HTET 2026 is on 26-27 Dec. Special HTET for in-service Haryana '
            'govt teachers on 10 Jan 2027: applications reopened 25-26 Dec.'
        ),
        'description': (
            'The Board of School Education Haryana (BSEH), Bhiwani, conducts the Haryana Teacher Eligibility Test '
            '(HTET). Its circulars give the following dates.\n\n'
            'HTET 2026: the exam will be held on Saturday 26 December and Sunday 27 December 2026. Online applications '
            'ran from 18 to 27 November 2026, and details could be corrected on 28 and 29 November. The level, '
            'category, home state and disability option cannot be changed after applying.\n\n'
            'Duplicate applications (circular of 16 December 2026): one registration can cover more than one level, '
            'but some candidates registered more than once for the same level. Their list is on the BSEH website. '
            'Anyone named in it must fill the proforma given on the website and email it to the Board by 18 December '
            '2026. If no reply reaches the Board by then, both applications will be cancelled.\n\n'
            'Special HTET January 2027 (circular of 16 December 2026): a separate test only for in-service teachers '
            'working in government schools of Haryana, held under the direction of the Directorate of Secondary '
            'Education. The exam is on Sunday 10 January 2027. Apply online on bseh.org.in from 18 December to 21 '
            'December 2026 (11:59 pm). Details can be corrected online until 22 December 2026 (11:59 pm); no '
            'requests are accepted after that. Other candidates cannot apply for this special test.\n\n'
            'Update, 24 December 2026 (circular 31): the Board has reopened applications for the Special HTET 2027. '
            'Eligible teachers who missed the 21 December deadline can apply online from 25 December to 26 December '
            '2026, until 11:59 pm. The exam date, Sunday 10 January 2027, is unchanged.\n\n'
            'What next: the Board will announce the admit cards for HTET 2026 on bseh.org.in before the exam. Check '
            'the information bulletin on the website for the levels, subjects and rules.'
        ),
        'summary_hi': (
            'परीक्षा: हरियाणा अध्यापक पात्रता परीक्षा (HTET) 2026, हरियाणा विद्यालय शिक्षा बोर्ड, भिवानी\n'
            'तिथि: 26 दिसंबर (शनिवार) और 27 दिसंबर 2026 (रविवार)\n'
            'एक ही लेवल के लिए दो बार आवेदन करने वाले: सूची bseh.org.in पर; प्रोफार्मा 18 दिसंबर 2026 तक ई-मेल करें, नहीं तो दोनों आवेदन रद्द\n'
            'स्पेशल HTET 2027: केवल हरियाणा के सरकारी स्कूलों में कार्यरत शिक्षकों के लिए; परीक्षा 10 जनवरी 2027\n'
            'स्पेशल HTET आवेदन: फिर से खुले – 25 और 26 दिसंबर 2026 (रात 11:59 तक), सर्कुलर 31 दिनांक 24 दिसंबर 2026\n'
            'प्रवेश-पत्र: बोर्ड की वेबसाइट पर परीक्षा से पहले'
        ),
    },
    {
        # Source: sebexam.org - "Teacher Eligibility Test-I (TET-I)-2027 Notification", State Examination Board,
        # Gujarat, Gandhinagar, dated 07.12.2026 (10-page scan, Gujarati): online registration 15.12.2026 (14:00) to
        # 25.12.2026 (23:59) on ojas.gujarat.gov.in after OTR, fee by net banking 15.12-26.12.2026, tentative exam
        # 14.02.2027; HSC + 2-yr PTC/D.El.Ed or 4-yr B.El.Ed or 2-yr Diploma in Education (Special Education); final
        # year D.El.Ed may apply (Education Dept letter ED/0250/12/2026 of 05.12.2026); 150 MCQ, 150 marks, 120 min,
        # no negative marking, 5 parts of 30; media Gujarati, English, Hindi; fee Rs 250 (SC, ST, SEBC, PH, EWS),
        # Rs 350 (General) + service charge; pass 60% (90) General, 55% (82) SC/ST/SEBC/PH and EWS; any number of
        # attempts; helpline 1800 233 7963.
        'slug': 'gujarat-tet-1-2027-exam-date-apply',
        'exam_name': 'Gujarat TET-I 2027 Exam Date: 14 February 2027, Apply by 25 December',
        'organization': 'seb-gujarat',
        'category': 'teaching',
        'exam_year': 2027,
        'result_date': datetime.date(2026, 12, 7),
        'total_posts': None,
        'result_pdf_link': 'https://www.sebexam.org',
        'meta_description': (
            'Gujarat TET-I 2027 for Class 1-5 teachers: apply on OJAS till 25 Dec 2026, exam 14 Feb 2027. Fee, '
            'eligibility, pattern and pass marks.'
        ),
        'description': (
            'The State Examination Board (SEB), Gujarat, Gandhinagar, has issued the notification for the Teacher '
            'Eligibility Test-I (TET-I) 2027, dated 7 December 2026. TET-I is the qualifying test for primary teachers '
            '(Vidya Sahayak) for Classes 1 to 5 in district and municipal primary schools of Gujarat.\n\n'
            'Dates: online applications run from 15 December 2026 (2:00 pm) to 25 December 2026 (11:59 pm) on '
            'ojas.gujarat.gov.in. The fee can be paid by net banking from 15 to 26 December 2026. The exam is '
            'expected on 14 February 2027.\n\n'
            'Who can apply: at least HSC (Class 12) pass, plus one of these: a two-year PTC or D.El.Ed, a four-year '
            'B.El.Ed degree, or a two-year Diploma in Education (Special Education). Students in the final year of '
            'D.El.Ed can also apply, but only those who have passed and hold the marksheet at the time of '
            'recruitment will be considered. The recruitment committee checks eligibility, and its decision is '
            'final.\n\n'
            'How to apply: you must first complete One Time Registration (OTR) on OJAS. Fill the form in English. '
            'Name, surname, date of birth and category cannot be corrected later, so check them before you submit. '
            'Choose one medium only: the paper is set in Gujarati, English and Hindi, and you get the paper in the '
            'medium of your form.\n\n'
            'Fee: Rs 250 for SC, ST, SEBC, persons with disabilities and EWS candidates; Rs 350 for General '
            'candidates. A service charge is extra and the fee is not refunded.\n\n'
            'Exam pattern: one paper of 150 multiple-choice questions for 150 marks in 120 minutes, with no negative '
            'marking. It has five parts of 30 questions each: child development and pedagogy; Gujarati (language I); '
            'English (language II); mathematics; and environment, general knowledge, reasoning and current trends in '
            'education. The subject questions follow the Class 1 to 5 syllabus, at a difficulty up to Class 10.\n\n'
            'Pass marks: General candidates need at least 60% (90 marks); SC, ST, SEBC, candidates with disabilities '
            'and EWS candidates need at least 55% (82 marks). Only those who pass get a certificate with marks. There '
            'is no limit on attempts, and you can take the test again to improve your score.\n\n'
            'Note: passing TET-I makes you eligible for appointment as a primary teacher; it does not give a right to '
            'a job. For questions, the Board\'s toll-free helpline is 1800 233 7963 on office working days.'
        ),
        'summary_hi': (
            'परीक्षा: शिक्षक योग्यता कसौटी-I (TET-I) 2027, राज्य परीक्षा बोर्ड, गुजरात (कक्षा 1 से 5 के शिक्षक)\n'
            'आवेदन: 15 दिसंबर (दोपहर 2 बजे) से 25 दिसंबर 2026 (रात 11:59) तक ojas.gujarat.gov.in पर, पहले OTR जरूरी\n'
            'शुल्क: SC, ST, SEBC, दिव्यांग, EWS ₹250; सामान्य ₹350 (+ सेवा शुल्क); नेट बैंकिंग से 26 दिसंबर तक\n'
            'परीक्षा: 14 फरवरी 2027 (संभावित); 150 प्रश्न, 150 अंक, 120 मिनट, नकारात्मक अंकन नहीं\n'
            'योग्यता: 12वीं पास + PTC/D.El.Ed या B.El.Ed या विशेष शिक्षा डिप्लोमा; D.El.Ed अंतिम वर्ष वाले भी\n'
            'माध्यम: गुजराती, अंग्रेज़ी या हिंदी, कोई एक\n'
            'पास अंक: सामान्य 60% (90 अंक); SC, ST, SEBC, दिव्यांग, EWS 55% (82 अंक)'
        ),
    },
    {
        # Source: mppsc.mp.gov.in - "Provisional Answer Key - Law Officer Exam 2026, Dated 15/12/2026": notice
        # No. 1392/69/2011/P-9, Indore, 15.12.2026, signed by the Controller of Examinations: exam under Advt
        # 14/2026 dated 04.11.2026 held on 13.12.2026 in one session; objections online with the prescribed fee
        # and references (book, author, page, year, edition) within 5 days of the link opening; no letters;
        # combined key for sets A-D, Part A General Studies and Part B Law, questions 1-150
        'slug': 'mppsc-law-officer-2026-answer-key',
        'exam_name': 'MPPSC Law Officer 2026 Answer Key: Provisional Key Out, Objections Online',
        'organization': 'mppsc',
        'category': 'state-psc',
        'exam_year': 2026,
        'result_date': datetime.date(2026, 12, 15),
        'total_posts': None,
        'result_pdf_link': 'https://mppsc.mp.gov.in',
        'meta_description': (
            'MPPSC Law Officer 2026 provisional answer key (exam 13 Dec, Advt 14/2026) for sets A to D. Objections '
            'online within 5 days, with references.'
        ),
        'description': (
            'The Madhya Pradesh Public Service Commission (MPPSC), Indore, has published the provisional answer key '
            'of the Law Officer Examination 2026, by a notice dated 15 December 2026. The exam was held on 13 '
            'December 2026 in a single session, under Advertisement No. 14/2026 dated 4 November 2026.\n\n'
            'What the key covers: one combined key for all four question booklet sets (A, B, C and D), for Part A '
            '(General Studies) and Part B (Law), questions 1 to 150. Find your set on your copy of the question '
            'paper, then read the answer in that set\'s column.\n\n'
            'Objections: if you think an answer or a question is wrong, file an objection online on '
            'mppsc.mp.gov.in within 5 days from the date the link opens, and pay the fee fixed for it. Each '
            'objection must give proof: the name of the reference book, its author, the page, the year of '
            'publication and the edition, with the document attached. Objections after the 5 days, and objections '
            'sent by letter, are not accepted.\n\n'
            'What next: the Commission will decide the objections and then publish the final answer key and the '
            'result. Watch the MPPSC website for both.'
        ),
        'summary_hi': (
            'परीक्षा: विधि अधिकारी परीक्षा 2026, मध्यप्रदेश लोक सेवा आयोग, इंदौर (विज्ञापन 14/2026, दिनांक 4 नवंबर 2026)\n'
            'परीक्षा तिथि: 13 दिसंबर 2026, एक सत्र\n'
            'प्रावधिक उत्तर कुंजी: 15 दिसंबर 2026; सेट A, B, C, D की संयुक्त कुंजी (खंड अ सामान्य अध्ययन, खंड ब विधि)\n'
            'आपत्ति: लिंक खुलने से 5 दिन के भीतर mppsc.mp.gov.in पर ऑनलाइन, निर्धारित शुल्क के साथ\n'
            'प्रमाण: संदर्भ ग्रंथ का नाम, लेखक, पृष्ठ, प्रकाशन वर्ष, संस्करण और दस्तावेज़ लगाना जरूरी; पत्र से आपत्ति मान्य नहीं\n'
            'आगे: आपत्तियों के बाद अंतिम उत्तर कुंजी और परिणाम आयोग की वेबसाइट पर'
        ),
    },
    {
        # Source: cisfrectt.cisf.gov.in - "Announcement of CBE Date" (DIG Rectt, 04.12.2026: CBE tentatively 26.12.2026),
        # "Information for City of Examination, Date & Shift Timing" (AIG Rectt, 15.12.2026), syllabus notice dated
        # 04.11.2026, and the Notice for Recruitment of Para Medical Staff in CISF - 2026 (online 08.06.2026 to
        # 07.07.2026; vacancies para 3, age para 5.1, qualifications para 5.2, physical standards para 5.3, fee para 9,
        # admit card para 10, written exam para 11, final list para 14)
        'slug': 'cisf-paramedical-staff-2026-cbe-date-exam-city',
        'exam_name': 'CISF Paramedical Staff 2026 Exam Date: CBE on 26 December, Exam City Slip Out',
        'organization': 'cisf',
        'category': 'police',
        'exam_year': 2026,
        'result_date': datetime.date(2026, 12, 15),
        'total_posts': 24,
        'result_pdf_link': 'https://cisfrectt.cisf.gov.in/',
        'meta_description': (
            'CISF ASI Pharmacist, Lab and X-Ray Technician 2026: CBE on 26 Dec. How to see your exam city, and the '
            '100-mark pattern.'
        ),
        'description': (
            'The Central Industrial Security Force (CISF) will hold the Computer Based Examination (CBE) for its '
            'Recruitment of Paramedical Staff 2026 on 26 December 2026, across the country. CISF announced this date '
            'as tentative in a notice of 4 December 2026, so keep checking cisfrectt.cisf.gov.in for any change.\n\n'
            'Exam city out (15 December 2026): a new tab, "City Details for Computer Based Examination (CBE) for '
            'Recruitment of Paramedical Staff in CISF", is now on the CISF recruitment website. After logging in, '
            'click "Allocated Test City" to see your exam city, date and shift. This is not the admit card.\n\n'
            'First login: use your Registration ID, and your date of birth written as DDMMYYYY as the password (for '
            'a birth date of 15 April 1991 that is 15041991). You must then create a new password and log in again '
            'with it. Keep this new password safe, because CISF says you will need it to download the admit card '
            'and to see the answer key.\n\n'
            'Posts: 24 posts of Assistant Sub-Inspector (ASI), in Pay Level 5 (Rs 29,200 to 92,300): ASI '
            '(Pharmacist) 18, ASI (Lab Technician) 5 and ASI (X-Ray Technician) 1. Of these, 2 are for '
            'ex-servicemen. Applications ran from 8 June to 7 July 2026, and the age limit was 18 to 28 years on 7 '
            'July 2026, with the usual relaxation for reserved categories.\n\n'
            'Exam pattern: one objective paper of 100 marks in two hours, in Hindi and English, with no negative '
            'marking. For every post it has General Intelligence and Reasoning 10 marks, General Awareness 10, '
            'English Comprehension 10 and the trade subject 70. Trade topics: Pharmacist - pharmacology and '
            'toxicology, pharmaceutics, pharmacognosy, pharmaceutical chemistry, biochemistry and clinical '
            'pathology, community pharmacy, anatomy and physiology, pharmaceutical jurisprudence, drug store '
            'management and hospital pharmacy. Lab Technician - anatomy and physiology, lab instruments, clinical '
            'haematology, biochemistry and microbiology, and examination of body fluids. X-Ray Technician - anatomy '
            'and physiology, computers in radiography, medical ethics, radiation physics, X-ray machines, image '
            'processing, positioning, modern imaging, contrast procedures, quality control and radiation safety. If '
            'the exam runs in more than one shift, marks are normalised.\n\n'
            'After the exam: CISF will put tentative answer keys on its website, and you can object online within '
            'the time given. About five times as many candidates as vacancies will be called for the Physical '
            'Standard Test, documents, Basic Vocational Aptitude Test (BVAT) and medical examination. Minimum height '
            'is 170 cm for men and 157 cm for women (162.5 cm and 154 cm for Scheduled Tribe candidates, with other '
            'relaxations listed in the notice), and men need a chest of 80 to 85 cm. The final list is drawn '
            'category-wise on the written exam marks alone.'
        ),
        'summary_hi': (
            'भर्ती: CISF पैरामेडिकल स्टाफ भर्ती 2026, कुल 24 पद (ASI फार्मासिस्ट 18, लैब टेक्नीशियन 5, एक्स-रे टेक्नीशियन 1)\n'
            'वेतन: लेवल 5 (29,200 से 92,300 रुपये)\n'
            'कंप्यूटर आधारित परीक्षा: 26 दिसंबर 2026 (संभावित)\n'
            'परीक्षा शहर: 15 दिसंबर 2026 से cisfrectt.cisf.gov.in पर लॉगिन करके "Allocated Test City" में देखें\n'
            'पहला लॉगिन: रजिस्ट्रेशन आईडी और जन्मतिथि (DDMMYYYY) से, फिर नया पासवर्ड बनाएं; यही पासवर्ड एडमिट कार्ड के लिए चाहिए\n'
            'परीक्षा पैटर्न: 100 अंक, 2 घंटे, हिंदी और अंग्रेज़ी में; कोई नकारात्मक अंकन नहीं\n'
            'विषय: तर्कशक्ति 10, सामान्य जागरूकता 10, अंग्रेज़ी 10, ट्रेड विषय 70 अंक\n'
            'आगे: पदों के लगभग पांच गुना अभ्यर्थी शारीरिक मानक, दस्तावेज़, BVAT और मेडिकल के लिए बुलाए जाएंगे'
        ),
    },
    {
        # Source: cwceportal.com/careers - Advertisement No CWC/I-Manpower/DR/Rectt/2026/01 dated 17.10.2026 (Table-A,
        # page 1-2), notice of 26.10.2026, Information Handout (English) for the online examination, and the IBPS
        # call letter page linked from it (download 12.12.2026 to 31.12.2026)
        'slug': 'cwc-call-letter-2026-am-je-exam',
        'exam_name': 'CWC Admit Card 2026: Assistant Manager and Junior Executive Call Letter Out',
        'organization': 'cwc',
        'category': '',
        'exam_year': 2026,
        'result_date': datetime.date(2026, 12, 12),
        'total_posts': 327,
        'result_pdf_link': 'https://cwceportal.com/careers',
        'meta_description': (
            'CWC call letter for 327 Assistant Manager and Junior Executive posts: download by 31 Dec. Exam pattern '
            'and what to carry.'
        ),
        'description': (
            'The Central Warehousing Corporation (CWC) has put up the call letters for the online examination under '
            'its Advertisement No CWC/I-Manpower/DR/Rectt/2026/01 of 17 October 2026. Call letters can be downloaded '
            'from 12 December to 31 December 2026, through the "Call letter download" links on the careers page of '
            'cwceportal.com. Log in with your registration number (or roll number) and your password or date of '
            'birth. The exam date, time and venue are printed on the call letter, so download it early and read it '
            'carefully. Applications for this recruitment closed on 15 November 2026.\n\n'
            'Posts (327 in all): Assistant Manager (General) 70, Assistant Manager (Technical) 60, Assistant Manager '
            '(Finance) 10, Assistant Manager (Engineering-Civil) 22, Assistant Manager (Engineering-Electrical) 5, '
            'Assistant Manager (Engineering-Mechanical) 4, Junior Executive (General) 78 and Junior Executive '
            '(Technical) 78. Assistant Managers are in the E-1 scale of Rs 40,000 to 1,40,000 and Junior Executives in '
            'the S-V scale of Rs 29,000 to 93,000. The age limit for every post was 18 to 28 years on 15 November '
            '2026, with relaxation for reserved categories.\n\n'
            'Exam pattern: every post has an objective test of 200 questions for 200 marks in 2 hours 30 minutes, '
            'followed by a descriptive test of 2 questions for 30 marks in 30 minutes. Each wrong objective answer '
            'costs one quarter of the marks for that question. Assistant Manager (General): Reasoning and Computer '
            'Aptitude 60, English 40, Data Interpretation and Quantitative Aptitude 60, General Awareness 40. '
            'Assistant Manager (Technical, Finance and Engineering): professional knowledge 60, General Awareness 40, '
            'English 40, Reasoning 30, Data Interpretation and Quantitative Aptitude 30; you need at least 40 percent '
            '(35 percent for reserved categories) in the professional knowledge part. Junior Executive (General and '
            'Technical): Reasoning, Data Interpretation and Quantitative Aptitude, General Awareness and English, 50 '
            'marks each. In the descriptive test the minimum is also 40 percent (35 percent for reserved '
            'categories). Expect to spend about four hours at the venue.\n\n'
            'On exam day: carry the printed call letter with your photograph pasted on it, and an original photo '
            'identity proof with a photocopy, as the information handout explains. Reach the venue at the reporting '
            'time on the call letter, since late entry is not allowed.'
        ),
        'summary_hi': (
            'भर्ती: केंद्रीय भंडारण निगम (CWC), विज्ञापन CWC/I-Manpower/DR/Rectt/2026/01, कुल 327 पद\n'
            'पद: असिस्टेंट मैनेजर (जनरल 70, टेक्निकल 60, फाइनेंस 10, सिविल 22, इलेक्ट्रिकल 5, मैकेनिकल 4), जूनियर एग्जीक्यूटिव (जनरल 78, टेक्निकल 78)\n'
            'कॉल लेटर: 12 से 31 दिसंबर 2026 तक cwceportal.com के करियर पेज से डाउनलोड करें\n'
            'परीक्षा तिथि, समय और केंद्र: कॉल लेटर पर छपे होंगे\n'
            'परीक्षा पैटर्न: 200 प्रश्न, 200 अंक, ढाई घंटे; फिर 30 अंक की वर्णनात्मक परीक्षा, 30 मिनट\n'
            'नकारात्मक अंकन: हर गलत उत्तर पर उस प्रश्न के एक-चौथाई अंक कटेंगे\n'
            'साथ लाएं: फोटो लगा कॉल लेटर और मूल फोटो पहचान पत्र व उसकी फोटोकॉपी'
        ),
    },
    {
        # Source: upsc.gov.in Examination Final Results - press note FR_ESME_2026_Eng_17122026.pdf dated 17.12.2026
        # (paras 2 to 7, merit lists on pages 4 to 13)
        'slug': 'upsc-ese-2026-final-result',
        'exam_name': 'UPSC ESE 2026 Final Result: 469 Candidates Recommended (Engineering Services)',
        'organization': 'upsc',
        'category': 'engineering',
        'exam_year': 2026,
        'result_date': datetime.date(2026, 12, 17),
        'total_posts': 540,
        'result_pdf_link': 'https://www.upsc.gov.in/uploads/2026/12/FR_ESME_2026_Eng_17122026.pdf',
        'meta_description': (
            'UPSC Engineering Services 2026 final result: 469 recommended in Civil, Mechanical, Electrical and E&T. '
            'Branch-wise numbers.'
        ),
        'description': (
            'The Union Public Service Commission (UPSC) declared the final result of the Engineering Services '
            'Examination (ESE) 2026 on 17 December 2026. The list is based on the written (Main) examination held '
            'in June 2026 and the personality test interviews held in September and October 2026. The result PDF '
            'gives the roll numbers and names of recommended candidates in order of merit, branch by branch, and a '
            'Hindi version is also on the UPSC website.\n\n'
            'Candidates recommended (469 in all): Civil Engineering 216, Mechanical Engineering 84, Electrical '
            'Engineering 64 and Electronics and Telecommunication Engineering 105. Category-wise, the total is '
            'General 157, EWS 46, OBC 149, SC 80 and ST 37, and it includes 23 candidates with benchmark '
            'disabilities.\n\n'
            'Vacancies reported by the government: 540 Group A and Group B posts (Civil 257, Mechanical 89, '
            'Electrical 73 and Electronics and Telecommunication 121). Fewer candidates were recommended than the '
            'number of vacancies, so UPSC is keeping a reserve list of 128 candidates (Civil 76, Mechanical 10, '
            'Electrical 14 and Electronics and Telecommunication 28) under Rule 13 of the ESE Rules 2026.\n\n'
            'Provisional candidature: for 117 recommended candidates, listed by roll number in the press note, the '
            'candidature is provisional. Services and posts will be allotted by rank and by the preferences the '
            'candidates gave, and appointments depend on the vacancies actually available.\n\n'
            'Marks: UPSC says the marks of candidates are likely to be put on its website within fifteen days of '
            'the result. For questions about the result, the UPSC call centre is on 011-40303444 and 011-24041001, '
            'from 9 am to 8 pm.'
        ),
        'summary_hi': (
            'परिणाम: UPSC इंजीनियरिंग सेवा परीक्षा (ESE) 2026 का अंतिम परिणाम 17 दिसंबर 2026 को जारी\n'
            'अनुशंसित उम्मीदवार: कुल 469 (सिविल 216, मैकेनिकल 84, इलेक्ट्रिकल 64, इलेक्ट्रॉनिक्स एवं दूरसंचार 105)\n'
            'वर्गवार: सामान्य 157, EWS 46, OBC 149, SC 80, ST 37\n'
            'सरकार द्वारा बताई गई रिक्तियां: 540 (ग्रुप A और B)\n'
            'आरक्षित सूची: 128 उम्मीदवार\n'
            '117 उम्मीदवारों की उम्मीदवारी अस्थायी (प्रोविजनल) है\n'
            'अंक: परिणाम के लगभग 15 दिन के भीतर UPSC वेबसाइट पर'
        ),
    },
    {
        # Source: ossc.gov.in What's New, 14.12.2026 - Notification No.IIE-(Conf.)-13/2026-120(C)/OSSC dated 14.12.2026
        # (Final_CGLRE-2025_Result.pdf, 98 pages): merit list of 1578 candidates (pages 1-94) and last selection marks
        # of 51 posts (pages 94-97); Advt No.5751/OSSC dt 12.12.2025, Addendum & Corrigendum No.328/OSSC dt 29.01.2026
        'slug': 'ossc-cgl-2025-final-result',
        'exam_name': 'OSSC CGL 2025 Final Result: 1,578 Candidates Recommended, with Cut-off Marks',
        'organization': 'ossc',
        'category': 'state-psc',
        'exam_year': 2025,
        'result_date': datetime.date(2026, 12, 14),
        'total_posts': 1578,
        'result_pdf_link': 'https://www.ossc.gov.in/Pages/View_Content.aspx?id=8ucZZ0qxTEidPUFJsbJ1Eg==',
        'meta_description': (
            'OSSC Combined Graduate Level 2025 final result: 1,578 recommended for Group B and C posts. Cut-off marks '
            'and next steps.'
        ),
        'description': (
            'The Odisha Staff Selection Commission (OSSC) published the final result of the Combined Graduate Level '
            'Recruitment Examination 2025 (CGLRE-2025) on 14 December 2026. Its notification No. '
            'IIE-(Conf.)-13/2026-120(C)/OSSC recommends 1,578 candidates for Group B and Group C posts advertised '
            'under Advertisement No. 5751/OSSC of 12 December 2025 (with the addendum and corrigendum No. 328/OSSC of '
            '29 January 2026). To see it, open the Results page on ossc.gov.in and click "View Pdf" next to "List of '
            '(1578 nos) Candidates Provisionally recommended". The PDF is a 98-page scan.\n\n'
            'Who is on the list: candidates selected on their Main Written Examination marks who also qualified in '
            'the Mathematics Test and the Computer Skill Test (for posts that need them) and were found suitable at '
            'certificate verification. Each candidate is allotted a post and office by merit, by the preferences '
            'given on the online portal, and by the vacancies in their category. The list, in order of merit, shows '
            'roll number, name, category, gender, the category against which the candidate is recommended, the post, '
            'and the office.\n\n'
            'Posts include Assistant Commercial Tax and GST Officer, Sub-Divisional Financial Service and Savings '
            'Officer, Inspector of Supplies, Inspector of Cooperative Societies, Gram Panchayat Development Officer, '
            'Junior Correctional Officer, Estate Supervisor, Block Social Security Officer, Auditor of Cooperative '
            'Societies, Common Cadre Auditor, Local Fund Auditor, Auditor (Board of Revenue), and Junior Clerk and '
            'Junior Assistant posts in many departments.\n\n'
            'Cut-off marks: the notice gives the last selection marks for 51 posts, category by category (UR, '
            'SEBC, SC, ST, women, ex-servicemen, sportspersons and persons with disabilities). Some unreserved '
            'cut-offs: Estate Supervisor 173.5, Assistant CT and GST Officer 168.75, Sub-Divisional Financial '
            'Service and Savings Officer 167, Common Cadre Auditor 166.5, Local Fund Auditor 165, Inspector of '
            'Cooperative Societies 164.75 and Inspector of Supplies 163.75.\n\n'
            'What happens next: being on the list does not by itself give a right to a job. The appointing '
            'authority of each department will issue the appointment letter after checking original certificates '
            'of age, qualification, caste, category and special category. For SEBC candidates the SEBC certificate '
            'is verified first, and for candidates with disabilities the disability is confirmed by the Appellate '
            'Medical Board. The departments will collect the candidates\' bio-data and application forms from OSSC.'
        ),
        'summary_hi': (
            'परिणाम: ओडिशा कर्मचारी चयन आयोग (OSSC) संयुक्त स्नातक स्तर भर्ती परीक्षा (CGLRE) 2025 का अंतिम परिणाम, 14 दिसंबर 2026\n'
            'अनुशंसित उम्मीदवार: 1,578, ग्रुप B और C पदों के लिए (विज्ञापन संख्या 5751/OSSC, 12.12.2025)\n'
            'कैसे देखें: ossc.gov.in के Results पेज पर "View Pdf" पर क्लिक करें\n'
            'सूची में: रोल नंबर, नाम, श्रेणी, आवंटित पद और कार्यालय, मेरिट क्रम में\n'
            'कट-ऑफ (UR): एस्टेट सुपरवाइज़र 173.5, सहायक CT और GST अधिकारी 168.75, कॉमन कैडर ऑडिटर 166.5\n'
            'आगे: मूल प्रमाणपत्रों की जांच के बाद संबंधित विभाग नियुक्ति पत्र जारी करेगा'
        ),
    },
    {
        # Source: Delhi High Court, Recruitment > Results (current), "Final Result of Despatch Rider-cum-Process
        # Server (Open) Examination-2025", dated 17-12-2026, 13 pages, signed by the Registrar General
        # (delhihighcourt.nic.in/files/2026-12/recuritment/final_result_process_server.pdf). 170 candidates listed;
        # 12 "Recommended for appointment"; max marks 265 = prelims 100 + scooty road test 75 + motorcycle road test
        # 75 + interview 15; note 1 on 'Pass' candidates. Category split not given here (scan, OCR unreliable).
        'slug': 'delhi-hc-despatch-rider-process-server-result',
        'exam_name': 'Delhi High Court Despatch Rider-cum-Process Server Result 2025 (17 Dec 2026)',
        'organization': 'delhi-high-court',
        'category': 'state-psc',
        'exam_year': 2025,
        'result_date': datetime.date(2026, 12, 17),
        'total_posts': 12,
        'result_pdf_link': 'https://delhihighcourt.nic.in/files/2026-12/recuritment/final_result_process_server.pdf',
        'meta_description': (
            'Delhi High Court Despatch Rider-cum-Process Server (Open) Exam 2025 final result of 17 Dec 2026: 12 '
            'recommended. Marks scheme and what Pass means.'
        ),
        'description': (
            'The Delhi High Court has published the final result of the Despatch Rider-cum-Process Server (Open) '
            'Examination 2025. The result is dated 17 December 2026 and signed by the Registrar General, and it is '
            'on the High Court website under Recruitment > Results.\n\n'
            'Who is in the list: the 13-page result lists 170 candidates by roll number, with their marks in each '
            'stage and a remark. 12 candidates are marked "Recommended for appointment", each against a vacancy of '
            'a stated category. Others are marked "Pass", "Not shortlisted for document verification", or absent '
            'in the skill tests or interview.\n\n'
            'How the marks add up: the total is out of 265 marks. The preliminary exam carries 100 marks, the skill '
            'test on a scooty in real road traffic 75, the skill test on a motorcycle in real road traffic 75, and '
            'the interview 15.\n\n'
            'What "Pass" means: according to note 1 of the result, conditions written against a "Pass" remark have '
            'to be met only if the High Court writes to the candidate, if and when their candidature is considered '
            'for filling the existing vacancies. So a "Pass" is not an offer of appointment.\n\n'
            'Recommended candidates: some recommendations are subject to producing documents, such as certificates '
            'for Class 12 and graduation. Watch for a letter from the High Court and keep your original documents '
            'ready.\n\n'
            'Earlier stages of this exam: the skill test result was published on 15 September 2026 (tests held on '
            '23 and 30 August 2026), and the list of candidates shortlisted for document verification on 14 October '
            '2026.'
        ),
        'summary_hi': (
            'परीक्षा: दिल्ली हाईकोर्ट डिस्पैच राइडर-कम-प्रोसेस सर्वर (ओपन) परीक्षा 2025\n'
            'अंतिम परिणाम: 17 दिसंबर 2026, रजिस्ट्रार जनरल द्वारा जारी\n'
            'सूची: 170 अभ्यर्थी; 12 की नियुक्ति के लिए अनुशंसा\n'
            'अंक: कुल 265 = प्रारंभिक परीक्षा 100 + स्कूटी टेस्ट 75 + मोटरसाइकिल टेस्ट 75 + साक्षात्कार 15\n'
            '"Pass" का अर्थ नियुक्ति का प्रस्ताव नहीं है; रिक्तियां भरते समय ही हाईकोर्ट संपर्क करेगा'
        ),
    },
    {
        # Source: SSC notice No. E/37/2026-C-2 Section dated 15.12.2026, "Sub-Inspector in Delhi Police and CAPFs
        # Examination, 2026 (Paper-I): Uploading of Tentative Answer Keys along with Candidates' Response Sheet(s)"
        # (ssc.gov.in/api/attachment/uploads/masterData/NoticeBoards/SICPO_2026_P1_Tentative_asnwer_key_15122026.pdf):
        # CBE 23.11-28.11.2026 and 02.12.2026; challenges 15.12.2026 6 PM to 18.12.2026 6 PM, Rs 50 per question.
        'slug': 'ssc-si-dp-capf-2026-paper-1-answer-key',
        'exam_name': 'SSC SI Delhi Police and CAPFs 2026 Paper-I Answer Key (Challenge Window Closed 18 Dec)',
        'organization': 'ssc',
        'category': 'police',
        'exam_year': 2026,
        'result_date': datetime.date(2026, 12, 15),
        'total_posts': None,
        'result_pdf_link': 'https://ssc.gov.in/api/attachment/uploads/masterData/NoticeBoards/'
                           'SICPO_2026_P1_Tentative_asnwer_key_15122026.pdf',
        'meta_description': (
            'SSC SI in Delhi Police and CAPFs 2026 Paper-I tentative answer key and response sheets: challenges ran '
            '15 to 18 Dec at Rs 50 a question. What next.'
        ),
        'description': (
            'The Staff Selection Commission (SSC) published the tentative answer keys and candidates\' response '
            'sheets for Paper-I of the Sub-Inspector in Delhi Police and CAPFs Examination 2026 on 15 December 2026.'
            '\\n\\n'
            'About the exam: Paper-I was a computer based exam held from 23 to 28 November 2026 and on 2 December '
            '2026 (the re-exam for one shift) at centres across the country.\\n\\n'
            'Challenge window (now closed): candidates could log in on ssc.gov.in with their Registration Number and '
            'password and challenge answers from 6:00 pm on 15 December to 6:00 pm on 18 December 2026, paying Rs 50 '
            'for each question challenged. SSC said it would not accept challenges after that time or by any other '
            'mode, and that the response sheets and keys would not be available after the window closed.\\n\\n'
            'Things to know about the key: in the challenge module the order of questions and options is the same '
            'for everyone in a shift, so it may differ from what you saw in the exam, but your own selected answers '
            'are shown correctly. Challenges could be raised only in the language in which you took the exam. If you '
            'saved the question paper, SSC says it is for your personal use and self-analysis only.\\n\\n'
            'What next: SSC will review the challenges, finalise the key and then declare the Paper-I result, which '
            'decides who goes on to the physical tests (PST/PET). Check ssc.gov.in for the result notice.'
        ),
        'summary_hi': (
            'परीक्षा: SSC दिल्ली पुलिस और CAPF में सब-इंस्पेक्टर परीक्षा 2026, पेपर-I\\n'
            'परीक्षा: 23 से 28 नवंबर 2026 और 2 दिसंबर 2026 (CBT)\\n'
            'उत्तर कुंजी: 15 दिसंबर 2026 को जारी, रिस्पॉन्स शीट के साथ\\n'
            'आपत्ति: 15 दिसंबर शाम 6 बजे से 18 दिसंबर 2026 शाम 6 बजे तक, ₹50 प्रति प्रश्न (अब बंद)\\n'
            'आगे: अंतिम उत्तर कुंजी के बाद पेपर-I का परिणाम, फिर PST/PET'
        ),
    },
    {
        # Source: SSC write-up File No. E/20/2024-C-2 Section, "Multi Tasking (Non-Technical) Staff, and Havaldar
        # (CBIC & CBN) Examination, 2025: Declaration of First Round of Tentative Allocation (FRTA)", notice board
        # entry of 18.12.2026 (ssc.gov.in/api/attachment/uploads/masterData/NoticeBoards/result_writeup_18122026.pdf):
        # CBE 04.02-20.02.2026; Havaldar PET/PST 6534 appeared, 6374 qualified; vacancies MTS 6588 (18-25) + 977
        # (18-27) = 7565, Havaldar 1018; shortlisted for IV: MTS 7565, Havaldar 988; qualifying marks UR 30%,
        # OBC/EWS 25%, others 20%; withheld 491, not processed 33, sealed cover 19; sliding/IV at regional office
        # cities, schedule later; final keys and marks after final result.
        'slug': 'ssc-mts-havaldar-2025-frta-result',
        'exam_name': 'SSC MTS and Havaldar 2025 Result: First Round of Allocation (FRTA), 7565 MTS and 988 Havaldar',
        'organization': 'ssc',
        'category': 'ssc-central',
        'exam_year': 2025,
        'result_date': datetime.date(2026, 12, 18),
        'total_posts': 8583,
        'result_pdf_link': 'https://ssc.gov.in/api/attachment/uploads/masterData/NoticeBoards/'
                           'result_writeup_18122026.pdf',
        'meta_description': (
            'SSC MTS and Havaldar 2025 first round of tentative allocation (18 Dec 2026): 7565 MTS and 988 Havaldar '
            'shortlisted for identity verification.'
        ),
        'description': (
            'The Staff Selection Commission (SSC) has declared the First Round of Tentative Allocation (FRTA) for the '
            'Multi Tasking (Non-Technical) Staff and Havaldar (CBIC and CBN) Examination 2025. The notice was put on '
            'the SSC notice board on 18 December 2026.\\n\\n'
            'Who is shortlisted: 7,565 candidates for MTS and 988 for Havaldar have been provisionally shortlisted '
            'for identity verification in this first round. Vacancies are 7,565 for MTS (6,588 in the 18 to 25 '
            'years age group and 977 in the 18 to 27 years group) and 1,018 for Havaldar, so 8,583 in all. Separate '
            'state-wise and category-wise cut-offs were fixed for the two MTS age groups, and candidates eligible '
            'for both were first considered in the 18 to 25 group.\\n\\n'
            'How selection was made: the exam was held from 4 to 20 February 2026, and marks were normalised '
            'because it ran in several shifts. Selection is on Session-II marks. For Havaldar, candidates also had '
            'to pass the physical tests held by CBIC: 6,534 appeared and 6,374 qualified. To be considered, '
            'candidates needed at least 30% in each session (UR), 25% (OBC and EWS) or 20% (others). Candidates '
            'were considered only for the posts and states they chose in the application.\\n\\n'
            'Sliding and identity verification: SSC has introduced a sliding mechanism so that seats left by absent '
            'candidates can be filled. Identity verification and sliding will be held in the cities of the SSC '
            'regional offices, and the schedule will be put on ssc.gov.in. Anyone who does not attend in person '
            'will be treated as absent and left out of the final result.\\n\\n'
            'Other points: the results of 491 candidates are withheld for suspected malpractice, 33 were not '
            'processed because of cancellation or debarment, and 19 are in sealed cover because of court cases. '
            'Ties were broken by General Awareness marks in Session-II, then Session-I marks, then age (older '
            'first). Final answer keys and marks will be published after the final result. The PDF has the '
            'state-wise and category-wise cut-offs and roll number lists.'
        ),
        'summary_hi': (
            'परीक्षा: SSC मल्टी टास्किंग (नॉन-टेक्निकल) स्टाफ और हवलदार (CBIC और CBN) परीक्षा 2025\\n'
            'घोषणा: पहला अस्थायी आवंटन (FRTA), 18 दिसंबर 2026\\n'
            'चयनित (पहचान सत्यापन के लिए): MTS 7,565 और हवलदार 988\\n'
            'रिक्तियां: MTS 7,565 (18-25 आयु वर्ग 6,588, 18-27 आयु वर्ग 977), हवलदार 1,018\\n'
            'अगला चरण: क्षेत्रीय कार्यालय शहरों में स्लाइडिंग/पहचान सत्यापन; न आने पर अंतिम परिणाम से बाहर\\n'
            'रोके गए परिणाम: 491 (संदिग्ध अनुचित साधन), 19 सीलबंद (कोर्ट केस)'
        ),
    },
    {
        # Source: SSC write-up No. HQ-C11017/3/2025-C-1 (E-12770), "Declaration of Final Result of Combined Hindi
        # Translators Examination, 2025", notice board entry of 14.12.2026
        # (ssc.gov.in/api/attachment/uploads/masterData/NoticeBoards/Final Result_Write-Up_CHTE_2025_14122026.pdf):
        # FRTA 05.11.2026, IV 18.11.2026 physical; FIX 274, FLOAT 228, new allocation 30 = 532; recommended UR 228,
        # SC 82, ST 38, OBC 137, EWS 47 = 532; OH 3, HH 2, VH 5, PwD-Others 2; posts J01-J23 etc. (para 7).
        'slug': 'ssc-chte-2025-final-result',
        'exam_name': 'SSC Combined Hindi Translators Exam 2025 Final Result: 532 Recommended',
        'organization': 'ssc',
        'category': 'ssc-central',
        'exam_year': 2025,
        'result_date': datetime.date(2026, 12, 14),
        'total_posts': 532,
        'result_pdf_link': 'https://ssc.gov.in/api/attachment/uploads/masterData/NoticeBoards/'
                           'Final%20Result_Write-Up_CHTE_2025_14122026.pdf',
        'meta_description': (
            'SSC Combined Hindi Translators Exam 2025 final result (14 Dec 2026): 532 recommended for Junior '
            'Translator and similar Group B posts, by category.'
        ),
        'description': (
            'The Staff Selection Commission (SSC) has declared the final result of the Combined Hindi Translators '
            'Examination (CHTE) 2025. The notice was put on the SSC notice board on 14 December 2026.\\n\\n'
            'How many: 532 candidates have been provisionally recommended against 532 vacancies: UR 228, SC 82, '
            'ST 38, OBC 137 and EWS 47. The total includes 27 EWS, 7 SC and 72 OBC candidates who qualified at the '
            'unreserved standard. Among persons with disabilities, 3 OH, 2 HH, 5 VH and 2 PwD-Others candidates are '
            'recommended.\\n\\n'
            'How the final list was made: SSC first declared the First Round of Tentative Allocation on 5 November '
            '2026. Identity verification was held in person on 18 November 2026, where each selected candidate chose '
            'to FIX (keep the allotted post) or FLOAT (stay in the running for a better choice). 274 chose fix and '
            '228 float, and 30 seats left by absent candidates were given to others. Anyone who did not attend was '
            'treated as absent and left out. Posts were allotted on merit and the post preferences given online.\\n\\n'
            'Posts: the recommendations are for Junior Translator, Junior Hindi Translator and similar Group B posts '
            'in central ministries and offices such as the Ministry of Defence, CBIC, CBDT, the Central Passport '
            'Office, the Railway Board and TRAI. The PDF gives the post codes, the departments and the marks of the '
            'last selected candidate in each post and category.'
        ),
        'summary_hi': (
            'परीक्षा: SSC संयुक्त हिंदी अनुवादक परीक्षा (CHTE) 2025\\n'
            'अंतिम परिणाम: 14 दिसंबर 2026\\n'
            'अनुशंसित: कुल 532 (UR 228, SC 82, ST 38, OBC 137, EWS 47)\\n'
            'दिव्यांग: OH 3, HH 2, VH 5, अन्य 2\\n'
            'प्रक्रिया: पहला आवंटन 5 नवंबर, पहचान सत्यापन 18 नवंबर 2026 (FIX 274, FLOAT 228, नया आवंटन 30)'
        ),
    },
    {
        # Source: rpsc.rajasthan.gov.in News and Events - "Result Preamble and Cutoff Marks (Qualified for Mains) for
        # Raj. State And Sub. Services Comb. Comp Exam - 2026", notice dated 21-12-2026 signed by the Secretary,
        # 30 pages (/Static/Result/A17B4A5C196C4398B7AF55B72032616D.pdf): pre held 06-12-2026 for Personnel (Ka-4/2)
        # Dept, non-scheduled and scheduled area; TOTAL CANDIDATES 12744 declared purely provisionally successful
        # for Mains; cut-offs on pp. 29-30; notes: 3 results withheld (administrative), 8 in sealed cover (court
        # petitions), 849 disqualified under point 5 of the special instructions in the advertisement of
        # 27-05-2026 (no option filled in more than 10% of questions). 22-12-2026: Final Answer Key and "Marks for
        # ... (Pre) 2026" posted on the same page.
        'slug': 'rpsc-ras-pre-2026-result',
        'exam_name': 'RPSC RAS Pre Result 2026 and Cut-off Marks (21 Dec 2026)',
        'organization': 'rpsc',
        'category': 'state-psc',
        'exam_year': 2026,
        'result_date': datetime.date(2026, 12, 21),
        'total_posts': None,
        'result_pdf_link': 'https://rpsc.rajasthan.gov.in/Static/Result/A17B4A5C196C4398B7AF55B72032616D.pdf',
        'meta_description': (
            'RPSC RAS Pre 2026 result of 21 Dec: 12,744 qualify for Mains. Cut-offs (UR 70.69, SC 60.85, ST 63.53), '
            'final key, marks and 849 disqualified.'
        ),
        'description': (
            'The Rajasthan Public Service Commission (RPSC) has declared the result of the Rajasthan State and '
            'Subordinate Services Combined Competitive (Preliminary) Examination 2026, the RAS/RTS prelims held on '
            '6 December 2026. The result notice is dated 21 December 2026 and is signed by the Secretary of the '
            'Commission.\n\n'
            'Who qualified: 12,744 candidates have been declared successful for the Main Examination, purely '
            'provisionally. The 30-page notice lists their roll numbers; search it for yours (Ctrl+F on a computer, '
            'or "Find in page" on a phone). A roll number marked *P* is provisional. The Commission can cancel the '
            'candidature of anyone who does not meet the eligibility conditions of the advertisement and rules, at '
            'any stage.\n\n'
            'Cut-off marks in the general (GEN.) column, non-scheduled area: 70.69 for General (UR), OBC, MBC and '
            'EWS; 60.85 for SC; 63.53 for ST. Scheduled area (SA): 63.09 for General (UR), 65.77 for SC and 46.98 for '
            'ST. The notice gives separate cut-offs for posts reserved for women, widows, divorcees, ex-servicemen, '
            'candidates with disabilities and sports persons, and for some individual subordinate services, so check '
            'the table on pages 29 and 30 for your own category.\n\n'
            '849 candidates disqualified: under point 5 of the special instructions in the detailed advertisement of '
            '27 May 2026, candidates who did not fill any of the five options for more than 10 percent of the '
            'questions on the OMR sheet have been declared disqualified. RPSC has published their roll numbers in a '
            'separate list on its website. The results of 3 candidates are withheld for administrative reasons, and '
            'those of 8 candidates are kept in a sealed cover because of petitions pending in court.\n\n'
            'Answer key history: RPSC put the model answer key of the General Knowledge and General Science paper on '
            'its website on 6 December 2026, the day of the exam, together with the question paper. Objections ran '
            'online from 7 December to midnight on 9 December 2026 through the SSO portal\'s Recruitment Portal, at '
            'Rs 100 per question plus service charge, and each objection needed proof from a standard book. '
            'Final answer key and marks: on 22 December 2026 RPSC posted the final answer key of the prelims '
            'and the candidates\' marks on its website (News and Events). Compare the final key with your response '
            'to see how your score changed after the objections.\n\n'
            'What next: RPSC will announce the Mains schedule and the online application for Mains on its website. '
            'Keep your documents for the eligibility conditions ready.'
        ),
        'summary_hi': (
            'परीक्षा: राजस्थान राज्य एवं अधीनस्थ सेवाएं संयुक्त प्रतियोगी (प्रारंभिक) परीक्षा 2026, 6 दिसंबर 2026\n'
            'परिणाम: 21 दिसंबर 2026; 12,744 अभ्यर्थी मुख्य परीक्षा के लिए पूर्णतः अस्थाई रूप से सफल\n'
            'कट-ऑफ (सामान्य कॉलम, गैर-अनुसूचित क्षेत्र): सामान्य, OBC, MBC, EWS 70.69; SC 60.85; ST 63.53\n'
            '849 अभ्यर्थी अयोग्य: 10% से अधिक प्रश्नों में कोई विकल्प नहीं भरा\n'
            'उत्तर कुंजी: मॉडल कुंजी 6 दिसंबर को; आपत्तियाँ 7 से 9 दिसंबर तक (₹100 प्रति प्रश्न)\n'
            '22 दिसंबर को अंतिम उत्तर कुंजी और अंक भी RPSC वेबसाइट पर'
        ),
    },
    {
        # Source: Delhi High Court, Examination Branch (Non-Judicial), Notice No. 112/Exams-NJ/DHC dated 22.12.2026
        # signed by the Registrar (delhihighcourt.nic.in/files/2026-12/recuritment/112-exams-nj.pdf): result of
        # Stage-II Main (Descriptive) of Junior Judicial Assistant/Restorer (Open) Exam 2026, held 04.10.2026;
        # 1999 appeared; shortlisted for Stage-III English Typing Test as per Vacancy Notice 30.01.2026: UR 391
        # (78.50), EWS 72 (66.50), OBC-NCL 268 (57.50), SC 122 (59.00), ST 84 (60.00), PH A 24 (48.00), B 8 (45.00),
        # C 6 (57.00), D and E 7 (46.00); total 982; ties at cut-off included. Result link on cdn.digialm.com.
        'slug': 'delhi-hc-jja-restorer-2026-mains-result',
        'exam_name': 'Delhi High Court JJA 2026 Mains Result and Cut-off (22 Dec 2026)',
        'organization': 'delhi-high-court',
        'category': 'state-psc',
        'exam_year': 2026,
        'result_date': datetime.date(2026, 12, 22),
        'total_posts': None,
        'result_pdf_link': 'https://delhihighcourt.nic.in/files/2026-12/recuritment/112-exams-nj.pdf',
        'meta_description': (
            'Delhi High Court Junior Judicial Assistant/Restorer 2026 Mains result (22 Dec): 982 of 1,999 '
            'shortlisted for the typing test. Category cut-offs.'
        ),
        'description': (
            'The Delhi High Court has declared the result of Stage-II, the Main (Descriptive) Examination, of the '
            'Junior Judicial Assistant / Restorer (Open) Examination 2026. The Main exam was held on 4 October 2026. '
            'The notice (No. 112/Exams-NJ/DHC) is dated 22 December 2026 and signed by the Registrar of the '
            'Examination Branch (Non-Judicial); it gives a link to view the result on the exam agency\'s website.\n\n'
            '1,999 candidates appeared in Stage-II, and 982 have been shortlisted for Stage-III, the English Typing '
            'Test, on the basis of the vacancy notice of 30 January 2026. Candidates with the same marks as the '
            'cut-off in their category are included.\n\n'
            'Cut-off marks and candidates shortlisted, by category:\n'
            'UR: 78.50 (391 candidates)\n'
            'EWS: 66.50 (72)\n'
            'OBC-NCL: 57.50 (268)\n'
            'SC: 59.00 (122)\n'
            'ST: 60.00 (84)\n'
            'PwBD Category A: 48.00 (24); Category B: 45.00 (8); Category C: 57.00 (6); Category D and E: 46.00 (7)\n\n'
            'What next: if you are shortlisted, practise English typing now and watch the Delhi High Court website '
            '(Recruitment > Results, and the Examination Branch notices) for the typing test date and admit card. '
            'Our free English typing test on this site shows your words per minute and accuracy.'
        ),
        'summary_hi': (
            'परीक्षा: दिल्ली हाईकोर्ट जूनियर ज्यूडिशियल असिस्टेंट/रेस्टोरर (ओपन) परीक्षा 2026\n'
            'स्टेज-II (मुख्य, वर्णनात्मक) परीक्षा 4 अक्टूबर 2026; परिणाम 22 दिसंबर 2026\n'
            '1,999 उपस्थित; 982 अभ्यर्थी स्टेज-III अंग्रेज़ी टाइपिंग टेस्ट के लिए शॉर्टलिस्ट\n'
            'कट-ऑफ: UR 78.50, EWS 66.50, OBC 57.50, SC 59.00, ST 60.00\n'
            'टाइपिंग टेस्ट की तारीख हाईकोर्ट वेबसाइट पर आएगी; अभी से अभ्यास करें'
        ),
    },
    {
        # Source: UKSSSC notice dated 22.12.2026 (Vigyapti / Uttar-kunji, signed by the Secretary; sssc.uk.gov.in, in
        # Hindi) and the attached "Provisional Answer Keys for All Set", Post Code 133/134/78/2026, exam 20-12-2026,
        # 11:00 AM to 01:30 PM, 140 questions, sets A-D, signed by the Exam Controller 22.12.2026. Advt
        # 78/UKSSSC/2026 dated 15.06.2026: Junior Assistant and Stenographer Grade-01 / Personal Assistant, subordinate
        # courts (civil and family courts) under the High Court of Uttarakhand. Objections online only, 23.12.2026 to
        # 27.12.2026, Rs 50 per question, with supporting proof uploaded; nothing by post, email or other means; none
        # considered after 5:00 pm on 27.12.2026.
        'slug': 'uksssc-hc-ja-steno-2026-answer-key',
        'exam_name': 'UKSSSC High Court Junior Assistant and Stenographer Answer Key 2026 (Advt 78)',
        'organization': 'uksssc',
        'category': 'state-psc',
        'exam_year': 2026,
        'result_date': datetime.date(2026, 12, 22),
        'total_posts': None,
        'result_pdf_link': 'https://sssc.uk.gov.in',
        'meta_description': (
            'UKSSSC Advt 78 High Court Junior Assistant and Stenographer answer key (exam 20 Dec): objections 23 to '
            '27 Dec, Rs 50 per question.'
        ),
        'description': (
            'The Uttarakhand Subordinate Service Selection Commission (UKSSSC) has published the provisional answer '
            'key of the written exam for Advertisement No. 78/UKSSSC/2026 of 15 June 2026. The advertisement covers '
            'Junior Assistant and Stenographer Grade-01 / Personal Assistant posts in the subordinate courts, that is '
            'the civil courts and family courts, under the High Court of Uttarakhand. The written exam was held on '
            '20 December 2026 from 11:00 am to 1:30 pm, and the Commission\'s notice about the key is dated 22 '
            'December 2026.\n\n'
            'What the key covers: one table gives the answers to all 140 questions for each of the four question '
            'booklet sets, A, B, C and D (post codes 133/134/78/2026). Find the set printed on your question booklet '
            'or OMR sheet and read only that column, because the same question number has a different answer in '
            'each set. Mark your answers against the key to work out a rough score.\n\n'
            'Objections: if you think an answer in the key is wrong, you can object online from 23 December to 27 '
            'December 2026 through the link on the Commission\'s website, sssc.uk.gov.in. The fee is Rs 50 for each '
            'question you challenge, paid online. You must upload proper supporting evidence or a source with each '
            'objection, and objections without it may not be considered. Objections sent by post, email or in any '
            'other way are not accepted, and nothing received after 5:00 pm on 27 December 2026 will be looked at.\n\n'
            'What next: after the objections are decided, UKSSSC normally publishes the final answer key and then '
            'the result. Keep your admit card, and watch sssc.uk.gov.in for both.'
        ),
        'summary_hi': (
            'भर्ती: उत्तराखण्ड अधीनस्थ सेवा चयन आयोग, विज्ञापन 78/2026 (15 जून 2026) - उच्च न्यायालय के अधीन सिविल एवं कुटुंब न्यायालयों में कनिष्ठ सहायक, आशुलिपिक ग्रेड-01/वैयक्तिक सहायक\n'
            'परीक्षा: 20 दिसंबर 2026, सुबह 11:00 से दोपहर 1:30\n'
            'उत्तर-कुंजी: 22 दिसंबर 2026 को, चारों सेट (A, B, C, D) के 140 प्रश्नों की औपबंधिक कुंजी\n'
            'आपत्ति: 23 से 27 दिसंबर 2026 तक केवल ऑनलाइन, ₹50 प्रति प्रश्न; प्रमाण/स्रोत अपलोड करना जरूरी\n'
            'ध्यान दें: डाक, ई-मेल या अन्य माध्यम से आपत्ति मान्य नहीं; 27 दिसंबर शाम 5 बजे के बाद कोई विचार नहीं'
        ),
    },
    {
        # Source: SSC notice No. HQ-C-3020/1/2026-C-3 dated 21.12.2026 (Under Secretary), "Constable (Executive) Male
        # and Female in Delhi Police Examination, 2025 - Declaration of Final Result" (ssc.gov.in, CEDP2025_writeup_
        # 21122026.pdf, 4 pages). CBE result 19.06.2026: 66,076 shortlisted for PE&MT/DV, plus 423 (CAT interim order
        # 20.08.2026, OA 2671/2026) and 1 (CAT 21.08.2026). PE&MT: 66,500 shortlisted (F 22,254, M 44,246), 25,257
        # absent, 41,152 present; eligible incl. TU 25,399. Vacancies 7,201; List-1 selected 6,907 (Male 4,189, Male
        # ExSM 223, ExSM Commando 139, Female 2,356); 20 female vacancies unfilled for temporarily unfit. Last selected
        # marks: Male UR 87.61788, OBC 79.60194, EWS 78.63303, SC 70.65167, ST 68.85587; Female UR 71.41803, EWS
        # 68.78350, OBC 68.45926, SC 63.24835, ST 60.11983. 15% reserve panel to Delhi Police; 231 withheld (List-2);
        # 45 in sealed cover; DME by Delhi Police; representations within one month; marks later.
        'slug': 'ssc-delhi-police-constable-2025-final-result',
        'exam_name': 'SSC Delhi Police Constable (Executive) 2025 Final Result and Cut-off Marks',
        'organization': 'ssc',
        'category': 'police',
        'exam_year': 2025,
        'result_date': datetime.date(2026, 12, 21),
        'total_posts': 7201,
        'selected_candidates': 6907,
        'result_pdf_link': 'https://ssc.gov.in/api/attachment/uploads/masterData/NoticeBoards/CEDP2025_writeup_21122026.pdf',
        'meta_description': (
            'SSC Delhi Police Constable 2025 final result (21 Dec): 6,907 selected for 7,201 posts. Last selected marks: '
            'male UR 87.62, female UR 71.42. Medical next.'
        ),
        'description': (
            'The Staff Selection Commission (SSC) has declared the final result of the Constable (Executive) Male and '
            'Female in Delhi Police Examination, 2025. The notice is dated 21 December 2026. A total of 6,907 '
            'candidates have been provisionally selected (List-1) against 7,201 vacancies.\n\n'
            'How the selection went: SSC declared the computer based exam result on 19 June 2026 and shortlisted '
            '66,076 candidates for the Physical Endurance and Measurement Test (PE&MT) and document verification; on '
            'orders of the Central Administrative Tribunal, 424 more were allowed to take the PE&MT provisionally. Of '
            'the 66,500 called (44,246 men and 22,254 women), 25,257 did not turn up and 41,152 appeared. 25,399 were '
            'found eligible for the final selection, including 91 women declared temporarily unfit. The final merit '
            'is on normalised exam marks plus bonus marks for NCC certificates (5, 3 or 2 percent of the maximum '
            'marks for C, B or A certificates) and for Rashtriya Raksha University degrees or diplomas.\n\n'
            'Selected by group: Male 4,189 (all vacancies filled), male ex-servicemen 223 of 271 vacancies, male '
            'ex-servicemen (commando) 139 of 365, and female 2,356 of 2,376. Twenty women\'s vacancies are being '
            'held for the temporarily unfit candidates, and other posts are unfilled where no suitable candidate was '
            'available.\n\n'
            'Marks of the last selected candidate: men: UR 87.61788, OBC 79.60194, EWS 78.63303, SC 70.65167 and ST '
            '68.85587. Women: UR 71.41803, EWS 68.78350, OBC 68.45926, SC 63.24835 and ST 60.11983. Ties were broken '
            'by Part-A (general knowledge) marks, then Part-B (reasoning) marks, then the older candidate first.\n\n'
            'Withheld and reserve list: the results of 231 candidates are withheld (their roll numbers are in List-2) '
            'and 45 more are in a sealed cover because of court cases or investigations. SSC has also given Delhi '
            'Police a reserve panel of 15 percent of candidates, which Delhi Police will operate.\n\n'
            'What next: Delhi Police will hold the detailed medical examination of the selected candidates; watch '
            'delhipolice.gov.in for the schedule. If you think there is a mistake in your selection or non-selection, '
            'write to SSC within one month. SSC will put the marks of all candidates on its website later.'
        ),
        'summary_hi': (
            'परीक्षा: दिल्ली पुलिस कांस्टेबल (एग्जीक्यूटिव) पुरुष एवं महिला परीक्षा 2025, SSC\n'
            'अंतिम परिणाम: 21 दिसंबर 2026; 7,201 पदों पर 6,907 अभ्यर्थी अनंतिम रूप से चयनित\n'
            'चयनित: पुरुष 4,189, पूर्व सैनिक 223, पूर्व सैनिक (कमांडो) 139, महिला 2,356\n'
            'अंतिम चयनित के अंक (पुरुष): UR 87.62, OBC 79.60, EWS 78.63, SC 70.65, ST 68.86\n'
            'अंतिम चयनित के अंक (महिला): UR 71.42, EWS 68.78, OBC 68.46, SC 63.25, ST 60.12\n'
            'रोके गए: 231 परिणाम रोके गए, 45 सीलबंद लिफाफे में; 15% आरक्षित पैनल दिल्ली पुलिस को\n'
            'आगे: चिकित्सा जाँच दिल्ली पुलिस करेगी; आपत्ति एक महीने के भीतर SSC को'
        ),
    },
    {
        # Source: upsssc.gov.in notice board, notice dated 23.12.2026 signed by the Controller of Examinations
        # (scanned 1-page PDF): written (main) exam of Advt 26-Exam/2026, Combined Junior Subordinate Services
        # (Intermediate level) Main Exam (PET-2025)/25, on Sunday 07.03.2027, 10:00 am to 12:00 noon
        'slug': 'upsssc-advt-26-2026-intermediate-mains-exam-date',
        'exam_name': 'UPSSSC Intermediate Level Mains (Advt 26-Exam/2026) Exam Date: 7 March 2027',
        'organization': 'upsssc',
        'category': 'state-psc',
        'exam_year': 2027,
        'result_date': datetime.date(2026, 12, 23),
        'total_posts': None,
        'result_pdf_link': 'https://upsssc.gov.in/News.aspx?id=1',
        'meta_description': (
            'UPSSSC Advt 26-Exam/2026, Combined Junior Subordinate Services (Intermediate level) Mains for PET-2025 '
            'candidates: written exam on 7 March 2027, 10 am to noon.'
        ),
        'description': (
            'The Uttar Pradesh Subordinate Services Selection Commission (UPSSSC), Lucknow, will hold the written '
            '(main) examination for Advertisement No. 26-Exam/2026, the Combined Junior Subordinate Services '
            '(Intermediate level) Main Examination, on Sunday 7 March 2027 from 10:00 am to 12:00 noon. The '
            'Commission\'s notice of 23 December 2026, signed by its Controller of Examinations, announces the '
            'date.\n\n'
            'Who sits it: this main exam is part of the PET-2025 cycle (the notice lists it as PET-2025/25). UPSSSC '
            'shortlists candidates for its main examinations from the scores of its Preliminary Eligibility Test '
            '(PET), so only those who took PET 2025 and applied under Advertisement 26-Exam/2026 can appear.\n\n'
            'What came before for other PET-2025 main exams: for the main exams held from 20 to 22 December 2026, '
            'the Commission first asked shortlisted candidates to pay a main examination fee, then released an '
            'advance intimation of the exam district (not the admit card) about nine days before the exam, and the '
            'admit card after that, all on upsssc.gov.in. The Commission has not yet announced these steps for this '
            'exam, so follow its notices for Advertisement 26-Exam/2026 and keep your registration number and date '
            'of birth ready.'
        ),
        'summary_hi': (
            'परीक्षा: UPSSSC विज्ञापन संख्या 26-परीक्षा/2026, संयुक्त अवर अधीनस्थ सेवा (इण्टरमीडिएट स्तरीय) मुख्य परीक्षा (PET-2025)/25\n'
            'तिथि: 7 मार्च 2027 (रविवार)\n'
            'समय: सुबह 10 से दोपहर 12 बजे\n'
            'सूचना: 23 दिसंबर 2026, परीक्षा नियंत्रक, upsssc.gov.in\n'
            'प्रवेश-पत्र: परीक्षा से पहले upsssc.gov.in पर'
        ),
    },
    {
        # Source: five UPSSSC notices dated 24.12.2026 on upsssc.gov.in (notice board), signed by the Controller of
        # Examinations: provisional answer keys of the main exams of Advt 14 (20.12, Auditor/Asst Accountant), 09
        # (20.12, Vidhan Bhawan Rakshak/Agnik), 17 (21.12, LEO), 18 (21.12, Vet Pharmacist), 20 (22.12, Computer
        # Operator, Advocate General office) put up on 23.12.2026; objections online only, once, last date
        # 30.12.2026; Advt 14 notice: Rs 100 per objection, PDF proof under 5 MB
        'slug': 'upsssc-pet-2025-mains-answer-key-20-22-dec-2026',
        'exam_name': 'UPSSSC Mains Answer Key 2026 (Auditor, LEO, Vet Pharmacist, Vidhan Bhawan Rakshak, Computer Operator)',
        'organization': 'upsssc',
        'category': 'state-psc',
        'exam_year': 2026,
        'result_date': datetime.date(2026, 12, 24),
        'total_posts': None,
        'result_pdf_link': 'https://upsssc.gov.in/News.aspx?id=1',
        'meta_description': (
            'UPSSSC provisional answer keys for the 20-22 Dec main exams (Advt 09, 14, 17, 18, 20) are out. File '
            'objections online by 30 Dec 2026.'
        ),
        'description': (
            'The Uttar Pradesh Subordinate Services Selection Commission (UPSSSC), Lucknow, put up the provisional '
            'answer keys of five main examinations of the PET-2025 cycle on its website on 23 December 2026, and '
            'its notices of 24 December 2026 open the objection window. The exams covered:\n'
            '- Auditor and Assistant Accountant, Advt 14-Exam/2026: held 20 December 2026, 10 am to 12 noon.\n'
            '- Vidhan Bhawan Rakshak and Vidhan Bhawan Agnik / Agnirakshak, Advt 09-Exam/2026: held 20 December '
            '2026.\n'
            '- Livestock Extension Officer (Pashudhan Prasar Adhikari), Advt 17-Exam/2026: held 21 December 2026.\n'
            '- Veterinary Pharmacist, Advt 18-Exam/2026: held 21 December 2026.\n'
            '- Computer Operator, Office of the Advocate General, Advt 20-Exam/2026: held 22 December 2026.\n\n'
            'How to object: each notice gives its own objection link. Log in with your registration number, roll '
            'number, date of birth and the captcha, read the instructions, tick the box and continue. Pick the '
            'question, choose the answer you think is right from the list, write your reason and upload one PDF '
            'document as proof (under 5 MB). In the Auditor notice the fee is Rs 100 per objection, paid online, and '
            'objections are saved only after "Final Submission"; you can then view and print an acknowledgement. '
            'Nothing can be changed after payment.\n\n'
            'Rules: objections are judged against the master set of questions, so the question numbers follow the '
            'provisional key on the website. You can object only once, only online and only through the link given; '
            'objections sent by post or any other way are not considered. The last date is 30 December 2026, after '
            'which the facility closes on its own.\n\n'
            'What next: the Commission reviews the objections, then publishes the final answer key and the result '
            'on upsssc.gov.in.'
        ),
        'summary_hi': (
            'उत्तर कुंजी: UPSSSC मुख्य परीक्षाएँ (PET-2025) – लेखा परीक्षक एवं सहायक लेखाकार (विज्ञापन 14), विधान भवन रक्षक/अग्निक (09), पशुधन प्रसार अधिकारी (17), वेटनरी फार्मासिस्ट (18), महाधिवक्ता कार्यालय कंप्यूटर ऑपरेटर (20)\n'
            'परीक्षा: 20 से 22 दिसंबर 2026; अनंतिम उत्तर कुंजी 23 दिसंबर 2026 को वेबसाइट पर\n'
            'आपत्ति: केवल ऑनलाइन, हर नोटिस में दिए लिंक से, केवल एक बार; प्रमाण के लिए 5 MB से कम की PDF\n'
            'शुल्क: लेखा परीक्षक नोटिस में ₹100 प्रति आपत्ति\n'
            'अंतिम तिथि: 30 दिसंबर 2026'
        ),
    },
    {
        # Source: four UPSSSC notices dated 24.12.2026 (upsssc.gov.in notice board), Controller of Examinations:
        # main exam fee for shortlisted candidates - Advt 19 JE (Agriculture) mains 10.01.2027 10-12 (shortlist
        # 17.12.2026); Advt 21 SIRD Senior Instructor cadre 10.01.2027 3-5 pm (shortlist 17.12.2026); Advt 22
        # Sports Directorate 17.01.2027 3-5 pm (shortlist 23.12.2026); Advt 23 Regional Youth Welfare & PRD
        # Officer and Vyayam Prashikshak 17.01.2027 10-12 (shortlist 23.12.2026); fee UR/OBC Rs 200, SC/ST Rs 80,
        # PwD nil, via "Main Examination Fee Deposition"; admit card only after fee, date to be notified
        'slug': 'upsssc-mains-exam-date-january-2027-fee',
        'exam_name': 'UPSSSC Mains Exam Date January 2027: JE Agriculture, SIRD on 10 Jan; Sports, Youth Welfare on 17 Jan',
        'organization': 'upsssc',
        'category': 'state-psc',
        'exam_year': 2027,
        'result_date': datetime.date(2026, 12, 24),
        'total_posts': None,
        'result_pdf_link': 'https://upsssc.gov.in/News.aspx?id=1',
        'meta_description': (
            'UPSSSC main exams in January 2027: Advt 19 and 21 on 10 Jan, Advt 22 and 23 on 17 Jan. Pay the main '
            'exam fee (Rs 200, SC/ST Rs 80) to get the admit card.'
        ),
        'description': (
            'The Uttar Pradesh Subordinate Services Selection Commission (UPSSSC), Lucknow, has asked candidates '
            'shortlisted for four main examinations of the PET-2025 cycle to pay the main exam fee, in notices '
            'dated 24 December 2026. The exam dates were announced in the Commission\'s notification of 1 December '
            '2026, and the shortlisting results came out on 17 and 23 December.\n\n'
            'Exam schedule:\n'
            '- Junior Engineer (Agriculture), Directorate of Agriculture, Advt 19-Exam/2026: Sunday 10 January '
            '2027, 10 am to 12 noon (shortlist out 17 December 2026).\n'
            '- State Institute of Rural Development (Senior Instructor cadre), Deendayal Upadhyay State Institute of '
            'Rural Development, Lucknow, Advt 21-Exam/2026: 10 January 2027, 3 pm to 5 pm (shortlist out 17 '
            'December 2026).\n'
            '- Regional Youth Welfare and Pradeshik Vikas Dal Officer, and Vyayam Prashikshak (exercise '
            'instructor), Advt 23-Exam/2026: Sunday 17 January 2027, 10 am to 12 noon (shortlist out 23 December '
            '2026).\n'
            '- Directorate of Sports, U.P., various posts, Advt 22-Exam/2026: 17 January 2027, 3 pm to 5 pm '
            '(shortlist out 23 December 2026).\n\n'
            'Main exam fee: Rs 200 for unreserved and OBC candidates and Rs 80 for SC and ST candidates, paid online; '
            'candidates with disabilities pay nothing. Use the "Main Examination Fee Deposition" option on the '
            'upsssc.gov.in home page and fill in the details asked for.\n\n'
            'Admit card: you can download your admit card only after paying the main exam fee. The Commission will '
            'announce the admit card date separately on its website.'
        ),
        'summary_hi': (
            'परीक्षा: UPSSSC मुख्य परीक्षाएँ (PET-2025), जनवरी 2027\n'
            'तिथियाँ: अवर अभियंता (कृषि), विज्ञापन 19 – 10 जनवरी, सुबह 10 से 12; राज्य ग्राम्य विकास संस्थान (ज्येष्ठ अनुदेशक), विज्ञापन 21 – 10 जनवरी, दोपहर 3 से 5; क्षेत्रीय युवा कल्याण एवं प्रादेशिक विकास दल अधिकारी व व्यायाम प्रशिक्षक, विज्ञापन 23 – 17 जनवरी, सुबह 10 से 12; खेल निदेशालय, विज्ञापन 22 – 17 जनवरी, दोपहर 3 से 5\n'
            'मुख्य परीक्षा शुल्क: अनारक्षित व OBC ₹200, SC/ST ₹80, दिव्यांग निःशुल्क – होमपेज पर Main Examination Fee Deposition से\n'
            'प्रवेश-पत्र: शुल्क जमा करने के बाद ही; तिथि आयोग अलग से बताएगा'
        ),
    },
]


ADMIT_CARDS = [
    {
        # Source: rpsc.rajasthan.gov.in - Important Links "Admit Card for Asst. Prosecution Officer (Main) Exam - 2026"
        # (admitcardnew?Pie=APO_MAIN_2026, live 24.12.2026) and Press Note dated 16-12-2026 on exam district
        # information and admit card (Paper I Law 27-12-2026 10 am-1 pm, Paper II Language 3:30-5:30 pm; district on
        # SSO from 20-12-2026; admit card 24-12-2026; entry closes 60 minutes before each session)
        'slug': 'rpsc-apo-mains-2026-admit-card',
        'exam_name': 'RPSC Assistant Prosecution Officer (APO) Mains 2026',
        'organization': 'rpsc',
        'category': 'state-psc',
        'exam_date': datetime.date(2026, 12, 27),
        'admit_card_date': datetime.date(2026, 12, 24),
        'download_link': 'https://rpsc.rajasthan.gov.in/admitcardnew?Pie=APO_MAIN_2026',
        'exam_duration': '3 hours + 2 hours',
        'description': (
            'The Rajasthan Public Service Commission (RPSC), Ajmer, has put the admit cards for the Assistant '
            'Prosecution Officer Competitive (Main) Examination 2026 (Home Department, Prosecution) on its website. '
            'The link "Admit Card for Asst. Prosecution Officer (Main) Exam - 2026" went live on 24 December 2026, '
            'the date RPSC had given in its press note of 16 December. Admit cards are also available through the '
            'SSO portal.\n\n'
            'Exam day: Sunday 27 December 2026. Paper I (Law) runs from 10:00 am to 1:00 pm and Paper II (Language) '
            'from 3:30 pm to 5:30 pm, at the same centre. Your exam district has been visible on the SSO portal since '
            '20 December; the admit card gives the exact centre and address.\n\n'
            'How to download: open rpsc.rajasthan.gov.in, click the APO (Main) admit card link under Important Links, '
            'and log in with your application details. You can also log in to sso.rajasthan.gov.in, open the '
            'Recruitment Portal and find the admit card under your application. Print it clearly on A4 paper, and '
            'check your name, photo, roll number, centre and the reporting time before exam day. If anything is '
            'wrong, contact RPSC at once rather than on the morning of the exam.'
        ),
        'instructions': (
            'Entry to the centre closes 60 minutes before each session: be inside by 9:00 am for Paper I and by 2:30 '
            'pm for Paper II. Late candidates are not allowed in.\n\n'
            'Carry the printed admit card and an original photo identity card (such as Aadhaar, voter ID or a '
            'driving licence), with a recent colour photograph if the admit card asks for one.\n\n'
            'Keep the admit card with you for both papers, as you need it for the afternoon session too. Plan the '
            'gap between papers: you may not be able to leave and re-enter the centre freely.\n\n'
            'Read every instruction printed on the admit card, including what you may not bring into the hall, such '
            'as mobile phones, smart watches and other electronic devices.'
        ),
    },
    {
        # Source: cisfrectt.cisf.gov.in - "Recruitment of Paramedical Staff in CISF - 2026: Release of E-Admit Card for
        # Computer Based Examination" (Dy. Inspector General/Rectt., 23.12.2026): CBE on 26.12.2026; download with
        # Registration ID and password; not sent by post. Mock tests released 22.12.2026 for ASI X-Ray Tech, Pharmacist
        # and Lab Tech. Posts and pattern as in the Notice for Recruitment of Para Medical Staff in CISF - 2026.
        'slug': 'cisf-paramedical-staff-2026-admit-card',
        'exam_name': 'CISF Paramedical Staff (ASI Pharmacist, Lab and X-Ray Technician) 2026 CBE',
        'organization': 'cisf',
        'category': 'police',
        'exam_date': datetime.date(2026, 12, 26),
        'admit_card_date': datetime.date(2026, 12, 23),
        'download_link': 'https://cisfrectt.cisf.gov.in/',
        'exam_duration': '2 hours',
        'description': (
            'The Central Industrial Security Force (CISF) has released the e-admit cards for the Computer Based '
            'Examination (CBE) of its Recruitment of Paramedical Staff 2026, in a notice of 23 December 2026 signed '
            'by the Deputy Inspector General (Recruitment). The CBE is on 26 December 2026. It is for 24 posts of '
            'Assistant Sub-Inspector in Pay Level 5: ASI (Pharmacist) 18, ASI (Lab Technician) 5 and ASI (X-Ray '
            'Technician) 1.\n\n'
            'How to download: go to cisfrectt.cisf.gov.in and use the "E-Admit Card for CBE of Paramedical Staff-2026" '
            'link, then log in with your Registration ID and password. This is the new password you set when you '
            'first logged in to see your exam city in mid-December. CISF will not send admit cards by post, so every '
            'candidate must download their own. Read the instructions printed on the admit card and follow them.\n\n'
            'Mock tests: on 22 December CISF also put online mock tests for each post (ASI X-Ray Technician, ASI '
            'Pharmacist and ASI Lab Technician) on the same website. Take the one for your post to get used to the '
            'screen and the way answers are marked and reviewed before the real exam.\n\n'
            'The paper: one objective test of 100 marks in two hours, in Hindi and English, with no negative marking: '
            'General Intelligence and Reasoning 10 marks, General Awareness 10, English Comprehension 10 and your '
            'trade subject 70. After the exam CISF will publish tentative answer keys and take objections online.'
        ),
        'instructions': (
            'Check the reporting time and centre on your admit card, and reach early: biometric checks and frisking '
            'take time at computer-based test centres.\n\n'
            'Carry the printed e-admit card and an original photo identity card, as the admit card instructs.\n\n'
            'Do not take a mobile phone, smart watch, calculator or any other electronic device into the exam hall.\n\n'
            'Keep your Registration ID and password safe: you will need them again to see the answer key and to '
            'follow the next stages, the physical and medical tests.'
        ),
    },
    {
        # Source: hssc.gov.in - "Notice to the candidates for Physical Measurement Test (PMT) for various posts
        # against Advertisement No. 01/2026, Category No. 01, 02 and 03 of Police Department, Haryana" dated
        # 15.12.2026 (170 pages): reserved-category candidates scoring above the General cut-off called
        # provisionally under the High Court order of 04.05.2026 in CWP 12488 of 2026 (Koshal Kumar vs State of
        # Haryana); PMT from 18.12.2026, first 7 days male candidates, 4 batches a day; admit card on
        # adv012026.hryssc.com
        # Added 23.12.2026: HSSC public notice dated 22.12.2026 (Deputy Secretary), male Constable (GD) and male GRP
        # Constable, Categories 01 and 03: next 7 PMT days 25, 26, 28, 29, 30, 31 December 2026 and 1 January 2027,
        # 4 batches (8, 10, 12, 2), entry closes 30 minutes after; ranges by registration number.
        'slug': 'hssc-police-constable-advt-01-2026-pmt-admit-card',
        'exam_name': 'HSSC Police Constable PMT 2026 (Advt 01/2026): Extra Reserved-Category Candidates from 18 December',
        'organization': 'hssc',
        'category': 'police',
        'exam_date': datetime.date(2026, 12, 18),
        'exam_end_date': datetime.date(2027, 1, 1),
        'admit_card_date': datetime.date(2026, 12, 15),
        'download_link': 'https://adv012026.hryssc.com/',
        'exam_duration': 'One batch',
        'description': (
            'The Haryana Staff Selection Commission (HSSC) has called more candidates for the Physical Measurement '
            'Test (PMT) of the Haryana Police constable recruitment, Advertisement No. 01/2026: Category 01 Male '
            'Constable (General Duty), Category 02 Female Constable (General Duty) and Category 03 Male Constable '
            '(Government Railway Police). The notice is dated 15 December 2026.\n\n'
            'Who is called: following the Punjab and Haryana High Court\'s order of 4 May 2026 (CWP No. 12488 of '
            '2026, Koshal Kumar and others vs State of Haryana, with connected cases), HSSC is provisionally calling '
            'reserved-category candidates who scored more than the cut-off marks of the General category. Their '
            'CET registration numbers are listed in ascending order for each post in the notice on hssc.gov.in. The '
            'shortlisting is subject to the final outcome of the court cases, and HSSC may correct any error later.\n\n'
            'PMT schedule: the PMT starts on 18 December 2026. The notice gives the schedule of male candidates for '
            'the first seven days, in four batches a day at 8:00 am, 10:00 am, 12:00 noon and 2:00 pm, with no entry '
            'more than 30 minutes after the batch time. Find your batch by your registration number in Annexure A '
            'of the notice.\n\n'
            'Next dates (notice of 22 December 2026): HSSC has published the schedule of the next seven PMT days for '
            'male candidates of Category 01, Constable (General Duty), and Category 03, Constable (Government Railway '
            'Police): 25 and 26 December, then 28, 29, 30 and 31 December 2026 and 1 January 2027 (there is no PMT on '
            '27 December). Each day again has four batches, at 8:00 am, 10:00 am, 12:00 noon and 2:00 pm, with no '
            'entry more than 30 minutes after the batch time, and each batch covers a range of registration numbers. '
            'For example, the first day, 25 December, covers registration numbers 670867 to 809459. Look up your own '
            'number in the table of the 22 December notice on hssc.gov.in. The schedule for women candidates will be '
            'published separately.\n\n'
            'Admit card: download the provisional admit card from the link for Advertisement 01/2026, '
            'adv012026.hryssc.com, and carry it with a photo ID to the PMT.'
        ),
        'instructions': (
            'Check your batch date and time in Annexure A of the 15 December notice, or in the table of the 22 '
            'December notice for 25 December to 1 January, before you travel.\n'
            'Reach well before your batch time: entry closes 30 minutes after it.\n'
            'Carry the provisional admit card and an original photo identity card.'
        ),
    },
    {
        # Source: RSSB notice P.8(163)RSSB/Pa-Aa/Li-Gre-II/Kani-Saha-Sa-Si-Bha-Pariksha/2026, RajKaj 25830302 (4 pages,
        # rssb.rajasthan.gov.in/storage/news_item/1796901648.pdf) - "LDC Grade II / Junior Assistant 2026: Typing
        # Test Instructions & Schedule For Candidates"
        'slug': 'rssb-ldc-junior-assistant-2026-typing-test',
        'exam_name': 'RSSB LDC Grade II / Junior Assistant 2026 Typing Test (21 to 29 December)',
        'organization': 'rssb',
        'category': 'state-psc',
        'exam_date': datetime.date(2026, 12, 21),
        'exam_end_date': datetime.date(2026, 12, 29),
        'admit_card_date': datetime.date(2026, 12, 14),
        'download_link': 'https://recruitment.rajasthan.gov.in/rectlogingetadmitcard',
        'exam_duration': '40 minutes',
        'description': (
            'The Rajasthan Staff Selection Board (RSSB), Jaipur, will hold Phase II of the Clerk Grade II (LDC) / '
            'Junior Assistant Combined Direct Recruitment Exam 2026, the computer-based Hindi and English typing '
            'speed and efficiency test, in Jaipur district on 21, 22, 23, 24, 26, 28 and 29 December 2026. The '
            'recruitment was advertised under advertisement 04/2026 dated 12 January 2026, and the written exam '
            'was held on 5 July 2026. Only candidates shortlisted for Phase II in the result of 28 September 2026 '
            'can take the typing test.\n\n'
            'Shift timings: from 21 to 28 December there are three shifts a day, 9 to 10 am, 1 to 2 pm and 5 to 6 '
            'pm. On 29 December there are two shifts, 9 to 10 am and 1 to 2 pm.\n\n'
            'Test pattern: four parts of 10 minutes and 25 marks each: Hindi typing speed, English typing speed, '
            'Hindi efficiency and English efficiency. To qualify you must score at least 9 marks in every one of '
            'the four parts.\n\n'
            'Admit card: the Board will not send admit cards separately. Download your provisional e-admit card '
            'from 14 December 2026 with your SSO ID, or from recruitment.rajasthan.gov.in: open '
            'recruitment.rajasthan.gov.in/rectlogingetadmitcard, click Get Admit Card, choose this recruitment and '
            'enter your application number and date of birth. Detailed typing test instructions (22 October 2026) '
            'and mock test instructions (3 December 2026) are on rssb.rajasthan.gov.in.\n\n'
            'At the centre: arrive 2 hours before your shift for frisking and face recognition. Entry closes exactly '
            '1 hour before the test starts, and no one is let in after that. Bring the e-admit card, an original '
            'photo ID (Aadhaar card with date of birth; in special cases PAN card, passport, driving licence or '
            'voter ID), a recent 2.5 cm x 2.5 cm colour photo (not older than a month) for the attendance sheet and '
            'a transparent blue ball pen. Watches, phones, bags, calculators and any electronic device are not '
            'allowed, and there is no place at the centre to keep them. Follow the Board\'s dress code: men in shirt or '
            'T-shirt, kurta-pyjama or trousers; women in salwar suit, saree, shirt or kurta; a coat, sweater or '
            'jersey without metal or big buttons is allowed but may have to be taken off for checking. Jeans are '
            'not allowed; a candidate who comes in jeans is not turned away but is searched thoroughly first.'
        ),
        'instructions': (
            'Download the e-admit card from 14 December 2026 through SSO ID or recruitment.rajasthan.gov.in '
            '(application number and date of birth).\n\n'
            'Reach the centre 2 hours early; the gate closes 1 hour before the test.\n\n'
            'Carry the admit card, original photo ID (Aadhaar with date of birth), a recent 2.5 x 2.5 cm colour '
            'photo and a transparent blue ball pen. No watch or electronic device.\n\n'
            'You need at least 9 out of 25 in each of the four typing parts.'
        ),
    },
    {
        # Source: five UPSSSC notices dated 11.12.2026 on upsssc.gov.in (Notifications/Advertisements), signed by the
        # Controller of Examinations: Nos. 302/25 (Advt 20-Exam/2026), 301/24 (18-Exam), 300/23 (17-Exam), 299/10
        # (09-Exam) and 298/22 (14-Exam); fee and post numbers from the notices of 01.12.2026, Nos. 292/25, 291/24,
        # 290/23, 289/10 and 288/22
        'slug': 'upsssc-mains-20-22-dec-2026-exam-district-slip',
        'exam_name': 'UPSSSC Main Exams 20 to 22 December 2026 (Auditor, Vet Pharmacist, LEO, Computer Operator)',
        'organization': 'upsssc',
        'category': 'state-psc',
        'exam_date': datetime.date(2026, 12, 20),
        'exam_end_date': datetime.date(2026, 12, 22),
        'admit_card_date': datetime.date(2026, 12, 11),
        'download_link': 'https://upsssc.gov.in/upssscadvdistinti/AdmitCard_wc.aspx?ID=MAIN&L=ac',
        'exam_duration': '2 hours',
        'description': (
            'The Uttar Pradesh Subordinate Services Selection Commission (UPSSSC, Lucknow) has released the advance '
            'intimation of exam district (pariksha janpad ki agrim suchna) for five main exams held under PET 2025 '
            'between 20 and 22 December 2026. The Commission announced this in five notices dated 11 December '
            '2026. The slip only tells you the district where your exam centre will be; it is not the admit card.\n\n'
            'Exam schedule:\n'
            'Auditor and Assistant Accountant, Advt 14-Exam/2026 (1,829 posts in various departments): 20 December '
            '2026, 10 am to 12 noon.\n'
            'Vidhan Bhawan Rakshak and Vidhan Bhawan Agnik / Agnirakshak, Advt 09-Exam/2026 (170 posts: 120 '
            'Rakshak and 50 Agnik, Secretariat Administration Department): 20 December 2026, 3 pm to 5 pm.\n'
            'Livestock Extension Officer (Pashudhan Prasar Adhikari), Advt 17-Exam/2026 (1,251 posts, Directorate '
            'of Animal Husbandry): 21 December 2026, 10 am to 12 noon.\n'
            'Veterinary Pharmacist, Advt 18-Exam/2026 (1,308 posts, Directorate of Animal Husbandry): 21 December '
            '2026, 3 pm to 5 pm.\n'
            'Computer Operator Grade-A and Assistant Computer Operator, Office of the Advocate General, Allahabad '
            'High Court, Advt 20-Exam/2026 (12 posts): 22 December 2026, 10 am to 12 noon.\n\n'
            'Pay the main exam fee first: shortlisted candidates can see the district slip, and later the admit '
            'card, only after paying the main exam fee. According to the notices of 1 December 2026 the fee is Rs '
            '200 for unreserved and OBC candidates and Rs 80 for SC and ST candidates; candidates with disabilities '
            'pay nothing. Pay through the "Main Examination Fee Deposition" option on the UPSSSC home page.\n\n'
            'How to download the slip: on upsssc.gov.in, under the Examination section, open "Download MAIN Exam '
            'Advance Intimation of Exam District", then enter your registration number, date of birth, gender and '
            'the verification code. The same facility is on the Commission\'s official mobile app.\n\n'
            'Admit card: the Commission says it will announce the admit card date separately on its website. You '
            'must carry a valid admit card to sit the main exam. When it is out, it will be under "Download MAIN '
            'Exam Admit Card" on the home page.'
        ),
        'instructions': (
            'Pay the main exam fee first (Rs 200 UR/OBC, Rs 80 SC/ST, nil for PwD); the district slip and the admit '
            'card open only after payment.\n\n'
            'Download the exam district slip from upsssc.gov.in with your registration number, date of birth and '
            'gender. It is not the admit card.\n\n'
            'Watch upsssc.gov.in for the admit card date and carry a valid admit card to the exam.'
        ),
    },
    {
        # Source: rect.crpf.gov.in - "Notice Admit Cards for the post of Constable (Tech & Tradesmen and Pioneer)
        # Examination-2026" (DIG Rectt, 04.12.2026), "Change of Recruitment Centre" notice (07.12.2026) and the
        # Recruitment Notice dated 08.04.2026 (stages para 2, pay para 3, vacancy tables para 4, PET/PST para 15)
        'slug': 'crpf-constable-tech-tradesmen-2026-pet-pst-admit',
        'exam_name': 'CRPF Constable (Technical, Tradesmen and Pioneer) 2026 PET and PST',
        'organization': 'crpf',
        'category': 'police',
        'exam_date': datetime.date(2026, 12, 14),
        'admit_card_date': datetime.date(2026, 12, 4),
        'download_link': 'https://rect.crpf.gov.in/',
        'exam_duration': '',
        'description': (
            'The Central Reserve Police Force (CRPF, Ministry of Home Affairs) has released e-admit cards for the '
            'Physical Efficiency Test (PET) and Physical Standard Test (PST) of its Constable (Technical and '
            'Tradesmen and Pioneer) Recruitment 2026, advertised on 8 April 2026. According to the notice of 4 '
            'December 2026 signed by the DIG (Recruitment), PET and PST will run from 14 December 2026 to 13 January '
            '2027, including a reserve day. Your own venue, date and time are printed on your e-admit card.\n\n'
            'How to download: log in at recruitment.crpf.gov.in (the dashboard or login page), or go through the '
            'CRPF recruitment website rect.crpf.gov.in. CRPF does not send admit cards by post, and asks candidates '
            'to keep checking its website for updates.\n\n'
            'Centre change: by a notice of 7 December 2026, the PET/PST centre at 44th Bn SSB, Narkatiaganj has been '
            'moved for administrative reasons. Candidates whose admit card shows SSB Narkatiaganj must now report to '
            'Group Centre, CRPF, Mokamaghat, Patna, Bihar-803303, on the same date and time.\n\n'
            'Posts: the advertisement lists 9,096 vacancies for men and 79 for women in the technical and tradesmen '
            'trades (among them driver, cook, water carrier, carpenter, motor mechanic, barber, cobbler, tailor, '
            'painter, gardener, washerman, safai karmchari and the brass, pipe and bugle bands), filled state-wise, '
            'plus 20 posts for men in the Pioneer Wing (such as mason and electrician), filled on an all-India basis. '
            'Pay is Level 3 (Rs 21,700 to 69,100).\n\n'
            'PET (race), from the advertisement: driver, motor mechanic, gardener, painter, carpenter, band, cobbler, '
            'tailor and bugler trades: men 5 km in 24 minutes, women 1.6 km in 8 minutes 30 seconds. Cook, water '
            'carrier, barber and hair dresser, washerman and safai karmchari: men 1.6 km in 10 minutes, women 1.6 km '
            'in 12 minutes. Pioneer Wing (mason, electrician): 1.6 km in 9 minutes. The race is timed with RFID '
            'equipment; there is no appeal against a race result, and anyone who fails it is out of the process.\n\n'
            'PST: only those who clear the race are measured. Minimum height is 170 cm for men and 157 cm for women, '
            'with lower limits for Scheduled Tribe candidates, candidates from the North-Eastern states and some '
            'other groups listed in the advertisement (for example 162.5 cm for ST men). Men need a chest of 80 cm '
            'unexpanded with at least 5 cm expansion; chest is not measured for women.\n\n'
            'After PET and PST: everyone who qualifies both is called for the Computer Based Test (CBT), whose '
            'centres are fixed later. Then come the trade or skill test, document verification and the medical '
            'examination. Selection is on CBT merit, subject to qualifying all the other stages.'
        ),
        'instructions': (
            'Download the e-admit card from recruitment.crpf.gov.in and check your centre, date and reporting time. '
            'If your card shows 44th Bn SSB, Narkatiaganj, go to Group Centre, CRPF, Mokamaghat, Patna instead.\n\n'
            'Carry the admit card and at least one original photo ID such as a driving licence, voter card, Aadhaar, '
            'school or college ID, PAN card or passport. Biometric data is captured before the PET/PST.\n\n'
            'Wear suitable clothes and shoes for the race; there is no appeal against a failed race.'
        ),
    },
    {
        # Source: UPESSC notice No. 3950/22(2026)/Adhiyachan(Vigyapan)/2026-27 dated 03.12.2026 (PGT city slip and
        # admit card) on upessc.up.gov.in; the Assistant Teacher (Advt 05/2026) notice No. 3681/27(2026) dated
        # 23.11.2026 for the 3 December exam is mentioned for context
        'slug': 'up-pgt-lecturer-advt-06-2026-admit-card',
        'exam_name': 'UP PGT (Lecturer) Exam 2026, UPESSC Advt 06/2026 (15 and 16 December)',
        'organization': 'upessc',
        'category': 'teaching',
        'exam_date': datetime.date(2026, 12, 15),
        'exam_end_date': datetime.date(2026, 12, 16),
        'admit_card_date': datetime.date(2026, 12, 12),
        'download_link': 'https://upessc.up.gov.in/',
        'exam_duration': '2 hours',
        'description': (
            'The Uttar Pradesh Education Service Selection Commission (UPESSC, Prayagraj) is holding the written '
            'exam for Pravakta (Lecturer, PGT) under its Advertisement No. 06/2026, published on 15 September 2026, '
            'on 15 and 16 December 2026. According to the Commission\'s notice of 3 December 2026, the exam will be '
            'held in 17 districts of Uttar Pradesh in two shifts each day: 9:30 to 11:30 am and 2:30 to 4:30 pm.\n\n'
            'Admit card: the Commission says the admit card (pravesh patra) will be available on its website from '
            '12 December 2026. Log in with your OTR (One Time Registration) number to download it, and reach the '
            'centre printed on it on the date and time given. Use the "PGT City Slip" and admit card links on the '
            'UPESSC home page, which lead to the candidate portal apply.upessc.org.\n\n'
            'District information slip: since 3 December 2026 candidates have been able to download a District '
            'Information Slip with the same OTR login. It shows only the district where your centre is, to help you '
            'plan travel; the Commission says clearly that it is not an admit card.\n\n'
            'Entry timing: candidates will be let into the centre 1 hour 30 minutes before the exam starts, and '
            'entry closes 45 minutes before the start. For the morning shift that means the gate closes at 8:45 am, '
            'and for the afternoon shift at 1:45 pm.\n\n'
            'Warning in the notice: under the Uttar Pradesh Public Examinations (Prevention of Unfair Means) Act, '
            '2024 (UP Act No. 8 of 2024, published 6 August 2024), using unfair means, copying or helping someone '
            'copy, and leaking a question paper or conspiring to do so are punishable offences, with a fine of up to '
            'one crore rupees and imprisonment up to life, or both.\n\n'
            'Other UPESSC exams: the Assistant Teacher exam under Advertisement No. 05/2026 (aided secondary schools '
            'with primary sections, and urban schools of the Basic Education Department) was held on 3 December 2026 '
            'in 48 districts, and the Commission has posted a question objection link for it. The Assistant '
            'Professor exam (Advt 04/2026) was held on 19 and 20 November 2026.'
        ),
        'instructions': (
            'Download the admit card with your OTR number from upessc.up.gov.in (candidate portal apply.upessc.org) '
            'from 12 December 2026, and check your shift, date and centre.\n\n'
            'Reach the centre early: entry opens 1 hour 30 minutes before the exam and closes 45 minutes before it '
            'starts (8:45 am for the morning shift, 1:45 pm for the afternoon shift).\n\n'
            'The district information slip only shows your exam district; it is not the admit card.'
        ),
    },
    {
        # Source: five UPPSC notices on uppsc.up.nic.in - No. 09/17/E-2/2026-27 (Inspector of Drugs), 08/11/E-2/
        # 2026-27 dated 08.12.2026 (Assistant Architect), 08/12/E-2/2026-27 dated 08.12.2026 (Chikitsadhikari Unani),
        # 08/14/E-2/2026-27 dated 10.12.2026 (MO Community Health) and 03/13/E-2/2026-27 dated 11.12.2026
        # (Chikitsadhikari Ayurved)
        'slug': 'uppsc-screening-exams-16-20-dec-2026-admit-card',
        'exam_name': 'UPPSC Screening Exams 16 to 20 December 2026 (Drugs Inspector, Assistant Architect, Medical Officer)',
        'organization': 'uppsc',
        'category': 'state-psc',
        'exam_date': datetime.date(2026, 12, 16),
        'exam_end_date': datetime.date(2026, 12, 20),
        'admit_card_date': datetime.date(2026, 12, 13),
        'download_link': 'https://uppsc.up.nic.in/',
        'exam_duration': '2 hours',
        'description': (
            'The Uttar Pradesh Public Service Commission (UPPSC, Prayagraj) is holding five screening exams between '
            '16 and 20 December 2026. For each of them the Commission has published a notice saying that the '
            'district of your exam centre is now available as a DISTRICT INFORMATION SLIP on uppsc.up.nic.in, and '
            'that the admit card will be on the same website three days before the exam. The district slip is only '
            'advance information about the district where your centre is; it is not the admit card.\n\n'
            'Inspector of Drugs (Aushadhi Nirikshak) Screening Exam 2025, Advt D-6/E-1/2025 dated 22 December 2025: '
            'Wednesday 16 December 2026, one session from 9:30 to 11:30 am, in three districts (Ghaziabad, Jaunpur '
            'and Raebareli). Admit card from 13 December 2026.\n\n'
            'Assistant Architect (Public Works Department) Screening Exam 2024, Advt D-2/E-1/2024 dated 17 October '
            '2024: Thursday 17 December 2026, 9:30 to 11:30 am. Admit card from 14 December 2026.\n\n'
            'Chikitsadhikari (Unani Directorate) Screening Exam 2025, Advt D-6/E-1/2025: Friday 18 December 2026, '
            '9:30 to 11:30 am. Admit card from 15 December 2026.\n\n'
            'Chikitsadhikari, Community Health (Ayurved and Unani) Screening Exam 2025, Advt D-6/E-1/2025: Saturday '
            '19 December 2026, 9:30 to 11:30 am, in two districts (Prayagraj and Lucknow). Admit card from 16 '
            'December 2026.\n\n'
            'Chikitsadhikari (Ayurved) Screening Exam 2025, Advt D-6/E-1/2025: Sunday 20 December 2026, one session '
            'in the afternoon from 2:30 to 4:30 pm, in seven districts (Barabanki, Hardoi, Jaunpur, Mirzapur, '
            'Pratapgarh, Raebareli and Sant Ravidas Nagar). Admit card from 17 December 2026.\n\n'
            'How to download: log in on uppsc.up.nic.in with your OTR (One Time Registration) number to download '
            'first the district information slip and, from the date given above, the admit card and the '
            'instructions.\n\n'
            'Warning in every notice: the Uttar Pradesh Public Examinations (Prevention of Unfair Means) Act, 2024 '
            '(UP Act No. 8 of 2024, published on 6 August 2024) makes using unfair means, copying or helping someone '
            'copy, impersonation, and leaking a question paper or conspiring to leak it punishable offences. The '
            'penalty can be a fine of up to one crore rupees and imprisonment up to life, or both.'
        ),
        'instructions': (
            'Download the admit card and instructions with your OTR number from uppsc.up.nic.in, three days before '
            'your exam.\n\n'
            'Reach the centre in the district printed on the admit card on the date and time given. Carry two '
            'photographs and an original photo ID with a photocopy; the photocopy of the ID must be handed to the '
            'invigilator in the exam room.\n\n'
            'Entry starts 1 hour 30 minutes before the exam and closes 45 minutes before it begins. For the morning '
            'exams (9:30 am) the gate therefore closes at 8:45 am; for the Ayurved exam on 20 December (2:30 pm) it '
            'closes at 1:45 pm.'
        ),
    },
    {
        # Source: NTA public notices dated 08.12.2026 (release of admit card) and 19.11.2026 (subject-wise
        # schedule, Annexure-I), both on ugcnet.nta.nic.in
        'slug': 'ugc-net-december-2026-admit-card',
        'exam_name': 'UGC NET December 2026 (NTA, Exams 14 to 18 and 21 December)',
        'organization': 'nta',
        'category': 'teaching',
        'exam_date': datetime.date(2026, 12, 14),
        'exam_end_date': datetime.date(2026, 12, 21),
        'admit_card_date': datetime.date(2026, 12, 8),
        'download_link': 'https://ugcnet.nta.nic.in/',
        'exam_duration': '3 hours',
        'description': (
            'The National Testing Agency (NTA) released the admit cards for UGC-NET December 2026 on 8 December '
            '2026. The examination is a computer based test (CBT) held at centres across the country on 14, 15, 16, '
            '17 and 18 December and on 21 December 2026, and the admit cards for all six exam days were released '
            'together. Candidates already received their exam city and date through the advance city intimation '
            'slip, issued with NTA\'s public notice of 25 November 2026.\n\n'
            'How to download: log in at ugcnet.nta.nic.in with your own login credentials (application number and '
            'password) and download the admit card together with the undertaking that comes with it. NTA asks '
            'candidates to read the instructions printed on the admit card carefully. If the admit card does not '
            'download, or a detail on it is wrong, contact the NTA help desk on 011-40759000 or 011-69227700 (8 am to '
            '10 pm), the toll-free number 1800 180 4747 (24x7), or email ugcnet@nta.ac.in.\n\n'
            'Shift timings: Shift 1 runs from 9 am to 12 noon and Shift 2 from 3 pm to 6 pm. Your own date and shift '
            'are printed on your admit card; the subject-wise schedule published by NTA on 19 November 2026 is '
            'summarised below.\n\n'
            '14 December: Shift 1 History, Pali, Prakrit, Comparative Literature. Shift 2 Computer Science and '
            'Applications, Persian, Russian, Bengali, Home Science, Music, Population Studies.\n\n'
            '15 December: Shift 1 Public Administration, Education, Social Work, Malayalam, Urdu, Criminology, '
            'Performing Art (Dance/Drama/Theatre), Tribal and Regional Language/Literature, Folk Literature. Shift 2 '
            'Psychology, Maithili, Arabic, Management (code 17), Physical Education, Sanskrit traditional subjects '
            '(code 73), Ayurveda Biology, Disaster Management.\n\n'
            '16 December: Shift 1 Political Science, Comparative Study of Religions, Japanese, Dogri. Shift 2 '
            'Commerce, Defence and Strategic Studies, Indian Culture, Buddhist, Jaina, Gandhian and Peace Studies, '
            'Rajasthani, Linguistics.\n\n'
            '17 December: Shift 1 English, Chinese, Konkani, Spanish, Kashmiri. Shift 2 Visual Art, Museology and '
            'Conservation, Punjabi, Tamil, Geography, Marathi, Labour Welfare/Personnel Management/Industrial '
            'Relations/HRM (code 55), Santali.\n\n'
            '18 December: Shift 1 Hindi, Arab Culture and Islamic Studies, Indian Knowledge System, Manipuri, '
            'Kannada, German, Sindhi, French. Shift 2 Mass Communication and Journalism, Electronic Science, Women '
            'Studies, Law, Telugu, Forensic Science, Nepali, Library and Information Science, Philosophy.\n\n'
            '21 December: Shift 1 Economics and related subjects (code 01), Environmental Sciences, Hindu Studies, '
            'Anthropology, Bodo, Gujarati, Sanskrit, Politics including International Relations (code 90), Human '
            'Rights and Duties. Shift 2 Assamese, Sociology, Yoga, Tourism Administration and Management, Adult '
            'Education, Archaeology, Oriya, Social Medicine and Community Health, Statistics, Forestry.\n\n'
            'Joint CSIR-UGC NET candidates (Life Sciences, Chemical, Earth, Mathematical and Physical Sciences) take '
            'a separate exam on 19, 22 and 27 December 2026 with its own admit card on csirnet.nta.nic.in.'
        ),
        'instructions': (
            'Download the admit card and the undertaking only from ugcnet.nta.nic.in. NTA does not send admit cards '
            'by post.\n\n'
            'Check your name, photo, subject, date, shift and centre address as soon as you download it, and contact '
            'the NTA help desk at once if anything is wrong.\n\n'
            'Follow the instructions printed on the admit card about reporting time, documents and items allowed in '
            'the centre, and keep checking ugcnet.nta.nic.in for any change in schedule.'
        ),
    },
    {
        # Source: NTA public notices dated 11.12.2026 (release of admit card) and 20.11.2026 (subject-wise
        # schedule), both on csirnet.nta.nic.in
        'slug': 'csir-ugc-net-december-2026-admit-card',
        'exam_name': 'CSIR UGC NET December 2026 (NTA, Exams 19, 22 and 27 December)',
        'organization': 'nta',
        'category': 'teaching',
        'exam_date': datetime.date(2026, 12, 19),
        'exam_end_date': datetime.date(2026, 12, 27),
        'admit_card_date': datetime.date(2026, 12, 11),
        'download_link': 'https://csirnet.nta.nic.in/',
        'exam_duration': '3 hours',
        'description': (
            'The National Testing Agency (NTA) released the admit cards for the Joint CSIR-UGC NET December 2026 '
            'examination on 11 December 2026. The exam is a computer based test (CBT) held at centres across the '
            'country on 19, 22 and 27 December 2026. Candidates were already told their exam city and date through '
            'the advance city intimation slip issued with NTA\'s public notice of 27 November 2026.\n\n'
            'Exam schedule (from NTA\'s notices of 20 November and 11 December 2026):\n'
            '19 December 2026: Life Sciences and Biotechnology (subject code 703), Shift 2, 3 pm to 6 pm.\n'
            '22 December 2026: Chemical Sciences (701) and Earth, Atmospheric, Ocean and Planetary Sciences (702), '
            'Shift 1, 9 am to 12 noon.\n'
            '27 December 2026: Mathematical Sciences (704) and Physical Sciences (705), Shift 2, 3 pm to 6 pm.\n\n'
            'How to download: open csirnet.nta.nic.in and log in with your application number and password. If you '
            'cannot download the admit card or a detail on it is wrong, contact the NTA help desk on 011-40759000 or '
            '011-69227700 (8 am to 10 pm), the toll-free number 1800 180 4747 (24x7), or email csirnet@nta.ac.in.\n\n'
            'What NTA says about the admit card: it is issued provisionally, subject to the candidate meeting the '
            'eligibility conditions, and issuing it does not mean eligibility has been accepted; that will be '
            'checked at later stages. The admit card will not be sent by post. Do not mutilate it or change any '
            'entry on it, and keep a copy in good condition for future reference.\n\n'
            'UGC-NET candidates in the humanities and other subjects have a separate exam from 14 to 18 and on 21 '
            'December 2026, with admit cards on ugcnet.nta.nic.in.'
        ),
        'instructions': (
            'Download the admit card only from csirnet.nta.nic.in using your application number and password.\n\n'
            'Check your subject, date, shift and centre on the admit card. Life Sciences candidates sit in the '
            'afternoon shift on 19 December; Chemical and Earth Sciences in the morning shift on 22 December; '
            'Mathematical and Physical Sciences in the afternoon shift on 27 December.\n\n'
            'Keep the admit card safe after the exam: NTA asks candidates to preserve a copy for future reference.'
        ),
    },
    {
        # Source: CBSE CTET Unit public notice dated 14.09.2026 (exam dates, admit card two days before) and press
        # release dated 06.12.2026 (do's and don'ts), both on ctet.nic.in; admit card links on ctet.nic.in
        'slug': 'ctet-december-2026-admit-card',
        'exam_name': 'CTET December 2026 (22nd CTET, Exam 12 and 13 December)',
        'organization': 'cbse',
        'category': 'teaching',
        'exam_date': datetime.date(2026, 12, 12),
        'exam_end_date': datetime.date(2026, 12, 13),
        'admit_card_date': datetime.date(2026, 12, 10),
        'download_link': 'https://ctet.nic.in/',
        'exam_duration': '',
        'description': (
            'The Central Board of Secondary Education (CBSE) is holding the 22nd edition of the Central Teacher '
            'Eligibility Test (CTET) on 12 and 13 December 2026, in offline pen-and-paper mode on OMR sheets. CBSE\'s '
            'public notice of 14 September 2026 said the exam city and date would be shown on the CTET portal 15 '
            'days before the exam, and the admit card with the exam centre would be available two days before it. '
            'The admit card links (CTET Dec-2026, link 1 and link 2) are on ctet.nic.in.\n\n'
            'Reporting times (CBSE press release of 6 December 2026): for Paper II reach the centre between 7:30 am '
            'and 9:30 am; for Paper I between 12:30 pm and 2:30 pm. Gates close at 9:30 am and 2:30 pm sharp, and no '
            'one is allowed in after that.\n\n'
            'What to carry: the printed admit card in a transparent plastic pouch, one original valid photo ID (PAN, '
            'Aadhaar, passport, driving licence or voter ID), a blue or black ball point pen, and a transparent water '
            'bottle (500 ml). Diabetic candidates may also carry sugar tablets and fruit such as a banana, apple or '
            'orange. Check the centre address on the admit card itself rather than relying only on a map app.\n\n'
            'Dress and frisking: light clothes, slippers and low-heeled footwear are preferred; high heels lead to '
            'extra checks. If you wear full sleeves, woollens or religious or customary attire such as a turban, '
            'hijab or kalawa, report well in advance for thorough frisking. Frisking and biometric verification are '
            'compulsory before entry.\n\n'
            'Not allowed: mobile phones, smartwatches and any watch, Bluetooth devices, earphones, calculators and '
            'other electronic devices; large belt buckles, heavy jewellery and metallic items; wallets, handbags, '
            'goggles, food packets, books, notes, bits of paper, geometry or pencil boxes, pencils, erasers, '
            'whitener, scales, log tables and writing pads; and non-transparent bottles or pouches. The centre will '
            'not keep barred items safe.\n\n'
            'Help: CTET helpline numbers 011-43354935, 011-43354936, 011-43354937, 011-43354938 and 011-43354939. '
            'CBSE asks candidates not to believe rumours and to rely only on ctet.nic.in for updates.'
        ),
        'instructions': (
            'Download the admit card from the CTET Dec-2026 admit card link on ctet.nic.in and print it.\n\n'
            'Paper II candidates: be at the centre between 7:30 and 9:30 am. Paper I candidates: between 12:30 and '
            '2:30 pm. Gates close at 9:30 am and 2:30 pm sharp.\n\n'
            'Carry the admit card in a transparent pouch, one original photo ID, a blue or black ball point pen and a '
            'transparent water bottle. Leave phones, watches and other barred items at home.'
        ),
    },
    {
        # Source: TSLPRB Press Note Rc No. 189/Rect./Rect-2/2026 dated 10.12.2026 and Notification Rc No.
        # 189/Rect./Rect-2/2026 dated 29.07.2026 (SCT PC Civil and/or equivalent posts), both on www.tgprb.in
        'slug': 'tslprb-police-constable-pwt-hall-ticket-2026',
        'exam_name': 'TSLPRB Police Constable PWT 2026 Hall Ticket (TS Police SCT PC Civil and Equivalent, 7,112 Posts)',
        'organization': 'tslprb',
        'category': 'police',
        'exam_date': datetime.date(2026, 12, 20),
        'admit_card_date': datetime.date(2026, 12, 12),
        'download_link': 'https://www.tgprb.in',
        'exam_duration': '3 hours',
        'description': (
            'The Telangana State Level Police Recruitment Board (TSLPRB, website www.tgprb.in) has released hall '
            'tickets for the Preliminary Written Test (PWT) of its 2026 police constable recruitment. The test covers '
            'the 7,112 vacancies of Stipendiary Cadet Trainee (SCT) Police Constable (Civil) and equivalent posts '
            'notified on 29 July 2026, and will be held on Sunday, 20 December 2026, from 10 am to 1 pm. According to '
            'the Board\'s press note of 10 December 2026, 3,89,246 candidates will take it in nearly 920 test centres '
            'across Telangana.\n\n'
            'The posts (pay scale Rs 24,280 to 72,850 for all of them): SCT Police Constable (Civil) 3,697; SCT '
            'Police Constable (AR) 1,052; SCT Police Constable (SAR CPL, men) 24; SCT Constable in the Telangana State '
            'Special Protection Force 1,380; Fire Fighter 751; Warder (Male) 196 and Warder (Female) 12 in the Prisons '
            'department.\n\n'
            'How to download: every candidate who uploaded an application can download the hall ticket from 8 am on '
            '12 December until midnight on 19 December 2026 by logging into their own account on www.tgprb.in. If the '
            'hall ticket does not download, the Board asks candidates to email support@tslprb.in or call '
            '040-41895151 (10:30 am to 5:30 pm, except Sundays and public holidays).\n\n'
            'Print the hall ticket on A4 paper, preferably on both sides so the important instructions are on the '
            'back of the same sheet; colour is not required. Then paste (with gum, not staples or pins) the same '
            'passport photograph you uploaded with the application in the space at the bottom left of the first page. '
            'The Board says a hall ticket without the photo pasted will not be accepted and the candidate will not be '
            'allowed to take the test.\n\n'
            'About the test: one paper of 200 objective questions for 200 marks in three hours, answered on an OMR '
            'sheet with a blue or black ball point pen. Questions are set in English-Telugu and English-Urdu, and the '
            'English version is final if a translation is unclear. A wrong answer, or more than one bubble darkened, '
            'costs 20% of the marks for that question; a question left blank gets zero. To qualify you need 30% '
            '(OC including EWS), 25% (BC) or 20% (SC, ST, ex-servicemen and home guards).\n\n'
            'What comes next: candidates who qualify download an intimation letter for the physical tests. Men run '
            '1,600 metres in 7 minutes 15 seconds (ex-servicemen 9 minutes 30 seconds) and women 800 metres in 5 '
            'minutes 20 seconds, then height is measured (men 167.6 cm, women 152.5 cm, with lower limits for '
            'Scheduled Tribe candidates of the agency areas named in the notification), followed by long jump and '
            'shot put. Those who pass take a three-hour Final Written Examination, which decides the merit list; it '
            'needs 40% (OC including EWS), 35% (BC) or 30% (SC, ST, ex-servicemen) to qualify.\n\n'
            'Sub Inspector candidates: the SI preliminary test (275 posts) was held on 29 November 2026, and the '
            'preliminary key was published on www.tgprb.in on 9 December. Objections were accepted in the candidate '
            'login until 5 pm on 12 December 2026, at Rs 500 per question (refunded if the objection is upheld).'
        ),
        'instructions': (
            'Visit your exam centre a day before the test to be sure of the location. No travel expenses are paid.\n\n'
            'You can enter the exam hall one hour before the test starts. The Board says candidates will not be let '
            'in if they are late by even a minute after the start.\n\n'
            'Bring only the printed hall ticket with your photo pasted on it and a black or blue ball point pen. '
            'Mobile phones, smart watches and any other watch, calculators, tablets, pen drives, Bluetooth devices, '
            'smart or AI glasses, wallets, purses, notes and loose papers are not allowed, and candidates are '
            'frisked. There is no cloak room, so do not bring valuables; women candidates are advised not to wear '
            'jewellery or carry handbags.\n\n'
            'Your photo, fingerprints and signature will be captured and Aadhaar facial authentication done during '
            'the test, so avoid mehendi, temporary tattoos or anything else on your fingers.\n\n'
            'Do not write anything other than the required details on the OMR sheet: irrelevant writing, symbols or '
            'religious marks mean it will not be valued. Hand the OMR sheet to the invigilator before you leave.\n\n'
            'Keep the hall ticket safe until the whole recruitment is over, as it is needed at later stages.'
        ),
    },
    {
        # Source: UKSSSC notice No. 357/Gopan/2026-25 dated 11.12.2026 (sssc.uk.gov.in, in Hindi)
        'slug': 'uksssc-high-court-ja-steno-admit-card-2026',
        'exam_name': 'UKSSSC High Court Junior Assistant, Stenographer Grade 1 (Advt 78/2026)',
        'organization': 'uksssc',
        'category': 'state-psc',
        'exam_date': datetime.date(2026, 12, 20),
        'admit_card_date': datetime.date(2026, 12, 14),
        'download_link': 'https://sssc.uk.gov.in',
        'exam_duration': '2 hours 30 minutes',
        'description': (
            'The Uttarakhand Subordinate Service Selection Commission (UKSSSC) has announced the written exam for '
            'Advertisement No. 78/UKSSSC/2026 of 15 June 2026, which covers Junior Assistant and Stenographer '
            'Grade 1 / Personal Assistant posts in the subordinate courts (civil courts and family courts) under '
            'the High Court of Uttarakhand. In its notice of 11 December 2026 the Commission says the written '
            'competitive exam will be held on 20 December 2026 from 11:00 am to 1:30 pm.\n\n'
            'Admit cards are published on the Commission\'s website, sssc.uk.gov.in, from 14 December 2026. '
            'Candidates download them through the link given on the website. UKSSSC will not send admit cards by '
            'post, email or any other way, so every candidate has to download their own.\n\n'
            'How to download: open sssc.uk.gov.in from 14 December, find the admit card link for the High Court '
            'Junior Assistant / Stenographer exam (Advt 78) in the latest notices, and log in with the details the '
            'link asks for, which are those you used in your online application. Download the admit card and '
            'print it clearly. Check that the barcode is printed on it, because the Commission says the '
            'downloaded admit card must carry a barcode. Also check your name, photo, exam centre, date and '
            'reporting time; if something is wrong, contact the Commission before the exam day.'
        ),
        'instructions': (
            'Reach the exam centre printed on your admit card on the date and at the time given on it.\n\n'
            'Carry the printed admit card (with the barcode) and an original photo identity card; UKSSSC says '
            'both are necessary to sit the written exam.\n\n'
            'Read every instruction printed on the admit card itself, as those apply on exam day, including what '
            'you may and may not bring into the exam room.\n\n'
            'Keep a copy of your admit card and your application print-out until the recruitment is over, as they '
            'may be needed later. Check sssc.uk.gov.in after the exam for the answer key and result.'
        ),
    },
    {
        # Source: SBI CRPD/CR/2026-27/17 advertisement and "Acquaint Yourself Booklet" for the Main
        # Examination (sbi.bank.in/webfiles/uploads/files_2627/11/SBI_Junior_Associates_Mains_IH_Eng_2026_27_17.pdf)
        'slug': 'sbi-junior-associates-clerk-mains-admit-card-2026',
        'exam_name': 'SBI Junior Associates (Clerk) Mains 2026',
        'organization': 'sbi',
        'category': 'bank',
        'exam_date': datetime.date(2026, 11, 26),
        'admit_card_date': datetime.date(2026, 11, 18),
        'download_link': 'https://sbi.bank.in/web/careers/current-openings',
        'exam_duration': '2 hours 40 minutes',
        'description': (
            'State Bank of India has made the Main Examination call letters available for the recruitment of '
            'Junior Associates (Customer Support and Sales) under advertisement CRPD/CR/2026-27/17. The online '
            'Main exam is tentatively scheduled on 26 and 27 November 2026; your call letter shows your own '
            'date, reporting time and venue. The recruitment is for 7,680 regular vacancies plus backlog '
            'vacancies, and you compete only for the state you applied for.\n\n'
            'How to download: go to the SBI careers page (Current Openings), open the Junior Associates '
            'recruitment, click "Download Mains Exam Call Letter" and log in with your registration number '
            'and password or date of birth. SBI does not send call letters by post. If you applied under the '
            'separate SC/ST/OBC Special Recruitment Drive (CRPD/CR/SPLDRIVE/2026-27/16), use that drive\'s own '
            'call letter link.\n\n'
            'Exam pattern: 190 objective questions for 200 marks in 2 hours 40 minutes, with a separate time '
            'limit for each section: General/Financial Awareness (50 questions, 50 marks, 35 minutes), '
            'General English (40 questions, 40 marks, 35 minutes), Quantitative Aptitude (50 questions, 50 '
            'marks, 45 minutes) and Reasoning Ability and Computer Aptitude (50 questions, 60 marks, 45 '
            'minutes). Every question has five options, and a quarter of the marks for a question is '
            'deducted for a wrong answer. There is no sectional cut-off; you need a minimum aggregate set by '
            'the bank.\n\n'
            'How selection works after this exam: only the Main exam marks count for the final merit list, '
            'which is drawn state-wise and category-wise. Selected candidates who did not study the state\'s '
            'local language in Class 10 or 12 must pass a local language test before joining. A wait list '
            'of up to 50% of vacancies is kept for one year. The starting basic pay is Rs 26,730, and SBI '
            'puts total starting pay at about Rs 46,000 a month in a metro such as Mumbai.'
        ),
        'instructions': (
            'Report 15 minutes before the reporting time printed on your call letter; late comers are not '
            'allowed in.\n\n'
            'Carry: the Main exam call letter with a recent passport-size photo pasted on it; your Preliminary '
            'exam call letter and the photocopy of your ID that was stamped at the Preliminary exam; an '
            'original photo ID with a photocopy; and a ball-point pen. Without these you will not be allowed '
            'to sit the exam. Sign in running hand, not capital letters.\n\n'
            'Do not carry: mobile phones, smart watches or any watch, calculators, bags, wallets, belts, caps, '
            'jewellery or food. Only a transparent water bottle is allowed.\n\n'
            'At the end of the exam you must hand in both call letters, the ID photocopy and your rough '
            'sheets. Scribe candidates must bring the online scribe declaration form and the required medical '
            'certificate. SBI does not pay travel allowance for the exam.'
        ),
    },
    {
        # Source: SSC notice HQ-IT018/4/2024-IT (Comp. No. 10517) dated 23.11.2026, "Information regarding
        # the city of examination and Admission Certificate... CHSL Examination, 2026 (Tier-I)", ssc.gov.in
        'slug': 'ssc-chsl-2026-tier-1-admit-card',
        'exam_name': 'SSC CHSL 2026 Tier-I (10+2 Level)',
        'organization': 'ssc',
        'category': 'ssc-central',
        'exam_date': datetime.date(2026, 12, 3),
        'exam_end_date': datetime.date(2026, 12, 31),
        # Tentative: "two/three days" before each candidate's exam, and the first exams are on 3 Dec
        'admit_card_date': datetime.date(2026, 11, 30),
        'download_link': 'https://ssc.gov.in',
        'exam_duration': '',
        'description': (
            'The Staff Selection Commission will hold the computer-based Tier-I exam of the Combined Higher '
            'Secondary (10+2) Level Examination, 2026 (CHSL) from 3 December to 31 December 2026. In a notice '
            'dated 23 November 2026, SSC said candidates can now see the city of their exam by logging in on '
            'ssc.gov.in.\n\n'
            'Exam city and admit card: your exam city can be checked now. The Admission Certificate (admit '
            'card) itself will tentatively be available two or three days before your own exam date, through '
            'the same login. So if your exam is on 15 December, expect your admit card around 12 or 13 '
            'December; candidates with exams in the first days of December should check from 30 November. '
            'SSC does not send admit cards by post.\n\n'
            'How to check: open ssc.gov.in, log in with your registration number and password, and open the '
            'CHSL 2026 entry to see your exam city now and to download the Admission Certificate once it is '
            'released for your date. Plan your travel as soon as you know the city; the exact centre address '
            'appears only on the admit card. SSC\'s detailed instructions are in its notice of 7 September '
            '2026.\n\n'
            'Candidates using their own scribe: the scribe must have a fresh registration on the SSC website, '
            'because scribe registrations made before 5 November 2025 have been cancelled, and scribe '
            'registration now requires Aadhaar authentication. You must then map your scribe\'s registration '
            '(OTR) number in your login by 11 pm on 28 November 2026. A Scribe Entry Pass is generated only '
            'for candidates who complete this mapping, so do not leave it to the last day. The maximum age of '
            'a scribe follows SSC\'s updated policy of 4 November 2025; the other scribe rules are as given in '
            'the CHSL 2026 notice.'
        ),
        'instructions': (
            'As soon as your Admission Certificate is released, download it and check your name, photograph, '
            'exam date, shift, reporting time and centre address. If anything is wrong, contact the SSC '
            'regional office for your region (listed on ssc.gov.in) before the exam day.\n\n'
            'Carry exactly the documents your Admission Certificate asks for. These normally include a clear '
            'printout of the admit card and an original photo identity document; if your photo ID does not '
            'show your date of birth, SSC usually asks for a separate proof of date of birth. Where the '
            'instructions printed on your card differ from this page, follow the card.\n\n'
            'Reach the centre well before the reporting time; entry closes before the exam starts. Candidates '
            'with a scribe must bring the Scribe Entry Pass. Mobile phones and other electronic devices are '
            'not allowed inside; the admit card lists the full set of prohibited items.'
        ),
    },
    {
        # Source: SSC Important Notice F.No. HQ-EC033/7/2025-EC dated 27.11.2026 (re-exam of SI in DP and
        # CAPFs Examination 2026, Paper-1, Shift-I of 26.11.2026), ssc.gov.in
        'slug': 'ssc-si-dp-capf-2026-paper-1-re-exam-admit-card',
        'exam_name': 'SSC SI DP and CAPFs 2026 Paper-1 Re-Exam',
        'organization': 'ssc',
        'category': 'police',
        'exam_date': datetime.date(2026, 12, 2),
        'admit_card_date': datetime.date(2026, 11, 28),
        'download_link': 'https://ssc.gov.in',
        'exam_duration': '',
        'description': (
            'The Staff Selection Commission has cancelled the Shift-I paper of the Sub-Inspector in Delhi Police '
            'and Central Armed Police Forces Examination, 2026 (Paper-1) held on 26 November 2026. In a notice '
            'dated 27 November 2026, the SSC said it found that questions had been repeated in that shift\'s '
            'question paper.\n\n'
            'Who is affected: only candidates who sat the exam in Shift-I on 26 November 2026. They must take a '
            're-examination, which the SSC has fixed for Wednesday, 2 December 2026. Candidates who took the exam '
            'in any other shift or on any other date are not affected by this notice.\n\n'
            'New venue and admit card: the revised venue and the Admission Certificate for the re-exam are made '
            'available on the SSC website from 28 November 2026. Do not go to your old centre: the venue can be '
            'different from the one on your earlier admission certificate. Log in on ssc.gov.in with your '
            'registration details and download the new admission certificate for the re-exam.\n\n'
            'Your earlier Shift-I attempt is cancelled, so only your performance in the re-exam will count for '
            'Paper-1. The SSC has asked candidates to check its website regularly for further updates. Candidates '
            'whose Constable (GD) physical test dates clash with the SI exam schedule were covered by a separate '
            'SSC notice of 17 November 2026.'
        ),
        'instructions': (
            'Download the new Admission Certificate for the re-exam and check the date (2 December 2026), shift, '
            'reporting time and venue on it carefully, because the venue may have changed.\n\n'
            'Carry the documents your Admission Certificate asks for, normally a printout of it and an original '
            'photo identity document. Reach the venue well before the reporting time printed on the card; entry '
            'closes before the exam starts.\n\n'
            'If you cannot find a re-exam admission certificate in your login although you sat Shift-I on '
            '26 November, contact the SSC regional office for your region (listed on ssc.gov.in) without delay.'
        ),
    },
    {
        # Source: UPPSC notice No. 25/04/E-2/2026-27 dated 26.11.2026 (PCS Pre 2026 schedule, district slip and
        # admit card) and UPPSC press note dated 02.12.2026, from uppsc.up.nic.in (in Hindi)
        'slug': 'uppsc-pcs-prelims-2026-admit-card',
        'exam_name': 'UPPSC PCS Prelims 2026',
        'organization': 'uppsc',
        'category': 'state-psc',
        'exam_date': datetime.date(2026, 12, 6),
        'admit_card_date': datetime.date(2026, 12, 1),
        'download_link': 'https://uppsc.up.nic.in',
        'exam_duration': '2 hours per paper',
        'description': (
            'The Uttar Pradesh Public Service Commission will hold the Combined State / Upper Subordinate '
            'Services (General / Special Selection) Preliminary Examination, 2026, advertised under '
            'Advertisement No. A-1/E-1/2026 dated 25 June 2026, on Sunday, 6 December 2026. The exam is in two '
            'sessions, 9:30 am to 11:30 am and 2:30 pm to 4:30 pm, at centres in all 75 districts of Uttar '
            'Pradesh.\n\n'
            'Admit card: the admission certificate has been available on uppsc.up.nic.in since 1 December 2026, '
            'five days before the exam. Log in with your OTR (One Time Registration) number, download the admit '
            'card and the instructions, and check the district, centre, date and timings printed on it. Since '
            '27 November 2026 candidates have also been able to download a District Information Slip, which only '
            'tells you the district where your centre is; it is not an admit card and will not get you into the '
            'exam.\n\n'
            'Is the exam going ahead? In a press note dated 2 December 2026, the Commission said that no competent '
            'court has passed any order against holding the PCS (Pre) 2026 exam on 6 December, and that it is '
            'studying recent High Court orders on its reservation procedure in other petitions. It said paragraph '
            '20 of the advertisement already provides that action will follow the laws and government orders in '
            'force, and asked candidates not to pay attention to rumours.\n\n'
            'Strict rules apply: under the Uttar Pradesh Public Examinations (Prevention of Unfair Means) Act, '
            '2024, using unfair means, copying, impersonation or leaking a question paper are offences punishable '
            'with a fine of up to Rs 1 crore and imprisonment up to life.'
        ),
        'instructions': (
            'Carry the admit card, two photographs, and the original of your photo identity proof along with a '
            'photocopy of it; the photocopy must be given to the invigilator in the exam room.\n\n'
            'Entry to the centre opens 1 hour 30 minutes before the start of each session and closes 45 minutes '
            'before it starts. For the morning paper (9:30 am) that means reaching by 8:45 am at the latest, and '
            'for the afternoon paper (2:30 pm) by 1:45 pm. Plan to reach the district a day early if your centre '
            'is far from home.\n\n'
            'Appear at the centre printed on your admit card only, on the given date and time. Read the '
            'instructions downloaded with the admit card for the list of items not allowed in the exam room.'
        ),
    },
    {
        # Source: DSSSB notice F.No.DSSSB-Exam0EX12/9/2026/Comp.No.396798/4085 dated 04.12.2026 (2 pages,
        # dsssb.delhi.gov.in/sites/default/files/DSSSB/circulars-orders/driver_1.pdf) - "Conduct of Driving Skill
        # Test for the Post Code-813/24, Driver / Staff Car Driver (Ordinary Grade) / Driver (LMV)"
        'slug': 'dsssb-driver-813-24-driving-skill-test-admit-card',
        'exam_name': 'DSSSB Driver / Staff Car Driver (Post Code 813/24) Driving Skill Test (22 December to 7 January)',
        'organization': 'dsssb',
        'category': 'state-psc',
        'exam_date': datetime.date(2026, 12, 22),
        'admit_card_date': datetime.date(2026, 12, 15),
        'download_link': 'https://dsssbonline.nic.in/AdmitCardEntry.aspx',
        'exam_duration': 'One shift',
        'description': (
            'The Delhi Subordinate Services Selection Board (DSSSB) will hold the Driving Skill Test for candidates '
            'shortlisted for Post Code 813/24, Driver / Staff Car Driver (Ordinary Grade) / Driver (LMV) in various '
            'departments of the Delhi Government. The post was advertised in Vacancy Notice No. 06/2024 dated 5 '
            'March 2024. The notice about the test is dated 4 December 2026.\n\n'
            'Test dates: 22, 23, 24, 26, 28, 29, 30 and 31 December 2026, and 1, 2, 4, 5, 6 and 7 January 2027. '
            'There are two shifts each day. For Shift I, report between 9:00 and 9:30 am; for Shift II, report '
            'between 11:30 am and 12:00 noon. Your own date and shift are printed on your e-admit card.\n\n'
            'Venue: Institute of Driving and Traffic Research (IDTR), Sarai Kale Khan, New Delhi 110013.\n\n'
            'Admit card: download the e-admit card from 15 December 2026 on the DSSSB OARS portal, '
            'dsssbonline.nic.in. If you could not download it, DSSSB said you could visit the Board office on 17 and '
            '18 December 2026 between 11 am and 3 pm, or e-mail dsssb-secy@nic.in until 1 pm on 18 December 2026. '
            'Requests sent any other way are not taken up.\n\n'
            'Read the scheme of the driving test in the General Instructions to Candidates for Post Code 813/24 on '
            'dsssb.delhi.gov.in and in the vacancy notice. DSSSB sends updates by SMS and e-mail, but not getting a '
            'message is not a ground for a new date, so keep checking the DSSSB website and OARS portal.'
        ),
        'instructions': (
            'Check your test date and shift on the e-admit card; the test runs on 14 days from 22 December to 7 January.\n'
            'Report at IDTR, Sarai Kale Khan, within the reporting time of your shift.\n'
            'Follow the General Instructions for Post Code 813/24 published on dsssb.delhi.gov.in.'
        ),
    },
    {
        # Sources: DSSSB notifications F.55(438)/Exam/DSSSB/2025/PF/C.N.359909 - online exam for Post Code 41/22
        # Physical Education Teacher on 14 and 15.12.2026, and online exam for various post codes on 15.12.2026
        # (dsssb.delhi.gov.in .../examination_schedule_41_22.pdf and .../exam_schedule_2.pdf); admit card link from
        # the DSSSB home page "Admit Card link for the exam scheduled from 14th & 15th Dec 2026"
        'slug': 'dsssb-exams-14-15-december-2026-admit-card',
        'exam_name': 'DSSSB Exams 14 and 15 December 2026 (PE Teacher 41/22, Delhi Archives and Labour Department Posts)',
        'organization': 'dsssb',
        'category': 'teaching',
        'exam_date': datetime.date(2026, 12, 15),
        'admit_card_date': datetime.date(2026, 12, 11),
        'download_link': 'https://cdn.digialm.com/EForms/configuredHtml/1258/103744/IpnEbV4cM7m9V2De6q/login.html',
        'exam_duration': '2 hours',
        'description': (
            'The Delhi Subordinate Services Selection Board (DSSSB) held computer-based tests on 14 and 15 December '
            '2026 and released one admit card link for both days.\n\n'
            'Physical Education Teacher, Post Code 41/22, Directorate of Education: on 14 December 2026 in three '
            'shifts (9 to 11 am, 1 to 3 pm and 5 to 7 pm) and on 15 December 2026 in two shifts (9 to 11 am and 1 to '
            '3 pm).\n\n'
            'Other posts on 15 December 2026 (Advertisement 03/26): Technical Assistant (Hindi), Post Code 32/26, '
            'Department of Delhi Archives, 9 to 11 am; Assistant Archivist Grade I, Post Code 33/26, Department of '
            'Delhi Archives, 1 to 3 pm; and Electrical Overseer Sub Inspector, Post Code 45/26, Labour Department, '
            '5 to 7 pm.\n\n'
            'The exam centre, date and timing were printed on each candidate\'s e-admit card. The exams are now over. '
            'Answer keys and results will be posted on dsssb.delhi.gov.in, so keep your roll number and login '
            'details safe.'
        ),
        'instructions': (
            'The exams were held on 14 and 15 December 2026.\n'
            'Keep your admit card and login details for the answer key and result.\n'
            'Watch dsssb.delhi.gov.in for the answer key objection link.'
        ),
    },
    {
        # Source: isro.gov.in/ISTRACRecruitment4.html - Advertisement ISTRAC:02:2026 dated 27.06.2026; "Download
        # Skill Test Admit Card for shortlisted candidates"; ten lists of candidates shortlisted for the skill test
        # (dated 18.11.2026, results of the CBT held on 25.09.2026) with document verification and skill test dates
        'slug': 'isro-istrac-02-2026-skill-test-admit-card',
        'exam_name': 'ISRO ISTRAC Skill Test 2026 (Technician-B, Technical Assistant and Other Posts, Advt 02/2026)',
        'organization': 'isro',
        'category': 'engineering',
        'exam_date': datetime.date(2026, 12, 16),
        'admit_card_date': datetime.date(2026, 12, 7),
        'download_link': 'https://cdn.digialm.com/EForms/configuredHtml/1258/96897/login.html',
        'exam_duration': 'One day',
        'description': (
            'The ISRO Telemetry, Tracking and Command Network (ISTRAC), Bengaluru, has published the lists of '
            'candidates shortlisted for the skill test after the computer-based test held on 25 September 2026, '
            'under Advertisement No. ISTRAC:02:2026 dated 27 June 2026. The skill test admit card link is on the '
            'ISTRAC recruitment page on isro.gov.in.\n\n'
            'Document verification is held the day before the skill test (on the same day for Technical Assistant '
            'Mechanical), in the Front Office Conference Hall, ISTRAC, Plot 12 and 13, 3rd Main, 2nd Phase, Peenya '
            'Industrial Area, Bengaluru 560058. The skill test is held at the same place.\n\n'
            'Skill test dates by post:\n'
            'Technician-B Carpenter (002), Draughtsman-B Civil (003) and Draughtsman-B Mechanical (004): 8 December '
            '2026, report at 6:30 am.\n'
            'Scientific Assistant Computer Science (007) and Mathematics (008): 9 December 2026, report at 8:00 am.\n'
            'Technical Assistant Mechanical (006): 10 December 2026, report at 7:30 am.\n'
            'Library Assistant-A (009) and Cook-A (010): 11 December 2026, report at 8:00 am.\n'
            'Technical Assistant Electronics (005): 15 December 2026, report at 7:30 am.\n'
            'Technician-B Electronic Mechanic (001): 16 December 2026, report at 8:00 am.\n\n'
            'The skill test is qualifying in ISRO recruitment; the final selection list is made from the written '
            'test marks of those who pass it. The bio-data and declaration forms to bring are on the same page.'
        ),
        'instructions': (
            'Find your roll number in the shortlist for your post code on isro.gov.in.\n'
            'Bring the skill test admit card, the filled bio-data and declaration forms and your original documents.\n'
            'The skill tests ran from 8 to 16 December 2026 in Bengaluru.'
        ),
    },
    {
        # Source: BSEH press note, Circular No. 29 dated 18.12.2026 (bseh.org.in/uploads/files/
        # b15973f37f27f95289237266da1a1898.pdf, "Press Note regarding HTET-2026"): exam 26.12.2026 (Sat) and
        # 27.12.2026 (Sun); admit card on www.bseh.org.in from 19.12.2026; reporting 2 h 10 min early; items
        # allowed and banned; scribe procedure (SPL-1, SPL-2, Appendix-G)
        'slug': 'htet-2026-admit-card',
        'exam_name': 'HTET 2026 Admit Card (Haryana TET, Exam 26 and 27 December)',
        'organization': 'bseh',
        'category': 'teaching',
        'exam_date': datetime.date(2026, 12, 26),
        'exam_end_date': datetime.date(2026, 12, 27),
        'admit_card_date': datetime.date(2026, 12, 19),
        'download_link': 'https://bseh.org.in/home',
        'exam_duration': '',
        'description': (
            'The Board of School Education Haryana (BSEH), Bhiwani, will hold the Haryana Teacher Eligibility Test '
            '(HTET) 2026 on Saturday 26 December and Sunday 27 December 2026. According to the Board\'s press note '
            '(Circular No. 29, dated 18 December 2026), eligible candidates can download their admit card from the '
            'Board\'s official website, bseh.org.in, from 19 December 2026.\n\n'
            'What to take to the centre: a colour print of the admit card, which has a Centre copy and a Candidate '
            'copy. Paste on both the same colour photo you uploaded while registering and sign it yourself '
            '(self-attested). Also take a black ball point pen and the original of the photo identity card you gave '
            'in your application, which is also printed on the admit card.\n\n'
            'Reporting time: reach the centre 2 hours 10 minutes before the exam starts. Every candidate is checked '
            'with a metal detector at the gate, and biometric data is captured, so arriving late can cost you entry. '
            'The exam centre and the subject cannot be changed.\n\n'
            'Not allowed inside: jewellery of any metal (rings, earrings, chains, necklaces, pendants, brooches and '
            'the like), cameras, watches, calculators, mobile phones, pagers, Bluetooth devices, earphones, purses, '
            'log tables, health bands, any electronic gadget, plastic pouches, blank or printed paper and written '
            'chits. Women candidates may wear a mangalsutra, bindi and sindoor, and baptised Sikh candidates may '
            'carry their religious symbols.\n\n'
            'Scribe: a blind candidate, or one with a disability of 40% or more who cannot write, can ask for a '
            'scribe. Fill the SPL-1, SPL-2 and Appendix-G forms from bseh.org.in after the admit card is out, with a '
            'certificate from the Medical Board or Chief Medical Officer (CMO) and two passport-size photos of the '
            'scribe, whose education must not be above Class 12. Submit them at the Board headquarters up to five '
            'days before the exam (9 am to 4:30 pm), or to the centre superintendent up to two days before the exam '
            '(1 pm to 4 pm).\n\n'
            'BSEH is also holding a separate Special HTET on 10 January 2027 only for in-service government '
            'teachers of Haryana; it has its own registration portal.'
        ),
        'instructions': (
            'Download the admit card from bseh.org.in from 19 December and print it in colour.\n'
            'Paste your registration photo on both copies and self-attest them.\n'
            'Carry a black ball point pen and your original photo ID.\n'
            'Reach the centre 2 hours 10 minutes before the exam; no jewellery or electronic items.'
        ),
    },
]


ORG_NAMES = {'ssc': 'Staff Selection Commission', 'nta': 'NTA',
             'cbse': 'Central Board of Secondary Education (CBSE)',
             'kvs': 'Kendriya Vidyalaya Sangathan (KVS)',
             'ukpsc': 'Uttarakhand Public Service Commission (UKPSC)'}


def org_for(slug):
    """The organisation by slug, or by its full name if it was added under another slug."""
    org = Organization.objects.filter(slug=slug).first()
    if org is None and slug in ORG_NAMES:
        org = Organization.objects.filter(name__iexact=ORG_NAMES[slug]).first()
    return org


class Command(BaseCommand):
    help = 'Add results and admit cards written from official notices'

    def too_long(self, model, data):
        """Postgres rejects over-long values and would stop the deploy; SQLite does not check."""
        limits = {f.name: f.max_length for f in model._meta.fields if f.max_length}
        bad = [k for k, v in data.items() if isinstance(v, str) and limits.get(k) and len(v) > limits[k]]
        if bad:
            self.stderr.write(f"  Skipped {data['slug']}: too long for the database: {', '.join(bad)}")
        return bool(bad)

    def handle(self, *args, **options):
        new_urls = []
        # Conducting bodies these posts need, in case the database does not have them yet
        # (names are unique too, so look for either before creating; a clash would stop the deploy)
        for slug, name, website in [('ssc', 'Staff Selection Commission', 'https://ssc.gov.in'),
                                    ('nabard', 'NABARD', 'https://www.nabard.org'),
                                    ('nta', 'NTA', 'https://nta.ac.in'),
                                    ('cbse', 'Central Board of Secondary Education (CBSE)', 'https://www.cbse.gov.in'),
                                    ('nicl', 'National Insurance Company Limited (NICL)', 'https://nationalinsurance.nic.co.in'),
                                    ('upessc', 'Uttar Pradesh Education Service Selection Commission (UPESSC)', 'https://upessc.up.gov.in'),
                                    ('kvs', 'Kendriya Vidyalaya Sangathan (KVS)', 'https://kvsangathan.nic.in'),
                                    ('ukpsc', 'Uttarakhand Public Service Commission (UKPSC)', 'https://psc.uk.gov.in'),
                                    ('allahabad-high-court', 'Allahabad High Court', 'https://allahabadhighcourt.in'),
                                    ('iit-madras', 'Indian Institute of Technology Madras', 'https://www.iitm.ac.in'),
                                    ('isro', 'Indian Space Research Organisation (ISRO)', 'https://www.isro.gov.in'),
                                    ('bseh', 'Board of School Education Haryana (BSEH), Bhiwani', 'https://bseh.org.in'),
                                    ('seb-gujarat', 'State Examination Board (SEB), Gujarat', 'https://www.sebexam.org'),
                                    ('cisf', 'Central Industrial Security Force (CISF)', 'https://cisfrectt.cisf.gov.in'),
                                    ('cwc', 'Central Warehousing Corporation (CWC)', 'https://cwceportal.com'),
                                    ('ossc', 'Odisha Staff Selection Commission (OSSC)', 'https://www.ossc.gov.in'),
                                    ('delhi-high-court', 'Delhi High Court', 'https://delhihighcourt.nic.in')]:
            if not Organization.objects.filter(slug=slug).exists() and \
                    not Organization.objects.filter(name__iexact=name).exists():
                Organization.objects.create(slug=slug, name=name, website=website)

        for data in RESULTS:
            if self.too_long(ExamResult, data):
                continue
            org = org_for(data['organization'])
            if org is None:
                self.stdout.write(self.style.WARNING(f"  SKIP (no org {data['organization']}): {data['slug']}"))
                continue
            obj, created = upsert(ExamResult, 
                slug=data['slug'],
                defaults={
                    'exam_name': data['exam_name'],
                    'organization': org,
                    'exam_category': ExamCategory.objects.filter(slug=data['category']).first(),
                    'exam_year': data['exam_year'],
                    'result_date': data['result_date'],
                    'total_posts': data['total_posts'],
                    'result_pdf_link': data['result_pdf_link'],
                    'description': data['description'],
                    'meta_description': data['meta_description'],
                    'selected_candidates': data.get('selected_candidates'),
                    'summary_hi': data.get('summary_hi', ''),
                    'is_official': True,
                },
            )
            self.stdout.write(f"  {'Created' if created else 'Updated'} result: {obj.exam_name}")
            if created:
                new_urls.append(f'{SITE_URL}/content/result/{obj.pk}/')

        # One page per exam: an older stage points at the newer page, which then covers its history
        for data in RESULTS:
            newer = ExamResult.objects.filter(slug=data['superseded_by']).first() if data.get('superseded_by') else None
            ExamResult.objects.filter(slug=data['slug']).exclude(superseded_by=newer).update(superseded_by=newer)

        for data in ADMIT_CARDS:
            if self.too_long(AdmitCard, data):
                continue
            org = org_for(data['organization'])
            if org is None:
                self.stdout.write(self.style.WARNING(f"  SKIP (no org {data['organization']}): {data['slug']}"))
                continue
            obj, created = upsert(AdmitCard, 
                slug=data['slug'],
                defaults={
                    'exam_name': data['exam_name'],
                    'organization': org,
                    'exam_category': ExamCategory.objects.filter(slug=data['category']).first(),
                    'exam_date': data['exam_date'],
                    'exam_end_date': data.get('exam_end_date'),
                    'admit_card_date': data['admit_card_date'],
                    'download_link': data['download_link'],
                    'exam_duration': data['exam_duration'],
                    'description': data['description'],
                    'instructions': data['instructions'],
                },
            )
            self.stdout.write(f"  {'Created' if created else 'Updated'} admit card: {obj.exam_name}")
            if created:
                new_urls.append(f'{SITE_URL}/content/admit-card/{obj.pk}/')

        if new_urls:
            # Google's Indexing API only covers job pages, so these go to IndexNow (Bing and others)
            result = notify(new_urls + [f'{SITE_URL}/content/results/', f'{SITE_URL}/content/admit-cards/'],
                            google=False, background=False)
            if result:
                self.stdout.write(f'    search ping: {result}')

        self.stdout.write(self.style.SUCCESS('Done. Verified results and admit cards.'))
