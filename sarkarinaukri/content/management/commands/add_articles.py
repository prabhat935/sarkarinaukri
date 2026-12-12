import datetime
from django.core.management.base import BaseCommand
from content.models import Article
from content.seeding import upsert


ARTICLES = [
    {
        'title': 'How to Apply for Government Jobs Online: Complete Step-by-Step Guide',
        'slug': 'how-to-apply-government-jobs-online',
        'category': 'career',
        'published_date': datetime.date(2026, 5, 1),
        'excerpt': 'A complete step-by-step guide to applying for government jobs online in India — from finding the official notification to submitting your application and avoiding common mistakes.',
        'meta_description': 'Learn how to apply for government jobs online in India. Step-by-step guide: registration, form filling, document upload, fee payment, and common mistakes.',
        'content': """
<p>Applying for government jobs online has become the standard process across India. Whether you are targeting SSC, UPSC, IBPS, or any state recruitment board, the application process follows a broadly similar pattern. This guide walks you through every step so you can apply confidently without missing deadlines or making costly mistakes.</p>

<h2>Step 1: Find the Official Notification</h2>
<p>Always start by locating the official recruitment notification from the organization's website — ssc.gov.in for SSC exams, upsc.gov.in for UPSC, ibps.in for IBPS bank exams, and the state commission's own site for state jobs. Never rely on third-party websites for notification details, as they may have errors or outdated information.</p>
<p>Read the official notification PDF from start to finish. It contains everything you need: vacancy count, post details, eligibility criteria, important dates, application fee, selection process, and exam pattern.</p>

<h2>Step 2: Verify Your Eligibility</h2>
<p>Before starting the application, confirm you meet every eligibility requirement:</p>
<ul>
<li><strong>Educational qualification:</strong> Exact degree and subject requirements</li>
<li><strong>Age limit:</strong> Check the date your age is counted on. Every notification names its own date (for example 1 July 2026 for UKSSSC's 2026 posts and 16 December 2026 for Gujarat Police), so never assume 1 January</li>
<li><strong>Nationality:</strong> Most posts require Indian citizenship</li>
<li><strong>Category relaxation:</strong> SC, ST, OBC and disabled candidates usually get extra years on the upper age limit (EWS candidates do not), and fee exemptions differ from one recruiter to another</li>
</ul>
<p>Applying without meeting eligibility criteria results in rejection during document verification, wasting your time and application fee.</p>

<h2>Step 3: Register on the Official Portal</h2>
<p>Most recruitment boards require a one-time registration before you can fill the application. You will need:</p>
<ul>
<li>A valid email address — create a dedicated one for government job applications</li>
<li>An active mobile number — keep it active throughout the recruitment cycle</li>
<li>Basic personal details as per your 10th certificate</li>
</ul>
<p>After registration, save your registration number and password in a secure place. You will need them to log in and fill the main application form.</p>

<h2>Step 4: Fill the Application Form Carefully</h2>
<p>Take your time with this step. The main application form typically includes:</p>
<ul>
<li>Personal details — name exactly as per 10th certificate, date of birth, father's name, mother's name</li>
<li>Educational qualifications with marks and passing year</li>
<li>Category details (General/OBC/SC/ST/EWS)</li>
<li>Exam centre preferences</li>
<li>Communication address with PIN code</li>
</ul>
<p>Double-check every field before proceeding. Spelling errors in your name or wrong date of birth can cause serious problems at the document verification stage and may lead to cancellation of candidature.</p>

<h2>Step 5: Upload Required Documents</h2>
<p>Government job applications typically require:</p>
<ul>
<li><strong>Photograph:</strong> Recent passport-size photo in JPEG format, usually 10–100 KB, with specific dimension requirements (e.g., 3.5×4.5 cm)</li>
<li><strong>Signature:</strong> On plain white paper using a blue or black pen, scanned at 200 DPI</li>
<li><strong>Left thumb impression:</strong> Required for some recruitment boards</li>
<li><strong>Category certificate:</strong> If applying under reserved category</li>
</ul>
<p>Always check the exact specifications stated in the notification for file format, size, and dimensions. Prepare all documents before starting the application so you are not rushing.</p>

<h2>Step 6: Pay the Application Fee</h2>
<p>Most government exams charge an application fee ranging from ₹100 to ₹500. Accepted payment methods include net banking, debit/credit card, UPI, and SBI Challan for some boards.</p>
<p>SC/ST candidates, female applicants, and persons with disabilities often get full or partial fee exemption — check the notification carefully. Always take a screenshot or printout of the payment confirmation page immediately after paying.</p>

<h2>Step 7: Submit and Save Your Confirmation</h2>
<p>After submitting the form, immediately:</p>
<ul>
<li>Download and save the application form as a PDF</li>
<li>Note down your application/form number</li>
<li>Save the fee payment reference number</li>
<li>Take a printout of the completed application</li>
</ul>
<p>Many candidates skip this step and then struggle to retrieve their details when admit cards are released. Keep all these documents in a dedicated folder on your computer and a physical printout file.</p>

<h2>Common Mistakes to Avoid</h2>
<ul>
<li>Applying on the last day — government servers often crash due to heavy traffic; apply at least 5 days before the deadline</li>
<li>Uploading a photograph in the wrong format or with incorrect dimensions</li>
<li>Entering the wrong category — this cannot be corrected easily after submission</li>
<li>Not reading the notification and missing important instructions</li>
<li>Using a date of birth that does not match your 10th certificate</li>
</ul>

<h2>Pro Tips for Successful Applications</h2>
<ul>
<li>Apply early — at least 7–10 days before the closing date</li>
<li>Use a laptop or desktop computer rather than a mobile phone for accurate form filling</li>
<li>Keep a spreadsheet with form numbers, fee receipts, and exam dates for all applications</li>
<li>Set calendar reminders for admit card release dates and exam dates</li>
<li>Subscribe to official SMS/email alerts from the recruiting organization</li>
<li>Check your registered email regularly for updates and communication from the board</li>
</ul>

<p>Following these steps systematically will ensure your application is complete, accurate, and submitted on time. The most important habit is to read the notification thoroughly before starting — it contains all the answers you need.</p>
""",
    },
    {
        'title': 'SSC CGL 2026: Complete Guide to Eligibility, Exam Pattern, and Preparation',
        'slug': 'ssc-cgl-2026-complete-guide',
        'category': 'exam-guide',
        'published_date': datetime.date(2026, 5, 2),
        'excerpt': 'Everything you need to know about SSC CGL 2026 — posts offered, eligibility criteria, exam pattern for Tier I and Tier II, salary structure, and a proven preparation strategy.',
        'meta_description': 'SSC CGL 2026 complete guide: eligibility, exam pattern, salary, best books, and preparation strategy for Tier I and Tier II by Staff Selection Commission.',
        'content': """
<p>The Staff Selection Commission Combined Graduate Level (SSC CGL) examination is one of the most competitive and popular government exams in India. Conducted by the Staff Selection Commission, it recruits graduates for Group B and Group C posts across dozens of central government ministries and departments. This guide covers everything you need to know to start your SSC CGL preparation.</p>

<h2>Posts Offered Through SSC CGL 2026</h2>
<p>SSC CGL offers recruitment to over 20 different posts. The most sought-after include:</p>
<ul>
<li><strong>Income Tax Inspector (CBDT):</strong> Level 7, ₹44,900 basic pay</li>
<li><strong>Central Excise Inspector (CBIC):</strong> Level 7, ₹44,900 basic pay</li>
<li><strong>Assistant Section Officer (MEA, CSS, AFHQ):</strong> Level 7</li>
<li><strong>Assistant Audit Officer / Accounts Officer (CAG):</strong> Level 8, ₹47,600 basic pay</li>
<li><strong>Junior Statistical Officer (M/o Statistics):</strong> Level 6, requires Statistics in graduation</li>
<li><strong>Statistical Investigator Grade-II (RGI):</strong> Level 6</li>
<li><strong>Sub-Inspector (CBI):</strong> Level 7</li>
<li><strong>Inspector of Posts (Department of Posts):</strong> Level 7</li>
</ul>

<h2>Eligibility Criteria</h2>
<p><strong>Educational Qualification:</strong> Bachelor's degree from any recognized university in any subject. For the Junior Statistical Officer post, graduation with Statistics as one of the subjects is mandatory. For certain posts, specific degree requirements apply.</p>
<p><strong>Age Limit:</strong> 18–27 years for most posts as on the cutoff date. Age relaxation is applicable: OBC candidates get 3 years, SC/ST candidates get 5 years, persons with disabilities get 10 years, and ex-servicemen get relaxation as per government rules.</p>
<p><strong>Nationality:</strong> Indian citizen (some posts require domicile in specific states).</p>

<h2>SSC CGL Exam Pattern 2026</h2>
<h3>Tier I — Computer Based Test</h3>
<ul>
<li>Total questions: 100 MCQs</li>
<li>Total marks: 200</li>
<li>Duration: 60 minutes</li>
<li>Sections: General Intelligence &amp; Reasoning (25Q/50M), General Awareness (25Q/50M), Quantitative Aptitude (25Q/50M), English Language (25Q/50M)</li>
<li>Negative marking: 0.5 marks per wrong answer</li>
</ul>
<h3>Tier II — Computer Based Test</h3>
<p>Candidates who clear Tier I sit Tier II, a longer computer-based exam. Paper I is common to all posts and covers mathematical abilities, reasoning, English and general awareness, with a computer knowledge module and a data entry speed test. Extra papers are set only for specialised posts: Statistics for Junior Statistical Officer and General Studies (Finance and Economics) for Assistant Audit Officer and Assistant Accounts Officer. Section marks, timings and negative marking have changed more than once in recent years, so take the current figures from the year's official notice rather than from any guide, including this one.</p>

<h2>Pay Levels</h2>
<p>CGL posts sit at Pay Levels 4 to 8 of the 7th Pay Commission matrix. Inspector posts such as Income Tax, Central Excise and Examiner are at Level 7 (basic pay Rs 44,900), and Assistant Audit Officer and Assistant Accounts Officer at Level 8 (Rs 47,600). The notice lists the level of every post. To estimate take-home pay with DA and HRA for your city, use our <a href="/tools/7th-pay-commission-salary-calculator/">salary calculator</a> or read <a href="/content/guides/7th-pay-commission-in-hand-salary-level-4-to-7/">in-hand salary for Levels 4 to 7</a>.</p>

<h2>Preparation Strategy</h2>
<p><strong>Month 1–2: Foundation Building</strong><br>Cover all basic concepts in Quantitative Aptitude (percentages, ratio, algebra, geometry, trigonometry), Reasoning (analogies, series, coding-decoding, blood relations), and English Grammar (tenses, subject-verb agreement, vocabulary).</p>
<p><strong>Month 3–4: Practice Phase</strong><br>Solve chapter-wise previous year questions. Target 50–100 questions per subject daily. Identify weak areas and spend extra time on them.</p>
<p><strong>Month 5: Mock Test Phase</strong><br>Attempt full-length Tier I mock tests at least twice a week. After each test, analyse every wrong answer — this is where real improvement happens.</p>
<p><strong>Month 6: Revision &amp; Final Push</strong><br>Revise all formulas, important GK facts, and vocabulary lists. Attempt daily mocks and focus on time management.</p>

<h2>Recommended Books</h2>
<ul>
<li><strong>Quantitative Aptitude:</strong> Rakesh Yadav 7300 (chapter-wise), R.S. Aggarwal</li>
<li><strong>Reasoning:</strong> M.K. Pandey (BSC Publication)</li>
<li><strong>English:</strong> SP Bakshi (Arihant), Word Power Made Easy (Norman Lewis)</li>
<li><strong>General Awareness:</strong> Lucent's GK + monthly current affairs magazine</li>
</ul>

<h2>Key Tips</h2>
<ul>
<li>The cutoff for popular posts like Income Tax Inspector is very high — aim for 90%+ accuracy</li>
<li>Negative marking in Tier I is significant — do not guess randomly</li>
<li>Solve at least 10 previous year papers for Tier I to understand question patterns</li>
<li>General Awareness can be the differentiator — review current affairs from the last 6 months before the exam</li>
<li>Check the official SSC website ssc.gov.in regularly for notification updates</li>
</ul>
""",
    },
    {
        'title': 'UPSC Civil Services 2026: Exam Pattern, Stages, and How to Start Preparing',
        'slug': 'upsc-civil-services-2026-guide',
        'category': 'exam-guide',
        'published_date': datetime.date(2026, 5, 3),
        'excerpt': 'A complete beginner-friendly guide to UPSC Civil Services 2026 — covering the three-stage exam process, eligibility, syllabus overview, and how to build your preparation plan from scratch.',
        'meta_description': 'UPSC Civil Services 2026 guide: exam stages, eligibility, prelims pattern, mains subjects, interview process, and how to start preparing for IAS, IPS, IFS.',
        'content': """
<p>The UPSC Civil Services Examination (CSE) is the most prestigious competitive exam in India, conducted annually by the Union Public Service Commission. It recruits candidates for All India Services — the Indian Administrative Service (IAS), Indian Police Service (IPS), Indian Foreign Service (IFS) — and over 20 other Central Services. This guide explains everything a beginner needs to understand about the examination and how to approach preparation.</p>

<h2>What Is the UPSC Civil Services Exam?</h2>
<p>The UPSC CSE is a national-level examination that selects candidates for the most powerful administrative, diplomatic, and policing positions in the country. IAS officers serve as District Collectors, Secretaries to state and central governments, and heads of major departments. IPS officers lead police forces at district and state level. IFS officers represent India in embassies and international organizations around the world.</p>
<p>Each year, approximately 10–11 lakh candidates register, but only 800–1000 are ultimately selected. The exam is held annually, with the notification released in February and the final result declared in May of the following year.</p>

<h2>Eligibility Criteria</h2>
<ul>
<li><strong>Educational Qualification:</strong> A bachelor's degree from any recognized university in any subject</li>
<li><strong>Age Limit:</strong> Minimum 21 years; Maximum 32 years (General), 35 years (OBC), 37 years (SC/ST)</li>
<li><strong>Number of Attempts:</strong> 6 attempts (General), 9 attempts (OBC), unlimited until age limit (SC/ST)</li>
<li><strong>Nationality:</strong> IAS, IFS and IPS need Indian citizenship. For some other services the notice also allows certain other categories, such as subjects of Nepal or Bhutan; check the nationality clause of the year's notice</li>
</ul>

<h2>The Three Stages of UPSC CSE</h2>

<h3>Stage 1: Preliminary Examination (Prelims)</h3>
<p>Prelims is a qualifying/screening test with two papers held on the same day:</p>
<ul>
<li><strong>GS Paper I:</strong> 100 MCQs, 200 marks, 2 hours. Covers History, Geography, Polity, Economy, Environment, Science, and Current Affairs. This paper determines merit for shortlisting to Mains.</li>
<li><strong>CSAT Paper II:</strong> 80 MCQs, 200 marks, 2 hours. Covers reading comprehension, logical reasoning, and basic mathematics. This is qualifying only — you need 33% (66 marks) to pass; scores are not counted for ranking.</li>
</ul>
<p>Typically 12–15 times the number of Mains vacancies are shortlisted for the next stage.</p>

<h3>Stage 2: Main Examination (Mains)</h3>
<p>Mains is a descriptive examination consisting of 9 papers spread over 5–7 days:</p>
<ul>
<li>Paper A: Indian Language (Qualifying, 300 marks)</li>
<li>Paper B: English (Qualifying, 300 marks)</li>
<li>Paper I: Essay (250 marks)</li>
<li>Papers II–V: General Studies I, II, III, IV (250 marks each, total 1000 marks)</li>
<li>Papers VI–VII: Optional Subject Paper 1 &amp; 2 (250 marks each, total 500 marks)</li>
</ul>
<p>Total counted marks for Mains ranking: 1750. The optional subject choice (from 48 available) significantly influences your overall score.</p>

<h3>Stage 3: Personality Test (Interview)</h3>
<p>Candidates shortlisted from Mains appear before a UPSC board for the Personality Test, also called the Interview. It carries 275 marks. The board assesses intellectual curiosity, critical thinking, balanced judgment, leadership potential, and communication skills — not just knowledge. The final rank is determined on the basis of Mains marks (1750) plus Interview marks (275) = 2025 total.</p>

<h2>How to Start Preparing</h2>

<h3>Step 1: Understand the Syllabus Thoroughly</h3>
<p>Download the official UPSC syllabus from upsc.gov.in and read it word by word. Prelims GS Paper I and all four Mains GS papers have distinct syllabi. Map every topic to available resources before starting to study.</p>

<h3>Step 2: Build the Foundation with NCERTs</h3>
<p>NCERT textbooks from Classes 6–12 are the essential starting point for History, Geography, Political Science, Economics, and Science. Read them thoroughly before moving to standard references. This phase typically takes 3–4 months.</p>

<h3>Step 3: Move to Standard References</h3>
<p>After NCERTs, build depth with:</p>
<ul>
<li>Polity: Indian Polity by M. Laxmikant</li>
<li>History: India's Struggle for Independence by Bipan Chandra (Modern History)</li>
<li>Geography: Certificate Physical and Human Geography by GC Leong</li>
<li>Economy: Indian Economy by Ramesh Singh</li>
<li>Environment: Shankar IAS Environment for competitive exams</li>
</ul>

<h3>Step 4: Current Affairs — Daily Habit</h3>
<p>Reading The Hindu or Indian Express daily is considered non-negotiable for UPSC preparation. Take notes on important news, government policies, international events, and environment/science topics. Current affairs feed into Prelims GS Paper I, all four Mains GS papers, and the Interview.</p>

<h3>Step 5: Choose Your Optional Subject</h3>
<p>The optional subject (500 marks in Mains) can make or break your rank. Popular choices include PSIR (Political Science &amp; International Relations), Sociology, History, Geography, Public Administration, and Literature subjects. Choose based on genuine interest, good study material availability, and scoring potential.</p>

<h3>Step 6: Answer Writing Practice</h3>
<p>Mains is entirely descriptive. Candidates who do not practice answer writing consistently struggle even with good knowledge. Start writing answers from Month 3 onwards, following UPSC's pattern of 150-word and 250-word answers.</p>

<h2>Common Mistakes to Avoid</h2>
<ul>
<li>Neglecting CSAT — many aspirants fail Prelims due to low CSAT scores despite strong GS</li>
<li>Not practicing answer writing for Mains</li>
<li>Changing strategy and books too frequently</li>
<li>Relying only on coaching — self-study and analysis are equally important</li>
<li>Ignoring previous year questions — they reveal patterns and important topics</li>
</ul>

<p>UPSC preparation is a marathon, not a sprint. A structured 12–18 month plan with consistent daily effort is more effective than intensive short bursts. Start with the syllabus, build your foundation, and add depth systematically.</p>
""",
    },
    {
        'title': 'Government Jobs After 12th Pass 2026: Vacancies Open in December and How to Choose',
        'slug': 'top-government-jobs-after-12th-pass-2026',
        'category': 'career',
        'published_date': datetime.date(2026, 12, 12),
        'excerpt': 'Real government vacancies a Class 12 pass candidate can apply for in December 2026, with dates, age limits and pay from the official notices: UPSC NDA, UKSSSC Constable, Gujarat Lokrakshak and more, plus how to choose between officer, uniformed and office jobs.',
        'meta_description': 'Government jobs after 12th, Dec 2026: UPSC NDA, UKSSSC Constable, Gujarat Lokrakshak and more, with age, pay and last dates from the official notices.',
        'content': """
<p>Lists of "top 10 jobs after 12th" are everywhere, and most of them repeat numbers that nobody has checked against a notice. This page takes a different approach. It lists only government recruitments open to Class 12 pass candidates that we have read in full from the official notification, with the dates that matter. Each one links to its full page. We update this page as new notices come out. The list below is current as of 12 December 2026.</p>

<h2>Open now for Class 12 pass candidates</h2>
<table>
<thead><tr><th>Recruitment</th><th>Posts</th><th>Who can apply</th><th>Pay</th><th>Last date</th></tr></thead>
<tbody>
<tr><td><a href="/content/job/395/">Gujarat Police Lokrakshak and Jail Sepoy</a></td><td>12,752</td><td>Class 12; age 18 to 33 on 16 Dec 2026</td><td>Rs 26,000 fixed for the first 5 years</td><td>16 Dec 2026</td></tr>
<tr><td><a href="/content/job/394/">UPSC NDA and Naval Academy (I) 2027</a></td><td>394</td><td>Class 12 (Physics, Chemistry and Maths for Navy, Air Force and Naval Academy); unmarried; born between 1 Jul 2008 and 1 Jul 2011</td><td>Rs 56,100 stipend during service academy training, then Pay Level 10 on commissioning</td><td>22 Dec 2026, 6 pm</td></tr>
<tr><td><a href="/content/job/381/">UKSSSC Uniformed Constable</a></td><td>1,694</td><td>Class 12; age band by post, from 18-25 up to 21-35, on 1 Jul 2026</td><td>Level 3, Rs 21,700 to 69,100</td><td>25 Dec 2026</td></tr>
<tr><td><a href="/content/job/405/">UKSSSC Deputy Excise Inspector</a> (part of Advt 85/2026)</td><td>2</td><td>Class 12; age 21 to 42 on 1 Jul 2026</td><td>Level 5, Rs 29,200 to 92,300</td><td>31 Dec 2026</td></tr>
</tbody>
</table>
<p>A recently closed example shows what office jobs at this level look like. <a href="/content/job/387/">Bihar Vidhan Sabha</a> recruited 15 Junior Secretariat Assistants at Pay Level 2 (Rs 19,900 to 63,200). It asked for Class 12, a 400-mark preliminary exam and a typing test of 30 words a minute in both Hindi (Kruti Dev font) and English, and applications closed on 6 December 2026.</p>

<h2>Three kinds of job, three kinds of preparation</h2>
<h3>1. Officer entry: NDA</h3>
<p>NDA is the only route on this list that leads straight to an officer's commission. You train for three years at the National Defence Academy in Khadakwasla, Pune, and earn a degree from Jawaharlal Nehru University. The written exam (11 April 2027) has two papers: Mathematics for 300 marks and the General Ability Test for 600 marks (English 200, General Knowledge 400). One third of a question's marks is deducted for a wrong answer, and the SSB interview carries another 900 marks. Two conditions rule many people out, so check them first. You must be born within the window (1 July 2008 to 1 July 2011, taken from your Class 10 certificate), and you must stay unmarried until training ends. Students now in Class 12 can apply. If you are older or already a graduate, read our <a href="/content/guides/cds-exam-guide-eligibility-pattern-syllabus-ssb/">CDS guide</a> instead.</p>

<h3>2. Uniformed jobs: police constable</h3>
<p>Both the Gujarat and Uttarakhand constable recruitments start with a physical test, and only those who pass it take the written exam. For Gujarat, men must run 5,000 metres in 25 minutes and women 1,600 metres in 9 minutes 30 seconds. The minimum height is 165 cm for men and 155 cm for women, lower for Scheduled Tribe candidates originally from Gujarat. The UKSSSC constable exam is a 100-mark OMR paper with a quarter mark deducted per wrong answer. Gujarat's is 200 marks, and it includes Gujarati comprehension. Our <a href="/content/guides/police-jobs-india-2026-guide/">police jobs comparison</a> puts all the physical and exam rules side by side, and the <a href="/content/guides/police-physical-test-running-height-chest/">physical test guide</a> covers training.</p>

<h3>3. Office jobs: clerk, assistant, data entry</h3>
<p>Office jobs at the 12th level are mostly filled through written exams followed by a typing or skill test. The Bihar Vidhan Sabha example above is typical. At central level, the main exam is the SSC Combined Higher Secondary Level exam; our <a href="/content/guides/ssc-chsl-2026-exam-pattern-syllabus/">SSC CHSL guide</a> explains its pattern. If you are aiming for office jobs, start typing practice early. Speed takes months to build, and Hindi typing in Kruti Dev uses a different layout from phonetic Hindi keyboards. Our <a href="/content/guides/ssc-typing-skill-test-preparation/">typing test guide</a> has a practice plan.</p>

<h2>Read these four things in every notice</h2>
<ol>
<li><strong>The age cut-off date.</strong> It is different in every notice: 16 December 2026 for Gujarat, 1 July 2026 for UKSSSC, a birth-date window for NDA, and 1 August 2026 for the Bihar Vidhan Sabha posts. Use our <a href="/tools/age-eligibility-calculator/">age calculator</a> with the date in the notice.</li>
<li><strong>Which Class 12.</strong> Some posts need particular subjects (Physics, Chemistry and Maths for the NDA Navy and Air Force wings). Some name a board "or equivalent" (the Uttarakhand board for UKSSSC).</li>
<li><strong>State conditions.</strong> UKSSSC posts need an Uttarakhand domicile, an Uttarakhand employment office registration, or Class 10 and 12 from Uttarakhand. State reservation usually applies only to the state's own residents.</li>
<li><strong>The skill or physical test.</strong> Typing speed or a timed run can decide the result as much as the written exam.</li>
</ol>
<p>Our guide on <a href="/content/guides/how-to-read-government-job-notification/">how to read a government job notification</a> walks through a real notice section by section. To see every open job you qualify for in one go, enter your age and qualification in the <a href="/tools/job-eligibility-finder/">job eligibility finder</a>.</p>

<h2>Jobs that ask for Class 10 only</h2>
<p>If you have Class 12, you can also apply for posts that need only Class 10. These include Multi-Tasking Staff, office attendant and railway apprentice positions. They usually pay less (Pay Level 1, Rs 18,000 to 56,900, for the Bihar Vidhan Sabha Office Attendant, for example), but they have less competition at the skill stage. Browse the <a href="/content/jobs/">latest jobs</a> list and filter by qualification.</p>

<h2>Army soldier entry</h2>
<p>Soldier-level entry into the Army is through the Agnipath scheme (Agniveer), run by the Army itself. We have not yet posted a current Agniveer notification, so check joinindianarmy.nic.in for the current schedule rather than relying on old figures.</p>

<h2 lang="hi">हिंदी में सार</h2>
<ul lang="hi">
<li><strong>अभी खुली भर्तियाँ (12वीं पास):</strong> गुजरात लोकरक्षक 12,752 पद (16 दिसंबर तक), UPSC NDA 394 पद (22 दिसंबर शाम 6 बजे तक), उत्तराखण्ड वर्दीधारी आरक्षी 1,694 पद (25 दिसंबर तक), उत्तराखण्ड उप आबकारी निरीक्षक 2 पद (31 दिसंबर तक)</li>
<li><strong>NDA:</strong> अविवाहित, जन्म 1 जुलाई 2008 से 1 जुलाई 2011 के बीच; नौसेना व वायुसेना के लिए 12वीं में भौतिकी, रसायन और गणित ज़रूरी</li>
<li><strong>पुलिस:</strong> पहले शारीरिक परीक्षा, फिर लिखित परीक्षा</li>
<li><strong>कार्यालय नौकरियाँ:</strong> लिखित परीक्षा के बाद टाइपिंग टेस्ट; हिंदी टाइपिंग (कृति देव) का अभ्यास जल्दी शुरू करें</li>
<li><strong>ध्यान दें:</strong> हर अधिसूचना में आयु गणना की तारीख अलग होती है</li>
</ul>
<p><em>Sources: UPSC Examination Notice No. 3/2027 (NDA and NA I), UKSSSC Advertisements 84/2026 and 85/2026, Gujarat Police Recruitment Board Advertisement GPRB/202627/1, and Bihar Vidhan Sabha Advertisements 01/2026 and 02/2026. Always read the full official notice before applying.</em></p>
""",
    },
    {
        'title': 'IBPS PO vs SBI PO: Key Differences in Salary, Selection Process, and Career Growth',
        'slug': 'ibps-po-vs-sbi-po-comparison',
        'category': 'exam-guide',
        'published_date': datetime.date(2026, 5, 5),
        'excerpt': 'A detailed comparison of IBPS PO and SBI PO — covering eligibility, exam pattern, salary package, career progression, and which exam to prioritize based on your goals.',
        'meta_description': 'IBPS PO vs SBI PO comparison 2026: salary, exam difficulty, selection process, career growth, and which banking exam is better for you.',
        'content': """
<p>Banking jobs remain one of the top career choices for government job aspirants in India. The IBPS PO and SBI PO examinations are the two most prestigious banking recruitment exams. Both recruit Probationary Officers (POs) for public sector banks, but there are important differences in salary, exam pattern, difficulty level, and career prospects. This comparison will help you decide where to focus your preparation.</p>

<h2>Overview</h2>
<p><strong>IBPS PO (Institute of Banking Personnel Selection — Probationary Officer):</strong> Recruits POs for the other public sector banks (not SBI), including Punjab National Bank, Canara Bank, Bank of Baroda, Union Bank of India, Bank of India, and others. IBPS conducts a single common recruitment process, and selected candidates are allotted to different banks based on performance and preference.</p>
<p><strong>SBI PO (State Bank of India — Probationary Officer):</strong> Recruits POs directly for the State Bank of India, India's largest bank with over 22,000 branches. SBI conducts its own independent recruitment process separate from IBPS.</p>

<h2>Eligibility Comparison</h2>
<table>
<tr><th>Criteria</th><th>IBPS PO</th><th>SBI PO</th></tr>
<tr><td>Education</td><td>Graduation in any stream</td><td>Graduation in any stream</td></tr>
<tr><td>Age (General)</td><td>20–30 years</td><td>21–30 years</td></tr>
<tr><td>OBC Age</td><td>Up to 33 years</td><td>Up to 33 years</td></tr>
<tr><td>SC/ST Age</td><td>Up to 35 years</td><td>Up to 35 years</td></tr>
</table>

<h2>Selection Process Compared</h2>
<p><strong>IBPS PO:</strong> an online Preliminary exam (qualifying only), an online Main exam, then an interview held by the participating banks and coordinated by a nodal bank, with candidates' profiles placed before the panel. The final merit list combines the Main exam and the interview in an 80:20 ratio; Preliminary marks do not count. Selected candidates are provisionally allotted to banks by merit and preference. In the CRP PO/MTs-XVI cycle, the Main result came out on 20 November 2026 for 7,565 posts across ten public sector banks. See our <a href="/content/result/126/">IBPS PO-XVI Mains result page</a> for details.</p>
<p><strong>SBI PO:</strong> SBI runs its own recruitment, with a Preliminary exam, a Main exam and a final phase that includes a group exercise and an interview. Because SBI recruits only for itself, there is no bank allotment stage.</p>
<p>The Preliminary exams of both test reasoning, quantitative aptitude and English, and the Main exams add data analysis, general and banking awareness and a descriptive English test. Section-wise marks and timings change from year to year, so take them from the current notification. The syllabus overlap means one preparation covers both.</p>

<h2>Pay and Allowances</h2>
<p>Both posts start at the entry officer scale (Scale I in the IBPS banks, Junior Management Grade Scale I in SBI). Pay is set by the bank-level wage settlement, plus DA, HRA or leased accommodation, and other allowances, and these are revised periodically. Each notification states the starting basic pay. SBI generally adds more perquisites, which is one reason SBI PO is often preferred. Rather than rely on figures quoted on websites, including older versions of this page, read the "Pay" section of the notice you are applying under.</p>

<h2>Career Growth</h2>
<p><strong>IBPS PO Career Path:</strong><br>
Scale I (PO) → Scale II (Manager) → Scale III (Senior Manager) → Scale IV (Chief Manager) → Scale V (AGM) → Scale VI (DGM) → Scale VII (GM)</p>
<p>Promotions in IBPS banks depend on annual appraisals and internal exams. The pace varies between banks — some are faster promoters than others.</p>
<p><strong>SBI PO Career Path:</strong><br>
Junior Management Grade Scale I → Middle Management Grade Scale II → Scale III → Scale IV → Scale V (Assistant General Manager) → Scale VI (Deputy General Manager) → Scale VII (General Manager) → CGM → DMD → MD &amp; CEO</p>
<p>SBI has a more structured and faster promotion track, with clear timelines for each grade. The sheer size of SBI also means more opportunities for specialization and lateral movement (IT, international banking, treasury, etc.).</p>

<h2>Posting and Transfer</h2>
<p><strong>IBPS Banks:</strong> Initial posting is usually in the home state or a nearby state. Transfers happen but are generally not as frequent as SBI in the initial years.</p>
<p><strong>SBI:</strong> SBI has a policy of regular transfers across circles (states). While this means you may be posted anywhere in India, it also means exposure to different environments and faster learning.</p>

<h2>Which Should You Choose?</h2>
<p><strong>Choose SBI PO if:</strong></p>
<ul>
<li>You prioritise pay and perquisites. Compare the pay sections of the two current notices.</li>
<li>You value brand recognition and faster career growth</li>
<li>You are comfortable with transfers across India</li>
</ul>
<p><strong>Choose IBPS PO if:</strong></p>
<ul>
<li>You want more vacancy options and a higher probability of selection</li>
<li>You prefer being posted in or near your home state initially</li>
<li>You want to appear in multiple bank selections with a single preparation</li>
</ul>
<p><strong>Best advice:</strong> Prepare for both simultaneously — the syllabus is 90% identical.  Most serious banking aspirants apply for both and also include IBPS RRB PO, IBPS Clerk, and SBI Clerk as backup options.</p>
""",
    },
    {
        'title': 'How to Download Government Exam Admit Cards: Common Issues and Solutions',
        'slug': 'how-to-download-admit-cards-online',
        'category': 'preparation',
        'published_date': datetime.date(2026, 5, 6),
        'excerpt': 'Step-by-step guide to downloading government exam admit cards, fixing common login and download problems, and a complete checklist of what to bring to the examination hall.',
        'meta_description': 'How to download government exam admit cards. Fix login errors, missing photos, wrong details. Complete exam hall document checklist for government exams.',
        'content': """
<p>The admit card (also called hall ticket or call letter) is the single most important document for any government examination. Without it, you will not be permitted to enter the examination hall under any circumstances. This guide explains exactly how to download admit cards, solve the most common problems candidates face, and what you must bring on exam day.</p>

<h2>When Are Admit Cards Released?</h2>
<p>Admit cards are generally released 10–21 days before the exam date. Some large recruitment boards like SSC and UPSC release them 3–4 weeks in advance to allow time for error corrections. State recruitment boards sometimes release them only 7–10 days before the exam.</p>
<p>Always note the expected admit card release date from the official notification. Check the official website daily once you are within 3 weeks of the exam date. Do not wait — download as soon as it is available so you have time to address any issues.</p>

<h2>Step-by-Step Download Process</h2>
<ol>
<li>Go to the <strong>official website</strong> of the recruiting organization (e.g., ssc.gov.in for SSC, upsc.gov.in for UPSC, ibps.in for IBPS)</li>
<li>Find the <strong>"Admit Card"</strong>, <strong>"Hall Ticket"</strong>, or <strong>"Call Letter"</strong> link prominently displayed on the homepage during the admit card period</li>
<li>Click the link corresponding to your specific examination</li>
<li>Enter your <strong>registration/roll number and password or date of birth</strong> as required</li>
<li>The admit card will appear on screen as a PDF</li>
<li><strong>Verify all details</strong> carefully before downloading (see checklist below)</li>
<li>Download the PDF and save it on your phone, email, and computer</li>
<li>Take <strong>2–3 colour printouts</strong> on A4 paper — keep at least one as a backup</li>
</ol>

<h2>What to Verify on Your Admit Card</h2>
<ul>
<li><strong>Full name:</strong> Should match your government-issued ID proof exactly</li>
<li><strong>Photograph:</strong> Should be clearly visible and match your current appearance</li>
<li><strong>Date of birth:</strong> Cross-check with your 10th certificate</li>
<li><strong>Exam date, day, and reporting time:</strong> Note if reporting time is 30 or 60 minutes before exam start</li>
<li><strong>Exam centre name and full address:</strong> Map it in advance — do not rely on remembering it</li>
<li><strong>Roll number:</strong> Save separately; you will need it in the examination hall</li>
<li><strong>Category:</strong> Should match what you declared in the application form</li>
</ul>

<h2>Common Problems and Solutions</h2>

<h3>Problem: "Admit card not yet available"</h3>
<p><strong>Solution:</strong> Check the official notification for the exact release date. Many boards release admit cards in phases (by roll number range or state). If the expected date has passed, check for news of postponement on the official website. Avoid relying on third-party websites for this information.</p>

<h3>Problem: "Login credentials not accepted"</h3>
<p><strong>Solution:</strong> Try entering your registration number without spaces. Check whether you are on the correct and official URL — some phishing websites mimic official portals. Try using the "Forgot Password" option to reset using your date of birth. If using a mobile browser, try switching to desktop mode or use a computer.</p>

<h3>Problem: "Photograph or signature not visible in the downloaded admit card"</h3>
<p><strong>Solution:</strong> This is almost always a PDF rendering issue in the browser. Download the PDF file to your device and open it with Adobe Acrobat Reader or Foxit Reader. Do not view it in a browser's built-in PDF viewer — it often fails to render embedded images properly.</p>

<h3>Problem: "Wrong personal details on admit card (name, DOB, category)"</h3>
<p><strong>Solution:</strong> Some boards allow online corrections through a separate correction window — check the notification carefully. For serious errors like wrong name or date of birth, contact the official helpdesk immediately with supporting documentation (10th certificate, Aadhaar). Note the complaint reference number for follow-up.</p>

<h3>Problem: "Admit card not released 5 days before exam"</h3>
<p><strong>Solution:</strong> Search for official announcements about postponement or delayed release. Contact the official helpdesk provided in the notification. If there is a verified delay announced by the board, do not panic — the exam will not be held without admit cards.</p>

<h3>Problem: "Wrong exam centre allotted"</h3>
<p><strong>Solution:</strong> Centre allotment is based on your preference and availability. In most cases, centres cannot be changed after allotment. However, for large exams, some boards allow centre change requests within a specific window — check the notification for this provision.</p>

<h2>What to Carry to the Examination Hall</h2>
<p><strong>Mandatory documents:</strong></p>
<ul>
<li>Printed admit card (colour printout preferred)</li>
<li>Original photo ID proof: Aadhaar card, PAN card, Voter ID card, Driving License, or Passport. The ID must match the name on the admit card.</li>
<li>Additional passport-size photographs if specifically mentioned in admit card instructions</li>
</ul>
<p><strong>Optional but useful:</strong></p>
<ul>
<li>Transparent water bottle (allowed in most exam halls)</li>
<li>Ball pen (for offline descriptive tests; for CBTs you may not need to carry one)</li>
</ul>
<p><strong>Strictly NOT allowed:</strong> Mobile phones, smartwatches, Bluetooth devices, calculators, notes, books, electronic pens, and digital watches. Any candidate found with electronic devices faces disqualification.</p>

<h2>Pro Tips</h2>
<ul>
<li>Save the admit card PDF to Google Drive or email immediately after downloading — it will be accessible from any device if your printout is lost</li>
<li>Check the exam centre location on Google Maps the day before the exam and plan your route including transit time</li>
<li>Arrive 30–45 minutes before your reporting time — exam halls close gates 10–15 minutes after reporting time in most exams</li>
<li>Carry a second photo ID as backup in case one is misread or questioned</li>
<li>Do not fold or tear the printout — some halls scan the QR code or barcode on the admit card</li>
</ul>
""",
    },
    {
        'title': 'Railway Jobs 2026: How RRB and RRC Recruitment Works, With Current Notices',
        'slug': 'railway-jobs-2026-complete-guide',
        'category': 'exam-guide',
        'published_date': datetime.date(2026, 12, 12),
        'excerpt': 'How railway recruitment actually works in 2026: RRB exams through rrbapply.gov.in, zonal RRC apprenticeships, the one-RRB rule, the refundable fee and the CBT format, explained from the official notices on our site.',
        'meta_description': 'Railway jobs 2026: how RRB and RRC recruitment works - rrbapply.gov.in, one-RRB rule, refundable fee, CBT format and apprenticeships, from official notices.',
        'content': """
<p>Indian Railways recruits in two quite different ways, and mixing them up is a common source of wasted applications. Railway Recruitment Boards (RRBs) fill permanent posts through computer-based exams announced in Centralised Employment Notifications (CENs). Railway Recruitment Cells (RRCs) of each zone run things like Act Apprentice training, often with no exam at all. This guide explains both, using the official notices we have published as worked examples.</p>

<h2>RRB recruitment: one portal, one board</h2>
<p>RRB posts are notified in CENs, numbered by year (for example CEN 09/2026), and you apply on the common portal <strong>rrbapply.gov.in</strong>. The old zonal RRB websites are not where you apply. Three rules from the CEN 09/2026 notice apply to RRB exams generally, and they trip people up every year:</p>
<ul>
<li><strong>Apply to only one RRB.</strong> Applying to more than one gets all your applications rejected and can bar you from future RRB exams. The RRB cannot be changed after you choose it.</li>
<li><strong>The fee is mostly refunded if you sit the exam.</strong> Under CEN 09/2026 the fee is Rs 500, and Rs 400 comes back after you appear in the CBT. SC, ST, ex-servicemen, PwBD, women, transgender, minority and Economically Backward Class candidates pay Rs 250, all of it refunded when they appear. If you apply and then skip the exam, you lose the refund.</li>
<li><strong>"EBC" is a railway category of its own.</strong> It is not OBC, EWS or a state's "Extremely Backward Class". It needs the railway's EBC income certificate, a BPL card or a similar central scheme certificate, issued by the closing date.</li>
</ul>
<p>Corrections are allowed in a paid window after the closing date (Rs 250 each time under CEN 09/2026), but the chosen RRB and account details cannot be changed.</p>

<h2>What an RRB exam looks like</h2>
<p>The CEN 09/2026 exam (Ministerial and Isolated Categories) is a typical single-stage CBT: 100 questions in 90 minutes, with a third of a mark deducted for each wrong answer. For most posts the paper has professional ability 50, general awareness 15, reasoning 15, mathematics 10 and general science 10 (up to Class 10 level). The minimum marks to be considered are 40% for UR and EWS, 30% for OBC and SC, and 25% for ST. Document verification and a railway medical test follow. Larger exams such as NTPC, Level 1, ALP and JE have more stages (a second CBT, a typing or aptitude test, or a physical test), so read the scheme in the notice for your post.</p>
<p>The negative marking matters: at minus one third per wrong answer, a blind guess on a four-option question loses marks on average. Our guide on <a href="/content/guides/negative-marking-when-to-guess/">when to guess</a> works through the numbers.</p>

<h2>Pay levels</h2>
<p>Railway posts use the 7th Pay Commission pay matrix. In CEN 09/2026, for example, Lab Assistant Grade III is at Level 2 (Rs 19,900), Junior Translator and Staff and Welfare Inspector at Level 6 (Rs 35,400), and Chief Law Assistant and Public Prosecutor at Level 7 (Rs 44,900). Entry-level (Level 1) posts start at Rs 18,000. To turn a level into monthly take-home pay with DA and HRA, use our <a href="/tools/7th-pay-commission-salary-calculator/">salary calculator</a>.</p>

<h2>RRC apprenticeships: training, selected on marks</h2>
<p>Zonal RRCs engage Act Apprentices under the Apprentices Act, 1961. These are training places, not permanent posts, and selection is usually on marks alone. The Northern Railway notice of 6 November 2026 shows how it works:</p>
<ul>
<li>Eligibility: Class 10 with at least 50% and an ITI in the trade (NCVT or SCVT), with both results already out on the notification date. Age at least 15 and below 24, with the usual relaxations.</li>
<li>Selection: no written test or interview. Your Class 10 and ITI percentages are averaged with equal weight, and a merit list is made for each cluster, trade and category.</li>
<li>The trap: choose only a cluster and unit with slots in <em>your</em> trade. An application for a unit with no slots in your trade is rejected and the fee is not refunded, and more than one application gets all of them rejected.</li>
</ul>
<p>Central Railway's notice for the same season offered 2,861 places with a stipend of Rs 9,600 a month for one year of training.</p>

<h2>Recent railway notices on our site</h2>
<table>
<thead><tr><th>Notice</th><th>Places</th><th>Who</th><th>Closed</th></tr></thead>
<tbody>
<tr><td><a href="/content/job/384/">RRB CEN 09/2026, Ministerial and Isolated Categories</a></td><td>191</td><td>Law, Hindi translation, HR/welfare, psychology and science; Lab Assistant needs Class 12 with Physics and Chemistry</td><td>4 Dec 2026</td></tr>
<tr><td><a href="/content/job/380/">Northern Railway Act Apprentice</a></td><td>4,651</td><td>Class 10 + ITI</td><td>11 Dec 2026</td></tr>
<tr><td><a href="/content/job/379/">Central Railway Act Apprentice</a></td><td>2,861</td><td>Class 10 + ITI</td><td>2 Dec 2026</td></tr>
</tbody>
</table>
<p>These have closed, but they show what to expect from the next round. New railway notices appear in our <a href="/content/jobs/">latest jobs</a> list as soon as we have read the official PDF.</p>

<h2>How to prepare</h2>
<p>RRB CBTs test the same core as SSC exams: arithmetic, reasoning, general awareness and basic science. Our free practice guides cover the topics that come up most: <a href="/content/guides/percentages-government-exams-practice/">percentages</a>, <a href="/content/guides/time-and-work-government-exams-practice/">time and work</a>, <a href="/content/guides/number-series-reasoning-practice/">number series</a>, <a href="/content/guides/coding-decoding-reasoning-practice/">coding-decoding</a> and <a href="/content/guides/blood-relations-reasoning-practice/">blood relations</a>. For posts with a physical test, start running months before; our <a href="/content/guides/police-physical-test-running-height-chest/">physical test guide</a> has a training plan.</p>

<h2 lang="hi">हिंदी में सार</h2>
<ul lang="hi">
<li><strong>RRB भर्ती:</strong> आवेदन केवल rrbapply.gov.in पर; केवल एक RRB चुनें, एक से अधिक में आवेदन करने पर सभी आवेदन रद्द</li>
<li><strong>शुल्क (CEN 09/2026):</strong> ₹500, परीक्षा देने पर ₹400 वापस; SC, ST, महिला, दिव्यांग आदि ₹250, परीक्षा देने पर पूरा वापस</li>
<li><strong>परीक्षा:</strong> 100 प्रश्न, 90 मिनट, हर गलत उत्तर पर 1/3 अंक कटेगा</li>
<li><strong>अप्रेंटिस (RRC):</strong> 10वीं (50%) + ITI; कोई लिखित परीक्षा नहीं, 10वीं और ITI के अंकों के औसत से मेरिट; यह स्थायी नौकरी नहीं, प्रशिक्षण है</li>
</ul>
<p><em>Sources: RRB Centralised Employment Notification 09/2026; RRC Northern Railway Notification RRC/NR/03/2026/Act Apprentice (6 November 2026); RRC Central Railway Act Apprentice notification 2026. Always read the full official notice before applying.</em></p>
""",
    },
    {
        'title': 'Government Jobs After Graduation 2026: Open Vacancies Compared and How to Choose',
        'slug': 'best-government-jobs-after-graduation-2026',
        'category': 'career',
        'published_date': datetime.date(2026, 12, 12),
        'excerpt': 'Graduate-level government vacancies open in December 2026, compared from their official notices: UPSC CDS, RBI Grade A, UPPSC Civil Judge, BHEL trainees, UKSSSC Sub Inspector and Gujarat PSI. Age, qualification, pay and last dates, plus how to pick your path.',
        'meta_description': 'Government jobs after graduation, Dec 2026: UPSC CDS, RBI Grade A, UPPSC Civil Judge, BHEL, UKSSSC SI and Gujarat PSI compared from official notices.',
        'content': """
<p>A degree opens the door to officer-level government jobs, but "best jobs after graduation" lists rarely tell you what is actually open or what the notices really ask for. This page compares graduate-level recruitments that are open as of 12 December 2026, with every figure taken from the official notification. Each one links to its full page on our site. We replace entries as they close and new notices come out.</p>

<h2>Open now for graduates</h2>
<table>
<thead><tr><th>Recruitment</th><th>Posts</th><th>Qualification</th><th>Age</th><th>Pay</th><th>Last date</th></tr></thead>
<tbody>
<tr><td><a href="/content/job/396/">Gujarat Police PSI and Jailer Group-2</a></td><td>241</td><td>Any degree</td><td>Up to 35 on 16 Dec 2026</td><td>Rs 49,600 fixed for 5 years, then the regular scale</td><td>16 Dec 2026</td></tr>
<tr><td><a href="/content/job/392/">UPPSC Civil Judge (Junior Division)</a></td><td>365</td><td>LL.B., enrolled as advocate, 1 year of practice</td><td>22 to 35 on 1 Jul 2027</td><td>Level 10, Rs 77,840 to 1,36,520</td><td>21 Dec 2026</td></tr>
<tr><td><a href="/content/job/393/">UPSC CDS (I) 2027</a></td><td>451</td><td>Degree; Physics/Maths conditions for Navy and Air Force</td><td>19 to 24 (IMA, INA); up to 25 for OTA</td><td>Rs 56,100 stipend in training, then officer pay</td><td>22 Dec 2026</td></tr>
<tr><td><a href="/content/job/399/">RBI Grade A (General)</a></td><td>40</td><td>Degree with 55% (45% SC/ST/PwBD), or any PG</td><td>21 to 28 on 1 Dec 2026</td><td>Basic Rs 62,500 (scale Rs 62,500 to 1,26,100)</td><td>24 Dec 2026</td></tr>
<tr><td><a href="/content/job/397/">BHEL Engineer and Executive Trainee</a></td><td>200</td><td>B.E./B.Tech; CA/CMA for Finance; HR degree plus PG for HR</td><td>Up to 27 (Engineers), 29 (Finance, HR) on 1 Nov 2026</td><td>Rs 50,000 basic in training, Rs 60,000 after</td><td>28 Dec 2026</td></tr>
<tr><td><a href="/content/job/405/">UKSSSC Sub Inspector</a></td><td>200</td><td>Any degree (science degree for Fire Second Officer)</td><td>21 to 35 on 1 Jul 2026</td><td>Level 7, Rs 44,900 to 1,42,400</td><td>31 Dec 2026</td></tr>
</tbody>
</table>

<h2>Five paths, and what each one really asks for</h2>
<h3>Defence officer: UPSC CDS</h3>
<p>CDS is the graduate entry to the Indian Military Academy, the Indian Naval Academy, the Air Force Academy and the Officers' Training Academy. The written exam is on 11 April 2027, followed by the SSB interview. The age windows are narrow and depend on the academy: unmarried men born between 1 January 2004 and 1 January 2009 for IMA and the Naval Academy, for example. Final-year students can apply but must show their degree by the date the course starts. If you are still in Class 12 or just finished it, look at <a href="/content/job/394/">NDA</a> instead. Our <a href="/content/guides/cds-exam-guide-eligibility-pattern-syllabus-ssb/">CDS guide</a> covers the papers and the SSB.</p>

<h3>Regulator and bank officer: RBI Grade A</h3>
<p>RBI's Grade A (General) has one of the highest starting basic pays on this list, at Rs 62,500. It also has a marks condition that many graduates miss: 55% in graduation (45% for SC, ST and PwBD candidates applying against reserved posts), worked out over all semesters, where 54.99% does not count. General and EWS candidates get at most six attempts. Selection is out of 240 marks: a 200-mark online exam on 18 January 2027, then group activities and an interview. For the bank PO route, read our <a href="/content/guides/ibps-po-vs-sbi-po-comparison/">IBPS PO vs SBI PO comparison</a>.</p>

<h3>Public sector companies: BHEL and similar trainee schemes</h3>
<p>PSU trainee posts suit engineering, finance and HR graduates. At BHEL, a computer-based exam (27 January 2027) is followed by an interview for about five candidates per post, and the final merit weights them 75:25. Trainees get one year on a Rs 50,000 basic and are then absorbed at Rs 60,000. Some PSUs, such as NHPC, recruit engineers through GATE scores instead of their own exam, so check which route each notice uses.</p>

<h3>Judiciary: Civil Judge</h3>
<p>Law graduates can become judges through state judicial service exams. The rules changed in 2026. After the Supreme Court judgment of 21 August 2026, UPPSC asks for enrolment as an advocate and at least one year of legal practice by the date of the advertisement, under a transitional arrangement explained in the notice. The post is Group B gazetted at Pay Level 10. Read the eligibility section of your state's notice closely, because other states may apply the new practice rule differently.</p>

<h3>State police officer: Sub Inspector</h3>
<p>SI posts need only a degree, but a physical test comes first. UKSSSC asks men to run 5 km in 32 minutes, and Gujarat 5 km in 25 minutes. Both also set height and chest standards. Our <a href="/content/guides/police-jobs-india-2026-guide/">police constable and SI comparison</a> puts the two side by side.</p>

<h2>Central exams to plan for</h2>
<p>Two big graduate exams are not on the list above only because their next notice is not out yet. <strong>SSC CGL</strong> fills Inspector, Assistant Section Officer and audit posts at Pay Levels 4 to 8; see our <a href="/content/guides/ssc-cgl-2026-complete-guide/">SSC CGL guide</a>. <strong>UPSC Civil Services</strong> fills the IAS, IPS, IFS and other services; see our <a href="/content/guides/upsc-civil-services-2026-guide/">Civil Services guide</a>. Both share a syllabus core with state PSC exams, so preparing for one helps with the others.</p>

<h2>Check these before you apply</h2>
<ol>
<li><strong>Marks conditions:</strong> some posts need a minimum percentage, like RBI's 55%. Others need specific subjects, like Physics and Maths for the Navy and Air Force through CDS.</li>
<li><strong>Final-year status:</strong> CDS and BHEL accept final-year students, with proof of passing later. Many other notices do not.</li>
<li><strong>Age date and attempts:</strong> each notice has its own date (1 December 2026 for RBI, 1 July 2027 for UPPSC), and some limit attempts. Our <a href="/tools/age-eligibility-calculator/">age calculator</a> and <a href="/content/guides/age-relaxation-government-jobs-2026/">age relaxation guide</a> help here.</li>
<li><strong>Certificates:</strong> OBC-NCL and EWS certificates must be dated as the notice requires (on or before 24 December 2026 for RBI). See our <a href="/content/guides/document-verification-government-exams-checklist/">document checklist</a>.</li>
</ol>
<p>To see every open job that fits your age and qualification, use the <a href="/tools/job-eligibility-finder/">job eligibility finder</a>.</p>

<h2 lang="hi">हिंदी में सार</h2>
<ul lang="hi">
<li><strong>स्नातकों के लिए खुली भर्तियाँ (12 दिसंबर 2026):</strong> गुजरात PSI 241 पद (16 दिसंबर), UPPSC सिविल जज 365 पद (21 दिसंबर), UPSC CDS 451 पद (22 दिसंबर), RBI ग्रेड A 40 पद (24 दिसंबर), BHEL ट्रेनी 200 पद (28 दिसंबर), उत्तराखण्ड उप निरीक्षक 200 पद (31 दिसंबर)</li>
<li><strong>RBI ग्रेड A:</strong> स्नातक में 55% अंक (SC, ST, दिव्यांग 45%) ज़रूरी; आयु 21–28 वर्ष; मूल वेतन ₹62,500</li>
<li><strong>सिविल जज (UPPSC):</strong> LL.B., अधिवक्ता के रूप में नामांकन और कम से कम 1 वर्ष की प्रैक्टिस; लेवल-10</li>
<li><strong>ध्यान दें:</strong> हर अधिसूचना में आयु गणना की तारीख, अंक प्रतिशत और प्रयासों की सीमा अलग होती है</li>
</ul>
<p><em>Sources: Gujarat Police Recruitment Board Advt GPRB/202627/4; UPPSC Advt A-6/E-1/2026; UPSC Examination Notice 4/2027-CDS-I; RBI Advt RBISB/DA/03/2026-27; BHEL Advt 02/2026; UKSSSC Advt 85/2026. Always read the full official notice before applying.</em></p>
""",
    },
    {
        'title': 'How to Prepare for SSC Exams: Study Plan, Books, and Strategy for Beginners',
        'slug': 'how-to-prepare-for-ssc-exams',
        'category': 'preparation',
        'published_date': datetime.date(2026, 5, 9),
        'excerpt': 'A beginner-friendly preparation guide for SSC exams covering subject-wise strategy, 6-month study timetable, best books for each section, and mock test approach.',
        'meta_description': 'How to prepare for SSC exams 2026: subject-wise strategy for Mathematics, Reasoning, English, and GK, 6-month timetable, best books, and mock test plan.',
        'content': """
<p>The Staff Selection Commission (SSC) conducts several major examinations — CGL, CHSL, MTS, Stenographer, GD Constable, JE, and CPO. While each exam has different posts and eligibility criteria, the preparation strategy is largely common. This guide is designed for beginners who want a clear, practical roadmap to crack SSC exams.</p>

<h2>Understanding the SSC Exam Structure</h2>
<p>Nearly all SSC exams test the same four core areas:</p>
<ol>
<li><strong>Quantitative Aptitude</strong> (Mathematics)</li>
<li><strong>General Intelligence &amp; Reasoning</strong></li>
<li><strong>English Language &amp; Comprehension</strong></li>
<li><strong>General Awareness</strong> (GK + Current Affairs)</li>
</ol>
<p>The weightage varies by exam — SSC CGL Tier I is 50 marks per section (25 questions), while SSC MTS Paper I has a different distribution. Regardless, mastering these four areas is the foundation.</p>

<h2>Subject-Wise Preparation Strategy</h2>

<h3>Quantitative Aptitude (Mathematics)</h3>
<p>This section requires the most consistent practice and is a major score differentiator.</p>
<p><strong>Key topics to master:</strong></p>
<ul>
<li>Number System, HCF/LCM, Simplification</li>
<li>Percentage, Profit &amp; Loss, Discount</li>
<li>Simple Interest, Compound Interest</li>
<li>Time &amp; Work, Pipes &amp; Cisterns</li>
<li>Time, Speed &amp; Distance</li>
<li>Ratio &amp; Proportion, Partnership</li>
<li>Algebra (linear equations, quadratic equations)</li>
<li>Geometry (triangles, circles, quadrilaterals — properties and theorems)</li>
<li>Mensuration (areas and volumes of 2D and 3D shapes)</li>
<li>Trigonometry (values, identities, heights &amp; distances)</li>
<li>Statistics (mean, median, mode, bar graphs, pie charts)</li>
</ul>
<p><strong>Approach:</strong> Learn the concept and standard formulas first, then practice 20–30 questions daily. Focus on shortcuts and fast calculation techniques. SSC CGL Tier I has 100 questions in 60 minutes, which is about 36 seconds per question across all four sections.</p>
<p><strong>Books:</strong> Rakesh Yadav 7300 Chapterwise Questions, R.S. Aggarwal Quantitative Aptitude</p>
<p><strong>Time allocation:</strong> 30–35% of total study time</p>

<h3>General Intelligence &amp; Reasoning</h3>
<p>Most candidates find this the easiest scoring section with practice.</p>
<p><strong>Key topics:</strong></p>
<ul>
<li>Analogies (Verbal and Non-verbal)</li>
<li>Series (Number, Letter, Figure)</li>
<li>Classification (Odd One Out)</li>
<li>Coding-Decoding</li>
<li>Blood Relations</li>
<li>Direction and Distance</li>
<li>Seating Arrangement (Linear and Circular)</li>
<li>Matrix and Word Formation</li>
<li>Non-verbal Reasoning (Mirror Images, Paper Folding, Figure Completion)</li>
<li>Venn Diagrams</li>
</ul>
<p><strong>Approach:</strong> Reasoning can be mastered through pattern recognition. Solve topic-wise questions first, then full mock papers. Speed is key. In CGL Tier I the whole paper is 60 minutes, so aim to finish the 25 reasoning questions in about 12 to 15 minutes.</p>
<p><strong>Books:</strong> M.K. Pandey (BSC Publication), R.S. Aggarwal Verbal &amp; Non-Verbal Reasoning</p>
<p><strong>Time allocation:</strong> 20–25% of total study time</p>

<h3>English Language &amp; Comprehension</h3>
<p>This section tests grammar, vocabulary, and reading comprehension.</p>
<p><strong>Key topics:</strong></p>
<ul>
<li>Reading Comprehension</li>
<li>Error Detection / Spotting the Error</li>
<li>Sentence Improvement</li>
<li>Fill in the Blanks (grammar-based and vocabulary-based)</li>
<li>One Word Substitution</li>
<li>Idioms and Phrases</li>
<li>Synonyms and Antonyms</li>
<li>Cloze Test</li>
<li>Para Jumbles</li>
</ul>
<p><strong>Approach:</strong> Read one English article or editorial daily to build comprehension and vocabulary naturally. Learn 10 new words per day. Practice grammar rules through exercise books rather than only theory.</p>
<p><strong>Books:</strong> SP Bakshi (Arihant), Word Power Made Easy (Norman Lewis), SSC English Mirror by Neetu Singh</p>
<p><strong>Time allocation:</strong> 20–25% of total study time</p>

<h3>General Awareness</h3>
<p>This section can be a major differentiator if prepared well — it takes the least time to attempt during the exam but requires consistent daily revision.</p>
<p><strong>Key areas:</strong></p>
<ul>
<li>History: Ancient, Medieval, Modern Indian History</li>
<li>Geography: Physical geography, Indian geography, world geography</li>
<li>Polity: Constitution, Parliament, Judiciary, governance</li>
<li>Economy: Basic economics, budget, banking terminology</li>
<li>Science: Physics, Chemistry, Biology (Class 9–10 level)</li>
<li>Current Affairs: Last 6 months of national and international news</li>
<li>Static GK: Countries-capitals-currencies, awards, sports, books and authors</li>
</ul>
<p><strong>Books:</strong> Lucent's GK (standard reference), NCERTs Classes 6–10, monthly current affairs PDF from reliable sources</p>
<p><strong>Time allocation:</strong> 15–20% of total study time</p>

<h2>6-Month Study Timetable for SSC CGL/CHSL</h2>
<table>
<tr><th>Phase</th><th>Duration</th><th>Focus</th></tr>
<tr><td>Foundation</td><td>Month 1–2</td><td>Cover all concepts systematically. No mocks yet — focus on understanding formulas and rules.</td></tr>
<tr><td>Practice</td><td>Month 3–4</td><td>Chapter-wise question practice daily. Target 50–100 questions per subject. Identify weak areas.</td></tr>
<tr><td>Mock Tests</td><td>Month 5</td><td>2 full mock tests per week. Detailed analysis of every mistake. Revise weak topics immediately.</td></tr>
<tr><td>Revision &amp; Final</td><td>Month 6</td><td>Daily mocks + revision of formulas, GK facts, and vocabulary. Increase test frequency to 3–4 per week.</td></tr>
</table>

<h2>Common Mistakes to Avoid</h2>
<ul>
<li>Studying without solving questions — theory alone is never enough for SSC</li>
<li>Skipping General Awareness assuming it is easy — it requires consistent daily effort</li>
<li>Not analysing mock test mistakes — this is where 70% of improvement comes from</li>
<li>Ignoring time management — practice within strict time limits from Day 1</li>
<li>Changing books frequently — stick to 1–2 standard books per subject and complete them thoroughly</li>
</ul>

<p>SSC exams are very learnable with the right strategy. Consistent daily effort of 6–8 hours over 6 months is typically sufficient to clear Tier I for most candidates. Start today — every day of preparation brings you closer to your government job.</p>
""",
    },
    {
        'title': 'Police Constable and Sub Inspector Jobs 2026: Open Vacancies Compared Side by Side',
        'slug': 'police-jobs-india-2026-guide',
        'category': 'career',
        'published_date': datetime.date(2026, 12, 12),
        'excerpt': 'Four police recruitments are open in December 2026: UKSSSC Constable (1,694), Gujarat Lokrakshak (12,752), UKSSSC Sub Inspector (200) and Gujarat PSI (241). Age, height, running test, written exam and pay compared from the official advertisements.',
        'meta_description': 'Police jobs Dec 2026: UKSSSC Constable, Gujarat Lokrakshak, UKSSSC SI and Gujarat PSI compared - age, height, running test, exam and pay from official notices.',
        'content': """
<p>Most "police jobs" guides list every force in India with rough numbers. This one does something narrower and, we think, more useful: it compares the police recruitments that are <strong>open right now</strong>, using only what their official advertisements say. As of 12 December 2026 there are four, two for Class 12 pass candidates (constable level) and two for graduates (sub inspector level). Each one has a full page on our site with the complete details.</p>

<h2>The four open police recruitments at a glance</h2>
<table>
<thead><tr><th>Recruitment</th><th>Posts</th><th>Qualification</th><th>Age</th><th>Pay</th><th>Last date</th></tr></thead>
<tbody>
<tr><td><a href="/content/job/395/">Gujarat Police Lokrakshak</a> (GPRB/202627/1)</td><td>12,752</td><td>Class 12</td><td>18 to 33 on 16 Dec 2026</td><td>Rs 26,000 fixed for 5 years</td><td>16 Dec 2026</td></tr>
<tr><td><a href="/content/job/381/">UKSSSC Uniformed Constable</a> (Advt 84/2026)</td><td>1,694</td><td>Class 12</td><td>18 to 25 for police, PAC and fireman; other posts up to 28, 30 or 35</td><td>Level 3, Rs 21,700 to 69,100</td><td>25 Dec 2026 (Forest Constable and Tiger Guard: 30 Dec)</td></tr>
<tr><td><a href="/content/job/396/">Gujarat Police PSI and Jailer Group-2</a> (GPRB/202627/4)</td><td>241</td><td>Graduate</td><td>Up to 35 on 16 Dec 2026</td><td>Rs 49,600 fixed for 5 years</td><td>16 Dec 2026</td></tr>
<tr><td><a href="/content/job/405/">UKSSSC Sub Inspector</a> (Advt 85/2026)</td><td>200</td><td>Graduate</td><td>21 to 35 on 1 Jul 2026</td><td>Level 7, Rs 44,900 to 1,42,400</td><td>31 Dec 2026</td></tr>
</tbody>
</table>
<p>The two Gujarat recruitments close first. If you are applying there, note that the General category fee of Rs 100 must be paid online by 19 December 2026, three days after the form closes; EWS, SC, ST, SEBC and ex-servicemen candidates pay nothing.</p>

<h2>Constable or sub inspector: what actually changes</h2>
<p>The constable posts ask for Class 12. The sub inspector posts ask for a degree (the one exception is UKSSSC's two Deputy Excise Inspector posts, which accept Class 12). In return the starting pay roughly doubles: Level 3 against Level 7 in Uttarakhand, and Rs 26,000 against Rs 49,600 a month in Gujarat. The sub inspector written exams are also harder. Gujarat PSI adds a descriptive language paper, and UKSSSC SI has a 200-mark paper where the constable paper has 100 marks. If you are a graduate, you can usually apply for both levels in the same year, because the physical test is similar and the written syllabus overlaps.</p>

<h2>Physical standards compared</h2>
<p>All four recruitments test your physique before the written exam. If you fail the physical stage, your written score never counts.</p>
<table>
<thead><tr><th></th><th>Height (men)</th><th>Height (women)</th><th>Chest (men)</th><th>Running test</th></tr></thead>
<tbody>
<tr><td>Gujarat Lokrakshak and PSI</td><td>165 cm (162 cm for ST originally from Gujarat)</td><td>155 cm (150 cm ST)</td><td>79 cm, 84 cm expanded, at least 5 cm expansion</td><td>Men 5,000 m in 25 min; women 1,600 m in 9 min 30 s; ex-servicemen 2,400 m in 12 min 30 s</td></tr>
<tr><td>UKSSSC Constable</td><td>165 cm (160 cm hill areas, 157.5 cm ST)</td><td>152 cm (147 cm ST and hill areas)</td><td>78.8 cm, 83.8 cm expanded (76.5/81.5 ST and hill)</td><td>Scored efficiency test; events and distances depend on the post</td></tr>
<tr><td>UKSSSC Sub Inspector</td><td>167.7 cm (162.6 cm hill areas, 160 cm ST)</td><td>152 cm (147 cm ST and hill areas); minimum weight 45 kg</td><td>78.8 cm, 83.8 cm expanded (76.5/81.5 ST and hill)</td><td>Men 5 km in 32 min; women 2 km in 15 min</td></tr>
</tbody>
</table>
<p>The Gujarat run is the toughest of the three: 5 km in 25 minutes is a pace of 5 minutes per kilometre, against 6 min 24 s per kilometre for the UKSSSC SI run. The UKSSSC SI test also has a cricket ball throw (50 m men, 20 m women), a long jump (13 feet men, 8 feet women), 5 chin-ups for men and a 25 m x 4 shuttle race in 30 seconds for women, and you must pass every event. Gujarat also rejects candidates with knock knee, flat feet, squint eye, varicose veins or colour blindness (colour blindness does not apply to jail sepoy posts). Our <a href="/content/guides/police-physical-test-running-height-chest/">police physical test guide</a> has a training plan for the run, and for measuring height and chest at home.</p>
<p>Hill-area and ST candidates in Uttarakhand get lower height limits only if they upload the certificate when they apply. Do not leave it for later.</p>

<h2>Written exams compared</h2>
<ul>
<li><strong>Gujarat Lokrakshak:</strong> 200 objective questions, 200 marks, 3 hours. Part A (80 marks) is reasoning and data interpretation 30, quantitative aptitude 30 and Gujarati comprehension 20. Part B (120 marks) is the Constitution 30, current affairs, science and general knowledge 40, and the history, culture and geography of Gujarat and India 50. You need 40% in each part. A wrong answer or a blank costs 0.25 marks, but marking option E ("not attempted") costs nothing.</li>
<li><strong>Gujarat PSI:</strong> Paper 1 is a 200-mark general studies MCQ (reasoning and quantitative aptitude 100, then the Constitution and public administration, history and geography, current affairs, and environment, science and economics at 25 each). It has the same 40% per part and option E rules. Paper 2 is a 100-mark descriptive paper in Gujarati and English (essay, precis, comprehension, letter writing and translation), which you must pass with 40%.</li>
<li><strong>UKSSSC Constable:</strong> 100 marks, 2 hours, offline on an OMR sheet, with a quarter mark deducted for each wrong answer. You need 45% (UR, EWS, OBC) or 35% (SC, ST) to qualify. The exam is provisionally on 4 April 2027.</li>
<li><strong>UKSSSC Sub Inspector:</strong> 200 marks, offline on OMR, with the same quarter-mark negative marking and the same 45%/35% minimums. It is tentatively on 18 April 2027, and UKSSSC will publish the syllabus separately. The final merit list is based on the written exam.</li>
</ul>
<p>Negative marking changes how you should guess. Our guide on <a href="/content/guides/negative-marking-when-to-guess/">when to guess under negative marking</a> works through the 0.25 and one-third penalties.</p>

<h2>Pay: fixed pay in Gujarat, regular pay scale in Uttarakhand</h2>
<p>The two states pay very differently in the first years. Gujarat appoints both constables and PSIs on a <strong>five-year contract at a fixed monthly amount</strong> (Rs 26,000 and Rs 49,600). Only after satisfactory service do they move to the regular pay scale of the post. Uttarakhand appoints straight into the pay matrix, at Level 3 for constables and Level 7 for sub inspectors, where dearness allowance and HRA are added to basic pay. To see roughly what Level 3 or Level 7 means in hand, use our <a href="/tools/7th-pay-commission-salary-calculator/">salary calculator</a>, or read <a href="/content/guides/7th-pay-commission-in-hand-salary-level-4-to-7/">in-hand salary for Levels 4 to 7</a>. Note that state DA rates can differ from the central rate.</p>

<h2>State rules that catch candidates out</h2>
<ul>
<li><strong>Uttarakhand link:</strong> for both UKSSSC recruitments you need one of these: an Uttarakhand domicile or permanent residence certificate, registration at an employment office in Uttarakhand by the last date, or Class 10 and 12 passed from schools in Uttarakhand. Reservation applies only to residents of Uttarakhand.</li>
<li><strong>Gujarat reservation:</strong> reservation and age relaxation are only for SC, ST, SEBC and EWS candidates originally from Gujarat, with certificates issued by the Gujarat Government by 16 December 2026. Lokrakshak candidates also need basic computer knowledge and a working knowledge of Gujarati, Hindi or both.</li>
<li><strong>Service bond:</strong> UKSSSC Civil Police, PAC/IRB and Fireman constables, and the SI-level police and fire posts, sign a bond to serve at least five years after training, or repay the training cost and stipend.</li>
<li><strong>Driving licence:</strong> Gujarat requires selected constables and PSIs to obtain a light or heavy motor vehicle licence during the contract period.</li>
<li><strong>Age band of your exact post:</strong> in the UKSSSC constable advertisement the band runs from 18-25 (Civil Police, PAC/IRB, Fireman) to 21-35 (Jail Warder). Forest Constable and Special Tiger Guard were raised to 18-28 on 4 December 2026. Our <a href="/content/guides/age-relaxation-government-jobs-2026/">age relaxation guide</a> explains how the category relaxations are added.</li>
</ul>

<h2>Before you submit the form</h2>
<ol>
<li>Check your age on the advertisement's cut-off date, not today's date: 16 December 2026 for Gujarat and 1 July 2026 for UKSSSC. Our <a href="/tools/age-eligibility-calculator/">age calculator</a> does this in a second.</li>
<li>For UKSSSC, keep your high school certificate and both sides of your Aadhaar card ready to upload; they are compulsory.</li>
<li>Upload every certificate you are claiming (category, hill area, ex-serviceman) with the form. Our <a href="/content/guides/document-verification-government-exams-checklist/">document verification checklist</a> lists what is checked later.</li>
<li>Start running now. The physical stage comes first, and the Gujarat dates can be announced at short notice on gprb.gujarat.gov.in.</li>
</ol>
<p>Not sure which of these you qualify for? Our <a href="/tools/job-eligibility-finder/">job eligibility finder</a> checks your age and qualification against every open job on the site.</p>

<h2>What about CRPF, BSF and the other central forces?</h2>
<p>Constable (GD) and sub inspector posts in the central armed police forces are filled through Staff Selection Commission exams. We write about a recruitment only once its official notice is out, so check ssc.gov.in for the current calendar, and come back here. We will add the next notification to this comparison when it is published.</p>

<h2 lang="hi">हिंदी में सार</h2>
<ul lang="hi">
<li><strong>खुली भर्तियाँ (12 दिसंबर 2026):</strong> गुजरात लोकरक्षक 12,752 पद (अंतिम तिथि 16 दिसंबर), उत्तराखण्ड वर्दीधारी आरक्षी 1,694 पद (25 दिसंबर), गुजरात PSI 241 पद (16 दिसंबर), उत्तराखण्ड उप निरीक्षक 200 पद (31 दिसंबर)</li>
<li><strong>योग्यता:</strong> आरक्षी/लोकरक्षक के लिए 12वीं; उप निरीक्षक/PSI के लिए स्नातक</li>
<li><strong>दौड़:</strong> गुजरात में पुरुष 5,000 मीटर 25 मिनट में, महिला 1,600 मीटर 9 मिनट 30 सेकंड में; उत्तराखण्ड SI में पुरुष 5 किमी 32 मिनट में, महिला 2 किमी 15 मिनट में</li>
<li><strong>वेतन:</strong> गुजरात में पहले 5 वर्ष नियत वेतन (₹26,000 और ₹49,600); उत्तराखण्ड में सीधे लेवल-3 और लेवल-7</li>
<li><strong>ध्यान दें:</strong> उत्तराखण्ड की भर्तियों के लिए मूल निवास, वहाँ के सेवायोजन कार्यालय में पंजीकरण, या 10वीं-12वीं उत्तराखण्ड से होना ज़रूरी है</li>
</ul>
<p><em>Sources: Gujarat Police Recruitment Board advertisements GPRB/202627/1 and GPRB/202627/4, and UKSSSC Advertisements 84/2026 (with the amendment of 4 December 2026) and 85/2026. Always read the full official notice before applying.</em></p>
""",
    },
]


class Command(BaseCommand):
    help = 'Seed 10 original editorial articles for AdSense content quality'

    def handle(self, *args, **options):
        created = 0
        for data in ARTICLES:
            obj, was_created = upsert(Article, 
                slug=data['slug'],
                defaults={
                    'title': data['title'],
                    'category': data['category'],
                    'published_date': data['published_date'],
                    'excerpt': data['excerpt'],
                    'meta_description': data['meta_description'],
                    'content': data['content'].strip(),
                },
            )
            if was_created:
                created += 1
                self.stdout.write(f'  Created: {obj.title[:60]}')
            else:
                self.stdout.write(f'  Updated: {obj.title[:60]}')

        self.stdout.write(self.style.SUCCESS(
            f'\nDone. {created} new articles created, {len(ARTICLES) - created} updated.'
        ))
