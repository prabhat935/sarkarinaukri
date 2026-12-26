"""
Finds new notices on official recruitment websites and lists them in the
admin ("Official notices found") for the editor to review. It never publishes
anything: posts are still written by hand from the official PDF, which keeps
the site clear of Google's rules on automatically generated content.

Sources are public pages that the organisations publish for everyone. Sites
that refuse automated requests are not covered and are checked by hand: SSC
(JavaScript notice board), UPSC (its feed refuses automated clients) and RSSB
Rajasthan (its server needs an outdated TLS setting).

Run it with `python manage.py detect_notices`; the site also runs it in the
background at most once every 6 hours (see maybe_run_in_background).
"""
import html
import logging
import re
import threading
import time
from concurrent.futures import ThreadPoolExecutor
import urllib.request
from html.parser import HTMLParser
from urllib.parse import unquote, urldefrag, urljoin

logger = logging.getLogger(__name__)

USER_AGENT = 'Mozilla/5.0 (compatible; SarkariNaukriNoticeCheck/1.0; +https://www.sarkarinaukriresult.online/contact/)'
TIMEOUT = 15
WORKERS = 8  # pages read at the same time; reading is network wait, so this cuts a pass from ~12 to ~2 minutes
MAX_BYTES = 4 * 1024 * 1024
RUN_EVERY_SECONDS = 6 * 3600

# kind 'rss': items of an RSS feed; kind 'links': links on an HTML page that
# point to a PDF or whose text looks like a recruitment notice
# Links on an IBPS exam page that are notices: login pages on ibpsreg (results, call letters,
# score cards), PDFs, and the information handouts / cut-off pages on ibps.in
IBPS_EXAM_LINKS = r'ibpsreg\.ibps\.in|\.pdf|information-handout|cut-?off|score'

