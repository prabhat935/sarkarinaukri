"""
Guides written for steady publication. Each has a future published_date and
stays hidden (Article.published) until that date arrives, so new guides appear
on the site every few days without a deploy.
"""
import datetime
from django.core.management.base import BaseCommand
from content.models import Article
from content.seeding import upsert


SCHEDULED_GUIDES = [
    {
        'title': 'Group A, B, C and D Posts Explained: What the Classification Means for Pay, Promotion and Selection',
        'slug': 'group-a-b-c-d-posts-explained',
        'category': 'career',
        'published_date': datetime.date(2026, 10, 27),
        'excerpt': 'Every central government post is classified as Group A, B or C. Here is how the groups map to pay levels, what "gazetted" means, who recruits for each group, and why Group D no longer exists.',
        'meta_description': 'Group A, B, C and D government posts explained: pay levels, gazetted vs non-gazetted, recruiting bodies, interviews and promotion under MACP.',
        'content': """<p>Notifications describe posts as "Group B, Non-Gazetted" or "Group C, Non-Ministerial", and aspirants often treat these labels as jargon. They are not. The group decides who recruits for the post, whether there is an interview, how senior the post is, and how your career is likely to progress. This guide explains the classification used by the central government.</p>

<h2>How Posts Are Classified</h2>
<p>Since the Sixth Pay Commission, central government posts are classified by their pay. Under the 7th CPC pay matrix the mapping is:</p>
<table>
<thead><tr><th>Group</th><th>Pay levels</th><th>Typical examples</th></tr></thead>
<tbody>
<tr><td>Group A</td><td>Level 10 and above</td><td>IAS, IPS, IRS and other civil services officers; Assistant Commandant; Assistant Professor in central institutions</td></tr>
<tr><td>Group B</td><td>Levels 6 to 9</td><td>Assistant Section Officer, Inspector (Income Tax / CGST), Junior Statistical Officer, Section Officer</td></tr>
<tr><td>Group C</td><td>Levels 1 to 5</td><td>Multi-Tasking Staff, Lower and Upper Division Clerk, Tax Assistant, Postal Assistant, Auditor</td></tr>
</tbody>
</table>
<p>Departments sometimes classify an individual post differently, so the notification is always the final word. But the pay level is a reliable first guide to the group.</p>

<h2>What Happened to Group D?</h2>
<p>Group D used to cover posts such as peon, chowkidar and safaiwala. Following the Sixth Pay Commission, these posts were upgraded and merged into Group C, mostly as <strong>Multi-Tasking Staff (MTS)</strong> at Pay Level 1. No new recruitment happens to "Group D" in the central government today, although some state governments and older documents still use the term.</p>

<h2>Gazetted and Non-Gazetted</h2>
<p>A <strong>gazetted</strong> post is one whose appointments are published in the Gazette of India. All Group A posts and senior Group B posts (broadly Levels 8 and 9) are gazetted. Junior Group B posts and all Group C posts are <strong>non-gazetted</strong>.</p>
<p>In practice, gazetted officers have more administrative authority, including the power to attest documents. Note that most government applications now accept <strong>self-attested</strong> copies, so you rarely need a gazetted officer's signature for recruitment forms.</p>

<h2>Who Recruits for Each Group</h2>
<ul>
<li><strong>Group A:</strong> mostly the UPSC, through the Civil Services, Engineering Services, CAPF and other examinations, or through direct recruitment with interview.</li>
<li><strong>Group B gazetted:</strong> often the UPSC, or promotion from lower grades.</li>
<li><strong>Group B non-gazetted and Group C:</strong> mostly the Staff Selection Commission (SSC) for central ministries and departments, and the Railway Recruitment Boards for railways. Banks, PSUs and state governments run their own systems.</li>
</ul>

<h2>Is There an Interview?</h2>
<p>Since 1 January 2016, the central government has <strong>discontinued interviews</strong> for recruitment to Group C and non-gazetted Group B posts. Selection for these is based on written tests, plus skill or physical tests where the post needs them. Interviews remain for most Group A and gazetted Group B posts. If you are weak in interviews, posts like ASO, Inspector and Auditor are decided entirely on your written performance.</p>

<h2>How Careers Progress</h2>
<p>Promotion depends on vacancies in the higher grade, so it can be slow in some cadres. To protect employees from stagnation, the <strong>Modified Assured Career Progression (MACP)</strong> scheme gives a financial upgrade to the next pay level after 10, 20 and 30 years of continuous service if you have not been promoted in that time. MACP raises your pay, not your post or responsibilities.</p>
<p>Movement between groups is possible. Group C employees can reach Group B through departmental promotion or limited departmental competitive examinations, and Group B officers can be promoted into Group A in many services. Many senior officers began their careers in Group C.</p>

<h2>Which Group Should You Aim For?</h2>
<p>There is no single right answer. Group A posts offer the most responsibility and pay, but the competition is intense and preparation can take years. Group B and Group C posts through SSC exams are more achievable, offer job security from the start, and still allow progress through promotions. A common and sensible path is to secure a Group B or C post first and continue preparing for higher exams while employed. Our guide to <a href="/content/guides/prepare-government-exams-while-working/">preparing for government exams while working full-time</a> explains how to manage that.</p>

<p><em>Classifications can differ between departments and between central and state governments. Always check the group and pay level printed in the official notification.</em></p>
""",
    },
    {
        'title': 'Negative Marking in Government Exams: When Guessing Helps and When It Hurts',
        'slug': 'negative-marking-when-to-guess',
        'category': 'preparation',
        'published_date': datetime.date(2026, 10, 30),
        'excerpt': 'A simple calculation shows when an educated guess raises your expected score in SSC, banking, railway and UPSC exams, and when it does not.',
        'meta_description': 'Negative marking explained with expected-score maths: when to guess in SSC, IBPS, RRB and UPSC exams, and how eliminating options changes the odds.',
        'content': """<p>"Should I attempt a question I am not sure about?" is one of the most common questions before an objective exam. Coaching advice ranges from "never guess" to "attempt everything". The honest answer depends on the exam's marking scheme, and you can work it out yourself with a little arithmetic.</p>

<h2>The Basic Idea: Expected Score</h2>
<p>For any guess, multiply the chance of being right by the marks you gain, and the chance of being wrong by the marks you lose. If the result is positive, guessing raises your score on average; if it is negative, it lowers it.</p>
<p><strong>Expected score = (chance right × marks for correct) − (chance wrong × marks deducted)</strong></p>

<h2>Common Marking Schemes</h2>
<p>Most objective government exams have four options and deduct either one-quarter or one-third of the marks for a wrong answer. Typical examples from recent notifications:</p>
<ul>
<li><strong>SSC exams</strong> such as CGL Tier I: 2 marks per question, 0.5 deducted for a wrong answer (one-quarter).</li>
<li><strong>Banking prelims</strong> (IBPS, SBI): one-quarter of the marks deducted.</li>
<li><strong>Railway (RRB) exams</strong> and <strong>UPSC Prelims</strong>: one-third of the marks deducted.</li>
</ul>
<p>Patterns change, so check the scheme in your own exam's notification before relying on the numbers below.</p>

<h2>Case 1: A Pure Random Guess</h2>
<p>With no idea at all, each of the four options has a 25% chance.</p>
<ul>
<li><strong>One-quarter penalty</strong> (SSC: +2 / −0.5): 0.25 × 2 − 0.75 × 0.5 = 0.5 − 0.375 = <strong>+0.125</strong> marks per question. Slightly positive.</li>
<li><strong>One-third penalty</strong> (UPSC: +2 / −0.66): 0.25 × 2 − 0.75 × 0.66 ≈ 0.5 − 0.5 = <strong>0</strong>. Pure guessing gains nothing on average.</li>
</ul>
<p>So even blind guessing is not harmful under a one-quarter penalty, and is neutral under one-third. But "on average" hides a lot of risk: on a single paper, a run of wrong guesses can cost you several marks.</p>

<h2>Case 2: You Can Eliminate One Option</h2>
<p>Now each of the remaining three options has a one-in-three chance.</p>
<ul>
<li><strong>One-quarter penalty:</strong> 0.33 × 2 − 0.67 × 0.5 ≈ 0.67 − 0.33 = <strong>+0.33</strong> per question.</li>
<li><strong>One-third penalty:</strong> 0.33 × 2 − 0.67 × 0.66 ≈ 0.67 − 0.44 = <strong>+0.22</strong> per question.</li>
</ul>

<h2>Case 3: You Can Eliminate Two Options</h2>
<p>A 50-50 guess.</p>
<ul>
<li><strong>One-quarter penalty:</strong> 0.5 × 2 − 0.5 × 0.5 = <strong>+0.75</strong> per question.</li>
<li><strong>One-third penalty:</strong> 0.5 × 2 − 0.5 × 0.66 ≈ <strong>+0.67</strong> per question.</li>
</ul>
<p>This is the key lesson: <strong>every option you can confidently rule out makes a guess much more valuable.</strong> A 50-50 guess is worth roughly a third of a correct answer.</p>

<h2>A Practical Rule</h2>
<ol>
<li><strong>Know it:</strong> answer.</li>
<li><strong>Can eliminate two options:</strong> almost always attempt.</li>
<li><strong>Can eliminate one option:</strong> usually attempt, especially in exams with a one-quarter penalty.</li>
<li><strong>No idea at all:</strong> skip in exams with a one-third penalty. In one-quarter exams it is a small positive bet, but only worth it if your score is near the cut-off and you need every mark.</li>
</ol>

<h2>The Hidden Costs of Guessing</h2>
<ul>
<li><strong>Time.</strong> Time spent agonising over a question you cannot solve is time taken from questions you can. Decide quickly, mark it, and move on.</li>
<li><strong>False confidence.</strong> The maths assumes your elimination is correct. If you "eliminate" the right answer, your odds get worse, not better. Only eliminate options you are genuinely sure are wrong.</li>
<li><strong>Sectional cut-offs.</strong> Some exams require a minimum score in each section. A few wrong guesses in a weak section can push you below that line even if your total is fine.</li>
</ul>

<h2>Use Your Mock Tests</h2>
<p>Track two numbers in every mock: how many guesses you made, and how many were right. Guessing breaks even at 20% accuracy under a one-quarter penalty and 25% under a one-third penalty; below that, your guesses are costing you marks. If your guessing accuracy is comfortably higher, say 40% or more, your elimination is working and educated guesses are worth taking. If it is close to the break-even point, improve your elimination before relying on it in the real exam.</p>
""",
    },
    {
        'title': 'EWS Certificate for Central Government Jobs: Who Qualifies, Income Rules and Common Mistakes',
        'slug': 'ews-certificate-central-government-jobs',
        'category': 'exam-guide',
        'published_date': datetime.date(2026, 11, 3),
        'excerpt': 'The EWS quota needs a certificate in the central government format, issued for the right financial year. Here is who qualifies, what counts as family income and assets, and the mistakes that lead to rejection.',
        'meta_description': 'EWS certificate for central government jobs: eligibility, ₹8 lakh income limit, property limits, family definition, issuing authority and common mistakes.',
        'content': """<p>The 10% reservation for Economically Weaker Sections (EWS) applies to central government jobs and admissions for candidates who are not covered by SC, ST or OBC reservation. Many eligible candidates either do not claim it, or claim it with a certificate that is rejected at document verification. This guide explains the central government rules.</p>

<h2>Who Can Claim EWS</h2>
<p>You may be eligible if you are <strong>not</strong> covered by the SC, ST or OBC reservation schemes and your family meets both of these conditions:</p>
<ol>
<li><strong>Income:</strong> gross annual family income is <strong>below ₹8 lakh</strong>. This includes income from <strong>all sources</strong>: salary, agriculture, business and profession. Unlike the OBC creamy layer test, salary and agricultural income are counted.</li>
<li><strong>Assets:</strong> the family does <strong>not</strong> own any of the following:
<ul>
<li>5 acres of agricultural land or more</li>
<li>A residential flat of 1,000 sq ft or more</li>
<li>A residential plot of 100 sq yards or more in a notified municipality</li>
<li>A residential plot of 200 sq yards or more outside notified municipalities</li>
</ul>
</li>
</ol>
<p>The income is assessed for the <strong>financial year before</strong> the year of application.</p>

<h2>Who Counts as "Family"</h2>
<p>For EWS purposes, family means you, your parents, your siblings below 18, your spouse and your children below 18. Property held by this family in different places is added together when applying the asset limits.</p>

<h2>Who Issues the Certificate</h2>
<p>The income and asset certificate is issued by a revenue authority, typically the Tehsildar or an officer above that rank, such as the Sub-Divisional Magistrate, Additional District Magistrate or District Magistrate. The exact authority varies by state. Many states let you apply online through their e-district or service portal.</p>

<h2>Central Format Versus State Format</h2>
<p>This is the most common mistake. The central government prescribes its own format, the <strong>Income and Asset Certificate</strong>. Some states issue EWS certificates under their own rules and formats, which are valid for state jobs but may <strong>not</strong> be accepted for central recruitment such as SSC, RRB, banking or UPSC. When applying for a central job, ask the issuing office specifically for the certificate in the central government format, and compare it with the format attached to your notification.</p>

<h2>Validity and Dates</h2>
<p>Because the income test is tied to a financial year, an EWS certificate is effectively valid for one year. Recruitment notifications usually state which financial year's certificate is required, or the date by which it must have been issued. A certificate from an earlier year, or one issued after the cut-off date, can lead to rejection even if you are genuinely eligible. If your recruitment takes longer than a year, keep your certificate renewed.</p>

<h2>What EWS Does and Does Not Give You</h2>
<ul>
<li><strong>Reserved vacancies:</strong> yes, EWS seats are shown separately in the vacancy table.</li>
<li><strong>Separate cut-off:</strong> yes, merit lists are prepared category-wise, so the EWS cut-off can differ from the general cut-off.</li>
<li><strong>Age relaxation:</strong> no. In central government recruitment, EWS candidates follow the same age limits as unreserved candidates.</li>
<li><strong>Fee exemption:</strong> generally no. Most central recruitment bodies exempt women, SC, ST, PwBD and ex-servicemen candidates, but not EWS candidates. Check the fee section of your notification.</li>
</ul>

<h2>Common Mistakes That Lead to Rejection</h2>
<ul>
<li>Submitting a state-format EWS certificate for a central job</li>
<li>Using a certificate for the wrong financial year</li>
<li>Calculating income without salary or agricultural income</li>
<li>Ignoring property owned by parents in another town or village</li>
<li>Claiming EWS in the application without having the certificate, assuming you can get it later</li>
</ul>

<h2>A Quick Checklist</h2>
<ul>
<li>Not covered by SC, ST or OBC reservation</li>
<li>Family income from all sources below ₹8 lakh for the relevant year</li>
<li>Family property within all four limits</li>
<li>Certificate in the central government format, for the year the notification requires</li>
<li>Name, father's name and address exactly matching your other documents</li>
</ul>

<p><em>Rules can be revised by government orders. Always follow the EWS clause and certificate format printed in your recruitment notification.</em></p>
""",
    },
    {
        'title': 'How to Prepare for Government Exams While Working a Full-Time Job',
        'slug': 'prepare-government-exams-while-working',
        'category': 'preparation',
        'published_date': datetime.date(2026, 11, 6),
        'excerpt': 'A realistic weekly plan for aspirants with a full-time job: how many hours actually matter, how to use weekdays versus weekends, and how to avoid burning out.',
        'meta_description': 'Preparing for SSC, banking or state exams with a full-time job: a realistic weekly study plan, time-saving habits, and how to avoid burnout.',
        'content': """<p>Many successful candidates prepared while working, whether in a private job, a contract post or a lower government position. It is harder than full-time preparation, but it has real advantages: financial security, less pressure on each attempt, and the discipline that a job builds. The key is a plan that fits around your work rather than one copied from full-time aspirants.</p>

<h2>Be Realistic About Hours</h2>
<p>Full-time aspirants often study 8 to 10 hours a day. With a job, that is impossible, and trying to match it leads to exhaustion within weeks. A sustainable target is:</p>
<ul>
<li><strong>Weekdays:</strong> 1.5 to 2 hours a day</li>
<li><strong>Weekends:</strong> 5 to 6 hours a day</li>
</ul>
<p>That adds up to roughly 18 to 22 focused hours a week. Kept up for 8 to 10 months, it is enough for exams like SSC CGL, CHSL or banking prelims for most candidates, provided the hours are focused.</p>

<h2>Use Weekdays for Short, Repeatable Work</h2>
<p>After a working day, deep learning of new topics is hard. Weekday sessions work best for tasks that need consistency more than concentration:</p>
<ul>
<li>A 30-minute sectional quiz in quantitative aptitude or reasoning</li>
<li>Vocabulary and grammar practice for English</li>
<li>Current affairs revision from short notes</li>
<li>Reviewing mistakes from your last mock test</li>
</ul>
<p>Morning sessions before work often work better than late nights. Even 45 minutes before work, when your mind is fresh, can be more productive than two tired hours at night.</p>

<h2>Use Weekends for Deep Work</h2>
<p>Save the hard tasks for weekends:</p>
<ul>
<li><strong>Saturday:</strong> learn new concepts in your weakest subject, in two blocks of about two hours with a break between them.</li>
<li><strong>Sunday:</strong> take one full-length mock test in exam conditions, then spend at least an hour analysing it. The analysis matters more than the score.</li>
</ul>

<h2>A Sample Week</h2>
<table>
<thead><tr><th>Day</th><th>Focus</th><th>Time</th></tr></thead>
<tbody>
<tr><td>Monday</td><td>Quant practice + mock mistakes</td><td>1.5 hours</td></tr>
<tr><td>Tuesday</td><td>Reasoning practice + current affairs</td><td>1.5 hours</td></tr>
<tr><td>Wednesday</td><td>English + current affairs</td><td>1.5 hours</td></tr>
<tr><td>Thursday</td><td>Quant practice</td><td>1.5 hours</td></tr>
<tr><td>Friday</td><td>Light revision or rest</td><td>0–1 hour</td></tr>
<tr><td>Saturday</td><td>New concepts in weakest subject</td><td>5 hours</td></tr>
<tr><td>Sunday</td><td>Full mock test + analysis</td><td>4–5 hours</td></tr>
</tbody>
</table>

<h2>Habits That Save Time</h2>
<ul>
<li><strong>Use your commute.</strong> Current affairs, vocabulary and static GK can be revised on a phone during travel.</li>
<li><strong>Keep one set of books per subject.</strong> With limited time, switching between many sources wastes hours. Pick one standard book and one question bank per subject and finish them.</li>
<li><strong>Make short notes as you go.</strong> You will not have time to re-read whole books before the exam. Your own one-page summaries will be your revision material.</li>
<li><strong>Plan the week on Sunday night.</strong> Deciding in advance what you will study each day removes the daily "what should I do" delay.</li>
</ul>

<h2>Protect Your Health and Your Job</h2>
<p>Sleep is not optional. Studying until 2 AM every night will hurt both your work and your exam performance. Aim for at least 6 to 7 hours of sleep. Take one evening a week completely off. Do not neglect your job: it is your safety net, and losing it adds pressure that makes preparation harder.</p>

<h2>Use Your Leave Wisely</h2>
<p>Save your annual leave for the final two to three weeks before the exam. That is when full-day revision and daily mock tests give the biggest return. A week of leave just before the exam is worth far more than the same days taken randomly earlier in the year.</p>

<h2>Stay Patient</h2>
<p>Working candidates often feel they are falling behind full-time aspirants. Comparisons are not useful. Your preparation may take one extra attempt, but you are doing it without financial stress, and many working candidates clear their exams precisely because they can afford to stay consistent over a longer period.</p>
""",
    },
    {
        'title': 'OBC Non-Creamy Layer Certificate for Central Government Jobs: Rules, Income Test and Common Mistakes',
        'slug': 'obc-non-creamy-layer-certificate-central-jobs',
        'category': 'exam-guide',
        'published_date': datetime.date(2026, 11, 10),
        'excerpt': 'OBC reservation in central jobs needs a Non-Creamy Layer certificate in the central format, and your caste must be on the central list. Here is how the creamy layer is decided and the mistakes that cost candidates their seat.',
        'meta_description': 'OBC NCL certificate for central government jobs: creamy layer rules, ₹8 lakh income test, central vs state list, certificate format and validity.',
        'content': """<p>OBC candidates in central government recruitment get 27% reservation and age relaxation, but only if they hold a valid <strong>Non-Creamy Layer (NCL)</strong> certificate in the central government format. Every year, selected candidates lose their seats at document verification because of the wrong certificate. This guide explains the rules that matter.</p>

<h2>Rule 1: Your Caste Must Be on the Central List</h2>
<p>There are two OBC lists: the state list, maintained by each state, and the <strong>Central List</strong>, maintained for central government purposes. A caste can be on a state's list but not on the Central List for that state. For central jobs such as SSC, RRB, banking and UPSC, only the Central List counts. You can check the Central List for your state on the National Commission for Backward Classes (NCBC) website.</p>

<h2>Rule 2: You Must Not Be in the Creamy Layer</h2>
<p>The creamy layer is decided by your <strong>parents'</strong> status and income, not your own. Your own income and your spouse's income are not considered. The two main tests are:</p>

<h3>The status test</h3>
<p>You fall in the creamy layer if, broadly, either parent is a directly recruited Group A officer, or both parents are directly recruited Group B officers, or a parent holds certain constitutional or senior posts. Equivalent rules apply to parents in PSUs, banks and the armed forces. If your parents are in government service, their post and its group largely decide the question.</p>

<h3>The income and wealth test</h3>
<p>For families not covered by the status test, you fall in the creamy layer if the parents' gross annual income is <strong>₹8 lakh or more for three consecutive years</strong>. Importantly, <strong>income from salary and from agricultural land is not counted</strong> in this test. Only income from other sources, such as business, profession or property, is added up.</p>
<p>This is very different from the EWS test, where income from all sources counts. Many candidates wrongly assume they are in the creamy layer because their parents' salary exceeds ₹8 lakh.</p>

<h2>Rule 3: The Certificate Must Be in the Central Format</h2>
<p>State governments issue OBC certificates in their own formats for state purposes. For central jobs, you need the certificate in the format prescribed by the central government, usually titled "Form of Certificate to be Produced by Other Backward Classes Applying for Appointment to Posts under the Government of India". Recruitment notifications usually attach this format. Show it to the issuing office when you apply.</p>

<h2>Rule 4: Check the Date Requirement</h2>
<p>Because creamy layer status can change, recruitment bodies specify when the certificate must have been issued, often relative to the closing date of applications. A certificate that is too old may not be accepted. Read the certificate clause of your notification, and if your recruitment runs over a long period, keep the certificate updated.</p>

<h2>What OBC NCL Status Gives You</h2>
<ul>
<li><strong>Reserved vacancies:</strong> OBC seats are shown separately in the vacancy table.</li>
<li><strong>Age relaxation:</strong> 3 years over the upper age limit in most central recruitment.</li>
<li><strong>Separate cut-off:</strong> merit lists are drawn up category-wise.</li>
<li><strong>Fee exemption:</strong> generally not. Most central recruitment bodies do not exempt OBC candidates from fees, unless they also fall in another exempt group such as women.</li>
</ul>

<h2>Common Mistakes</h2>
<ul>
<li>Using a state-format OBC certificate for a central job</li>
<li>Caste on the state list but not the Central List</li>
<li>Counting parents' salary or agricultural income in the ₹8 lakh test</li>
<li>A certificate issued outside the date window in the notification</li>
<li>Applying as OBC and only arranging the certificate after selection</li>
</ul>

<h2>If You Are Unsure</h2>
<p>If your family situation is unusual, for example one parent in government service and one in business, read the detailed creamy layer rules issued by the Department of Personnel and Training, or ask at the office that issues certificates. If you cannot get a valid NCL certificate in time, it is safer to apply in the unreserved category than to claim OBC status you cannot prove.</p>

<p><em>Creamy layer rules and certificate formats are set by government orders and can be revised. Always follow the clause and format in your recruitment notification.</em></p>
""",
    },
    {
        'title': 'Answer Keys Explained: How to Calculate Your Score and Challenge a Wrong Answer',
        'slug': 'answer-key-calculate-score-raise-objection',
        'category': 'exam-guide',
        'published_date': datetime.date(2026, 11, 13),
        'excerpt': 'When a provisional answer key is released, you have a few days to check your score and challenge mistakes. Here is how to calculate your marks correctly and write an objection that gets accepted.',
        'meta_description': 'How to use a government exam answer key: calculate your score with negative marking, understand normalisation, and file an objection that gets accepted.',
        'content': """<p>Most objective government exams release a <strong>provisional answer key</strong> a few weeks after the exam, along with each candidate's response sheet. This is a short window that many candidates waste. Used properly, it tells you roughly where you stand and gives you a chance to correct the commission's mistakes, which do happen.</p>

<h2>Provisional and Final Answer Keys</h2>
<ul>
<li>The <strong>provisional answer key</strong> is published first, with a window of a few days for objections.</li>
<li>Experts review the objections, and the commission then publishes the <strong>final answer key</strong>, usually with or after the result.</li>
<li>Your marks are calculated using the final key. Questions found to be wrong may be corrected, or dropped with marks given to everyone.</li>
</ul>

<h2>Step 1: Download Your Response Sheet</h2>
<p>Log in with your registration details on the official website. Your response sheet shows each question, the option you chose, and the provisional correct answer. Save a copy or print it. The link is usually only available while the objection window is open.</p>

<h2>Step 2: Calculate Your Raw Score</h2>
<p>Count your correct, wrong and unattempted questions, section by section. Then apply the marking scheme from your notification:</p>
<p><strong>Raw score = (correct × marks per question) − (wrong × marks deducted)</strong></p>
<p>Example for an exam with 2 marks per question and 0.5 deducted for each wrong answer: 70 correct, 18 wrong and 12 unattempted gives 70 × 2 − 18 × 0.5 = 140 − 9 = <strong>131</strong>.</p>
<p>Also calculate each section separately if your exam has sectional cut-offs.</p>

<h2>Step 3: Understand Normalisation</h2>
<p>When an exam is held in many shifts, the papers differ in difficulty. Commissions such as the SSC <strong>normalise</strong> scores so candidates in harder shifts are not disadvantaged. Your final normalised score can therefore be a few marks higher or lower than your raw score. Raw scores are still useful for judging where you stand, but compare them with cut-offs carefully. Previous cut-offs are usually published as normalised marks.</p>

<h2>Step 4: Check the Key for Errors</h2>
<p>Go through every question you got "wrong", and every one you were unsure about. For each, ask:</p>
<ul>
<li>Is the official answer actually correct?</li>
<li>Is more than one option correct?</li>
<li>Is the question itself wrongly framed, or missing information?</li>
<li>Is there a difference between the English and Hindi versions?</li>
</ul>

<h2>Step 5: File an Objection That Gets Accepted</h2>
<p>Objections are submitted online during the window, usually with a fee per question challenged; for example, the SSC's notice for the Junior Engineer Examination, 2026 set ₹50 per question challenged. The notice for your exam states the fee and whether it is refunded when a challenge is accepted. To give your objection the best chance:</p>
<ul>
<li><strong>Be specific.</strong> State the question number, the official answer, and the answer you believe is correct.</li>
<li><strong>Cite an authoritative source.</strong> Standard textbooks, NCERT books, government websites and official documents carry weight. Coaching notes, YouTube videos and unsourced websites generally do not.</li>
<li><strong>Explain briefly.</strong> Two or three clear sentences are better than a long argument.</li>
<li><strong>Challenge only real errors.</strong> Objections are reviewed by subject experts. Challenging every question you got wrong wastes your money.</li>
</ul>

<h2>Step 6: Decide What to Do Next</h2>
<p>Compare your estimated score with the previous year's cut-off for your category. Remember that cut-offs change with the number of vacancies and the paper's difficulty, so treat this as a rough guide.</p>
<ul>
<li><strong>Comfortably above the previous cut-off:</strong> start preparing for the next stage immediately. Do not wait for the result.</li>
<li><strong>Close to the cut-off:</strong> prepare for the next stage anyway, while also continuing preparation for upcoming exams.</li>
<li><strong>Clearly below:</strong> analyse which sections cost you marks and use that to plan your next attempt.</li>
</ul>

<h2>Keep Your Records</h2>
<p>Save your response sheet, your score calculation and any objection receipts until the final result is declared. If there is a discrepancy later, these are your evidence.</p>
""",
    },
    {
        'title': 'Age Relaxation for Ex-Servicemen in Government Jobs: How the Calculation Works',
        'slug': 'ex-servicemen-age-relaxation-calculation',
        'category': 'exam-guide',
        'published_date': datetime.date(2026, 11, 17),
        'excerpt': 'Ex-servicemen do not simply get "3 extra years". Their military service is first deducted from their age. Here is how the calculation works for SSC-type exams, with worked examples.',
        'meta_description': 'Ex-servicemen age relaxation explained: how military service is deducted from age, worked examples for SSC exams, and conditions to check in the notification.',
        'content': """<p>Ex-servicemen (ESM) are among the most experienced candidates in civil recruitment, but the age rules that apply to them are widely misunderstood. Many retiring personnel assume they are too old to apply, when in fact the rules may allow them. This guide explains how the calculation works in central recruitment such as SSC exams.</p>

<h2>The Rule in One Line</h2>
<p>For most central Group C and non-gazetted Group B recruitment, an ex-serviceman's age is calculated by <strong>deducting the period of military service from their actual age</strong>. The resulting age may exceed the post's upper age limit by up to <strong>3 years</strong>. SSC notifications express this as relaxation of "3 years after deduction of the military service rendered from the actual age as on the closing date".</p>

<h2>Worked Examples</h2>
<p>Suppose a post has an upper age limit of 27 years for unreserved candidates. With the ESM relaxation, the effective limit after deduction is 27 + 3 = <strong>30 years</strong>.</p>

<h3>Example 1</h3>
<ul>
<li>Actual age on the relevant date: 38 years</li>
<li>Military service: 17 years</li>
<li>Age after deduction: 38 − 17 = <strong>21 years</strong></li>
<li>21 is within 30, so the candidate is <strong>eligible</strong>.</li>
</ul>

<h3>Example 2</h3>
<ul>
<li>Actual age: 42 years</li>
<li>Military service: 10 years</li>
<li>Age after deduction: 42 − 10 = <strong>32 years</strong></li>
<li>32 exceeds 30, so the candidate is <strong>not eligible</strong> for this post.</li>
</ul>

<h3>Example 3: a post with a higher age limit</h3>
<ul>
<li>Upper age limit: 32 years, so the ESM limit is 35</li>
<li>Actual age 45, military service 15 years: 45 − 15 = <strong>30 years</strong></li>
<li>30 is within 35, so <strong>eligible</strong>.</li>
</ul>
<p>Count military service in years, months and days, and use the exact "as on" date given in the notification. Rounding can make the difference at the margin.</p>

<h2>Who Counts as an Ex-Serviceman</h2>
<p>The definition is set by government rules and broadly covers personnel of the Army, Navy and Air Force who have retired or been released after earning a pension, or released on completing their specified term of engagement, or released on medical grounds or for other reasons beyond their control. Personnel who leave at their own request before completing their term, or who are dismissed, are generally not covered. If your discharge circumstances are unusual, check the precise definition in the notification.</p>

<h2>Applying Before Release</h2>
<p>Recruitment notifications commonly allow serving personnel who will complete their specified term within one year of the closing date to apply as ex-servicemen, on producing a certificate from their competent authority. Check whether your notification allows this and which certificate it requires.</p>

<h2>Using ESM Status More Than Once</h2>
<p>Under central rules, an ex-serviceman who has already joined a civil post on a regular basis after claiming ESM benefits generally cannot use ESM reservation again for another civil post. There are exceptions, for example for those who apply for a new post before joining the first one and declare this properly. If you already hold a civil job, read the notification's ESM clause carefully, and be honest in your declarations: wrong claims can lead to cancellation of selection.</p>

<h2>Combining With Other Relaxations</h2>
<p>Ex-servicemen who also belong to the SC, ST or OBC categories may be entitled to additional relaxation, and disabled ex-servicemen have separate provisions. The notification's age relaxation table lists each combination. Do not assume relaxations can simply be added together; follow the table.</p>

<h2>Documents to Keep Ready</h2>
<ul>
<li>Discharge book, release order or pension payment order (PPO) showing your dates of service</li>
<li>Undertaking or certificate from the competent authority, if applying before release</li>
<li>Category certificate in the central format, if claiming SC, ST or OBC status too</li>
<li>A declaration about any previous civil employment obtained using ESM benefits</li>
</ul>

<p><em>Age relaxation rules differ between central, state and PSU recruitment, and between posts. The ESM clause and age relaxation table in your notification are the final authority.</em></p>
""",
    },
    {
        'title': 'Typing and Skill Tests in SSC Exams: Speed Requirements and How to Prepare',
        'slug': 'ssc-typing-skill-test-preparation',
        'category': 'preparation',
        'published_date': datetime.date(2026, 11, 19),
        'excerpt': 'Several SSC posts need a typing or data entry test after the written exam. It is qualifying only, but failing it ends your selection. Here are the usual speed requirements and a 6-week practice plan.',
        'meta_description': 'SSC typing test and data entry skill test explained: speed requirements for CHSL and CGL posts, how the test works, and a 6-week practice plan.',
        'content': """<p>After clearing the written exam, many candidates for posts like Lower Division Clerk, Data Entry Operator or Tax Assistant face one more hurdle: a typing or data entry skill test. It is <strong>qualifying only</strong>, so it does not add to your marks, but if you fail it you are out, regardless of your written score. Every cycle, some high scorers lose their selection here because they started practising too late.</p>

<h2>Which Posts Need a Skill Test</h2>
<p>Requirements vary between notifications, but in recent SSC exams:</p>
<ul>
<li><strong>CHSL, Lower Division Clerk / Junior Secretariat Assistant:</strong> a typing test.</li>
<li><strong>CHSL, Data Entry Operator:</strong> a data entry skill test.</li>
<li><strong>CGL, Tax Assistant:</strong> a Data Entry Speed Test (DEST).</li>
<li><strong>CGL, Assistant Section Officer and some other posts:</strong> a Computer Proficiency Test (CPT) covering word processing, spreadsheets and presentations.</li>
</ul>
<p>Check your own notification: the posts, tests and standards are listed in the scheme of examination.</p>

<h2>Usual Speed Requirements</h2>
<table>
<thead><tr><th>Test</th><th>Typical standard in recent notifications</th></tr></thead>
<tbody>
<tr><td>Typing test (English)</td><td>35 words per minute (about 10,500 key depressions per hour)</td></tr>
<tr><td>Typing test (Hindi)</td><td>30 words per minute (about 9,000 key depressions per hour)</td></tr>
<tr><td>CHSL Data Entry Operator skill test (most departments)</td><td>8,000 key depressions per hour on a computer, 15-minute test</td></tr>
<tr><td>CHSL Data Entry Operator in Consumer Affairs, the SSC and Culture</td><td>15,000 key depressions per hour, 15-minute test</td></tr>
</tbody>
</table>
<p>Tests usually last 10 to 15 minutes, and you type a given passage. Accuracy matters as well as speed: errors are counted, and too many mistakes mean failure even if your speed is high. Candidates with certain disabilities may get extra time or exemption under the rules in the notification.</p>

<h2>Choosing English or Hindi</h2>
<p>You usually choose the typing test language when you apply, and you cannot change it later. Choose the one you can type faster and more accurately, not the one you think is easier. For Hindi typing, check which keyboard layouts the notification permits and practise on that layout from the start, because switching layouts later is very difficult.</p>

<h2>A 6-Week Practice Plan</h2>
<p>Start this plan as soon as your written exam is over. Do not wait for the result.</p>
<ul>
<li><strong>Weeks 1–2: correct technique.</strong> Learn touch typing with all ten fingers, using the home row. Speed will drop at first; that is normal. Practise 30 to 45 minutes a day and do not look at the keyboard.</li>
<li><strong>Weeks 3–4: build speed.</strong> Type passages similar to exam passages, from newspapers or government reports, for 45 to 60 minutes a day. Measure your speed and accuracy each session.</li>
<li><strong>Weeks 5–6: exam conditions.</strong> Do timed 10 or 15 minute tests on unfamiliar passages, exactly like the real test. Aim for a comfortable margin, about 20% above the required speed, so nerves on the day do not push you below it.</li>
</ul>

<h2>Practical Tips</h2>
<ul>
<li><strong>Practise on a standard desktop keyboard</strong>, not only a laptop. Exam centres use desktop keyboards, and the key spacing feels different.</li>
<li><strong>Accuracy first.</strong> Correcting mistakes costs time, and uncorrected ones count as errors. A steady, accurate pace beats a fast, error-filled one.</li>
<li><strong>Don't stop for one mistake.</strong> Under exam rules, it is often better to continue than to go back several words. Know how errors are counted in your test.</li>
<li><strong>Learn basic editing keys</strong> such as Shift, Backspace and the arrow keys, and avoid relying on the mouse.</li>
<li><strong>Check your posture.</strong> Sit straight with your wrists level. Discomfort slows you down over a 15-minute test.</li>
</ul>

<h2>On the Day</h2>
<p>Arrive early, check that your keyboard and chair are comfortable, and tell the invigilator immediately if any key is faulty, before the test starts. Read the instructions on screen carefully: some tests do not allow backspace, or count errors in a particular way. Stay calm, keep a steady rhythm, and remember that you only need to qualify, not to top the test.</p>
""",
    },
    {
        'title': 'Percentages for SSC, Railway and Bank Exams: Concepts, Shortcuts and 15 Practice Questions',
        'slug': 'percentages-government-exams-practice',
        'category': 'preparation',
        'published_date': datetime.date(2026, 11, 27),
        'excerpt': 'Percentages sit underneath profit and loss, interest, data interpretation and many reasoning questions. Learn the concepts, the fraction table and the shortcuts, then try 15 exam-style questions with step-by-step answers.',
        'meta_description': 'Percentages for SSC, railway and bank exams: fraction table, percentage change, successive change shortcuts and 15 practice questions with solutions.',
        'content': """<p>Percentages are the most useful single topic in the quantitative section of government exams. Even when a question is labelled profit and loss, discount, simple interest, population growth or data interpretation, the working underneath is usually a percentage calculation. Getting fast and accurate here pays off across the whole paper. This tutorial covers the ideas you need, the shortcuts that save time, and fifteen practice questions in the style of SSC, railway and bank exams, each with a worked solution.</p>

<h2>1. What a Percentage Means</h2>
<p>"Per cent" means "out of 100". So 35% means 35 out of every 100, or 35/100. Three conversions cover almost everything:</p>
<ul>
<li><strong>x% of y</strong> = x &times; y / 100. For example, 12% of 450 = 12 &times; 450 / 100 = 54.</li>
<li><strong>What percentage is a of b?</strong> = a / b &times; 100. For example, 45 out of 180 is 45 / 180 &times; 100 = 25%.</li>
<li><strong>Percentage to fraction:</strong> divide by 100 and simplify. 37.5% = 37.5/100 = 3/8.</li>
</ul>
<p><strong>Swap trick:</strong> x% of y is always equal to y% of x. To find 8% of 50, work out 50% of 8 instead, which is 4. To find 16% of 25, work out 25% of 16, which is 4.</p>

<h2>2. The Fraction Table to Learn by Heart</h2>
<p>Most exam numbers are chosen to fit these fractions. Knowing them turns long multiplication into a single step: 37.5% of 640 is 3/8 of 640, which is 240.</p>
<table>
<thead><tr><th>Fraction</th><th>Percentage</th><th>Fraction</th><th>Percentage</th></tr></thead>
<tbody>
<tr><td>1/2</td><td>50%</td><td>1/9</td><td>11.11% (11 1/9%)</td></tr>
<tr><td>1/3</td><td>33.33% (33 1/3%)</td><td>1/10</td><td>10%</td></tr>
<tr><td>1/4</td><td>25%</td><td>1/11</td><td>9.09% (9 1/11%)</td></tr>
<tr><td>1/5</td><td>20%</td><td>1/12</td><td>8.33% (8 1/3%)</td></tr>
<tr><td>1/6</td><td>16.67% (16 2/3%)</td><td>1/16</td><td>6.25%</td></tr>
<tr><td>1/7</td><td>14.29% (14 2/7%)</td><td>1/20</td><td>5%</td></tr>
<tr><td>1/8</td><td>12.5%</td><td>1/25</td><td>4%</td></tr>
</tbody>
</table>
<p>Multiples follow directly: 3/8 = 37.5%, 5/8 = 62.5%, 2/3 = 66.67%, 5/6 = 83.33% and 4/7 = 57.14%.</p>

<h2>3. Percentage Increase and Decrease</h2>
<p><strong>Percentage change = (new value &minus; old value) / old value &times; 100.</strong> Always divide by the <em>old</em> value, the one you start from. This is where most mistakes happen.</p>
<p><em>Example:</em> a bus fare rises from &#8377;250 to &#8377;300. The increase is 50, and 50 / 250 &times; 100 = 20%. If the fare then falls back from &#8377;300 to &#8377;250, the decrease is 50 / 300 &times; 100 = 16.67%, not 20%, because the starting value is now 300.</p>
<p><strong>Multiplying factors</strong> make chained calculations quick. An increase of r% multiplies a value by (1 + r/100), and a decrease of r% multiplies it by (1 &minus; r/100). A 15% increase is &times; 1.15; a 15% decrease is &times; 0.85.</p>

<h2>4. Successive Changes</h2>
<p>When a value changes by a% and then by b%, the overall change is <strong>a + b + (a &times; b)/100</strong>. Use a negative number for a decrease.</p>
<ul>
<li>+20% then &minus;10%: 20 &minus; 10 + (20 &times; &minus;10)/100 = 10 &minus; 2 = <strong>+8%</strong>.</li>
<li>+10% then &minus;10%: 10 &minus; 10 &minus; 1 = <strong>&minus;1%</strong>. Equal rises and falls always leave you slightly lower.</li>
<li>Successive discounts of 20% and 10%: &minus;20 &minus; 10 + 2 = &minus;28%, so the single equivalent discount is <strong>28%</strong>, not 30%.</li>
</ul>

<h2>5. Price and Consumption</h2>
<p>If the price of an item rises by r% and you want to spend the same amount, you must cut consumption by <strong>r / (100 + r) &times; 100</strong>%. If the price falls by r%, you can increase consumption by <strong>r / (100 &minus; r) &times; 100</strong>%.</p>
<p><em>Example:</em> petrol becomes 25% dearer. To keep spending the same, cut use by 25 / 125 &times; 100 = 20%. The same formula answers "A is 25% more than B; by what percentage is B less than A?" The answer is again 20%.</p>

<h2>6. Working Backwards to the Original</h2>
<p>If a value after an r% increase is V, the original is V / (1 + r/100). After a 20% increase a price is &#8377;360, so the original was 360 / 1.2 = &#8377;300. A common trap is to take 20% of 360 (72) and subtract it, which gives 288 and is wrong.</p>

<h2>7. Growth Over Several Years</h2>
<p>When a population or amount grows by r% every year on the new total, the value after n years is <strong>P &times; (1 + r/100)<sup>n</sup></strong>. A town of 10,000 growing at 10% a year has 10,000 &times; 1.1 &times; 1.1 = 12,100 people after two years, not 12,000, because the second year's growth is on 11,000.</p>

<h2>8. Marks and Election Questions</h2>
<p>These questions give two facts about the same total and ask for the total. Write each fact as an equation in the total and compare.</p>
<p><em>Example:</em> one candidate scores 40% of the maximum marks and fails by 20 marks; another scores 50% and gets 10 marks more than the pass mark. The gap between them is 50% &minus; 40% = 10% of the maximum, and in marks it is 20 + 10 = 30. So 10% of the maximum is 30, the maximum is 300, and the pass mark is 40% of 300 + 20 = 140.</p>

<h2>Practice Questions</h2>
<p>Try each one before opening the answer. In the exam, aim to solve this type in under a minute.</p>

<p><strong>1.</strong> What is 15% of 480?</p>
<details><summary>Show answer</summary><p><strong>72.</strong> 10% of 480 is 48 and 5% is 24; 48 + 24 = 72.</p></details>

<p><strong>2.</strong> What percentage of 250 is 45?</p>
<details><summary>Show answer</summary><p><strong>18%.</strong> 45 / 250 &times; 100 = 18.</p></details>

<p><strong>3.</strong> A salary of &#8377;25,000 is increased by 12%. What is the new salary?</p>
<details><summary>Show answer</summary><p><strong>&#8377;28,000.</strong> 12% of 25,000 is 3,000, and 25,000 + 3,000 = 28,000.</p></details>

<p><strong>4.</strong> The price of sugar rises by 25%. By what percentage must a family reduce its consumption to keep its spending the same?</p>
<details><summary>Show answer</summary><p><strong>20%.</strong> 25 / (100 + 25) &times; 100 = 20.</p></details>

<p><strong>5.</strong> A number is increased by 10% and then by 20%. What is the total percentage increase?</p>
<details><summary>Show answer</summary><p><strong>32%.</strong> 10 + 20 + (10 &times; 20)/100 = 32.</p></details>

<p><strong>6.</strong> When a number is decreased by 20%, the result is 64. What is the number?</p>
<details><summary>Show answer</summary><p><strong>80.</strong> 64 is 80% of the number, so the number is 64 / 0.8 = 80.</p></details>

<p><strong>7.</strong> A's income is 20% more than B's. By what percentage is B's income less than A's?</p>
<details><summary>Show answer</summary><p><strong>16.67% (16 2/3%).</strong> Take B = 100, so A = 120. B is 20 less than A, and 20 / 120 &times; 100 = 16.67.</p></details>

<p><strong>8.</strong> A town has 20,000 people and its population grows by 5% a year. What will it be after 2 years?</p>
<details><summary>Show answer</summary><p><strong>22,050.</strong> 20,000 &times; 1.05 = 21,000 after one year, and 21,000 &times; 1.05 = 22,050 after two.</p></details>

<p><strong>9.</strong> A student needs 35% to pass. She scores 210 marks and fails by 35 marks. What are the maximum marks?</p>
<details><summary>Show answer</summary><p><strong>700.</strong> The pass mark is 210 + 35 = 245, which is 35% of the maximum. 245 / 0.35 = 700.</p></details>

<p><strong>10.</strong> In an election between two candidates, the winner gets 58% of the valid votes and wins by 1,120 votes. How many valid votes were cast?</p>
<details><summary>Show answer</summary><p><strong>7,000.</strong> The loser gets 42%, so the margin is 58% &minus; 42% = 16% of the valid votes. 16% is 1,120, so 100% is 1,120 / 0.16 = 7,000.</p></details>

<p><strong>11.</strong> An item priced at &#8377;500 is first reduced by 10% and then increased by 10%. What is its final price?</p>
<details><summary>Show answer</summary><p><strong>&#8377;495.</strong> The net change is &minus;10 + 10 &minus; 1 = &minus;1%, and 1% of 500 is 5. Check: 500 &times; 0.9 = 450, and 450 &times; 1.1 = 495.</p></details>

<p><strong>12.</strong> In an exam, 70% of students passed in English, 60% passed in Maths and 40% passed in both. What percentage failed in both subjects?</p>
<details><summary>Show answer</summary><p><strong>10%.</strong> Students who passed at least one subject = 70 + 60 &minus; 40 = 90%, so 100 &minus; 90 = 10% failed both.</p></details>

<p><strong>13.</strong> 30% of a number is 72. What is 45% of the same number?</p>
<details><summary>Show answer</summary><p><strong>108.</strong> Without finding the number: 72 &times; 45 / 30 = 108. (The number is 240, and 45% of 240 is 108.)</p></details>

<p><strong>14.</strong> After a 20% fall in the price of rice, a person can buy 2 kg more for &#8377;240. What was the original price per kg?</p>
<details><summary>Show answer</summary><p><strong>&#8377;30 per kg.</strong> The fall saves 20% of 240 = &#8377;48, which buys the extra 2 kg, so the new price is 48 / 2 = &#8377;24 per kg. That is 80% of the original, so the original was 24 / 0.8 = &#8377;30. Check: 240 / 30 = 8 kg before and 240 / 24 = 10 kg after.</p></details>

<p><strong>15.</strong> A shop gives successive discounts of 20% and 10%. What single discount is equal to both?</p>
<details><summary>Show answer</summary><p><strong>28%.</strong> &minus;20 &minus; 10 + (20 &times; 10)/100 = &minus;28. On a &#8377;1,000 item: 1,000 &times; 0.8 &times; 0.9 = 720, a 28% discount.</p></details>

<h2>Common Mistakes</h2>
<ul>
<li>Dividing a change by the new value instead of the old one.</li>
<li>Adding successive percentages (20% + 10% = 30%) instead of using a + b + ab/100.</li>
<li>Subtracting r% of the final value to get back to the original.</li>
<li>Treating "A is 25% more than B" and "B is 25% less than A" as the same statement.</li>
</ul>

<h2>How to Practise</h2>
<p>Learn the fraction table until you can recall any entry in a second; it is the biggest single time-saver. Then practise mixed sets against the clock, because in the exam you will not be told which formula to use. Once percentages are fast, move on to our <a href="/content/guides/profit-loss-discount-government-exams-practice/">profit, loss and discount tutorial</a> and <a href="/content/guides/ratio-proportion-government-exams-practice/">ratio and proportion tutorial</a>, which reuse the same multiplying factors. When you take a mock test, use our <a href="/tools/exam-score-calculator/">exam score calculator</a> to see what your wrong answers cost you under negative marking, and read our guide on <a href="/content/guides/negative-marking-when-to-guess/">when to guess</a>.</p>
""",
    },
    {
        # Source: SSC Notice of Combined Higher Secondary (10+2) Level Examination, 2026 (ssc.gov.in, 07-09-2026)
        # and SSC notice dated 23-11-2026 on the Tier-I exam city and admission certificate
        'title': 'SSC CHSL 2026: Exam Pattern, Syllabus, Posts, Salary and Preparation Guide',
        'slug': 'ssc-chsl-2026-exam-pattern-syllabus',
        'category': 'exam-guide',
        'published_date': datetime.date(2026, 11, 27),
        'excerpt': 'Everything about SSC CHSL 2026 from the official notice: posts and pay levels, eligibility, the Tier-I and Tier-II pattern, typing and skill tests, qualifying marks and syllabus, with links to practice tools and tutorials.',
        'meta_description': 'SSC CHSL 2026 from the official notice: LDC/JSA and DEO posts, pay, age 18-27, Tier-I and Tier-II pattern, typing test, qualifying marks and syllabus.',
        'content': """<p>The Combined Higher Secondary (10+2) Level Examination, or CHSL, is the Staff Selection Commission's main exam for 12th-pass candidates. It fills clerical and data entry posts in central government ministries, departments and offices. This guide brings together the rules from the official notice for CHSL 2026, published by the SSC on 7 September 2026, and links to the tools and tutorials on this site that help with each stage.</p>

<h2>Where CHSL 2026 Stands</h2>
<ul>
<li><strong>Applications:</strong> closed on 7 October 2026 (fee payment until 8 October, corrections from 14 to 16 October).</li>
<li><strong>Tier-I:</strong> computer-based exam from 3 to 31 December 2026, as announced by the SSC on 23 November 2026. Candidates can see their exam city now, and the admission certificate comes out two or three days before each candidate's own exam date. See our <a href="/content/admit-card/149/">CHSL 2026 Tier-I admit card post</a>.</li>
<li><strong>Tier-II:</strong> to be notified later.</li>
<li><strong>Vacancies:</strong> about 2,536 tentative vacancies. The SSC will publish post-wise and category-wise figures in due course.</li>
</ul>
<p>Track the days left with our <a href="/tools/exam-countdown/">exam countdown</a>.</p>

<h2>Posts and Pay</h2>
<table>
<thead><tr><th>Post</th><th>Pay level (7th CPC)</th><th>Pay range</th></tr></thead>
<tbody>
<tr><td>Lower Division Clerk (LDC) / Junior Secretariat Assistant (JSA)</td><td>Level 2</td><td>Rs 19,900 to 63,200</td></tr>
<tr><td>Data Entry Operator (DEO)</td><td>Level 4 and Level 5</td><td>Rs 25,500 to 81,100 / Rs 29,200 to 92,300</td></tr>
<tr><td>Data Entry Operator, Grade 'A'</td><td>Level 4</td><td>Rs 25,500 to 81,100</td></tr>
</tbody>
</table>
<p>The pay range is the basic pay; DA, HRA and transport allowance are added on top. Use our <a href="/tools/7th-pay-commission-salary-calculator/">in-hand salary calculator</a> with Level 2 or Level 4 to see the monthly take-home pay in your city. Posts are allotted on merit and on the order of preferences you give in the online option form, so think about that order carefully: the notice warns that a candidate who is allotted a post but does not meet its standards is rejected, not moved to another post.</p>

<h2>Eligibility</h2>
<h3>Education (as on 7 October 2026)</h3>
<ul>
<li><strong>LDC/JSA and most DEO posts:</strong> 12th standard pass from a recognised board or university.</li>
<li><strong>DEO / DEO Grade 'A' in the Ministry of Consumer Affairs, Food and Public Distribution, the SSC and the Ministry of Culture:</strong> 12th pass in the Science stream with Mathematics as a subject.</li>
<li>Candidates who had appeared in the 12th exam could apply, but must have passed by 7 October 2026.</li>
</ul>
<h3>Age (as on 1 August 2026)</h3>
<p>18 to 27 years: born not before 2 August 1999 and not later than 1 August 2008. The upper limit is relaxed as follows:</p>
<table>
<thead><tr><th>Category</th><th>Relaxation</th></tr></thead>
<tbody>
<tr><td>SC / ST</td><td>5 years</td></tr>
<tr><td>OBC</td><td>3 years</td></tr>
<tr><td>PwBD</td><td>10 years</td></tr>
<tr><td>PwBD (OBC)</td><td>13 years</td></tr>
<tr><td>PwBD (SC/ST)</td><td>15 years</td></tr>
<tr><td>Ex-servicemen</td><td>3 years after deducting military service from actual age on 1 August 2026</td></tr>
<tr><td>Central Government civilian employees with 3 years' regular service</td><td>Up to 40 years (higher for SC/ST)</td></tr>
</tbody>
</table>
<p>The notice lists further categories, such as defence personnel disabled in operations. Check your own case with our <a href="/tools/age-eligibility-calculator/">age eligibility calculator</a>, and read why EWS candidates get no age relaxation in our <a href="/content/guides/age-relaxation-government-jobs-2026/">age relaxation guide</a>.</p>
<h3>Fee</h3>
<p>Rs 100. Women and candidates from the SC, ST, PwBD and ex-servicemen (eligible for reservation) categories were exempt.</p>

<h2>Exam Pattern</h2>
<h3>Tier-I (computer-based)</h3>
<table>
<thead><tr><th>Part</th><th>Questions / marks</th></tr></thead>
<tbody>
<tr><td>English Language (Basic Knowledge)</td><td>25 / 50</td></tr>
<tr><td>General Intelligence</td><td>25 / 50</td></tr>
<tr><td>Quantitative Aptitude (Basic Arithmetic Skill)</td><td>25 / 50</td></tr>
<tr><td>General Awareness</td><td>25 / 50</td></tr>
<tr><td><strong>Total</strong></td><td><strong>100 / 200</strong></td></tr>
</tbody>
</table>
<p>60 minutes in all, with a sectional timer of 15 minutes for each part (80 minutes, with 20 minutes per part, for candidates eligible for a scribe). Each question carries 2 marks and <strong>0.50 marks are deducted for each wrong answer</strong>. Tier-I is used to shortlist candidates for Tier-II.</p>

<h3>Tier-II (computer-based, two sessions on the same day)</h3>
<table>
<thead><tr><th>Section</th><th>Questions</th><th>Marks</th><th>Time</th></tr></thead>
<tbody>
<tr><td>Section I: Mathematical Abilities + Reasoning and General Intelligence</td><td>30 + 30</td><td>180</td><td>1 hour (30 minutes each)</td></tr>
<tr><td>Section II: English Language and Comprehension + General Awareness</td><td>40 + 20</td><td>180</td><td>1 hour (40 + 20 minutes)</td></tr>
<tr><td>Section III: Computer Knowledge Test</td><td>15</td><td>45 (qualifying)</td><td>15 minutes</td></tr>
<tr><td>Section IV: Skill Test / Typing Test</td><td>-</td><td>Qualifying</td><td>15 minutes (DEO) / 10 minutes (LDC/JSA)</td></tr>
</tbody>
</table>
<p>Each question in Sections I to III carries 3 marks, and <strong>1 mark is deducted for each wrong answer</strong>. Sections I, II and III form Session I (2 hours 15 minutes); the skill or typing test is Session II. You must qualify in every section.</p>

<h3>Skill test and typing test</h3>
<ul>
<li><strong>LDC/JSA typing test:</strong> 35 words per minute in English or 30 in Hindi (about 10,500 and 9,000 key depressions per hour), judged on accuracy over a 10-minute passage. The medium chosen in the application form cannot be changed. <strong>Hindi must be typed in the Mangal font</strong>; any other font leads to disqualification.</li>
<li><strong>DEO skill test, most departments:</strong> 8,000 key depressions per hour, entering an English passage of about 2,000 to 2,200 key depressions in 15 minutes.</li>
<li><strong>DEO skill test in Consumer Affairs, the SSC and Culture:</strong> 15,000 key depressions per hour, with a passage of about 3,700 to 4,000 key depressions in 15 minutes.</li>
</ul>
<p>Practise with our <a href="/tools/ssc-typing-test/">English typing test</a> and our <a href="/tools/hindi-typing-test/">Hindi typing test</a>, which uses Unicode Hindi, the same kind of text the Mangal font displays. Our <a href="/content/guides/ssc-typing-skill-test-preparation/">typing and skill test guide</a> has a six-week plan.</p>

<h3>Qualifying marks and normalisation</h3>
<p>The minimum qualifying marks in Tier-I and in Sections I to III of Tier-II are <strong>30% for unreserved, 25% for OBC and EWS, and 20% for all other categories</strong>. Scores from different shifts are normalised using the procedure in the SSC's notice of 2 June 2025, and the normalised scores decide merit and cut-offs. Separate cut-offs may be set for the three groups of posts. After each tier, tentative answer keys are published; objections cost Rs 50 per question and the fee is not refunded. Work out your raw score from the key with our <a href="/tools/exam-score-calculator/">exam score calculator</a>, which has the +2 / &minus;0.5 scheme of Tier-I built in.</p>

<h2>Syllabus in Brief</h2>
<ul>
<li><strong>Quantitative Aptitude / Mathematical Abilities:</strong> number systems; percentages, ratio and proportion, square roots, averages, simple and compound interest, profit and loss, discount, partnership, mixture and alligation, time and distance, time and work; basic algebra; geometry; mensuration; trigonometry; and tables and graphs (Tier-II adds mean, median, mode, standard deviation and simple probability). Start with our <a href="/content/guides/percentages-government-exams-practice/">percentages tutorial</a>, which the other arithmetic topics build on.</li>
<li><strong>General Intelligence / Reasoning:</strong> verbal and non-verbal questions: analogies, classification, series, coding-decoding, Venn diagrams, paper folding and punched holes, embedded figures, space orientation, numerical operations and problem solving.</li>
<li><strong>English:</strong> spot the error, fill in the blanks, synonyms and antonyms, spellings, idioms, one-word substitution, sentence improvement, voice and narration, sentence shuffling, cloze and comprehension passages. Tier-II comprehension includes one simple passage and one based on a current affairs editorial or report.</li>
<li><strong>General Awareness:</strong> current events, everyday science, and India and its neighbours: history, culture, geography, economy, policy and scientific research.</li>
<li><strong>Computer Knowledge (Tier-II):</strong> computer basics and memory, Windows and keyboard shortcuts, MS Word, Excel and PowerPoint, internet and e-mail, e-banking, and the basics of networking and cyber security.</li>
</ul>

<h2>How to Prepare</h2>
<ul>
<li><strong>Tier-I first.</strong> With the exam running through December, focus on timed mock tests. Each section has its own 15-minute timer, so practise finishing 25 questions in 15 minutes per section rather than one 60-minute paper.</li>
<li><strong>Mind the negative marking.</strong> At +2 / &minus;0.5, a blind guess is only slightly positive on average and a guess between two options is clearly worth taking. Our guide to <a href="/content/guides/negative-marking-when-to-guess/">negative marking</a> works through the numbers. In Tier-II the penalty is a third of the marks, so be more careful there.</li>
<li><strong>Start typing practice now,</strong> not after Tier-I. Reaching 35 WPM with good accuracy takes most people several weeks.</li>
<li><strong>Keep documents ready</strong> for document verification: 12th marksheet, category certificate in the central format, and the PwBD or ex-servicemen documents if you claim those. Our <a href="/content/guides/document-verification-government-exams-checklist/">document verification checklist</a> covers the details.</li>
</ul>
<p>The figures here are from the SSC's notice for CHSL 2026. If the SSC issues a corrigendum, the latest notice on ssc.gov.in prevails.</p>
""",
    },
    {
        # Source: UPSC Examination Notice No. 4/2027-CDS-I dated 02.12.2026, including Appendix I (scheme and
        # syllabus) and Appendix IV (pay)
        'title': 'CDS Exam Guide 2027: Eligibility, Exam Pattern, Syllabus, SSB Interview and Salary',
        'slug': 'cds-exam-guide-eligibility-pattern-syllabus-ssb',
        'category': 'exam-guide',
        'published_date': datetime.date(2026, 12, 6),
        'excerpt': 'How the Combined Defence Services exam works, from the official CDS (I) 2027 notice: who can apply to IMA, Naval Academy, Air Force Academy and OTA, the papers, the full maths syllabus, negative marking, the SSB and officer pay.',
        'meta_description': 'CDS exam guide from the CDS I 2027 notice: eligibility for IMA, INA, AFA and OTA, papers and marks, maths syllabus, SSB stages and Lieutenant pay.',
        'content': """<p>The Combined Defence Services (CDS) Examination is UPSC's main route for graduates to become officers in the Army, Navy and Air Force. It is held twice a year. This guide explains how it works, using the official notice for CDS (I) 2027 (Examination Notice No. 4/2027-CDS-I, published on 2 December 2026), for which applications close at 6 pm on 22 December 2026 and the written exam is on 11 April 2027.</p>

<h2>The Five Entries</h2>
<table>
<thead><tr><th>Course</th><th>Starts</th><th>Vacancies (CDS I 2027)</th><th>Commission</th></tr></thead>
<tbody>
<tr><td>Indian Military Academy (IMA), Dehradun</td><td>January 2028</td><td>100</td><td>Permanent</td></tr>
<tr><td>Indian Naval Academy (INA), Ezhimala</td><td>January 2028</td><td>26</td><td>Permanent</td></tr>
<tr><td>Air Force Academy (AFA), Hyderabad</td><td>January 2028</td><td>32</td><td>Permanent</td></tr>
<tr><td>Officers' Training Academy (OTA), Chennai - men</td><td>April 2028</td><td>275</td><td>Short Service</td></tr>
<tr><td>Officers' Training Academy (OTA), Chennai - women</td><td>April 2028</td><td>18</td><td>Short Service</td></tr>
</tbody>
</table>
<p>Some IMA, INA and AFA seats are reserved for holders of the NCC "C" certificate in the matching wing. In the application you rank the courses you want; you are considered only for the courses you choose. If you want the OTA short service course as well as a permanent commission course, put OTA last. If you want the Air Force, AFA must be your first choice.</p>

<h2>Who Can Apply</h2>
<h3>Education</h3>
<ul>
<li><strong>IMA and OTA:</strong> a degree from a recognised university, in any subject.</li>
<li><strong>Naval Academy:</strong> a degree in Engineering, or a B.Sc. with Physics as a core or elective subject, with Physics and Mathematics in Class 12.</li>
<li><strong>Air Force Academy:</strong> a degree with Physics and Mathematics in Class 12, or a B.E.</li>
</ul>
<p>Final-year students can apply. They must bring a certificate from their college to the SSB interview and show proof of passing the degree by the date their course begins.</p>

<h3>Age and marital status for CDS (I) 2027</h3>
<ul>
<li><strong>IMA and Naval Academy:</strong> unmarried men born between 1 January 2004 and 1 January 2009.</li>
<li><strong>Air Force Academy:</strong> born between 1 January 2004 and 1 January 2008 (20 to 24 on 1 January 2028), or up to 26 years for those with a DGCA commercial pilot licence. Candidates below 25 must be unmarried.</li>
<li><strong>OTA (men):</strong> unmarried men born between 1 January 2003 and 1 January 2009.</li>
<li><strong>OTA (women):</strong> unmarried women, or issueless widows and divorcees who have not remarried, born between 1 January 2003 and 1 January 2009.</li>
</ul>
<p>Divorced or widowed men are not eligible, and candidates may not marry during training. Your date of birth is taken only from your Class 10 certificate. Each new CDS notice moves these birth-date windows forward, so always check the notice for your attempt; our <a href="/tools/age-eligibility-calculator/">age eligibility calculator</a> works out your exact age on any date.</p>

<h2>The Written Exam</h2>
<table>
<thead><tr><th>Paper</th><th>Time</th><th>Marks</th><th>Who writes it</th></tr></thead>
<tbody>
<tr><td>English</td><td>2 hours</td><td>100</td><td>Everyone</td></tr>
<tr><td>General Knowledge</td><td>2 hours</td><td>100</td><td>Everyone</td></tr>
<tr><td>Elementary Mathematics</td><td>2 hours</td><td>100</td><td>IMA, INA and AFA only</td></tr>
</tbody>
</table>
<p>So the written exam is out of 300 for IMA, INA and AFA and 200 for OTA. All papers are objective. The General Knowledge and Mathematics papers are printed in Hindi and English; the English paper is in English only. Calculators are not allowed. UPSC can set qualifying marks for any paper.</p>
<p><strong>Negative marking:</strong> every question has four options, and one third (0.33) of the marks for a question is deducted for a wrong answer. Marking more than one answer counts as wrong; leaving a question blank costs nothing. With this penalty a pure guess gains nothing on average, but a guess between two options is worth taking. Our guide to <a href="/content/guides/negative-marking-when-to-guess/">negative marking</a> explains the maths, and the <a href="/tools/exam-score-calculator/">exam score calculator</a> has the one-third scheme built in.</p>

<h2>Syllabus</h2>
<p><strong>Standard:</strong> Mathematics is at matriculation (Class 10) level; the other papers are at the level expected of a graduate.</p>
<ul>
<li><strong>English:</strong> understanding of English and workmanlike use of words.</li>
<li><strong>General Knowledge:</strong> current events and everyday science of the kind an educated person who has not studied science specially should know, plus questions on the History and Geography of India.</li>
<li><strong>Elementary Mathematics:</strong>
<ul>
<li><em>Arithmetic:</em> number system, square roots, decimals, unitary method, time and distance, time and work, percentages, simple and compound interest, profit and loss, ratio and proportion, variation; elementary number theory (divisibility tests for 2, 3, 4, 5, 9 and 11, HCF and LCM, Euclidean algorithm, logarithms to base 10).</li>
<li><em>Algebra:</em> factors, remainder theorem, polynomials, quadratic equations and the relation between roots and coefficients, simultaneous linear equations and inequations in two variables, sets, laws of indices.</li>
<li><em>Trigonometry:</em> sine, cosine and tangent for angles between 0&deg; and 90&deg;, standard values, simple identities, heights and distances.</li>
<li><em>Geometry:</em> lines and angles, parallel lines, triangles (congruency, similarity, medians and altitudes), parallelograms, rectangles and squares, circles with tangents and normals, loci.</li>
<li><em>Mensuration:</em> areas of plane figures, surface area and volume of cuboids, cones, cylinders and spheres.</li>
<li><em>Statistics:</em> tabulation, frequency polygons, histograms, bar and pie charts, measures of central tendency.</li>
</ul></li>
</ul>
<p>Percentages sit under a large part of the arithmetic section; our <a href="/content/guides/percentages-government-exams-practice/">percentages tutorial</a> is a good place to start.</p>

<h2>The SSB Interview</h2>
<p>Candidates who clear the written exam are called to a Services Selection Board for an intelligence and personality test, which carries the same maximum marks as the written exam (300 for IMA, INA and AFA, 200 for OTA). It has two stages:</p>
<ul>
<li><strong>Stage I:</strong> an Officer Intelligence Rating (OIR) test and a Picture Perception and Description Test (PP&amp;DT). Only those who clear Stage I go on.</li>
<li><strong>Stage II (four days):</strong> an interview, Group Testing Officer tasks, psychology tests and a final conference. You are assessed separately by the Interviewing Officer, the Group Testing Officer and the Psychologist.</li>
</ul>
<p>Candidates who are recommended then go through a medical examination by the services, and final merit is drawn from the written and SSB marks together.</p>

<h2>Pay</h2>
<p>During training at IMA, INA, AFA or OTA, officer cadets receive a fixed stipend of Rs 56,100 a month. On commission as a Lieutenant, pay is at Level 10 of the pay matrix (Rs 56,100 to 1,77,500), plus Military Service Pay of Rs 15,500 a month from Lieutenant to Brigadier, and other allowances. Promotion runs through Captain (Level 10B), Major (Level 11) and Lieutenant Colonel (Level 12A) upward.</p>

<h2>Applying</h2>
<p>Apply on upsc.gov.in using UPSC's online application, which has a one-time account, universal registration and common application form, plus the exam-specific part. The fee is Rs 200, waived for women, SC and ST candidates. Choose your courses carefully: preferences cannot be changed later. See our <a href="/content/jobs/?category=defence">current defence vacancies</a> for the CDS (I) 2027 post with dates and vacancies.</p>
""",
    },
    {
        'title': 'Ratio and Proportion for SSC, Railway and Bank Exams: Concepts, Shortcuts and 15 Practice Questions',
        'slug': 'ratio-proportion-government-exams-practice',
        'category': 'preparation',
        'published_date': datetime.date(2026, 12, 6),
        'excerpt': 'Ratio and proportion questions appear in every SSC, railway and bank paper, and they sit underneath partnership, mixtures, ages and time and work. Learn the methods step by step, then try 15 exam-style questions with worked answers.',
        'meta_description': 'Ratio and proportion for SSC, railway and bank exams: dividing amounts, combining ratios, ages, mixtures, partnership and 15 practice questions with solutions.',
        'content': """<p>Ratio and proportion is one of the most frequently tested topics in the quantitative section of SSC, railway, bank and state exams. It also powers many other chapters: partnership, mixtures and alligation, ages, time and work and even geometry questions are often ratio questions in disguise. The good news is that nearly all of them use one idea - think in <em>parts</em>. This tutorial builds that idea step by step and ends with fifteen exam-style questions, each with a worked solution. If percentages are still slow for you, read our <a href="/content/guides/percentages-government-exams-practice/">percentages tutorial</a> first.</p>

<h2>1. What a Ratio Means</h2>
<p>A ratio compares two quantities of the same kind. If a class has 21 boys and 15 girls, the ratio of boys to girls is 21 : 15. Like a fraction, a ratio can be simplified by dividing both terms by their common factor: 21 : 15 = 7 : 5.</p>
<ul>
<li>The order matters: boys to girls is 7 : 5, but girls to boys is 5 : 7.</li>
<li>Both quantities must be in the same unit. To compare 50 paise with &#8377;2, first write &#8377;2 as 200 paise: 50 : 200 = 1 : 4.</li>
<li>Multiplying or dividing both terms by the same number does not change the ratio. 2 : 3 = 4 : 6 = 10 : 15.</li>
</ul>

<h2>2. The "Parts" Method</h2>
<p>A ratio of 7 : 5 means that for every 7 parts of the first, there are 5 parts of the second. Together they make 12 parts. Almost every ratio question is solved by finding the value of <strong>one part</strong>.</p>
<p><strong>Example:</strong> Divide &#8377;1,800 between A and B in the ratio 4 : 5.<br>
Total parts = 4 + 5 = 9. One part = 1,800 / 9 = &#8377;200. A gets 4 &times; 200 = &#8377;800 and B gets 5 &times; 200 = &#8377;1,000.</p>
<p><strong>Example:</strong> The ratio of boys to girls is 7 : 5 and there are 60 girls. How many students are there?<br>
5 parts = 60, so one part = 12. Total = 12 parts = 144 students.</p>
<p>Writing the quantities as 7k and 5k (where k is the value of one part) is the same idea in algebra form, and it is the fastest way to set up harder questions.</p>

<h2>3. Combining Two Ratios</h2>
<p>When A : B and B : C are given separately, make the common term (B) equal in both, then join them.</p>
<p><strong>Example:</strong> A : B = 2 : 3 and B : C = 4 : 5. Find A : B : C.<br>
B is 3 in the first ratio and 4 in the second. The LCM of 3 and 4 is 12. Multiply the first ratio by 4 (8 : 12) and the second by 3 (12 : 15). So A : B : C = 8 : 12 : 15.</p>
<p><strong>Shortcut:</strong> for A : B = a : b and B : C = c : d, the combined ratio is A : B : C = ac : bc : bd. Here that gives 2&times;4 : 3&times;4 : 3&times;5 = 8 : 12 : 15.</p>

<h2>4. Proportion</h2>
<p>Four numbers a, b, c, d are in proportion when a : b = c : d, written a : b :: c : d. The key rule is that the <strong>product of the extremes equals the product of the means</strong>: a &times; d = b &times; c.</p>
<ul>
<li><strong>Fourth proportional</strong> to a, b, c is d = bc / a. For 4, 9 and 12: d = 9 &times; 12 / 4 = 27.</li>
<li><strong>Third proportional</strong> to a and b is c in a : b = b : c, so c = b&sup2; / a. For 8 and 12: 144 / 8 = 18.</li>
<li><strong>Mean proportional</strong> between a and b is &radic;(ab). Between 9 and 16 it is &radic;144 = 12.</li>
</ul>

<h2>5. When Both Quantities Change</h2>
<p>A very common pattern: two numbers are in a ratio, the same amount is added to (or subtracted from) both, and the ratio changes. Write the numbers as multiples of k and form one equation.</p>
<p><strong>Example:</strong> Two numbers are in the ratio 3 : 5. If 9 is added to each, the ratio becomes 3 : 4. Find the numbers.<br>
Let them be 3k and 5k. Then (3k + 9) / (5k + 9) = 3 / 4. Cross-multiplying: 12k + 36 = 15k + 27, so 3k = 9 and k = 3. The numbers are 9 and 15. Check: 18 : 24 = 3 : 4.</p>
<p>Age questions work the same way, because both people get older by the same number of years.</p>

<h2>6. Direct and Inverse Proportion</h2>
<ul>
<li><strong>Direct:</strong> when one quantity doubles, the other doubles. Cost and quantity bought at a fixed rate, or distance and time at a fixed speed. If 5 kg costs &#8377;240, then 8 kg costs 240 &times; 8 / 5 = &#8377;384.</li>
<li><strong>Inverse:</strong> when one quantity doubles, the other halves. Number of workers and days needed for the same job, or speed and time for the same distance. If 12 workers finish a job in 15 days, 20 workers take 12 &times; 15 / 20 = 9 days.</li>
</ul>
<p>Before calculating, always ask: "if this goes up, should the answer go up or down?" That one question prevents most mistakes in this type.</p>

<h2>7. Partnership</h2>
<p>When partners invest money in a business, profit is shared in the ratio of <strong>capital &times; time</strong>. If everyone invests for the same period, the ratio is simply the ratio of the capitals.</p>
<p><strong>Example:</strong> A invests &#8377;30,000 for 12 months and B invests &#8377;40,000 for 6 months. The profit is &#8377;15,000.<br>
A : B = 30,000 &times; 12 : 40,000 &times; 6 = 3,60,000 : 2,40,000 = 3 : 2. A's share = 15,000 &times; 3 / 5 = &#8377;9,000, and B gets &#8377;6,000.</p>

<h2>8. Mixtures and Coins</h2>
<p>In a mixture, work out the actual amount of each part first, then change only the part that is added.</p>
<p><strong>Example:</strong> 40 litres of a mixture has milk and water in the ratio 3 : 1. How much water must be added to make the ratio 3 : 2?<br>
Milk = 30 litres and water = 10 litres. Milk does not change, so 30 / (10 + x) = 3 / 2, giving 60 = 30 + 3x and x = 10 litres.</p>
<p>For coins, remember that the ratio of the <em>number</em> of coins is not the ratio of their <em>values</em>. Multiply each count by the coin's value first (see practice question 9).</p>

<h2>Practice Questions</h2>
<p>Try each one before opening the answer. Most of these should take under a minute once the parts method is familiar.</p>

<p><strong>1.</strong> Divide &#8377;2,700 between P and Q in the ratio 4 : 5.</p>
<details><summary>Show answer</summary><p><strong>P &#8377;1,200, Q &#8377;1,500.</strong> 9 parts = 2,700, so one part = 300. P = 4 &times; 300, Q = 5 &times; 300.</p></details>

<p><strong>2.</strong> A : B = 3 : 4 and B : C = 6 : 5. Find A : B : C.</p>
<details><summary>Show answer</summary><p><strong>9 : 12 : 10.</strong> Make B equal: the LCM of 4 and 6 is 12. A : B = 9 : 12 and B : C = 12 : 10.</p></details>

<p><strong>3.</strong> Find the fourth proportional to 4, 9 and 12.</p>
<details><summary>Show answer</summary><p><strong>27.</strong> 4 : 9 = 12 : d, so d = 9 &times; 12 / 4 = 27.</p></details>

<p><strong>4.</strong> Find the mean proportional between 9 and 16.</p>
<details><summary>Show answer</summary><p><strong>12.</strong> &radic;(9 &times; 16) = &radic;144 = 12.</p></details>

<p><strong>5.</strong> Find the third proportional to 8 and 12.</p>
<details><summary>Show answer</summary><p><strong>18.</strong> 8 : 12 = 12 : c, so c = 12 &times; 12 / 8 = 18.</p></details>

<p><strong>6.</strong> Two numbers are in the ratio 3 : 5. If 9 is added to each, the ratio becomes 3 : 4. Find the numbers.</p>
<details><summary>Show answer</summary><p><strong>9 and 15.</strong> (3k + 9) / (5k + 9) = 3/4 gives 12k + 36 = 15k + 27, so k = 3.</p></details>

<p><strong>7.</strong> The present ages of A and B are in the ratio 5 : 7. After 6 years the ratio will be 7 : 9. Find their present ages.</p>
<details><summary>Show answer</summary><p><strong>15 and 21 years.</strong> (5k + 6) / (7k + 6) = 7/9 gives 45k + 54 = 49k + 42, so 4k = 12 and k = 3. Check: 21 : 27 = 7 : 9.</p></details>

<p><strong>8.</strong> The salaries of A and B are in the ratio 2 : 3. If each gets a raise of &#8377;4,000, the ratio becomes 3 : 4. Find their original salaries.</p>
<details><summary>Show answer</summary><p><strong>&#8377;8,000 and &#8377;12,000.</strong> (2k + 4,000) / (3k + 4,000) = 3/4 gives 8k + 16,000 = 9k + 12,000, so k = 4,000.</p></details>

<p><strong>9.</strong> A bag contains &#8377;1, 50 paise and 25 paise coins in the ratio 5 : 6 : 8 by number. The total value is &#8377;210. How many 25 paise coins are there?</p>
<details><summary>Show answer</summary><p><strong>168.</strong> The ratio of values is 5 &times; 1 : 6 &times; 0.50 : 8 &times; 0.25 = 5 : 3 : 2, which is 10 parts. One part = 210 / 10 = &#8377;21, so the 25 paise coins are worth 2 &times; 21 = &#8377;42, which is 42 / 0.25 = 168 coins.</p></details>

<p><strong>10.</strong> A invests &#8377;30,000 for 12 months and B invests &#8377;40,000 for 6 months. Out of a profit of &#8377;15,000, what is A's share?</p>
<details><summary>Show answer</summary><p><strong>&#8377;9,000.</strong> 30,000 &times; 12 : 40,000 &times; 6 = 3 : 2, so A gets 3/5 of 15,000.</p></details>

<p><strong>11.</strong> 40 litres of a mixture contains milk and water in the ratio 3 : 1. How much water must be added to make the ratio 3 : 2?</p>
<details><summary>Show answer</summary><p><strong>10 litres.</strong> Milk 30, water 10. 30 / (10 + x) = 3/2 gives x = 10.</p></details>

<p><strong>12.</strong> Two numbers are in the ratio 4 : 7 and their LCM is 140. What is their sum?</p>
<details><summary>Show answer</summary><p><strong>55.</strong> Let the numbers be 4k and 7k. Since 4 and 7 have no common factor, the LCM is 28k = 140, so k = 5. The numbers are 20 and 35.</p></details>

<p><strong>13.</strong> If a : b = 2 : 3, find (3a + 2b) : (4a &minus; b).</p>
<details><summary>Show answer</summary><p><strong>12 : 5.</strong> Put a = 2 and b = 3: (6 + 6) : (8 &minus; 3) = 12 : 5.</p></details>

<p><strong>14.</strong> 12 workers can finish a job in 15 days. How many days will 20 workers take?</p>
<details><summary>Show answer</summary><p><strong>9 days.</strong> More workers means fewer days (inverse proportion): 12 &times; 15 / 20 = 9.</p></details>

<p><strong>15.</strong> The ratio of boys to girls in a school is 7 : 5. There are 60 girls. If 8 more girls join, what is the new ratio of boys to girls?</p>
<details><summary>Show answer</summary><p><strong>21 : 17.</strong> One part = 60 / 5 = 12, so there are 84 boys. New girls = 68. 84 : 68 = 21 : 17.</p></details>

<h2>Common Mistakes</h2>
<ul>
<li><strong>Reversing the order.</strong> "The ratio of A to B" means A first. Underline the order in the question before you start.</li>
<li><strong>Adding a number to a ratio instead of to the quantities.</strong> If 9 is added to numbers in the ratio 3 : 5, the new ratio is not 12 : 14. Convert to 3k and 5k first.</li>
<li><strong>Mixing units.</strong> Rupees with paise, or litres with millilitres, must be converted before forming a ratio.</li>
<li><strong>Forgetting time in partnership.</strong> If the investment periods differ, the share depends on capital &times; time, not capital alone.</li>
<li><strong>Treating coin counts as values.</strong> Convert the number of coins to their value before using the total amount.</li>
</ul>

<h2>How to Practise</h2>
<p>Do ten questions a day for a week, mixing the types above, and time yourself. Once the parts method feels automatic, move on to our <a href="/content/guides/profit-loss-discount-government-exams-practice/">profit, loss and discount tutorial</a>, which uses the same thinking. For the exams that test this topic, see the syllabus in our <a href="/content/guides/ssc-chsl-2026-exam-pattern-syllabus/">SSC CHSL guide</a>, and use the <a href="/tools/exam-score-calculator/">exam score calculator</a> to check your mock test marks with negative marking.</p>
""",
    },
    {
        'title': 'Profit, Loss and Discount for SSC, Railway and Bank Exams: Formulas, Shortcuts and 15 Practice Questions',
        'slug': 'profit-loss-discount-government-exams-practice',
        'category': 'preparation',
        'published_date': datetime.date(2026, 12, 6),
        'excerpt': 'Profit and loss questions appear in almost every government exam, from SSC CGL and CHSL to railway and bank papers. Learn cost price, selling price, marked price, successive discounts and dishonest-dealer questions, then try 15 practice questions with worked answers.',
        'meta_description': 'Profit, loss and discount for SSC, railway and bank exams: CP, SP and MP formulas, successive discounts, false weights and 15 practice questions with answers.',
        'content': """<p>Profit, loss and discount is a favourite topic of question setters because it tests whether you can handle percentages quickly and accurately. Every question in this chapter rests on a handful of formulas and one habit: always know which amount a percentage is calculated on. This tutorial explains the formulas, the shortcuts that save time in the exam, and the traps examiners set, followed by fifteen exam-style questions with worked answers. It builds on our <a href="/content/guides/percentages-government-exams-practice/">percentages tutorial</a>, so read that first if successive percentage changes still feel slow.</p>

<h2>1. The Basic Terms</h2>
<ul>
<li><strong>Cost price (CP):</strong> what the seller paid for the article, including any extra costs such as transport or repairs, unless the question says otherwise.</li>
<li><strong>Selling price (SP):</strong> what the buyer pays the seller.</li>
<li><strong>Profit</strong> = SP &minus; CP (when SP is more than CP). <strong>Loss</strong> = CP &minus; SP (when SP is less than CP).</li>
<li><strong>Profit % and loss % are always calculated on the CP</strong>, unless the question clearly says otherwise. Profit % = Profit / CP &times; 100.</li>
</ul>
<p><strong>Example:</strong> An article bought for &#8377;800 is sold for &#8377;920. Profit = &#8377;120, and profit % = 120 / 800 &times; 100 = 15%.</p>

<h2>2. Finding SP or CP Directly</h2>
<p>Treat the CP as 100. A profit of x% makes the SP (100 + x); a loss of x% makes it (100 &minus; x).</p>
<ul>
<li>SP = CP &times; (100 + profit%) / 100, or CP &times; (100 &minus; loss%) / 100.</li>
<li>CP = SP &times; 100 / (100 + profit%), or SP &times; 100 / (100 &minus; loss%).</li>
</ul>
<p><strong>Example:</strong> An article sold at a 10% loss fetches &#8377;1,350. CP = 1,350 &times; 100 / 90 = &#8377;1,500. To make a 10% profit instead, it should be sold for 1,500 &times; 110 / 100 = &#8377;1,650.</p>
<p>In multiplier form, a 10% profit means &times;1.1 and a 10% loss means &times;0.9. Multipliers make chains of changes much quicker.</p>

<h2>3. Marked Price and Discount</h2>
<p>The <strong>marked price (MP)</strong>, or list price, is the price printed on the tag. A <strong>discount is always calculated on the marked price</strong>, not on the cost price.</p>
<ul>
<li>SP = MP &minus; discount = MP &times; (100 &minus; discount%) / 100.</li>
<li><strong>Example:</strong> MP &#8377;2,000 with a 15% discount gives SP = 2,000 &times; 0.85 = &#8377;1,700.</li>
</ul>
<p>Many questions link all three prices. If an article is marked x% above cost and then sold at a d% discount, the final result on cost is (1 + x/100) &times; (1 &minus; d/100). Marked 40% above cost and sold at 25% off: 1.4 &times; 0.75 = 1.05, which is a 5% profit.</p>

<h2>4. Successive Discounts</h2>
<p>Two discounts of a% and b% do <em>not</em> add up to (a + b)%. The second discount is taken on the already reduced price. The single equivalent discount is:</p>
<p><strong>a + b &minus; ab/100</strong></p>
<p><strong>Example:</strong> Discounts of 20% and 10% are the same as one discount of 20 + 10 &minus; 200/100 = 28%, not 30%. Check with multipliers: 0.8 &times; 0.9 = 0.72, which is 28% off.</p>
<p>"Buy 4, get 1 free" is also a discount: you pay for 4 and receive 5, so the discount is 1/5 = 20%.</p>

<h2>5. Same Selling Price, Equal Profit and Loss</h2>
<p>If two articles are sold for the same price, one at x% profit and the other at x% loss, the seller always makes an overall <strong>loss of x&sup2;/100 %</strong>. With x = 10, the overall loss is 1%. The reason is that the article sold at a loss had a higher cost price, so the 10% loss is on a bigger amount.</p>

<h2>6. Dishonest Dealers and False Weights</h2>
<p>A shopkeeper who claims to sell at cost price but gives less weight still makes a profit. Gain % = (true weight &minus; false weight) / false weight &times; 100.</p>
<p><strong>Example:</strong> A seller uses an 800 g weight in place of 1 kg and charges the cost price of 1 kg. Gain = 200 / 800 &times; 100 = 25%. Note that the denominator is the weight actually given (800 g), not 1,000 g.</p>

<h2>7. Articles Bought and Sold in Groups</h2>
<p>When the question compares the price of different numbers of articles, use the idea that profit is "extra articles" earned.</p>
<p><strong>Example:</strong> The SP of 15 articles equals the CP of 20 articles. Selling 15 brings in what 20 cost, so the profit is the cost of 5 articles on a cost of 15: 5 / 15 &times; 100 = 33.33%.</p>
<p>Shortcut: if the CP of x articles = SP of y articles, profit % = (x &minus; y) / y &times; 100 (a negative answer means a loss).</p>

<h2>Practice Questions</h2>
<p>Try each one before opening the answer. Aim to finish each in about a minute.</p>

<p><strong>1.</strong> An article bought for &#8377;800 is sold for &#8377;920. Find the profit percentage.</p>
<details><summary>Show answer</summary><p><strong>15%.</strong> Profit = 120, and 120 / 800 &times; 100 = 15.</p></details>

<p><strong>2.</strong> By selling a watch for &#8377;1,350, a shopkeeper loses 10%. What is the cost price?</p>
<details><summary>Show answer</summary><p><strong>&#8377;1,500.</strong> 1,350 = 0.9 &times; CP, so CP = 1,500.</p></details>

<p><strong>3.</strong> A man buys 12 pens for &#8377;10 and sells 10 pens for &#8377;12. Find his profit percentage.</p>
<details><summary>Show answer</summary><p><strong>44%.</strong> CP per pen = 10/12 = 5/6 rupee; SP per pen = 12/10 = 6/5 rupee. SP / CP = (6/5) &times; (6/5) = 36/25 = 1.44, so the profit is 44%.</p></details>

<p><strong>4.</strong> The marked price of a shirt is &#8377;2,000 and a discount of 15% is given. Find the selling price.</p>
<details><summary>Show answer</summary><p><strong>&#8377;1,700.</strong> 2,000 &times; 0.85 = 1,700.</p></details>

<p><strong>5.</strong> What single discount is equal to successive discounts of 20% and 10%?</p>
<details><summary>Show answer</summary><p><strong>28%.</strong> 20 + 10 &minus; (20 &times; 10)/100 = 28.</p></details>

<p><strong>6.</strong> A shopkeeper marks goods 40% above cost price and allows a discount of 25%. Find his profit or loss percentage.</p>
<details><summary>Show answer</summary><p><strong>5% profit.</strong> 1.40 &times; 0.75 = 1.05.</p></details>

<p><strong>7.</strong> Two articles are each sold for &#8377;990, one at a 10% profit and the other at a 10% loss. Find the overall profit or loss.</p>
<details><summary>Show answer</summary><p><strong>Loss of &#8377;20 (1%).</strong> CPs are 990 / 1.1 = 900 and 990 / 0.9 = 1,100, a total of 2,000. Total SP = 1,980. Shortcut: loss % = 10&sup2;/100 = 1%.</p></details>

<p><strong>8.</strong> A dishonest grocer uses an 800 g weight for 1 kg and sells at the cost price. Find his gain percentage.</p>
<details><summary>Show answer</summary><p><strong>25%.</strong> He gains 200 g on every 800 g he actually gives: 200 / 800 &times; 100 = 25.</p></details>

<p><strong>9.</strong> The selling price of 15 articles equals the cost price of 20 articles. Find the profit percentage.</p>
<details><summary>Show answer</summary><p><strong>33.33%.</strong> (20 &minus; 15) / 15 &times; 100 = 33.33.</p></details>

<p><strong>10.</strong> By selling an item for &#8377;1,140, a trader loses 5%. At what price should he sell it to gain 5%?</p>
<details><summary>Show answer</summary><p><strong>&#8377;1,260.</strong> CP = 1,140 / 0.95 = 1,200, and 1,200 &times; 1.05 = 1,260.</p></details>

<p><strong>11.</strong> A shopkeeper wants a 20% profit after giving a 10% discount. By what percentage above the cost price should he mark the goods?</p>
<details><summary>Show answer</summary><p><strong>33.33%.</strong> MP &times; 0.9 = CP &times; 1.2, so MP = CP &times; 1.2 / 0.9 = 1.3333 &times; CP.</p></details>

<p><strong>12.</strong> A scooter is bought for &#8377;4,500, &#8377;500 is spent on repairs, and it is sold for &#8377;5,400. Find the profit percentage.</p>
<details><summary>Show answer</summary><p><strong>8%.</strong> Total CP = 5,000 and profit = 400; 400 / 5,000 &times; 100 = 8. Repair costs are part of the cost price.</p></details>

<p><strong>13.</strong> A shop offers "buy 4, get 1 free". What is the effective discount?</p>
<details><summary>Show answer</summary><p><strong>20%.</strong> You pay for 4 and get 5, so 1 article in 5 is free.</p></details>

<p><strong>14.</strong> An article sold for &#8377;720 gives a profit of 20%. What would the profit percentage be if it were sold for &#8377;630?</p>
<details><summary>Show answer</summary><p><strong>5%.</strong> CP = 720 / 1.2 = 600. At 630 the profit is 30, which is 5% of 600.</p></details>

<p><strong>15.</strong> A sells a bicycle to B at a 20% profit, and B sells it to C at a 10% loss. If C pays &#8377;1,620, how much did A pay for it?</p>
<details><summary>Show answer</summary><p><strong>&#8377;1,500.</strong> A's CP &times; 1.2 &times; 0.9 = 1,620, so A's CP = 1,620 / 1.08 = 1,500.</p></details>

<h2>Common Mistakes</h2>
<ul>
<li><strong>Taking profit % on the selling price.</strong> Profit and loss percentages are on the cost price; discounts are on the marked price. Mixing the two bases is the most common error.</li>
<li><strong>Adding successive discounts.</strong> 20% and 10% is 28%, not 30%.</li>
<li><strong>Ignoring extra costs.</strong> Transport, repairs and taxes paid by the seller are added to the cost price.</li>
<li><strong>Using the wrong base in false-weight questions.</strong> Divide by the weight actually given, not by 1 kg.</li>
<li><strong>Assuming equal profit and loss cancel out.</strong> Same selling price with x% profit and x% loss always gives an overall loss.</li>
</ul>

<h2>How to Practise</h2>
<p>Learn the multiplier for each common percentage (10% profit = 1.1, 25% loss = 0.75, and so on) so that chains of changes become single multiplications. Do a mixed set of ten questions daily for a week, timing yourself. Then revise <a href="/content/guides/ratio-proportion-government-exams-practice/">ratio and proportion</a>, since many profit questions are solved fastest by comparing ratios. After that, try our <a href="/content/guides/simple-compound-interest-government-exams/">simple and compound interest tutorial</a>. Our <a href="/content/guides/negative-marking-when-to-guess/">negative marking guide</a> explains when it is worth guessing on a question you cannot finish in time.</p>
""",
    },
    {
        'title': 'Simple and Compound Interest for SSC, Railway and Bank Exams: Formulas, Shortcuts and 15 Practice Questions',
        'slug': 'simple-compound-interest-government-exams',
        'category': 'preparation',
        'published_date': datetime.date(2026, 12, 6),
        'excerpt': 'Simple and compound interest questions appear in SSC, railway and especially bank exams. Learn both formulas, the CI minus SI shortcut, half-yearly compounding and doubling questions, then try 15 practice questions with worked answers.',
        'meta_description': 'Simple and compound interest for SSC, railway and bank exams: formulas, CI minus SI shortcut, half-yearly compounding and 15 practice questions with answers.',
        'content': """<p>Interest questions are a regular part of the arithmetic section in SSC, railway and state exams, and bank exams test them even more often. The two formulas are short, but examiners like to hide them inside questions about doubling money, differences between the two kinds of interest, or population growth. This tutorial covers both types of interest, the shortcuts that save time, and fifteen exam-style questions with worked answers. Compound interest is really a chain of percentage increases, so our <a href="/content/guides/percentages-government-exams-practice/">percentages tutorial</a> is useful background.</p>

<h2>1. The Terms</h2>
<ul>
<li><strong>Principal (P):</strong> the money lent or borrowed.</li>
<li><strong>Rate (R):</strong> the interest per cent per year (per annum), unless the question says otherwise.</li>
<li><strong>Time (T):</strong> in years. Convert months to years (8 months = 8/12 = 2/3 year).</li>
<li><strong>Amount (A):</strong> principal plus interest.</li>
</ul>

<h2>2. Simple Interest</h2>
<p>With simple interest, the interest is the same every year because it is always worked out on the original principal.</p>
<p><strong>SI = P &times; R &times; T / 100</strong>, and Amount = P + SI.</p>
<p><strong>Example:</strong> Simple interest on &#8377;5,000 at 8% a year for 3 years = 5,000 &times; 8 &times; 3 / 100 = &#8377;1,200. The amount is &#8377;6,200.</p>
<p>The same formula can be turned round to find any one of P, R or T when the other three are known. For example, R = SI &times; 100 / (P &times; T).</p>

<h2>3. Doubling and Tripling under Simple Interest</h2>
<p>A sum doubles when the interest equals the principal, that is when R &times; T = 100. So a sum that doubles in 8 years earns 100 / 8 = 12.5% a year. A sum becomes three times itself when the interest is twice the principal: R &times; T = 200. In general, to become n times itself, R &times; T = 100 &times; (n &minus; 1).</p>

<h2>4. Compound Interest</h2>
<p>With compound interest, each year's interest is added to the principal and earns interest itself. The amount after T years is:</p>
<p><strong>A = P &times; (1 + R/100)<sup>T</sup></strong>, and CI = A &minus; P.</p>
<p><strong>Example:</strong> &#8377;10,000 at 10% a year compounded annually for 2 years: A = 10,000 &times; 1.1 &times; 1.1 = &#8377;12,100, so CI = &#8377;2,100. Simple interest for the same period would be only &#8377;2,000; the extra &#8377;100 is interest earned on the first year's interest.</p>
<p><strong>Shortcut for two years:</strong> the total rate over two years is 2R + R&sup2;/100. At 10% that is 20 + 1 = 21%, which matches &#8377;2,100 on &#8377;10,000.</p>

<h2>5. The Difference between CI and SI</h2>
<p>These questions appear in almost every paper. For the same principal, rate and time:</p>
<ul>
<li><strong>For 2 years:</strong> CI &minus; SI = P &times; (R/100)&sup2;.</li>
<li><strong>For 3 years:</strong> CI &minus; SI = P &times; (R/100)&sup2; &times; (3 + R/100).</li>
</ul>
<p><strong>Example:</strong> On &#8377;8,000 at 5% for 2 years, the difference is 8,000 &times; 0.05 &times; 0.05 = &#8377;20.</p>

<h2>6. Half-yearly and Quarterly Compounding</h2>
<p>When interest is compounded half-yearly, halve the rate and double the number of periods. Quarterly: divide the rate by 4 and multiply the periods by 4.</p>
<p><strong>Example:</strong> &#8377;16,000 at 10% a year for 1 year, compounded half-yearly, is 2 periods at 5%: A = 16,000 &times; 1.05 &times; 1.05 = &#8377;17,640, so CI = &#8377;1,640.</p>

<h2>7. Doubling under Compound Interest</h2>
<p>Under compound interest, growth multiplies. If a sum doubles in n years, it becomes 4 times in 2n years and 8 times in 3n years, because each n-year period doubles whatever is there at the start.</p>

<h2>8. Growth and Depreciation</h2>
<p>Population growth uses the compound interest formula, with the growth rate in place of R. Depreciation (the falling value of a machine or vehicle) uses the same formula with a minus sign: value after T years = P &times; (1 &minus; R/100)<sup>T</sup>.</p>

<h2>Practice Questions</h2>
<p>Try each one before opening the answer. Use multipliers (1.1 for 10%, 1.05 for 5%) to keep the working short.</p>

<p><strong>1.</strong> Find the simple interest on &#8377;5,000 at 8% a year for 3 years.</p>
<details><summary>Show answer</summary><p><strong>&#8377;1,200.</strong> 5,000 &times; 8 &times; 3 / 100.</p></details>

<p><strong>2.</strong> &#8377;6,000 amounts to &#8377;7,200 in 4 years at simple interest. Find the rate.</p>
<details><summary>Show answer</summary><p><strong>5% a year.</strong> SI = 1,200, so R = 1,200 &times; 100 / (6,000 &times; 4) = 5.</p></details>

<p><strong>3.</strong> A sum doubles itself in 8 years at simple interest. Find the rate.</p>
<details><summary>Show answer</summary><p><strong>12.5%.</strong> R &times; T = 100, so R = 100 / 8.</p></details>

<p><strong>4.</strong> At what rate of simple interest will a sum become three times itself in 10 years?</p>
<details><summary>Show answer</summary><p><strong>20%.</strong> The interest must be 2P, so R &times; 10 = 200.</p></details>

<p><strong>5.</strong> Find the compound interest on &#8377;10,000 at 10% a year for 2 years, compounded annually.</p>
<details><summary>Show answer</summary><p><strong>&#8377;2,100.</strong> 10,000 &times; 1.21 = 12,100, minus 10,000.</p></details>

<p><strong>6.</strong> Find the difference between compound and simple interest on &#8377;8,000 at 5% for 2 years.</p>
<details><summary>Show answer</summary><p><strong>&#8377;20.</strong> 8,000 &times; (5/100)&sup2; = 20.</p></details>

<p><strong>7.</strong> The difference between compound and simple interest on a sum for 2 years at 10% is &#8377;50. Find the sum.</p>
<details><summary>Show answer</summary><p><strong>&#8377;5,000.</strong> P &times; (0.1)&sup2; = 50, so P = 50 / 0.01.</p></details>

<p><strong>8.</strong> Find the compound interest on &#8377;16,000 for 1 year at 10% a year, compounded half-yearly.</p>
<details><summary>Show answer</summary><p><strong>&#8377;1,640.</strong> Two half-years at 5%: 16,000 &times; 1.1025 = 17,640.</p></details>

<p><strong>9.</strong> A sum amounts to &#8377;8,820 in 2 years at 5% compound interest. Find the sum.</p>
<details><summary>Show answer</summary><p><strong>&#8377;8,000.</strong> 8,820 / (1.05 &times; 1.05) = 8,820 / 1.1025 = 8,000.</p></details>

<p><strong>10.</strong> A sum doubles in 5 years at compound interest. In how many years will it become 8 times?</p>
<details><summary>Show answer</summary><p><strong>15 years.</strong> 8 = 2 &times; 2 &times; 2, so three doubling periods of 5 years.</p></details>

<p><strong>11.</strong> A sum amounts to &#8377;6,050 in 2 years and &#8377;6,655 in 3 years at compound interest. Find the rate and the sum.</p>
<details><summary>Show answer</summary><p><strong>10%, &#8377;5,000.</strong> The third year's interest is 605 on 6,050, which is 10%. Then P = 6,050 / 1.21 = 5,000.</p></details>

<p><strong>12.</strong> The simple interest on a sum for 3 years at 12% is &#8377;1,800. Find the compound interest on the same sum at the same rate for 2 years.</p>
<details><summary>Show answer</summary><p><strong>&#8377;1,272.</strong> P = 1,800 &times; 100 / 36 = 5,000. Two-year rate = 24 + 1.44 = 25.44%, and 25.44% of 5,000 = 1,272.</p></details>

<p><strong>13.</strong> Find the difference between compound and simple interest on &#8377;10,000 for 3 years at 10%.</p>
<details><summary>Show answer</summary><p><strong>&#8377;310.</strong> 10,000 &times; 0.01 &times; 3.1 = 310. Check: CI = 3,310 and SI = 3,000.</p></details>

<p><strong>14.</strong> A sum at simple interest amounts to &#8377;9,800 in 5 years and &#8377;12,005 in 8 years. Find the rate.</p>
<details><summary>Show answer</summary><p><strong>12%.</strong> Interest for 3 years = 2,205, so one year's interest = 735. Five years' interest = 3,675, so P = 9,800 &minus; 3,675 = 6,125. R = 735 / 6,125 &times; 100 = 12.</p></details>

<p><strong>15.</strong> The population of a town is 50,000 and grows at 10% a year. What will it be after 2 years?</p>
<details><summary>Show answer</summary><p><strong>60,500.</strong> 50,000 &times; 1.1 &times; 1.1.</p></details>

<h2>Common Mistakes</h2>
<ul>
<li><strong>Using CI formula for SI questions, or the other way round.</strong> Read whether the question says simple or compound before writing anything.</li>
<li><strong>Forgetting to adjust rate and time for half-yearly or quarterly compounding.</strong></li>
<li><strong>Leaving time in months.</strong> Convert to years for the formula.</li>
<li><strong>Answering with the amount when the question asks for the interest</strong> (or the reverse). Check the last line of the question.</li>
<li><strong>Treating compound doubling like simple doubling.</strong> Under CI, 8 times takes three doubling periods, not four.</li>
</ul>

<h2>How to Practise</h2>
<p>Learn the squares and cubes of common multipliers (1.1&sup2; = 1.21, 1.1&sup3; = 1.331, 1.05&sup2; = 1.1025, 1.2&sup2; = 1.44) so that two- and three-year questions take seconds. Then do mixed sets of ten questions a day. Interest questions often appear alongside <a href="/content/guides/profit-loss-discount-government-exams-practice/">profit and loss</a> and <a href="/content/guides/ratio-proportion-government-exams-practice/">ratio</a> in the same section, so revise those together, and try our <a href="/content/guides/time-and-work-government-exams-practice/">time and work tutorial</a> next.</p>
""",
    },
    {
        'title': 'Time and Work for SSC, Railway and Bank Exams: LCM Method, Pipes and Cisterns and 15 Practice Questions',
        'slug': 'time-and-work-government-exams-practice',
        'category': 'preparation',
        'published_date': datetime.date(2026, 12, 6),
        'excerpt': 'Time and work questions, including pipes and cisterns and work-and-wages, appear in every SSC, railway and bank exam. Learn the LCM method that turns them into simple arithmetic, then try 15 practice questions with worked answers.',
        'meta_description': 'Time and work for SSC, railway and bank exams: the LCM method, efficiency, man-days, pipes and cisterns, wages and 15 practice questions with answers.',
        'content': """<p>Time and work is one of the topics students find hardest at first, mainly because fractions like 1/12 + 1/18 slow them down. There is a better way. The <strong>LCM method</strong> turns almost every time and work question into simple whole-number arithmetic. This tutorial explains that method, then applies it to efficiency, man-days, pipes and cisterns and sharing wages, and finishes with fifteen exam-style questions with worked answers. The thinking is closely related to <a href="/content/guides/ratio-proportion-government-exams-practice/">ratio and proportion</a>, especially inverse proportion.</p>

<h2>1. The Basic Idea</h2>
<p>If a person can finish a job in 12 days, they do 1/12 of the job each day. That is their <strong>rate</strong> or <strong>efficiency</strong>. When people work together, their rates add up. Time taken = total work / combined rate.</p>
<p>The classic formula follows from this: if A takes a days and B takes b days, together they take <strong>ab / (a + b)</strong> days. For 12 and 18 days: 12 &times; 18 / 30 = 7.2 days.</p>

<h2>2. The LCM Method</h2>
<p>Instead of using fractions, assume the total work is a number that every given time divides into. The LCM of the times is the easiest choice.</p>
<p><strong>Example:</strong> A can do a job in 12 days and B in 18 days. How long will they take together?</p>
<ul>
<li>LCM of 12 and 18 = 36. Let the job be 36 units.</li>
<li>A does 36 / 12 = 3 units a day; B does 36 / 18 = 2 units a day.</li>
<li>Together: 5 units a day, so 36 / 5 = 7.2 days.</li>
</ul>
<p>The same method handles three people, people leaving part-way, and pipes, without a single fraction until the last step.</p>

<h2>3. Working Out One Person's Time</h2>
<p><strong>Example:</strong> A and B together can do a job in 10 days, and A alone in 15 days. How long would B take alone?<br>
LCM of 10 and 15 = 30 units. A and B together do 3 units a day; A alone does 2. So B does 1 unit a day and needs 30 days.</p>

<h2>4. Efficiency</h2>
<p>"A is twice as efficient as B" means A does twice as much work per day, so A takes half the time. Time and efficiency are in <strong>inverse proportion</strong>.</p>
<p><strong>Example:</strong> A is twice as efficient as B, and together they finish a job in 14 days. Give A 2 units a day and B 1 unit. Together they do 3 units a day for 14 days, so the job is 42 units. A alone takes 42 / 2 = 21 days.</p>

<h2>5. Man-days and Man-hours</h2>
<p>When groups of identical workers are involved, the total work can be measured in man-days (or man-hours). For the same job:</p>
<p><strong>M<sub>1</sub> &times; D<sub>1</sub> &times; H<sub>1</sub> = M<sub>2</sub> &times; D<sub>2</sub> &times; H<sub>2</sub></strong></p>
<p>where M is the number of workers, D the days and H the hours worked per day. If the amount of work also changes, divide each side by its work: M<sub>1</sub>D<sub>1</sub>H<sub>1</sub> / W<sub>1</sub> = M<sub>2</sub>D<sub>2</sub>H<sub>2</sub> / W<sub>2</sub>.</p>
<p><strong>Example:</strong> 12 men working 8 hours a day finish a job in 10 days. 12 &times; 8 &times; 10 = 960 man-hours. 16 men working 6 hours a day need 960 / (16 &times; 6) = 10 days.</p>

<h2>6. Pipes and Cisterns</h2>
<p>Pipes are time and work with a twist: a pipe that fills a tank does positive work, and a pipe or leak that empties it does negative work. Use the LCM method and <strong>subtract</strong> the rate of any emptying pipe.</p>
<p><strong>Example:</strong> Pipe A fills a tank in 6 hours and pipe B empties it in 9 hours. If both are open, take the tank as 18 units: A adds 3 units an hour and B removes 2. The net filling is 1 unit an hour, so the tank fills in 18 hours.</p>

<h2>7. Work and Wages</h2>
<p>When several people are paid together for a job, the money is shared in the ratio of the <strong>work each one did</strong>. If they all worked the same number of days, that is simply the ratio of their efficiencies. The person who takes fewer days does more work per day and gets a bigger share.</p>

<h2>Practice Questions</h2>
<p>Try each one before opening the answer. Use the LCM method wherever you can.</p>

<p><strong>1.</strong> A can do a job in 12 days and B in 18 days. How long will they take together?</p>
<details><summary>Show answer</summary><p><strong>7.2 days.</strong> 36 units; A 3 and B 2 units a day; 36 / 5 = 7.2.</p></details>

<p><strong>2.</strong> A and B together finish a job in 10 days; A alone takes 15 days. How long does B take alone?</p>
<details><summary>Show answer</summary><p><strong>30 days.</strong> 30 units; together 3 a day, A 2 a day, so B does 1 a day.</p></details>

<p><strong>3.</strong> A, B and C can do a job in 20, 30 and 60 days respectively. How long will they take working together?</p>
<details><summary>Show answer</summary><p><strong>10 days.</strong> 60 units; rates 3 + 2 + 1 = 6 a day; 60 / 6 = 10.</p></details>

<p><strong>4.</strong> A is twice as efficient as B, and together they finish a job in 14 days. How long will A take alone?</p>
<details><summary>Show answer</summary><p><strong>21 days.</strong> Rates 2 and 1; job = 3 &times; 14 = 42 units; 42 / 2 = 21.</p></details>

<p><strong>5.</strong> 15 men can complete a job in 20 days. How many men are needed to finish it in 12 days?</p>
<details><summary>Show answer</summary><p><strong>25 men.</strong> 15 &times; 20 = 300 man-days; 300 / 12 = 25.</p></details>

<p><strong>6.</strong> 12 men working 8 hours a day finish a job in 10 days. In how many days will 16 men working 6 hours a day finish it?</p>
<details><summary>Show answer</summary><p><strong>10 days.</strong> 12 &times; 8 &times; 10 = 960 = 16 &times; 6 &times; D, so D = 10.</p></details>

<p><strong>7.</strong> A can do a job in 10 days and B in 15 days. They work together for 4 days, then A leaves. In how many more days will B finish the job?</p>
<details><summary>Show answer</summary><p><strong>5 days.</strong> 30 units; together 5 a day, so 20 units in 4 days. B does the remaining 10 units at 2 a day.</p></details>

<p><strong>8.</strong> A and B can do a job in 12 days, B and C in 15 days, and C and A in 20 days. How long will A, B and C take together?</p>
<details><summary>Show answer</summary><p><strong>10 days.</strong> 60 units; the pair rates are 5, 4 and 3 a day, adding to 12. That counts each person twice, so A + B + C = 6 a day, and 60 / 6 = 10.</p></details>

<p><strong>9.</strong> Pipe A fills a tank in 6 hours and pipe B empties it in 9 hours. If both are opened together, how long will the tank take to fill?</p>
<details><summary>Show answer</summary><p><strong>18 hours.</strong> 18 units; A +3, B &minus;2, net 1 unit an hour.</p></details>

<p><strong>10.</strong> Pipes A and B fill a tank in 12 and 15 hours, and pipe C empties it in 20 hours. If all three are opened, how long will the tank take to fill?</p>
<details><summary>Show answer</summary><p><strong>10 hours.</strong> 60 units; 5 + 4 &minus; 3 = 6 units an hour.</p></details>

<p><strong>11.</strong> A can do a job in 15 days and B in 10 days. Working together, they are paid &#8377;3,000. What is A's share?</p>
<details><summary>Show answer</summary><p><strong>&#8377;1,200.</strong> 30 units; A does 2 and B 3 units a day, so the ratio is 2 : 3 and A gets 2/5 of 3,000.</p></details>

<p><strong>12.</strong> A can do a job in 6 days and B in 8 days. With the help of C, they finish it in 3 days and are paid &#8377;3,200. What is C's share?</p>
<details><summary>Show answer</summary><p><strong>&#8377;400.</strong> 24 units; in 3 days A does 12 and B does 9, so C does 3. Shares are 12 : 9 : 3 = 4 : 3 : 1, and C gets 1/8 of 3,200.</p></details>

<p><strong>13.</strong> 4 men or 6 women can do a job in 20 days. How long will 2 men and 9 women take?</p>
<details><summary>Show answer</summary><p><strong>10 days.</strong> 4 men = 6 women, so 1 man = 1.5 women, and 2 men + 9 women = 12 women. The job is 6 &times; 20 = 120 woman-days, and 120 / 12 = 10.</p></details>

<p><strong>14.</strong> A does 40% of a job in 8 days, and B then finishes the rest in 9 days. How long would they take working together from the start?</p>
<details><summary>Show answer</summary><p><strong>8 4/7 days.</strong> A alone needs 20 days. B does 60% in 9 days, so B alone needs 15 days. Together: 20 &times; 15 / 35 = 60/7 days.</p></details>

<p><strong>15.</strong> A tap fills a tank in 4 hours, but because of a leak it takes 5 hours. How long would the leak take to empty a full tank?</p>
<details><summary>Show answer</summary><p><strong>20 hours.</strong> 20 units; the tap adds 5 an hour, but with the leak the net is 4 an hour, so the leak removes 1 unit an hour.</p></details>

<h2>Common Mistakes</h2>
<ul>
<li><strong>Adding days instead of rates.</strong> If A takes 12 days and B 18, together they do not take 30 days. Rates add; days do not.</li>
<li><strong>Forgetting the minus sign for leaks and outlet pipes.</strong></li>
<li><strong>Mixing up efficiency and time.</strong> More efficient means fewer days. "Twice as efficient" halves the time.</li>
<li><strong>Splitting wages by days instead of work done.</strong> Shares follow the work each person did.</li>
<li><strong>Double-counting in pair questions.</strong> When pairs are given (A+B, B+C, C+A), adding them counts everyone twice, so halve the total.</li>
</ul>

<h2>How to Practise</h2>
<p>Use the LCM method on every question for a week until it becomes automatic; it is usually faster than the formula and much less error-prone. Mix in pipes and wages questions so that you recognise them quickly in the exam. Our <a href="/content/guides/simple-compound-interest-government-exams/">simple and compound interest tutorial</a> and <a href="/content/guides/percentages-government-exams-practice/">percentages tutorial</a> cover the other arithmetic topics that appear in the same section, and the <a href="/tools/exam-score-calculator/">exam score calculator</a> shows what wrong answers cost you under negative marking in a mock test.</p>
""",
    },
    {
        'title': 'Coding-Decoding Reasoning for Police, SSC and Railway Exams: Methods and 15 Practice Questions',
        'slug': 'coding-decoding-reasoning-practice',
        'category': 'preparation',
        'published_date': datetime.date(2026, 12, 8),
        'excerpt': 'Coding-decoding questions appear in the reasoning section of almost every police, SSC, railway and bank exam. Learn the letter positions, the common coding patterns and how to crack sentence codes, then try 15 practice questions with worked answers.',
        'meta_description': 'Coding-decoding for police, SSC and railway exams: letter positions, shifting, opposite letters, number and sentence codes, with 15 solved practice questions.',
        'content': """<p>Coding-decoding is one of the most common question types in the reasoning section of police constable and sub inspector exams, SSC, railway and bank exams. A word is changed into a code by a hidden rule, and you have to find the rule and apply it to another word. Once you know the handful of patterns examiners use, most of these questions take under a minute. This tutorial covers the patterns one by one and ends with fifteen practice questions with worked answers.</p>

<h2>1. Learn the Letter Positions</h2>
<p>Almost every letter code depends on the position of letters in the alphabet. Knowing them without counting on your fingers is the single biggest time-saver.</p>
<table>
<tbody>
<tr><th>A</th><th>B</th><th>C</th><th>D</th><th>E</th><th>F</th><th>G</th></tr>
<tr><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td><td>6</td><td>7</td></tr>
<tr><th>H</th><th>I</th><th>J</th><th>K</th><th>L</th><th>M</th></tr>
<tr><td>8</td><td>9</td><td>10</td><td>11</td><td>12</td><td>13</td></tr>
<tr><th>N</th><th>O</th><th>P</th><th>Q</th><th>R</th><th>S</th><th>T</th></tr>
<tr><td>14</td><td>15</td><td>16</td><td>17</td><td>18</td><td>19</td><td>20</td></tr>
<tr><th>U</th><th>V</th><th>W</th><th>X</th><th>Y</th><th>Z</th></tr>
<tr><td>21</td><td>22</td><td>23</td><td>24</td><td>25</td><td>26</td></tr>
</tbody>
</table>
<p><strong>Memory trick:</strong> the word <strong>EJOTY</strong> gives the multiples of 5: E = 5, J = 10, O = 15, T = 20, Y = 25. From these anchors you can reach any letter in one or two steps (for example, R is two before T, so R = 18).</p>
<p><strong>Opposite letters:</strong> a letter and its "opposite" (counting from the other end) always add up to 27. A&ndash;Z (1 + 26), B&ndash;Y, C&ndash;X, and so on. So the opposite of G (7) is 27 &minus; 7 = 20, which is T.</p>

<h2>2. Letter Shifting</h2>
<p>The most common pattern: each letter moves forward or backward by a fixed number of places.</p>
<p><strong>Example:</strong> If CAT is coded DBU, each letter moves one place forward (C&rarr;D, A&rarr;B, T&rarr;U). So DOG becomes EPH.</p>
<p>The shift can also change from letter to letter: +1, +2, +3, +4 (LOVE &rarr; MQYI), or alternate between +1 and &minus;1 (BRAIN &rarr; CQBHO). Write the positions of the word and its code one under the other and look at the differences.</p>
<p><strong>Wrapping round:</strong> after Z the alphabet starts again at A. So A moved one place back is Z, and Y moved three places forward is B.</p>

<h2>3. Opposite-Letter Codes</h2>
<p>Each letter is replaced by its opposite. If GOLD is coded TLOW, check: G (7) and T (20) add to 27, O (15) and L (12) add to 27, and so on. Spotting this is quick once you know that pairs add to 27.</p>

<h2>4. Reversing and Rearranging</h2>
<p>Sometimes the letters are not changed at all, only their order: PENCIL becomes LICNEP (written backwards). Other codes reverse the word <em>and</em> shift each letter. When the code has the same letters as the word, look for a change of order first.</p>

<h2>5. Number Codes</h2>
<ul>
<li><strong>Position codes:</strong> each letter is written as its position. MANGO = 13-1-14-7-15.</li>
<li><strong>Sum codes:</strong> the code is the total of the positions. CAT = 3 + 1 + 20 = 24.</li>
<li><strong>Letter-to-digit codes:</strong> each letter is given a digit, and you must match the letters across several coded words (see practice question 10).</li>
</ul>

<h2>6. Substitution</h2>
<p>Here words stand for other words: "if water is called air, and air is called sky...". Read the real-world question, find the real answer, then give its <em>new name</em>. Birds fly in the sky; if sky is called sea, the answer is "sea".</p>

<h2>7. Sentence Codes</h2>
<p>Several sentences are given in a code language, and you must find the code for one word. Compare two sentences at a time: the word they share has the code they share.</p>
<p><strong>Example:</strong> "pit na sa" means "you are good", and "na la ra" means "you can go". The only common word is "you", and the only common code is "na", so "you" = "na".</p>

<h2>Practice Questions</h2>
<p>Try each one before opening the answer. Write the letter positions down if it helps; speed comes with practice.</p>

<p><strong>1.</strong> If CAT is coded DBU, how is DOG coded?</p>
<details><summary>Show answer</summary><p><strong>EPH.</strong> Each letter moves one place forward.</p></details>

<p><strong>2.</strong> If MONKEY is coded XDJMNL, how is TIGER coded?</p>
<details><summary>Show answer</summary><p><strong>QDFHS.</strong> The word is reversed (YEKNOM) and each letter moves one place back (XDJMNL). TIGER reversed is REGIT, and one place back gives QDFHS.</p></details>

<p><strong>3.</strong> If GOLD is coded TLOW, how is SILVER coded?</p>
<details><summary>Show answer</summary><p><strong>HROEVI.</strong> Each letter is replaced by its opposite (the pair adds to 27): S&rarr;H, I&rarr;R, L&rarr;O, V&rarr;E, E&rarr;V, R&rarr;I.</p></details>

<p><strong>4.</strong> If CAT = 24, what is DOG?</p>
<details><summary>Show answer</summary><p><strong>26.</strong> The code is the sum of positions: D (4) + O (15) + G (7) = 26.</p></details>

<p><strong>5.</strong> If FACE is coded 6135, how is DEAF coded?</p>
<details><summary>Show answer</summary><p><strong>4516.</strong> Each letter is its position: D = 4, E = 5, A = 1, F = 6.</p></details>

<p><strong>6.</strong> If PENCIL is written as LICNEP, how is ERASER written?</p>
<details><summary>Show answer</summary><p><strong>RESARE.</strong> The word is written backwards.</p></details>

<p><strong>7.</strong> If water is called air, air is called sky, sky is called sea and sea is called road, where do birds fly?</p>
<details><summary>Show answer</summary><p><strong>Sea.</strong> Birds fly in the sky, and sky is called sea.</p></details>

<p><strong>8.</strong> In a code language, "pit na sa" means "you are good", "sa ka pit" means "they are good" and "na la ra" means "you can go". What is the code for "they"?</p>
<details><summary>Show answer</summary><p><strong>ka.</strong> The first two sentences share "are good" and the codes "pit sa", so the remaining word "they" is "ka".</p></details>

<p><strong>9.</strong> If BRAIN is coded CQBHO, how is TRAIN coded?</p>
<details><summary>Show answer</summary><p><strong>UQBHO.</strong> The pattern is +1, &minus;1, +1, &minus;1, +1: T&rarr;U, R&rarr;Q, A&rarr;B, I&rarr;H, N&rarr;O.</p></details>

<p><strong>10.</strong> If ROSE is coded 6821, CHAIR is coded 73456 and PREACH is coded 961473, how is SEARCH coded?</p>
<details><summary>Show answer</summary><p><strong>214673.</strong> From the words given: S = 2, E = 1, A = 4, R = 6, C = 7, H = 3.</p></details>

<p><strong>11.</strong> If LOVE is coded MQYI, how is HATE coded?</p>
<details><summary>Show answer</summary><p><strong>ICWI.</strong> The shifts are +1, +2, +3, +4: H&rarr;I, A&rarr;C, T&rarr;W, E&rarr;I.</p></details>

<p><strong>12.</strong> If MANGO is coded 13-1-14-7-15, how is APPLE coded?</p>
<details><summary>Show answer</summary><p><strong>1-16-16-12-5.</strong> Each letter is written as its position.</p></details>

<p><strong>13.</strong> If TRUTH is written SQTSG, how is FALSE written?</p>
<details><summary>Show answer</summary><p><strong>EZKRD.</strong> Each letter moves one place back. A moved one place back wraps round to Z.</p></details>

<p><strong>14.</strong> If FISH is coded EHRG, which word is coded BZS?</p>
<details><summary>Show answer</summary><p><strong>CAT.</strong> The code moves each letter one place back, so to decode, move each letter one place forward: B&rarr;C, Z&rarr;A, S&rarr;T.</p></details>

<p><strong>15.</strong> If ACE = 9 and BDF = 12, what is CEG?</p>
<details><summary>Show answer</summary><p><strong>15.</strong> The code is the sum of positions: 3 + 5 + 7.</p></details>

<h2>Common Mistakes</h2>
<ul>
<li><strong>Counting positions on your fingers.</strong> It is slow and error-prone. Learn EJOTY and the pairs that add to 27.</li>
<li><strong>Forgetting to wrap round</strong> from Z to A (or A to Z) when shifting.</li>
<li><strong>Checking only the first letter.</strong> A rule that fits the first letter may not fit the rest; check at least three letters before answering.</li>
<li><strong>Decoding in the wrong direction.</strong> If the code moves letters back, decoding moves them forward.</li>
<li><strong>In substitution questions, giving the real answer</strong> instead of its new name.</li>
</ul>

<h2>How to Practise</h2>
<p>Spend the first two days learning the letter positions until you can name any letter's number instantly, then do ten mixed questions a day. Next, try our <a href="/content/guides/blood-relations-reasoning-practice/">blood relations tutorial</a>, another reasoning topic that appears in almost every police and SSC paper. For the full list of what to study for your exam, see the <a href="/content/preparation/police/">police exam preparation page</a> or the <a href="/content/preparation/ssc/">SSC preparation page</a>.</p>
""",
    },
    {
        'title': 'Blood Relations Reasoning for Police, SSC and Railway Exams: Family Tree Method and 15 Practice Questions',
        'slug': 'blood-relations-reasoning-practice',
        'category': 'preparation',
        'published_date': datetime.date(2026, 12, 10),
        'excerpt': 'Blood relation questions appear in the reasoning section of police, SSC, railway and bank exams. Learn the family tree method, the common relation terms and coded relations, then try 15 practice questions with worked answers.',
        'meta_description': 'Blood relations for police, SSC and railway exams: family tree method, relation terms, pointing and coded questions, and 15 practice questions with answers.',
        'content': """<p>Blood relation questions describe a family in a sentence or two and ask how two people are related. They look confusing when read quickly, but they become simple once you draw them. This tutorial teaches the family tree method, the relation terms you need, the three common question types (direct statements, "pointing to a photograph" and coded relations), and ends with fifteen practice questions with worked answers. These questions appear in police constable and SI exams, SSC, railway and bank reasoning papers.</p>

<h2>1. Draw, Don't Imagine</h2>
<p>Trying to hold a family in your head is where mistakes come from. Draw a quick family tree using a simple set of symbols:</p>
<ul>
<li><strong>+</strong> for a male and <strong>&minus;</strong> for a female (or a square and a circle).</li>
<li>A <strong>horizontal double line (=)</strong> joins a married couple.</li>
<li>A <strong>horizontal single line</strong> joins brothers and sisters.</li>
<li>A <strong>vertical line</strong> goes down from parents to their children, so each generation sits on its own level.</li>
</ul>
<p>Put the older generation at the top. When the gender of a person is not given, leave it blank; do not guess.</p>

<h2>2. The Relation Terms</h2>
<table>
<thead><tr><th>Relation</th><th>Meaning</th></tr></thead>
<tbody>
<tr><td>Grandfather / grandmother</td><td>Father or mother of your father or mother</td></tr>
<tr><td>Uncle</td><td>Brother of your father or mother, or the husband of your aunt</td></tr>
<tr><td>Aunt</td><td>Sister of your father or mother, or the wife of your uncle</td></tr>
<tr><td>Cousin</td><td>Child of your uncle or aunt</td></tr>
<tr><td>Nephew / niece</td><td>Son / daughter of your brother or sister</td></tr>
<tr><td>Father-in-law / mother-in-law</td><td>Father / mother of your husband or wife</td></tr>
<tr><td>Brother-in-law</td><td>Brother of your husband or wife, or the husband of your sister</td></tr>
<tr><td>Sister-in-law</td><td>Sister of your husband or wife, or the wife of your brother</td></tr>
</tbody>
</table>
<p>Two shortcuts are worth remembering. "My father's only son" or "my mother's only son" is the speaker himself if the speaker is male. "My mother's only daughter" is the speaker herself if the speaker is female.</p>

<h2>3. Work from the Far End</h2>
<p>Long statements such as "the son of the daughter of the father of my uncle" are solved from the <strong>end nearest the speaker</strong> backwards: first "my uncle", then "his father", then "his daughter", then "her son". Replace each part with a simpler relation as you go.</p>
<p><strong>Example:</strong> Pointing to a man, Riya says, "He is the son of my grandfather's only son." Riya's grandfather's only son is Riya's father. His son is Riya's <strong>brother</strong>.</p>

<h2>4. When the Answer Cannot Be Fixed</h2>
<p>If A is the father of B and B is the sister of C, then C is A's child, but nothing tells us whether C is a son or a daughter. Exam options often include "cannot be determined"; choose it only when the gender (or the side of the family) is genuinely missing, not just because the question is long.</p>

<h2>5. Coded Relations</h2>
<p>Some questions give symbols for relations, for example:</p>
<ul>
<li>A + B means A is the father of B</li>
<li>A &minus; B means A is the wife of B</li>
<li>A &times; B means A is the brother of B</li>
<li>A &divide; B means A is the daughter of B</li>
</ul>
<p>Read an expression such as P &minus; Q + R one symbol at a time: P is the wife of Q, and Q is the father of R, so P is the <strong>mother</strong> of R. Draw each step on your tree as you read it.</p>

<h2>Practice Questions</h2>
<p>Draw a small family tree for each one before opening the answer.</p>

<p><strong>1.</strong> A is B's brother. C is A's father. D is C's mother. How is D related to B?</p>
<details><summary>Show answer</summary><p><strong>Grandmother.</strong> C is the father of both A and B, and D is C's mother.</p></details>

<p><strong>2.</strong> Pointing to a man, Riya says, "He is the son of my grandfather's only son." How is the man related to Riya?</p>
<details><summary>Show answer</summary><p><strong>Brother.</strong> Her grandfather's only son is her father, and her father's son is her brother.</p></details>

<p><strong>3.</strong> Pointing to a woman, Amit says, "She is the daughter of my mother's only brother." How is the woman related to Amit?</p>
<details><summary>Show answer</summary><p><strong>Cousin.</strong> His mother's brother is his maternal uncle, and the uncle's daughter is his cousin.</p></details>

<p><strong>4.</strong> Pointing to a photograph, Ravi says, "Her mother is the only daughter of my mother." How is the girl in the photograph related to Ravi?</p>
<details><summary>Show answer</summary><p><strong>Niece.</strong> Ravi is male, so his mother's only daughter is his sister. The girl is his sister's daughter.</p></details>

<p><strong>5.</strong> A is the father of B. B is the sister of C. D is the mother of A. How is C related to D?</p>
<details><summary>Show answer</summary><p><strong>Grandchild (gender cannot be determined).</strong> C is A's child and D is A's mother, but nothing tells us whether C is male or female.</p></details>

<p><strong>6.</strong> P is the husband of Q. R is the mother of S. R is Q's sister. How is P related to S?</p>
<details><summary>Show answer</summary><p><strong>Uncle.</strong> Q is S's aunt (mother's sister), and P is Q's husband.</p></details>

<p><strong>7.</strong> X's mother is the sister of Y's father. How is X related to Y?</p>
<details><summary>Show answer</summary><p><strong>Cousin.</strong> X's mother and Y's father are brother and sister, so their children are cousins.</p></details>

<p><strong>8.</strong> Using the codes in section 5, what does P &minus; Q + R mean?</p>
<details><summary>Show answer</summary><p><strong>P is the mother of R.</strong> P is the wife of Q, and Q is the father of R.</p></details>

<p><strong>9.</strong> Using the same codes, if M &divide; N &times; O, how is M related to O?</p>
<details><summary>Show answer</summary><p><strong>Niece.</strong> M is the daughter of N, and N is the brother of O, so O is M's aunt or uncle and M is O's niece.</p></details>

<p><strong>10.</strong> Using the same codes, what does J &times; K &divide; L mean?</p>
<details><summary>Show answer</summary><p><strong>J is the son of L.</strong> J is the brother of K, and K is the daughter of L, so J is L's child and is male.</p></details>

<p><strong>11.</strong> Introducing a man, a woman says, "His wife is the only daughter of my father." How is the man related to the woman?</p>
<details><summary>Show answer</summary><p><strong>Husband.</strong> The woman is her father's daughter, so his only daughter is the woman herself; the man's wife is the speaker.</p></details>

<p><strong>12.</strong> How is Deepa related to her father's brother's only sister?</p>
<details><summary>Show answer</summary><p><strong>Niece.</strong> Her father's brother's only sister is her father's sister, that is Deepa's aunt (bua). Deepa is her niece.</p></details>

<p><strong>13.</strong> Q's brother is R. R's father is S. T is S's wife. U is T's mother. How is U related to Q?</p>
<details><summary>Show answer</summary><p><strong>Grandmother (mother's mother).</strong> S and T are the parents of R and Q, and U is T's mother.</p></details>

<p><strong>14.</strong> A is the son of B. B is the only son of C. D is C's wife. How is A related to D?</p>
<details><summary>Show answer</summary><p><strong>Grandson.</strong> B is the son of C and D, and A is B's son.</p></details>

<p><strong>15.</strong> Pointing to a girl, Meena says, "She is the daughter of the only child of my father." How is the girl related to Meena?</p>
<details><summary>Show answer</summary><p><strong>Daughter.</strong> Meena is her father's child, so the only child of her father is Meena herself.</p></details>

<h2>Common Mistakes</h2>
<ul>
<li><strong>Assuming a gender from a name.</strong> Names in these questions are often deliberately neutral. Use only what the sentence states.</li>
<li><strong>Reading long chains from the wrong end.</strong> Start from the speaker ("my ...") and work outward.</li>
<li><strong>Forgetting "only" clues.</strong> "Only son" and "only daughter" usually point back to the speaker or to one specific person.</li>
<li><strong>Not drawing.</strong> Even a ten-second sketch removes most errors.</li>
<li><strong>Choosing "cannot be determined" too quickly.</strong> Check whether another statement fixes the gender before picking it.</li>
</ul>

<h2>How to Practise</h2>
<p>Do ten questions a day and draw every one, even the easy ones, until drawing becomes automatic. Then mix blood relations with <a href="/content/guides/coding-decoding-reasoning-practice/">coding-decoding</a>, since both often appear in the same section. The <a href="/content/preparation/police/">police exam preparation page</a> lists the other subjects and guides for constable and SI exams.</p>
""",
    },
    {
        # Sources: Gujarat Police Recruitment Board Advt GPRB/202627/1 and GPRB/202627/4 (2026); UP Sub-Inspector
        # and Inspector (Civil Police) Service Rules 2015, consolidated to the fourth amendment of 2018
        # (uppbpb.gov.in); UP Police Constable and Head Constable Service (First Amendment) Rules 2017; UP PAC Subordinate Officers Service Rules 2015 and First Amendment 2016; CSBC Bihar Advt 01/2025 (constable); Rajasthan Police Constable Recruitment 2025, Advt 1360 dated 09.04.2025 (revised 1535, 26.04.2025); UKSSSC Advt 84/UKSSSC/2026
        'title': 'Police Physical Test: Running, Height and Chest Standards from Official Rules (UP, Bihar, Rajasthan, Gujarat, Uttarakhand)',
        'slug': 'police-physical-test-running-height-chest',
        'category': 'preparation',
        'published_date': datetime.date(2026, 12, 7),
        'excerpt': 'Police physical test standards from official notices and rules: running distance and time, height, chest and weight for UP constable and SI, Bihar, Rajasthan, Gujarat and Uttarakhand, with pacing targets and training advice.',
        'meta_description': 'Police physical test standards from official rules: running time, height and chest for UP constable and SI, Bihar, Rajasthan, Gujarat and Uttarakhand.',
        'content': """<p>For most police recruitments, the physical test decides who even gets to the written exam, or who stays in the race after it. Yet the standards are often passed around as rumours: "5 km in 25 minutes", "168 cm height". This guide takes the numbers only from <strong>official recruitment notices and service rules</strong>, shows them side by side, and explains how to train for them. We will add more states as their official notices are published.</p>
<p><strong>Always check the notice for your recruitment.</strong> Standards are set by each state's rules and can change between recruitments. The source for every figure is named below.</p>

<h2>1. How Police Physical Tests Work</h2>
<p>Police selection usually has two physical parts, plus a medical examination later:</p>
<ul>
<li><strong>Physical Standard Test (PST):</strong> your height and, for men, chest (unexpanded and expanded) are measured. Some rules also set a minimum weight for women. You either meet the standard or you do not.</li>
<li><strong>Physical Efficiency Test (PET):</strong> a timed run, and in some states other events such as long jump or chin-ups. In many recruitments the PET is only <em>qualifying</em>; in others each event is <em>scored</em> and you need a minimum in every event.</li>
<li><strong>Medical examination:</strong> after selection, a medical board checks eyesight, hearing and physical defects such as knock knees or flat feet.</li>
</ul>
<p>The order differs. Gujarat holds the physical test first and calls only those who pass to the written test; UP Police SI rules put the written exam first and the physical tests after it.</p>

<h2>2. Gujarat Police: Lokrakshak Constable and PSI (2026)</h2>
<p><em>Source: Gujarat Police Recruitment Board, Advertisement GPRB/202627/1 (Lokrakshak cadre) and GPRB/202627/4 (PSI cadre).</em> The same physical test applies to both cadres.</p>
<table>
<thead><tr><th>Standard</th><th>Men</th><th>Women</th></tr></thead>
<tbody>
<tr><td>Height</td><td>165 cm (162 cm for Scheduled Tribe candidates originally from Gujarat)</td><td>155 cm (150 cm for Scheduled Tribe candidates originally from Gujarat)</td></tr>
<tr><td>Chest</td><td>79 cm unexpanded, 84 cm expanded; expansion of at least 5 cm</td><td>Not measured</td></tr>
<tr><td>Run (qualifying)</td><td>5,000 metres in 25 minutes</td><td>1,600 metres in 9 minutes 30 seconds</td></tr>
</tbody>
</table>
<p>Ex-servicemen run 2,400 metres in 12 minutes 30 seconds. The run comes first; those who pass have their height and chest measured, and only candidates who clear both go on to the written test. The notice also lists defects that make a candidate unfit, including knock knee, pigeon chest, squint eye, flat feet, varicose veins, hammer toes, decayed teeth and colour blindness (colour blindness does not apply to jail sepoy posts).</p>
<p>See our posts on the <a href="/content/jobs/?category=police">Gujarat Police Lokrakshak and PSI recruitments</a> for vacancies, dates and the written exam pattern.</p>

<h2>3. UP Police Constable (Civil Police)</h2>
<p><em>Source: Uttar Pradesh Police Constable and Head Constable Service (First Amendment) Rules, 2017, which replaced the selection rule of the 2015 rules (published in the UP Gazette on 17 August 2017, with an official English translation). Later amendments (2018, 2022 and 2025) also exist, so confirm the figures against the advertisement for your recruitment.</em></p>
<table>
<thead><tr><th>Standard</th><th>Men</th><th>Women</th></tr></thead>
<tbody>
<tr><td>Height</td><td>168 cm (General, OBC and SC); 160 cm (ST)</td><td>152 cm (General, OBC and SC); 147 cm (ST)</td></tr>
<tr><td>Chest</td><td>79 cm unexpanded, 84 cm expanded (General, OBC, SC); 77 / 82 cm (ST); expansion of at least 5 cm</td><td>Not measured</td></tr>
<tr><td>Weight</td><td>Not specified</td><td>At least 40 kg</td></tr>
<tr><td>Run (qualifying)</td><td>4.8 km in 25 minutes</td><td>2.4 km in 14 minutes</td></tr>
</tbody>
</table>
<p>The order under these rules is: a <strong>300-mark written exam</strong> first (general knowledge, general Hindi, numerical and mental ability, mental aptitude, IQ and reasoning, with negative marking for wrong answers); then document scrutiny and the physical standard test for those called on merit; then the qualifying run. The final merit list is drawn from the written exam marks of those who pass the run. A candidate unhappy with the physical measurement can object on the same day, and is measured again in the presence of an Additional Superintendent of Police; there is no further appeal after that.</p>
<p>Note that the constable run is <strong>faster</strong> than the SI run: men have 25 minutes for 4.8 km (SI: 28 minutes) and women 14 minutes for 2.4 km (SI: 16 minutes).</p>

<h2>4. UP Police Sub-Inspector (Civil Police)</h2>
<p><em>Source: Uttar Pradesh Sub-Inspector and Inspector (Civil Police) Service Rules, 2015, consolidated up to the fourth amendment of May 2018, published by the UP Police Recruitment and Promotion Board. A later amendment (2020) also exists, so confirm the figures against the advertisement for your recruitment.</em></p>
<table>
<thead><tr><th>Standard</th><th>Men</th><th>Women</th></tr></thead>
<tbody>
<tr><td>Height</td><td>168 cm (General, OBC and SC); 160 cm (ST)</td><td>152 cm (General, OBC and SC); 147 cm (ST)</td></tr>
<tr><td>Chest</td><td>79 cm unexpanded, 84 cm expanded (General, OBC, SC); 77 / 82 cm (ST); expansion of at least 5 cm</td><td>Not measured</td></tr>
<tr><td>Weight</td><td>Not specified</td><td>At least 40 kg</td></tr>
<tr><td>Run (qualifying)</td><td>4.8 km in 28 minutes</td><td>2.4 km in 16 minutes</td></tr>
</tbody>
</table>
<p>Under these rules the age limit is 21 to 28 years on 1 July of the recruitment year, with relaxation for reserved categories as the government specifies. The written exam comes first: four objective papers of 100 marks each (general Hindi; basic law, Constitution and general knowledge; numerical and mental ability; and mental aptitude, intelligence and reasoning), and you must score at least 50% in each. Candidates who pass the written test then have their documents checked and the physical standards measured, and finally take the run. A candidate unhappy with a height or chest measurement can appeal on the same day, and is measured again by a separate committee.</p>
<p><strong>UP PAC (Provincial Armed Constabulary):</strong> under the UP PAC Subordinate Officers Service Rules, 2015, as amended in March 2016, direct recruitment to Sub-Inspector Armed Police / Platoon Commander follows the same process as Sub-Inspector (Civil Police), and PAC constables are recruited by the same process as civil police constables, under the rules in force at the time. So the SI standards above apply to PAC Platoon Commander recruitment as well.</p>

<h2>5. Bihar Police Constable</h2>
<p><em>Source: Central Selection Board of Constable (CSBC), Bihar, Advertisement 01/2025 for constables in Bihar Police and Bihar Special Armed Police, the latest regular constable recruitment on csbc.bihar.gov.in. A new advertisement may change these figures.</em></p>
<table>
<thead><tr><th>Category</th><th>Height</th><th>Chest (unexpanded / expanded)</th></tr></thead>
<tbody>
<tr><td>Men: Unreserved and Backward Class</td><td>165 cm</td><td>81 / 86 cm</td></tr>
<tr><td>Men: Extremely Backward Class</td><td>160 cm</td><td>81 / 86 cm</td></tr>
<tr><td>Men: SC and ST</td><td>160 cm</td><td>79 / 84 cm</td></tr>
<tr><td>Women: all categories</td><td>155 cm</td><td>Not measured; minimum weight 48 kg</td></tr>
</tbody>
</table>
<p>Chest expansion must be at least 5 cm, and transgender candidates have the same standards as women.</p>
<p>Bihar works differently from the states above. The <strong>written exam only qualifies you</strong>: 100 objective questions in 2 hours at Class 10 level (Hindi, English, mathematics, social science, science, and general knowledge and current affairs), and you need at least 30%. About five times the vacancies in each category are then called to the physical test, and the <strong>final merit list is made from the physical efficiency test marks</strong>, out of 100. Height and chest are measured but carry no marks.</p>
<table>
<thead><tr><th>Event</th><th>Men</th><th>Women</th></tr></thead>
<tbody>
<tr><td>Run (50 marks)</td><td>1 mile (1.6 km), maximum 6 minutes: under 5:00 = 50; up to 5:20 = 40; up to 5:40 = 30; up to 6:00 = 20</td><td>1 km, maximum 5 minutes: under 4:00 = 50; up to 4:20 = 40; up to 4:40 = 30; up to 5:00 = 20</td></tr>
<tr><td>Shot put (25 marks)</td><td>16-pound shot, at least 16 feet: 16&ndash;17 ft = 9; up to 18 ft = 13; up to 19 ft = 17; up to 20 ft = 21; over 20 ft = 25</td><td>12-pound shot, at least 12 feet: 12&ndash;13 ft = 9; up to 14 ft = 13; up to 15 ft = 17; up to 16 ft = 21; over 16 ft = 25</td></tr>
<tr><td>High jump (25 marks)</td><td>At least 4 feet: 4 ft = 13; 4 ft 4 in = 17; 4 ft 8 in = 21; 5 ft = 25</td><td>At least 3 feet: 3 ft = 13; 3 ft 4 in = 17; 3 ft 8 in = 21; 4 ft = 25</td></tr>
</tbody>
</table>
<p>You must pass every event separately. A candidate who does not finish the run in time is not allowed to take the other events, and you get at most three attempts each at the shot put and high jump. Because the PET decides your rank, every extra second and every extra inch counts in Bihar.</p>

<h2>6. Rajasthan Police Constable</h2>
<p><em>Source: Rajasthan Police Constable Recruitment 2025, advertisement 1360 dated 9 April 2025 (constable general, driver and band posts in districts, RAC, MBC and intelligence), with its revision of 26 April 2025, published on police.rajasthan.gov.in. A new advertisement may change these figures.</em></p>
<table>
<thead><tr><th>Standard</th><th>Men</th><th>Women</th></tr></thead>
<tbody>
<tr><td>Height</td><td>168 cm (160 cm for Sahariya tribe candidates of Baran district)</td><td>152 cm (145 cm for Sahariya)</td></tr>
<tr><td>Chest</td><td>81 cm unexpanded, 86 cm expanded (74 / 79 cm for Sahariya); expansion of at least 5 cm</td><td>Not measured</td></tr>
<tr><td>Weight</td><td>Not specified</td><td>At least 47.5 kg (43 kg for Sahariya)</td></tr>
<tr><td>Run (qualifying)</td><td>5 km in 25 minutes</td><td>5 km in 35 minutes</td></tr>
</tbody>
</table>
<p>Ex-servicemen, and SC and ST candidates of the Tribal Sub Plan area, have 30 minutes for the 5 km run. There is <strong>only one chance at the run and no appeal</strong>, and you must hand in a government doctor's certificate that you are fit to run before the test.</p>
<p>The order is: a <strong>150-mark written exam first</strong> (150 objective questions in 2 hours; reasoning, basic maths and computer knowledge 60; general knowledge, science, social science and current affairs 45; Rajasthan's history, culture, geography, polity and economy 45; a quarter of a mark deducted for each wrong answer; at least 40% needed for General, EWS, BC and MBC candidates). Five times the vacancies are then called to the run, and those who pass are measured. The run and measurements only qualify you; for constable (general) the merit is the written marks plus up to 20 marks for special qualifications such as NCC, home guard service or a police-related diploma or degree, out of 170. A candidate who fails the measurement can appeal the same day by paying a Rs 500 fee, which is refunded if the appeal succeeds.</p>

<h2>7. Uttarakhand Uniformed Constable (2026)</h2>
<p><em>Source: UKSSSC Advertisement 84/UKSSSC/2026 (Uttarakhand Police constable, PAC/IRB, fireman, forest constable, jail warder and other posts).</em></p>
<table>
<thead><tr><th>Standard</th><th>Men</th><th>Women</th></tr></thead>
<tbody>
<tr><td>Height</td><td>165 cm (General, SC, OBC); 160 cm (hill-area candidates); 157.5 cm (ST)</td><td>152 cm (General, SC, OBC); 147 cm (ST and hill-area candidates)</td></tr>
<tr><td>Chest</td><td>78.8 cm unexpanded, 83.8 cm expanded; 76.5 / 81.5 cm for ST and hill-area candidates</td><td>Not measured</td></tr>
</tbody>
</table>
<p>Uttarakhand's physical efficiency test is <strong>scored</strong>, and you must reach the minimum marks in every event. The events depend on the post; for the Excise Constable post, for example, they include a run (5 km for men, 2 km for women), long jump, cricket ball throw, chin-ups for men and a shuttle race for women. The physical tests come first, followed by a 100-mark objective written test. Details are in our <a href="/content/jobs/?category=police">UKSSSC constable post</a>.</p>

<h2>8. Side by Side</h2>
<table>
<thead><tr><th>Recruitment</th><th>Men: height / run</th><th>Women: height / run</th></tr></thead>
<tbody>
<tr><td>Gujarat constable and PSI (2026)</td><td>165 cm / 5 km in 25 min</td><td>155 cm / 1.6 km in 9 min 30 s</td></tr>
<tr><td>UP Police constable (rules as amended in 2017)</td><td>168 cm / 4.8 km in 25 min</td><td>152 cm / 2.4 km in 14 min</td></tr>
<tr><td>UP Police SI (rules 2015, as amended to 2018)</td><td>168 cm / 4.8 km in 28 min</td><td>152 cm / 2.4 km in 16 min</td></tr>
<tr><td>Bihar constable (Advt 01/2025)</td><td>165 cm / 1.6 km in 6 min (scored)</td><td>155 cm / 1 km in 5 min (scored)</td></tr>
<tr><td>Rajasthan constable (2025)</td><td>168 cm / 5 km in 25 min</td><td>152 cm / 5 km in 35 min</td></tr>
<tr><td>Uttarakhand constable (2026)</td><td>165 cm / scored events, vary by post</td><td>152 cm / scored events, vary by post</td></tr>
</tbody>
</table>
<p>Heights shown are for General category candidates; reserved and hill-area candidates have the lower limits given above.</p>

<h2>9. What Pace You Need</h2>
<p>Turn the time limit into a pace per kilometre and train to beat it comfortably, because on test day nerves, heat, crowding and an unfamiliar track all slow you down.</p>
<table>
<thead><tr><th>Test</th><th>Required average pace</th></tr></thead>
<tbody>
<tr><td>1.6 km in 6 minutes (Bihar, men; full marks under 5 minutes)</td><td>3 min 45 s per km (3 min 08 s per km for full marks)</td></tr>
<tr><td>1 km in 5 minutes (Bihar, women; full marks under 4 minutes)</td><td>5 min 00 s per km (4 min 00 s per km for full marks)</td></tr>
<tr><td>5 km in 35 minutes (Rajasthan, women)</td><td>7 min 00 s per km</td></tr>
<tr><td>5 km in 25 minutes (Gujarat and Rajasthan, men)</td><td>5 min 00 s per km</td></tr>
<tr><td>4.8 km in 25 minutes (UP constable, men)</td><td>about 5 min 13 s per km</td></tr>
<tr><td>4.8 km in 28 minutes (UP SI, men)</td><td>5 min 50 s per km</td></tr>
<tr><td>1.6 km in 9 min 30 s (Gujarat, women)</td><td>about 5 min 56 s per km</td></tr>
<tr><td>2.4 km in 14 minutes (UP constable, women)</td><td>5 min 50 s per km</td></tr>
<tr><td>2.4 km in 16 minutes (UP SI, women)</td><td>about 6 min 40 s per km</td></tr>
</tbody>
</table>
<p>A sensible target is to finish your practice runs at least a minute or two inside the limit before the test date.</p>

<h2>10. How to Train for the Run</h2>
<ul>
<li><strong>Start early.</strong> Begin running training when you apply, not when the admit card comes. Running fitness builds over weeks and months.</li>
<li><strong>Build gradually.</strong> If you are new to running, start with run-walk sessions and add distance slowly, about 10% a week. Sudden jumps in distance are the most common cause of shin and knee injuries.</li>
<li><strong>Mix your sessions.</strong> In a week, combine one longer, slow run, one session of faster repeats (for example several 400 m or 1 km efforts with rest in between) and easy runs. Faster repeats teach your body the pace you need.</li>
<li><strong>Train for the right kind of run.</strong> Bihar's run is short and fast, so speed work (fast 200&ndash;400 m repeats) matters most; the 4.8&ndash;5 km runs in UP and Gujarat need endurance built over long, steady runs.</li>
<li><strong>Practise the exact distance.</strong> Once a week, time yourself over the full test distance on a measured track or route.</li>
<li><strong>Do not run on an empty stomach or right after a heavy meal,</strong> drink enough water, and rest at least one day a week.</li>
<li><strong>See a doctor first</strong> if you have any heart, breathing or joint problem, and stop if you feel chest pain or dizziness while training.</li>
</ul>

<h2>11. On Measurement Day</h2>
<ul>
<li>Height is measured without shoes, standing straight with heels, back and head against the stand. Practise standing correctly; slouching can cost you a centimetre.</li>
<li>For the chest, the expansion matters as much as the size: you need at least 5 cm between unexpanded and expanded in every recruitment above. Breathing exercises help.</li>
<li>Carry every certificate that gives you a lower standard (Scheduled Tribe, hill area and so on); without it you will be measured against the general standard.</li>
<li>If the rules allow an appeal against a measurement, as the UP constable and SI rules do, it usually has to be made on the same day.</li>
</ul>

<h2>Prepare for the Written Test Too</h2>
<p>Passing the physical test only gets you to (or keeps you in) the merit list; the written test decides your rank. Our <a href="/content/preparation/police/">police exam preparation page</a> brings together the reasoning and maths tutorials, eligibility guides and open police jobs. Use the <a href="/tools/age-eligibility-calculator/">age eligibility calculator</a> to check your age against the cut-off date in your notice.</p>
""",
    },
    {
        'title': 'Number Series Reasoning for SSC, Railway, Bank and Police Exams: Patterns and 15 Practice Questions',
        'slug': 'number-series-reasoning-practice',
        'category': 'preparation',
        'published_date': datetime.date(2026, 12, 12),
        'excerpt': 'Number series questions ask you to find the next or wrong number in a sequence. Learn the eight patterns examiners use, a step-by-step method to spot them, and try 15 exam-style questions with worked answers.',
        'meta_description': 'Number series for SSC, railway, bank and police exams: differences, multiplication, squares and cubes, alternate series, wrong number and 15 solved questions.',
        'content': """<p>Number series questions show a sequence of numbers with one missing or one wrong, and ask you to find it. They appear in the reasoning section of SSC, railway and police exams and in the quantitative section of bank exams. Almost every series is built from a small set of patterns, and once you check them in a fixed order you will solve most questions in under a minute. This tutorial explains the patterns, gives a simple method, and ends with fifteen practice questions with worked answers.</p>

<h2>1. The Method: Check in This Order</h2>
<ol>
<li><strong>Look at how fast the numbers grow.</strong> Slow, steady growth suggests addition; fast growth (doubling or more) suggests multiplication, squares or cubes.</li>
<li><strong>Write the differences</strong> between neighbouring numbers. If they are equal, or form a pattern themselves, you have the rule.</li>
<li><strong>If the differences do not help, try ratios</strong> (divide each number by the one before it).</li>
<li><strong>Check squares and cubes</strong> near each number (for example 26 = 5&sup2; + 1).</li>
<li><strong>If nothing fits, split the series into two</strong>: take the 1st, 3rd, 5th terms and the 2nd, 4th, 6th terms separately.</li>
</ol>
<p>Knowing the squares up to 30 and the cubes up to 15 by heart makes the fourth step much faster.</p>

<h2>2. Constant Difference</h2>
<p>The same number is added (or subtracted) each time: 3, 7, 11, 15, ... (+4 each time). Next is 19.</p>

<h2>3. Differences That Form a Pattern</h2>
<p>When the differences are not equal, look at them as a new series. In 5, 6, 9, 14, 21, the differences are 1, 3, 5, 7: odd numbers. The next difference is 9, so the next term is 30. Sometimes you need to go one level further and take the differences of the differences.</p>

<h2>4. Multiplication and Division</h2>
<ul>
<li>A constant ratio: 2, 6, 18, 54 (&times;3 each time).</li>
<li>An increasing multiplier: 1, 2, 6, 24, 120 (&times;2, &times;3, &times;4, &times;5).</li>
<li>Multiply then add or subtract: 3, 5, 9, 17, 33 (&times;2 &minus;1 each time).</li>
</ul>

<h2>5. Squares and Cubes</h2>
<p>Many series are n&sup2; or n&sup3; with something added or subtracted:</p>
<ul>
<li>1, 4, 9, 16, 25 are 1&sup2; to 5&sup2;.</li>
<li>2, 9, 28, 65 are 1&sup3;+1, 2&sup3;+1, 3&sup3;+1, 4&sup3;+1.</li>
<li>120, 99, 80, 63 are 11&sup2;&minus;1, 10&sup2;&minus;1, 9&sup2;&minus;1, 8&sup2;&minus;1.</li>
</ul>

<h2>6. Alternating and Mixed Series</h2>
<p>Two operations can take turns: 7, 10, 8, 11, 9 goes +3, &minus;2, +3, &minus;2. Or two separate series can be interleaved: in 1, 3, 4, 9, 7, 27, the odd-position terms are 1, 4, 7 (+3) and the even-position terms are 3, 9, 27 (&times;3).</p>

<h2>7. Prime Numbers</h2>
<p>2, 3, 5, 7, 11, 13 are consecutive primes. Learn the primes up to 100; they appear more often than you might expect.</p>

<h2>8. Find the Wrong Number</h2>
<p>Here every term but one fits the rule. Find the rule from the majority of terms, then check each term against it. In 2, 5, 10, 17, 26, 38, 50, the rule is n&sup2; + 1 (2, 5, 10, 17, 26, 37, 50), so 38 is wrong.</p>

<h2>Practice Questions</h2>
<p>Find the missing (or wrong) number. Try each before opening the answer.</p>

<p><strong>1.</strong> 3, 7, 11, 15, ?</p>
<details><summary>Show answer</summary><p><strong>19.</strong> Add 4 each time.</p></details>

<p><strong>2.</strong> 2, 6, 18, 54, ?</p>
<details><summary>Show answer</summary><p><strong>162.</strong> Multiply by 3 each time.</p></details>

<p><strong>3.</strong> 5, 6, 9, 14, 21, ?</p>
<details><summary>Show answer</summary><p><strong>30.</strong> The differences are 1, 3, 5, 7, so the next is 9.</p></details>

<p><strong>4.</strong> 1, 4, 9, 16, 25, ?</p>
<details><summary>Show answer</summary><p><strong>36.</strong> Squares: 6&sup2; = 36.</p></details>

<p><strong>5.</strong> 2, 9, 28, 65, ?</p>
<details><summary>Show answer</summary><p><strong>126.</strong> n&sup3; + 1: 5&sup3; + 1 = 126.</p></details>

<p><strong>6.</strong> 3, 5, 9, 17, 33, ?</p>
<details><summary>Show answer</summary><p><strong>65.</strong> Multiply by 2 and subtract 1: 33 &times; 2 &minus; 1 = 65.</p></details>

<p><strong>7.</strong> 4, 6, 12, 14, 28, 30, ?</p>
<details><summary>Show answer</summary><p><strong>60.</strong> The steps alternate: +2, &times;2, +2, &times;2, +2, &times;2.</p></details>

<p><strong>8.</strong> 2, 3, 5, 7, 11, 13, ?</p>
<details><summary>Show answer</summary><p><strong>17.</strong> Consecutive prime numbers.</p></details>

<p><strong>9.</strong> 1, 2, 6, 24, 120, ?</p>
<details><summary>Show answer</summary><p><strong>720.</strong> Multiply by 2, 3, 4, 5, then 6.</p></details>

<p><strong>10.</strong> 7, 10, 8, 11, 9, 12, ?</p>
<details><summary>Show answer</summary><p><strong>10.</strong> The steps alternate: +3, &minus;2.</p></details>

<p><strong>11.</strong> 0, 6, 24, 60, 120, ?</p>
<details><summary>Show answer</summary><p><strong>210.</strong> n&sup3; &minus; n: 6&sup3; &minus; 6 = 216 &minus; 6 = 210.</p></details>

<p><strong>12.</strong> Find the wrong number: 2, 5, 10, 17, 26, 38, 50</p>
<details><summary>Show answer</summary><p><strong>38.</strong> The rule is n&sup2; + 1, so the sixth term should be 6&sup2; + 1 = 37.</p></details>

<p><strong>13.</strong> 120, 99, 80, 63, 48, ?</p>
<details><summary>Show answer</summary><p><strong>35.</strong> n&sup2; &minus; 1 counting down from 11: 6&sup2; &minus; 1 = 35.</p></details>

<p><strong>14.</strong> 1, 3, 4, 9, 7, 27, 10, ?</p>
<details><summary>Show answer</summary><p><strong>81.</strong> Two series: 1, 4, 7, 10 (+3) and 3, 9, 27, 81 (&times;3).</p></details>

<p><strong>15.</strong> 8, 12, 18, 27, ?</p>
<details><summary>Show answer</summary><p><strong>40.5.</strong> Multiply by 1.5 each time: 27 &times; 1.5 = 40.5.</p></details>

<h2>Common Mistakes</h2>
<ul>
<li><strong>Stopping at the first rule that fits two terms.</strong> Always check the rule against every term.</li>
<li><strong>Forgetting to split the series</strong> when the numbers go up and down unevenly.</li>
<li><strong>Arithmetic slips</strong> in squares and cubes. Learn them by heart instead of working them out each time.</li>
<li><strong>Spending too long.</strong> If no pattern appears within a minute, move on and come back at the end.</li>
</ul>

<h2>How to Practise</h2>
<p>Learn squares to 30, cubes to 15 and primes to 100, then do ten series a day using the order in section 1. For the other reasoning topics, see our <a href="/content/guides/coding-decoding-reasoning-practice/">coding-decoding</a> and <a href="/content/guides/blood-relations-reasoning-practice/">blood relations</a> tutorials, and the <a href="/content/guides/direction-sense-reasoning-practice/">direction sense tutorial</a>. Number series also builds the speed you need for <a href="/content/guides/percentages-government-exams-practice/">percentages</a> and other arithmetic.</p>
""",
    },
    {
        'title': 'Direction Sense Reasoning for Police, SSC and Railway Exams: Method, Shadows and 15 Practice Questions',
        'slug': 'direction-sense-reasoning-practice',
        'category': 'preparation',
        'published_date': datetime.date(2026, 12, 14),
        'excerpt': 'Direction sense questions ask where a person ends up after a series of turns, or which way they are facing. Learn the eight directions, left and right turns, shadow questions and the shortest-distance trick, then try 15 practice questions.',
        'meta_description': 'Direction sense for police, SSC and railway exams: eight directions, left and right turns, shortest distance, sun and shadow questions and 15 solved questions.',
        'content': """<p>Direction sense questions describe someone walking, turning and walking again, and ask how far they are from the start, in which direction, or which way they are now facing. They are a regular part of the reasoning section in police constable and SI exams, SSC and railway papers. Like blood relations, they become easy the moment you start drawing instead of imagining. This tutorial covers the rules you need and ends with fifteen practice questions with worked answers.</p>

<h2>1. The Eight Directions</h2>
<p>Draw a cross with <strong>north at the top</strong>, south at the bottom, east on the right and west on the left. Between them are the four corner directions: north-east (NE), south-east (SE), south-west (SW) and north-west (NW).</p>
<p>Going round clockwise from north: N, NE, E, SE, S, SW, W, NW. Each step is 45 degrees.</p>

<h2>2. Left and Right Turns</h2>
<ul>
<li>A <strong>right turn is 90 degrees clockwise</strong>; a <strong>left turn is 90 degrees anticlockwise</strong>.</li>
<li>Facing north, right is east and left is west. Facing south, right is <em>west</em> and left is <em>east</em>; this is where most mistakes happen.</li>
<li>A 180-degree turn makes you face the opposite way, whichever way you turn.</li>
</ul>
<p><strong>Tip:</strong> mark the direction the person is facing on your drawing with an arrow after every turn, then decide left or right from that arrow, not from your own position.</p>

<h2>3. Distance from the Start</h2>
<p>Track the movement north-south and east-west separately. Steps in opposite directions cancel. If the person ends up some distance east (or west) <em>and</em> some distance north (or south), the straight-line distance is found with Pythagoras: distance = &radic;(a&sup2; + b&sup2;).</p>
<p><strong>Example:</strong> 4 km east and 3 km north. Distance = &radic;(16 + 9) = 5 km, in the north-east direction. Useful pairs to remember: 3-4-5, 5-12-13, 6-8-10 and 8-15-17.</p>

<h2>4. Sun and Shadows</h2>
<ul>
<li>The sun rises in the <strong>east</strong> and sets in the <strong>west</strong>.</li>
<li>In the <strong>morning</strong>, shadows fall towards the <strong>west</strong>.</li>
<li>In the <strong>evening</strong>, shadows fall towards the <strong>east</strong>.</li>
</ul>
<p>So if someone's shadow falls to their right in the morning, their right side is west, which means they are facing south.</p>

<h2>5. Changed-Direction Questions</h2>
<p>Some questions rename the directions ("if south-east is called north..."). Work out how far the compass has been rotated, then apply the same rotation to every direction. A quick way is to number the directions in degrees clockwise from north (N = 0, E = 90, S = 180, W = 270) and subtract the same amount from each.</p>

<h2>Practice Questions</h2>
<p>Draw each one before opening the answer.</p>

<p><strong>1.</strong> Ram walks 5 km north, turns right and walks 3 km. In which direction is he from his starting point?</p>
<details><summary>Show answer</summary><p><strong>North-east.</strong> He is north and east of the start.</p></details>

<p><strong>2.</strong> Asha walks 4 km east and then 3 km north. How far is she from her starting point?</p>
<details><summary>Show answer</summary><p><strong>5 km.</strong> &radic;(4&sup2; + 3&sup2;) = 5.</p></details>

<p><strong>3.</strong> A man facing north turns right, then right again, then left. Which direction is he facing now?</p>
<details><summary>Show answer</summary><p><strong>East.</strong> North &rarr; east &rarr; south &rarr; (left of south) east.</p></details>

<p><strong>4.</strong> A girl facing south turns 90 degrees clockwise twice, then 45 degrees anticlockwise. Which way is she facing?</p>
<details><summary>Show answer</summary><p><strong>North-west.</strong> South &rarr; west &rarr; north, then 45 degrees anticlockwise from north is north-west.</p></details>

<p><strong>5.</strong> One morning, Vijay's shadow falls exactly to his right. Which direction is he facing?</p>
<details><summary>Show answer</summary><p><strong>South.</strong> Morning shadows fall to the west, so his right is west, and a person whose right is west faces south.</p></details>

<p><strong>6.</strong> A man walks 10 m south, turns left and walks 20 m, then turns left and walks 10 m. Where is he from the start?</p>
<details><summary>Show answer</summary><p><strong>20 m east.</strong> Facing south, left is east; facing east, left is north. The 10 m south and 10 m north cancel.</p></details>

<p><strong>7.</strong> Sita walks 6 km west and then 8 km south. How far and in which direction is she from the start?</p>
<details><summary>Show answer</summary><p><strong>10 km south-west.</strong> &radic;(36 + 64) = 10.</p></details>

<p><strong>8.</strong> Village P is 10 km north of village Q, and village R is 10 km east of Q. In which direction is P from R?</p>
<details><summary>Show answer</summary><p><strong>North-west.</strong> From R, P lies to the north and to the west.</p></details>

<p><strong>9.</strong> Rahul faces east, turns 180 degrees and then turns right. Which direction is he facing?</p>
<details><summary>Show answer</summary><p><strong>North.</strong> 180 degrees from east is west; right of west is north.</p></details>

<p><strong>10.</strong> In the evening a man walks towards the sun, then turns left. Which direction is he walking now?</p>
<details><summary>Show answer</summary><p><strong>South.</strong> The evening sun is in the west; left of west is south.</p></details>

<p><strong>11.</strong> A woman walks 3 km north, 4 km east and then 3 km south. How far is she from the start?</p>
<details><summary>Show answer</summary><p><strong>4 km (east).</strong> The north and south steps cancel.</p></details>

<p><strong>12.</strong> A is 5 m east of B, and C is 12 m north of B. What is the distance between A and C?</p>
<details><summary>Show answer</summary><p><strong>13 m.</strong> &radic;(5&sup2; + 12&sup2;) = 13.</p></details>

<p><strong>13.</strong> If south-east is called north and north-east is called west, what is west called?</p>
<details><summary>Show answer</summary><p><strong>South-east.</strong> South-east (135&deg;) became north (0&deg;), so every direction moves back by 135&deg;. North-east (45&deg;) becomes 270&deg;, west, which checks. West (270&deg;) becomes 135&deg;, south-east.</p></details>

<p><strong>14.</strong> A clock is placed so that at 3:00 its minute hand points north. In which direction does the hour hand point?</p>
<details><summary>Show answer</summary><p><strong>East.</strong> The minute hand at 12 points north, so 3 o'clock is a quarter turn clockwise: east.</p></details>

<p><strong>15.</strong> A man walks 2 km north, turns right and walks 2 km, turns right and walks 2 km, then turns left and walks 3 km. How far and in which direction is he from the start?</p>
<details><summary>Show answer</summary><p><strong>5 km east.</strong> North 2, east 2, south 2 (back to the starting level), then left of south is east: 3 km more. 2 + 3 = 5 km east.</p></details>

<h2>Common Mistakes</h2>
<ul>
<li><strong>Taking left and right from your own view</strong> instead of the walker's. Use the arrow on your drawing.</li>
<li><strong>Mixing up morning and evening shadows.</strong> Morning: west. Evening: east.</li>
<li><strong>Answering the distance walked</strong> when the question asks for the distance from the start.</li>
<li><strong>Forgetting the corner directions.</strong> If someone is both north and east of the start, the answer is north-east, not north or east.</li>
</ul>

<h2>How to Practise</h2>
<p>Do ten questions a day, drawing every one. After a week, try solving the simpler ones from the drawing in your head. Our other reasoning tutorials cover <a href="/content/guides/blood-relations-reasoning-practice/">blood relations</a>, <a href="/content/guides/coding-decoding-reasoning-practice/">coding-decoding</a> and <a href="/content/guides/number-series-reasoning-practice/">number series</a>, and the <a href="/content/preparation/police/">police exam preparation page</a> lists everything else for constable and SI exams.</p>
""",
    },
    {
        'title': 'Indian Polity Basics for SSC, Police, Railway and UPSC Exams: Constitution, Rights, Parliament and 15 Practice Questions',
        'slug': 'indian-polity-basics-gk-practice',
        'category': 'preparation',
        'published_date': datetime.date(2026, 12, 16),
        'excerpt': 'The Indian Constitution is asked about in the general awareness section of almost every government exam. Learn the key facts: how the Constitution was made, the Preamble, Fundamental Rights and Duties, the President, Parliament, courts and emergency provisions, then try 15 questions.',
        'meta_description': 'Indian polity basics for SSC, police and railway exams: Constitution making, Preamble, Fundamental Rights, Parliament, President, courts and 15 solved MCQs.',
        'content': """<p>Indian polity, the study of the Constitution and how the government works, is one of the most reliable scoring areas in the general awareness section of SSC, police, railway and state exams, and it is a full subject in the UPSC Civil Services exam. The questions mostly test a fixed set of facts: important articles, amendments, dates and how institutions are formed. This tutorial gathers the core facts every aspirant should know, in plain language, and ends with fifteen practice questions with answers.</p>

<h2>1. How the Constitution Was Made</h2>
<ul>
<li>The <strong>Constituent Assembly</strong> met for the first time on <strong>9 December 1946</strong>. Dr Rajendra Prasad was its President.</li>
<li>The <strong>Drafting Committee</strong> was chaired by <strong>Dr B. R. Ambedkar</strong>.</li>
<li>The Constitution was <strong>adopted on 26 November 1949</strong> (now celebrated as Constitution Day) and <strong>came into force on 26 January 1950</strong> (Republic Day). It took about two years, eleven months and eighteen days.</li>
<li>When adopted it had <strong>395 Articles, 22 Parts and 8 Schedules</strong>. It now has <strong>12 Schedules</strong>, and many articles have been added by amendments.</li>
</ul>

<h2>2. The Preamble</h2>
<p>The Preamble begins "We, the people of India" and declares India a <strong>Sovereign, Socialist, Secular, Democratic Republic</strong>. It promises citizens <strong>Justice</strong> (social, economic and political), <strong>Liberty</strong>, <strong>Equality</strong> and <strong>Fraternity</strong>. The words <em>socialist</em>, <em>secular</em> and <em>integrity</em> were added by the <strong>42nd Amendment (1976)</strong>.</p>

<h2>3. Borrowed Features</h2>
<p>The Constitution drew ideas from several countries, and exams often ask which feature came from where:</p>
<table>
<thead><tr><th>Feature</th><th>Source</th></tr></thead>
<tbody>
<tr><td>Parliamentary system, rule of law</td><td>United Kingdom</td></tr>
<tr><td>Fundamental Rights, judicial review</td><td>United States</td></tr>
<tr><td>Directive Principles of State Policy</td><td>Ireland</td></tr>
<tr><td>Fundamental Duties</td><td>Former USSR</td></tr>
<tr><td>Suspension of Fundamental Rights during emergency</td><td>Germany (Weimar Constitution)</td></tr>
</tbody>
</table>

<h2>4. Fundamental Rights (Part III, Articles 12 to 35)</h2>
<table>
<thead><tr><th>Right</th><th>Articles</th></tr></thead>
<tbody>
<tr><td>Right to Equality (equality before law, abolition of untouchability in Art. 17)</td><td>14&ndash;18</td></tr>
<tr><td>Right to Freedom (speech and expression in Art. 19, life and personal liberty in Art. 21)</td><td>19&ndash;22</td></tr>
<tr><td>Right against Exploitation (no forced labour; no child labour under 14 in factories)</td><td>23&ndash;24</td></tr>
<tr><td>Right to Freedom of Religion</td><td>25&ndash;28</td></tr>
<tr><td>Cultural and Educational Rights</td><td>29&ndash;30</td></tr>
<tr><td>Right to Constitutional Remedies</td><td>32</td></tr>
</tbody>
</table>
<p><strong>Article 32</strong> lets a citizen go directly to the Supreme Court if a fundamental right is violated; Dr Ambedkar called it the "heart and soul" of the Constitution. The courts can issue five <strong>writs</strong>: habeas corpus (produce a detained person), mandamus (order a public authority to do its duty), prohibition, certiorari and quo warranto (by what authority a person holds an office).</p>
<p>The <strong>Right to Property</strong> was removed from the list of fundamental rights by the <strong>44th Amendment (1978)</strong>; it is now a legal right under Article 300A. The <strong>Right to Education</strong> for children aged 6 to 14 was added as <strong>Article 21A</strong> by the <strong>86th Amendment (2002)</strong>.</p>

<h2>5. Directive Principles and Fundamental Duties</h2>
<ul>
<li><strong>Directive Principles of State Policy</strong> (Part IV, Articles 36 to 51) guide the government in making laws, for example on equal pay, village panchayats and a uniform civil code. Unlike fundamental rights, they cannot be enforced in court.</li>
<li><strong>Fundamental Duties</strong> (Part IVA, <strong>Article 51A</strong>) were added by the <strong>42nd Amendment (1976)</strong> with ten duties; the eleventh, about parents providing education to children aged 6 to 14, was added by the 86th Amendment (2002).</li>
</ul>

<h2>6. The Union Executive</h2>
<ul>
<li><strong>President</strong> (Article 52): head of the state, elected for <strong>5 years</strong> by an electoral college of the elected members of both Houses of Parliament and of the state Legislative Assemblies (including Delhi and Puducherry). Minimum age <strong>35</strong>.</li>
<li><strong>Vice-President</strong> (Article 63): elected by the members of both Houses of Parliament, and the <strong>ex officio Chairman of the Rajya Sabha</strong>.</li>
<li><strong>Prime Minister</strong> (Article 75): appointed by the President; the Council of Ministers is collectively responsible to the Lok Sabha.</li>
<li>Other offices often asked: Attorney General (Article 76), Comptroller and Auditor General (Article 148), Election Commission (Article 324), Finance Commission (Article 280).</li>
</ul>

<h2>7. Parliament</h2>
<ul>
<li>Parliament (Article 79) is the <strong>President, the Lok Sabha and the Rajya Sabha</strong>.</li>
<li><strong>Lok Sabha</strong> (House of the People): members directly elected for 5 years; minimum age 25; presided over by the Speaker. Up to 550 elected members are allowed by the Constitution.</li>
<li><strong>Rajya Sabha</strong> (Council of States): a permanent house that is never dissolved; one-third of its members retire every two years and each serves 6 years; minimum age 30. Maximum strength <strong>250</strong> (238 elected by the states and union territories, 12 nominated by the President).</li>
<li>A <strong>money bill</strong> (Article 110) can be introduced only in the Lok Sabha, and the <strong>Speaker</strong> decides whether a bill is a money bill. A <strong>joint sitting</strong> of both Houses (Article 108) is presided over by the Speaker; it cannot be used for money bills or constitutional amendments.</li>
<li>The Constitution is amended under <strong>Article 368</strong>.</li>
</ul>

<h2>8. Courts, States and Local Government</h2>
<ul>
<li><strong>Supreme Court</strong> (Article 124): judges retire at 65. <strong>High Courts</strong> (Article 214): judges retire at 62.</li>
<li>Each state has a <strong>Governor</strong> (Article 153), appointed by the President.</li>
<li>The <strong>73rd Amendment (1992)</strong> gave constitutional status to Panchayati Raj (Part IX); the <strong>74th Amendment</strong> did the same for municipalities (Part IXA).</li>
</ul>

<h2>9. Emergency Provisions</h2>
<table>
<thead><tr><th>Emergency</th><th>Article</th></tr></thead>
<tbody>
<tr><td>National emergency (war, external aggression or armed rebellion)</td><td>352</td></tr>
<tr><td>Failure of constitutional machinery in a state (President's Rule)</td><td>356</td></tr>
<tr><td>Financial emergency (never declared so far)</td><td>360</td></tr>
</tbody>
</table>

<h2>Practice Questions</h2>
<p>Try each before opening the answer.</p>

<p><strong>1.</strong> On which date did the Constitution of India come into force?</p>
<details><summary>Show answer</summary><p><strong>26 January 1950.</strong> It was adopted on 26 November 1949.</p></details>

<p><strong>2.</strong> Who was the chairman of the Drafting Committee of the Constitution?</p>
<details><summary>Show answer</summary><p><strong>Dr B. R. Ambedkar.</strong></p></details>

<p><strong>3.</strong> Which amendment added the words "socialist" and "secular" to the Preamble?</p>
<details><summary>Show answer</summary><p><strong>The 42nd Amendment (1976).</strong></p></details>

<p><strong>4.</strong> Which article abolishes untouchability?</p>
<details><summary>Show answer</summary><p><strong>Article 17.</strong></p></details>

<p><strong>5.</strong> Which article gives the right to constitutional remedies, called the "heart and soul" of the Constitution by Dr Ambedkar?</p>
<details><summary>Show answer</summary><p><strong>Article 32.</strong></p></details>

<p><strong>6.</strong> Which amendment removed the right to property from the list of fundamental rights?</p>
<details><summary>Show answer</summary><p><strong>The 44th Amendment (1978).</strong> It is now a legal right under Article 300A.</p></details>

<p><strong>7.</strong> Under which article are the Fundamental Duties listed?</p>
<details><summary>Show answer</summary><p><strong>Article 51A</strong> (Part IVA), added by the 42nd Amendment.</p></details>

<p><strong>8.</strong> What is the minimum age to be elected President of India?</p>
<details><summary>Show answer</summary><p><strong>35 years.</strong></p></details>

<p><strong>9.</strong> Who is the ex officio Chairman of the Rajya Sabha?</p>
<details><summary>Show answer</summary><p><strong>The Vice-President of India.</strong></p></details>

<p><strong>10.</strong> Who decides whether a bill is a money bill?</p>
<details><summary>Show answer</summary><p><strong>The Speaker of the Lok Sabha</strong> (Article 110).</p></details>

<p><strong>11.</strong> Under which article can a national emergency be declared?</p>
<details><summary>Show answer</summary><p><strong>Article 352.</strong></p></details>

<p><strong>12.</strong> What is the maximum strength of the Rajya Sabha allowed by the Constitution?</p>
<details><summary>Show answer</summary><p><strong>250</strong> (238 elected and 12 nominated by the President).</p></details>

<p><strong>13.</strong> Which amendment gave constitutional status to Panchayati Raj institutions?</p>
<details><summary>Show answer</summary><p><strong>The 73rd Amendment (1992).</strong></p></details>

<p><strong>14.</strong> Which writ is issued to free a person who has been detained unlawfully?</p>
<details><summary>Show answer</summary><p><strong>Habeas corpus.</strong></p></details>

<p><strong>15.</strong> The Right to Education (Article 21A) for children aged 6 to 14 was added by which amendment?</p>
<details><summary>Show answer</summary><p><strong>The 86th Amendment (2002).</strong></p></details>

<h2>How to Study Polity</h2>
<ul>
<li><strong>Make a one-page table</strong> of the important articles in this tutorial and revise it daily for two weeks.</li>
<li><strong>Learn the amendments with their years</strong> (42nd 1976, 44th 1978, 73rd and 74th 1992, 86th 2002); they are asked again and again.</li>
<li><strong>Connect facts to the news.</strong> When Parliament passes a bill or a state comes under President's Rule, revise the article involved. Our guide to <a href="/content/guides/current-affairs-government-exams-best-sources/">current affairs sources</a> helps with this.</li>
<li><strong>Practise MCQs</strong> and note every question you get wrong.</li>
</ul>
<p>For full study plans by exam, see the <a href="/content/preparation/police/">police</a>, <a href="/content/preparation/ssc/">SSC</a> and <a href="/content/preparation/upsc-defence/">UPSC and defence</a> preparation pages.</p>
""",
    },
    {
        'title': 'Number System, HCF and LCM for SSC, Railway and Bank Exams: Rules, Shortcuts and 15 Practice Questions',
        'slug': 'number-system-hcf-lcm-government-exams-practice',
        'category': 'preparation',
        'published_date': datetime.date(2026, 12, 18),
        'excerpt': 'Number system, divisibility, HCF, LCM and simplification come first in every maths syllabus for SSC, railway, bank and CDS exams. Learn the rules and shortcuts, then try 15 practice questions with worked answers.',
        'meta_description': 'Number system, HCF and LCM for SSC, railway and bank exams: types of numbers, divisibility rules, unit digits, BODMAS and 15 practice questions with answers.',
        'content': """<p>Number system is the first topic in the maths syllabus of almost every government exam. The SSC CGL and CHSL notices list "computation of whole numbers, decimals, fractions and relationships between numbers", the railway notices list "number system, BODMAS, decimals, fractions, LCM, HCF", and the CDS notice has a full section on elementary number theory. The questions are short and quick to solve once you know the rules, which makes this topic a reliable source of marks. This tutorial covers the types of numbers, divisibility rules, unit digits, factors, HCF and LCM and simplification, and ends with fifteen exam-style questions with worked answers.</p>

<h2>1. Types of Numbers</h2>
<ul>
<li><strong>Natural numbers:</strong> 1, 2, 3, 4 and so on. <strong>Whole numbers</strong> add 0 to these.</li>
<li><strong>Integers:</strong> whole numbers and their negatives: ..., &minus;2, &minus;1, 0, 1, 2, ...</li>
<li><strong>Rational numbers:</strong> numbers that can be written as p/q, where p and q are integers and q is not 0. Every terminating decimal (0.25) and every repeating decimal (0.333...) is rational.</li>
<li><strong>Irrational numbers:</strong> numbers that cannot be written as p/q, such as &radic;2, &radic;3 and &pi;. Their decimals never end and never repeat.</li>
<li><strong>Real numbers:</strong> all rational and irrational numbers together.</li>
<li><strong>Prime numbers</strong> have exactly two factors, 1 and themselves (2, 3, 5, 7, 11, ...). <strong>Composite numbers</strong> have more than two. The number 1 is neither prime nor composite, and 2 is the only even prime. There are 25 primes between 1 and 100.</li>
</ul>
<p><strong>To test whether a number is prime</strong>, divide it by the primes up to its square root. For 97, &radic;97 is a little under 10, so try 2, 3, 5 and 7. None divides 97, so it is prime.</p>

<h2>2. Divisibility Rules</h2>
<ul>
<li><strong>2:</strong> the last digit is even.</li>
<li><strong>3:</strong> the sum of the digits is divisible by 3.</li>
<li><strong>4:</strong> the number formed by the last two digits is divisible by 4.</li>
<li><strong>5:</strong> the last digit is 0 or 5.</li>
<li><strong>6:</strong> the number is divisible by both 2 and 3.</li>
<li><strong>8:</strong> the number formed by the last three digits is divisible by 8.</li>
<li><strong>9:</strong> the sum of the digits is divisible by 9.</li>
<li><strong>11:</strong> add the digits in odd places and the digits in even places separately; the difference is 0 or a multiple of 11.</li>
</ul>
<p><strong>Example:</strong> is 4,83,516 divisible by 11? Digits in odd places from the right: 6 + 5 + 8 = 19. Digits in even places: 1 + 3 + 4 = 8. The difference is 11, so yes.</p>

<h2>3. Unit Digit of a Power</h2>
<p>The last digit of a power repeats in a cycle. Digits 0, 1, 5 and 6 always end in themselves. 4 and 9 have a cycle of 2 (4, 6 and 9, 1). 2, 3, 7 and 8 have a cycle of 4:</p>
<ul>
<li>2: 2, 4, 8, 6</li>
<li>3: 3, 9, 7, 1</li>
<li>7: 7, 9, 3, 1</li>
<li>8: 8, 4, 2, 6</li>
</ul>
<p>Divide the power by 4 and use the remainder (a remainder of 0 means the 4th value in the cycle). For 7<sup>95</sup>, 95 &divide; 4 leaves 3, so the unit digit is the third value, 3.</p>

<h2>4. Number of Factors</h2>
<p>Write the number as a product of prime powers, N = p<sup>a</sup> &times; q<sup>b</sup> &times; r<sup>c</sup>. The number of factors is <strong>(a + 1)(b + 1)(c + 1)</strong>. For 72 = 2<sup>3</sup> &times; 3<sup>2</sup>, the number of factors is 4 &times; 3 = 12.</p>

<h2>5. HCF and LCM</h2>
<p>The <strong>HCF</strong> (highest common factor) is the largest number that divides all the given numbers. The <strong>LCM</strong> (lowest common multiple) is the smallest number that all of them divide.</p>
<p><strong>Prime factor method:</strong> for the HCF take each common prime with its <em>lowest</em> power; for the LCM take every prime with its <em>highest</em> power. For 36 = 2<sup>2</sup> &times; 3<sup>2</sup> and 84 = 2<sup>2</sup> &times; 3 &times; 7: HCF = 2<sup>2</sup> &times; 3 = 12 and LCM = 2<sup>2</sup> &times; 3<sup>2</sup> &times; 7 = 252.</p>
<p><strong>Division method</strong> (Euclid's algorithm, named in the CDS syllabus): divide the larger number by the smaller, then the divisor by the remainder, and repeat until the remainder is 0. The last divisor is the HCF. This is the fastest way for large numbers.</p>
<p><strong>Key rules:</strong></p>
<ul>
<li>For two numbers, <strong>HCF &times; LCM = product of the numbers</strong>. (This does not hold for three numbers.)</li>
<li>HCF of fractions = HCF of the numerators / LCM of the denominators.</li>
<li>LCM of fractions = LCM of the numerators / HCF of the denominators.</li>
</ul>

<h2>6. How HCF and LCM Questions Are Asked</h2>
<p>The trick is to see which one the question wants. <strong>"Greatest", "largest", "maximum size"</strong> of something that divides or fits exactly is an HCF question. <strong>"Least", "smallest", "again together", "first time"</strong> is an LCM question.</p>
<ul>
<li><strong>Least number that leaves the same remainder r</strong> when divided by a, b and c: LCM(a, b, c) + r.</li>
<li><strong>Greatest number that leaves remainders r<sub>1</sub> and r<sub>2</sub></strong> when it divides x and y: HCF(x &minus; r<sub>1</sub>, y &minus; r<sub>2</sub>).</li>
<li><strong>Greatest number that leaves the same remainder</strong> when it divides x, y and z: HCF of the differences (y &minus; x), (z &minus; y), (z &minus; x).</li>
<li><strong>Bells, lights or runners meeting again:</strong> LCM of their intervals.</li>
<li><strong>Largest tile, rope piece or container:</strong> HCF of the lengths or volumes.</li>
</ul>

<h2>7. Simplification and BODMAS</h2>
<p>Work in this order: <strong>B</strong>rackets, <strong>O</strong>f, <strong>D</strong>ivision, <strong>M</strong>ultiplication, <strong>A</strong>ddition, <strong>S</strong>ubtraction. Division and multiplication have equal priority, so do them from left to right; the same applies to addition and subtraction. "Of" means multiply, and it is done before division.</p>
<p><strong>Example:</strong> 18 &divide; 3 &times; 2 + 4 &minus; 6 &divide; 2 = 6 &times; 2 + 4 &minus; 3 = 12 + 4 &minus; 3 = 13.</p>
<p>Simplification questions in bank prelims also ask you to <strong>approximate</strong>: round each number to something easy (49.8% of 601 becomes 50% of 600 = 300) and pick the closest option.</p>

<h2>Practice Questions</h2>
<p>Try each one before opening the answer.</p>

<p><strong>1.</strong> Which of these is a prime number: 91, 87, 97 or 51?</p>
<details><summary>Show answer</summary><p><strong>97.</strong> 91 = 7 &times; 13, 87 = 3 &times; 29 and 51 = 3 &times; 17. None of 2, 3, 5 or 7 divides 97.</p></details>

<p><strong>2.</strong> What digit must replace * so that 53*4 is divisible by 9?</p>
<details><summary>Show answer</summary><p><strong>6.</strong> 5 + 3 + 4 = 12. The next multiple of 9 is 18, so * = 6. (5364 &divide; 9 = 596.)</p></details>

<p><strong>3.</strong> Is 4,83,516 divisible by 11?</p>
<details><summary>Show answer</summary><p><strong>Yes.</strong> Odd places from the right: 6 + 5 + 8 = 19; even places: 1 + 3 + 4 = 8; the difference 11 is a multiple of 11.</p></details>

<p><strong>4.</strong> How many factors does 72 have?</p>
<details><summary>Show answer</summary><p><strong>12.</strong> 72 = 2<sup>3</sup> &times; 3<sup>2</sup>, so (3 + 1)(2 + 1) = 12.</p></details>

<p><strong>5.</strong> Find the HCF and LCM of 36 and 84.</p>
<details><summary>Show answer</summary><p><strong>HCF 12, LCM 252.</strong> Check: 12 &times; 252 = 3,024 = 36 &times; 84.</p></details>

<p><strong>6.</strong> The HCF of two numbers is 12 and their LCM is 360. One number is 72. Find the other.</p>
<details><summary>Show answer</summary><p><strong>60.</strong> 12 &times; 360 / 72 = 60.</p></details>

<p><strong>7.</strong> What is the least number which, when divided by 6, 8 and 12, leaves a remainder of 5 in each case?</p>
<details><summary>Show answer</summary><p><strong>29.</strong> LCM of 6, 8 and 12 is 24; 24 + 5 = 29.</p></details>

<p><strong>8.</strong> What is the greatest number that divides 43, 91 and 183 leaving the same remainder in each case?</p>
<details><summary>Show answer</summary><p><strong>4.</strong> The differences are 48, 92 and 140, and their HCF is 4. (Each number leaves remainder 3.)</p></details>

<p><strong>9.</strong> Three bells ring at intervals of 12, 15 and 20 minutes. They ring together at 9:00 am. When will they next ring together?</p>
<details><summary>Show answer</summary><p><strong>10:00 am.</strong> LCM of 12, 15 and 20 is 60 minutes.</p></details>

<p><strong>10.</strong> A floor is 6 m 24 cm long and 4 m 80 cm wide. What is the largest square tile that fits it exactly, and how many such tiles are needed?</p>
<details><summary>Show answer</summary><p><strong>48 cm tiles, 130 of them.</strong> HCF of 624 and 480 is 48. Tiles: (624 / 48) &times; (480 / 48) = 13 &times; 10 = 130.</p></details>

<p><strong>11.</strong> Find the greatest number that divides 1657 and 2037 leaving remainders 6 and 5 respectively.</p>
<details><summary>Show answer</summary><p><strong>127.</strong> Find the HCF of 1651 and 2032. 2032 &minus; 1651 = 381; 1651 = 4 &times; 381 + 127; 381 = 3 &times; 127. So the HCF is 127.</p></details>

<p><strong>12.</strong> What is the unit digit of 7<sup>95</sup>?</p>
<details><summary>Show answer</summary><p><strong>3.</strong> The cycle of 7 is 7, 9, 3, 1. 95 &divide; 4 leaves 3, so take the third value.</p></details>

<p><strong>13.</strong> Simplify: 18 &divide; 3 &times; 2 + 4 &minus; 6 &divide; 2.</p>
<details><summary>Show answer</summary><p><strong>13.</strong> Left to right for &divide; and &times;: 6 &times; 2 = 12; then 12 + 4 &minus; 3 = 13.</p></details>

<p><strong>14.</strong> Simplify: 1/2 of 48 &divide; 4 + 3 &times; 5 &minus; 7.</p>
<details><summary>Show answer</summary><p><strong>14.</strong> "Of" first: 24; then 24 &divide; 4 = 6; 6 + 15 &minus; 7 = 14.</p></details>

<p><strong>15.</strong> Find the HCF and LCM of the fractions 2/3, 4/9 and 8/15.</p>
<details><summary>Show answer</summary><p><strong>HCF 2/45, LCM 8/3.</strong> HCF = HCF(2, 4, 8) / LCM(3, 9, 15) = 2/45. LCM = LCM(2, 4, 8) / HCF(3, 9, 15) = 8/3.</p></details>

<h2>Common Mistakes</h2>
<ul>
<li><strong>Calling 1 a prime number.</strong> It has only one factor.</li>
<li><strong>Using HCF &times; LCM = product for three numbers.</strong> The rule works only for two.</li>
<li><strong>Mixing up HCF and LCM questions.</strong> "Greatest that divides" is HCF; "least that is divisible by" is LCM.</li>
<li><strong>Doing multiplication before division</strong> in 18 &divide; 3 &times; 2. They have equal priority; go left to right.</li>
<li><strong>Forgetting to convert units</strong> (metres to centimetres) before finding an HCF of lengths.</li>
</ul>

<h2>How to Practise</h2>
<p>Learn the squares up to 30 and cubes up to 15; they make factor and simplification questions much faster. Do twenty simplification questions a day against the clock for two weeks. Then move on to <a href="/content/guides/percentages-government-exams-practice/">percentages</a>, the next topic in our <a href="/content/preparation/ssc/study-plan/">week-by-week study plans</a>.</p>
""",
    },
    {
        'title': 'Average for SSC, Railway and Bank Exams: Formulas, Shortcuts and 15 Practice Questions',
        'slug': 'average-government-exams-practice',
        'category': 'preparation',
        'published_date': datetime.date(2026, 12, 20),
        'excerpt': 'Average questions on ages, marks, cricket scores, replacements and wrong entries appear in every SSC, railway and bank exam. Learn the shortcuts that avoid long sums, then try 15 practice questions with worked answers.',
        'meta_description': 'Average for SSC, railway and bank exams: sum formula, deviation method, replacement and wrong-entry shortcuts, weighted average and 15 solved questions.',
        'content': """<p>Averages are named in the maths syllabus of the SSC CGL, CHSL and GD exams and appear in every railway and bank paper, either as direct questions or inside data interpretation sets. Almost every average question can be solved with one idea: <strong>sum = average &times; number of items</strong>. This tutorial shows how to use that idea quickly for ages, marks, cricket scores, replacements and wrong entries, and ends with fifteen exam-style questions with worked answers.</p>

<h2>1. The Basic Formula</h2>
<p><strong>Average = sum of the items / number of items</strong>, so <strong>sum = average &times; number</strong>.</p>
<p>Most questions give you averages and ask for one missing value. Turn every average into a sum, add or subtract the sums, and only divide at the very end.</p>
<p><strong>Example:</strong> the average of 5 numbers is 40. When one number is removed, the average of the rest is 38. The removed number = 5 &times; 40 &minus; 4 &times; 38 = 200 &minus; 152 = 48.</p>

<h2>2. Shortcuts for Number Patterns</h2>
<ul>
<li><strong>Numbers in equal steps</strong> (consecutive numbers, consecutive even numbers, an arithmetic series): the average is the middle term, or the average of the first and last terms.</li>
<li><strong>First n natural numbers:</strong> average = (n + 1) / 2.</li>
<li><strong>First n even numbers:</strong> average = n + 1.</li>
<li><strong>First n odd numbers:</strong> average = n.</li>
</ul>
<p><strong>Example:</strong> the average of 12, 15, 18, 21 and 24 is the middle term, 18.</p>

<h2>3. The Deviation Method</h2>
<p>For a list of large numbers, guess an average close to them, find how far each number is above or below the guess, and correct the guess by the average of those differences.</p>
<p><strong>Example:</strong> 48, 52, 55, 45, 50. Guess 50. Differences: &minus;2, +2, +5, &minus;5, 0. Their total is 0, so the average is exactly 50.</p>

<h2>4. Someone Joins, Leaves or Is Replaced</h2>
<p>When a person joins a group, their value = new average &times; new number &minus; old average &times; old number.</p>
<p>When one person is <strong>replaced</strong>, the number stays the same, so:</p>
<p><strong>new person = person who left + (change in average &times; number in the group)</strong></p>
<p><strong>Example:</strong> the average weight of 8 people rises by 2.5 kg when a new person replaces one weighing 60 kg. The new person weighs 60 + 8 &times; 2.5 = 80 kg.</p>

<h2>5. Wrong Entries</h2>
<p>If a value was copied wrongly, the sum is off by (correct value &minus; wrong value). The average is off by that difference divided by the number of items.</p>
<p><strong>Example:</strong> the average of 20 numbers was found to be 45, but 64 was read as 46. The correct average is 45 + (64 &minus; 46) / 20 = 45 + 0.9 = 45.9.</p>

<h2>6. Weighted Average of Groups</h2>
<p>When two groups of different sizes are combined, you cannot simply average the two averages. Multiply each average by its group size, add, and divide by the total size.</p>
<p><strong>Example:</strong> 40 students average 60 marks and 60 students average 70. The combined average is (40 &times; 60 + 60 &times; 70) / 100 = 6,600 / 100 = 66.</p>

<h2>7. Average Speed</h2>
<p>Average speed is total distance / total time, not the average of the speeds. When equal distances are covered at speeds x and y, the average speed is <strong>2xy / (x + y)</strong>. Problems on speed are covered in the time and distance topic of our study plans.</p>

<h2>Practice Questions</h2>
<p>Try each one before opening the answer.</p>

<p><strong>1.</strong> Find the average of 12, 15, 18, 21 and 24.</p>
<details><summary>Show answer</summary><p><strong>18.</strong> The numbers go up in equal steps, so the average is the middle term.</p></details>

<p><strong>2.</strong> What is the average of the first 50 natural numbers?</p>
<details><summary>Show answer</summary><p><strong>25.5.</strong> (50 + 1) / 2.</p></details>

<p><strong>3.</strong> The average of 5 numbers is 40. If one number is removed, the average of the rest becomes 38. Find the removed number.</p>
<details><summary>Show answer</summary><p><strong>48.</strong> 200 &minus; 152.</p></details>

<p><strong>4.</strong> The average age of 30 students is 14 years. When the teacher's age is included, the average becomes 15 years. How old is the teacher?</p>
<details><summary>Show answer</summary><p><strong>45 years.</strong> 31 &times; 15 &minus; 30 &times; 14 = 465 &minus; 420.</p></details>

<p><strong>5.</strong> The average weight of 8 people increases by 2.5 kg when a new person comes in place of one who weighs 60 kg. Find the weight of the new person.</p>
<details><summary>Show answer</summary><p><strong>80 kg.</strong> 60 + 8 &times; 2.5.</p></details>

<p><strong>6.</strong> The average of 11 results is 50. The average of the first six is 49 and of the last six is 52. Find the sixth result.</p>
<details><summary>Show answer</summary><p><strong>56.</strong> The sixth result is counted in both groups: 6 &times; 49 + 6 &times; 52 &minus; 11 &times; 50 = 294 + 312 &minus; 550 = 56.</p></details>

<p><strong>7.</strong> Section A has 40 students with an average of 60 marks; section B has 60 students with an average of 70. Find the average of all 100 students.</p>
<details><summary>Show answer</summary><p><strong>66.</strong> (2,400 + 4,200) / 100.</p></details>

<p><strong>8.</strong> A batsman scores 87 runs in his 17th innings, which raises his average by 3. What is his average after the 17th innings?</p>
<details><summary>Show answer</summary><p><strong>39.</strong> If the old average is x, then 16x + 87 = 17(x + 3), so x = 36 and the new average is 39. Shortcut: 87 &minus; 17 &times; 3 = 36 was the old average.</p></details>

<p><strong>9.</strong> The average of 20 numbers is 45, but 64 was wrongly read as 46. Find the correct average.</p>
<details><summary>Show answer</summary><p><strong>45.9.</strong> 45 + 18 / 20.</p></details>

<p><strong>10.</strong> The average of three consecutive even numbers is 24. Find the largest.</p>
<details><summary>Show answer</summary><p><strong>26.</strong> The numbers are 22, 24 and 26.</p></details>

<p><strong>11.</strong> The average monthly income of A and B is &#8377;5,050, of B and C is &#8377;6,250, and of A and C is &#8377;5,200. Find A's income.</p>
<details><summary>Show answer</summary><p><strong>&#8377;4,000.</strong> A + B = 10,100, B + C = 12,500, A + C = 10,400. Adding gives 2(A + B + C) = 33,000, so A + B + C = 16,500 and A = 16,500 &minus; 12,500.</p></details>

<p><strong>12.</strong> The average of 7 consecutive numbers is 20. Find the largest of them.</p>
<details><summary>Show answer</summary><p><strong>23.</strong> 20 is the middle (4th) number, so the numbers are 17 to 23.</p></details>

<p><strong>13.</strong> A car goes from P to Q at 60 km/h and returns at 40 km/h. Find its average speed for the whole journey.</p>
<details><summary>Show answer</summary><p><strong>48 km/h.</strong> 2 &times; 60 &times; 40 / (60 + 40).</p></details>

<p><strong>14.</strong> At the time of their marriage, the average age of a husband and wife was 25 years. Five years later they have a child aged 3. What is the average age of the family now?</p>
<details><summary>Show answer</summary><p><strong>21 years.</strong> The couple's total was 50; five years later it is 60. With the child: 63 / 3 = 21.</p></details>

<p><strong>15.</strong> Use the deviation method to find the average of 48, 52, 55, 45 and 50.</p>
<details><summary>Show answer</summary><p><strong>50.</strong> Taking 50 as the guess, the differences &minus;2, +2, +5, &minus;5 and 0 add to 0.</p></details>

<h2>Common Mistakes</h2>
<ul>
<li><strong>Averaging two averages of groups of different sizes.</strong> Always weight by the group size.</li>
<li><strong>Averaging two speeds.</strong> For equal distances use 2xy / (x + y).</li>
<li><strong>Using the wrong count</strong> after someone joins or leaves. Write the old and new numbers down before you start.</li>
<li><strong>Forgetting to add the change in average for the whole group</strong> in replacement questions.</li>
</ul>

<h2>How to Practise</h2>
<p>Do ten average questions a day for a week, always turning averages into sums first. Average questions often appear alongside <a href="/content/guides/ratio-proportion-government-exams-practice/">ratio and proportion</a> and <a href="/content/guides/percentages-government-exams-practice/">percentages</a>, and inside data interpretation sets in bank exams. See our <a href="/content/preparation/">preparation pages</a> for week-by-week study plans for each exam.</p>
""",
    },
    {
        'title': 'Time, Speed and Distance for SSC, Railway and Bank Exams: Trains, Boats and 15 Practice Questions',
        'slug': 'time-speed-distance-government-exams-practice',
        'category': 'preparation',
        'published_date': datetime.date(2026, 12, 22),
        'excerpt': 'Time, speed and distance, including problems on trains and boats and streams, is in the syllabus of every SSC, railway, bank and CDS exam. Learn the formulas and the relative speed idea, then try 15 practice questions.',
        'meta_description': 'Time, speed and distance for SSC, railway and bank exams: unit conversion, average speed, relative speed, trains, boats and streams and 15 solved questions.',
        'content': """<p>Time and distance is named in the maths syllabus of SSC CGL, CHSL and GD, the railway exams and the CDS exam, and bank exams ask it through trains and boats. The whole topic rests on one formula, <strong>distance = speed &times; time</strong>, and one idea, <strong>relative speed</strong>. This tutorial covers unit conversion, average speed, relative speed, problems on trains and boats and streams, and ends with fifteen exam-style questions with worked answers. It uses <a href="/content/guides/ratio-proportion-government-exams-practice/">ratio and proportion</a> in several places, so revise that first if it feels slow.</p>

<h2>1. The Basic Formula and Units</h2>
<p><strong>Distance = Speed &times; Time</strong>, so Speed = Distance / Time and Time = Distance / Speed.</p>
<ul>
<li>To change km/h into m/s, multiply by <strong>5/18</strong>. 72 km/h = 72 &times; 5/18 = 20 m/s.</li>
<li>To change m/s into km/h, multiply by <strong>18/5</strong>. 15 m/s = 54 km/h.</li>
</ul>
<p>Always bring all quantities to the same units before you calculate. Train questions usually give speed in km/h and lengths in metres, so convert the speed to m/s.</p>

<h2>2. Speed and Time Are in Inverse Proportion</h2>
<p>For the same distance, if the speed ratio is 3 : 4, the time ratio is 4 : 3. Many questions become one-line ratio questions this way.</p>
<p><strong>Example:</strong> a person walking at 4 km/h is 10 minutes late, and at 5 km/h is 5 minutes early. The time difference is 15 minutes = 1/4 hour. So d/4 &minus; d/5 = 1/4, which gives d/20 = 1/4 and d = 5 km.</p>

<h2>3. Average Speed</h2>
<p><strong>Average speed = total distance / total time.</strong> It is not the average of the speeds.</p>
<ul>
<li>For two equal distances at speeds x and y: average speed = <strong>2xy / (x + y)</strong>.</li>
<li>For equal times at speeds x and y: average speed = (x + y) / 2.</li>
</ul>

<h2>4. Relative Speed</h2>
<ul>
<li>Two objects moving in <strong>opposite directions</strong>: relative speed = sum of their speeds.</li>
<li>Two objects moving in the <strong>same direction</strong>: relative speed = difference of their speeds.</li>
</ul>
<p>Use relative speed whenever one object chases, meets or overtakes another. The distance to close is the gap between them, and the time = gap / relative speed.</p>

<h2>5. Problems on Trains</h2>
<p>A train has length, so it must travel its own length to pass a point.</p>
<ul>
<li>Passing a pole, a person standing still or a signal: time = <strong>length of train / speed</strong>.</li>
<li>Passing a platform, bridge or tunnel: time = <strong>(length of train + length of platform) / speed</strong>.</li>
<li>Two trains passing each other: time = <strong>(sum of their lengths) / relative speed</strong>.</li>
<li>A train passing a person walking: use the relative speed of the train and the person, and the length of the train only.</li>
</ul>
<p><strong>Example:</strong> a train 200 m long at 72 km/h (20 m/s) crosses a 300 m platform in (200 + 300) / 20 = 25 seconds.</p>

<h2>6. Boats and Streams</h2>
<p>If a boat's speed in still water is u and the stream's speed is v:</p>
<ul>
<li><strong>Downstream</strong> (with the current) speed = u + v.</li>
<li><strong>Upstream</strong> (against the current) speed = u &minus; v.</li>
<li>So u = (downstream + upstream) / 2 and v = (downstream &minus; upstream) / 2.</li>
</ul>

<h2>Practice Questions</h2>
<p>Try each one before opening the answer.</p>

<p><strong>1.</strong> Convert 72 km/h into metres per second.</p>
<details><summary>Show answer</summary><p><strong>20 m/s.</strong> 72 &times; 5/18.</p></details>

<p><strong>2.</strong> A car covers 300 km in 5 hours. How long will it take to cover 420 km at the same speed?</p>
<details><summary>Show answer</summary><p><strong>7 hours.</strong> Speed 60 km/h; 420 / 60 = 7.</p></details>

<p><strong>3.</strong> Walking at 4 km/h, a student reaches school 10 minutes late; at 5 km/h, 5 minutes early. How far is the school?</p>
<details><summary>Show answer</summary><p><strong>5 km.</strong> d/4 &minus; d/5 = 15/60, so d/20 = 1/4.</p></details>

<p><strong>4.</strong> A bus travels for 2 hours at 50 km/h and then for 3 hours at 60 km/h. Find its average speed.</p>
<details><summary>Show answer</summary><p><strong>56 km/h.</strong> Distance 100 + 180 = 280 km in 5 hours.</p></details>

<p><strong>5.</strong> A train 150 m long runs at 54 km/h. How long does it take to pass a pole?</p>
<details><summary>Show answer</summary><p><strong>10 seconds.</strong> 54 km/h = 15 m/s; 150 / 15 = 10.</p></details>

<p><strong>6.</strong> A train 200 m long runs at 72 km/h. How long does it take to cross a platform 300 m long?</p>
<details><summary>Show answer</summary><p><strong>25 seconds.</strong> 500 m at 20 m/s.</p></details>

<p><strong>7.</strong> Two trains 120 m and 180 m long run in opposite directions at 50 km/h and 40 km/h. How long do they take to cross each other?</p>
<details><summary>Show answer</summary><p><strong>12 seconds.</strong> Relative speed 90 km/h = 25 m/s; 300 / 25 = 12.</p></details>

<p><strong>8.</strong> A train 240 m long at 60 km/h overtakes a man walking at 6 km/h in the same direction. How long does it take to pass him?</p>
<details><summary>Show answer</summary><p><strong>16 seconds.</strong> Relative speed 54 km/h = 15 m/s; 240 / 15 = 16.</p></details>

<p><strong>9.</strong> A train passes a pole in 15 seconds and a platform 100 m long in 25 seconds. Find the length of the train.</p>
<details><summary>Show answer</summary><p><strong>150 m.</strong> L/15 = (L + 100)/25, so 25L = 15L + 1,500 and L = 150. (Its speed is 10 m/s, or 36 km/h.)</p></details>

<p><strong>10.</strong> A boat's speed in still water is 10 km/h and the stream flows at 2 km/h. How long does it take to go 36 km downstream?</p>
<details><summary>Show answer</summary><p><strong>3 hours.</strong> Downstream speed 12 km/h.</p></details>

<p><strong>11.</strong> A boat goes downstream at 16 km/h and upstream at 10 km/h. Find the speed of the boat in still water and of the stream.</p>
<details><summary>Show answer</summary><p><strong>Boat 13 km/h, stream 3 km/h.</strong> (16 + 10)/2 and (16 &minus; 10)/2.</p></details>

<p><strong>12.</strong> A boat goes 30 km downstream in 2 hours and returns in 3 hours. Find the speed of the boat in still water and of the stream.</p>
<details><summary>Show answer</summary><p><strong>Boat 12.5 km/h, stream 2.5 km/h.</strong> Downstream 15 km/h, upstream 10 km/h.</p></details>

<p><strong>13.</strong> A thief runs away at 8 km/h. A policeman starts chasing him 15 minutes later at 10 km/h. How long after starting will the policeman catch him?</p>
<details><summary>Show answer</summary><p><strong>1 hour.</strong> The thief's lead is 8 &times; 1/4 = 2 km; the gap closes at 10 &minus; 8 = 2 km/h.</p></details>

<p><strong>14.</strong> The speeds of A and B are in the ratio 3 : 4. A takes 20 minutes more than B to cover a distance. How long does B take?</p>
<details><summary>Show answer</summary><p><strong>60 minutes.</strong> Times are in the ratio 4 : 3; the difference of 1 part is 20 minutes, so B takes 3 parts.</p></details>

<p><strong>15.</strong> A man rows to a place 48 km away and back in 14 hours. He can row 4 km downstream in the same time as 3 km upstream. Find the speed of the stream.</p>
<details><summary>Show answer</summary><p><strong>1 km/h.</strong> Downstream and upstream speeds are 4k and 3k. 48/4k + 48/3k = 28/k = 14, so k = 2: downstream 8 km/h, upstream 6 km/h, stream (8 &minus; 6)/2 = 1 km/h.</p></details>

<h2>Common Mistakes</h2>
<ul>
<li><strong>Mixing km/h and metres.</strong> Convert the speed to m/s whenever lengths are in metres.</li>
<li><strong>Leaving out the train's own length</strong> when it crosses a platform or another train.</li>
<li><strong>Adding speeds for the same direction.</strong> Same direction means subtract; opposite means add.</li>
<li><strong>Averaging two speeds directly.</strong> Use total distance / total time.</li>
<li><strong>Swapping downstream and upstream.</strong> Downstream is faster: the current helps.</li>
</ul>

<h2>How to Practise</h2>
<p>Learn the 5/18 conversions of common speeds (36, 54, 72 and 90 km/h are 10, 15, 20 and 25 m/s) so that train questions take seconds. Do ten questions a day, mixing trains, boats and chase questions so that you learn to recognise each type. Our <a href="/content/guides/time-and-work-government-exams-practice/">time and work tutorial</a> uses the same rate idea, and our <a href="/content/preparation/railway/study-plan/">railway study plan</a> shows where this topic fits week by week.</p>
""",
    },
    {
        'title': 'Mixture and Alligation for SSC and Bank Exams: The Alligation Rule, Replacement and 15 Practice Questions',
        'slug': 'mixture-alligation-government-exams-practice',
        'category': 'preparation',
        'published_date': datetime.date(2026, 12, 24),
        'excerpt': 'Mixture and alligation questions on rice, milk and water, solutions, alloys and replacement appear in SSC and bank exams. Learn the alligation rule that solves them in one line, then try 15 practice questions with worked answers.',
        'meta_description': 'Mixture and alligation for SSC and bank exams: the alligation rule, milk and water, replacement formula, alloys and 15 practice questions with worked answers.',
        'content': """<p>Mixture and alligation is named in the SSC CGL and CHSL maths syllabus and is a regular part of bank exam arithmetic. The questions look different (rice of two prices, milk and water, alcohol solutions, alloys, even money lent at two rates), but they all use one tool, the <strong>alligation rule</strong>. Once you see it, most questions take a single line. This tutorial explains the rule, the replacement formula and the common question types, and ends with fifteen exam-style questions with worked answers. It builds on our <a href="/content/guides/average-government-exams-practice/">average</a> and <a href="/content/guides/ratio-proportion-government-exams-practice/">ratio</a> tutorials.</p>

<h2>1. A Mixture Is a Weighted Average</h2>
<p>If 2 kg of rice at &#8377;40 is mixed with 1 kg at &#8377;55, the mixture costs (2 &times; 40 + 1 &times; 55) / 3 = &#8377;45 a kg. The mixture price always lies <strong>between</strong> the two prices, and it is closer to the price of the larger quantity. Alligation simply runs this calculation backwards: given the mean, it finds the ratio.</p>

<h2>2. The Alligation Rule</h2>
<p>When two things with values c (cheaper) and d (dearer) are mixed to get a mean value m:</p>
<p><strong>quantity of cheaper : quantity of dearer = (d &minus; m) : (m &minus; c)</strong></p>
<p>Write it as a cross: put c and d on top, m in the middle, and subtract diagonally. For rice at &#8377;40 and &#8377;55 with a mean of &#8377;45: (55 &minus; 45) : (45 &minus; 40) = 10 : 5 = 2 : 1.</p>
<p>The "value" can be anything that averages: price per kg, percentage of milk, percentage of alcohol, rate of interest, profit percent or even average marks of two groups.</p>

<h2>3. Water Has a Price of Zero</h2>
<p>When water is mixed with milk, treat water as costing &#8377;0. To make milk at &#8377;60 a litre into a mixture worth &#8377;50: water : milk = (60 &minus; 50) : (50 &minus; 0) = 10 : 50 = 1 : 5.</p>
<p>The same idea solves the dishonest milkman: if he adds water and sells the mixture at the cost price of milk, his profit percent equals water as a percentage of milk. A 20% gain means 20 litres of water for every 100 litres of milk, a ratio of 1 : 5.</p>

<h2>4. Changing a Ratio by Adding One Part</h2>
<p>When only one item is added (only water, only zinc), the other item stays fixed. Work out its quantity and build the new ratio around it.</p>
<p><strong>Example:</strong> 20 litres of milk and water are in the ratio 3 : 1, so there are 15 litres of milk and 5 of water. For a ratio of 3 : 2, 15 litres of milk needs 10 litres of water, so add 5 litres.</p>

<h2>5. Mixing Two Mixtures</h2>
<p>Convert each mixture into the <strong>fraction of one ingredient</strong>, then use alligation on those fractions. Milk : water of 3 : 2 is 3/5 milk; 7 : 3 is 7/10 milk.</p>

<h2>6. Repeated Replacement</h2>
<p>A container holds V litres of pure liquid. Each time, x litres are taken out and replaced with water. After n such operations:</p>
<p><strong>pure liquid left = V &times; (1 &minus; x/V)<sup>n</sup></strong></p>
<p><strong>Example:</strong> 40 litres of milk; 4 litres are replaced with water twice. Milk left = 40 &times; (36/40)<sup>2</sup> = 40 &times; 0.81 = 32.4 litres.</p>

<h2>Practice Questions</h2>
<p>Try each one before opening the answer.</p>

<p><strong>1.</strong> In what ratio must rice at &#8377;40 a kg be mixed with rice at &#8377;55 a kg to get a mixture worth &#8377;45 a kg?</p>
<details><summary>Show answer</summary><p><strong>2 : 1.</strong> (55 &minus; 45) : (45 &minus; 40) = 10 : 5.</p></details>

<p><strong>2.</strong> In what ratio should water be mixed with milk costing &#8377;60 a litre so that the mixture is worth &#8377;50 a litre?</p>
<details><summary>Show answer</summary><p><strong>1 : 5 (water : milk).</strong> Water costs 0: (60 &minus; 50) : (50 &minus; 0).</p></details>

<p><strong>3.</strong> 20 litres of a mixture has milk and water in the ratio 3 : 1. How much water must be added to make the ratio 3 : 2?</p>
<details><summary>Show answer</summary><p><strong>5 litres.</strong> Milk 15, water 5; the new ratio needs 10 litres of water.</p></details>

<p><strong>4.</strong> Two vessels contain milk and water in the ratios 3 : 2 and 7 : 3. Equal quantities are mixed. What is the ratio of milk to water in the new mixture?</p>
<details><summary>Show answer</summary><p><strong>13 : 7.</strong> Milk fractions are 0.6 and 0.7; equal quantities average to 0.65, which is 13/20 milk.</p></details>

<p><strong>5.</strong> In what ratio should the same two mixtures (3 : 2 and 7 : 3) be mixed to get milk and water in the ratio 2 : 1?</p>
<details><summary>Show answer</summary><p><strong>1 : 2.</strong> Milk fractions 3/5, 7/10 and target 2/3. (7/10 &minus; 2/3) : (2/3 &minus; 3/5) = 1/30 : 1/15 = 1 : 2.</p></details>

<p><strong>6.</strong> A container has 40 litres of milk. 4 litres are taken out and replaced with water, and this is done once more. How much milk is left?</p>
<details><summary>Show answer</summary><p><strong>32.4 litres.</strong> 40 &times; (0.9)<sup>2</sup>.</p></details>

<p><strong>7.</strong> From 80 litres of milk, 8 litres are replaced with water three times. How much milk remains?</p>
<details><summary>Show answer</summary><p><strong>58.32 litres.</strong> 80 &times; (0.9)<sup>3</sup> = 80 &times; 0.729.</p></details>

<p><strong>8.</strong> Tea at &#8377;120 a kg and &#8377;180 a kg is mixed in the ratio 2 : 3. What is the price of the mixture?</p>
<details><summary>Show answer</summary><p><strong>&#8377;156 a kg.</strong> (2 &times; 120 + 3 &times; 180) / 5 = 780 / 5.</p></details>

<p><strong>9.</strong> A milkman adds water to milk and sells the mixture at the cost price of milk, gaining 20%. Find the ratio of water to milk.</p>
<details><summary>Show answer</summary><p><strong>1 : 5.</strong> The gain comes only from the water: 20 litres for every 100 litres of milk.</p></details>

<p><strong>10.</strong> 60 kg of an alloy has copper and zinc in the ratio 2 : 1. How much zinc must be added to make the ratio 1 : 1?</p>
<details><summary>Show answer</summary><p><strong>20 kg.</strong> Copper 40 kg, zinc 20 kg; zinc must also be 40 kg.</p></details>

<p><strong>11.</strong> A trader sells 50 kg of sugar, part at 8% profit and the rest at 18% profit, making 14% overall. How much did he sell at 18%?</p>
<details><summary>Show answer</summary><p><strong>30 kg.</strong> (18 &minus; 14) : (14 &minus; 8) = 4 : 6 = 2 : 3 for the 8% and 18% parts, so 3/5 of 50 kg.</p></details>

<p><strong>12.</strong> The average weight of a class is 50 kg. The boys average 54 kg and the girls 44 kg. Find the ratio of boys to girls.</p>
<details><summary>Show answer</summary><p><strong>3 : 2.</strong> Boys : girls = (50 &minus; 44) : (54 &minus; 50) = 6 : 4.</p></details>

<p><strong>13.</strong> 30 litres of a solution contains 20% alcohol. How much pure alcohol must be added to make it 40% alcohol?</p>
<details><summary>Show answer</summary><p><strong>10 litres.</strong> Alcohol is 6 litres. (6 + x) / (30 + x) = 0.4 gives 0.6x = 6.</p></details>

<p><strong>14.</strong> &#8377;3,000 is lent partly at 5% and partly at 8% simple interest. The total interest for one year is &#8377;195. How much is lent at each rate?</p>
<details><summary>Show answer</summary><p><strong>&#8377;1,500 at each rate.</strong> The overall rate is 195/3000 = 6.5%. (8 &minus; 6.5) : (6.5 &minus; 5) = 1 : 1.</p></details>

<p><strong>15.</strong> A jar of liquid with 40% alcohol has part of it replaced by a liquid with 19% alcohol, and the strength becomes 26%. What fraction of the jar was replaced?</p>
<details><summary>Show answer</summary><p><strong>2/3.</strong> 40% part : 19% part = (26 &minus; 19) : (40 &minus; 26) = 7 : 14 = 1 : 2, so the 19% liquid makes up 2/3 of the jar.</p></details>

<h2>Common Mistakes</h2>
<ul>
<li><strong>Putting the differences on the wrong side.</strong> The cheaper item's share is (dearer &minus; mean), the difference on the opposite side of the cross.</li>
<li><strong>Using ratios directly instead of fractions</strong> when mixing two mixtures. Convert 3 : 2 into 3/5 first.</li>
<li><strong>Changing both items</strong> when only one is added. The other quantity stays fixed.</li>
<li><strong>Using the replacement formula when the liquid is not pure</strong> at the start. Apply it to the pure part only.</li>
</ul>

<h2>How to Practise</h2>
<p>Draw the alligation cross on every question for a week, even simple ones, so that it becomes automatic. Then practise recognising alligation in disguise: interest at two rates, profit at two rates, and average marks of two groups. Mixture questions often sit alongside <a href="/content/guides/profit-loss-discount-government-exams-practice/">profit and loss</a> in the same section of the paper.</p>
""",
    },
    {
        'title': 'Mensuration for SSC, Railway and Police Exams: 2D and 3D Formulas with 15 Practice Questions',
        'slug': 'mensuration-2d-3d-government-exams-practice',
        'category': 'preparation',
        'published_date': datetime.date(2026, 12, 26),
        'excerpt': 'Mensuration is in the maths syllabus of SSC CGL, CHSL and GD, the railway exams and the CDS exam. Learn the area, surface area and volume formulas for 2D and 3D figures, then try 15 practice questions with worked answers.',
        'meta_description': 'Mensuration for SSC, railway, police and CDS exams: area, perimeter, surface area and volume formulas for 2D and 3D figures and 15 solved practice questions.',
        'content': """<p>Mensuration is the measurement of figures: lengths, areas and volumes. The SSC CGL and CHSL notices list triangles, quadrilaterals, regular polygons, circles, prisms, cones, cylinders, spheres, hemispheres, cuboids and pyramids; the SSC GD and railway notices list mensuration; and the CDS notice lists areas, the field book and the surface area and volume of cuboids, cones, cylinders and spheres. The questions are mostly direct use of a formula, so learning the formulas well is the whole game. This tutorial lists them with examples and ends with fifteen exam-style questions with worked answers. Unless stated otherwise, take &pi; = 22/7.</p>

<h2>1. Plane Figures (2D)</h2>
<ul>
<li><strong>Rectangle</strong> (length l, breadth b): area = lb; perimeter = 2(l + b); diagonal = &radic;(l<sup>2</sup> + b<sup>2</sup>).</li>
<li><strong>Square</strong> (side a): area = a<sup>2</sup>; perimeter = 4a; diagonal = a&radic;2; area = (diagonal)<sup>2</sup> / 2.</li>
<li><strong>Triangle:</strong> area = &frac12; &times; base &times; height. With sides a, b, c and s = (a + b + c)/2, <strong>Heron's formula</strong> gives area = &radic;[s(s &minus; a)(s &minus; b)(s &minus; c)].</li>
<li><strong>Equilateral triangle</strong> (side a): area = (&radic;3/4)a<sup>2</sup>; height = (&radic;3/2)a.</li>
<li><strong>Parallelogram:</strong> area = base &times; height.</li>
<li><strong>Rhombus</strong> (diagonals d<sub>1</sub>, d<sub>2</sub>): area = &frac12;d<sub>1</sub>d<sub>2</sub>. The diagonals bisect each other at right angles, so side = &radic;[(d<sub>1</sub>/2)<sup>2</sup> + (d<sub>2</sub>/2)<sup>2</sup>].</li>
<li><strong>Trapezium</strong> (parallel sides a, b, height h): area = &frac12;(a + b)h.</li>
<li><strong>Circle</strong> (radius r): area = &pi;r<sup>2</sup>; circumference = 2&pi;r. A <strong>sector</strong> of angle &theta; has area (&theta;/360) &times; &pi;r<sup>2</sup> and arc length (&theta;/360) &times; 2&pi;r.</li>
</ul>

<h2>2. Paths and Borders</h2>
<p>For a path of width w running <strong>outside</strong> a rectangle l &times; b, the outer rectangle is (l + 2w) &times; (b + 2w), and the path's area is outer area &minus; inner area. For a path inside, subtract 2w instead.</p>

<h2>3. Solid Figures (3D)</h2>
<ul>
<li><strong>Cuboid</strong> (l, b, h): volume = lbh; total surface area = 2(lb + bh + hl); diagonal = &radic;(l<sup>2</sup> + b<sup>2</sup> + h<sup>2</sup>).</li>
<li><strong>Cube</strong> (side a): volume = a<sup>3</sup>; total surface area = 6a<sup>2</sup>; diagonal = a&radic;3.</li>
<li><strong>Right circular cylinder</strong> (r, h): volume = &pi;r<sup>2</sup>h; curved surface = 2&pi;rh; total surface = 2&pi;r(r + h).</li>
<li><strong>Right circular cone</strong> (r, h, slant height l = &radic;(r<sup>2</sup> + h<sup>2</sup>)): volume = &#8531;&pi;r<sup>2</sup>h; curved surface = &pi;rl; total surface = &pi;r(l + r).</li>
<li><strong>Sphere</strong> (r): volume = &#8532;&pi;r<sup>3</sup>; surface area = 4&pi;r<sup>2</sup>.</li>
<li><strong>Hemisphere</strong> (r): volume = &#8532;&pi;r<sup>3</sup>; curved surface = 2&pi;r<sup>2</sup>; total surface = 3&pi;r<sup>2</sup>.</li>
<li><strong>Right prism:</strong> volume = area of base &times; height. <strong>Pyramid:</strong> volume = &#8531; &times; area of base &times; height.</li>
</ul>
<p>A cone has one third of the volume of a cylinder with the same base and height.</p>

<h2>4. Melting and Recasting</h2>
<p>When a solid is melted and made into another shape, the <strong>volume stays the same</strong>. Set the two volume formulas equal; &pi; usually cancels.</p>

<h2>5. Percentage Changes</h2>
<p>Area depends on two lengths and volume on three. If every length of a figure is multiplied by k, its area is multiplied by k<sup>2</sup> and its volume by k<sup>3</sup>: doubling the radius of a sphere makes its volume 8 times as large. If the length of a rectangle goes up 20% and the breadth down 10%, the area becomes 1.2 &times; 0.9 = 1.08 times, an increase of 8%. Our <a href="/content/guides/percentages-government-exams-practice/">percentages tutorial</a> explains successive changes like this.</p>

<h2>Practice Questions</h2>
<p>Try each one before opening the answer. Take &pi; = 22/7.</p>

<p><strong>1.</strong> A rectangle is 24 cm long and 10 cm wide. Find its diagonal.</p>
<details><summary>Show answer</summary><p><strong>26 cm.</strong> &radic;(576 + 100) = &radic;676.</p></details>

<p><strong>2.</strong> Find the area of a triangle with sides 13 cm, 14 cm and 15 cm.</p>
<details><summary>Show answer</summary><p><strong>84 cm<sup>2</sup>.</strong> s = 21; &radic;(21 &times; 8 &times; 7 &times; 6) = &radic;7,056 = 84.</p></details>

<p><strong>3.</strong> Find the area of an equilateral triangle of side 12 cm.</p>
<details><summary>Show answer</summary><p><strong>36&radic;3 cm<sup>2</sup>.</strong> (&radic;3/4) &times; 144.</p></details>

<p><strong>4.</strong> The diagonals of a rhombus are 16 cm and 12 cm. Find its area and side.</p>
<details><summary>Show answer</summary><p><strong>Area 96 cm<sup>2</sup>, side 10 cm.</strong> &frac12; &times; 16 &times; 12 = 96; side = &radic;(8<sup>2</sup> + 6<sup>2</sup>).</p></details>

<p><strong>5.</strong> The circumference of a circle is 44 cm. Find its area.</p>
<details><summary>Show answer</summary><p><strong>154 cm<sup>2</sup>.</strong> 2&pi;r = 44 gives r = 7; &pi;r<sup>2</sup> = 22/7 &times; 49.</p></details>

<p><strong>6.</strong> Find the area of a sector of a circle of radius 14 cm with an angle of 90&deg;.</p>
<details><summary>Show answer</summary><p><strong>154 cm<sup>2</sup>.</strong> The whole circle is 22/7 &times; 196 = 616; a quarter is 154.</p></details>

<p><strong>7.</strong> A park is 60 m by 40 m. A path 2.5 m wide runs around it on the outside. Find the area of the path.</p>
<details><summary>Show answer</summary><p><strong>525 m<sup>2</sup>.</strong> Outer rectangle 65 &times; 45 = 2,925; minus 2,400.</p></details>

<p><strong>8.</strong> The length of a rectangle is increased by 20% and its breadth decreased by 10%. What is the change in its area?</p>
<details><summary>Show answer</summary><p><strong>8% increase.</strong> 1.2 &times; 0.9 = 1.08.</p></details>

<p><strong>9.</strong> Find the volume and total surface area of a cuboid 12 cm &times; 8 cm &times; 6 cm.</p>
<details><summary>Show answer</summary><p><strong>Volume 576 cm<sup>3</sup>, surface area 432 cm<sup>2</sup>.</strong> 2(96 + 48 + 72) = 432.</p></details>

<p><strong>10.</strong> The volume of a cube is 343 cm<sup>3</sup>. Find its total surface area.</p>
<details><summary>Show answer</summary><p><strong>294 cm<sup>2</sup>.</strong> Side 7 cm; 6 &times; 49.</p></details>

<p><strong>11.</strong> A cylinder has radius 7 cm and height 10 cm. Find its volume and curved surface area.</p>
<details><summary>Show answer</summary><p><strong>Volume 1,540 cm<sup>3</sup>, curved surface 440 cm<sup>2</sup>.</strong> 22/7 &times; 49 &times; 10 and 2 &times; 22/7 &times; 7 &times; 10.</p></details>

<p><strong>12.</strong> A cone has radius 6 cm and height 8 cm. Find its slant height, curved surface area and volume in terms of &pi;.</p>
<details><summary>Show answer</summary><p><strong>Slant 10 cm, curved surface 60&pi; cm<sup>2</sup>, volume 96&pi; cm<sup>3</sup>.</strong> l = &radic;(36 + 64); &pi; &times; 6 &times; 10; &#8531; &times; &pi; &times; 36 &times; 8.</p></details>

<p><strong>13.</strong> Find the volume and surface area of a sphere of radius 21 cm.</p>
<details><summary>Show answer</summary><p><strong>Volume 38,808 cm<sup>3</sup>, surface area 5,544 cm<sup>2</sup>.</strong> &#8532; &times; 22/7 &times; 9,261 and 4 &times; 22/7 &times; 441.</p></details>

<p><strong>14.</strong> Find the total surface area of a solid hemisphere of radius 7 cm.</p>
<details><summary>Show answer</summary><p><strong>462 cm<sup>2</sup>.</strong> 3&pi;r<sup>2</sup> = 3 &times; 154.</p></details>

<p><strong>15.</strong> A metal sphere of radius 6 cm is melted and recast into a cylinder of radius 4 cm. Find the height of the cylinder.</p>
<details><summary>Show answer</summary><p><strong>18 cm.</strong> &#8532;&pi; &times; 216 = &pi; &times; 16 &times; h, so 288 = 16h.</p></details>

<h2>Common Mistakes</h2>
<ul>
<li><strong>Using height instead of slant height</strong> for the curved surface of a cone.</li>
<li><strong>Forgetting the flat face</strong> of a solid hemisphere (total surface is 3&pi;r<sup>2</sup>, not 2&pi;r<sup>2</sup>).</li>
<li><strong>Mixing units.</strong> Convert metres and centimetres to one unit before you start; 1 m<sup>3</sup> = 1,000 litres.</li>
<li><strong>Using diameter for radius.</strong> Read whether the question gives the radius or the diameter.</li>
<li><strong>Treating a percentage change in length as the same change in area.</strong> Area changes by the square of the factor.</li>
</ul>

<h2>How to Practise</h2>
<p>Write all the formulas in this tutorial on one page and read it every day for two weeks. Practise with &pi; = 22/7 and radii that are multiples of 7, because exam questions usually use them. Recasting questions combine two formulas, so do a few every day once the single-formula questions are easy.</p>
""",
    },
    {
        'title': 'Algebra for SSC and CDS Exams: Identities, Equations, Surds and 15 Practice Questions',
        'slug': 'algebra-identities-government-exams-practice',
        'category': 'preparation',
        'published_date': datetime.date(2026, 12, 28),
        'excerpt': 'Algebra questions in SSC, railway and CDS exams use a small set of identities, the x + 1/x shortcuts, linear and quadratic equations and surds. Learn them with examples, then try 15 practice questions with worked answers.',
        'meta_description': 'Algebra for SSC, railway and CDS exams: identities, x + 1/x shortcuts, a+b+c = 0 rule, linear and quadratic equations, surds and 15 solved questions.',
        'content': """<p>The SSC CGL and CHSL notices list "basic algebraic identities of school algebra, elementary surds and graphs of linear equations"; the railway notices list elementary algebra; and the CDS notice lists polynomials, factors, quadratic equations, simultaneous linear equations and laws of indices. The good news is that SSC algebra questions repeat a small set of patterns. Learn the identities and the shortcuts below and most questions take under a minute. This tutorial ends with fifteen exam-style questions with worked answers.</p>

<h2>1. The Identities to Learn by Heart</h2>
<ul>
<li>(a + b)<sup>2</sup> = a<sup>2</sup> + 2ab + b<sup>2</sup></li>
<li>(a &minus; b)<sup>2</sup> = a<sup>2</sup> &minus; 2ab + b<sup>2</sup></li>
<li>a<sup>2</sup> &minus; b<sup>2</sup> = (a + b)(a &minus; b)</li>
<li>(a + b)<sup>2</sup> &minus; (a &minus; b)<sup>2</sup> = 4ab</li>
<li>(a + b)<sup>3</sup> = a<sup>3</sup> + b<sup>3</sup> + 3ab(a + b)</li>
<li>(a &minus; b)<sup>3</sup> = a<sup>3</sup> &minus; b<sup>3</sup> &minus; 3ab(a &minus; b)</li>
<li>a<sup>3</sup> + b<sup>3</sup> = (a + b)(a<sup>2</sup> &minus; ab + b<sup>2</sup>)</li>
<li>a<sup>3</sup> &minus; b<sup>3</sup> = (a &minus; b)(a<sup>2</sup> + ab + b<sup>2</sup>)</li>
<li>a<sup>3</sup> + b<sup>3</sup> + c<sup>3</sup> &minus; 3abc = (a + b + c)(a<sup>2</sup> + b<sup>2</sup> + c<sup>2</sup> &minus; ab &minus; bc &minus; ca)</li>
</ul>
<p>The last one gives a favourite exam rule: <strong>if a + b + c = 0, then a<sup>3</sup> + b<sup>3</sup> + c<sup>3</sup> = 3abc.</strong></p>
<p>Identities also make mental arithmetic fast: 98<sup>2</sup> = (100 &minus; 2)<sup>2</sup> = 10,000 &minus; 400 + 4 = 9,604, and 105 &times; 95 = 100<sup>2</sup> &minus; 5<sup>2</sup> = 9,975.</p>

<h2>2. The x + 1/x Shortcuts</h2>
<p>If x + 1/x = k, then:</p>
<ul>
<li>x<sup>2</sup> + 1/x<sup>2</sup> = k<sup>2</sup> &minus; 2</li>
<li>x<sup>3</sup> + 1/x<sup>3</sup> = k<sup>3</sup> &minus; 3k</li>
</ul>
<p>If x &minus; 1/x = k, then x<sup>2</sup> + 1/x<sup>2</sup> = k<sup>2</sup> + 2 and x<sup>3</sup> &minus; 1/x<sup>3</sup> = k<sup>3</sup> + 3k.</p>

<h2>3. The Value-Putting Trick</h2>
<p>When a question says "if a + b + c = 0, find ..." or gives a condition with many possible values, pick simple numbers that satisfy the condition (a = 1, b = 1, c = &minus;2) and test the options. This is often faster than algebra in an objective exam, but check that your numbers do not make any denominator zero.</p>

<h2>4. Linear Equations</h2>
<p>For one variable, collect the x terms on one side and the numbers on the other. For two equations in two variables, use substitution or elimination.</p>
<p>The <strong>graph</strong> of ax + by = c is a straight line. It cuts the x-axis at x = c/a (put y = 0) and the y-axis at y = c/b (put x = 0). The triangle it forms with the two axes has area &frac12; &times; (x-intercept) &times; (y-intercept).</p>

<h2>5. Quadratic Equations</h2>
<p>For ax<sup>2</sup> + bx + c = 0, the sum of the roots is <strong>&minus;b/a</strong> and the product is <strong>c/a</strong>. To solve, split the middle term: x<sup>2</sup> &minus; 7x + 12 = (x &minus; 3)(x &minus; 4), so x = 3 or 4. The roots are real when b<sup>2</sup> &minus; 4ac &ge; 0.</p>

<h2>6. Indices and Surds</h2>
<ul>
<li>a<sup>m</sup> &times; a<sup>n</sup> = a<sup>m+n</sup>; a<sup>m</sup> / a<sup>n</sup> = a<sup>m&minus;n</sup>; (a<sup>m</sup>)<sup>n</sup> = a<sup>mn</sup>; a<sup>0</sup> = 1; a<sup>&minus;n</sup> = 1/a<sup>n</sup>.</li>
<li>To solve 2<sup>x+3</sup> = 32, write both sides with the same base: 2<sup>x+3</sup> = 2<sup>5</sup>, so x = 2.</li>
<li>To <strong>rationalise</strong> 1/(&radic;a &minus; &radic;b), multiply top and bottom by (&radic;a + &radic;b): the bottom becomes a &minus; b.</li>
</ul>

<h2>Practice Questions</h2>
<p>Try each one before opening the answer.</p>

<p><strong>1.</strong> If a + b = 10 and ab = 21, find a<sup>2</sup> + b<sup>2</sup>.</p>
<details><summary>Show answer</summary><p><strong>58.</strong> (a + b)<sup>2</sup> &minus; 2ab = 100 &minus; 42.</p></details>

<p><strong>2.</strong> If a &minus; b = 4 and ab = 12, find a + b (a and b positive).</p>
<details><summary>Show answer</summary><p><strong>8.</strong> (a + b)<sup>2</sup> = (a &minus; b)<sup>2</sup> + 4ab = 16 + 48 = 64.</p></details>

<p><strong>3.</strong> If a + b = 5 and ab = 6, find a<sup>3</sup> + b<sup>3</sup>.</p>
<details><summary>Show answer</summary><p><strong>35.</strong> (a + b)<sup>3</sup> &minus; 3ab(a + b) = 125 &minus; 90. (Check: a = 2, b = 3 gives 8 + 27.)</p></details>

<p><strong>4.</strong> If x + 1/x = 4, find x<sup>2</sup> + 1/x<sup>2</sup>.</p>
<details><summary>Show answer</summary><p><strong>14.</strong> 4<sup>2</sup> &minus; 2.</p></details>

<p><strong>5.</strong> If x + 1/x = 3, find x<sup>3</sup> + 1/x<sup>3</sup>.</p>
<details><summary>Show answer</summary><p><strong>18.</strong> 27 &minus; 9.</p></details>

<p><strong>6.</strong> If x &minus; 1/x = 5, find x<sup>2</sup> + 1/x<sup>2</sup>.</p>
<details><summary>Show answer</summary><p><strong>27.</strong> 25 + 2.</p></details>

<p><strong>7.</strong> If a + b + c = 0, find (a<sup>3</sup> + b<sup>3</sup> + c<sup>3</sup>) / abc.</p>
<details><summary>Show answer</summary><p><strong>3.</strong> a<sup>3</sup> + b<sup>3</sup> + c<sup>3</sup> = 3abc. (Check with 1, 1, &minus;2: 1 + 1 &minus; 8 = &minus;6, and abc = &minus;2.)</p></details>

<p><strong>8.</strong> Simplify (0.75<sup>3</sup> &minus; 0.25<sup>3</sup>) / (0.75<sup>2</sup> + 0.75 &times; 0.25 + 0.25<sup>2</sup>).</p>
<details><summary>Show answer</summary><p><strong>0.5.</strong> This is (a<sup>3</sup> &minus; b<sup>3</sup>) / (a<sup>2</sup> + ab + b<sup>2</sup>) = a &minus; b.</p></details>

<p><strong>9.</strong> Find 98<sup>2</sup> using an identity.</p>
<details><summary>Show answer</summary><p><strong>9,604.</strong> (100 &minus; 2)<sup>2</sup> = 10,000 &minus; 400 + 4.</p></details>

<p><strong>10.</strong> Solve 3x &minus; 7 = 2x + 5.</p>
<details><summary>Show answer</summary><p><strong>x = 12.</strong></p></details>

<p><strong>11.</strong> Solve 2x + 3y = 12 and x &minus; y = 1.</p>
<details><summary>Show answer</summary><p><strong>x = 3, y = 2.</strong> x = 1 + y, so 2 + 5y = 12.</p></details>

<p><strong>12.</strong> Find the area of the triangle formed by the line 3x + 4y = 12 and the two axes.</p>
<details><summary>Show answer</summary><p><strong>6 square units.</strong> Intercepts x = 4 and y = 3; &frac12; &times; 4 &times; 3.</p></details>

<p><strong>13.</strong> Find the roots of x<sup>2</sup> &minus; 7x + 12 = 0, and their sum and product.</p>
<details><summary>Show answer</summary><p><strong>Roots 3 and 4; sum 7, product 12.</strong> Sum = &minus;(&minus;7)/1, product = 12/1.</p></details>

<p><strong>14.</strong> Rationalise 1/(&radic;5 &minus; &radic;3).</p>
<details><summary>Show answer</summary><p><strong>(&radic;5 + &radic;3)/2.</strong> Multiplying by (&radic;5 + &radic;3) makes the bottom 5 &minus; 3 = 2.</p></details>

<p><strong>15.</strong> If 2<sup>x+3</sup> = 32, find x.</p>
<details><summary>Show answer</summary><p><strong>x = 2.</strong> 32 = 2<sup>5</sup>, so x + 3 = 5.</p></details>

<h2>Common Mistakes</h2>
<ul>
<li><strong>Writing (a + b)<sup>2</sup> = a<sup>2</sup> + b<sup>2</sup>.</strong> The 2ab term is the most common thing students lose.</li>
<li><strong>Mixing up the signs</strong> in x + 1/x and x &minus; 1/x shortcuts (&minus;2 for plus, +2 for minus).</li>
<li><strong>Forgetting the minus sign</strong> in the sum of roots, &minus;b/a.</li>
<li><strong>Choosing value-putting numbers that make a denominator zero.</strong></li>
</ul>

<h2>How to Practise</h2>
<p>Write the identities and the x + 1/x results on a card and revise them daily. Practise ten questions a day, first by algebra and then by value-putting, so that you can choose the faster method in the exam. Algebra in SSC papers often sits next to geometry and mensuration questions, and our <a href="/content/guides/mensuration-2d-3d-government-exams-practice/">mensuration tutorial</a> covers the formulas for those.</p>
""",
    },
    {
        'title': 'Geometry and Trigonometry for SSC and CDS Exams: Key Theorems, Ratios and 15 Practice Questions',
        'slug': 'geometry-trigonometry-government-exams-practice',
        'category': 'preparation',
        'published_date': datetime.date(2026, 12, 30),
        'excerpt': 'Geometry and trigonometry are in the maths syllabus of SSC CGL, CHSL, the railway exams and CDS. Learn the triangle centres, circle theorems, trigonometric ratios, identities and heights and distances, then try 15 practice questions.',
        'meta_description': 'Geometry and trigonometry for SSC, railway and CDS exams: triangle centres, circles and tangents, trig values, identities, heights and distances, 15 questions.',
        'content': """<p>The SSC CGL and CHSL notices list triangles and their centres, congruence and similarity, circles with chords and tangents, and trigonometric ratios, identities, complementary angles and heights and distances. The railway notices list geometry and trigonometry, and the CDS notice lists theorems on triangles, parallelograms and circles, loci, and trigonometry for angles from 0&deg; to 90&deg;. Most questions use a short list of facts. This tutorial collects those facts with examples and ends with fifteen exam-style questions with worked answers.</p>

<h2>1. Lines and Angles</h2>
<ul>
<li>Complementary angles add up to 90&deg;; supplementary angles add up to 180&deg;.</li>
<li>When a line crosses two parallel lines, <strong>alternate angles are equal</strong>, <strong>corresponding angles are equal</strong>, and co-interior angles add up to 180&deg;.</li>
<li>Vertically opposite angles are equal.</li>
</ul>

<h2>2. Triangles</h2>
<ul>
<li>The angles of a triangle add up to 180&deg;. An <strong>exterior angle</strong> equals the sum of the two opposite interior angles.</li>
<li>The sum of any two sides is greater than the third side.</li>
<li><strong>Pythagoras:</strong> in a right triangle, hypotenuse<sup>2</sup> = sum of the squares of the other two sides. Common triples: 3-4-5, 5-12-13, 8-15-17, 7-24-25.</li>
<li><strong>Congruence</strong> tests: SSS, SAS, ASA (or AAS) and RHS.</li>
<li><strong>Similar triangles</strong> have equal angles and proportional sides. The ratio of their areas is the <strong>square</strong> of the ratio of their sides.</li>
</ul>

<h2>3. The Four Centres of a Triangle</h2>
<ul>
<li><strong>Centroid (G):</strong> where the medians meet. It divides each median in the ratio <strong>2 : 1</strong> from the vertex.</li>
<li><strong>Incentre (I):</strong> where the angle bisectors meet; the centre of the inscribed circle. &ang;BIC = 90&deg; + A/2.</li>
<li><strong>Circumcentre (O):</strong> where the perpendicular bisectors of the sides meet; the centre of the circle through the three vertices. For an acute angle A, &ang;BOC = 2A.</li>
<li><strong>Orthocentre (H):</strong> where the altitudes meet. &ang;BHC = 180&deg; &minus; A.</li>
</ul>
<p>In an equilateral triangle all four centres are the same point.</p>

<h2>4. Polygons</h2>
<p>The interior angles of an n-sided polygon add up to <strong>(n &minus; 2) &times; 180&deg;</strong>. The exterior angles of any polygon add up to 360&deg;, so each exterior angle of a regular polygon is 360&deg;/n.</p>

<h2>5. Circles</h2>
<ul>
<li>The angle a chord makes at the centre is <strong>twice</strong> the angle it makes at any point on the remaining part of the circle.</li>
<li>The angle in a semicircle is 90&deg;. Angles in the same segment are equal.</li>
<li>The perpendicular from the centre to a chord bisects the chord.</li>
<li>In a <strong>cyclic quadrilateral</strong>, opposite angles add up to 180&deg;.</li>
<li>A <strong>tangent</strong> is perpendicular to the radius at the point of contact. The two tangents from an outside point are equal, and each has length &radic;(d<sup>2</sup> &minus; r<sup>2</sup>), where d is the distance of the point from the centre.</li>
<li>For two circles with radii r<sub>1</sub> and r<sub>2</sub> and centres d apart, the <strong>direct common tangent</strong> has length &radic;[d<sup>2</sup> &minus; (r<sub>1</sub> &minus; r<sub>2</sub>)<sup>2</sup>] and the <strong>transverse common tangent</strong> &radic;[d<sup>2</sup> &minus; (r<sub>1</sub> + r<sub>2</sub>)<sup>2</sup>].</li>
</ul>

<h2>6. Trigonometric Ratios</h2>
<p>In a right triangle, for an angle &theta;: sin &theta; = opposite/hypotenuse, cos &theta; = adjacent/hypotenuse, tan &theta; = opposite/adjacent. Their reciprocals are cosec, sec and cot.</p>
<table>
<thead><tr><th>&theta;</th><th>0&deg;</th><th>30&deg;</th><th>45&deg;</th><th>60&deg;</th><th>90&deg;</th></tr></thead>
<tbody>
<tr><td>sin</td><td>0</td><td>1/2</td><td>1/&radic;2</td><td>&radic;3/2</td><td>1</td></tr>
<tr><td>cos</td><td>1</td><td>&radic;3/2</td><td>1/&radic;2</td><td>1/2</td><td>0</td></tr>
<tr><td>tan</td><td>0</td><td>1/&radic;3</td><td>1</td><td>&radic;3</td><td>not defined</td></tr>
</tbody>
</table>
<p><strong>Identities:</strong> sin<sup>2</sup>&theta; + cos<sup>2</sup>&theta; = 1; 1 + tan<sup>2</sup>&theta; = sec<sup>2</sup>&theta;; 1 + cot<sup>2</sup>&theta; = cosec<sup>2</sup>&theta;.</p>
<p><strong>Complementary angles:</strong> sin(90&deg; &minus; &theta;) = cos &theta;, tan(90&deg; &minus; &theta;) = cot &theta;, sec(90&deg; &minus; &theta;) = cosec &theta;. So sin 20&deg; / cos 70&deg; = 1.</p>
<p><strong>Degrees and radians:</strong> &pi; radians = 180&deg;, so 3&pi;/4 radians = 135&deg;.</p>

<h2>7. Heights and Distances</h2>
<p>The <strong>angle of elevation</strong> is measured upwards from the horizontal to an object above you; the <strong>angle of depression</strong> is measured downwards to an object below. Draw a right triangle and use tan = height / distance. Remember tan 30&deg; = 1/&radic;3, tan 45&deg; = 1 and tan 60&deg; = &radic;3.</p>

<h2>Practice Questions</h2>
<p>Try each one before opening the answer.</p>

<p><strong>1.</strong> An angle is twice its complement. Find the angle.</p>
<details><summary>Show answer</summary><p><strong>60&deg;.</strong> x = 2(90 &minus; x), so 3x = 180.</p></details>

<p><strong>2.</strong> The angles of a triangle are in the ratio 2 : 3 : 4. Find the largest angle.</p>
<details><summary>Show answer</summary><p><strong>80&deg;.</strong> 9 parts = 180&deg;, so the angles are 40&deg;, 60&deg; and 80&deg;.</p></details>

<p><strong>3.</strong> An exterior angle of a triangle is 110&deg; and one of the opposite interior angles is 45&deg;. Find the other.</p>
<details><summary>Show answer</summary><p><strong>65&deg;.</strong> 110 &minus; 45.</p></details>

<p><strong>4.</strong> AD is a median of triangle ABC and G is the centroid. If AD = 12 cm, find AG.</p>
<details><summary>Show answer</summary><p><strong>8 cm.</strong> AG : GD = 2 : 1.</p></details>

<p><strong>5.</strong> I is the incentre of triangle ABC and &ang;A = 70&deg;. Find &ang;BIC.</p>
<details><summary>Show answer</summary><p><strong>125&deg;.</strong> 90 + 70/2.</p></details>

<p><strong>6.</strong> O is the circumcentre of triangle ABC and &ang;A = 50&deg;. Find &ang;BOC.</p>
<details><summary>Show answer</summary><p><strong>100&deg;.</strong> The angle at the centre is twice the angle at the circle.</p></details>

<p><strong>7.</strong> Two similar triangles have corresponding sides in the ratio 3 : 5. Find the ratio of their areas.</p>
<details><summary>Show answer</summary><p><strong>9 : 25.</strong> Areas go as the square of the sides.</p></details>

<p><strong>8.</strong> Each exterior angle of a regular polygon is 24&deg;. How many sides does it have?</p>
<details><summary>Show answer</summary><p><strong>15.</strong> 360 / 24.</p></details>

<p><strong>9.</strong> A point is 13 cm from the centre of a circle of radius 5 cm. Find the length of the tangent from the point.</p>
<details><summary>Show answer</summary><p><strong>12 cm.</strong> &radic;(169 &minus; 25).</p></details>

<p><strong>10.</strong> In a cyclic quadrilateral ABCD, &ang;A = 75&deg;. Find &ang;C.</p>
<details><summary>Show answer</summary><p><strong>105&deg;.</strong> Opposite angles add up to 180&deg;.</p></details>

<p><strong>11.</strong> Two circles of radii 8 cm and 3 cm have their centres 13 cm apart. Find the length of a direct common tangent.</p>
<details><summary>Show answer</summary><p><strong>12 cm.</strong> &radic;[169 &minus; (8 &minus; 3)<sup>2</sup>] = &radic;144.</p></details>

<p><strong>12.</strong> Find the value of sin<sup>2</sup>30&deg; + cos<sup>2</sup>60&deg; + tan<sup>2</sup>45&deg;.</p>
<details><summary>Show answer</summary><p><strong>3/2.</strong> 1/4 + 1/4 + 1.</p></details>

<p><strong>13.</strong> If sin &theta; = 3/5 and &theta; is acute, find tan &theta;.</p>
<details><summary>Show answer</summary><p><strong>3/4.</strong> Opposite 3, hypotenuse 5, so adjacent 4.</p></details>

<p><strong>14.</strong> Simplify (1 &minus; sin<sup>2</sup>&theta;) sec<sup>2</sup>&theta;.</p>
<details><summary>Show answer</summary><p><strong>1.</strong> 1 &minus; sin<sup>2</sup>&theta; = cos<sup>2</sup>&theta;, and cos<sup>2</sup>&theta; &times; sec<sup>2</sup>&theta; = 1.</p></details>

<p><strong>15.</strong> From a point 30 m from the foot of a tower, the angle of elevation of its top is 60&deg;. Find the height of the tower.</p>
<details><summary>Show answer</summary><p><strong>30&radic;3 m (about 52 m).</strong> tan 60&deg; = h / 30.</p></details>

<h2>Common Mistakes</h2>
<ul>
<li><strong>Mixing up the triangle centres.</strong> Medians give the centroid, angle bisectors the incentre, perpendicular bisectors the circumcentre, altitudes the orthocentre.</li>
<li><strong>Using the ratio of sides for areas</strong> of similar triangles. Square it.</li>
<li><strong>Swapping the values of sin and cos</strong> at 30&deg; and 60&deg;. Remember sin rises from 0 to 1 as the angle grows, and cos falls.</li>
<li><strong>Drawing the angle of depression at the wrong place.</strong> It is measured from the horizontal line at the observer's eye.</li>
</ul>

<h2>How to Practise</h2>
<p>Draw a rough figure for every geometry question; most mistakes come from solving without one. Learn the trigonometry table until you can write it from memory in thirty seconds. Then do ten mixed questions a day. Geometry questions often use <a href="/content/guides/algebra-identities-government-exams-practice/">algebra</a>, and many lead into the area and volume formulas in our <a href="/content/guides/mensuration-2d-3d-government-exams-practice/">mensuration tutorial</a>.</p>
""",
    },
    {
        'title': 'Analogy and Classification Reasoning for SSC, Railway and Police Exams: Word, Number and Letter Types with 15 Practice Questions',
        'slug': 'analogy-classification-reasoning-practice',
        'category': 'preparation',
        'published_date': datetime.date(2027, 1, 1),
        'excerpt': 'Analogy and odd-one-out questions open the reasoning section of SSC, railway and police exams. Learn the common word relationships and the number and letter patterns, then try 15 practice questions with worked answers.',
        'meta_description': 'Analogy and classification for SSC, railway and police exams: word relationships, number and letter analogies, odd one out and 15 practice questions.',
        'content': """<p>Analogy and classification are the first topics named in the reasoning syllabus of the SSC exams ("semantic analogy, symbolic/number analogy, figural analogy" and the matching classification types), and the railway notices list "analogies", "classification" and "similarities and differences". They are usually the quickest marks in the paper. An <strong>analogy</strong> gives a pair of words, numbers or letters with a relationship and asks you to find a second pair with the same relationship. <strong>Classification</strong> (odd one out) gives a group in which all but one share a property. This tutorial explains the common relationships and patterns and ends with fifteen exam-style questions with worked answers.</p>

<h2>1. How to Solve Any Analogy</h2>
<ol>
<li>Say the relationship of the first pair as a short sentence: "A doctor works in a hospital."</li>
<li>Put the third word into the same sentence: "A teacher works in a ___."</li>
<li>If two options fit, make your sentence more exact. "A doctor treats patients in a hospital" is stricter than "a doctor is found in a hospital".</li>
</ol>

<h2>2. Common Word Relationships</h2>
<ul>
<li><strong>Worker and workplace:</strong> doctor : hospital, farmer : field, teacher : school.</li>
<li><strong>Worker and tool:</strong> carpenter : saw, tailor : needle, writer : pen.</li>
<li><strong>Instrument and what it measures:</strong> thermometer : temperature, barometer : atmospheric pressure, odometer : distance, seismograph : earthquakes.</li>
<li><strong>Animal and young one:</strong> cow : calf, dog : puppy, cat : kitten, horse : foal.</li>
<li><strong>Animal and sound:</strong> lion : roar, horse : neigh, elephant : trumpet, snake : hiss.</li>
<li><strong>Country and currency or capital:</strong> India : rupee, Japan : yen; India : New Delhi, Nepal : Kathmandu.</li>
<li><strong>Part and whole:</strong> page : book, petal : flower, wheel : car.</li>
<li><strong>Individual and group:</strong> sheep : flock, fish : school, cow : herd.</li>
<li><strong>Synonyms, antonyms and degree:</strong> big : huge, hot : cold, warm : hot.</li>
<li><strong>Cause and effect:</strong> fire : smoke, virus : disease.</li>
</ul>

<h2>3. Number Analogies</h2>
<p>Check these patterns in order: square or cube (3 : 9, 4 : 64), square or cube plus or minus 1 (4 : 17 is 4<sup>2</sup> + 1), multiplication (5 : 35 is &times;7), and digit sums. Make sure the same rule works on both numbers of the given pair.</p>

<h2>4. Letter Analogies</h2>
<p>Learn the position of each letter (A = 1 ... Z = 26) and its <strong>opposite letter</strong>, the letter at the same place from the other end (A&harr;Z, B&harr;Y, C&harr;X; a letter and its opposite always add to 27). Most letter analogies use a fixed shift (+1, +2, &minus;1) or the opposite letter. The memory aid "EJOTY" gives positions 5, 10, 15, 20 and 25.</p>

<h2>5. Classification (Odd One Out)</h2>
<p>Find the property that four of the five options share. Common properties:</p>
<ul>
<li><strong>Words:</strong> category (fruits and one vegetable), living and non-living, planets and one satellite, instruments that measure and one that does not.</li>
<li><strong>Numbers:</strong> prime numbers, perfect squares or cubes, even and odd numbers, multiples of a number, digit sums.</li>
<li><strong>Letters:</strong> the gaps between the letters (+2, +2 in all but one group), vowels, or opposite-letter pairs.</li>
</ul>
<p>If two options seem odd, look for a stricter property that leaves exactly one.</p>

<h2>Practice Questions</h2>
<p>Try each one before opening the answer.</p>

<p><strong>1.</strong> Doctor : Hospital :: Teacher : ?</p>
<details><summary>Show answer</summary><p><strong>School.</strong> Worker and workplace.</p></details>

<p><strong>2.</strong> Thermometer : Temperature :: Barometer : ?</p>
<details><summary>Show answer</summary><p><strong>Atmospheric pressure.</strong> Instrument and what it measures.</p></details>

<p><strong>3.</strong> Cow : Calf :: Dog : ?</p>
<details><summary>Show answer</summary><p><strong>Puppy.</strong> Animal and its young one.</p></details>

<p><strong>4.</strong> India : Rupee :: Japan : ?</p>
<details><summary>Show answer</summary><p><strong>Yen.</strong> Country and currency.</p></details>

<p><strong>5.</strong> Lion : Roar :: Horse : ?</p>
<details><summary>Show answer</summary><p><strong>Neigh.</strong> Animal and its sound.</p></details>

<p><strong>6.</strong> 3 : 9 :: 7 : ?</p>
<details><summary>Show answer</summary><p><strong>49.</strong> The square of the first number.</p></details>

<p><strong>7.</strong> 4 : 65 :: 3 : ?</p>
<details><summary>Show answer</summary><p><strong>28.</strong> Cube plus 1: 4<sup>3</sup> + 1 = 65 and 3<sup>3</sup> + 1 = 28.</p></details>

<p><strong>8.</strong> 12 : 145 :: 9 : ?</p>
<details><summary>Show answer</summary><p><strong>82.</strong> Square plus 1: 144 + 1 and 81 + 1.</p></details>

<p><strong>9.</strong> ACE : BDF :: GIK : ?</p>
<details><summary>Show answer</summary><p><strong>HJL.</strong> Each letter moves forward by one.</p></details>

<p><strong>10.</strong> DOG : WLT :: CAT : ?</p>
<details><summary>Show answer</summary><p><strong>XZG.</strong> Each letter is replaced by its opposite letter: D&harr;W, O&harr;L, G&harr;T, so C&harr;X, A&harr;Z, T&harr;G.</p></details>

<p><strong>11.</strong> Find the odd one out: Apple, Mango, Potato, Banana.</p>
<details><summary>Show answer</summary><p><strong>Potato.</strong> The others are fruits; potato is a vegetable.</p></details>

<p><strong>12.</strong> Find the odd one out: 17, 23, 29, 33, 37.</p>
<details><summary>Show answer</summary><p><strong>33.</strong> The others are prime; 33 = 3 &times; 11.</p></details>

<p><strong>13.</strong> Find the odd one out: 16, 25, 36, 48, 64.</p>
<details><summary>Show answer</summary><p><strong>48.</strong> The others are perfect squares.</p></details>

<p><strong>14.</strong> Find the odd one out: BDF, HJL, MOQ, RTW.</p>
<details><summary>Show answer</summary><p><strong>RTW.</strong> The others go up by 2 and 2; R, T, W goes up by 2 and 3.</p></details>

<p><strong>15.</strong> Find the odd one out: Mercury, Venus, Moon, Mars.</p>
<details><summary>Show answer</summary><p><strong>Moon.</strong> It is a satellite of the Earth; the others are planets.</p></details>

<h2>Common Mistakes</h2>
<ul>
<li><strong>Choosing an option that is related, but differently.</strong> Teacher : student is a relationship, but not the worker-workplace one in question 1.</li>
<li><strong>Testing a number rule on only one number.</strong> The rule must turn the first number of the pair into the second.</li>
<li><strong>Counting letter positions slowly.</strong> Learn EJOTY and the opposite-letter pairs until they are instant.</li>
<li><strong>Stopping at the first odd property</strong> when another option is also odd. Look for the property that leaves exactly one.</li>
</ul>

<h2>How to Practise</h2>
<p>Do twenty analogy and classification questions a day for a week; aim for under 20 seconds each. Keep a list of instrument, animal, currency and capital pairs, because the same ones return again and again. Letter positions are also the base of <a href="/content/guides/coding-decoding-reasoning-practice/">coding-decoding</a>, and number patterns lead straight into <a href="/content/guides/number-series-reasoning-practice/">number series</a>.</p>
""",
    },
    {
        'title': 'Syllogism Reasoning for SSC and Bank Exams: Venn Diagram Method, Possibility and 15 Practice Questions',
        'slug': 'syllogism-reasoning-practice',
        'category': 'preparation',
        'published_date': datetime.date(2027, 1, 3),
        'excerpt': 'Syllogism questions give two or three statements and ask which conclusions must follow. Learn the Venn diagram method, the quick rules, either-or pairs and possibility questions, then try 15 practice questions with worked answers.',
        'meta_description': 'Syllogism for SSC, railway and bank exams: Venn diagram method, definite rules, either-or cases, possibility and only-a-few questions, 15 solved examples.',
        'content': """<p>Syllogism is named in the SSC and railway reasoning syllabi ("syllogistic reasoning", "syllogism"), and bank exams ask it in almost every prelims paper, often with "possibility" conclusions. You get two or three statements, which you must accept as true even if they sound strange, and you decide which conclusions <strong>must</strong> follow. This tutorial teaches the Venn diagram method, the quick rules, either-or pairs, possibility and "only a few" questions, and ends with fifteen exam-style questions with worked answers.</p>

<h2>1. The Four Kinds of Statement</h2>
<ul>
<li><strong>All A are B:</strong> circle A sits completely inside circle B.</li>
<li><strong>Some A are B:</strong> circles A and B overlap (at least one A is a B).</li>
<li><strong>No A is B:</strong> circles A and B do not touch.</li>
<li><strong>Some A are not B:</strong> part of circle A lies outside circle B.</li>
</ul>
<p>Treat the statements as true, whatever the real world says. "All pens are books" is to be accepted.</p>

<h2>2. The Venn Diagram Method</h2>
<ol>
<li>Draw the <strong>simplest</strong> diagram that satisfies every statement.</li>
<li>A conclusion <strong>follows</strong> only if it is true in <strong>every</strong> diagram you can draw that fits the statements.</li>
<li>So, after checking a conclusion on your first diagram, try to break it with another valid diagram. If you can, it does not follow.</li>
</ol>

<h2>3. Quick Rules</h2>
<p>One statement on its own:</p>
<ul>
<li>All A are B gives Some A are B and Some B are A, but <strong>not</strong> All B are A.</li>
<li>Some A are B gives Some B are A.</li>
<li>No A is B gives No B is A.</li>
</ul>
<p>Two statements joined by a common term B:</p>
<ul>
<li>All A are B + All B are C &rarr; All A are C.</li>
<li>All A are B + No B is C &rarr; No A is C.</li>
<li>Some A are B + All B are C &rarr; Some A are C.</li>
<li>Some A are B + No B is C &rarr; Some A are not C.</li>
<li>All A are B + Some B are C &rarr; no definite conclusion between A and C.</li>
<li>Some A are B + Some B are C &rarr; no definite conclusion between A and C.</li>
</ul>

<h2>4. Either-Or Pairs</h2>
<p>If neither conclusion follows on its own, but the two talk about the <strong>same two groups</strong> and one of them must be true (for example "Some A are C" and "No A is C"), the answer is <strong>"either I or II follows"</strong>. Between them they cover every possibility.</p>

<h2>5. Possibility Questions</h2>
<p>Bank exams ask whether something "is a possibility". A possibility follows if you can draw <strong>at least one</strong> valid diagram where it is true, and it does not contradict any statement or any definite conclusion.</p>

<h2>6. "Only a Few"</h2>
<p>"Only a few A are B" means some A are B <strong>and</strong> some A are not B. So "All A are B" is definitely false.</p>

<h2>Practice Questions</h2>
<p>For each, decide which conclusions follow. Try each one before opening the answer.</p>

<p><strong>1.</strong> Statements: All pens are books. All books are tables.<br>Conclusions: I. All pens are tables. II. Some tables are pens.</p>
<details><summary>Show answer</summary><p><strong>Both follow.</strong> Pens sit inside books, which sit inside tables.</p></details>

<p><strong>2.</strong> Statements: Some cats are dogs. All dogs are rats.<br>Conclusions: I. Some cats are rats. II. All rats are cats.</p>
<details><summary>Show answer</summary><p><strong>Only I follows.</strong> The cats that are dogs are also rats; nothing says every rat is a cat.</p></details>

<p><strong>3.</strong> Statements: All roses are flowers. No flower is a leaf.<br>Conclusions: I. No rose is a leaf. II. Some leaves are roses.</p>
<details><summary>Show answer</summary><p><strong>Only I follows.</strong> Roses are inside flowers, and flowers do not touch leaves.</p></details>

<p><strong>4.</strong> Statements: Some boys are girls. Some girls are students.<br>Conclusions: I. Some boys are students. II. No boy is a student.</p>
<details><summary>Show answer</summary><p><strong>Either I or II follows.</strong> Neither is certain, but they cover both cases for boys and students.</p></details>

<p><strong>5.</strong> Statements: No chair is a table. All tables are desks.<br>Conclusions: I. Some desks are not chairs. II. No desk is a chair.</p>
<details><summary>Show answer</summary><p><strong>Only I follows.</strong> The desks that are tables are not chairs. Other desks could be chairs, so II is not certain.</p></details>

<p><strong>6.</strong> Statements: All cars are buses. Some buses are trains.<br>Conclusions: I. Some cars are trains. II. Some trains are buses.</p>
<details><summary>Show answer</summary><p><strong>Only II follows.</strong> II is the reverse of the second statement. The trains may overlap buses outside the cars.</p></details>

<p><strong>7.</strong> Statements: Some books are pens. No pen is a pencil.<br>Conclusions: I. Some books are not pencils. II. Some pencils are books.</p>
<details><summary>Show answer</summary><p><strong>Only I follows.</strong> The books that are pens are not pencils. II is only a possibility.</p></details>

<p><strong>8.</strong> Statement: All A are B.<br>Conclusions: I. All B are A. II. Some B are A.</p>
<details><summary>Show answer</summary><p><strong>Only II follows.</strong> Circle B may be bigger than A.</p></details>

<p><strong>9.</strong> Statement: No man is a bird.<br>Conclusions: I. No bird is a man. II. Some men are birds.</p>
<details><summary>Show answer</summary><p><strong>Only I follows.</strong> "No" statements reverse; II contradicts the statement.</p></details>

<p><strong>10.</strong> Statements: All apples are fruits. Some fruits are red.<br>Conclusion: All apples being red is a possibility.</p>
<details><summary>Show answer</summary><p><strong>Follows.</strong> You can draw the red circle so that it covers all the apples, and no statement forbids it.</p></details>

<p><strong>11.</strong> Statements: No dog is a cat. All cats are pets.<br>Conclusion: All pets being dogs is a possibility.</p>
<details><summary>Show answer</summary><p><strong>Does not follow.</strong> Cats are pets and no cat is a dog, so some pets are definitely not dogs.</p></details>

<p><strong>12.</strong> Statements: Only a few teachers are writers. All writers are poets.<br>Conclusions: I. Some teachers are poets. II. All teachers are writers.</p>
<details><summary>Show answer</summary><p><strong>Only I follows.</strong> The teachers who are writers are poets. "Only a few" means some teachers are not writers, so II is false.</p></details>

<p><strong>13.</strong> Statements: All stones are hard. Some hard things are cold.<br>Conclusions: I. Some stones are cold. II. No stone is cold.</p>
<details><summary>Show answer</summary><p><strong>Either I or II follows.</strong> Neither is certain, and they cover both cases.</p></details>

<p><strong>14.</strong> Statements: Some pens are blue. All blue things are bright. No bright thing is old.<br>Conclusions: I. Some pens are bright. II. Some pens are not old.</p>
<details><summary>Show answer</summary><p><strong>Both follow.</strong> The blue pens are bright, and bright things are not old.</p></details>

<p><strong>15.</strong> Statements: All doctors are graduates. All graduates are voters. No voter is a minor.<br>Conclusions: I. No doctor is a minor. II. Some graduates are doctors.</p>
<details><summary>Show answer</summary><p><strong>Both follow.</strong> Doctors sit inside graduates, inside voters, which do not touch minors; and All doctors are graduates gives Some graduates are doctors.</p></details>

<h2>Common Mistakes</h2>
<ul>
<li><strong>Using real-world knowledge.</strong> Judge only from the statements.</li>
<li><strong>Reversing "All".</strong> All A are B does not give All B are A.</li>
<li><strong>Stopping at the first diagram.</strong> A conclusion follows only if no valid diagram can break it.</li>
<li><strong>Missing either-or pairs.</strong> Check them whenever neither conclusion follows on its own.</li>
<li><strong>Treating a possibility as definite,</strong> or the other way round. Read whether the conclusion says "is a possibility".</li>
</ul>

<h2>How to Practise</h2>
<p>Draw diagrams for every question for the first week, then use the quick rules and draw only when unsure. Do fifteen questions a day, including some possibility questions if you are preparing for bank exams. Our <a href="/content/guides/analogy-classification-reasoning-practice/">analogy and classification tutorial</a> covers the other quick-scoring reasoning topics.</p>
""",
    },
    {
        'title': 'Seating Arrangement, Puzzles and Ranking for SSC, Railway and Bank Exams: Method and 15 Practice Questions',
        'slug': 'seating-arrangement-puzzles-reasoning-practice',
        'category': 'preparation',
        'published_date': datetime.date(2027, 1, 5),
        'excerpt': 'Seating arrangement, floor and box puzzles and order and ranking questions carry many marks in bank, SSC and railway exams. Learn the left-right rules, the case method and the ranking formulas, then try 15 practice questions.',
        'meta_description': 'Seating arrangement, puzzles and ranking for bank, SSC and railway exams: left-right rules, circles, floor and box puzzles, rank formulas, 15 questions.',
        'content': """<p>Seating arrangement and puzzles come under "problem solving" and "analytical reasoning" in the SSC and railway syllabi, and they are the largest part of the reasoning section in bank exams, where one puzzle can carry five questions. Order and ranking questions use the same skill of placing people in order. This tutorial explains the left and right rules, a method that works for any arrangement, floor and box puzzles, and the ranking formulas, and ends with fifteen exam-style questions with worked answers.</p>

<h2>1. Left and Right</h2>
<ul>
<li><strong>A row facing north</strong> (facing away from you as you draw it): their left and right are the same as yours.</li>
<li><strong>A row facing south</strong> (facing you): their left is your right. Always draw arrows to show which way people face.</li>
<li><strong>A circle with everyone facing the centre:</strong> a person's left is the <strong>clockwise</strong> direction and their right is <strong>anticlockwise</strong>.</li>
<li><strong>A circle with everyone facing outward:</strong> it is the other way round.</li>
</ul>
<p>In a circle of an even number of people, each person has someone directly opposite. With 6 people in places 1 to 6, place 1 is opposite place 4.</p>

<h2>2. A Method That Works Every Time</h2>
<ol>
<li><strong>Draw the frame first:</strong> the row, circle, floors or stack, with places numbered.</li>
<li><strong>Place definite clues first:</strong> "C sits in the middle", "E lives on the top floor".</li>
<li><strong>Then clues that link to someone already placed:</strong> "B sits immediately right of C".</li>
<li><strong>When a clue allows two places, draw both cases</strong> side by side and continue each one. One case will usually break a later clue.</li>
<li><strong>Use negative clues last</strong> ("E is not next to A") to remove cases.</li>
</ol>

<h2>3. Floor and Box Puzzles</h2>
<p>Number floors or boxes from the bottom (floor 1 is the ground floor unless the question says otherwise). "Immediately above" means the very next floor; "above" means anywhere higher. Even and odd floor clues remove many cases quickly.</p>

<h2>4. Order and Ranking</h2>
<ul>
<li><strong>Total in a row</strong> = position from the left + position from the right &minus; 1.</li>
<li><strong>Position from one end</strong> = total &minus; position from the other end + 1.</li>
<li>When two people <strong>swap places</strong>, each takes the other's old position, so you can count one position from both ends.</li>
</ul>

<h2>Practice Questions</h2>
<p>Draw each arrangement before you answer.</p>

<p><strong>Set 1.</strong> A, B, C, D and E sit in a row facing north. C sits in the middle. A sits at the extreme left. B sits immediately to the right of C. E is not next to A.</p>
<p><strong>1.</strong> Who sits at the extreme right?</p>
<details><summary>Show answer</summary><p><strong>E.</strong> A is 1st, C 3rd and B 4th. D and E take places 2 and 5; E cannot be next to A, so E is 5th and D 2nd. The order is A, D, C, B, E.</p></details>
<p><strong>2.</strong> Who sits between A and C?</p>
<details><summary>Show answer</summary><p><strong>D.</strong></p></details>
<p><strong>3.</strong> How many people sit between D and E?</p>
<details><summary>Show answer</summary><p><strong>Two</strong> (C and B).</p></details>

<p><strong>Set 2.</strong> P, Q, R, S, T and U sit around a circular table facing the centre. P sits opposite S. Q sits immediately to the left of P. R sits second to the right of Q. U does not sit next to R.</p>
<p><strong>4.</strong> Who sits opposite Q?</p>
<details><summary>Show answer</summary><p><strong>T.</strong> Number the seats 1 to 6 clockwise with P in seat 1, so S is in seat 4. Left is clockwise, so Q is in seat 2. Right is anticlockwise, so R, second to the right of Q, is in seat 6. T and U take seats 3 and 5; seat 5 is next to R, so U is in seat 3 and T in seat 5. Q (seat 2) is opposite seat 5.</p></details>
<p><strong>5.</strong> Who sits immediately to the right of S?</p>
<details><summary>Show answer</summary><p><strong>U.</strong> Right is anticlockwise: from seat 4 to seat 3.</p></details>
<p><strong>6.</strong> Who sits between R and Q?</p>
<details><summary>Show answer</summary><p><strong>P.</strong> R is in seat 6, P in seat 1 and Q in seat 2.</p></details>
<p><strong>7.</strong> Who sits second to the left of P?</p>
<details><summary>Show answer</summary><p><strong>U.</strong> Two seats clockwise from seat 1 is seat 3.</p></details>

<p><strong>Set 3.</strong> A, B, C, D and E live on the five floors of a building, one on each floor; floor 1 is at the bottom. E lives on the top floor. B lives on an even-numbered floor above C. D lives immediately above A. C does not live on floor 1.</p>
<p><strong>8.</strong> Who lives on floor 3?</p>
<details><summary>Show answer</summary><p><strong>C.</strong> E is on floor 5. If B were on floor 2, C would have to be on floor 1, which is not allowed, so B is on floor 4. If C were on floor 2, A and D could not be on consecutive floors, so C is on floor 3, A on floor 1 and D on floor 2.</p></details>
<p><strong>9.</strong> Who lives immediately below B?</p>
<details><summary>Show answer</summary><p><strong>C.</strong></p></details>

<p><strong>Set 4.</strong> Five boxes P, Q, R, S and T are stacked one above another. P is at the bottom. R is immediately above T. Q is above S but is not at the top.</p>
<p><strong>10.</strong> Which box is at the top?</p>
<details><summary>Show answer</summary><p><strong>R.</strong> If T and R were in places 2-3 or 3-4, Q (above S) would be forced to the top, which is not allowed. So T is 4th and R 5th, then S 2nd and Q 3rd. From the bottom: P, S, Q, T, R.</p></details>
<p><strong>11.</strong> Which box is in the middle?</p>
<details><summary>Show answer</summary><p><strong>Q.</strong></p></details>

<p><strong>12.</strong> In a row of students, Ravi is 12th from the left and 17th from the right. How many students are in the row?</p>
<details><summary>Show answer</summary><p><strong>28.</strong> 12 + 17 &minus; 1.</p></details>

<p><strong>13.</strong> In a class of 40, Meena is 15th from the top. What is her rank from the bottom?</p>
<details><summary>Show answer</summary><p><strong>26th.</strong> 40 &minus; 15 + 1.</p></details>

<p><strong>14.</strong> In a row, A is 10th from the left and B is 15th from the right. When they swap places, A becomes 18th from the left. How many people are in the row?</p>
<details><summary>Show answer</summary><p><strong>32.</strong> A's new place is B's old place: 18th from the left and 15th from the right, so 18 + 15 &minus; 1.</p></details>

<p><strong>15.</strong> In a queue, Anil is 9th from the front. Sunil is 6 places behind Anil and 5th from the back. How many people are in the queue?</p>
<details><summary>Show answer</summary><p><strong>19.</strong> Sunil is 15th from the front and 5th from the back: 15 + 5 &minus; 1.</p></details>

<h2>Common Mistakes</h2>
<ul>
<li><strong>Using your own left for people facing you.</strong> Draw the direction they face.</li>
<li><strong>Getting the circle direction wrong.</strong> Facing the centre, left is clockwise.</li>
<li><strong>Reading "above" as "immediately above".</strong> Only "immediately" means the very next place.</li>
<li><strong>Abandoning a case too early,</strong> or keeping two cases when a later clue has already removed one.</li>
<li><strong>Forgetting to subtract 1</strong> in ranking totals; the person is counted from both ends.</li>
</ul>

<h2>How to Practise</h2>
<p>Solve one full puzzle a day with a timer, and always draw. Start with rows of five, then circles of six and eight, then floor puzzles with two kinds of information (person and city, for example), which bank mains papers use. For more reasoning practice, see our <a href="/content/guides/blood-relations-reasoning-practice/">blood relations</a> and <a href="/content/guides/direction-sense-reasoning-practice/">direction sense</a> tutorials, which use the same habit of drawing first.</p>
""",
    },
    {
        'title': 'Inequalities Reasoning for Bank Exams: Direct and Coded Inequalities, Either-Or Cases and 15 Practice Questions',
        'slug': 'inequalities-reasoning-practice',
        'category': 'preparation',
        'published_date': datetime.date(2027, 1, 7),
        'excerpt': 'Inequality questions appear in nearly every IBPS and SBI prelims reasoning section. Learn how to combine signs, when no relation follows, either-or cases and coded inequalities, then try 15 practice questions with worked answers.',
        'meta_description': 'Inequalities for IBPS and SBI bank exams: combining signs, no-relation cases, either-or conclusions and coded inequalities, with 15 solved practice questions.',
        'content': """<p>Inequality questions are a fixed part of the reasoning section in IBPS and SBI prelims, and they are among the fastest marks in the paper once the rules are clear. Each question gives a chain of relations such as A &gt; B &ge; C = D and asks which conclusions are definitely true. This tutorial explains how to combine signs, when no relation can be drawn, the either-or case and coded inequalities, and ends with fifteen exam-style questions with worked answers.</p>

<h2>1. Reading a Chain</h2>
<p>To compare two letters, walk along the chain from one to the other and look at every sign on the way.</p>
<ul>
<li>If all the signs point the <strong>same way</strong>, a relation follows.</li>
<li>If the signs point in <strong>opposite directions</strong> (one &gt; and one &lt;), <strong>no relation</strong> follows.</li>
<li>An = sign never changes the direction; it can be ignored when combining.</li>
</ul>

<h2>2. Which Sign Results</h2>
<ul>
<li>If at least one sign on the way is strict (&gt; or &lt;), the result is strict: A &gt; B &ge; C gives A &gt; C.</li>
<li>If all the signs are &ge; (or a mix of &ge; and =), the result is &ge;: A &ge; B = C gives A &ge; C.</li>
<li>If all the signs are =, the result is =.</li>
</ul>

<h2>3. The Either-Or Case</h2>
<p>When the true relation is A &ge; C and the two conclusions are "A &gt; C" and "A = C", neither follows on its own, but one of them must be true. The answer is <strong>"either I or II follows"</strong>. The same applies to &le; with "&lt;" and "=".</p>

<h2>4. Statements Given Separately</h2>
<p>Sometimes the relations are given as separate statements (J &gt; K, K &ge; L, L &lt; M). Join them into one chain through the common letters before you compare, and remember that a letter can link in both directions.</p>

<h2>5. Coded Inequalities</h2>
<p>Some questions replace the signs with symbols. Write the meaning of each symbol once at the top of your rough sheet and convert the statement into ordinary signs before you start. In the questions below: <strong>@ means &gt;, # means &lt;, $ means =, % means &ge;, &amp; means &le;</strong>.</p>

<h2>Practice Questions</h2>
<p>For each, decide which conclusions definitely follow.</p>

<p><strong>1.</strong> Statement: P &gt; Q &ge; R = S.<br>Conclusions: I. P &gt; S. II. Q &ge; S.</p>
<details><summary>Show answer</summary><p><strong>Both follow.</strong> P to S has a strict sign, so P &gt; S; Q to S has &ge; and =, so Q &ge; S.</p></details>

<p><strong>2.</strong> Statement: A &ge; B &gt; C &lt; D.<br>Conclusions: I. A &gt; C. II. B &gt; D.</p>
<details><summary>Show answer</summary><p><strong>Only I follows.</strong> Between B and D the signs point opposite ways.</p></details>

<p><strong>3.</strong> Statement: M &ge; N = O &ge; P.<br>Conclusions: I. M &gt; P. II. M = P.</p>
<details><summary>Show answer</summary><p><strong>Either I or II follows.</strong> M &ge; P.</p></details>

<p><strong>4.</strong> Statement: X &lt; Y &le; Z &gt; W.<br>Conclusions: I. X &lt; Z. II. Y &gt; W.</p>
<details><summary>Show answer</summary><p><strong>Only I follows.</strong> Y to W crosses &le; and &gt;, which point opposite ways.</p></details>

<p><strong>5.</strong> Statements: J &gt; K, K &ge; L, L &lt; M.<br>Conclusions: I. J &gt; L. II. M &gt; K.</p>
<details><summary>Show answer</summary><p><strong>Only I follows.</strong> The chain is J &gt; K &ge; L &lt; M; K and M are on opposite sides of L.</p></details>

<p><strong>6.</strong> Statement: R &le; S &lt; T &le; U.<br>Conclusions: I. U &gt; R. II. T &gt; R.</p>
<details><summary>Show answer</summary><p><strong>Both follow.</strong> Each path contains the strict sign between S and T.</p></details>

<p><strong>7.</strong> Statement: E = F &ge; G &gt; H.<br>Conclusions: I. E &gt; H. II. F &lt; H.</p>
<details><summary>Show answer</summary><p><strong>Only I follows.</strong> F &gt; H, so II is false.</p></details>

<p><strong>8.</strong> Statements: A &gt; B, B = C, C &ge; D, D &gt; E.<br>Conclusions: I. A &gt; E. II. C &gt; E.</p>
<details><summary>Show answer</summary><p><strong>Both follow.</strong> The chain is A &gt; B = C &ge; D &gt; E.</p></details>

<p><strong>9.</strong> Statements: P &le; Q, Q &lt; R, R &gt; S.<br>Conclusions: I. P &lt; R. II. Q &gt; S.</p>
<details><summary>Show answer</summary><p><strong>Only I follows.</strong> Q and S are on opposite sides of R.</p></details>

<p><strong>10.</strong> If L &ge; M &gt; N = O, which of these is definitely true: L &gt; O, N &gt; M, M = O, L &lt; N?</p>
<details><summary>Show answer</summary><p><strong>L &gt; O.</strong> The path has a strict sign.</p></details>

<p><strong>11.</strong> Statement: A @ B % C $ D.<br>Conclusions: I. A @ D. II. B % D.</p>
<details><summary>Show answer</summary><p><strong>Both follow.</strong> A &gt; B &ge; C = D, so A &gt; D and B &ge; D.</p></details>

<p><strong>12.</strong> Statement: P # Q &amp; R @ S.<br>Conclusions: I. P # R. II. Q @ S.</p>
<details><summary>Show answer</summary><p><strong>Only I follows.</strong> P &lt; Q &le; R &gt; S, so P &lt; R; Q and S are on opposite sides of R.</p></details>

<p><strong>13.</strong> Statement: K % L $ M % N.<br>Conclusions: I. K @ N. II. K $ N.</p>
<details><summary>Show answer</summary><p><strong>Either I or II follows.</strong> K &ge; N.</p></details>

<p><strong>14.</strong> Statement: U &amp; V # W $ X.<br>Conclusions: I. U # X. II. V # X.</p>
<details><summary>Show answer</summary><p><strong>Both follow.</strong> U &le; V &lt; W = X, so U &lt; X and V &lt; X.</p></details>

<p><strong>15.</strong> Statements: B &gt; C &ge; D and A &lt; C.<br>Conclusions: I. A &lt; B. II. A &gt; D.</p>
<details><summary>Show answer</summary><p><strong>Only I follows.</strong> A &lt; C &lt; B. Between A and D the signs point opposite ways (A &lt; C and C &ge; D).</p></details>

<h2>Common Mistakes</h2>
<ul>
<li><strong>Combining signs that point in opposite directions.</strong> &gt; followed by &lt; gives no relation.</li>
<li><strong>Writing &ge; when a strict sign is on the path.</strong> One strict sign makes the result strict.</li>
<li><strong>Missing either-or.</strong> Check it whenever the true relation is &ge; or &le;.</li>
<li><strong>Decoding symbols in your head.</strong> Rewrite the statement in normal signs first.</li>
</ul>

<h2>How to Practise</h2>
<p>Do ten direct and ten coded questions a day until each takes under 30 seconds. Inequalities usually come next to <a href="/content/guides/syllogism-reasoning-practice/">syllogism</a> and <a href="/content/guides/seating-arrangement-puzzles-reasoning-practice/">puzzles</a> in bank prelims, so practise them together in timed 20-minute sets.</p>
""",
    },
    {
        'title': 'Error Spotting in English for SSC, Bank and CDS Exams: Key Grammar Rules and 15 Practice Questions',
        'slug': 'error-spotting-grammar-rules-english-practice',
        'category': 'preparation',
        'published_date': datetime.date(2027, 1, 9),
        'excerpt': 'Spot the error questions appear in the English section of SSC, bank, CDS and police exams. Learn the grammar rules that examiners test most, then try 15 practice sentences with worked answers.',
        'meta_description': 'Error spotting for SSC, bank and CDS exams: subject-verb agreement, tenses, articles, prepositions, pronouns and comparisons, with 15 solved practice sentences.',
        'content': """<p>"Spot the error" is the first item in the English syllabus of the SSC CGL and CHSL notices, bank exams ask it as error detection, and the CDS English paper tests it every year. A sentence is split into parts and you pick the part with a grammatical mistake, or "no error". The same dozen rules produce most of the errors. This tutorial explains those rules with examples and ends with fifteen practice sentences with worked answers.</p>

<h2>1. Subject and Verb Must Agree</h2>
<ul>
<li><strong>Each, every, either, neither, everyone, somebody</strong> take a singular verb: "Each of the boys <em>has</em> a book."</li>
<li><strong>"One of the + plural noun"</strong> takes a singular verb, because the subject is "one": "One of my friends <em>is</em> a doctor."</li>
<li><strong>"The number of"</strong> is singular; <strong>"a number of"</strong> means "many" and is plural: "The number of students <em>has</em> risen." "A number of students <em>were</em> absent."</li>
<li><strong>Along with, as well as, together with, with</strong> do not change the subject: "The teacher, along with her students, <em>is</em> going."</li>
<li>With <strong>either ... or</strong> and <strong>neither ... nor</strong>, the verb agrees with the <strong>nearer</strong> subject: "Neither the manager nor his assistants <em>were</em> present."</li>
</ul>

<h2>2. Tenses</h2>
<ul>
<li>In clauses starting with <strong>if, when, unless, as soon as, before, after</strong>, use the present tense for a future event: "If it <em>rains</em> tomorrow, ..." not "if it will rain".</li>
<li>An action that started in the past and is still going on takes the <strong>present perfect (continuous)</strong> with since or for: "I <em>have been living</em> here since 2020."</li>
<li>Of two past actions, the earlier one takes the <strong>past perfect</strong>: "The train <em>had left</em> before we reached."</li>
<li><strong>No sooner</strong> is followed by <strong>than</strong>; <strong>hardly</strong> and <strong>scarcely</strong> are followed by <strong>when</strong>: "No sooner had he arrived than the train left."</li>
</ul>

<h2>3. Articles</h2>
<ul>
<li>Choose <strong>a</strong> or <strong>an</strong> by the first <em>sound</em>, not the letter: an hour, an honest man, an MBA; a university, a European, a one-rupee coin.</li>
<li>Use <strong>the</strong> with superlatives (the best), rivers, oceans and mountain ranges (the Ganga, the Himalayas), and things that are unique (the sun).</li>
</ul>

<h2>4. Prepositions and Fixed Verbs</h2>
<ul>
<li>Some verbs take <strong>no</strong> preposition: discuss the plan (not discuss about), comprise seven members (not comprise of), enter the room (not enter into the room), reach the station (not reach at).</li>
<li>Latin comparatives take <strong>to</strong>, not than: superior to, inferior to, senior to, junior to, prefer to.</li>
</ul>

<h2>5. Pronouns</h2>
<ul>
<li>After a preposition, use the object form: "between you and <em>me</em>", "for him and <em>her</em>".</li>
<li>"One" is followed by "one's": "One should do one's duty."</li>
</ul>

<h2>6. Comparisons</h2>
<ul>
<li>Never use a <strong>double comparative or superlative</strong>: "smarter", not "more smarter"; "the best", not "the most best".</li>
<li>Compare like with like: "The climate of Shimla is better than <em>that of</em> Delhi."</li>
</ul>

<h2>Practice Questions</h2>
<p>Find the error and correct it. Some sentences may have no error.</p>

<p><strong>1.</strong> Each of the students have submitted the form.</p>
<details><summary>Show answer</summary><p><strong>"have" should be "has".</strong> "Each" is singular.</p></details>

<p><strong>2.</strong> One of my friends are a doctor.</p>
<details><summary>Show answer</summary><p><strong>"are" should be "is".</strong> The subject is "one".</p></details>

<p><strong>3.</strong> The number of applicants have increased this year.</p>
<details><summary>Show answer</summary><p><strong>"have" should be "has".</strong> "The number of" is singular.</p></details>

<p><strong>4.</strong> Neither the manager nor his assistants was present.</p>
<details><summary>Show answer</summary><p><strong>"was" should be "were".</strong> The verb agrees with the nearer subject, "assistants".</p></details>

<p><strong>5.</strong> The teacher, along with her students, are going on a trip.</p>
<details><summary>Show answer</summary><p><strong>"are" should be "is".</strong> "Along with her students" does not change the subject.</p></details>

<p><strong>6.</strong> If it will rain tomorrow, the match will be cancelled.</p>
<details><summary>Show answer</summary><p><strong>"will rain" should be "rains".</strong> Use the present tense after "if" for a future event.</p></details>

<p><strong>7.</strong> I am living in Delhi since 2020.</p>
<details><summary>Show answer</summary><p><strong>"am living" should be "have been living".</strong> The action began in the past and continues.</p></details>

<p><strong>8.</strong> He is an university student.</p>
<details><summary>Show answer</summary><p><strong>"an" should be "a".</strong> "University" begins with a "yoo" sound.</p></details>

<p><strong>9.</strong> She is more smarter than her sister.</p>
<details><summary>Show answer</summary><p><strong>Remove "more".</strong> "Smarter" is already comparative.</p></details>

<p><strong>10.</strong> This book is superior than that one.</p>
<details><summary>Show answer</summary><p><strong>"than" should be "to".</strong> "Superior" takes "to".</p></details>

<p><strong>11.</strong> Let us discuss about the plan.</p>
<details><summary>Show answer</summary><p><strong>Remove "about".</strong> "Discuss" takes a direct object.</p></details>

<p><strong>12.</strong> The committee comprises of seven members.</p>
<details><summary>Show answer</summary><p><strong>Remove "of".</strong> "Comprises seven members" (or "is composed of seven members").</p></details>

<p><strong>13.</strong> Between you and I, the plan will fail.</p>
<details><summary>Show answer</summary><p><strong>"I" should be "me".</strong> "Between" is a preposition and needs the object form.</p></details>

<p><strong>14.</strong> No sooner had he arrived when the train left.</p>
<details><summary>Show answer</summary><p><strong>"when" should be "than".</strong> "No sooner" pairs with "than".</p></details>

<p><strong>15.</strong> The train had left before we reached the station.</p>
<details><summary>Show answer</summary><p><strong>No error.</strong> The earlier of the two past actions correctly takes the past perfect.</p></details>

<h2>Common Mistakes</h2>
<ul>
<li><strong>Agreeing the verb with the nearest noun</strong> instead of the real subject ("One of my friends are").</li>
<li><strong>Choosing "a" or "an" by spelling</strong> instead of sound.</li>
<li><strong>Marking "no error" too quickly.</strong> Check the verb, the article and any preposition in each part before you decide.</li>
</ul>

<h2>How to Practise</h2>
<p>Keep a notebook of every rule you get wrong, with one example sentence, and read it every Sunday. Do twenty error-spotting sentences a day from previous year papers. Reading one newspaper editorial a day also trains your ear for correct sentences, which helps with <a href="/content/guides/current-affairs-government-exams-best-sources/">current affairs</a> at the same time.</p>
""",
    },
    {
        'title': 'Active and Passive Voice for SSC and Bank Exams: Rules for Every Tense and 15 Practice Questions',
        'slug': 'active-passive-voice-english-practice',
        'category': 'preparation',
        'published_date': datetime.date(2027, 1, 11),
        'excerpt': 'Active and passive voice is named in the SSC CGL and CHSL English syllabus. Learn the change for every tense, questions, commands and two-object sentences, then try 15 practice questions with worked answers.',
        'meta_description': 'Active and passive voice for SSC and bank exams: rules for every tense, modals, questions, commands, two objects and "it is said", with 15 solved questions.',
        'content': """<p>"Active/passive voice of verbs" is listed in the English syllabus of the SSC CGL and CHSL notices, and the same rules help with sentence improvement and error spotting in bank exams. In the <strong>active voice</strong> the subject does the action ("The police caught the thief"); in the <strong>passive voice</strong> the subject receives it ("The thief was caught by the police"). This tutorial gives the change for every tense and for questions, commands and other special cases, and ends with fifteen practice questions with worked answers.</p>

<h2>1. The Basic Steps</h2>
<ol>
<li>The object of the active sentence becomes the subject of the passive.</li>
<li>Use the right form of <strong>be</strong> for the tense, followed by the <strong>past participle</strong> (third form) of the main verb.</li>
<li>The old subject goes after <strong>by</strong>, changed to its object form (I &rarr; me, we &rarr; us, he &rarr; him, she &rarr; her, they &rarr; them). It can be left out if it is unknown or obvious.</li>
</ol>
<p>Only verbs that have an object can be changed into the passive. "She sleeps" has no passive.</p>

<h2>2. The Change in Each Tense</h2>
<table>
<thead><tr><th>Tense</th><th>Active</th><th>Passive</th></tr></thead>
<tbody>
<tr><td>Simple present</td><td>She writes a letter.</td><td>A letter is written by her.</td></tr>
<tr><td>Present continuous</td><td>She is writing a letter.</td><td>A letter is being written by her.</td></tr>
<tr><td>Present perfect</td><td>She has written a letter.</td><td>A letter has been written by her.</td></tr>
<tr><td>Simple past</td><td>She wrote a letter.</td><td>A letter was written by her.</td></tr>
<tr><td>Past continuous</td><td>She was writing a letter.</td><td>A letter was being written by her.</td></tr>
<tr><td>Past perfect</td><td>She had written a letter.</td><td>A letter had been written by her.</td></tr>
<tr><td>Simple future</td><td>She will write a letter.</td><td>A letter will be written by her.</td></tr>
<tr><td>Future perfect</td><td>She will have written a letter.</td><td>A letter will have been written by her.</td></tr>
<tr><td>Modals</td><td>She can write a letter.</td><td>A letter can be written by her.</td></tr>
</tbody>
</table>
<p>The perfect continuous tenses and the future continuous are not normally changed into the passive in exams.</p>

<h2>3. Questions</h2>
<ul>
<li>Yes/no questions keep the question form: "Did he write the letter?" &rarr; "Was the letter written by him?"</li>
<li>"Who" becomes <strong>"By whom"</strong>: "Who wrote this?" &rarr; "By whom was this written?"</li>
<li>Other question words stay at the front: "Why did you beat him?" &rarr; "Why was he beaten by you?"</li>
</ul>

<h2>4. Commands and Requests</h2>
<ul>
<li>Commands use <strong>let ... be</strong>: "Shut the door." &rarr; "Let the door be shut."</li>
<li>Requests use <strong>"You are requested to"</strong>: "Please help me." &rarr; "You are requested to help me."</li>
</ul>

<h2>5. Special Cases</h2>
<ul>
<li><strong>Two objects:</strong> "He gave me a book" can become "I was given a book by him" or "A book was given to me by him".</li>
<li><strong>Verbs with a preposition</strong> keep it: "Everyone laughed at him." &rarr; "He was laughed at by everyone."</li>
<li><strong>Not always "by":</strong> known <em>to</em>, surprised <em>at</em>, pleased <em>with</em>, interested <em>in</em>, filled <em>with</em>.</li>
<li><strong>"People say that ..."</strong> becomes "It is said that ..." or "He is said to ...".</li>
</ul>

<h2>Practice Questions</h2>
<p>Change each sentence into the passive voice.</p>

<p><strong>1.</strong> She writes a letter.</p>
<details><summary>Show answer</summary><p><strong>A letter is written by her.</strong></p></details>

<p><strong>2.</strong> They are building a bridge.</p>
<details><summary>Show answer</summary><p><strong>A bridge is being built by them.</strong></p></details>

<p><strong>3.</strong> Ram has completed the work.</p>
<details><summary>Show answer</summary><p><strong>The work has been completed by Ram.</strong></p></details>

<p><strong>4.</strong> The police caught the thief.</p>
<details><summary>Show answer</summary><p><strong>The thief was caught by the police.</strong></p></details>

<p><strong>5.</strong> He was reading a novel.</p>
<details><summary>Show answer</summary><p><strong>A novel was being read by him.</strong></p></details>

<p><strong>6.</strong> They had finished the project.</p>
<details><summary>Show answer</summary><p><strong>The project had been finished by them.</strong></p></details>

<p><strong>7.</strong> I will deliver the parcel.</p>
<details><summary>Show answer</summary><p><strong>The parcel will be delivered by me.</strong></p></details>

<p><strong>8.</strong> You can solve this problem.</p>
<details><summary>Show answer</summary><p><strong>This problem can be solved by you.</strong></p></details>

<p><strong>9.</strong> Open the window.</p>
<details><summary>Show answer</summary><p><strong>Let the window be opened.</strong></p></details>

<p><strong>10.</strong> Please lend me your book.</p>
<details><summary>Show answer</summary><p><strong>You are requested to lend me your book.</strong></p></details>

<p><strong>11.</strong> Did he break the glass?</p>
<details><summary>Show answer</summary><p><strong>Was the glass broken by him?</strong></p></details>

<p><strong>12.</strong> Who taught you English?</p>
<details><summary>Show answer</summary><p><strong>By whom were you taught English?</strong></p></details>

<p><strong>13.</strong> Why did they cancel the meeting?</p>
<details><summary>Show answer</summary><p><strong>Why was the meeting cancelled by them?</strong></p></details>

<p><strong>14.</strong> Everyone laughed at the joker.</p>
<details><summary>Show answer</summary><p><strong>The joker was laughed at by everyone.</strong></p></details>

<p><strong>15.</strong> People say that he is honest.</p>
<details><summary>Show answer</summary><p><strong>It is said that he is honest</strong> (or <strong>He is said to be honest</strong>).</p></details>

<h2>Common Mistakes</h2>
<ul>
<li><strong>Changing the tense.</strong> The passive keeps the tense of the active sentence; only the form of "be" shows it.</li>
<li><strong>Using the second form of the verb</strong> instead of the past participle ("was wrote" instead of "was written").</li>
<li><strong>Dropping the preposition</strong> of verbs like laugh at, look after, ask for.</li>
<li><strong>Forgetting the object form</strong> after "by" (by he instead of by him).</li>
</ul>

<h2>How to Practise</h2>
<p>Copy the tense table into your notebook and fill it in from memory with a new verb each day. Then do ten mixed questions daily, including questions and commands. Our <a href="/content/guides/error-spotting-grammar-rules-english-practice/">error spotting tutorial</a> covers the tense rules that these questions depend on.</p>
""",
    },
    {
        'title': 'Direct and Indirect Speech for SSC and Bank Exams: Narration Rules and 15 Practice Questions',
        'slug': 'direct-indirect-speech-english-practice',
        'category': 'preparation',
        'published_date': datetime.date(2027, 1, 13),
        'excerpt': 'Conversion into direct and indirect narration is in the SSC CGL and CHSL English syllabus. Learn the tense, pronoun and time-word changes and the rules for questions, commands and exclamations, then try 15 practice questions.',
        'meta_description': 'Direct and indirect speech for SSC and bank exams: tense backshift, pronouns, time and place words, questions, commands and exclamations, 15 solved questions.',
        'content': """<p>"Conversion into direct/indirect narration" is listed in the English syllabus of the SSC CGL and CHSL notices. In <strong>direct speech</strong> we quote the speaker's exact words: He said, "I am tired." In <strong>indirect (reported) speech</strong> we report them: He said that he was tired. The change follows fixed rules for tenses, pronouns and time words, plus separate patterns for questions, commands and exclamations. This tutorial explains them and ends with fifteen practice questions with worked answers.</p>

<h2>1. When the Tense Changes</h2>
<p>If the reporting verb (said, told) is in the <strong>past</strong>, the tense inside the quotation moves one step back:</p>
<table>
<thead><tr><th>Direct</th><th>Indirect</th></tr></thead>
<tbody>
<tr><td>Simple present (am, is, write)</td><td>Simple past (was, wrote)</td></tr>
<tr><td>Present continuous (is writing)</td><td>Past continuous (was writing)</td></tr>
<tr><td>Present perfect (has written)</td><td>Past perfect (had written)</td></tr>
<tr><td>Simple past (wrote)</td><td>Past perfect (had written)</td></tr>
<tr><td>Past continuous (was writing)</td><td>Past perfect continuous (had been writing)</td></tr>
<tr><td>will, can, may, shall</td><td>would, could, might, should (or would)</td></tr>
</tbody>
</table>
<p>The tense does <strong>not</strong> change when the reporting verb is in the present or future (He says, "I am busy" &rarr; He says that he is busy), or when the words state a universal truth or habitual fact ("The earth goes round the sun").</p>

<h2>2. Pronouns</h2>
<p>Change the pronouns to fit who is now speaking. First-person pronouns (I, me, my) usually change to match the speaker; second-person pronouns (you, your) change to match the listener. "Raju said to me, 'I met your brother'" becomes "Raju told me that he had met my brother."</p>

<h2>3. Time and Place Words</h2>
<ul>
<li>now &rarr; then; today &rarr; that day; tonight &rarr; that night</li>
<li>yesterday &rarr; the previous day (or the day before); tomorrow &rarr; the next day (or the following day)</li>
<li>last week &rarr; the previous week; next week &rarr; the following week; ago &rarr; before</li>
<li>here &rarr; there; this &rarr; that; these &rarr; those</li>
</ul>

<h2>4. Questions</h2>
<ul>
<li>"Said to" becomes <strong>asked</strong>.</li>
<li>Yes/no questions use <strong>if</strong> or <strong>whether</strong>: She said to me, "Are you coming?" &rarr; She asked me if I was coming.</li>
<li>Wh-questions keep the question word: He said to her, "Where do you live?" &rarr; He asked her where she lived.</li>
<li>In indirect questions the word order becomes that of a statement, and there is no question mark.</li>
</ul>

<h2>5. Commands, Requests and Advice</h2>
<p>Use <strong>told, ordered, requested or advised</strong> + to + verb. For a negative, use <strong>not to</strong>.</p>
<ul>
<li>The officer said to the clerk, "Bring the file." &rarr; The officer ordered the clerk to bring the file.</li>
<li>Mother said to me, "Don't go out in the rain." &rarr; Mother told me not to go out in the rain.</li>
</ul>

<h2>6. Exclamations</h2>
<p>Use <strong>exclaimed</strong> (with joy, sorrow or surprise) and turn the exclamation into a statement: He said, "What a beautiful view!" &rarr; He exclaimed that it was a very beautiful view.</p>

<h2>Practice Questions</h2>
<p>Change each sentence into indirect speech.</p>

<p><strong>1.</strong> He said, "I am tired."</p>
<details><summary>Show answer</summary><p><strong>He said that he was tired.</strong></p></details>

<p><strong>2.</strong> She said, "I have finished my work."</p>
<details><summary>Show answer</summary><p><strong>She said that she had finished her work.</strong></p></details>

<p><strong>3.</strong> Ravi said, "I will come tomorrow."</p>
<details><summary>Show answer</summary><p><strong>Ravi said that he would come the next day.</strong></p></details>

<p><strong>4.</strong> The teacher said, "The earth goes round the sun."</p>
<details><summary>Show answer</summary><p><strong>The teacher said that the earth goes round the sun.</strong> A universal truth keeps its tense.</p></details>

<p><strong>5.</strong> He says, "I am busy."</p>
<details><summary>Show answer</summary><p><strong>He says that he is busy.</strong> The reporting verb is in the present, so the tense does not change.</p></details>

<p><strong>6.</strong> She said to me, "Are you coming?"</p>
<details><summary>Show answer</summary><p><strong>She asked me if (or whether) I was coming.</strong></p></details>

<p><strong>7.</strong> He said to her, "Where do you live?"</p>
<details><summary>Show answer</summary><p><strong>He asked her where she lived.</strong></p></details>

<p><strong>8.</strong> The officer said to the clerk, "Bring the file."</p>
<details><summary>Show answer</summary><p><strong>The officer ordered the clerk to bring the file.</strong></p></details>

<p><strong>9.</strong> Mother said to me, "Don't go out in the rain."</p>
<details><summary>Show answer</summary><p><strong>Mother told (or advised) me not to go out in the rain.</strong></p></details>

<p><strong>10.</strong> He said to me, "Please help me."</p>
<details><summary>Show answer</summary><p><strong>He requested me to help him.</strong></p></details>

<p><strong>11.</strong> They said, "We saw the film yesterday."</p>
<details><summary>Show answer</summary><p><strong>They said that they had seen the film the previous day.</strong></p></details>

<p><strong>12.</strong> She said, "I can swim."</p>
<details><summary>Show answer</summary><p><strong>She said that she could swim.</strong></p></details>

<p><strong>13.</strong> He said, "What a beautiful view!"</p>
<details><summary>Show answer</summary><p><strong>He exclaimed that it was a very beautiful view.</strong></p></details>

<p><strong>14.</strong> Raju said to me, "I met your brother here last week."</p>
<details><summary>Show answer</summary><p><strong>Raju told me that he had met my brother there the previous week.</strong></p></details>

<p><strong>15.</strong> She said, "I was reading a book."</p>
<details><summary>Show answer</summary><p><strong>She said that she had been reading a book.</strong></p></details>

<h2>Common Mistakes</h2>
<ul>
<li><strong>Keeping "said to"</strong> in indirect speech. Use told, asked, ordered or requested.</li>
<li><strong>Keeping question word order</strong> ("He asked where did she live"). Use statement order.</li>
<li><strong>Forgetting the time words</strong> (tomorrow, yesterday, here) when the tense changes.</li>
<li><strong>Changing the tense of universal truths.</strong></li>
</ul>

<h2>How to Practise</h2>
<p>Learn the tense table and the time-word list first; most options in the exam differ only in these. Then do ten mixed questions a day. Narration uses the same tense forms as <a href="/content/guides/active-passive-voice-english-practice/">active and passive voice</a>, so revise the two together.</p>
""",
    },
    {
        'title': 'Idioms, Phrases and One-Word Substitution for SSC and CDS Exams: Common Lists and 15 Practice Questions',
        'slug': 'idioms-one-word-substitution-english-practice',
        'category': 'preparation',
        'published_date': datetime.date(2027, 1, 15),
        'excerpt': 'Idioms and phrases and one-word substitution are named in the SSC English syllabus and asked in CDS, police and bank exams. Learn the most common ones with their meanings, then try 15 practice questions with answers.',
        'meta_description': 'Idioms and phrases and one-word substitution for SSC, CDS and police exams: common idioms with meanings, one-word lists by theme and 15 practice questions.',
        'content': """<p>"Idioms and phrases" and "one word substitution" are both listed in the English syllabus of the SSC CGL and CHSL notices, and they appear in the CDS English paper and in police and bank exams. Both are vocabulary topics: you either know the meaning or you guess. The good news is that a few hundred items cover most questions, and many repeat from year to year. This tutorial gives common idioms and one-word substitutes grouped so they are easier to remember, and ends with fifteen practice questions with answers.</p>

<h2>1. Common Idioms and Their Meanings</h2>
<ul>
<li><strong>A piece of cake:</strong> something very easy.</li>
<li><strong>Once in a blue moon:</strong> very rarely.</li>
<li><strong>Break the ice:</strong> start a conversation in an awkward or new situation.</li>
<li><strong>Spill the beans:</strong> reveal a secret.</li>
<li><strong>Burn the midnight oil:</strong> work or study late into the night.</li>
<li><strong>At the eleventh hour:</strong> at the last possible moment.</li>
<li><strong>Beat about the bush:</strong> avoid coming to the main point.</li>
<li><strong>Hit the nail on the head:</strong> say or do exactly the right thing.</li>
<li><strong>Bury the hatchet:</strong> make peace after a quarrel.</li>
<li><strong>A blessing in disguise:</strong> something that seemed bad but turned out good.</li>
<li><strong>Cry over spilt milk:</strong> regret something that cannot be undone.</li>
<li><strong>Turn a deaf ear:</strong> refuse to listen.</li>
<li><strong>In hot water:</strong> in trouble.</li>
<li><strong>Hand in glove:</strong> working very closely together, often in something wrong.</li>
<li><strong>A red-letter day:</strong> a very happy or memorable day.</li>
<li><strong>The lion's share:</strong> the largest part.</li>
<li><strong>Under the weather:</strong> slightly unwell.</li>
<li><strong>Call it a day:</strong> stop working for the day.</li>
<li><strong>Bite the dust:</strong> be defeated or fail.</li>
<li><strong>Cut corners:</strong> do something cheaply or carelessly to save time or money.</li>
</ul>
<p>Read idioms as a whole; the meaning is rarely the sum of the words. In the exam, the option that takes the words literally ("spill the beans: drop some beans") is almost always wrong.</p>

<h2>2. One-Word Substitution by Theme</h2>
<p><strong>People</strong></p>
<ul>
<li>One who walks on foot: <strong>pedestrian</strong></li>
<li>One who speaks two languages: <strong>bilingual</strong>; many languages: <strong>polyglot</strong></li>
<li>One who does not believe in God: <strong>atheist</strong></li>
<li>One who loves and helps mankind: <strong>philanthropist</strong></li>
<li>One who loves books: <strong>bibliophile</strong></li>
<li>One who always hopes for the best: <strong>optimist</strong>; expects the worst: <strong>pessimist</strong></li>
<li>One who does something for pleasure, not as a profession: <strong>amateur</strong></li>
<li>One who cannot pay debts: <strong>insolvent</strong> (or bankrupt)</li>
<li>A doctor for animals: <strong>veterinarian</strong></li>
<li>Living at the same time: <strong>contemporary</strong></li>
</ul>
<p><strong>"Cannot be" words</strong> (in-, il-, ir-)</p>
<ul>
<li>That cannot be avoided: <strong>inevitable</strong></li>
<li>That cannot make a mistake: <strong>infallible</strong></li>
<li>That cannot be corrected: <strong>incorrigible</strong></li>
<li>Handwriting that cannot be read: <strong>illegible</strong></li>
<li>That cannot be heard: <strong>inaudible</strong></li>
</ul>
<p><strong>"All" words</strong> (omni-)</p>
<ul>
<li>All-powerful: <strong>omnipotent</strong>; all-knowing: <strong>omniscient</strong>; present everywhere: <strong>omnipresent</strong></li>
<li>Eating both plants and animals: <strong>omnivorous</strong> (plants only: herbivorous; flesh only: carnivorous)</li>
</ul>
<p><strong>Others</strong></p>
<ul>
<li>Life story written by oneself: <strong>autobiography</strong>; by someone else: <strong>biography</strong></li>
<li>A writer whose name is not known: <strong>anonymous</strong></li>
<li>With everyone's agreement: <strong>unanimous</strong></li>
<li>Causing death: <strong>fatal</strong></li>
<li>A remedy for all diseases or problems: <strong>panacea</strong></li>
<li>Happening or published after death: <strong>posthumous</strong></li>
<li>A disease that spreads widely in one area: <strong>epidemic</strong>; across countries: <strong>pandemic</strong></li>
</ul>
<p>Learning the roots helps you guess new words: <em>omni</em> = all, <em>poly</em> = many, <em>bi</em> = two, <em>phil</em> = love, <em>anthropo</em> = mankind, <em>vore</em> = eat.</p>

<h2>Practice Questions</h2>
<p>Choose the meaning of the idiom, or the one word for the expression.</p>

<p><strong>1.</strong> Once in a blue moon</p>
<details><summary>Show answer</summary><p><strong>Very rarely.</strong></p></details>

<p><strong>2.</strong> Spill the beans</p>
<details><summary>Show answer</summary><p><strong>Reveal a secret.</strong></p></details>

<p><strong>3.</strong> Burn the midnight oil</p>
<details><summary>Show answer</summary><p><strong>Work or study late into the night.</strong></p></details>

<p><strong>4.</strong> At the eleventh hour</p>
<details><summary>Show answer</summary><p><strong>At the last possible moment.</strong></p></details>

<p><strong>5.</strong> Beat about the bush</p>
<details><summary>Show answer</summary><p><strong>Avoid coming to the main point.</strong></p></details>

<p><strong>6.</strong> Bury the hatchet</p>
<details><summary>Show answer</summary><p><strong>Make peace after a quarrel.</strong></p></details>

<p><strong>7.</strong> A blessing in disguise</p>
<details><summary>Show answer</summary><p><strong>Something that seemed bad but turned out good.</strong></p></details>

<p><strong>8.</strong> The lion's share</p>
<details><summary>Show answer</summary><p><strong>The largest part.</strong></p></details>

<p><strong>9.</strong> One who can speak many languages</p>
<details><summary>Show answer</summary><p><strong>Polyglot.</strong></p></details>

<p><strong>10.</strong> A life story written by oneself</p>
<details><summary>Show answer</summary><p><strong>Autobiography.</strong></p></details>

<p><strong>11.</strong> That which cannot be avoided</p>
<details><summary>Show answer</summary><p><strong>Inevitable.</strong></p></details>

<p><strong>12.</strong> Handwriting that cannot be read</p>
<details><summary>Show answer</summary><p><strong>Illegible.</strong></p></details>

<p><strong>13.</strong> One who does not believe in God</p>
<details><summary>Show answer</summary><p><strong>Atheist.</strong></p></details>

<p><strong>14.</strong> A remedy for all diseases</p>
<details><summary>Show answer</summary><p><strong>Panacea.</strong></p></details>

<p><strong>15.</strong> Happening or published after a person's death</p>
<details><summary>Show answer</summary><p><strong>Posthumous.</strong></p></details>

<h2>Common Mistakes</h2>
<ul>
<li><strong>Taking idioms literally.</strong> The literal option is the trap.</li>
<li><strong>Confusing close pairs:</strong> omniscient and omnipotent, biography and autobiography, epidemic and pandemic.</li>
<li><strong>Cramming long lists in the last week.</strong> Vocabulary sticks only with daily revision over months.</li>
</ul>

<h2>How to Practise</h2>
<p>Learn ten idioms and ten one-word substitutes a day, write each in a sentence of your own, and revise the whole notebook every Sunday. Add every new word you meet in previous year papers. For the grammar side of the English section, see our <a href="/content/guides/error-spotting-grammar-rules-english-practice/">error spotting</a>, <a href="/content/guides/active-passive-voice-english-practice/">active and passive voice</a> and <a href="/content/guides/direct-indirect-speech-english-practice/">direct and indirect speech</a> tutorials.</p>
""",
    },
    {
        'title': 'Ancient Indian History for SSC, Railway and Police Exams: Indus Valley to Harsha with 15 Practice Questions',
        'slug': 'ancient-indian-history-gk-practice',
        'category': 'preparation',
        'published_date': datetime.date(2027, 1, 17),
        'excerpt': 'Ancient Indian history is a regular part of general awareness in SSC, railway, police and CDS exams. Revise the Indus Valley, Vedic age, Buddhism and Jainism, the Mauryas, Guptas and Harsha, then try 15 practice questions.',
        'meta_description': 'Ancient Indian history for SSC, railway, police and CDS exams: Indus Valley, Vedic age, Buddhism, Jainism, Mauryas, Guptas and Harsha, with 15 questions.',
        'content': """<p>History is named in the general awareness syllabus of the SSC CGL, CHSL and GD notices, and the CDS notice lists "History of India" in its general knowledge paper. Ancient history questions are mostly direct facts: which site had a dockyard, who wrote a book, where the Buddha gave his first sermon. This tutorial goes through the periods in order with the facts that are asked most, and ends with fifteen practice questions with answers.</p>

<h2>1. The Indus Valley (Harappan) Civilisation</h2>
<p>A Bronze Age urban civilisation whose mature phase is usually dated to about 2600 to 1900 BCE. Its towns had planned streets laid out in a grid, covered drains and baked-brick houses. Its script has not been deciphered.</p>
<ul>
<li><strong>Harappa</strong> (on the Ravi, now in Pakistan's Punjab): the first site excavated, in 1921, by Daya Ram Sahni.</li>
<li><strong>Mohenjo-daro</strong> (on the Indus, Sindh): the Great Bath and the Great Granary; excavated by R. D. Banerji in 1922.</li>
<li><strong>Lothal</strong> (Gujarat): a dockyard.</li>
<li><strong>Kalibangan</strong> (Rajasthan): a ploughed field and fire altars.</li>
<li><strong>Dholavira</strong> (Gujarat): an advanced water-management system; a UNESCO World Heritage Site since 2021.</li>
<li><strong>Rakhigarhi</strong> (Haryana): one of the largest Harappan sites.</li>
</ul>

<h2>2. The Vedic Age</h2>
<ul>
<li>There are four Vedas: <strong>Rigveda</strong> (the oldest, hymns), <strong>Samaveda</strong> (melodies for chanting), <strong>Yajurveda</strong> (sacrificial rituals) and <strong>Atharvaveda</strong> (charms, spells and medicine).</li>
<li>The <strong>Gayatri Mantra</strong> is in the Rigveda.</li>
<li><strong>Sabha</strong> and <strong>Samiti</strong> were assemblies of the early Vedic period.</li>
<li>India's national motto <strong>"Satyameva Jayate"</strong> comes from the <strong>Mundaka Upanishad</strong>.</li>
</ul>

<h2>3. Buddhism and Jainism</h2>
<ul>
<li><strong>Gautama Buddha:</strong> born at Lumbini (Nepal); enlightenment at Bodh Gaya; <strong>first sermon at Sarnath</strong>; death (mahaparinirvana) at Kushinagar.</li>
<li>Buddhist councils: the first at Rajagriha (under Ajatashatru), the third at Pataliputra (under Ashoka), the fourth in Kashmir (under Kanishka).</li>
<li><strong>Mahavira</strong> was the <strong>24th Tirthankara</strong> of Jainism; Rishabhanatha was the first. Jainism's three jewels are right faith, right knowledge and right conduct.</li>
</ul>

<h2>4. Magadha and the Mauryas</h2>
<ul>
<li>Of the sixteen <strong>Mahajanapadas</strong>, Magadha became the strongest, under rulers such as Bimbisara and Ajatashatru, and later the Nandas.</li>
<li>Alexander invaded north-west India in 326 BCE and fought Porus at the Battle of the Hydaspes (Jhelum).</li>
<li><strong>Chandragupta Maurya</strong> founded the Maurya Empire with the help of <strong>Kautilya (Chanakya)</strong>, author of the <strong>Arthashastra</strong>. <strong>Megasthenes</strong>, the Greek envoy of Seleucus, wrote <strong>Indica</strong>.</li>
<li><strong>Ashoka</strong> turned to the policy of Dhamma after the <strong>Kalinga war</strong>. Most of his edicts are in Prakrit in the <strong>Brahmi</strong> script (Kharosthi in the north-west, Greek and Aramaic in Afghanistan). The <strong>Lion Capital at Sarnath</strong> is India's national emblem.</li>
</ul>

<h2>5. After the Mauryas</h2>
<ul>
<li>The Kushana king <strong>Kanishka</strong> is linked with the <strong>Saka era of 78 CE</strong>, on which India's national calendar is based. The Gandhara and Mathura schools of art flourished in this period.</li>
<li>In the far south, the <strong>Cheras, Cholas and Pandyas</strong> appear in the Tamil <strong>Sangam</strong> literature.</li>
</ul>

<h2>6. The Guptas and Harsha</h2>
<ul>
<li><strong>Chandragupta I</strong> began the Gupta era (about 319&ndash;320 CE).</li>
<li><strong>Samudragupta</strong>'s conquests are described in the <strong>Allahabad (Prayagraj) Pillar inscription</strong>, composed by his court poet <strong>Harisena</strong>.</li>
<li>The Chinese pilgrim <strong>Fa-Hien (Faxian)</strong> visited India in the reign of <strong>Chandragupta II</strong>.</li>
<li><strong>Aryabhata</strong> wrote the <strong>Aryabhatiya</strong> on mathematics and astronomy.</li>
<li><strong>Harshavardhana</strong> ruled from Thanesar and Kannauj in the 7th century. <strong>Banabhatta</strong> wrote his biography, the <strong>Harshacharita</strong>, and the Chinese pilgrim <strong>Hiuen Tsang (Xuanzang)</strong> visited his court. The Chalukya king <strong>Pulakeshin II</strong> stopped his advance on the Narmada.</li>
</ul>

<h2>Practice Questions</h2>
<p>Try each one before opening the answer.</p>

<p><strong>1.</strong> The Great Bath was found at which Harappan site?</p>
<details><summary>Show answer</summary><p><strong>Mohenjo-daro.</strong></p></details>

<p><strong>2.</strong> Which Harappan site had a dockyard?</p>
<details><summary>Show answer</summary><p><strong>Lothal</strong> (Gujarat).</p></details>

<p><strong>3.</strong> Which is the oldest of the four Vedas?</p>
<details><summary>Show answer</summary><p><strong>The Rigveda.</strong></p></details>

<p><strong>4.</strong> India's motto "Satyameva Jayate" is taken from which text?</p>
<details><summary>Show answer</summary><p><strong>The Mundaka Upanishad.</strong></p></details>

<p><strong>5.</strong> Where did the Buddha give his first sermon?</p>
<details><summary>Show answer</summary><p><strong>Sarnath.</strong></p></details>

<p><strong>6.</strong> Who was the 24th Tirthankara of Jainism?</p>
<details><summary>Show answer</summary><p><strong>Mahavira.</strong></p></details>

<p><strong>7.</strong> Who wrote the Arthashastra?</p>
<details><summary>Show answer</summary><p><strong>Kautilya (Chanakya).</strong></p></details>

<p><strong>8.</strong> Who wrote Indica?</p>
<details><summary>Show answer</summary><p><strong>Megasthenes.</strong></p></details>

<p><strong>9.</strong> Which war led Ashoka to adopt the policy of Dhamma?</p>
<details><summary>Show answer</summary><p><strong>The Kalinga war.</strong></p></details>

<p><strong>10.</strong> In which script are most of Ashoka's edicts written?</p>
<details><summary>Show answer</summary><p><strong>Brahmi.</strong></p></details>

<p><strong>11.</strong> The Saka era of 78 CE is associated with which ruler?</p>
<details><summary>Show answer</summary><p><strong>Kanishka.</strong></p></details>

<p><strong>12.</strong> The Allahabad Pillar inscription describes the conquests of which ruler?</p>
<details><summary>Show answer</summary><p><strong>Samudragupta.</strong> It was composed by Harisena.</p></details>

<p><strong>13.</strong> Which Chinese pilgrim visited India during the reign of Chandragupta II?</p>
<details><summary>Show answer</summary><p><strong>Fa-Hien (Faxian).</strong></p></details>

<p><strong>14.</strong> Who wrote the Aryabhatiya?</p>
<details><summary>Show answer</summary><p><strong>Aryabhata.</strong></p></details>

<p><strong>15.</strong> Who wrote the Harshacharita?</p>
<details><summary>Show answer</summary><p><strong>Banabhatta.</strong></p></details>

<h2>Common Mistakes</h2>
<ul>
<li><strong>Mixing up the two Chinese pilgrims:</strong> Fa-Hien came in the Gupta period (Chandragupta II); Hiuen Tsang came in Harsha's time.</li>
<li><strong>Mixing up Harappan sites:</strong> dockyard at Lothal, Great Bath at Mohenjo-daro, ploughed field at Kalibangan.</li>
<li><strong>Confusing the Buddha's four places:</strong> birth Lumbini, enlightenment Bodh Gaya, first sermon Sarnath, death Kushinagar.</li>
</ul>

<h2>How to Study</h2>
<p>Make a one-page timeline from the Indus Valley to Harsha with one line per ruler or period, and revise it every few days. Learn the "who wrote what" pairs as a separate list, because they are asked most often. Ancient history connects to <a href="/content/guides/indian-polity-basics-gk-practice/">polity</a> through the national emblem and motto, so revise those facts together.</p>
""",
    },
    {
        'title': 'Medieval Indian History for SSC, Railway and Police Exams: Cholas, Delhi Sultanate, Mughals and 15 Practice Questions',
        'slug': 'medieval-indian-history-gk-practice',
        'category': 'preparation',
        'published_date': datetime.date(2027, 1, 19),
        'excerpt': 'Medieval Indian history questions on the Cholas, the Delhi Sultanate, Vijayanagara, the Mughals, the Marathas and the Bhakti and Sufi saints appear in SSC, railway, police and CDS exams. Revise the key facts, then try 15 questions.',
        'meta_description': 'Medieval Indian history for SSC, railway, police and CDS exams: Cholas, Delhi Sultanate, Vijayanagara, Mughals, Marathas, Bhakti and Sufi, 15 questions.',
        'content': """<p>Medieval Indian history, roughly from the 8th to the 18th century, is a steady source of general awareness questions in SSC, railway, police and CDS exams. Most questions ask about battles and their dates, rulers and their reforms, buildings, and the authors of famous books. This tutorial covers the periods in order with the facts asked most often, and ends with fifteen practice questions with answers. Read our <a href="/content/guides/ancient-indian-history-gk-practice/">ancient history tutorial</a> first if you are starting history from the beginning.</p>

<h2>1. Early Medieval Kingdoms</h2>
<ul>
<li>The <strong>Palas</strong> (Bengal), <strong>Pratiharas</strong> (western India) and <strong>Rashtrakutas</strong> (Deccan) fought the "tripartite struggle" for control of Kannauj.</li>
<li><strong>Cholas:</strong> <strong>Rajaraja I</strong> built the <strong>Brihadeeswarar Temple at Thanjavur</strong>. His son <strong>Rajendra I</strong> sent a naval expedition to South-East Asia and built a new capital, Gangaikonda Cholapuram.</li>
<li><strong>Mahmud of Ghazni</strong> raided India many times between about 1000 and 1027, including the Somnath temple in 1025. The scholar <strong>Al-Biruni</strong>, who came with him, wrote <strong>Kitab-ul-Hind</strong>.</li>
<li><strong>Muhammad Ghori</strong> lost the First Battle of Tarain (1191) to <strong>Prithviraj Chauhan</strong> but won the Second Battle of Tarain (1192).</li>
</ul>

<h2>2. The Delhi Sultanate (1206&ndash;1526)</h2>
<ul>
<li><strong>Slave (Mamluk) dynasty:</strong> <strong>Qutbuddin Aibak</strong> began the Qutub Minar, which <strong>Iltutmish</strong> completed. Iltutmish introduced the silver <em>tanka</em> and copper <em>jital</em>. <strong>Razia Sultan</strong> was the first and only woman ruler of the Sultanate. <strong>Balban</strong> stressed the dignity of the king and introduced <em>sijda</em> and <em>paibos</em>.</li>
<li><strong>Khalji dynasty:</strong> <strong>Alauddin Khalji</strong> introduced market reforms and price control.</li>
<li><strong>Tughlaq dynasty:</strong> <strong>Muhammad bin Tughlaq</strong> shifted the capital from Delhi to Daulatabad and introduced token currency.</li>
<li><strong>Lodi dynasty:</strong> <strong>Ibrahim Lodi</strong> was defeated by <strong>Babur</strong> in the <strong>First Battle of Panipat (1526)</strong>, ending the Sultanate.</li>
</ul>

<h2>3. Vijayanagara and Bahmani Kingdoms</h2>
<ul>
<li>The <strong>Vijayanagara</strong> empire was founded in <strong>1336</strong> by <strong>Harihara and Bukka</strong>. Its greatest ruler, <strong>Krishnadevaraya</strong>, wrote <em>Amuktamalyada</em> in Telugu. The empire was defeated at the <strong>Battle of Talikota (1565)</strong>.</li>
<li>The <strong>Bahmani</strong> kingdom in the Deccan was founded in 1347.</li>
</ul>

<h2>4. The Mughals and Sher Shah</h2>
<ul>
<li><strong>Babur</strong> won the First Battle of Panipat (1526) and defeated Rana Sanga at <strong>Khanwa (1527)</strong>.</li>
<li><strong>Humayun</strong> lost to <strong>Sher Shah Suri</strong> at Chausa (1539) and Kannauj (1540). Sher Shah issued the silver <strong>rupiya</strong> and rebuilt the road later known as the <strong>Grand Trunk Road</strong>.</li>
<li><strong>Akbar:</strong> his forces under Bairam Khan defeated <strong>Hemu</strong> in the <strong>Second Battle of Panipat (1556)</strong>. Akbar abolished the jizya, organised officials through the <strong>mansabdari</strong> system, built Fatehpur Sikri and the Buland Darwaza, and started <strong>Din-i-Ilahi</strong>. His army fought <strong>Maharana Pratap</strong> at <strong>Haldighati (1576)</strong>. <strong>Abul Fazl</strong> wrote the <strong>Akbarnama</strong> and the <strong>Ain-i-Akbari</strong>.</li>
<li><strong>Jahangir</strong> is remembered for his "chain of justice"; the English ambassador <strong>Sir Thomas Roe</strong> visited his court.</li>
<li><strong>Shah Jahan</strong> built the <strong>Taj Mahal</strong> and the Red Fort in Delhi.</li>
<li><strong>Aurangzeb</strong> reimposed the jizya in 1679.</li>
</ul>

<h2>5. Marathas and Sikhs</h2>
<ul>
<li><strong>Shivaji</strong> was crowned at <strong>Raigad in 1674</strong>; he governed with a council of eight ministers, the <strong>Ashtapradhan</strong>.</li>
<li><strong>Guru Nanak</strong> (born 1469) founded Sikhism. <strong>Guru Arjan Dev</strong> compiled the Adi Granth, and <strong>Guru Gobind Singh</strong> founded the <strong>Khalsa in 1699</strong>.</li>
</ul>

<h2>6. Bhakti and Sufi Movements</h2>
<ul>
<li>Bhakti saints: <strong>Kabir</strong>, <strong>Mirabai</strong>, <strong>Tulsidas</strong> (Ramcharitmanas), <strong>Surdas</strong> and <strong>Chaitanya</strong>.</li>
<li>Sufi saints of the Chishti order: <strong>Moinuddin Chishti</strong> (Ajmer) and <strong>Nizamuddin Auliya</strong> (Delhi). The poet <strong>Amir Khusrau</strong> was a disciple of Nizamuddin Auliya.</li>
</ul>

<h2>Practice Questions</h2>
<p>Try each one before opening the answer.</p>

<p><strong>1.</strong> Who built the Brihadeeswarar Temple at Thanjavur?</p>
<details><summary>Show answer</summary><p><strong>Rajaraja I</strong> (Chola).</p></details>

<p><strong>2.</strong> The Second Battle of Tarain (1192) was fought between whom?</p>
<details><summary>Show answer</summary><p><strong>Muhammad Ghori and Prithviraj Chauhan.</strong> Ghori won.</p></details>

<p><strong>3.</strong> Who began the construction of the Qutub Minar?</p>
<details><summary>Show answer</summary><p><strong>Qutbuddin Aibak.</strong> Iltutmish completed it.</p></details>

<p><strong>4.</strong> Who was the first woman ruler of the Delhi Sultanate?</p>
<details><summary>Show answer</summary><p><strong>Razia Sultan.</strong></p></details>

<p><strong>5.</strong> Which Sultan is known for market reforms and price control?</p>
<details><summary>Show answer</summary><p><strong>Alauddin Khalji.</strong></p></details>

<p><strong>6.</strong> Which ruler shifted his capital to Daulatabad and introduced token currency?</p>
<details><summary>Show answer</summary><p><strong>Muhammad bin Tughlaq.</strong></p></details>

<p><strong>7.</strong> The First Battle of Panipat (1526) was fought between whom?</p>
<details><summary>Show answer</summary><p><strong>Babur and Ibrahim Lodi.</strong></p></details>

<p><strong>8.</strong> Who founded the Vijayanagara empire?</p>
<details><summary>Show answer</summary><p><strong>Harihara and Bukka</strong>, in 1336.</p></details>

<p><strong>9.</strong> Who wrote Amuktamalyada?</p>
<details><summary>Show answer</summary><p><strong>Krishnadevaraya.</strong></p></details>

<p><strong>10.</strong> Which ruler issued the silver rupiya?</p>
<details><summary>Show answer</summary><p><strong>Sher Shah Suri.</strong></p></details>

<p><strong>11.</strong> The Second Battle of Panipat (1556) was fought between Akbar's forces and whom?</p>
<details><summary>Show answer</summary><p><strong>Hemu.</strong></p></details>

<p><strong>12.</strong> Who wrote the Ain-i-Akbari?</p>
<details><summary>Show answer</summary><p><strong>Abul Fazl.</strong></p></details>

<p><strong>13.</strong> The Battle of Haldighati (1576) was fought between Akbar's army and whom?</p>
<details><summary>Show answer</summary><p><strong>Maharana Pratap.</strong></p></details>

<p><strong>14.</strong> Who founded the Khalsa in 1699?</p>
<details><summary>Show answer</summary><p><strong>Guru Gobind Singh.</strong></p></details>

<p><strong>15.</strong> Where was Shivaji crowned in 1674?</p>
<details><summary>Show answer</summary><p><strong>Raigad.</strong></p></details>

<h2>Common Mistakes</h2>
<ul>
<li><strong>Mixing up the three battles of Panipat.</strong> 1526: Babur vs Ibrahim Lodi; 1556: Akbar's forces vs Hemu; 1761: the Marathas vs Ahmad Shah Abdali.</li>
<li><strong>Confusing the two Battles of Tarain:</strong> Prithviraj won in 1191, Ghori in 1192.</li>
<li><strong>Giving the Qutub Minar wholly to Aibak.</strong> He began it; Iltutmish completed it.</li>
</ul>

<h2>How to Study</h2>
<p>Make a table of dynasties with one row per ruler: dates, a reform or building, and one battle. Learn battles with their years as a separate list, and the Bhakti and Sufi saints with their places. Revise the table every week; most questions come straight from it.</p>
""",
    },
    {
        'title': 'Modern Indian History and the Freedom Struggle for SSC, Railway and Police Exams: 1757 to 1947 with 15 Practice Questions',
        'slug': 'modern-india-freedom-struggle-gk-practice',
        'category': 'preparation',
        'published_date': datetime.date(2027, 1, 21),
        'excerpt': 'Modern Indian history and the freedom struggle give more general awareness questions than any other period. Revise British expansion, social reformers, 1857, the Congress and the Gandhian movements to 1947, then try 15 questions.',
        'meta_description': 'Modern Indian history and the freedom struggle for SSC, railway and police exams: Plassey to 1947, reformers, 1857, Congress and Gandhi, with 15 questions.',
        'content': """<p>Modern Indian history, from the Battle of Plassey in 1757 to Independence in 1947, gives more general awareness questions than any other period in SSC, railway, police and CDS exams. The questions ask for dates, the Governor-General linked with a policy, the founder of an organisation and the events of the national movement. This tutorial covers them in order and ends with fifteen practice questions with answers. It follows our <a href="/content/guides/medieval-indian-history-gk-practice/">medieval history tutorial</a>.</p>

<h2>1. The Rise of British Power</h2>
<ul>
<li><strong>Vasco da Gama</strong> reached Calicut in <strong>1498</strong>. The English <strong>East India Company</strong> received its charter in <strong>1600</strong>.</li>
<li><strong>Battle of Plassey (1757):</strong> Robert Clive defeated Siraj-ud-Daulah, the Nawab of Bengal.</li>
<li><strong>Battle of Buxar (1764)</strong>, followed by the <strong>Treaty of Allahabad (1765)</strong>, which gave the Company the <em>Diwani</em> (right to collect revenue) of Bengal, Bihar and Orissa.</li>
<li>The <strong>Regulating Act of 1773</strong> made <strong>Warren Hastings</strong> the first Governor-General of Bengal.</li>
</ul>

<h2>2. Governors-General and Their Policies</h2>
<ul>
<li><strong>Lord Cornwallis:</strong> Permanent Settlement of Bengal (1793).</li>
<li><strong>Lord Wellesley:</strong> the Subsidiary Alliance.</li>
<li><strong>Lord William Bentinck:</strong> abolition of sati (1829).</li>
<li><strong>Lord Dalhousie:</strong> the Doctrine of Lapse; the first railway line, Bombay to Thane (1853).</li>
<li><strong>Lord Curzon:</strong> the Partition of Bengal (1905).</li>
</ul>

<h2>3. Social and Religious Reformers</h2>
<ul>
<li><strong>Raja Ram Mohan Roy</strong> founded the <strong>Brahmo Samaj</strong> (1828) and campaigned against sati.</li>
<li><strong>Ishwar Chandra Vidyasagar</strong> campaigned for the Hindu Widows' Remarriage Act (1856).</li>
<li><strong>Jyotiba Phule</strong> founded the <strong>Satyashodhak Samaj</strong> (1873).</li>
<li><strong>Swami Dayanand Saraswati</strong> founded the <strong>Arya Samaj</strong> (1875).</li>
<li><strong>Swami Vivekananda</strong> spoke at the Parliament of Religions in Chicago (1893) and founded the <strong>Ramakrishna Mission</strong> (1897).</li>
</ul>

<h2>4. The Revolt of 1857</h2>
<p>The revolt began at <strong>Meerut on 10 May 1857</strong>. Its leaders included <strong>Bahadur Shah Zafar</strong> (Delhi), <strong>Rani Lakshmibai</strong> (Jhansi), <strong>Nana Saheb</strong> and <strong>Tantia Tope</strong> (Kanpur), <strong>Begum Hazrat Mahal</strong> (Lucknow) and <strong>Kunwar Singh</strong> (Bihar). After it, the <strong>Government of India Act, 1858</strong> ended Company rule and placed India under the British Crown.</p>

<h2>5. The Early National Movement</h2>
<ul>
<li>The <strong>Indian National Congress</strong> was founded in <strong>1885</strong>; its first session was held in Bombay under <strong>W. C. Bonnerjee</strong>. A. O. Hume helped found it.</li>
<li>The <strong>Partition of Bengal (1905)</strong> led to the <strong>Swadeshi movement</strong>. The partition was annulled in 1911.</li>
<li>The <strong>Muslim League</strong> was founded in Dhaka in 1906. The Congress split at <strong>Surat in 1907</strong>.</li>
<li>The <strong>Lucknow Pact (1916)</strong> brought the Congress and the League together, and <strong>Tilak and Annie Besant</strong> started the Home Rule Leagues in 1916.</li>
</ul>

<h2>6. The Gandhian Era</h2>
<ul>
<li>Gandhi returned from South Africa in 1915. His first satyagrahas in India were <strong>Champaran (1917)</strong>, <strong>Kheda (1918)</strong> and the Ahmedabad mill strike (1918).</li>
<li>Protests against the <strong>Rowlatt Act (1919)</strong> led to the <strong>Jallianwala Bagh massacre at Amritsar on 13 April 1919</strong>, ordered by General Dyer.</li>
<li>The <strong>Non-Cooperation Movement</strong> (1920) was withdrawn after the violence at <strong>Chauri Chaura (1922)</strong>.</li>
<li>The all-British <strong>Simon Commission</strong> was boycotted in 1928.</li>
<li>At the <strong>Lahore session (1929)</strong>, presided over by Jawaharlal Nehru, the Congress adopted <strong>Purna Swaraj</strong> (complete independence) as its goal; 26 January 1930 was celebrated as Independence Day.</li>
<li>The <strong>Dandi March</strong> (Salt Satyagraha) began from Sabarmati Ashram on <strong>12 March 1930</strong> and started the Civil Disobedience Movement. It was followed by the Gandhi-Irwin Pact (1931) and the <strong>Poona Pact (1932)</strong> between Gandhi and Ambedkar.</li>
<li><strong>Bhagat Singh, Sukhdev and Rajguru</strong> were hanged on 23 March 1931.</li>
<li>The <strong>Quit India Movement</strong> was launched in Bombay on <strong>8 August 1942</strong> with the call "Do or Die".</li>
<li><strong>Subhas Chandra Bose</strong> led the Indian National Army with the call "Delhi Chalo".</li>
<li>The <strong>Mountbatten Plan</strong> of 3 June 1947 led to Independence and Partition on <strong>15 August 1947</strong>.</li>
</ul>

<h2>Practice Questions</h2>
<p>Try each one before opening the answer.</p>

<p><strong>1.</strong> In which year was the Battle of Plassey fought?</p>
<details><summary>Show answer</summary><p><strong>1757.</strong></p></details>

<p><strong>2.</strong> Which treaty gave the East India Company the Diwani of Bengal, Bihar and Orissa?</p>
<details><summary>Show answer</summary><p><strong>The Treaty of Allahabad (1765).</strong></p></details>

<p><strong>3.</strong> Who introduced the Permanent Settlement in Bengal?</p>
<details><summary>Show answer</summary><p><strong>Lord Cornwallis</strong>, in 1793.</p></details>

<p><strong>4.</strong> The Doctrine of Lapse is associated with which Governor-General?</p>
<details><summary>Show answer</summary><p><strong>Lord Dalhousie.</strong></p></details>

<p><strong>5.</strong> Sati was abolished in 1829 during the time of which Governor-General?</p>
<details><summary>Show answer</summary><p><strong>Lord William Bentinck.</strong></p></details>

<p><strong>6.</strong> Who founded the Arya Samaj?</p>
<details><summary>Show answer</summary><p><strong>Swami Dayanand Saraswati</strong>, in 1875.</p></details>

<p><strong>7.</strong> Where did the Revolt of 1857 begin on 10 May 1857?</p>
<details><summary>Show answer</summary><p><strong>Meerut.</strong></p></details>

<p><strong>8.</strong> Who presided over the first session of the Indian National Congress?</p>
<details><summary>Show answer</summary><p><strong>W. C. Bonnerjee</strong> (Bombay, 1885).</p></details>

<p><strong>9.</strong> Who partitioned Bengal in 1905?</p>
<details><summary>Show answer</summary><p><strong>Lord Curzon.</strong></p></details>

<p><strong>10.</strong> Which was Gandhi's first satyagraha in India?</p>
<details><summary>Show answer</summary><p><strong>Champaran (1917).</strong></p></details>

<p><strong>11.</strong> On what date did the Jallianwala Bagh massacre take place?</p>
<details><summary>Show answer</summary><p><strong>13 April 1919.</strong></p></details>

<p><strong>12.</strong> After which incident was the Non-Cooperation Movement withdrawn?</p>
<details><summary>Show answer</summary><p><strong>Chauri Chaura (1922).</strong></p></details>

<p><strong>13.</strong> At which Congress session was Purna Swaraj adopted as the goal?</p>
<details><summary>Show answer</summary><p><strong>Lahore, 1929</strong>, presided over by Jawaharlal Nehru.</p></details>

<p><strong>14.</strong> On what date did the Dandi March begin?</p>
<details><summary>Show answer</summary><p><strong>12 March 1930</strong>, from Sabarmati Ashram.</p></details>

<p><strong>15.</strong> When was the Quit India Movement launched?</p>
<details><summary>Show answer</summary><p><strong>8 August 1942</strong>, in Bombay.</p></details>

<h2>Common Mistakes</h2>
<ul>
<li><strong>Mixing up Governors-General and their policies.</strong> Learn them as pairs: Cornwallis-Permanent Settlement, Wellesley-Subsidiary Alliance, Dalhousie-Doctrine of Lapse.</li>
<li><strong>Confusing 1929 and 1930.</strong> Purna Swaraj was adopted at Lahore in December 1929; the first Independence Day was celebrated on 26 January 1930, and the Dandi March began in March 1930.</li>
<li><strong>Getting the order of Gandhi's movements wrong:</strong> Non-Cooperation (1920), Civil Disobedience (1930), Quit India (1942).</li>
</ul>

<h2>How to Study</h2>
<p>Make a single timeline from 1757 to 1947 with one line per event and year, and revise it every few days; most questions are date and name pairs. Link 26 January to both Purna Swaraj and Republic Day, which our <a href="/content/guides/indian-polity-basics-gk-practice/">polity tutorial</a> covers.</p>
""",
    },
    {
        'title': 'Geography of India for SSC, Railway and Police Exams: Physical Features, Rivers, Climate, Soils and 15 Practice Questions',
        'slug': 'indian-geography-gk-practice',
        'category': 'preparation',
        'published_date': datetime.date(2027, 1, 23),
        'excerpt': 'Geography of India is named in the general awareness syllabus of SSC, railway, police and CDS exams. Revise location, neighbours, physical divisions, rivers, monsoon, soils, crops and national parks, then try 15 practice questions.',
        'meta_description': 'Geography of India for SSC, railway, police and CDS exams: location, neighbours, rivers, monsoon, soils, crops and national parks, with 15 practice questions.',
        'content': """<p>Geography is named in the general awareness syllabus of the SSC CGL, CHSL and GD notices and in the CDS general knowledge paper, and railway exams ask the physical, social and economic geography of India. The questions are mostly about location, rivers, climate, soils, crops and protected areas. This tutorial covers those topics with the facts asked most often and ends with fifteen practice questions with answers.</p>

<h2>1. Location and Neighbours</h2>
<ul>
<li>India lies entirely in the northern hemisphere. The <strong>Tropic of Cancer</strong> passes through eight states: Gujarat, Rajasthan, Madhya Pradesh, Chhattisgarh, Jharkhand, West Bengal, Tripura and Mizoram.</li>
<li>India's <strong>standard meridian is 82&deg;30&prime;E</strong>, which passes near Mirzapur in Uttar Pradesh. Indian Standard Time is 5 hours 30 minutes ahead of Greenwich Mean Time.</li>
<li>India is the seventh-largest country by area. Its longest land border is with <strong>Bangladesh</strong>.</li>
<li>The <strong>Palk Strait</strong> separates India from Sri Lanka. The <strong>Radcliffe Line</strong> is the border with Pakistan, and the <strong>McMahon Line</strong> is the border with China in the east.</li>
<li><strong>Rajasthan</strong> is the largest state by area and <strong>Goa</strong> the smallest; <strong>Uttar Pradesh</strong> has the largest population (Census 2011).</li>
</ul>

<h2>2. Physical Divisions</h2>
<ul>
<li><strong>The Himalayas:</strong> three parallel ranges, the Himadri (Greater Himalaya), the Himachal (Lesser Himalaya) and the Shiwaliks (outer hills).</li>
<li><strong>The Northern Plains:</strong> formed by the Indus, Ganga and Brahmaputra and their tributaries; very fertile alluvial land.</li>
<li><strong>The Peninsular Plateau:</strong> the oldest landmass, edged by the <strong>Western Ghats</strong> (continuous and higher; highest peak <strong>Anamudi</strong> in Kerala) and the broken, lower <strong>Eastern Ghats</strong>.</li>
<li><strong>The Thar Desert</strong> in the north-west, the <strong>coastal plains</strong>, and the <strong>islands</strong>: Andaman and Nicobar in the Bay of Bengal and Lakshadweep in the Arabian Sea.</li>
</ul>

<h2>3. Rivers</h2>
<ul>
<li>The <strong>Ganga</strong> is formed at <strong>Devprayag</strong> where the <strong>Bhagirathi and Alaknanda</strong> meet. The Yamuna joins it at Prayagraj.</li>
<li>The <strong>Brahmaputra</strong> is called the <strong>Tsangpo</strong> in Tibet and the Siang or Dihang in Arunachal Pradesh.</li>
<li>The <strong>Indus</strong> has five main tributaries: Jhelum, Chenab, Ravi, Beas and Sutlej. India and Pakistan signed the Indus Waters Treaty on these rivers in 1960.</li>
<li>Most peninsular rivers flow east into the Bay of Bengal: the Mahanadi, <strong>Godavari</strong> (the longest peninsular river, called the Dakshin Ganga), Krishna and Kaveri.</li>
<li>The <strong>Narmada and Tapi</strong> flow <strong>west</strong> into the Arabian Sea through rift valleys.</li>
</ul>

<h2>4. Climate and the Monsoon</h2>
<ul>
<li>Most of India's rain comes from the <strong>south-west monsoon</strong>, June to September; it usually reaches Kerala around the beginning of June.</li>
<li><strong>Mawsynram</strong> in Meghalaya receives the highest average rainfall.</li>
<li><strong>Tamil Nadu</strong> gets much of its rain in October to December from the <strong>north-east (retreating) monsoon</strong>.</li>
<li>Western disturbances bring winter rain to north-west India, which helps the wheat crop.</li>
</ul>

<h2>5. Soils and Crops</h2>
<ul>
<li><strong>Alluvial soil</strong> is the most widespread, covering the Northern Plains.</li>
<li><strong>Black soil (regur)</strong> of the Deccan holds moisture and is best for <strong>cotton</strong>.</li>
<li><strong>Red soil</strong> gets its colour from iron; <strong>laterite soil</strong> forms in areas of heavy rain and suits tea, coffee and cashew.</li>
<li><strong>Kharif</strong> crops are sown with the monsoon (June&ndash;July): rice, maize, cotton, jowar. <strong>Rabi</strong> crops are sown in winter (October&ndash;December) and harvested in spring: <strong>wheat</strong>, mustard, gram. <strong>Zaid</strong> crops grow in the short summer season.</li>
</ul>

<h2>6. National Parks</h2>
<ul>
<li><strong>Jim Corbett</strong> (Uttarakhand): India's first national park, set up in 1936.</li>
<li><strong>Kaziranga</strong> (Assam): the one-horned rhinoceros.</li>
<li><strong>Gir</strong> (Gujarat): the Asiatic lion.</li>
<li><strong>Sundarbans</strong> (West Bengal): mangrove forest and the Royal Bengal tiger.</li>
</ul>

<h2>Practice Questions</h2>
<p>Try each one before opening the answer.</p>

<p><strong>1.</strong> The Tropic of Cancer does NOT pass through which of these states: Gujarat, Mizoram, Odisha, Tripura?</p>
<details><summary>Show answer</summary><p><strong>Odisha.</strong></p></details>

<p><strong>2.</strong> What is India's standard meridian?</p>
<details><summary>Show answer</summary><p><strong>82&deg;30&prime; East.</strong></p></details>

<p><strong>3.</strong> With which country does India share its longest land border?</p>
<details><summary>Show answer</summary><p><strong>Bangladesh.</strong></p></details>

<p><strong>4.</strong> Which strait separates India from Sri Lanka?</p>
<details><summary>Show answer</summary><p><strong>The Palk Strait.</strong></p></details>

<p><strong>5.</strong> At Devprayag, which two rivers meet to form the Ganga?</p>
<details><summary>Show answer</summary><p><strong>The Bhagirathi and the Alaknanda.</strong></p></details>

<p><strong>6.</strong> What is the Brahmaputra called in Tibet?</p>
<details><summary>Show answer</summary><p><strong>Tsangpo.</strong></p></details>

<p><strong>7.</strong> Which two major peninsular rivers flow west into the Arabian Sea?</p>
<details><summary>Show answer</summary><p><strong>The Narmada and the Tapi.</strong></p></details>

<p><strong>8.</strong> Which is the longest river of peninsular India?</p>
<details><summary>Show answer</summary><p><strong>The Godavari.</strong></p></details>

<p><strong>9.</strong> Which is the highest peak of the Western Ghats?</p>
<details><summary>Show answer</summary><p><strong>Anamudi</strong> (Kerala).</p></details>

<p><strong>10.</strong> Which place in India receives the highest average rainfall?</p>
<details><summary>Show answer</summary><p><strong>Mawsynram</strong> (Meghalaya).</p></details>

<p><strong>11.</strong> Which soil is best suited for cotton?</p>
<details><summary>Show answer</summary><p><strong>Black soil (regur).</strong></p></details>

<p><strong>12.</strong> Wheat is a crop of which season?</p>
<details><summary>Show answer</summary><p><strong>Rabi.</strong></p></details>

<p><strong>13.</strong> Kaziranga National Park is famous for which animal?</p>
<details><summary>Show answer</summary><p><strong>The one-horned rhinoceros.</strong></p></details>

<p><strong>14.</strong> Which is the largest state of India by area?</p>
<details><summary>Show answer</summary><p><strong>Rajasthan.</strong></p></details>

<p><strong>15.</strong> Which monsoon gives Tamil Nadu much of its rainfall?</p>
<details><summary>Show answer</summary><p><strong>The north-east (retreating) monsoon</strong>, from October to December.</p></details>

<h2>Common Mistakes</h2>
<ul>
<li><strong>Mixing up kharif and rabi.</strong> Kharif goes with the monsoon (rice); rabi with winter (wheat).</li>
<li><strong>Forgetting the west-flowing rivers.</strong> Only the Narmada and Tapi among the large peninsular rivers flow west.</li>
<li><strong>Confusing the Ghats.</strong> The Western Ghats are higher and continuous; the Eastern Ghats are lower and broken by rivers.</li>
</ul>

<h2>How to Study</h2>
<p>Study geography with a blank map of India: mark the states the Tropic of Cancer crosses, the main rivers and the national parks, and redraw it from memory every week. Learn the lists in this tutorial, then follow the news for new protected areas and UNESCO sites using our guide to <a href="/content/guides/current-affairs-government-exams-best-sources/">current affairs sources</a>.</p>
""",
    },
    {
        'title': 'General Science Physics for Railway, SSC and Police Exams: Units, Motion, Heat, Light, Sound, Electricity and 15 Practice Questions',
        'slug': 'general-science-physics-gk-practice',
        'category': 'preparation',
        'published_date': datetime.date(2027, 1, 25),
        'excerpt': 'Physics questions in railway, SSC and police exams test units, laws of motion, heat, light, sound and electricity. Revise the facts asked most often at NCERT level, then try 15 practice questions.',
        'meta_description': "General science physics for railway, SSC and police exams: SI units, Newton's laws, heat, light, sound and electricity, with 15 practice questions.",
        'content': """<p>General science is part of the general awareness or general studies paper in railway exams (the RRB NTPC, Group D and ALP notices name it separately), in SSC exams and in most state police exams. Physics questions are short and factual: units, laws of motion, heat, light, sound and electricity. This tutorial covers the points asked most often, at the level of NCERT class 6 to 10 science, and ends with fifteen practice questions with answers.</p>

<h2>1. Units and Measurement</h2>
<ul>
<li>The SI system has <strong>seven base units</strong>: metre (length), kilogram (mass), second (time), ampere (electric current), kelvin (temperature), mole (amount of substance) and candela (luminous intensity).</li>
<li>Other units are built from these. Force is measured in <strong>newton</strong>, work and energy in <strong>joule</strong>, power in <strong>watt</strong> and pressure in <strong>pascal</strong>.</li>
<li>A <strong>light year</strong> is a unit of distance, not time: the distance light travels in one year.</li>
<li>One horsepower is about <strong>746 watts</strong>.</li>
</ul>

<h2>2. Motion and Force</h2>
<ul>
<li><strong>Newton's first law</strong> (law of inertia): a body stays at rest or in uniform motion unless a force acts on it. Passengers fall forward when a bus brakes suddenly because of inertia.</li>
<li><strong>Newton's second law</strong>: force equals mass multiplied by acceleration (F = m &times; a).</li>
<li><strong>Newton's third law</strong>: every action has an equal and opposite reaction. Rockets, jet engines and the recoil of a gun follow it.</li>
<li><strong>Momentum</strong> is mass multiplied by velocity.</li>
<li>The acceleration due to gravity at the Earth's surface is about <strong>9.8 m/s<sup>2</sup></strong>. On the Moon it is about one-sixth, so a body weighs about one-sixth as much there; its <strong>mass does not change</strong>.</li>
</ul>

<h2>3. Work, Energy and Power</h2>
<ul>
<li>Work is done only when a force moves a body in the direction of the force. Its unit is the joule.</li>
<li>A moving body has <strong>kinetic energy</strong>; a raised body or a stretched spring has <strong>potential energy</strong>. Energy changes form but is never created or destroyed.</li>
<li>Power is the rate of doing work. Electricity bills count energy in <strong>kilowatt-hours</strong> (units): a 1,000-watt heater used for one hour uses one unit.</li>
</ul>

<h2>4. Heat and Temperature</h2>
<ul>
<li>To change Celsius to Fahrenheit: <strong>F = (9 &divide; 5) &times; C + 32</strong>. Normal body temperature is about <strong>37 &deg;C, or 98.6 &deg;F</strong>.</li>
<li>Absolute zero is <strong>0 kelvin = &minus;273.15 &deg;C</strong>.</li>
<li>Water is densest at <strong>4 &deg;C</strong>, which is why ponds freeze from the top and fish survive below the ice.</li>
<li>Heat moves by <strong>conduction</strong> (through solids), <strong>convection</strong> (through liquids and gases, as in sea breezes) and <strong>radiation</strong> (needs no medium, as sunlight reaching the Earth).</li>
</ul>

<h2>5. Light</h2>
<ul>
<li>Light travels at about <strong>3 &times; 10<sup>8</sup> metres per second</strong> in vacuum.</li>
<li>A <strong>concave mirror</strong> is used by dentists, in shaving mirrors and in torches and headlights; a <strong>convex mirror</strong> is used as a rear-view mirror.</li>
<li><strong>Myopia</strong> (short-sight) is corrected with a concave lens and <strong>hypermetropia</strong> (long-sight) with a convex lens. Lens power is measured in <strong>dioptres</strong>.</li>
<li>The splitting of white light into seven colours is <strong>dispersion</strong>; a rainbow forms by refraction, dispersion and internal reflection of sunlight in raindrops.</li>
<li>The sky looks blue because air <strong>scatters</strong> blue light far more than red; the Sun looks red at sunrise and sunset because its light then crosses more air.</li>
</ul>

<h2>6. Sound</h2>
<ul>
<li>Sound needs a medium and <strong>cannot travel through a vacuum</strong>. It travels fastest in solids and slowest in gases; in air it covers roughly 340 metres a second.</li>
<li>Humans hear roughly <strong>20 Hz to 20,000 Hz</strong>. Below this is <strong>infrasound</strong>; above it is <strong>ultrasound</strong>, used by bats, SONAR and medical scans.</li>
<li>Loudness is measured in <strong>decibels</strong>. An echo is reflected sound.</li>
</ul>

<h2>7. Electricity and Magnetism</h2>
<ul>
<li><strong>Ohm's law</strong>: V = I &times; R. Resistance is measured in <strong>ohms</strong>.</li>
<li>An <strong>ammeter</strong> is connected in series and a <strong>voltmeter</strong> in parallel.</li>
<li>Household supply in India is <strong>220 V AC at 50 Hz</strong>. A <strong>fuse</strong> wire has a low melting point and breaks the circuit when too much current flows.</li>
<li>An <strong>electric motor</strong> turns electrical energy into motion; a <strong>generator</strong> does the reverse using <strong>electromagnetic induction</strong>, discovered by Michael Faraday.</li>
</ul>

<h2>Practice Questions</h2>
<p><strong>1.</strong> What is the SI unit of electric current?</p>
<details><summary>Show answer</summary><p><strong>Ampere.</strong></p></details>
<p><strong>2.</strong> Which law of motion is also called the law of inertia?</p>
<details><summary>Show answer</summary><p>Newton's <strong>first</strong> law.</p></details>
<p><strong>3.</strong> A rocket rising from its launch pad is an example of which law of motion?</p>
<details><summary>Show answer</summary><p>Newton's <strong>third</strong> law: the exhaust gases are pushed down and the rocket is pushed up.</p></details>
<p><strong>4.</strong> The kilowatt-hour (kWh) is a unit of what?</p>
<details><summary>Show answer</summary><p><strong>Energy</strong> (1 kWh = 3.6 &times; 10<sup>6</sup> joules), not power.</p></details>
<p><strong>5.</strong> At which temperature do the Celsius and Fahrenheit scales show the same reading?</p>
<details><summary>Show answer</summary><p><strong>&minus;40</strong> degrees.</p></details>
<p><strong>6.</strong> At what temperature does water have its highest density?</p>
<details><summary>Show answer</summary><p><strong>4 &deg;C.</strong></p></details>
<p><strong>7.</strong> Why does the sky look blue?</p>
<details><summary>Show answer</summary><p>Because of the <strong>scattering</strong> of sunlight by the gases of the air; blue light is scattered much more than red.</p></details>
<p><strong>8.</strong> Which mirror is used as the rear-view mirror of a vehicle?</p>
<details><summary>Show answer</summary><p>A <strong>convex</strong> mirror, because it shows a wider field of view.</p></details>
<p><strong>9.</strong> Which lens corrects short-sightedness (myopia)?</p>
<details><summary>Show answer</summary><p>A <strong>concave</strong> (diverging) lens.</p></details>
<p><strong>10.</strong> Can sound travel through a vacuum?</p>
<details><summary>Show answer</summary><p><strong>No.</strong> Sound needs a medium such as air, water or a solid.</p></details>
<p><strong>11.</strong> Sound with a frequency above 20,000 Hz is called what?</p>
<details><summary>Show answer</summary><p><strong>Ultrasound.</strong> Bats and SONAR use it.</p></details>
<p><strong>12.</strong> State Ohm's law as a formula.</p>
<details><summary>Show answer</summary><p><strong>V = I &times; R</strong>: voltage equals current multiplied by resistance.</p></details>
<p><strong>13.</strong> How is an ammeter connected in a circuit?</p>
<details><summary>Show answer</summary><p>In <strong>series</strong>. A voltmeter is connected in parallel.</p></details>
<p><strong>14.</strong> What is the voltage and frequency of household electricity in India?</p>
<details><summary>Show answer</summary><p><strong>220 volts, 50 hertz.</strong></p></details>
<p><strong>15.</strong> An electric generator works on which principle?</p>
<details><summary>Show answer</summary><p><strong>Electromagnetic induction</strong>, discovered by Michael Faraday.</p></details>

<h2>Common Mistakes</h2>
<ul>
<li><strong>Mass and weight.</strong> Mass stays the same everywhere; weight changes with gravity.</li>
<li><strong>Light year.</strong> It is a distance, not a time.</li>
<li><strong>kWh and kW.</strong> The kilowatt is power; the kilowatt-hour is energy.</li>
<li><strong>Which lens for which defect.</strong> Myopia: concave. Hypermetropia: convex.</li>
</ul>

<h2>How to Study</h2>
<p>Read the NCERT science books of classes 6 to 10 chapter by chapter, and make a one-page sheet of units and their quantities. Most physics questions in these exams can be answered from those books. Chemistry and biology tutorials follow in this series; for the rest of the general awareness paper, revise our <a href="/content/guides/indian-geography-gk-practice/">geography of India</a> tutorial.</p>
""",
    },
    {
        'title': 'General Science Chemistry for Railway, SSC and Police Exams: Atom, Acids and Bases, Metals, Alloys and 15 Practice Questions',
        'slug': 'general-science-chemistry-gk-practice',
        'category': 'preparation',
        'published_date': datetime.date(2027, 1, 27),
        'excerpt': 'Chemistry questions in railway, SSC and police exams test the atom, acids and bases, common chemical names, metals, alloys and gases. Revise them at NCERT level, then try 15 practice questions.',
        'meta_description': 'General science chemistry for railway, SSC and police exams: atom, acids and bases, chemical names, metals, alloys and gases, with 15 practice questions.',
        'content': """<p>Chemistry questions in railway, SSC and police exams test everyday facts: the structure of the atom, acids and bases, common chemical names, metals and alloys, and the gases around us. This tutorial covers those topics at the level of NCERT class 6 to 10 science and ends with fifteen practice questions with answers.</p>

<h2>1. Matter and Its States</h2>
<ul>
<li>Matter exists as <strong>solid, liquid and gas</strong>. Solids have a fixed shape and volume; liquids have a fixed volume but take the shape of the container; gases have neither.</li>
<li><strong>Sublimation</strong> is a change from solid straight to gas without becoming liquid. Camphor, naphthalene balls and dry ice (solid carbon dioxide) sublime.</li>
<li><strong>Evaporation</strong> happens at the surface at any temperature and causes cooling, which is why sweating cools the body. <strong>Boiling</strong> happens throughout the liquid at a fixed temperature.</li>
</ul>

<h2>2. Structure of the Atom</h2>
<ul>
<li>An atom has a nucleus of <strong>protons</strong> (positive) and <strong>neutrons</strong> (no charge), with <strong>electrons</strong> (negative) around it.</li>
<li>J. J. Thomson discovered the <strong>electron</strong>, Ernest Rutherford showed the atom has a small dense <strong>nucleus</strong>, and James Chadwick discovered the <strong>neutron</strong>.</li>
<li><strong>Atomic number</strong> = number of protons. <strong>Mass number</strong> = protons + neutrons.</li>
<li><strong>Isotopes</strong> have the same atomic number but different mass numbers (for example, hydrogen, deuterium and tritium).</li>
</ul>

<h2>3. Acids, Bases and Salts</h2>
<ul>
<li>Acids turn blue litmus <strong>red</strong>; bases turn red litmus <strong>blue</strong>. The pH scale runs from 0 to 14, and <strong>7 is neutral</strong>.</li>
<li>Natural acids asked often: <strong>citric acid</strong> in lemons and oranges, <strong>acetic acid</strong> in vinegar, <strong>lactic acid</strong> in curd, <strong>formic acid</strong> in ant stings, <strong>tartaric acid</strong> in tamarind and <strong>oxalic acid</strong> in tomatoes. The stomach makes <strong>hydrochloric acid</strong>.</li>
<li>Common salts and their names: <strong>common salt</strong> sodium chloride (NaCl); <strong>baking soda</strong> sodium hydrogen carbonate (NaHCO<sub>3</sub>); <strong>washing soda</strong> sodium carbonate (Na<sub>2</sub>CO<sub>3</sub>&middot;10H<sub>2</sub>O); <strong>bleaching powder</strong> calcium oxychloride (CaOCl<sub>2</sub>); <strong>quicklime</strong> calcium oxide (CaO); <strong>slaked lime</strong> calcium hydroxide (Ca(OH)<sub>2</sub>).</li>
<li><strong>Plaster of Paris</strong> (CaSO<sub>4</sub>&middot;&frac12;H<sub>2</sub>O) is made by heating <strong>gypsum</strong> (CaSO<sub>4</sub>&middot;2H<sub>2</sub>O); it sets hard when mixed with water.</li>
<li>Antacids for acidity are mild bases, such as milk of magnesia (magnesium hydroxide).</li>
</ul>

<h2>4. Metals, Non-metals and Alloys</h2>
<ul>
<li><strong>Mercury</strong> is the only metal that is liquid at room temperature; <strong>bromine</strong> is the liquid non-metal.</li>
<li><strong>Silver</strong> is the best conductor of electricity, then copper. <strong>Tungsten</strong> has the highest melting point of the metals, so it is used for bulb filaments.</li>
<li><strong>Rust</strong> is hydrated iron oxide; iron rusts when it meets both air and water. <strong>Galvanisation</strong> coats iron with zinc to stop rusting.</li>
<li>Alloys: <strong>brass</strong> = copper + zinc; <strong>bronze</strong> = copper + tin; <strong>steel</strong> = iron + a little carbon; <strong>stainless steel</strong> adds chromium and nickel; <strong>solder</strong> = lead + tin.</li>
</ul>

<h2>5. Chemistry in Daily Life</h2>
<ul>
<li><strong>LPG</strong> is mainly butane (with propane). It has no smell of its own, so a strong-smelling compound (ethyl mercaptan) is added to make leaks noticeable.</li>
<li><strong>CNG</strong> is mainly <strong>methane</strong>.</li>
<li>Air is about <strong>78% nitrogen and 21% oxygen</strong>, with small amounts of argon and carbon dioxide.</li>
<li>The <strong>ozone layer</strong> (O<sub>3</sub>) in the stratosphere absorbs harmful ultraviolet rays. It was damaged mainly by <strong>CFCs</strong> once used in refrigerators and sprays.</li>
<li><strong>Carbon dioxide and methane</strong> are greenhouse gases. Nitrous oxide (N<sub>2</sub>O) is called <strong>laughing gas</strong>.</li>
<li><strong>Hard water</strong> contains salts of calcium and magnesium, which stop soap from lathering.</li>
</ul>

<h2>Practice Questions</h2>
<p><strong>1.</strong> Who discovered the neutron?</p>
<details><summary>Show answer</summary><p><strong>James Chadwick</strong> (1932).</p></details>
<p><strong>2.</strong> What does the atomic number of an element tell you?</p>
<details><summary>Show answer</summary><p>The number of <strong>protons</strong> in the nucleus of its atom.</p></details>
<p><strong>3.</strong> What are atoms of the same element with different mass numbers called?</p>
<details><summary>Show answer</summary><p><strong>Isotopes.</strong></p></details>
<p><strong>4.</strong> What is the pH of a neutral solution?</p>
<details><summary>Show answer</summary><p><strong>7.</strong> Below 7 is acidic and above 7 is basic.</p></details>
<p><strong>5.</strong> Which acid is found in an ant sting?</p>
<details><summary>Show answer</summary><p><strong>Formic acid</strong> (methanoic acid).</p></details>
<p><strong>6.</strong> Which acid is present in vinegar?</p>
<details><summary>Show answer</summary><p><strong>Acetic acid</strong> (ethanoic acid).</p></details>
<p><strong>7.</strong> What is the chemical name of baking soda?</p>
<details><summary>Show answer</summary><p><strong>Sodium hydrogen carbonate</strong> (sodium bicarbonate), NaHCO<sub>3</sub>.</p></details>
<p><strong>8.</strong> Plaster of Paris is made by heating which substance?</p>
<details><summary>Show answer</summary><p><strong>Gypsum</strong> (calcium sulphate dihydrate).</p></details>
<p><strong>9.</strong> Which metal is liquid at room temperature?</p>
<details><summary>Show answer</summary><p><strong>Mercury.</strong></p></details>
<p><strong>10.</strong> Which metal is used for the filament of electric bulbs, and why?</p>
<details><summary>Show answer</summary><p><strong>Tungsten</strong>, because of its very high melting point.</p></details>
<p><strong>11.</strong> What is galvanisation?</p>
<details><summary>Show answer</summary><p>Coating iron or steel with <strong>zinc</strong> to protect it from rusting.</p></details>
<p><strong>12.</strong> Brass is an alloy of which metals?</p>
<details><summary>Show answer</summary><p><strong>Copper and zinc.</strong> Bronze is copper and tin.</p></details>
<p><strong>13.</strong> What is the main component of CNG?</p>
<details><summary>Show answer</summary><p><strong>Methane.</strong></p></details>
<p><strong>14.</strong> Which gas makes up the largest share of the air?</p>
<details><summary>Show answer</summary><p><strong>Nitrogen</strong>, about 78%.</p></details>
<p><strong>15.</strong> Which chemicals were the main cause of damage to the ozone layer?</p>
<details><summary>Show answer</summary><p><strong>Chlorofluorocarbons (CFCs).</strong></p></details>

<h2>Common Mistakes</h2>
<ul>
<li><strong>Baking soda and washing soda.</strong> Baking soda is sodium hydrogen carbonate; washing soda is sodium carbonate.</li>
<li><strong>Brass and bronze.</strong> Brass has zinc; bronze has tin.</li>
<li><strong>The pH direction.</strong> A lower pH means a stronger acid, not a weaker one.</li>
</ul>

<h2>How to Study</h2>
<p>Write the common names and formulae on one page and revise it every few days: these lists give the most marks for the least effort. Revise our <a href="/content/guides/general-science-physics-gk-practice/">physics</a> tutorial too; biology follows next in this series.</p>
""",
    },
    {
        'title': 'General Science Biology for Railway, SSC and Police Exams: Cell, Human Body, Vitamins, Diseases, Plants and 15 Practice Questions',
        'slug': 'general-science-biology-gk-practice',
        'category': 'preparation',
        'published_date': datetime.date(2027, 1, 29),
        'excerpt': 'Biology gives the most general science questions in railway, SSC and police exams: the cell, human body, vitamins, diseases and plants. Revise them at NCERT level, then try 15 practice questions.',
        'meta_description': 'General science biology for railway, SSC and police exams: cell, human body, vitamins and minerals, diseases and plants, with 15 practice questions.',
        'content': """<p>Biology gives the largest share of general science questions in railway, SSC and police exams: the cell, the human body, nutrition, diseases and plants. This tutorial covers the facts asked most often, at the level of NCERT class 6 to 10 science, and ends with fifteen practice questions with answers.</p>

<h2>1. The Cell</h2>
<ul>
<li><strong>Robert Hooke</strong> first saw cells in 1665. The cell is the basic unit of life.</li>
<li>The <strong>nucleus</strong> controls the cell and holds its genetic material (DNA). <strong>Mitochondria</strong> release energy and are called the powerhouse of the cell. <strong>Ribosomes</strong> make proteins.</li>
<li>Plant cells have a <strong>cell wall</strong> made of cellulose and <strong>chloroplasts</strong> that contain chlorophyll; animal cells have neither.</li>
<li>Carl Linnaeus started the two-part (binomial) naming of living things; humans are <em>Homo sapiens</em>.</li>
</ul>

<h2>2. The Human Body</h2>
<ul>
<li>An adult has <strong>206 bones</strong>. The <strong>femur</strong> (thigh bone) is the longest and the <strong>stapes</strong> in the ear the smallest.</li>
<li>The <strong>skin</strong> is the largest organ and the <strong>liver</strong> the largest gland. The heart has <strong>four chambers</strong>.</li>
<li>Normal blood pressure is about <strong>120/80 mm Hg</strong>.</li>
<li><strong>Red blood cells</strong> carry oxygen using haemoglobin and live about 120 days; <strong>white blood cells</strong> fight infection; <strong>platelets</strong> help blood clot.</li>
<li>Blood group <strong>O</strong> is called the universal donor and <strong>AB</strong> the universal recipient.</li>
<li>The <strong>pancreas</strong> makes <strong>insulin</strong>; too little insulin leads to diabetes. The <strong>thyroid</strong> needs iodine to make its hormone.</li>
</ul>

<h2>3. Nutrition: Vitamins and Minerals</h2>
<ul>
<li><strong>Vitamin A</strong>: lack causes night blindness. <strong>Vitamin B1</strong>: beriberi. <strong>Vitamin C</strong>: scurvy (bleeding gums). <strong>Vitamin D</strong>: rickets (soft bones); the skin makes it in sunlight. <strong>Vitamin K</strong>: needed for blood clotting.</li>
<li>Vitamins A, D, E and K dissolve in fat; B and C dissolve in water.</li>
<li><strong>Iodine</strong> deficiency causes goitre; <strong>iron</strong> deficiency causes anaemia; severe <strong>protein</strong> deficiency in children causes kwashiorkor.</li>
</ul>

<h2>4. Diseases and Their Causes</h2>
<ul>
<li><strong>Bacterial</strong>: tuberculosis, typhoid, cholera, tetanus.</li>
<li><strong>Viral</strong>: polio, measles, chickenpox, rabies, AIDS (caused by HIV), dengue and COVID-19.</li>
<li><strong>Protozoan</strong>: malaria, caused by <em>Plasmodium</em> and spread by the female <strong>Anopheles</strong> mosquito. Dengue is spread by the <strong>Aedes</strong> mosquito.</li>
<li><strong>Edward Jenner</strong> made the first vaccine (against smallpox); <strong>Alexander Fleming</strong> discovered penicillin, the first antibiotic. Antibiotics act on bacteria, not on viruses.</li>
<li>The <strong>BCG</strong> vaccine is given against tuberculosis.</li>
</ul>

<h2>5. Plants</h2>
<ul>
<li><strong>Photosynthesis</strong>: green leaves use sunlight, carbon dioxide and water, with chlorophyll, to make food (glucose) and give out <strong>oxygen</strong>.</li>
<li><strong>Xylem</strong> carries water and minerals up from the roots; <strong>phloem</strong> carries food from the leaves.</li>
<li>Plants lose water through tiny pores (stomata) in the leaves; this is <strong>transpiration</strong>.</li>
<li><strong>Rhizobium</strong> bacteria in the root nodules of pulses (legumes) fix nitrogen from the air, which is why pulses enrich the soil.</li>
</ul>

<h2>Practice Questions</h2>
<p><strong>1.</strong> Who first saw and named the cell?</p>
<details><summary>Show answer</summary><p><strong>Robert Hooke</strong>, in 1665, in a thin slice of cork.</p></details>
<p><strong>2.</strong> Which cell part is called the powerhouse of the cell?</p>
<details><summary>Show answer</summary><p>The <strong>mitochondrion</strong> (plural mitochondria).</p></details>
<p><strong>3.</strong> Name two parts found in plant cells but not in animal cells.</p>
<details><summary>Show answer</summary><p>The <strong>cell wall</strong> and <strong>chloroplasts</strong>.</p></details>
<p><strong>4.</strong> How many bones does an adult human have?</p>
<details><summary>Show answer</summary><p><strong>206.</strong></p></details>
<p><strong>5.</strong> Which is the smallest bone in the human body?</p>
<details><summary>Show answer</summary><p>The <strong>stapes</strong>, in the middle ear.</p></details>
<p><strong>6.</strong> Which is the largest gland in the human body?</p>
<details><summary>Show answer</summary><p>The <strong>liver.</strong></p></details>
<p><strong>7.</strong> Which hormone controls blood sugar, and which organ makes it?</p>
<details><summary>Show answer</summary><p><strong>Insulin</strong>, made by the <strong>pancreas</strong>.</p></details>
<p><strong>8.</strong> Which blood cells help blood to clot?</p>
<details><summary>Show answer</summary><p><strong>Platelets.</strong></p></details>
<p><strong>9.</strong> Deficiency of which vitamin causes scurvy?</p>
<details><summary>Show answer</summary><p><strong>Vitamin C.</strong></p></details>
<p><strong>10.</strong> Deficiency of which vitamin causes rickets?</p>
<details><summary>Show answer</summary><p><strong>Vitamin D.</strong></p></details>
<p><strong>11.</strong> Lack of which mineral in the diet causes goitre?</p>
<details><summary>Show answer</summary><p><strong>Iodine.</strong></p></details>
<p><strong>12.</strong> Malaria is caused by which organism, and which insect spreads it?</p>
<details><summary>Show answer</summary><p>The protozoan <strong>Plasmodium</strong>, spread by the female <strong>Anopheles</strong> mosquito.</p></details>
<p><strong>13.</strong> Is tuberculosis caused by a bacterium or a virus?</p>
<details><summary>Show answer</summary><p>A <strong>bacterium</strong> (Mycobacterium tuberculosis). The BCG vaccine protects against it.</p></details>
<p><strong>14.</strong> Who discovered penicillin?</p>
<details><summary>Show answer</summary><p><strong>Alexander Fleming</strong> (1928).</p></details>
<p><strong>15.</strong> Which tissue carries water from the roots to the leaves of a plant?</p>
<details><summary>Show answer</summary><p><strong>Xylem.</strong> Phloem carries food.</p></details>

<h2>Common Mistakes</h2>
<ul>
<li><strong>Largest organ and largest gland.</strong> The skin is the largest organ; the liver is the largest gland.</li>
<li><strong>Malaria is not viral.</strong> It is caused by a protozoan; dengue is the viral one.</li>
<li><strong>Antibiotics and viruses.</strong> Antibiotics do not work against viral diseases.</li>
</ul>

<h2>How to Study</h2>
<p>Make tables: vitamin, deficiency disease and source; disease, cause and how it spreads. Biology repeats the same facts from year to year, so a revised table is worth many marks. See also our <a href="/content/guides/general-science-physics-gk-practice/">physics</a> and <a href="/content/guides/general-science-chemistry-gk-practice/">chemistry</a> tutorials.</p>
""",
    },
]


class Command(BaseCommand):
    help = 'Add scheduled guides; each appears on the site on its published_date'

    def handle(self, *args, **options):
        created = 0
        LIMITS = {f.name: f.max_length for f in Article._meta.fields if f.max_length}
        for data in SCHEDULED_GUIDES:
            # Postgres rejects over-long values and would stop the deploy; SQLite does not check
            too_long = [k for k, v in data.items() if isinstance(v, str) and LIMITS.get(k) and len(v) > LIMITS[k]]
            if too_long:
                self.stderr.write(f"  Skipped {data['slug']}: too long for the database: {', '.join(too_long)}")
                continue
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
                self.stdout.write(f'  Created: {obj.title[:60]} ({obj.published_date})')
            else:
                self.stdout.write(f'  Updated: {obj.title[:60]} ({obj.published_date})')

        self.stdout.write(self.style.SUCCESS(
            f'\nCompleted. {created} new guides created, {len(SCHEDULED_GUIDES) - created} updated.'
        ))
