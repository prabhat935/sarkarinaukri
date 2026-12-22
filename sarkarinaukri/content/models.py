# content/models.py

import re

from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User

# ============= REFERENCE MODELS =============

class Organization(models.Model):
    """Government organizations conducting exams"""
    name = models.CharField(max_length=100, unique=True, db_index=True)  # SSC, UPSC, BPSC, etc.
    slug = models.SlugField(unique=True, db_index=True)
    description = models.TextField(blank=True)
    website = models.URLField(blank=True)
    logo = models.ImageField(upload_to='org_logos/', blank=True, null=True)
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-is_featured', 'name']
        verbose_name_plural = "Organizations"

    def __str__(self):
        return self.name


class ExamCategory(models.Model):
    """Exam categories: Bank, Police, Teaching, etc."""
    name = models.CharField(max_length=100, unique=True, db_index=True)
    slug = models.SlugField(unique=True, db_index=True)
    description = models.TextField(blank=True)
    icon = models.CharField(max_length=50, blank=True)  # FontAwesome icon class
    is_featured = models.BooleanField(default=False)

    class Meta:
        verbose_name_plural = "Exam Categories"
        ordering = ['-is_featured', 'name']

    def __str__(self):
        return self.name


class State(models.Model):
    """Indian states"""
    name = models.CharField(max_length=50, unique=True, db_index=True)  # Uttar Pradesh, Bihar
    code = models.CharField(max_length=2, unique=True)  # UP, BH
    is_featured = models.BooleanField(default=False)

    class Meta:
        ordering = ['-is_featured', 'name']

    def __str__(self):
        return self.name


class QualificationLevel(models.Model):
    """Education levels"""
    LEVELS = [
        ('10th', '10th Pass'),
        ('12th', '12th Pass'),
        ('graduate', 'Graduate'),
        ('pg', 'Post Graduate'),
        ('phd', 'Ph.D'),
    ]
    level = models.CharField(max_length=20, unique=True, choices=LEVELS)

    class Meta:
        verbose_name_plural = "Qualification Levels"

    def __str__(self):
        return self.get_level_display()


# ============= MAIN CONTENT MODELS =============

# Phrase from the boilerplate filler written by fix_job_descriptions for jobs
# that have no hand-written description.
GENERIC_DESCRIPTION_MARKER = 'has been officially notified for recruitment in'

# Result and admit card pages need at least this much written text to be
# worth indexing; shorter ones are just a title and a link.
MIN_INDEXABLE_WORDS = 150

# Dated pages stay on the site but leave search results once they are out of date,
# the same way closed jobs do (noindex and out of the sitemap):
ADMIT_CARD_INDEX_DAYS = 30    # days after the exam date
NOTICE_INDEX_WORDS = 200      # answer key / exam date notices shorter than this are noindex
ANSWER_KEY_INDEX_DAYS = 90    # days after an answer key page's date
RESULT_INDEX_DAYS = 183       # days after a result or exam-date page's date


def word_count(*texts):
    return sum(len((t or '').split()) for t in texts)


def substantive(queryset, *text_fields):
    """
    Items worth showing in lists and on the homepage: those with a real
    write-up (MIN_INDEXABLE_WORDS or more), not just a title and a link.
    A cheap length filter in the database first, then the exact word count.
    """
    from django.db.models import Q
    from django.db.models.functions import Length

    annotations = {f'_len_{f}': Length(f) for f in text_fields}
    long_enough = Q()
    for f in text_fields:
        long_enough |= Q(**{f'_len_{f}__gte': MIN_INDEXABLE_WORDS * 2})
    return [o for o in queryset.annotate(**annotations).filter(long_enough)
            if getattr(o, 'has_writeup', o.is_indexable)]


def written_up_jobs(queryset):
    """Job posts with a real write-up (open or closed). Old one-line placeholder
    posts are left out of every list, search and page on the site."""
    from django.db.models.functions import Length
    qs = queryset.annotate(_len_description=Length('description')).filter(
        _len_description__gte=MIN_INDEXABLE_WORDS * 2
    )
    return [j for j in qs if j.is_written_up]


def short_title(name, limit=60):
    """Shorten a long page title for search results: keep the part before a colon,
    then drop bracketed notes such as (Advt 78/2026) if it is still too long."""
    if len(name) > limit and ':' in name:
        name = name.split(':')[0].strip()
    if len(name) > limit:
        name = re.sub(r'\s*\([^)]*\)', '', name).strip()
    return name