SOURCES = [
    # Competitor watch (see find_competitor_gaps): public RSS feeds of the big job portals. Only their
    # headlines are read, to learn which posts the site is missing; nothing from them is ever republished.
    {'name': 'Competitor FreeJobAlert', 'kind': 'rss_title', 'url': 'https://www.freejobalert.com/feed/'},
    {'name': 'Competitor SarkariResult', 'kind': 'rss_title', 'url': 'https://www.sarkariresult.com/feed/'},
    {'name': 'IBPS', 'kind': 'links', 'url': 'https://www.ibps.in/index.php/recruitment/',
     'only': r'ibpsreg\.ibps\.in|\.pdf'},
    {'name': 'BPSC', 'kind': 'links', 'url': 'https://bpsc.bihar.gov.in/'},
    {'name': 'RPSC', 'kind': 'links', 'url': 'https://rpsc.rajasthan.gov.in/'},
    {'name': 'RPSC', 'kind': 'links', 'url': 'https://rpsc.rajasthan.gov.in/viewcommon?Slice=RA'},
    {'name': 'MPPSC', 'kind': 'links', 'url': 'https://mppsc.mp.gov.in/'},
    {'name': 'MPPSC', 'kind': 'links', 'url': 'https://mppsc.mp.gov.in/Advertisement'},
    {'name': 'UKSSSC', 'kind': 'links', 'url': 'https://sssc.uk.gov.in/'},
    {'name': 'UKSSSC', 'kind': 'links', 'url': 'https://sssc.uk.gov.in/recruitment-notification/'},
    {'name': 'UPPSC', 'kind': 'links', 'url': 'https://uppsc.up.nic.in/'},
    {'name': 'DSSSB', 'kind': 'links', 'url': 'https://dsssb.delhi.gov.in/'},
    {'name': 'DSSSB', 'kind': 'links', 'url': 'https://dsssb.delhi.gov.in/dsssb-vacancies'},
    # Added 2026-12-07 after testing that each page can be read with a normal, secure connection
    {'name': 'CSBC Bihar', 'kind': 'links', 'url': 'https://csbc.bihar.gov.in/'},
    {'name': 'GPSC Gujarat', 'kind': 'links', 'url': 'https://gpsc.gujarat.gov.in/'},
    {'name': 'OJAS Gujarat', 'kind': 'links', 'url': 'https://ojas.gujarat.gov.in/'},
    {'name': 'HPSC Haryana', 'kind': 'links', 'url': 'https://hpsc.gov.in/'},
    {'name': 'CGPSC', 'kind': 'links', 'url': 'https://psc.cg.gov.in/'},
    {'name': 'OSSC Odisha', 'kind': 'links', 'url': 'https://www.ossc.gov.in/'},
    {'name': 'ISRO', 'kind': 'links', 'url': 'https://www.isro.gov.in/Careers.html'},
    {'name': 'ESIC', 'kind': 'links', 'url': 'https://www.esic.gov.in/recruitments'},
    {'name': 'NABARD', 'kind': 'links', 'url': 'https://www.nabard.org/careers-notices1.aspx?cid=693&id=26'},
    {'name': 'LIC', 'kind': 'links', 'url': 'https://licindia.in/careers'},
    {'name': 'Indian Navy', 'kind': 'links', 'url': 'https://www.joinindiannavy.gov.in/'},
    # Added 2026-12-12: IBPS posts results, call letters and score cards on each exam's own page,
    # not on /recruitment/ (the RRB PO prelims result of 11 Dec was missed). The current pages:
    {'name': 'IBPS RRB', 'kind': 'links', 'url': 'https://www.ibps.in/index.php/rural-bank-xv/',
     'only': IBPS_EXAM_LINKS},
    {'name': 'IBPS PO/MT', 'kind': 'links', 'url': 'https://www.ibps.in/index.php/management-trainees-xvi/',
     'only': IBPS_EXAM_LINKS},
    {'name': 'IBPS Clerk (CSA)', 'kind': 'links', 'url': 'https://www.ibps.in/index.php/clerical-cadre-xvi/',
     'only': IBPS_EXAM_LINKS},
    {'name': 'IBPS SO', 'kind': 'links', 'url': 'https://www.ibps.in/index.php/specialist-officers-xvi/',
     'only': IBPS_EXAM_LINKS},
    # ... and the index pages, so the next cycle's page (e.g. PO/MT XVII) shows up as new.
    # 'all': keep every matching link, since these labels ("CRP ... XVII") have no notice words.
    {'name': 'IBPS new cycle', 'kind': 'links', 'url': 'https://www.ibps.in/index.php/regional-rural-bank',
     'only': r'/rural-bank-x[a-z]*/?$', 'all': True},
    {'name': 'IBPS new cycle', 'kind': 'links', 'url': 'https://www.ibps.in/index.php/management-trainees',
     'only': r'/management-trainees-x[a-z]*/?$', 'all': True},
    {'name': 'IBPS new cycle', 'kind': 'links', 'url': 'https://www.ibps.in/index.php/clerical-cadre',
     'only': r'/clerical-cadre-x[a-z]*/?$', 'all': True},
    {'name': 'IBPS new cycle', 'kind': 'links', 'url': 'https://www.ibps.in/index.php/specialist-officers',
     'only': r'/specialist-officers-x[a-z]*/?$', 'all': True},
    # Added 2026-12-18 for bodies whose jobs are on the site, after testing each page loads with a
    # normal secure connection from India (whether Railway's servers can reach them shows in the
    # first run's report). Menu links on these pages are stored once as baseline and never shown.
    {'name': 'UP Police', 'kind': 'links', 'url': 'https://uppbpb.gov.in/Home/Notice'},
    {'name': 'UP Police', 'kind': 'links', 'url': 'https://uppbpb.gov.in/Home/DirectRecruitment'},
    {'name': 'UPESSC', 'kind': 'links', 'url': 'https://upessc.up.gov.in/'},
    {'name': 'UKPSC', 'kind': 'links', 'url': 'https://psc.uk.gov.in/candidate-corner/recruitment'},
    {'name': 'NHPC', 'kind': 'links', 'url': 'https://www.nhpcindia.com/welcome/job'},
    {'name': 'PSPCL', 'kind': 'links', 'url': 'https://www.pspcl.in/Recruitment'},
    {'name': 'Coconut Board', 'kind': 'links', 'url': 'https://www.coconutboard.gov.in/Vacancy.aspx'},
    {'name': 'Allahabad HC', 'kind': 'links', 'url': 'https://www.allahabadhighcourt.in/'},
    {'name': 'KVS', 'kind': 'links', 'url': 'https://kvsangathan.nic.in/en/recruitments/'},
    {'name': 'BSEH Haryana', 'kind': 'links', 'url': 'https://www.bseh.org.in/home'},
    # Added 2026-12-19: more state boards, central police forces, PSUs and high courts, each tested to
    # load with a normal secure connection and to list notices in plain HTML. Not added because they
    # failed that test (checked by hand instead): UPSSSC, RSSB, MPESB, Punjab SSSB, WBPSC, HPPSC (outdated
    # TLS), BEL, Coast Guard, KPSC, JKSSB, PGIMER, BPSSC (certificate does not verify), Supreme Court,
    # Kerala PSC (refuse automated clients), Army (503), HSSC, AIIMS, SBI, RBI, BHEL (JavaScript pages).
    {'name': 'BSSC Bihar', 'kind': 'links', 'url': 'https://bssc.bihar.gov.in/NoticeBoard.htm'},
    {'name': 'JSSC Jharkhand', 'kind': 'links', 'url': 'https://jssc.jharkhand.gov.in/'},
    {'name': 'TNPSC', 'kind': 'links', 'url': 'https://www.tnpsc.gov.in/English/Notification.aspx'},
    {'name': 'Punjab PSC', 'kind': 'links',
     'url': 'https://ppsc.gov.in/index.aspx?page=1486&tabid=43&tablinkid=4526&tablinkyes=1'},
    {'name': 'BSF', 'kind': 'links', 'url': 'https://rectt.bsf.gov.in/updates'},
    # by_title: its file links carry a token that changes on every request, so notices are told apart by title
    {'name': 'CISF', 'kind': 'links', 'url': 'https://cisfrectt.cisf.gov.in/', 'by_title': True},
    {'name': 'ITBP', 'kind': 'links', 'url': 'https://recruitment.itbpolice.nic.in/'},
    {'name': 'ITBP', 'kind': 'links', 'url': 'https://recruitment.itbpolice.nic.in/statics/results'},
    {'name': 'CRPF', 'kind': 'links', 'url': 'https://rect.crpf.gov.in/'},
    {'name': 'Coal India', 'kind': 'links', 'url': 'https://www.coalindia.in/career-cil/jobs-coal-india/'},
    {'name': 'ONGC', 'kind': 'links', 'url': 'https://ongcindia.com/web/eng/career/recruitment-notice'},
    {'name': 'ONGC', 'kind': 'links', 'url': 'https://ongcindia.com/web/eng/career/results'},
    {'name': 'CSIR', 'kind': 'links', 'url': 'https://www.csir.res.in/en/career-opportunities/recruitment'},
    {'name': 'Delhi HC', 'kind': 'links', 'url': 'https://delhihighcourt.nic.in/web/recruitment-results-current'},
    {'name': 'Patna HC', 'kind': 'links', 'url': 'https://patnahighcourt.gov.in/notices/recruitments'},
    {'name': 'Rajasthan HC', 'kind': 'links', 'url': 'https://hcraj.nic.in/hcraj/recruitment.php'},
    # Added 2026-12-25 at the user's request: state companies, health and medical bodies, the
    # Punjab and Haryana High Court and district administrations in UP, Haryana and Punjab, which
    # the big portals rarely cover. Each page was tested from India to load with a normal secure
    # connection. Not added (checked by hand): NHM Haryana (certificate does not verify), Punjab
    # Police (outdated TLS), HVPN, NHM Punjab and UP Metro (pages built by JavaScript), SGPGI (notices
    # open inside the page, no links), UPRVUNL (career page lists no links), BHU (bhu.ac.in/rac
    # redirects to an AngularJS page; its notices load by script, so the scan finds only menu links).
    {'name': 'UPPCL', 'kind': 'links', 'url': 'https://uppcl.org/uppcl/hi/page/vacancy-results'},
    {'name': 'UP NHM', 'kind': 'links', 'url': 'https://upnrhm.gov.in/'},
    {'name': 'UP Cooperative Bank', 'kind': 'links', 'url': 'https://upcbl.in/'},
    {'name': 'KGMU Lucknow', 'kind': 'links', 'url': 'https://www.kgmu.org/job.php'},
    {'name': 'AIIMS Gorakhpur', 'kind': 'links', 'url': 'https://aiimsgorakhpur.edu.in/current-notices'},
    {'name': 'AIIMS Rae Bareli', 'kind': 'links', 'url': 'https://aiimsrbl.edu.in/recruitments'},
    {'name': 'UHBVN Haryana', 'kind': 'links', 'url': 'https://www.uhbvn.org.in/career'},
    {'name': 'DHBVN Haryana', 'kind': 'links', 'url': 'https://www.dhbvn.org.in/web/portal/career'},
    {'name': 'Haryana Police', 'kind': 'links', 'url': 'https://haryanapolice.gov.in/'},
    {'name': 'Punjab and Haryana HC', 'kind': 'links', 'url': 'https://highcourtchd.gov.in/?mod=archive_recruit'},
    {'name': 'Punjab and Haryana HC', 'kind': 'links', 'url': 'https://highcourtchd.gov.in/?mod=archive_cra'},
    {'name': 'Punjab and Haryana HC', 'kind': 'links',
     'url': 'https://highcourtchd.gov.in/?mod=archive_recruit_judicial'},
    {'name': 'PSTCL Punjab', 'kind': 'links', 'url': 'https://pstcl.org/recruitindex_rec.aspx'},
    {'name': 'BFUHS Punjab', 'kind': 'links', 'url': 'https://bfuhs.ggsmch.org/university-recruitment/'},
    # District administration recruitment pages (contract posts in district hospitals, offices and
    # schemes). They share one layout: a table whose file links say only "View (… KB)", so the
    # notice title is taken from the table row.
    *[{'name': f'District {name}', 'kind': 'links', 'url': url} for name, url in [
        ('Lucknow (UP)', 'https://lucknow.nic.in/notice_category/recruitments/'),
        ('Varanasi (UP)', 'https://varanasi.nic.in/notice_category/recruitments/'),
        ('Kanpur Nagar (UP)', 'https://kanpurnagar.nic.in/notice_category/recruitment/'),
        ('Prayagraj (UP)', 'https://prayagraj.nic.in/notice_category/recruitment/'),
        ('Agra (UP)', 'https://agra.nic.in/notice_category/recruitment/'),
        ('Meerut (UP)', 'https://meerut.nic.in/notice_category/recruitment/'),
        ('Ghaziabad (UP)', 'https://ghaziabad.nic.in/notice_category/recruitment/'),
        ('Gorakhpur (UP)', 'https://gorakhpur.nic.in/notice_category/recruitment/'),
        ('Bareilly (UP)', 'https://bareilly.nic.in/notice_category/recruitment/'),
        ('Aligarh (UP)', 'https://aligarh.nic.in/notice_category/recruitment/'),
        ('Hisar (Haryana)', 'https://hisar.gov.in/notice_category/recruitment/'),
        ('Karnal (Haryana)', 'https://karnal.gov.in/notice_category/recruitment/'),
        ('Rohtak (Haryana)', 'https://rohtak.gov.in/notice_category/recruitment/'),
        ('Panipat (Haryana)', 'https://panipat.gov.in/notice_category/recruitment/'),
        ('Ludhiana (Punjab)', 'https://ludhiana.nic.in/notice_category/recruitment/'),
        ('Amritsar (Punjab)', 'https://amritsar.nic.in/notice_category/recruitment/'),
        ('Patiala (Punjab)', 'https://patiala.nic.in/notice_category/recruitment/'),
        ('Jalandhar (Punjab)', 'https://jalandhar.nic.in/notice_category/recruitment/'),
        ('Bathinda (Punjab)', 'https://bathinda.nic.in/notice_category/recruitment/'),
    ]],
]

