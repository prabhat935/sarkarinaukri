# content/views.py

from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView
from django.db.models import Q
from django_filters import FilterSet, CharFilter, ChoiceFilter, DateFromToRangeFilter
import django_filters
from .models import (
    JobPosting, ExamResult, AdmitCard, Syllabus, AnswerKey,
    Organization, ExamCategory, State, AdmissionForm, CertificateVerification,
    BoardExamResult, Scholarship, ImportantNotification, OnlineForm, Article, FAQ,
    written_up_jobs,
)


_GENERIC_WORDS = {
    'admit', 'card', 'exam', 'exams', 'examination', 'result', 'results', 'answer', 'key', 'date', 'dates',
    'final', 'mains', 'main', 'pre', 'prelims', 'preliminary', 'stage', 'tier', 'paper', 'and', 'for', 'the',
    'of', 'to', 'out', 'test', 'cbt', 'city', 'slip', 'district', 'recruitment', 'posts', 'post', 'list',
    'dec', 'december', 'jan', 'january', 'advt', 'no', 'cum', 'phase', 'round', 'merit', 'cut', 'offs', 'off',
}


def _exam_words(name, org_words=()):
    import re
    words = {w for w in re.findall(r'[a-z]+', name.lower()) if len(w) > 2}
    return words - _GENERIC_WORDS - set(org_words)


def same_exam(card_name, result_name):
    """Admit card and result name the same exam: they share a word beyond the
    commission's name and generic words like 'exam' or 'result'."""
    first = card_name.split()[0].lower() if card_name.split() else ''
    return bool(_exam_words(card_name, [first]) & _exam_words(result_name, [first]))


class GoneIfThinMixin:
    """Old one-line placeholder entries answer 410 Gone with a short page
    pointing to real content, so neither visitors nor search engines land on
    an empty page. Only entries with a real write-up are shown."""
    def is_substantial(self, obj):
        return getattr(obj, 'has_writeup', obj.is_indexable)

    def get(self, request, *args, **kwargs):
        self.object = self.get_object()
        if not self.is_substantial(self.object):
            return render(request, 'content/removed.html', status=410)
        context = self.get_context_data(object=self.object)
        return self.render_to_response(context)


# ============= FILTER CLASSES =============

class JobPostingFilter(django_filters.FilterSet):
    """Advanced filtering for job postings"""
    title = django_filters.CharFilter(
        lookup_expr='icontains',
        label='Job Title'
    )
    organization = django_filters.ModelChoiceFilter(
        queryset=Organization.objects.all(),
        label='Organization'
    )
    state = django_filters.ModelChoiceFilter(
        queryset=State.objects.filter(is_featured=True),
        label='State'
    )
    exam_category = django_filters.ModelChoiceFilter(
        queryset=ExamCategory.objects.all(),
        label='Category'
    )
    status = django_filters.ChoiceFilter(
        choices=JobPosting._meta.get_field('status').choices
    )
    job_level = django_filters.ChoiceFilter(
        choices=JobPosting._meta.get_field('job_level').choices
    )
    application_end_date = django_filters.DateFromToRangeFilter(
        label='Application Deadline'
    )

    class Meta:
        model = JobPosting
        fields = ['title', 'organization', 'state', 'exam_category', 'status', 'job_level']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Make filters not required
        for field in self.filters:
            self.filters[field].extra['required'] = False


# ============= VIEW CLASSES =============