def fit_title(title, limit=60):
    """Shorten a long title by whole parts: keep the text before the colon and
    then as many comma- or 'and'-separated parts of the rest as fit, so
    'SSC CGL 2026: Pattern, Syllabus, Cut-offs and Strategy' becomes
    'SSC CGL 2026: Pattern, Syllabus and Cut-offs' rather than 'SSC CGL 2026'."""
    title = title.strip()
    if len(title) <= limit:
        return title
    head, sep, tail = title.partition(':')
    if not sep:
        return title
    head = head.strip()
    tail = re.sub(r'\s*\([^)]*\)', '', tail)
    parts = [x.strip() for x in re.split(r',\s*|\s+and\s+|\s*&\s*', tail) if x.strip()]
    for n in range(len(parts), 0, -1):
        chosen = parts[:n]
        # the last part may also lose a trailing 'from ...' or 'with ...' phrase
        lasts = [chosen[-1]] + [chosen[-1].split(w)[0] for w in (' from ', ' with ', ' for ') if w in chosen[-1]]
        for last in lasts:
            items = chosen[:-1] + [last.strip()]
            rest = items[0] if n == 1 else ', '.join(items[:-1]) + ' and ' + items[-1]
            cand = f'{head}: {rest}'
            if len(cand) <= limit:
                return cand
    return head


def hindi_lines(text):
    """A Hindi summary as (label, text) pairs; label is '' for a line without one."""
    rows = []
    for line in (text or '').splitlines():
        line = line.strip()
        if not line:
            continue
        label, sep, rest = line.partition(':')
        rows.append((label.strip(), rest.strip()) if sep and len(label) <= 40 else ('', line))
    return rows