# Pages Railway's servers (in the US) cannot read: they time out, refuse or fail the certificate check there,
# but load fine from India. A runner on the editor's own PC (tools/pc-runner) reads them and posts the
# headlines to /internal/ingest-notices/. The server's own run skips them. Tested 2026-12-26: 28 of the 31
# unreadable pages load from the PC. Still checked by hand: MPPSC (outdated TLS) and NABARD (times out).
PC_ONLY_URLS = {
    'https://rpsc.rajasthan.gov.in/',
    'https://rpsc.rajasthan.gov.in/viewcommon?Slice=RA',
    'https://gpsc.gujarat.gov.in/',
    'https://ojas.gujarat.gov.in/',
    'https://hpsc.gov.in/',
    'https://psc.cg.gov.in/',
    'https://www.ossc.gov.in/',
    'https://www.esic.gov.in/recruitments',
    'https://www.joinindiannavy.gov.in/',
    'https://upessc.up.gov.in/',
    'https://psc.uk.gov.in/candidate-corner/recruitment',
    'https://www.coconutboard.gov.in/Vacancy.aspx',
    'https://bssc.bihar.gov.in/NoticeBoard.htm',
    'https://jssc.jharkhand.gov.in/',
    'https://www.tnpsc.gov.in/English/Notification.aspx',
    'https://ppsc.gov.in/index.aspx?page=1486&tabid=43&tablinkid=4526&tablinkyes=1',
    'https://rectt.bsf.gov.in/updates',
    'https://cisfrectt.cisf.gov.in/',
    'https://recruitment.itbpolice.nic.in/',
    'https://recruitment.itbpolice.nic.in/statics/results',
    'https://rect.crpf.gov.in/',
    'https://patnahighcourt.gov.in/notices/recruitments',
    'https://uppcl.org/uppcl/hi/page/vacancy-results',
    'https://haryanapolice.gov.in/',
    'https://highcourtchd.gov.in/?mod=archive_recruit',
    'https://highcourtchd.gov.in/?mod=archive_cra',
    'https://highcourtchd.gov.in/?mod=archive_recruit_judicial',
    'https://pstcl.org/recruitindex_rec.aspx',
}
PC_SLOT_OFFSET = 10 ** 14  # PC runner runs have slot -(PC_SLOT_OFFSET + ms), so they can be told apart


def pc_sources():
    return [s for s in SOURCES if s['url'] in PC_ONLY_URLS]


