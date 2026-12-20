"""
Hindi / English switch for the site interface.

The visitor's choice is kept in a cookie, so page addresses never change and
Google (which has no cookie) always sees the English page: there is no second,
machine-translated copy of any page. Only interface text (menus, buttons,
labels) is translated here, by hand; post content stays as written, and posts
with a Hindi summary show it near the top.
"""
from django.http import HttpResponseRedirect
from django.utils.http import url_has_allowed_host_and_scheme

LANG_COOKIE = 'sn_lang'

HI = {
    # Top strip and header
    'Independent website – not a government site': 'स्वतंत्र वेबसाइट – सरकारी वेबसाइट नहीं',
    'Text size': 'अक्षर का आकार',
    'Independent Job Updates': 'स्वतंत्र नौकरी अपडेट',
    'Search jobs, exams, guides...': 'नौकरी, परीक्षा, गाइड खोजें...',
    'Search': 'खोजें',
    # Menus
    'Home': 'होम',
    'Jobs': 'नौकरियाँ',
    'Latest Jobs': 'नवीनतम नौकरियाँ',
    'Admit Card': 'एडमिट कार्ड',
    'Admit Cards': 'एडमिट कार्ड',
    'Results': 'परिणाम',
    'Exam Results': 'परीक्षा परिणाम',
    'Answer Key': 'उत्तर कुंजी',
    'Answer Keys': 'उत्तर कुंजी',
    'Eligible Jobs': 'योग्य नौकरियाँ',
    'Preparation': 'तैयारी',
    'Exam Preparation': 'परीक्षा की तैयारी',
    'Syllabus': 'पाठ्यक्रम',
    'Exam Guides': 'परीक्षा गाइड',
    'Guides': 'गाइड',
    'Board': 'बोर्ड',
    'Board Results': 'बोर्ड परिणाम',
    'Scholarships': 'छात्रवृत्ति',
    'Alerts': 'सूचनाएँ',
    'Notifications': 'सूचनाएँ',
    'Online Forms': 'ऑनलाइन फॉर्म',
    'FAQ': 'सामान्य प्रश्न',
    'More': 'और',
    'Jobs by qualification': 'योग्यता के अनुसार नौकरियाँ',
    '10th / ITI Jobs': '10वीं / ITI नौकरियाँ',
    '12th Jobs': '12वीं नौकरियाँ',
    'Graduate Jobs': 'स्नातक नौकरियाँ',
    'Engineering Jobs': 'इंजीनियरिंग नौकरियाँ',
    'PG / CA / MBA Jobs': 'PG / CA / MBA नौकरियाँ',
    'Closed Jobs': 'बंद भर्तियाँ',
    'About Us': 'हमारे बारे में',
    'Editorial Team': 'संपादकीय टीम',
    'Contact Us': 'संपर्क करें',
    'Privacy Policy': 'गोपनीयता नीति',
    'Terms of Service': 'सेवा की शर्तें',
    'Disclaimer': 'अस्वीकरण',
    # Footer
    'Government job notifications, results and preparation guides for aspirants across India':
        'पूरे भारत के अभ्यर्थियों के लिए सरकारी नौकरी की सूचनाएँ, परिणाम और तैयारी गाइड',
    'Join our Telegram channel': 'हमारे Telegram चैनल से जुड़ें',
    'Quick Links': 'मुख्य लिंक',
    'Support': 'सहायता',
    'independence_note': ('सरकारी नौकरी (Sarkari Naukri) एक स्वतंत्र वेबसाइट है। यह सरकारी वेबसाइट नहीं है और किसी सरकारी '
                          'विभाग या भर्ती संस्था से जुड़ी नहीं है। हमेशा आधिकारिक अधिसूचना जाँचें और केवल हर पोस्ट में '
                          'दी गई आधिकारिक वेबसाइट पर ही आवेदन करें।'),
    'All rights reserved.': 'सर्वाधिकार सुरक्षित।',
    # Language switch notes
    'hi_mode_note': 'हिंदी मोड: मेनू हिंदी में हैं, पोस्ट का पूरा विवरण अंग्रेज़ी में है।',
    'no_hi_summary': ('इस पोस्ट का हिंदी सार अभी उपलब्ध नहीं है। नीचे का विवरण अंग्रेज़ी में है; मुख्य तारीखें और '
                      'आंकड़े ऊपर की तालिका में देखें।'),
    # Homepage
    'Latest': 'नवीनतम',
    'Job': 'नौकरी',
    'Result': 'परिणाम',
    'hp_title': 'सरकारी नौकरी 2026: नवीनतम सरकारी नौकरियाँ, एडमिट कार्ड और परिणाम',
    'hp_sub': 'स्वतंत्र वेबसाइट · हर पोस्ट आधिकारिक अधिसूचना से लिखी गई · सरकारी वेबसाइट नहीं',
    'Find jobs I can apply for': 'मेरे लिए योग्य नौकरियाँ खोजें',
    'Telegram alerts': 'Telegram अलर्ट',
    'Last date': 'अंतिम तिथि',
    'Exam': 'परीक्षा',
    'Exam held': 'परीक्षा हो चुकी',
    'Result & Answer Key': 'परिणाम और उत्तर कुंजी',
    'View all jobs': 'सभी नौकरियाँ देखें',
    'View all admit cards': 'सभी एडमिट कार्ड देखें',
    'View all results': 'सभी परिणाम देखें',
    'New job posts appear here as soon as they are published.': 'नई भर्तियाँ प्रकाशित होते ही यहाँ दिखेंगी।',
    'Admit cards appear here when recruiters release them.': 'एडमिट कार्ड जारी होने पर यहाँ दिखेंगे।',
    'Results and answer keys appear here when they are declared.': 'परिणाम और उत्तर कुंजी घोषित होने पर यहाँ दिखेंगी।',
    'Important Links': 'महत्वपूर्ण लिंक',
    'Eligibility Finder': 'योग्यता खोजक',
    'Closing Soon': 'जल्द बंद होने वाली',
    'Exam Dates': 'परीक्षा तिथियाँ',
    'Free Tools': 'मुफ़्त टूल',
    'About': 'जानकारी',
    'Jobs by Qualification': 'योग्यता के अनुसार नौकरियाँ',
    'open': 'खुली',
    '10th / ITI': '10वीं / ITI',
    '12th Pass': '12वीं पास',
    'Graduate': 'स्नातक',
    'Engineering': 'इंजीनियरिंग',
    'PG / CA / MBA': 'PG / CA / MBA',
    'All Jobs': 'सभी नौकरियाँ',
    'Today': 'आज',
    '1 day': '1 दिन',
    'days': 'दिन',
    'No deadlines in the next 10 days. See all open jobs for later dates.':
        'अगले 10 दिनों में कोई अंतिम तिथि नहीं। बाद की तिथियों के लिए सभी खुली नौकरियाँ देखें।',
    'Upcoming Exam Dates': 'आने वाली परीक्षा तिथियाँ',
    'Exam dates appear here once a recruiter announces them.': 'भर्ती संस्था के घोषित करते ही परीक्षा तिथियाँ यहाँ दिखेंगी।',
    "Dates are as announced in the official notices and can change. Always confirm on the recruiter's website.":
        'तिथियाँ आधिकारिक सूचनाओं के अनुसार हैं और बदल सकती हैं। भर्ती संस्था की वेबसाइट पर ज़रूर पुष्टि करें।',
    'Important Notices': 'महत्वपूर्ण सूचनाएँ',
    'All Notices': 'सभी सूचनाएँ',
    'Exam Guides by Topic': 'विषय के अनुसार परीक्षा गाइड',
    'All Guides': 'सभी गाइड',
    'View all': 'सभी देखें',
    'Closes today': 'आज अंतिम दिन',
    '1 day left': '1 दिन बाकी',
    'Preparation Tips': 'तैयारी के टिप्स',
    'Career and Salary': 'करियर और वेतन',
    "Recently Closed: What's Next": 'हाल ही में बंद: आगे क्या',
    'About Sarkari Naukri': 'सरकारी नौकरी (Sarkari Naukri) के बारे में',
    'hp_about': ('सरकारी नौकरी (Sarkari Naukri) पूरे भारत के छात्रों के लिए केंद्र और राज्य सरकार की नौकरियाँ, परिणाम और '
                 'एडमिट कार्ड की जानकारी देती है। हर पोस्ट हमारी संपादकीय टीम भर्ती संस्था की आधिकारिक अधिसूचना से लिखती है: '
                 'हम पद, योग्यता, आयु सीमा, शुल्क, चयन प्रक्रिया और तिथियाँ जाँचते हैं, उन्हें सरल भाषा में समझाते हैं और '
                 'आवेदन के लिए आधिकारिक वेबसाइट का लिंक देते हैं। हम दूसरी जॉब वेबसाइटों से कॉपी नहीं करते और किसी सरकारी '
                 'संस्था से जुड़े नहीं हैं।'),
    'Free Tools for Exam Candidates': 'परीक्षार्थियों के लिए मुफ़्त टूल',
    'Job Eligibility Finder': 'नौकरी योग्यता खोजक',
    'Which open jobs fit your age and qualification': 'आपकी आयु और योग्यता के अनुसार कौन-सी नौकरियाँ खुली हैं',
    'Age Eligibility Calculator': 'आयु पात्रता कैलकुलेटर',
    'Your age on the cut-off date, with OBC, SC/ST and PwBD relaxation': 'कट-ऑफ तिथि पर आपकी आयु, OBC, SC/ST और दिव्यांग छूट के साथ',
    'Photo & Signature Resizer': 'फोटो और हस्ताक्षर रीसाइज़र',
    'Exact pixels and KB for online application forms': 'ऑनलाइन आवेदन फॉर्म के लिए सही पिक्सेल और KB',
    'SSC Typing Test': 'SSC टाइपिंग टेस्ट',
    'Timed practice with net WPM and KDPH against 35 WPM': '35 WPM के लक्ष्य के साथ समयबद्ध अभ्यास (नेट WPM और KDPH)',
    'Hindi Typing Test': 'हिंदी टाइपिंग टेस्ट',
    'Unicode InScript or Remington practice against 30 WPM': '30 WPM के लक्ष्य के साथ यूनिकोड इनस्क्रिप्ट या रेमिंगटन अभ्यास',
    'In-Hand Salary Calculator': 'इन-हैंड वेतन कैलकुलेटर',
    '7th Pay Commission pay after DA, HRA, NPS and tax': 'DA, HRA, NPS और टैक्स के बाद 7वें वेतन आयोग का वेतन',
    'Exam Score Calculator': 'परीक्षा अंक कैलकुलेटर',
    'Your marks from the answer key, with negative marking': 'उत्तर कुंजी से आपके अंक, नेगेटिव मार्किंग सहित',
    'CGPA to Percentage': 'CGPA से प्रतिशत',
    'CBSE, AICTE and university formulas, checked against 60%': 'CBSE, AICTE और विश्वविद्यालय फ़ॉर्मूले, 60% से तुलना सहित',
    'Exam Countdown': 'परीक्षा उलटी गिनती',
    'Days left to exams and to the last dates to apply': 'परीक्षा और आवेदन की अंतिम तिथि तक बचे दिन',
    'Open Jobs by Category': 'श्रेणी के अनुसार खुली नौकरियाँ',
    'Current vacancies grouped by type of recruiter': 'भर्ती संस्था के प्रकार के अनुसार मौजूदा रिक्तियाँ',
    'open job': 'खुली नौकरी',
    'open jobs': 'खुली नौकरियाँ',
    # Job and result pages
    'Government Jobs': 'सरकारी नौकरियाँ',
    'Active': 'चालू',
    'Official': 'आधिकारिक',
    'Closed': 'बंद',
    'Update': 'अपडेट',
    'Checked against the official notice': 'आधिकारिक अधिसूचना से जाँचा गया',
    'Source': 'स्रोत',
    'Last updated': 'अंतिम अपडेट',
    'Apply only on the': 'आवेदन केवल',
    'official website': 'आधिकारिक वेबसाइट',
    'Organization': 'संस्था',
    'State': 'राज्य',
    'Category': 'श्रेणी',
    'Total Posts': 'कुल पद',
    'Level': 'स्तर',
    'Group': 'ग्रुप',
    'Qualification': 'योग्यता',
    'Age Limit': 'आयु सीमा',
    'Years': 'वर्ष',
    'Salary': 'वेतन',
    'a month': 'प्रति माह',
    'Start Date': 'आवेदन शुरू',
    'Last Date': 'अंतिम तिथि',
    'Exam Date': 'परीक्षा तिथि',
    'Application Fee': 'आवेदन शुल्क',
    'Eligibility': 'योग्यता',
    'Description': 'विवरण',
    'Exam Year': 'परीक्षा वर्ष',
    'Result Date': 'परिणाम तिथि',
    'Selected': 'चयनित',
    'Result Declared': 'परिणाम घोषित',
    'About This Result': 'इस परिणाम के बारे में',
    # Study plans
    'Study Plan': 'अध्ययन योजना',
    # SSC CGL maths practice
    'CGL Maths': 'CGL गणित',
    'CGL Reasoning': 'CGL रीज़निंग',
    'Exam pattern': 'परीक्षा पैटर्न',
    'More practice': 'और अभ्यास',
    'Daily Quiz': 'दैनिक क्विज़',
    'practice questions': 'अभ्यास प्रश्न',
    'Must-know rules': 'ज़रूरी नियम',
    'Time-saving shortcuts': 'समय बचाने वाले शॉर्टकट',
    'Traps examiners set': 'परीक्षा में आम जाल',
    'Worked examples': 'हल किए गए उदाहरण',
    'Practice questions': 'अभ्यास प्रश्न',
    'Show answer': 'उत्तर देखें',
    'Retry the wrong ones': 'गलत प्रश्न दोबारा करें',
    "Today's 10-question quiz": 'आज की 10 प्रश्नों की क्विज़',
    'More CGL maths practice': 'CGL गणित का और अभ्यास',
    'Full syllabus': 'पूरा पाठ्यक्रम',
    'day streak (one rest day a week allowed)': 'दिन लगातार (हफ्ते में एक दिन छुट्टी की छूट)',
    'practice questions answered': 'अभ्यास प्रश्न हल किए',
    'answered correctly': 'सही उत्तर',
    'Start with these topics': 'इन टॉपिक से शुरू करें',
    'Revise today': 'आज दोहराएं',
    'Exam pattern for maths': 'गणित का परीक्षा पैटर्न',
    'Official syllabus, topic by topic': 'आधिकारिक पाठ्यक्रम, टॉपिक के अनुसार',
    'Not started': 'शुरू नहीं किया',
    'Started': 'शुरू किया',
    'Most answers right': 'ज़्यादातर उत्तर सही',
    'Practice': 'अभ्यास',
    'Tutorial': 'ट्यूटोरियल',
    'How to use this page': 'इस पेज का उपयोग कैसे करें',
    'questions': 'प्रश्न',
    'about 10 minutes': 'लगभग 10 मिनट',
    'new set every day': 'हर दिन नया सेट',
    'your score today': 'आज का आपका स्कोर',
    'Challenge a friend': 'दोस्त को चुनौती दें',
    'Share': 'शेयर करें',
    'See your syllabus progress': 'पाठ्यक्रम में अपनी प्रगति देखें',
    'weeks': 'सप्ताह',
    'Week': 'सप्ताह',
    'How each week runs': 'हर सप्ताह कैसे पढ़ें',
    'Week-by-week timetable': 'सप्ताह-वार समय सारणी',
    'Daily timetable': 'रोज़ की समय सारणी',
    'Sunday test': 'रविवार टेस्ट',
    'Mock tests': 'मॉक टेस्ट',
    'Study plans for other exams': 'अन्य परीक्षाओं की अध्ययन योजना',
    'Back to': 'वापस',
    'Read this week': 'इस सप्ताह पढ़ें',
    # SSC CGL mock test
    'CGL Mock Test': 'CGL मॉक टेस्ट',
    'marks': 'अंक',
    'minutes': 'मिनट',
    'no sign-up': 'साइन-अप ज़रूरी नहीं',
    'Start the test': 'टेस्ट शुरू करें',
    'Resume the test': 'टेस्ट फिर से जारी करें',
    'Start again': 'फिर से शुरू करें',
    'How to get the most from a mock': 'मॉक टेस्ट का पूरा फ़ायदा कैसे लें',
    'Your past attempts': 'आपके पिछले प्रयास',
    'Instructions': 'निर्देश',
    'Save & Next': 'सेव करें और आगे',
    'Mark for review & Next': 'रिव्यू के लिए मार्क करें और आगे',
    'Clear response': 'उत्तर हटाएं',
    'Previous': 'पिछला',
    'Submit section': 'सेक्शन सबमिट करें',
    'Not visited': 'नहीं देखा',
    'Not answered': 'उत्तर नहीं दिया',
    'Answered': 'उत्तर दिया',
    'Marked for review': 'रिव्यू के लिए मार्क',
    'Answered and marked (will be counted)': 'उत्तर दिया और मार्क किया (गिना जाएगा)',
    'Your score card': 'आपका स्कोर कार्ड',
    'All mock tests': 'सभी मॉक टेस्ट',
    'Take it again': 'फिर से दें',
    'Answers and explanations': 'उत्तर और व्याख्या',
    'Ready for a full test?': 'पूरे टेस्ट के लिए तैयार?',
    'CGL GK': 'CGL सामान्य ज्ञान',
    'CGL English': 'CGL अंग्रेज़ी',
    'Free SSC CGL practice': 'मुफ़्त SSC CGL अभ्यास',
    'Maths': 'गणित',
    'Reasoning': 'रीज़निंग',
    'General Awareness': 'सामान्य जागरूकता',
    'English': 'अंग्रेज़ी',
    'Topic-wise questions': 'टॉपिक के अनुसार प्रश्न',
    'Polity, history, science': 'राजव्यवस्था, इतिहास, विज्ञान',
    'Grammar, vocabulary': 'व्याकरण, शब्दावली',
    'Full mock test': 'पूरा मॉक टेस्ट',
    '100 questions, timed': '100 प्रश्न, समय के साथ',
    'All exam preparation': 'सभी परीक्षाओं की तैयारी',
    'Syllabus and study plans': 'सिलेबस और पढ़ाई की योजना',
    'Daily quiz': 'दैनिक क्विज़',
    'original questions with explanations; your progress stays in this browser.': 'व्याख्या सहित मौलिक प्रश्न; आपकी प्रगति इसी ब्राउज़र में रहती है।',
}


def t(text, hindi):
    """Hindi text for a key when Hindi mode is on; otherwise the English text.
    Keys without a Hindi entry fall back to English rather than breaking."""
    if hindi:
        return HI.get(text, text)
    return text


def language_context(request):
    return {'hindi': request.COOKIES.get(LANG_COOKIE) == 'hi'}


def set_language(request):
    """Switch the interface language and go back to the page the visitor was on."""
    to = request.GET.get('to')
    nxt = request.GET.get('next') or '/'
    if not url_has_allowed_host_and_scheme(nxt, allowed_hosts={request.get_host()}, require_https=request.is_secure()):
        nxt = '/'
    resp = HttpResponseRedirect(nxt)
    resp['X-Robots-Tag'] = 'noindex'
    if to == 'hi':
        resp.set_cookie(LANG_COOKIE, 'hi', max_age=365 * 24 * 3600, samesite='Lax', secure=request.is_secure())
    else:
        resp.delete_cookie(LANG_COOKIE)
    return resp