class JobPosting(models.Model):
    """Government job notifications"""
    
    # Basic Info
    title = models.CharField(max_length=200, db_index=True)
    description = models.TextField()
    slug = models.SlugField(unique=True, db_index=True)
    
    # Organization & Category
    organization = models.ForeignKey(Organization, on_delete=models.PROTECT)
    exam_category = models.ForeignKey(ExamCategory, on_delete=models.SET_NULL, null=True, blank=True)
    state = models.ForeignKey(State, on_delete=models.SET_NULL, null=True, blank=True)

    # Hiring office, from the official notice (used for Google job listings).
    # Leave blank for jobs posted across India with no single office.
    location_street = models.CharField(max_length=200, blank=True, help_text="Office address as printed in the notice")
    location_city = models.CharField(max_length=100, blank=True, help_text="e.g. Neyveli, Jaipur")
    location_region = models.CharField(max_length=100, blank=True, help_text="State or UT, e.g. Tamil Nadu")
    location_postal_code = models.CharField(max_length=10, blank=True, help_text="PIN code, only if printed in the notice")

    # Job Details
    vacancies = models.PositiveIntegerField(default=0)
    year = models.IntegerField(db_index=True, help_text="Recruitment year (e.g., 2026)")
    job_level = models.CharField(
        max_length=20,
        choices=[('A', 'Group A'), ('B', 'Group B'), ('C', 'Group C'), ('D', 'Group D')],
        blank=True,
        db_index=True
    )
    qualification_level = models.ForeignKey(QualificationLevel, on_delete=models.SET_NULL, null=True, blank=True)
    min_age = models.PositiveIntegerField(null=True, blank=True)
    max_age = models.PositiveIntegerField(null=True, blank=True)
    salary_min = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    salary_max = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    
    # Eligibility
    eligibility = models.TextField(blank=True)
    experience_required = models.CharField(max_length=100, blank=True)
    gender_preference = models.CharField(
        max_length=20,
        choices=[('Any', 'Any'), ('Male', 'Male Only'), ('Female', 'Female Only')],
        default='Any'
    )
    
    # Important Dates
    application_start_date = models.DateField(null=True, blank=True, db_index=True)
    application_end_date = models.DateField(null=True, blank=True, db_index=True)
    exam_date = models.DateField(null=True, blank=True)
    interview_date = models.DateField(null=True, blank=True)
    result_date = models.DateField(null=True, blank=True)
    
    # Application Info
    application_link = models.URLField(blank=True)
    application_fee = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    
    # Status & Timestamps
    status = models.CharField(
        max_length=20,
        choices=[
            ('Active', 'Active'),
            ('Closed', 'Closed'),
            ('Postponed', 'Postponed'),
            ('Cancelled', 'Cancelled'),
        ],
        default='Active',
        db_index=True
    )
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    # SEO
    meta_description = models.CharField(max_length=160, blank=True, help_text="Google meta description")
    # Shown on the job page as proof of where the facts come from
    source_notice = models.CharField(max_length=300, blank=True,
                                     help_text="Official notice the post is written from, e.g. 'BPSC Advt 27/2026 dated 4 Dec 2026'")
    # Latest change to the recruitment (corrigendum, date extension), shown at the top of the job page
    update_note = models.TextField(blank=True, help_text="What changed, in plain words")
    update_date = models.DateField(null=True, blank=True)
    # Key facts in Hindi, written from the notice (not machine-translated). One point per line,
    # "label: text"; shown as a box on the job page
    summary_hi = models.TextField(blank=True, help_text="Hindi summary, one point per line as 'लेबल: जानकारी'")
    meta_keywords = models.CharField(max_length=160, blank=True)
    # Used only by the official-notice checker (content/notice_detector.py) to tie new notices to this
    # job; never shown on the site. Advertisement numbers in the title and source line are used anyway.
    watch_words = models.TextField(
        blank=True,
        help_text="Words that identify this recruitment in official notice titles, one per line, "
                  "e.g. 'Advt No.-84' or 'CRP-CSA-XVI'. Advertisement numbers in the title and "
                  "source line are matched automatically. Not shown on the site.")

    class Meta:
        ordering = ['-year', '-application_end_date', '-created_at']
        indexes = [
            models.Index(fields=['year', '-application_end_date']),
            models.Index(fields=['state', '-created_at']),
            models.Index(fields=['organization', '-created_at']),
            models.Index(fields=['exam_category', '-created_at']),
        ]

    def __str__(self):
        return self.title

    @property
    def is_written_up(self):
        """Has a real description, not an old one-line placeholder."""
        return word_count(self.description) >= MIN_INDEXABLE_WORDS

    @property
    def short_title(self):
        """Title without the bracketed details, e.g. for one-line link lists."""
        return self.title.split(' (')[0].replace(' Recruitment', '').strip()

    @property
    def board_name(self):
        """Compact name for notice-board lists: the title up to its first bracket or
        colon, plus the post count, e.g. 'NHPC Trainee Engineer Recruitment 2026 via GATE (205 Posts)'."""
        name = self.title.split(' (')[0].split(':')[0].strip()
        return f'{name} ({self.vacancy_label})' if self.vacancies else name

    @property
    def vacancy_label(self):
        """'2861 Slots' for apprenticeships (training seats, not jobs), else '13 Posts'."""
        if not self.vacancies:
            return ''
        word = 'Slots' if 'slots' in self.title.lower() else ('Post' if self.vacancies == 1 else 'Posts')
        return f'{self.vacancies} {word}'

    @property
    def summary_hi_lines(self):
        return hindi_lines(self.summary_hi)

    @property
    def page_title(self):
        """<title> text kept within about 70 characters so Google shows it whole:
        the post count and site name are added only while they fit. The word
        "Recruitment" is kept when it fits, because that is what people search
        for (for example "bhu nursing officer recruitment 2026")."""
        full = self.title.split(' (')[0].strip()
        # Longest form that fits: full title, then without the ": 241 Posts..." ending
        t = next((c for c in (full, full.split(':')[0].strip()) if len(c) <= 70), self.short_title)
        if self.vacancies and len(t) + len(f' ({self.vacancy_label})') <= 70:
            t += f' ({self.vacancy_label})'
        if len(t) <= 53:
            t += ' - Sarkari Naukri'
        return t

    @property
    def days_remaining(self):
        from datetime import date
        if self.application_end_date:
            return (self.application_end_date - date.today()).days
        return None

    @classmethod
    def open_q(cls):
        """Filter for jobs still open today: marked Active and the last date not
        yet passed. The date check means a job counts as closed the day after its
        last date even before the daily update marks it Closed."""
        from datetime import date
        return models.Q(status='Active') & (
            models.Q(application_end_date__isnull=True) | models.Q(application_end_date__gte=date.today())
        )

    @classmethod
    def open_jobs(cls):
        return cls.objects.filter(cls.open_q())

    @property
    def is_open(self):
        from datetime import date
        return self.status == 'Active' and (
            self.application_end_date is None or self.application_end_date >= date.today()
        )

    @classmethod
    def indexable(cls):
        """Open jobs with a real description; everything else is kept out of search."""
        return cls.open_jobs().exclude(description__contains=GENERIC_DESCRIPTION_MARKER)

    @property
    def is_indexable(self):
        return self.is_open and GENERIC_DESCRIPTION_MARKER not in (self.description or '')