# Text that marks a link as a recruitment-related notice (English and Hindi)
WANTED = re.compile(
    r'advert|recruit|vacanc|notification|notice|result|admit|call letter|answer key|exam|'
    r'interview|selection|merit list|syllabus|'
    r'भर्ती|विज्ञापन|परिणाम|प्रवेश पत्र|परीक्षा|सूचना|अधिसूचना|रिक्त',
    re.I)
# Link texts that say nothing about the notice ("View (569 KB)", "Download", "Click here")
UNINFORMATIVE = re.compile(r'\s*(view|download|click here|open|pdf|\(?\d+(\.\d+)?\s*[kmg]b)\b', re.I)
UNWANTED = re.compile(r'tender|\brti\b|annual report|budget|e-?auction|quotation|right to information', re.I)


class _Links(HTMLParser):
    """Collects (href, link text). For each link it also keeps the text of its table
    row before the link (in self.contexts), because district sites label every file
    "View (569 KB)" and put the notice title in the row's other cells."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links, self.contexts, self._href, self._text, self._row = [], [], None, [], []

    def handle_starttag(self, tag, attrs):
        if tag == 'tr':
            self._row = []
        if tag == 'a':
            self._href = dict(attrs).get('href')
            self._text = []

    def handle_data(self, data):
        if self._href is not None:
            self._text.append(data)
        else:
            self._row.append(data)

    def handle_endtag(self, tag):
        if tag == 'a' and self._href is not None:
            self.links.append((self._href, ' '.join(''.join(self._text).split())))
            self.contexts.append(' '.join(' '.join(self._row).split())[:240])
            self._href = None


def _fetch(url):
    # The checker identifies itself honestly. If a site refuses it or its
    # certificate does not verify, the source is reported as unreadable and
    # left for a manual check; we do not work around a site's restrictions.
    req = urllib.request.Request(url, headers={'User-Agent': USER_AGENT, 'Accept-Language': 'en-IN,en;q=0.8'})
    resp = urllib.request.urlopen(req, timeout=TIMEOUT)
    data = resp.read(MAX_BYTES)
    charset = resp.headers.get_content_charset() or 'utf-8'
    return data.decode(charset, errors='replace')


def _title_from_url(url):
    name = url.rstrip('/').rsplit('/', 1)[-1]
    name = re.sub(r'\.pdf$', '', name, flags=re.I)
    return re.sub(r'[_\-]+', ' ', unquote(name)).strip() or url


def _items_rss(text, source):
    items = []
    for block in re.findall(r'<item>(.*?)</item>', text, re.S):
        link = re.search(r'<link>\s*(.*?)\s*</link>', block, re.S)
        if not link or not link.group(1).startswith('http'):
            continue
        desc = re.search(r'<(?:guid|description)>\s*(.*?)\s*</(?:guid|description)>', block, re.S)
        title = html.unescape(desc.group(1)) if desc else _title_from_url(link.group(1))
        items.append((link.group(1).strip(), title))
    return items


def _items_rss_title(text, source):
    """RSS items as (link, title) taken from each item's <title>."""
    items = []
    for block in re.findall(r'<item>(.*?)</item>', text, re.S):
        link = re.search(r'<link>\s*(.*?)\s*</link>', block, re.S)
        title = re.search(r'<title>\s*(?:<!\[CDATA\[)?(.*?)(?:\]\]>)?\s*</title>', block, re.S)
        if link and title and link.group(1).startswith('http'):
            items.append((link.group(1).strip(), html.unescape(' '.join(title.group(1).split()))))
    return items


def _items_links(text, source):
    parser = _Links()
    parser.feed(text)
    only = re.compile(source['only'], re.I) if source.get('only') else None
    items = []
    for (href, label), context in zip(parser.links, parser.contexts):
        if not href or href.startswith(('#', 'mailto:', 'tel:', 'javascript:')):
            continue
        url = urldefrag(urljoin(source['url'], href.strip()))[0]
        if not url.startswith('http'):
            continue
        is_pdf = url.lower().endswith('.pdf')
        hay = f'{label} {url}'
        if only and not only.search(url):
            continue
        if not (is_pdf or source.get('all') or WANTED.search(label)) or UNWANTED.search(hay):
            continue
        if context and (len(label) < 8 or UNINFORMATIVE.match(label)):
            title = context
        else:
            title = label if len(label) >= 8 else _title_from_url(url)
        items.append((url, title))
    return items


def check_source(source):
    """Returns the (url, title) pairs currently listed by one source."""
    try:
        text = _fetch(source['url'])
    except Exception as e:
        # IBPS now and then breaks off the secure handshake; retry that once after a pause
        # (not timeouts or unreachable sites, which would only make every run slower)
        if 'SSL' not in str(e):
            raise
        time.sleep(5)
        text = _fetch(source['url'])
    parse = {'rss': _items_rss, 'rss_title': _items_rss_title}.get(source['kind'], _items_links)
    seen, out = set(), []
    for url, title in parse(text, source):
        if url not in seen and len(url) <= 600:
            seen.add(url)
            out.append((url, title[:300]))
    return out


def fetch_all(sources):
    """Reads every source, WORKERS at a time, and returns [(items, error)] in the same order. Only
    the network reading happens in threads; all database work stays in the calling thread."""
    def one(source):
        try:
            return check_source(source), None
        except Exception as e:
            return [], e
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        return list(pool.map(one, sources))


def _ignore_repeated_titles(source):
    """For pages whose links change on every read: marks 'new' rows that repeat the title of an
    earlier row of the same page as 'ignored' (clears duplicates stored before this check existed)."""
    from .models import DetectedNotice
    first, repeats = {}, []
    for pk, title, status in DetectedNotice.objects.filter(page=source['url']).order_by('id') \
            .values_list('id', 'title', 'status'):
        if title in first and status == 'new':
            repeats.append(pk)
        else:
            first.setdefault(title, pk)
    if repeats:
        DetectedNotice.objects.filter(pk__in=repeats).update(status='ignored')