class JobListView(ListView):
    """Job listings with advanced filtering"""
    model = JobPosting
    template_name = 'content/job_list.html'
    context_object_name = 'jobs'
    paginate_by = 20

    def get_queryset(self):
        queryset = JobPosting.objects.select_related(
            'organization', 'state', 'exam_category'
        ).order_by('-year', '-application_end_date', '-created_at')

        # Open vacancies by default. "Closed" also covers jobs whose last date has
        # passed but which the daily update has not marked Closed yet.
        status = self.request.GET.get('status')
        if status is None or status == 'Active':
            queryset = queryset.filter(JobPosting.open_q())
        elif status == 'Closed':
            queryset = queryset.exclude(JobPosting.open_q())

        # Qualification buttons on the homepage: "engineering" matches the job
        # category, the others the job's qualification level
        qualification = self.request.GET.get('qualification')
        category = self.request.GET.get('category')
        if category:
            queryset = queryset.filter(exam_category__slug=category)
        if qualification == 'engineering':
            queryset = queryset.filter(exam_category__slug='engineering')
        elif qualification:
            queryset = queryset.filter(qualification_level__level=qualification)

        # "Jobs by state" links on the homepage: ?region=<state code>, for any state
        region = self.request.GET.get('region')
        if region:
            queryset = queryset.filter(state__code__iexact=region)

        # Apply filters
        params = self.request.GET.copy()
        params.pop('status', None)  # handled above
        params.pop('region', None)
        filterset = JobPostingFilter(params, queryset=queryset)
        # Only posts with a real write-up; old placeholders are not listed
        return written_up_jobs(filterset.qs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['organizations'] = Organization.objects.filter(is_featured=True)
        context['states'] = State.objects.filter(is_featured=True)
        context['categories'] = ExamCategory.objects.filter(is_featured=True)
        from home.models import QUALIFICATION_BUCKETS
        labels = {key: label for key, label, _ in QUALIFICATION_BUCKETS}
        context['qualification_label'] = labels.get(self.request.GET.get('qualification'))
        region = self.request.GET.get('region')
        context['region_state'] = State.objects.filter(code__iexact=region).first() if region else None
        return context


class JobDetailView(GoneIfThinMixin, DetailView):
    """Job detail page with related jobs"""
    model = JobPosting
    template_name = 'content/job_detail.html'
    context_object_name = 'job'
    slug_field = 'slug'

    def is_substantial(self, obj):
        return obj.is_written_up

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        job = self.get_object()
        if job.is_open:
            from .eligibility import job_eligibility_data
            context['elig_data'] = job_eligibility_data(job)
        from .related import related_guides
        context['related_guides'] = related_guides(job.description, job.eligibility)
        
        # Show related jobs from same organization
        context['related_jobs'] = written_up_jobs(JobPosting.open_jobs().filter(
            organization=job.organization
        ).exclude(pk=job.pk))[:5]

        # Closed job: point visitors to this body's later stages on the site and to open jobs like it
        if not job.is_open:
            from .models import ExamResult, AdmitCard
            updates = [('result', r) for r in ExamResult.listed(
                ExamResult.objects.filter(organization=job.organization).order_by('-created_at'))[:3]]
            updates += [('admit', a) for a in AdmitCard.listed(
                AdmitCard.objects.filter(organization=job.organization).order_by('-created_at'))[:3]]
            context['org_updates'] = updates
            similar = JobPosting.open_jobs().exclude(organization=job.organization)
            if job.exam_category_id:
                similar = similar.filter(exam_category=job.exam_category)
            context['open_similar'] = written_up_jobs(similar.order_by('application_end_date'))[:4]
        
        # Check if user has saved this job
        if self.request.user.is_authenticated:
            from .models import SavedJob
            context['is_saved'] = SavedJob.objects.filter(
                user=self.request.user,
                job=job
            ).exists()
        
        return context


class ResultListView(ListView):
    """Results listing with year and organization filtering"""
    model = ExamResult
    template_name = 'content/result_list.html'
    context_object_name = 'results'
    paginate_by = 20

    def get_queryset(self):
        queryset = ExamResult.objects.select_related(
            'organization', 'state', 'exam_category'
        ).order_by('-exam_year', '-result_date')

        org_id = self.request.GET.get('organization')
        if org_id:
            queryset = queryset.filter(organization_id=org_id)

        state_id = self.request.GET.get('state')
        if state_id:
            queryset = queryset.filter(state_id=state_id)

        year = self.request.GET.get('year', '2026')
        queryset = queryset.filter(exam_year=year)

        search = self.request.GET.get('search')
        if search:
            queryset = queryset.filter(exam_name__icontains=search)

        # Exam schedule notices have their own box above the list
        queryset = queryset.exclude(Q(exam_name__contains='Exam Date') & ~Q(exam_name__contains='Answer Key'))

        # Only results with a real write-up; title-and-link entries stay hidden
        return ExamResult.listed(queryset)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['organizations'] = Organization.objects.filter(is_featured=True)
        context['states'] = State.objects.filter(is_featured=True)

        years = ExamResult.objects.values_list('exam_year', flat=True).distinct().order_by('-exam_year')
        context['years'] = years[:10]

        context['selected_org'] = self.request.GET.get('organization')
        context['selected_state'] = self.request.GET.get('state')
        context['selected_year'] = self.request.GET.get('year', '2026')
        context['search_query'] = self.request.GET.get('search')

        if not self.request.GET.get('page') or self.request.GET.get('page') == '1':
            dates = ExamResult.listed(ExamResult.objects.select_related('organization')
                                      .filter(exam_name__contains='Exam Date')
                                      .exclude(exam_name__contains='Answer Key')
                                      .order_by('-result_date'))
            context['exam_dates'] = [r for r in dates if not r.is_out_of_date][:10]

        return context


class ResultDetailView(GoneIfThinMixin, DetailView):
    """Result detail page"""
    model = ExamResult
    template_name = 'content/result_detail.html'
    context_object_name = 'result'
    slug_field = 'slug'

    def get(self, request, *args, **kwargs):
        obj = self.get_object()
        # One page per exam: an older stage (e.g. the answer key) sends visitors
        # and search engines on to the newer page that now covers it.
        newer, seen = obj.superseded_by, {obj.pk}
        while newer is not None and newer.superseded_by_id and newer.superseded_by_id not in seen:
            seen.add(newer.pk)
            newer = newer.superseded_by
        if newer is not None and newer.pk != obj.pk:
            return redirect('result_detail', pk=newer.pk, permanent=True)
        return super().get(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        from .related import related_guides
        context['related_guides'] = related_guides(self.object.exam_name, self.object.description)
        return context


class AdmitCardListView(ListView):
    """Admit cards listing"""
    model = AdmitCard
    template_name = 'content/admit_card_list.html'
    context_object_name = 'admit_cards'
    paginate_by = 20

    def get_queryset(self):
        queryset = AdmitCard.objects.select_related(
            'organization', 'state', 'exam_category'
        ).order_by('-admit_card_date')

        year = int(self.request.GET.get('year', 2026))
        queryset = queryset.filter(exam_date__year=year)

        org_id = self.request.GET.get('organization')
        if org_id:
            queryset = queryset.filter(organization_id=org_id)

        return AdmitCard.listed(queryset)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['organizations'] = Organization.objects.filter(is_featured=True)
        context['selected_year'] = self.request.GET.get('year', '2026')
        years = AdmitCard.objects.dates('exam_date', 'year', order='DESC')
        context['years'] = [d.year for d in years[:10]]
        return context


class AdmitCardDetailView(GoneIfThinMixin, DetailView):
    """Admit card detail page"""
    model = AdmitCard
    template_name = 'content/admit_card_detail.html'
    context_object_name = 'admit_card'
    slug_field = 'slug'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        from .related import related_guides
        context['related_guides'] = related_guides(self.object.exam_name, self.object.description, self.object.instructions)
        card = self.object
        if card.exam_held or card.exam_in_progress:
            # Answer keys and results this body has posted since the exam began
            later = ExamResult.listed(ExamResult.objects.select_related('organization')
                                      .filter(organization=card.organization,
                                              created_at__date__gte=card.exam_date)
                                      .order_by('-result_date', '-created_at'))
            context['after_exam'] = [r for r in later if not r.is_exam_date and same_exam(card.exam_name, r.exam_name)][:4]
        return context


class AnswerKeyListView(ListView):
    """Answer keys listing"""
    model = AnswerKey
    template_name = 'content/answer_key_list.html'
    context_object_name = 'answer_keys'
    paginate_by = 20

    def get_queryset(self):
        queryset = AnswerKey.objects.select_related(
            'organization', 'state', 'exam_category'
        ).order_by('-exam_date')

        year = self.request.GET.get('year', '2026')
        queryset = queryset.filter(exam_year=year)

        org_id = self.request.GET.get('organization')
        if org_id:
            queryset = queryset.filter(organization_id=org_id)

        return AnswerKey.listed(queryset)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['organizations'] = Organization.objects.filter(is_featured=True)
        context['selected_year'] = self.request.GET.get('year', '2026')
        years = AnswerKey.objects.values_list('exam_year', flat=True).distinct().order_by('-exam_year')
        context['years'] = years[:10]
        return context


class SyllabusListView(ListView):
    """Syllabus listing"""
    model = Syllabus
    template_name = 'content/syllabus_list.html'
    context_object_name = 'syllabi'
    paginate_by = 20

    def get_queryset(self):
        return Syllabus.listed(Syllabus.objects.select_related(
            'organization', 'state', 'exam_category'
        ).order_by('-exam_year'))

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['organizations'] = Organization.objects.filter(is_featured=True)
        return context


class SyllabusDetailView(GoneIfThinMixin, DetailView):
    """Syllabus detail page"""
    model = Syllabus
    template_name = 'content/syllabus_detail.html'
    context_object_name = 'syllabus'
    slug_field = 'slug'

# Function-based views for simplicity
def job_list(request):
    jobs = JobPosting.objects.all().order_by('-created_at')
    return render(request, 'content/job_list.html', {'jobs': jobs})

def job_detail(request, pk):
    job = get_object_or_404(JobPosting, pk=pk)
    return render(request, 'content/job_detail.html', {'job': job})

def result_list(request):
    results = ExamResult.objects.all().order_by('-created_at')
    return render(request, 'content/result_list.html', {'results': results})

def result_detail(request, pk):
    result = get_object_or_404(ExamResult, pk=pk)
    return render(request, 'content/result_detail.html', {'result': result})

def admit_card_list(request):
    admit_cards = AdmitCard.objects.all().order_by('-created_at')
    return render(request, 'content/admit_card_list.html', {'admit_cards': admit_cards})

def admit_card_detail(request, pk):
    admit_card = get_object_or_404(AdmitCard, pk=pk)
    return render(request, 'content/admit_card_detail.html', {'admit_card': admit_card})

def syllabus_list(request):
    syllabi = Syllabus.objects.all().order_by('-created_at')
    return render(request, 'content/syllabus_list.html', {'syllabi': syllabi})

def syllabus_detail(request, pk):
    syllabus = get_object_or_404(Syllabus, pk=pk)
    return render(request, 'content/syllabus_detail.html', {'syllabus': syllabus})


# ============= NEW FUNCTIONALITY VIEWS =============

class BoardExamResultListView(ListView):
    """Board exam results listing"""
    model = BoardExamResult
    template_name = 'content/board_results.html'
    context_object_name = 'board_results'
    paginate_by = 20

    def get_queryset(self):
        queryset = BoardExamResult.objects.all().order_by('-result_date')
        
        # Filter by board
        board = self.request.GET.get('board')
        if board:
            queryset = queryset.filter(board=board)
        
        # Filter by exam type
        exam_type = self.request.GET.get('exam_type')
        if exam_type:
            queryset = queryset.filter(exam_type=exam_type)
        
        # Filter by year
        year = self.request.GET.get('year')
        if year:
            queryset = queryset.filter(year=year)
        
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['boards'] = BoardExamResult.BOARD_CHOICES
        context['exam_types'] = BoardExamResult._meta.get_field('exam_type').choices
        
        # Get available years
        years = BoardExamResult.objects.values_list('year', flat=True).distinct().order_by('-year')
        context['years'] = years[:10]
        
        return context


class ScholarshipListView(ListView):
    """Scholarships listing"""
    model = Scholarship
    template_name = 'content/scholarships.html'
    context_object_name = 'scholarships'
    paginate_by = 20

    def get_queryset(self):
        queryset = Scholarship.objects.filter(status='Open').order_by('-application_end_date')
        
        # Filter by state
        state_id = self.request.GET.get('state')
        if state_id:
            queryset = queryset.filter(state_id=state_id)
        
        # Filter by category
        category = self.request.GET.get('category')
        if category:
            queryset = queryset.filter(category=category)
        
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['states'] = State.objects.filter(is_featured=True)
        context['categories'] = Scholarship._meta.get_field('category').choices
        return context


class ImportantNotificationListView(ListView):
    """Important notifications listing"""
    model = ImportantNotification
    template_name = 'content/important_notifications.html'
    context_object_name = 'notifications'
    paginate_by = 20

    def get_queryset(self):
        queryset = ImportantNotification.objects.all().order_by('-is_urgent', '-published_date')
        
        # Filter by category
        category = self.request.GET.get('category')
        if category:
            queryset = queryset.filter(category=category)
        
        # Filter by state
        state_id = self.request.GET.get('state')
        if state_id:
            queryset = queryset.filter(state_id=state_id)
        
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = ImportantNotification._meta.get_field('category').choices
        context['states'] = State.objects.filter(is_featured=True)
        return context


class OnlineFormListView(ListView):
    """Online forms listing"""
    model = OnlineForm
    template_name = 'content/online_forms.html'
    context_object_name = 'forms'
    paginate_by = 20

    def get_queryset(self):
        queryset = OnlineForm.objects.filter(status='Active').order_by('-start_date')
        
        # Filter by category
        category = self.request.GET.get('category')
        if category:
            queryset = queryset.filter(category=category)
        
        # Filter by state
        state_id = self.request.GET.get('state')
        if state_id:
            queryset = queryset.filter(state_id=state_id)
        
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = OnlineForm._meta.get_field('category').choices
        context['states'] = State.objects.filter(is_featured=True)
        return context


class CertificateVerificationListView(ListView):
    """Certificate verification listing"""
    model = CertificateVerification
    template_name = 'content/certificate_verification.html'
    context_object_name = 'verifications'
    paginate_by = 20

    def get_queryset(self):
        queryset = CertificateVerification.objects.select_related(
            'organization', 'exam_category'
        ).order_by('-created_at')
        
        # Filter by organization
        org_id = self.request.GET.get('organization')
        if org_id:
            queryset = queryset.filter(organization_id=org_id)
        
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['organizations'] = Organization.objects.filter(is_featured=True)
        return context


# Function-based views for new features
def board_results(request):
    """Board exam results page"""
    view = BoardExamResultListView.as_view()
    return view(request)

def scholarships(request):
    """Scholarships page"""
    view = ScholarshipListView.as_view()
    return view(request)

def important_notifications(request):
    """Important notifications page"""
    view = ImportantNotificationListView.as_view()
    return view(request)

def online_forms(request):
    """Online forms page"""
    view = OnlineFormListView.as_view()
    return view(request)

def certificate_verification(request):
    """Certificate verification page"""
    view = CertificateVerificationListView.as_view()
    return view(request)


# ============= ARTICLE VIEWS =============

class ArticleListView(ListView):
    model = Article
    template_name = 'content/article_list.html'
    context_object_name = 'articles'
    paginate_by = 12

    def get_queryset(self):
        queryset = Article.published()
        category = self.request.GET.get('category')
        if category:
            queryset = queryset.filter(category=category)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Article.CATEGORIES
        context['selected_category'] = self.request.GET.get('category', '')
        return context


class ArticleDetailView(DetailView):
    model = Article
    template_name = 'content/article_detail.html'
    context_object_name = 'article'
    slug_url_kwarg = 'slug'

    def get_queryset(self):
        return Article.published()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['related'] = Article.published().exclude(pk=self.object.pk).filter(
            category=self.object.category
        )[:3]
        context['content_html'] = unlink_unpublished_guides(self.object.content)
        from .book import chapter_for_guide
        context['book_chapter'] = chapter_for_guide(_book_subjects(), self.object.slug)
        return context


def unlink_unpublished_guides(html):
    """Guides can link to tutorials scheduled for a later date. Until that date
    the link would be a 404, so it is shown as plain text instead; it becomes
    a link again by itself once the guide is published."""
    import re
    slugs = set(re.findall(r'href="/content/guides/([\w-]+)/"', html))
    if not slugs:
        return html
    live = set(Article.published().filter(slug__in=slugs).values_list('slug', flat=True))
    missing = slugs - live
    if not missing:
        return html
    pattern = re.compile(r'<a href="/content/guides/(' + '|'.join(map(re.escape, missing)) + r')/">(.*?)</a>', re.S)
    return pattern.sub(lambda m: m.group(2), html)


# ============= FAQ VIEW =============

def faq_list(request):
    """All FAQs grouped by category, in the model's category order"""
    labels = dict(FAQ.CATEGORIES)
    groups = {}
    for faq in FAQ.objects.all():
        groups.setdefault(faq.category, []).append(faq)
    faq_groups = [
        (key, labels[key], groups[key]) for key, _ in FAQ.CATEGORIES if key in groups
    ]
    return render(request, 'content/faq_list.html', {
        'faq_groups': faq_groups,
        'faqs': [faq for _, _, items in faq_groups for faq in items],
    })

def _hub_articles(slugs):
    """Published articles for the given slugs, in the given order (missing or
    not-yet-published slugs are skipped)."""
    found = {a.slug: a for a in Article.published().filter(slug__in=slugs)}
    return [found[s] for s in slugs if s in found]


from .study_plans import PLANS, WEEK_RHYTHM  # noqa: E402


def preparation_index(request):
    """Landing page for exam-wise preparation: one card per exam group."""
    from .prep_hubs import HUBS, MATHS
    hubs = []
    for hub in HUBS:
        slugs = {s for _, group in hub['sections'] for s in group}
        hubs.append({**hub, 'guide_count': len(_hub_articles(list(slugs)))})
    return render(request, 'content/prep_index.html', {
        'hubs': hubs,
        'maths': _hub_articles(MATHS),
        'plans': list(PLANS.values()),
    })


def preparation_hub(request, slug):
    """Everything for one exam group: guides, tutorials, tools and open jobs."""
    from django.http import Http404
    from django.urls import reverse
    from .prep_hubs import HUBS, HUBS_BY_SLUG, SHARED_LISTS
    hub = HUBS_BY_SLUG.get(slug)
    if hub is None:
        raise Http404('No such preparation page')
    # (heading, articles, shared): shared tutorial lists appear as short titles only
    sections = [(heading, arts, any(group is g for g in SHARED_LISTS)) for heading, group in hub['sections']
                if (arts := _hub_articles(group))]
    for _, arts, shared in sections:
        if shared:
            for a in arts:
                a.short = a.title.split(':')[0]
    results = [r for r in ExamResult.listed(ExamResult.objects.filter(hub['jobs']).select_related('organization')
                                            .order_by('-created_at'))][:6]
    admit_cards = [c for c in AdmitCard.listed(AdmitCard.objects.filter(hub['jobs']).select_related('organization')
                                               .order_by('-exam_date'))][:6]
    tools = [(reverse(name), label) for name, label in hub['tools']]
    jobs = written_up_jobs(
        JobPosting.open_jobs().filter(hub['jobs']).select_related('organization')
        .order_by('application_end_date')
    )
    return render(request, 'content/prep_hub.html', {
        'hub': hub,
        'sections': sections,
        'tools': tools,
        'jobs': jobs[:10],
        'results': results,
        'admit_cards': admit_cards,
        'other_hubs': [h for h in HUBS if h['slug'] != slug],
        'has_plan': slug in PLANS,
    })


def study_plan(request, slug):
    """Coaching-style week-by-week timetable for one exam group."""
    from django.http import Http404
    from .prep_hubs import HUBS_BY_SLUG
    plan = PLANS.get(slug)
    if plan is None:
        raise Http404('No study plan for this exam group')
    weeks = []
    for n, (focus, cells, reads) in enumerate(plan['weeks'], 1):
        weeks.append({
            'n': n, 'focus': focus,
            'cells': list(zip(plan['subjects'], cells)),
            'reads': _hub_articles(reads),
        })
    return render(request, 'content/study_plan.html', {
        'plan': plan,
        'hub': HUBS_BY_SLUG[slug],
        'weeks': weeks,
        'rhythm': WEEK_RHYTHM,
        'other_plans': [HUBS_BY_SLUG[k] for k in PLANS if k != slug],
    })


# ---- SSC CGL practice by subject (maths and reasoning) ----

CGL_SUBJECTS = {
    'quant': {
        'module': 'content.cgl_quant',
        'index_url': 'cgl_quant_index', 'topic_url': 'cgl_quant_topic', 'daily_url': 'cgl_quant_daily',
        'state_key': 's', 'icon': 'fa-calculator', 'crumb': 'CGL Maths', 'short': 'CGL Maths practice',
        'lower': 'maths',
        'page_title': 'SSC CGL Maths Syllabus and Topic-wise Practice',
        'og_title': 'SSC CGL Maths Syllabus and Practice',
        'meta': 'SSC CGL Quantitative Aptitude syllabus from the official 2026 notice, topic by topic, with '
                'practice questions, a daily quiz and progress tracking.',
        'h1': 'SSC CGL Maths: Syllabus and Practice, Topic by Topic',
        'sub': 'Quantitative Aptitude (Tier-I) and Mathematical Abilities (Tier-II)',
        'source_paras': 'para 13.10.3 for Tier-I and para 13.11.1 for Tier-II',
        'daily_title': 'SSC CGL Daily Maths Quiz',
        'pattern_note': 'Tier-I is used for shortlisting. Tier-II Paper-I is common to all posts; its maths and reasoning together make up Section-I.',
    },
    'reasoning': {
        'module': 'content.cgl_reasoning',
        'index_url': 'cgl_reasoning_index', 'topic_url': 'cgl_reasoning_topic', 'daily_url': 'cgl_reasoning_daily',
        'state_key': 's_reasoning', 'icon': 'fa-brain', 'crumb': 'CGL Reasoning', 'short': 'CGL Reasoning practice',
        'lower': 'reasoning',
        'page_title': 'SSC CGL Reasoning Syllabus and Topic-wise Practice',
        'og_title': 'SSC CGL Reasoning Syllabus and Practice',
        'meta': 'SSC CGL General Intelligence and Reasoning syllabus from the official 2026 notice, with topic '
                'practice, a daily quiz and progress tracking.',
        'h1': 'SSC CGL Reasoning: Syllabus and Practice, Topic by Topic',
        'sub': 'General Intelligence and Reasoning (Tier-I) and Reasoning (Tier-II)',
        'source_paras': 'para 13.10.1 for Tier-I and para 13.11.2 for Tier-II',
        'daily_title': 'SSC CGL Daily Reasoning Quiz',
        'pattern_note': 'Tier-I is used for shortlisting. Tier-II Paper-I is common to all posts; its maths and reasoning together make up Section-I.',
    },
    'ga': {
        'module': 'content.cgl_ga',
        'index_url': 'cgl_ga_index', 'topic_url': 'cgl_ga_topic', 'daily_url': 'cgl_ga_daily',
        'state_key': 's_ga', 'icon': 'fa-globe-asia', 'crumb': 'CGL GK', 'short': 'CGL GK practice',
        'lower': 'general awareness',
        'page_title': 'SSC CGL General Awareness Syllabus and GK Practice',
        'og_title': 'SSC CGL General Awareness Syllabus and Practice',
        'meta': 'SSC CGL General Awareness syllabus from the official 2026 notice, split into topics, with GK '
                'practice questions, a daily quiz and progress tracking.',
        'h1': 'SSC CGL General Awareness: Syllabus and GK Practice, Topic by Topic',
        'sub': 'General Awareness (Tier-I) and General Awareness (Tier-II, Section-II)',
        'source_paras': 'para 13.10.2 for Tier-I and para 13.11.4 for Tier-II',
        'daily_title': 'SSC CGL Daily GK Quiz',
        'pattern_note': 'Tier-I is used for shortlisting. In Tier-II Paper-I, General Awareness and English together '
                        'make up Section-II. Current affairs change every year, so pair this page with one monthly '
                        'current affairs source.',
    },
    'english': {
        'module': 'content.cgl_english',
        'index_url': 'cgl_english_index', 'topic_url': 'cgl_english_topic', 'daily_url': 'cgl_english_daily',
        'state_key': 's_english', 'icon': 'fa-spell-check', 'crumb': 'CGL English', 'short': 'CGL English practice',
        'lower': 'English',
        'page_title': 'SSC CGL English Syllabus and Topic-wise Practice',
        'og_title': 'SSC CGL English Syllabus and Practice',
        'meta': 'SSC CGL English syllabus from the official 2026 notice, topic by topic, with grammar and '
                'vocabulary practice, a daily quiz and progress tracking.',
        'h1': 'SSC CGL English: Syllabus and Practice, Topic by Topic',
        'sub': 'English Comprehension (Tier-I) and English Language and Comprehension (Tier-II)',
        'source_paras': 'para 13.10.4 for Tier-I and para 13.11.3 for Tier-II',
        'daily_title': 'SSC CGL Daily English Quiz',
        'pattern_note': 'Tier-I is used for shortlisting. In Tier-II Paper-I, English has the most questions of any '
                        'part (45 of 70 in Section-II), so it carries a lot of weight.',
    },
    'chsl_computer': {
        'module': 'content.chsl_computer', 'family': 'chsl', 'exam': 'SSC CHSL',
        'index_url': 'chsl_computer_index', 'topic_url': 'chsl_computer_topic', 'daily_url': 'chsl_computer_daily',
        'state_key': 's_chsl_computer', 'icon': 'fa-laptop', 'crumb': 'CHSL Computer',
        'short': 'CHSL Computer practice', 'lower': 'computer knowledge',
        'parent_url': 'chsl_hub', 'parent_crumb': 'SSC CHSL',
        'mark_right': 3, 'mark_wrong': 1, 'marks_label': 'Tier-II marks',
        'practice_note': 'Tap an option to check it at once. In the Tier-II Computer Knowledge Test each right '
                         'answer earns 3 marks and each wrong one costs 1, so answer only when you are fairly sure.',
        'page_title': 'SSC CHSL Computer Knowledge Syllabus and Practice',
        'og_title': 'SSC CHSL Computer Knowledge Practice',
        'meta': 'SSC CHSL Tier-II Computer Knowledge Test syllabus from the official 2026 notice, with topic practice, '
                'a daily quiz and progress tracking.',
        'h1': 'SSC CHSL Computer Knowledge: Syllabus and Practice',
        'sub': 'Computer Knowledge Test (Tier-II, Session-I, Section-III)',
        'source_paras': 'Tier-II scheme and syllabus',
        'daily_title': 'SSC CHSL Daily Computer Quiz',
        'pattern_note': 'The Computer Knowledge Test is qualifying: you must reach the minimum marks (30% for '
                        'unreserved, 25% for OBC and EWS, 20% for others), or you are out. For an unreserved '
                        'candidate that is 13.5 of 45 marks, which five right answers and no wrong ones cover.',
    },
}

# Values every practice subject has unless its entry says otherwise (the CGL subjects use these).
SUBJECT_DEFAULTS = {
    'family': 'cgl', 'exam': 'SSC CGL', 'parent_url': None, 'parent_crumb': None,
    'mark_right': 2, 'mark_wrong': 0.5, 'marks_label': 'Tier-I marks',
    'practice_note': 'Tap an option to check it at once. In the real Tier-I paper each right answer earns 2 marks '
                     'and each wrong one costs 0.50, so practise leaving a question when you cannot narrow it to '
                     'two options.',
}


def _cgl(subject):
    import importlib
    def full(key):
        return {**SUBJECT_DEFAULTS, **CGL_SUBJECTS[key]}
    subj = full(subject)
    keys = [k for k in CGL_SUBJECTS if full(k)['family'] == subj['family']]
    # next subject of the same exam, in a loop; None when the exam has only this one
    other = full(keys[(keys.index(subject) + 1) % len(keys)]) if len(keys) > 1 else None
    return subj, other, importlib.import_module(subj['module'])


def _cgl_questions_json(topics):
    """Questions for the browser: id, topic, text, options, answer, explanation."""
    import json
    return json.dumps([
        {'id': q['id'], 'topic': t['slug'], 'topicName': t['name'], 'q': q['q'], 'options': q['options'],
         'ans': q['ans'], 'why': q['why']}
        for t in topics for q in t['questions']
    ], ensure_ascii=False).replace('<', '\\u003c')


def cgl_index(request, subject):
    """Official syllabus for one CGL subject as a checklist, with practice links."""
    subj, other, data = _cgl(subject)
    NOTICE = data.NOTICE
    tutorial_slugs = {item[2] for _, items in data.SYLLABUS for item in items if item[2]}
    tutorials = {a.slug: a for a in _hub_articles(sorted(tutorial_slugs))}
    groups = []
    for name, items in data.SYLLABUS:
        groups.append((name, [
            {'label': label, 'page': page, 'tutorial': tutorials.get(tut), 'note': note}
            for label, page, tut, note in items
        ]))
    return render(request, 'content/cgl_index.html', {
        'subj': subj, 'other': other,
        'groups': groups,
        'topics': data.TOPICS,
        'pattern': data.PATTERN,
        'notice': NOTICE,
        'question_count': sum(len(t['questions']) for t in data.TOPICS),
    })


def cgl_topic(request, subject, topic):
    """One practice topic: rules, shortcuts, traps, worked examples and a question set."""
    from django.http import Http404
    subj, other, data = _cgl(subject)
    NOTICE = data.NOTICE
    t = data.TOPICS_BY_SLUG.get(topic)
    if t is None:
        raise Http404('No such practice topic')
    tutorial = _hub_articles([t['tutorial']])
    from .book import locate, BOOK
    return render(request, 'content/cgl_topic.html', {
        'subj': subj, 'other': other,
        'book': BOOK, 'chapter': locate(_book_subjects(), subject, topic),
        'topic': t,
        'tutorial': tutorial[0] if tutorial else None,
        'other_topics': [o for o in data.TOPICS if o['slug'] != topic],
        'notice': NOTICE,
        'questions': [
            {**q, 'lettered': list(zip('ABCD', q['options'])), 'letter': 'ABCD'[q['ans']],
             'answer': q['options'][q['ans']]}
            for q in t['questions']
        ],
    })


def _book_subjects():
    return {k: {**SUBJECT_DEFAULTS, **v} for k, v in CGL_SUBJECTS.items()}


def prep_book(request):
    """The SSC preparation book: front matter, contents by part and chapter, and the practice tests."""
    from .book import BOOK, contents
    from .cgl_quant import NOTICE as CGL_NOTICE
    from .chsl_computer import NOTICE as CHSL_NOTICE
    from . import cgl_mocks, chsl_mocks
    parts = contents(_book_subjects())
    return render(request, 'content/prep_book.html', {
        'book': BOOK, 'parts': parts,
        'chapter_count': sum(len(p['chapters']) for p in parts),
        'question_count': sum(p['question_count'] for p in parts),
        'first': parts[0]['chapters'][0],
        'cgl_notice': CGL_NOTICE, 'chsl_notice': CHSL_NOTICE,
        'mocks': [('cgl_mock_index', 'SSC CGL Tier-I mock tests', len(cgl_mocks.MOCKS)),
                  ('chsl_mock_index', 'SSC CHSL Tier-I mock test', len(chsl_mocks.MOCKS))],
    })


def cgl_daily(request, subject):
    """Daily 10-question quiz. The browser picks the questions for the day,
    mixing today's topic with questions due for revision."""
    subj, other, data = _cgl(subject)
    return render(request, 'content/cgl_daily.html', {
        'subj': subj, 'other': other,
        'topics': data.TOPICS,
        'questions_json': _cgl_questions_json(data.TOPICS),
    })


def chsl_hub(request):
    """SSC CHSL: the pattern from the 2026 notice and where to practise each part."""
    from . import chsl_computer
    guide = _hub_articles(['ssc-chsl-2026-exam-pattern-syllabus'])
    admit = AdmitCard.objects.filter(slug='ssc-chsl-2026-tier-1-admit-card').first()
    subjects = [{**SUBJECT_DEFAULTS, **CGL_SUBJECTS[k]} for k in ('quant', 'reasoning', 'english', 'ga')]
    return render(request, 'content/chsl_hub.html', {
        'notice': chsl_computer.NOTICE,
        'guide': guide[0] if guide else None,
        'admit': admit,
        'subjects': subjects,
        'computer': {**SUBJECT_DEFAULTS, **CGL_SUBJECTS['chsl_computer']},
        'computer_topics': chsl_computer.TOPICS,
        'computer_count': sum(len(t['questions']) for t in chsl_computer.TOPICS),
    })


def _cgl_mock_summary(mock):
    return {
        'slug': mock['slug'], 'name': mock['name'],
        'sections': [{'key': s['key'], 'name': s['name'], 'count': len(s['questions'])} for s in mock['sections']],
        'total': sum(len(s['questions']) for s in mock['sections']),
    }


# Full mock tests per exam: the data module, page names and the browser storage key
MOCK_EXAMS = {
    'cgl': {'module': 'cgl_mocks', 'name': 'SSC CGL', 'crumb': 'CGL Mock Test', 'index': 'cgl_mock_index',
            'test': 'cgl_mock_test', 'key': 'sn_cglm_v1', 'template': 'content/cgl_mock_index.html',
            'links': [('cgl_quant_index', 'CGL Maths'), ('cgl_reasoning_index', 'CGL Reasoning')]},
    'chsl': {'module': 'chsl_mocks', 'name': 'SSC CHSL', 'crumb': 'CHSL Mock Test', 'index': 'chsl_mock_index',
             'test': 'chsl_mock_test', 'key': 'sn_chslm_v1', 'template': 'content/chsl_mock_index.html',
             'links': [('chsl_hub', 'CHSL Practice'), ('cgl_quant_index', 'Maths practice'),
                       ('cgl_english_index', 'English practice')]},
}


def _mock_exam(exam):
    import importlib
    conf = MOCK_EXAMS[exam]
    module = importlib.import_module(f'.{conf["module"]}', __package__)
    return conf, module


def cgl_mock_index(request, exam='cgl'):
    """Tier-I full mock tests for one exam: the pattern, how to use a mock, and the list."""
    from .cgl_quant import NOTICE
    conf, mocks = _mock_exam(exam)
    if exam == 'chsl':
        from .chsl_computer import NOTICE
    return render(request, conf['template'], {
        'exam': conf,
        'mocks': [_cgl_mock_summary(m) for m in mocks.MOCKS],
        'notice': NOTICE,
        'minutes': mocks.SECTION_MINUTES,
        'mark_right': mocks.MARK_RIGHT,
        'mark_wrong': mocks.MARK_WRONG,
    })


def cgl_mock_test(request, slug, exam='cgl'):
    """One timed mock test. The exam runs in the browser; nothing is sent to the server."""
    import json
    from django.http import Http404
    conf, cgl_mocks = _mock_exam(exam)
    mock = cgl_mocks.MOCKS_BY_SLUG.get(slug)
    if mock is None:
        raise Http404('No such mock test')
    data = {
        'slug': mock['slug'], 'name': mock['name'],
        'minutes': cgl_mocks.SECTION_MINUTES, 'right': cgl_mocks.MARK_RIGHT, 'wrong': cgl_mocks.MARK_WRONG,
        'sections': [{'key': s['key'], 'name': s['name'], 'questions': s['questions']} for s in mock['sections']],
    }
    return render(request, 'content/cgl_mock_test.html', {
        'exam': conf,
        'mock': _cgl_mock_summary(mock),
        'mock_json': json.dumps(data, ensure_ascii=False).replace('<', '\\u003c'),
        'minutes': cgl_mocks.SECTION_MINUTES,
        'mark_right': cgl_mocks.MARK_RIGHT,
        'mark_wrong': cgl_mocks.MARK_WRONG,
    })