class ExamResult(models.Model):
    """Published exam results"""
    
    exam_name = models.CharField(max_length=200, db_index=True)
    slug = models.SlugField(unique=True, db_index=True)
    description = models.TextField(blank=True)
    
    organization = models.ForeignKey(Organization, on_delete=models.PROTECT)
    exam_category = models.ForeignKey(ExamCategory, on_delete=models.SET_NULL, null=True, blank=True)
    state = models.ForeignKey(State, on_delete=models.SET_NULL, null=True, blank=True)
    
    exam_year = models.IntegerField(db_index=True)
    result_date = models.DateField(null=True, blank=True, db_index=True)
    
    # Result files
    result_pdf_link = models.URLField(blank=True, help_text="Direct link to result PDF")
    merit_list_link = models.URLField(blank=True)
    cutoff_marks_link = models.URLField(blank=True)
    
    # Additional info
    total_posts = models.PositiveIntegerField(null=True, blank=True)
    selected_candidates = models.PositiveIntegerField(null=True, blank=True)
    
    # Status
    is_official = models.BooleanField(default=False)
    summary_hi = models.TextField(blank=True, help_text="Hindi summary, one point per line as 'लेबल: जानकारी'")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    meta_description = models.CharField(max_length=160, blank=True)
    superseded_by = models.ForeignKey(
        'self', on_delete=models.SET_NULL, null=True, blank=True, related_name='earlier_pages',
        help_text="Newer page for the same exam (e.g. the result after the answer key); this page then redirects there")

    class Meta:
        ordering = ['-exam_year', '-result_date']
        unique_together = ['exam_name', 'exam_year']

    def __str__(self):
        return self.display_name

    @property
    def display_name(self):
        """Exam name with the year, without repeating it if the name already has it"""
        year = str(self.exam_year)
        return self.exam_name if year in self.exam_name else f"{self.exam_name} {year}"

    @property
    def summary_hi_lines(self):
        return hindi_lines(self.summary_hi)

    @property
    def seo_title(self):
        """Exam name, year and 'Result', short enough to show in full on Google."""
        name = short_title(self.exam_name)
        if str(self.exam_year) not in name:
            name = f"{name} {self.exam_year}"
        if 'Result' not in name and not self.is_notice:
            name = f"{name} Result"
        return name

    @property
    def is_notice(self):
        """Answer key and exam date pages: not a declared result, so no 'Result' wording."""
        return 'Answer Key' in self.exam_name or 'Exam Date' in self.exam_name

    @property
    def is_exam_date(self):
        """Exam schedule notice: listed under Exam Dates, not Results."""
        return 'Exam Date' in self.exam_name and 'Answer Key' not in self.exam_name

    @property
    def kind(self):
        if self.is_exam_date:
            return 'Exam Date'
        return 'Answer Key' if 'Answer Key' in self.exam_name else 'Result'

    @property
    def has_writeup(self):
        return word_count(self.description) >= MIN_INDEXABLE_WORDS

    @property
    def is_short_notice(self):
        """Answer key or exam date notice without much more than the dates: kept
        for visitors but not offered to search engines."""
        return self.is_notice and word_count(self.description) < NOTICE_INDEX_WORDS

    @property
    def is_out_of_date(self):
        from datetime import date
        when = self.result_date or self.created_at.date()
        days = ANSWER_KEY_INDEX_DAYS if 'Answer Key' in self.exam_name else RESULT_INDEX_DAYS
        return (date.today() - when).days > days

    @property
    def is_indexable(self):
        """In search results: a real write-up that is not out of date, not a
        short notice and not replaced by a newer page."""
        return (self.has_writeup and not self.is_out_of_date and not self.is_short_notice
                and not self.superseded_by_id)

    @classmethod
    def listed(cls, queryset=None):
        qs = queryset if queryset is not None else cls.objects.select_related('organization')
        return substantive(qs.filter(superseded_by__isnull=True), 'description')