def store_source(source, items, stored_pages, run):
    """Stores the links of one successfully read source that are not known yet. Returns the report
    line and how many new notices (not baseline) were stored."""
    from .models import DetectedNotice, DetectorRun
    # A page counts as checked before if notices from it are stored, or if an earlier finished
    # run read it successfully (its report line then starts with a link count). The stored-pages
    # check is one query per run; the report search only runs for pages that listed nothing yet.
    first_time = source['url'] not in stored_pages and not DetectorRun.objects.filter(
        finished_at__isnull=False, report__regex=r'\(' + re.escape(source['url']) + r'\): [0-9]'
    ).exclude(pk=run.pk).exists()
    known = set(DetectedNotice.objects.filter(url__in=[u for u, _ in items]).values_list('url', flat=True))
    if source.get('by_title'):
        _ignore_repeated_titles(source)
        seen = set(DetectedNotice.objects.filter(page=source['url']).values_list('title', flat=True))
        fresh = []
        for u, t in items:
            if u not in known and t not in seen:
                seen.add(t)
                fresh.append((u, t))
    else:
        fresh = [(u, t) for u, t in items if u not in known]
    DetectedNotice.objects.bulk_create(
        [DetectedNotice(source=source['name'], page=source['url'], url=u, title=t,
                        status='baseline' if first_time else 'new')
         for u, t in fresh],
        ignore_conflicts=True,
    )
    line = (f"{source['name']} ({source['url']}): {len(items)} links, {len(fresh)} new"
            + (' (first check: stored as baseline)' if first_time and fresh else ''))
    return line, (0 if first_time else len(fresh))


def pc_runner_silence(hours=12):
    """A report line if the PC runner has reported before but not for `hours`; '' otherwise."""
    from django.utils import timezone
    from .models import DetectorRun
    last = (DetectorRun.objects.filter(slot__lt=-PC_SLOT_OFFSET // 2, finished_at__isnull=False)
            .order_by('-started_at').first())
    if not last:
        return ''
    gap = (timezone.now() - last.finished_at).total_seconds() / 3600
    if gap < hours:
        return ''
    return f'PC runner has not reported for {int(gap)} hours: {len(PC_ONLY_URLS)} pages are not being checked'


def run_detection(run=None):
    """Checks every source and stores links not seen before. The first time a
    source works, everything it lists is stored as 'baseline' so the review
    list starts empty instead of holding years of old notices."""
    from django.utils import timezone
    from .models import DetectedNotice, DetectorRun

    if run is None:
        run = DetectorRun.objects.create(slot=-int(time.time() * 1000))  # manual runs use a negative slot
    lines, new_total = [], 0
    stored_pages = set(DetectedNotice.objects.values_list('page', flat=True).distinct())
    server_sources = [src for src in SOURCES if src['url'] not in PC_ONLY_URLS]
    fetched = fetch_all(server_sources)
    for source, (items, e) in zip(server_sources, fetched):
        if e is not None:  # one broken site must not stop the others
            lines.append(f"{source['name']} ({source['url']}): could not read ({type(e).__name__}: {str(e)[:120]})")
            continue
        line, fresh_count = store_source(source, items, stored_pages, run)
        lines.append(line)
        new_total += fresh_count
    stale = pc_runner_silence()
    if stale:
        lines.append(stale)
    try:
        gaps = find_competitor_gaps(run)
        if gaps:
            lines.append(f'Competitor posts with nothing on the site: {gaps}')
    except Exception as e:
        logger.exception('Competitor gap check failed')
        lines.append(f'Competitor gap check failed ({type(e).__name__})')
    try:
        matched = match_notices()
        if matched:
            lines.append(f'Matched to jobs on the site: {matched}')
    except Exception as e:  # matching is a helper; never lose the run's report over it
        logger.exception('Notice matching failed')
        lines.append(f'Matching to jobs failed ({type(e).__name__})')
    run.finished_at = timezone.now()
    run.new_count = new_total
    run.report = '\n'.join(lines)
    run.save(update_fields=['finished_at', 'new_count', 'report'])
    logger.info('Notice check done: %s new. %s', new_total, ' | '.join(lines))
    try:
        send_new_notice_alert(run)
    except Exception:  # an alert problem must never lose the run
        logger.exception('Notice alert failed')
    return run



# ---------------------------------------------------------------------------
# Competitor gap watch
#
# New headlines from the competitor feeds are compared with what the site already
# has of the same kind (job, result, admit card, answer key). Headlines the site
# does not seem to cover stay 'new' with source "Competitor ..." and are sent to
# the editor as "competitor has this, you don't"; covered ones are set to 'ignored'.
# The comparison is by shared telling words, so it can be wrong either way: it is
# a prompt to look, never a decision.

COMPETITOR_PREFIX = 'Competitor '
_GAP_NOISE = {
    'and', 'of', 'the', 'for', 'in', 'to', 'recruitment', 'online', 'form', 'forms', 'posts', 'post', 'vacancy',
    'vacancies', 'notification', 'advt', 'no', 'various', 'apply', 'last', 'seats', 'via', 'through', 'exam',
    'examination', 'revised', 'new',
    'result', 'results', 'out', 'download', 'pdf', 'check', 'here', 'direct', 'link', 'admit', 'card', 'cards',
    'answer', 'key', 'hall', 'ticket', 'call', 'letter', 'merit', 'list', 'cut', 'off', 'marks', 'score',
    'released', 'declared', 'notice', 'official', 'latest', 'full', 'details', 'check', 'now', 'cbt', 'stage',
    'phase', 'part', 'final', 'provisional', 'selection', 'city', 'intimation', 'slip', 'date', 'schedule',
    'mains', 'prelims', 'preliminary', 'main', 'tier', 'with', 'from', 'on', 'at', 'by', 'is', 'are', 'a'}
_SKIP_KIND = re.compile(r'yojana|yojna|scholarship|admission|syllabus|scheme|\bcuet\b|\bneet\b|\bjee\b|'
                        r'time ?table|date sheet|board exam', re.I)
_KINDS = [('result', re.compile(r'result|merit list|selection list|cut ?off|score ?card', re.I)),
          ('admit', re.compile(r'admit card|hall ticket|call letter|intimation slip|city intimation', re.I)),
          ('key', re.compile(r'answer key|response sheet', re.I))]


def _kind_of(title):
    for kind, rx in _KINDS:
        if rx.search(title):
            return kind
    return 'job'


def _tokens(text):
    return {w for w in _norm(text).split() if w not in _GAP_NOISE and not re.fullmatch(r'20\d\d(-\d+)?', w)
            and len(w) > 1}


def _site_token_sets():
    """Token sets of the site's posts, by kind."""
    import datetime
    from django.utils import timezone
    from .models import AdmitCard, AnswerKey, ExamResult, JobPosting
    since = timezone.now() - datetime.timedelta(days=500)
    sets = {'job': [], 'result': [], 'admit': [], 'key': []}
    for j in JobPosting.objects.filter(created_at__gte=since).select_related('organization') \
            .only('title', 'organization__name', 'organization__slug'):
        sets['job'].append(_tokens(f'{j.title} {j.organization.name} {j.organization.slug}'))
    for kind, model in (('result', ExamResult), ('admit', AdmitCard), ('key', AnswerKey)):
        for r in model.objects.filter(created_at__gte=since).select_related('organization') \
                .only('exam_name', 'organization__name', 'organization__slug'):
            sets[kind].append(_tokens(f'{r.exam_name} {r.organization.name} {r.organization.slug}'))
    # a result/admit card is also usually mentioned by the job it belongs to
    for kind in ('result', 'admit', 'key'):
        sets[kind].extend(sets['job'])
    return sets


def is_covered(title, sets):
    toks = _tokens(title)
    if len(toks) < 2:
        return True  # too little to compare; do not nag about it
    need = min(3, len(toks))
    return any(len(toks & s) >= need for s in sets[_kind_of(title)])


def find_competitor_gaps(run):
    """Sorts this run's new competitor headlines into gaps (kept 'new') and covered ('ignored')."""
    from .models import DetectedNotice
    fresh = list(DetectedNotice.objects.filter(status='new', found_at__gte=run.started_at,
                                               source__startswith=COMPETITOR_PREFIX))
    if not fresh:
        return 0
    sets = _site_token_sets()
    gaps = 0
    for n in fresh:
        if _SKIP_KIND.search(n.title) or is_covered(n.title, sets):
            n.status = 'ignored'
            n.save(update_fields=['status'])
        else:
            gaps += 1
    return gaps

# ---------------------------------------------------------------------------
# Instant alert to the editor (private Telegram bot) and the cron endpoint
#
# Set TELEGRAM_ALERT_BOT_TOKEN and TELEGRAM_ALERT_CHAT_ID (your own chat with
# a private bot, not the public channel) to get a message the moment a check
# finds new notices. Without them nothing is sent.

TELEGRAM_LIMIT = 3800
MAX_ALERT_ITEMS = 40


def send_telegram(text):
    import json
    import os
    token = os.environ.get('TELEGRAM_ALERT_BOT_TOKEN', '').strip()
    chat = os.environ.get('TELEGRAM_ALERT_CHAT_ID', '').strip()
    if not token or not chat:
        return False
    body = json.dumps({'chat_id': chat, 'text': text, 'disable_web_page_preview': True}).encode()
    req = urllib.request.Request(f'https://api.telegram.org/bot{token}/sendMessage', data=body,
                                 headers={'Content-Type': 'application/json'})
    urllib.request.urlopen(req, timeout=20).read()
    return True


def send_new_notice_alert(run):
    """Messages the editor the notices this run found, those tied to a job already on the site first."""
    from .models import DetectedNotice
    base = DetectedNotice.objects.filter(status='new', found_at__gte=run.started_at).select_related('job')
    _send_list(list(base.exclude(source__startswith=COMPETITOR_PREFIX)
                    .order_by('-job_id', 'source')[:MAX_ALERT_ITEMS + 1]), 'new official notice(s)')
    _send_list(list(base.filter(source__startswith=COMPETITOR_PREFIX)
                    .order_by('source')[:MAX_ALERT_ITEMS + 1]),
               'post(s) a competitor has and the site seems not to (check, then write from the official notice)')


def _send_list(notices, what):
    if not notices:
        return
    more = len(notices) > MAX_ALERT_ITEMS
    entries = []
    for n in notices[:MAX_ALERT_ITEMS]:
        tag = f'\n   -> for job: {n.job.title[:70]}' if n.job_id else ''
        entries.append(f'[{n.source}] {n.title[:140]}{tag}\n   {n.url}')
    header = f'{min(len(notices), MAX_ALERT_ITEMS)}{"+" if more else ""} {what}:'
    chunks, current = [], header
    for e in entries:
        if len(current) + len(e) + 2 > TELEGRAM_LIMIT:
            chunks.append(current)
            current = e
        else:
            current += '\n\n' + e
    chunks.append(current)
    for c in chunks:
        send_telegram(c)


def _cron_key_ok(request):
    import hmac
    import os
    secret = os.environ.get('DETECTOR_CRON_KEY') or os.environ.get('DIGEST_CRON_KEY', '')
    given = request.headers.get('X-Cron-Key') or request.GET.get('key', '')
    return len(secret) >= 16 and hmac.compare_digest(given.encode(), secret.encode())


def run_detector_view(request):
    """GET/POST /internal/run-detector/ with the secret in header X-Cron-Key (or ?key=), meant for an
    outside scheduler every 15 minutes. 404 unless DETECTOR_CRON_KEY (or DIGEST_CRON_KEY) is set."""
    import datetime
    import hmac
    import os
    from django.http import Http404, JsonResponse
    from django.utils import timezone
    from django.db import connection
    from .models import DetectorRun

    if not _cron_key_ok(request):
        raise Http404()
    if request.GET.get('test') == '1':
        # Sends one line to the editor's bot to prove the setup works; starts no check
        try:
            sent = send_telegram('Alerts are working: the notice checker can reach this chat.')
        except Exception as e:
            return JsonResponse({'sent': False, 'error': f'{type(e).__name__}: {str(e)[:120]}'}, status=502)
        if not sent:
            return JsonResponse({'sent': False, 'error': 'TELEGRAM_ALERT_BOT_TOKEN or TELEGRAM_ALERT_CHAT_ID is not set'},
                                status=503)
        return JsonResponse({'sent': True})
    recent = timezone.now() - datetime.timedelta(minutes=15)
    if DetectorRun.objects.filter(finished_at__isnull=True, started_at__gte=recent).exists():
        return JsonResponse({'started': False, 'reason': 'a check is still running'}, status=409)
    run = DetectorRun.objects.create(slot=-int(time.time() * 1000))  # outside runs use a negative slot

    def work():
        try:
            run_detection(run)
        except Exception:
            logger.exception('Notice check failed')
        finally:
            connection.close()

    threading.Thread(target=work, name='notice-detector-cron', daemon=True).start()
    return JsonResponse({'started': True}, status=202)


# ---------------------------------------------------------------------------
# Matching new notices to jobs already on the site
#
# Each job has match words: the editor's own (JobPosting.watch_words) plus the
# advertisement numbers found in its title, source line and update note, such
# as "87/UKSSSC/2026" or "CRP-CSA-XVI". A new notice is tied to a job when one
# of those words is in the notice's title or link AND the notice comes from that
# job's own body, so a common number like "01/2026" cannot pull in another
# board's notice. Jobs stay watched for a year after applications close, so
# their admit cards, answer keys and results are flagged too. Matching only
# labels notices in the admin and the feed; it never changes a public page.

WATCH_DAYS_AFTER_CLOSE = 365

ADVT_NO = re.compile(
    r'(?:advt|advertisement|notification|notice|vigyapan|विज्ञापन)\.?\s*(?:no\.?|number|संख्या|सं\.?)?\s*[:.\-]?\s*'
    r'([A-Za-z0-9]+(?:\s*[/\-]\s*[A-Za-z0-9.]+)+)', re.I)
CRP_CODE = re.compile(r'\bCRP[\s\-]*[A-Z]+(?:[\s\-]+[A-Z]+)*[\s\-]+[XVIL]+\b')
CEN_NO = re.compile(r'\bCEN\s*(?:No\.?)?\s*\d+\s*/\s*\d{4}', re.I)

# Words in a source's name that say nothing about which body it is
_GENERIC = {'new', 'cycle', 'indian', 'india', 'bihar', 'gujarat', 'haryana', 'odisha', 'police', 'board',
            'the', 'and', 'of', 'punjab', 'district', 'uttar', 'pradesh'}
# Source names whose body appears under another name in the site's organisations
SOURCE_ORG_KEYS = {
    'UP Police': ['upprb', 'uppbpb', 'police recruitment and promotion board'],
    'Allahabad HC': ['allahabad high court', 'allahabad hc'],
    'Coconut Board': ['coconut'],
    'BSEH Haryana': ['bseh', 'school education haryana'],
    'Indian Navy': ['navy'],
    'CSBC Bihar': ['csbc', 'constables'],
    'OJAS Gujarat': ['gsssb', 'ojas', 'gujarat subordinate'],
    'Punjab and Haryana HC': ['punjab and haryana high court', 'high court of punjab', 'highcourtchd'],
    'UP NHM': ['national health mission', 'upnrhm', 'nhm'],
    'UP Cooperative Bank': ['cooperative bank', 'upcbl'],
    'KGMU Lucknow': ['kgmu', 'king george'],
    'BFUHS Punjab': ['bfuhs', 'baba farid'],
}


_FILLER = {'and', 'of', 'the', 'for', 'in', 'to'}
# Title words that say nothing about which post it is
_TITLE_NOISE = _FILLER | {'recruitment', 'online', 'form', 'forms', 'posts', 'post', 'vacancy', 'vacancies',
                          'notification', 'advt', 'no', 'various', 'apply', 'last', 'date', 'seats', 'via',
                          'through', 'exam', 'examination', 'revised', 'new'}


def _norm(text):
    """Lower case, punctuation and filler words ('and', 'of') dropped, padded so ' 27 2026 ' only
    matches whole words. Notice titles and match words go through the same function."""
    words = re.findall(r'[a-z0-9\u0900-\u097f]+', (text or '').lower())
    return ' ' + ' '.join(w for w in words if w not in _FILLER) + ' '


def title_phrase(job):
    """The first three telling words of the job title, e.g. 'exploration excavation officer' for
    'BPSC Exploration and Excavation Officer / ... Recruitment 2026', so notices that name the post
    without an advertisement number are matched too."""
    head = re.split(r'[:(]', job.title or '', 1)[0]
    org = job.organization
    org_words = set(_norm(f'{org.slug} {org.name}').split()) if org else set()
    org_words |= {w for w in (org.slug.split('-') if org else [])}
    words = [w for w in _norm(head).split()
             if w not in _TITLE_NOISE and w not in org_words and not w.isdigit()]
    phrase = ' '.join(words[:3])
    return phrase if len(words) >= 2 and len(phrase) >= 10 else ''


def _domain(url):
    from urllib.parse import urlsplit
    host = urlsplit(url or '').netloc.lower().split(':')[0]
    return host[4:] if host.startswith('www.') else host


def job_watch_words(job):
    """Normalised match words for one job: the editor's own, then advertisement numbers and IBPS
    CRP codes found in the job's own text. Very short words are dropped as too likely to clash."""
    words = [w for w in re.split(r'[,;\n]', job.watch_words or '')]
    text = ' '.join([job.title or '', job.source_notice or '', job.update_note or ''])
    advts = ADVT_NO.findall(text)
    words += advts + CRP_CODE.findall(text) + CEN_NO.findall(text)
    # Boards often give only the number in a notice title, as in "(Advt No.-84)" for 84/UKSSSC/2026
    for a in advts:
        first = re.match(r'\s*(\d+)\s*/\s*[A-Za-z]', a)
        if first:
            words.append(f'advt no {first.group(1)}')
    words.append(title_phrase(job))
    out = []
    for w in words:
        n = _norm(w)
        if (len(n.strip()) >= 4 and re.search(r'[0-9]', n)) or len(n.strip()) >= 8:
            if n not in out:
                out.append(n)
    return out


def source_fits_job(source, page, url, job):
    """True if a notice found on `page` of `source` can belong to `job`'s organisation."""
    link = _domain(job.application_link)
    if link and link in {_domain(page), _domain(url)}:
        return True
    org = job.organization
    org_text = _norm(f'{org.slug} {org.name} {getattr(org, "website", "") or ""}') if org else ' '
    if org and getattr(org, 'website', '') and _domain(org.website) in {_domain(page), _domain(url)}:
        return True
    keys = SOURCE_ORG_KEYS.get(source)
    if keys is None:
        if source.startswith('IBPS'):
            keys = ['ibps']
        else:
            keys = [w for w in _norm(source).split() if len(w) >= 3 and w not in _GENERIC]
    return any(_norm(k) in org_text for k in keys)


def watched_jobs():
    """Written-up jobs that are open or closed within the last year (their admit cards and results
    still come). Old placeholder listings without a real description are left out."""
    import datetime
    from django.db.models import Q
    from .models import GENERIC_DESCRIPTION_MARKER, JobPosting
    since = datetime.date.today() - datetime.timedelta(days=WATCH_DAYS_AFTER_CLOSE)
    return (JobPosting.objects.select_related('organization')
            .filter(Q(application_end_date__isnull=True) | Q(application_end_date__gte=since))
            .exclude(description__contains=GENERIC_DESCRIPTION_MARKER))


def best_job_for(notice, jobs_with_words):
    """The job whose longest match word is in the notice, or (None, '')."""
    hay = _norm(notice.title) + _norm(unquote(notice.url)) + _norm(notice.page)
    best, best_word = None, ''
    for job, words in jobs_with_words:
        for w in words:
            if w in hay and len(w) > len(best_word) and source_fits_job(notice.source, notice.page, notice.url, job):
                best, best_word = job, w
    return best, best_word.strip()


def match_notices(queryset=None):
    """Ties new, not yet matched notices to jobs. Returns how many were matched."""
    from .models import DetectedNotice
    if queryset is None:
        queryset = DetectedNotice.objects.filter(status='new', job__isnull=True)
    jobs = [(j, job_watch_words(j)) for j in watched_jobs()]
    jobs = [(j, w) for j, w in jobs if w]
    count = 0
    for notice in queryset:
        job, word = best_job_for(notice, jobs)
        if job:
            notice.job, notice.matched_on = job, word[:100]
            notice.save(update_fields=['job', 'matched_on'])
            count += 1
    return count


_last_look = 0.0
_look_lock = threading.Lock()


def maybe_run_in_background():
    """Called on page requests. At most every 10 minutes per process it checks
    whether the current 6-hour slot has had a run; if not, it claims the slot
    (unique in the database, so only one process wins) and runs the check in a
    background thread."""
    global _last_look
    now = time.time()
    with _look_lock:
        if now - _last_look < 600:
            return
        _last_look = now
    try:
        from django.db import IntegrityError, transaction
        from .models import DetectorRun
        slot = int(now // RUN_EVERY_SECONDS)
        if DetectorRun.objects.filter(slot=slot).exists():
            return
        with transaction.atomic():
            run = DetectorRun.objects.create(slot=slot)
    except IntegrityError:
        return  # another process started this slot's run
    except Exception:
        logger.exception('Notice check scheduling failed')
        return

    def work():
        from django.db import connection
        try:
            run_detection(run)
        except Exception:
            logger.exception('Notice check failed')
        finally:
            connection.close()

    threading.Thread(target=work, name='notice-detector', daemon=True).start()


class NoticeDetectorMiddleware:
    """Starts the background notice check when it is due. Adds no work to the
    request itself beyond a timestamp comparison."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        maybe_run_in_background()
        return response


MAX_INGEST_ITEMS = 2000
MAX_INGEST_BYTES = 4 * 1024 * 1024


def ingest_notices_view(request):
    """POST /internal/ingest-notices/ (same X-Cron-Key as the detector; exempted from CSRF in urls.py).
    The PC runner sends what it read from the pages in PC_ONLY_URLS:
    {"results": [{"url": ..., "items": [[link, title], ...], "error": null}]}.
    Only known page addresses are accepted, and the source name always comes from the server's own list."""
    import json
    from django.http import Http404, JsonResponse
    from django.utils import timezone
    from .models import DetectedNotice, DetectorRun
    if request.method != 'POST' or not _cron_key_ok(request):
        raise Http404()
    if int(request.META.get('CONTENT_LENGTH') or 0) > MAX_INGEST_BYTES:
        return JsonResponse({'error': 'body too large'}, status=413)
    try:
        results = json.loads(request.body)['results']
        assert isinstance(results, list)
    except Exception:
        return JsonResponse({'error': 'expected {"results": [...]}'}, status=400)
    by_url = {s['url']: s for s in pc_sources()}
    run = DetectorRun.objects.create(slot=-(PC_SLOT_OFFSET + int(time.time() * 1000)))
    stored_pages = set(DetectedNotice.objects.values_list('page', flat=True).distinct())
    lines, new_total, seen = ['PC runner'], 0, set()
    for r in results:
        source = by_url.get(r.get('url')) if isinstance(r, dict) else None
        if not source or source['url'] in seen:
            continue  # unknown or repeated page: ignored
        seen.add(source['url'])
        if r.get('error'):
            lines.append(f"{source['name']} ({source['url']}): could not read ({str(r['error'])[:140]})")
            continue
        items, out = r.get('items') or [], []
        for item in items[:MAX_INGEST_ITEMS]:
            if isinstance(item, (list, tuple)) and len(item) == 2:
                url, title = str(item[0]), str(item[1])
                if url.startswith('http') and len(url) <= 600:
                    out.append((url, title[:300]))
        line, fresh_count = store_source(source, out, stored_pages, run)
        lines.append(line)
        new_total += fresh_count
    lines.append(f'{len(seen)} of {len(by_url)} PC pages reported')
    try:
        matched = match_notices()
        if matched:
            lines.append(f'Matched to jobs on the site: {matched}')
    except Exception:
        logger.exception('Notice matching failed')
    run.finished_at = timezone.now()
    run.new_count = new_total
    run.report = '\n'.join(lines)
    run.save(update_fields=['finished_at', 'new_count', 'report'])
    try:
        send_new_notice_alert(run)
    except Exception:
        logger.exception('Notice alert failed')
    return JsonResponse({'ok': True, 'pages': len(seen), 'new': new_total})