class AdmitCard(models.Model):
    """Admit card information and downloads"""
    
    exam_name = models.CharField(max_length=200, db_index=True)
    slug = models.SlugField(unique=True, db_index=True)
    description = models.TextField(blank=True)
    
    organization = models.ForeignKey(Organization, on_delete=models.PROTECT)
    exam_category = models.ForeignKey(ExamCategory, on_delete=models.SET_NULL, null=True, blank=True)
    state = models.ForeignKey(State, on_delete=models.SET_NULL, null=True, blank=True)
    
    exam_date = models.DateField(db_index=True)
    exam_end_date = models.DateField(null=True, blank=True, help_text="Last exam day when the exam runs over several days")
    admit_card_date = models.DateField()
    download_link = models.URLField()
    exam_time = models.TimeField(null=True, blank=True)
    exam_duration = models.CharField(max_length=20, blank=True, help_text="e.g., 2 hours")
    
    # Important instructions
    instructions = models.TextField(blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-admit_card_date']

    def __str__(self):
        return f"{self.exam_name} - Admit Card"

    @property
    def seo_title(self):
        return f"{short_title(self.exam_name)} Admit Card"

    @property
    def has_writeup(self):
        return word_count(self.description, self.instructions) >= MIN_INDEXABLE_WORDS

    @property
    def last_exam_date(self):
        if self.exam_end_date and self.exam_date and self.exam_end_date > self.exam_date:
            return self.exam_end_date
        return self.exam_date

    @property
    def exam_held(self):
        """Every exam day is over."""
        return bool(self.last_exam_date and self.last_exam_date < timezone.localdate())

    @property
    def exam_in_progress(self):
        today = timezone.localdate()
        return bool(self.exam_date and self.exam_date <= today <= self.last_exam_date)

    @property
    def is_out_of_date(self):
        return (timezone.localdate() - self.last_exam_date).days > ADMIT_CARD_INDEX_DAYS

    @property
    def is_indexable(self):
        """In search results: a real write-up whose exam is not long over."""
        return self.has_writeup and not self.is_out_of_date

    @classmethod
    def listed(cls, queryset=None):
        qs = queryset if queryset is not None else cls.objects.select_related('organization')
        return substantive(qs, 'description', 'instructions')


class AnswerKey(models.Model):
    """Exam answer keys"""
    
    exam_name = models.CharField(max_length=200, db_index=True)
    slug = models.SlugField(db_index=True)
    description = models.TextField(blank=True)
    
    organization = models.ForeignKey(Organization, on_delete=models.PROTECT)
    exam_category = models.ForeignKey(ExamCategory, on_delete=models.SET_NULL, null=True, blank=True)
    state = models.ForeignKey(State, on_delete=models.SET_NULL, null=True, blank=True)
    
    exam_year = models.IntegerField(db_index=True)
    exam_date = models.DateField()
    publication_date = models.DateField(auto_now_add=True)
    
    # Answer key details
    shift_number = models.PositiveIntegerField(default=1, help_text="For multiple shifts")
    question_paper_link = models.URLField(blank=True)
    answer_key_link = models.URLField()
    solution_pdf_link = models.URLField(blank=True)
    
    # Status
    is_official = models.BooleanField(default=False)
    is_provisional = models.BooleanField(default=False)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-exam_date']
        unique_together = ['exam_name', 'exam_year', 'shift_number']

    def __str__(self):
        return f"{self.exam_name} - Answer Key"

    @property
    def is_indexable(self):
        return word_count(self.description) >= MIN_INDEXABLE_WORDS

    @classmethod
    def listed(cls, queryset=None):
        qs = queryset if queryset is not None else cls.objects.select_related('organization')
        return substantive(qs, 'description')


class Syllabus(models.Model):
    """Exam syllabus and study material"""
    
    exam_name = models.CharField(max_length=200, db_index=True)
    slug = models.SlugField(unique=True, db_index=True)
    
    organization = models.ForeignKey(Organization, on_delete=models.PROTECT)
    exam_category = models.ForeignKey(ExamCategory, on_delete=models.SET_NULL, null=True, blank=True)
    state = models.ForeignKey(State, on_delete=models.SET_NULL, null=True, blank=True)
    
    # Syllabus details
    exam_year = models.IntegerField()
    subjects = models.TextField(help_text="Comma-separated list of subjects")
    detailed_syllabus_link = models.URLField(blank=True)
    
    # Study material
    important_topics = models.TextField(blank=True)
    previous_papers_link = models.URLField(blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-exam_year']
        verbose_name_plural = "Syllabi"

    @property
    def is_indexable(self):
        return word_count(self.subjects, self.important_topics) >= MIN_INDEXABLE_WORDS

    @classmethod
    def listed(cls, queryset=None):
        qs = queryset if queryset is not None else cls.objects.select_related('organization')
        return substantive(qs, 'subjects', 'important_topics')

    def __str__(self):
        return f"{self.exam_name} - Syllabus"


class AdmissionForm(models.Model):
    """College/University admission forms"""
    
    name = models.CharField(max_length=200, db_index=True)
    slug = models.SlugField(unique=True, db_index=True)
    
    institution_name = models.CharField(max_length=200)
    exam_category = models.ForeignKey(ExamCategory, on_delete=models.SET_NULL, null=True, blank=True)
    state = models.ForeignKey(State, on_delete=models.SET_NULL, null=True, blank=True)
    
    # Important dates
    form_start_date = models.DateField()
    form_end_date = models.DateField()
    merit_list_date = models.DateField(null=True, blank=True)
    counselling_date = models.DateField(null=True, blank=True)
    
    # Form details
    form_link = models.URLField()
    application_fee = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    eligibility = models.TextField(blank=True)
    
    # Status
    status = models.CharField(
        max_length=20,
        choices=[
            ('Open', 'Open'),
            ('Closed', 'Closed'),
            ('Postponed', 'Postponed'),
        ],
        default='Open'
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-form_start_date']

    def __str__(self):
        return self.name


class CertificateVerification(models.Model):
    """Certificate verification links"""
    
    exam_name = models.CharField(max_length=200, unique=True, db_index=True)
    slug = models.SlugField(unique=True, db_index=True)
    
    organization = models.ForeignKey(Organization, on_delete=models.PROTECT)
    exam_category = models.ForeignKey(ExamCategory, on_delete=models.SET_NULL, null=True, blank=True)
    
    verification_link = models.URLField()
    year = models.IntegerField(null=True, blank=True)
    
    instructions = models.TextField(blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.exam_name} - Certificate Verification"


class BoardExamResult(models.Model):
    """School board exam results (10th, 12th, etc.)"""
    
    BOARD_CHOICES = [
        ('CBSE', 'Central Board of Secondary Education'),
        ('ICSE', 'Indian Certificate of Secondary Education'),
        ('UP Board', 'Uttar Pradesh Board'),
        ('Bihar Board', 'Bihar School Examination Board'),
        ('MP Board', 'Madhya Pradesh Board'),
        ('Rajasthan Board', 'Rajasthan Board of Secondary Education'),
        ('Haryana Board', 'Haryana Board of School Education'),
        ('Punjab Board', 'Punjab School Education Board'),
        ('Gujarat Board', 'Gujarat Secondary and Higher Secondary Education Board'),
        ('Maharashtra Board', 'Maharashtra State Board of Secondary and Higher Secondary Education'),
    ]
    
    board = models.CharField(max_length=20, choices=BOARD_CHOICES)
    exam_type = models.CharField(max_length=10, choices=[('10th', 'Class 10th'), ('12th', 'Class 12th')])
    year = models.IntegerField()
    
    result_link = models.URLField(help_text="Direct link to board result website")
    digilocker_link = models.URLField(blank=True, help_text="DigiLocker verification link")
    
    result_date = models.DateField()
    is_declared = models.BooleanField(default=False)
    
    total_students = models.PositiveIntegerField(null=True, blank=True)
    pass_percentage = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-result_date']
        unique_together = ['board', 'exam_type', 'year']

    def __str__(self):
        return f"{self.board} {self.exam_type} Result {self.year}"


class Scholarship(models.Model):
    """Government scholarships"""
    
    name = models.CharField(max_length=200, db_index=True)
    slug = models.SlugField(unique=True, db_index=True)
    
    state = models.ForeignKey(State, on_delete=models.SET_NULL, null=True, blank=True)
    category = models.CharField(
        max_length=20,
        choices=[
            ('SC/ST', 'SC/ST Scholarship'),
            ('OBC', 'OBC Scholarship'),
            ('Minority', 'Minority Scholarship'),
            ('Merit', 'Merit Scholarship'),
            ('General', 'General Scholarship'),
        ]
    )
    
    application_start_date = models.DateField()
    application_end_date = models.DateField()
    application_link = models.URLField()
    
    eligibility = models.TextField()
    benefits = models.TextField()
    documents_required = models.TextField(blank=True)
    
    status = models.CharField(
        max_length=20,
        choices=[
            ('Open', 'Open'),
            ('Closed', 'Closed'),
            ('Coming Soon', 'Coming Soon'),
        ],
        default='Open'
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-application_end_date']

    def __str__(self):
        return self.name


class ImportantNotification(models.Model):
    """Important government notifications and updates"""
    
    title = models.CharField(max_length=300, db_index=True)
    slug = models.SlugField(unique=True, db_index=True)
    
    category = models.CharField(
        max_length=50,
        choices=[
            ('Government', 'Government Notification'),
            ('Exam', 'Exam Notification'),
            ('Admission', 'Admission Notification'),
            ('Recruitment', 'Recruitment Notification'),
            ('Policy', 'Policy Update'),
            ('Other', 'Other'),
        ]
    )
    
    description = models.TextField()
    notification_link = models.URLField(blank=True)
    pdf_link = models.URLField(blank=True)
    
    state = models.ForeignKey(State, on_delete=models.SET_NULL, null=True, blank=True)
    organization = models.ForeignKey(Organization, on_delete=models.SET_NULL, null=True, blank=True)
    
    is_urgent = models.BooleanField(default=False)
    published_date = models.DateField(auto_now_add=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-is_urgent', '-published_date']

    def __str__(self):
        return self.title


class OnlineForm(models.Model):
    """Various government online forms"""
    
    name = models.CharField(max_length=200, db_index=True)
    slug = models.SlugField(unique=True, db_index=True)
    
    category = models.CharField(
        max_length=50,
        choices=[
            ('Job Application', 'Job Application'),
            ('Admission', 'Admission Form'),
            ('Certificate', 'Certificate Application'),
            ('License', 'License Application'),
            ('Scholarship', 'Scholarship Application'),
            ('Other', 'Other'),
        ]
    )
    
    organization = models.ForeignKey(Organization, on_delete=models.SET_NULL, null=True, blank=True)
    state = models.ForeignKey(State, on_delete=models.SET_NULL, null=True, blank=True)
    
    form_link = models.URLField()
    application_fee = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    
    start_date = models.DateField()
    end_date = models.DateField()
    
    eligibility = models.TextField(blank=True)
    instructions = models.TextField(blank=True)
    
    status = models.CharField(
        max_length=20,
        choices=[
            ('Active', 'Active'),
            ('Closed', 'Closed'),
            ('Extended', 'Extended'),
        ],
        default='Active'
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-start_date']

    def __str__(self):
        return self.name


# ============= USER-RELATED MODELS =============

class Article(models.Model):
    """Original editorial articles for AdSense content quality"""

    CATEGORIES = [
        ('exam-guide', 'Exam Guide'),
        ('preparation', 'Preparation Tips'),
        ('career', 'Career Advice'),
        ('news', 'News & Updates'),
    ]

    title = models.CharField(max_length=200, db_index=True)
    slug = models.SlugField(unique=True, db_index=True)
    excerpt = models.CharField(max_length=300)
    content = models.TextField()
    category = models.CharField(max_length=20, choices=CATEGORIES, default='exam-guide', db_index=True)
    published_date = models.DateField(db_index=True)
    meta_description = models.CharField(max_length=160, blank=True)

    # Author credentials for E-E-A-T (Expertise, Authority, Trustworthiness)
    author_name = models.CharField(max_length=100, default='Sarkari Naukri Editorial Team', help_text="Author name for byline")
    author_credentials = models.CharField(max_length=150, default='Checked against official notifications', help_text="Author expertise/credentials")
    author_bio = models.CharField(max_length=300, default='Written and reviewed by the Sarkari Naukri editorial team.', help_text="Author bio for byline")

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-published_date']

    @property
    def seo_title(self):
        """Title for the browser tab and Google: the part before the colon when
        the full title is too long to show in search results."""
        return fit_title(self.title)

    def __str__(self):
        return self.title

    @classmethod
    def published(cls):
        """Articles whose publish date has arrived; future-dated ones stay hidden until then."""
        return cls.objects.filter(published_date__lte=timezone.localdate())


class SavedJob(models.Model):
    """Jobs saved by users for later"""

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='saved_jobs')
    job = models.ForeignKey(JobPosting, on_delete=models.CASCADE)
    saved_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ['user', 'job']
        verbose_name_plural = "Saved Jobs"

    def __str__(self):
        return f"{self.user.username} saved {self.job.title}"


class FAQ(models.Model):
    """Frequently Asked Questions about government jobs and exams"""

    CATEGORIES = [
        ('eligibility', 'Eligibility & Requirements'),
        ('application', 'Application Process'),
        ('exams', 'Exams & Selection'),
        ('age', 'Age & Category Relaxation'),
        ('documents', 'Documents & Verification'),
        ('salary', 'Salary & Benefits'),
        ('career', 'Career Growth'),
        ('other', 'Other'),
    ]

    question = models.CharField(max_length=300, db_index=True)
    slug = models.SlugField(unique=True, db_index=True)
    answer = models.TextField()
    category = models.CharField(max_length=20, choices=CATEGORIES, db_index=True)
    order = models.PositiveIntegerField(default=0, help_text="Display order")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['category', 'order']
        verbose_name = 'FAQ'
        verbose_name_plural = 'FAQs'

    def __str__(self):
        return self.question

class DetectorRun(models.Model):
    """One pass of the official-notice detector (content/notice_detector.py).
    `slot` is the 6-hour window the run belongs to; it is unique so that two
    server processes cannot start the same scheduled run."""
    slot = models.BigIntegerField(unique=True)
    started_at = models.DateTimeField(auto_now_add=True)
    finished_at = models.DateTimeField(null=True, blank=True)
    new_count = models.PositiveIntegerField(default=0)
    report = models.TextField(blank=True, help_text="Result for each source")

    class Meta:
        ordering = ['-started_at']
        verbose_name = "Notice check"
        verbose_name_plural = "Notice checks"

    def __str__(self):
        return f"Check at {self.started_at:%d %b %Y %H:%M}"


class DetectedNotice(models.Model):
    """A notice or PDF link found on an official recruitment website. Only a
    pointer for the editor: nothing here is ever shown on the public site."""
    STATUS = [
        ('new', 'New - to review'),
        ('done', 'Posted / handled'),
        ('ignored', 'Ignored'),
        ('baseline', 'Already there at first check'),
    ]
    source = models.CharField(max_length=40, db_index=True)
    page = models.URLField(max_length=300, blank=True, db_index=True, help_text="Listing page the link was found on")
    title = models.CharField(max_length=300)
    url = models.URLField(max_length=600, unique=True)
    found_at = models.DateTimeField(auto_now_add=True, db_index=True)
    status = models.CharField(max_length=10, choices=STATUS, default='new', db_index=True)
    # The job on the site this notice seems to be about (set by the checker's matching)
    job = models.ForeignKey('JobPosting', null=True, blank=True, on_delete=models.SET_NULL,
                            related_name='detected_notices', verbose_name='for job')
    matched_on = models.CharField(max_length=100, blank=True, help_text="Match word found in the notice")

    class Meta:
        ordering = ['-found_at']
        verbose_name = "Official notice found"
        verbose_name_plural = "Official notices found"

    def __str__(self):
        return f"[{self.source}] {self.title[:80]}"


class FinderSearch(models.Model):
    """One search made in the job eligibility finder, kept as anonymous counts
    of the filters chosen. No date of birth, IP address or anything else that
    identifies a person is stored."""
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    qualifications = models.CharField(max_length=80, blank=True)  # e.g. "q10,q12,grad"
    category = models.CharField(max_length=10, blank=True)
    pwbd = models.BooleanField(default=False)
    state = models.CharField(max_length=60, blank=True)
    scope = models.CharField(max_length=10, blank=True)
    job_type = models.CharField(max_length=10, blank=True)
    sectors = models.CharField(max_length=200, blank=True)
    age_band = models.CharField(max_length=10, blank=True)  # e.g. "21-24"
    matches = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Eligibility finder search'
        verbose_name_plural = 'Eligibility finder searches'

    def __str__(self):
        return f'{self.created_at:%d %b %Y %H:%M} {self.qualifications} {self.state or "All India"}'
