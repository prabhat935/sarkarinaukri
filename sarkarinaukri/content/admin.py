# content/admin.py

from django.contrib import admin
from django.utils.html import format_html

from .models import (
    Organization, ExamCategory, State, QualificationLevel,
    JobPosting, ExamResult, AdmitCard, AnswerKey, Syllabus,
    AdmissionForm, CertificateVerification, SavedJob, DetectedNotice, DetectorRun, FinderSearch
)
from .search_ping import job_url, notify, notify_jobs


class IndexNowAdminMixin:
    """Tell Bing and other IndexNow engines when a page is added, edited or
    removed in the admin. Google's Indexing API only allows job pages, so
    these pages reach Google through the sitemap instead."""
    detail_url_name = None

    def _page_url(self, obj):
        from django.urls import reverse
        from .search_ping import SITE_URL
        return SITE_URL + reverse(self.detail_url_name, args=[obj.pk])

    def save_model(self, request, obj, form, change):
        super().save_model(request, obj, form, change)
        notify([self._page_url(obj)], google=False)

    def delete_model(self, request, obj):
        url = self._page_url(obj)
        super().delete_model(request, obj)
        notify([url], google=False)

    def delete_queryset(self, request, queryset):
        urls = [self._page_url(o) for o in queryset]
        super().delete_queryset(request, queryset)
        notify(urls, google=False)


# ============= REFERENCE MODELS =============

@admin.register(Organization)
class OrganizationAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_featured', 'created_at')
    search_fields = ('name', 'slug')
    list_filter = ('is_featured', 'created_at')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(ExamCategory)
class ExamCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_featured')
    search_fields = ('name', 'slug')
    list_filter = ('is_featured',)
    prepopulated_fields = {'slug': ('name',)}


@admin.register(State)
class StateAdmin(admin.ModelAdmin):
    list_display = ('name', 'code', 'is_featured')
    search_fields = ('name', 'code')
    list_filter = ('is_featured',)


@admin.register(QualificationLevel)
class QualificationLevelAdmin(admin.ModelAdmin):
    list_display = ('level',)
    readonly_fields = ('level',)


# ============= MAIN CONTENT MODELS =============

@admin.register(JobPosting)
class JobPostingAdmin(admin.ModelAdmin):
    list_display = ('title', 'organization', 'state', 'exam_category', 'status', 'days_remaining', 'created_at')
    search_fields = ('title', 'organization__name', 'state__name', 'exam_category__name')
    list_filter = ('status', 'state', 'organization', 'exam_category', 'job_level', 'created_at')
    prepopulated_fields = {'slug': ('title',)}
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'slug', 'description', 'status')
        }),
        ('Organization & Category', {
            'fields': ('organization', 'exam_category', 'state')
        }),
        ('Job Location (for Google job search)', {
            'fields': ('location_street', 'location_city', 'location_region', 'location_postal_code'),
            'description': 'The hiring office as printed in the official notice. Leave blank if the job is across India with no single office.',
        }),
        ('Job Details', {
            'fields': ('year', 'vacancies', 'job_level', 'qualification_level', 'min_age', 'max_age', 'salary_min', 'salary_max')
        }),
        ('Eligibility', {
            'fields': ('eligibility', 'experience_required', 'gender_preference')
        }),
        ('Important Dates', {
            'fields': ('application_start_date', 'application_end_date', 'exam_date', 'interview_date', 'result_date')
        }),
        ('Application', {
            'fields': ('application_link', 'application_fee')
        }),
        ('SEO', {
            'fields': ('meta_description', 'meta_keywords')
        }),
        ('Official notice tracking (not shown on the site)', {
            'fields': ('watch_words', 'notices_found'),
            'description': 'The notice checker ties new official notices to this job when one of these words, '
                           'or an advertisement number in the title or source line, is in the notice title '
                           'and the notice comes from the same body. Closed jobs stay watched for a year.',
        }),
    )
    readonly_fields = ('created_at', 'updated_at', 'notices_found')
    date_hierarchy = 'created_at'

    @admin.display(description='Official notices found for this job')
    def notices_found(self, obj):
        if not obj or not obj.pk:
            return '-'
        from django.utils.html import format_html_join
        from .notice_detector import job_watch_words
        words = ', '.join(w.strip() for w in job_watch_words(obj)) or 'none: add some above'
        rows = obj.detected_notices.order_by('-found_at')[:15]
        listed = format_html_join('', '<li><a href="{}" target="_blank" rel="noopener">{}</a> ({}, {})</li>',
                                  ((n.url, n.title[:110], n.found_at.strftime('%d %b %Y'), n.get_status_display())
                                   for n in rows))
        return format_html('<p>Match words in use: {}</p><ul>{}</ul>', words, listed or format_html('<li>None yet</li>'))

    # Tell Google (Indexing API) and Bing (IndexNow) straight away when a job
    # is added, edited or removed, instead of waiting for the next crawl.
    def save_model(self, request, obj, form, change):
        super().save_model(request, obj, form, change)
        notify_jobs([obj])

    def delete_model(self, request, obj):
        url = job_url(obj)
        super().delete_model(request, obj)
        notify([url], deleted=True)

    def delete_queryset(self, request, queryset):
        urls = [job_url(j) for j in queryset]
        super().delete_queryset(request, queryset)
        notify(urls, deleted=True)


@admin.register(ExamResult)
class ExamResultAdmin(IndexNowAdminMixin, admin.ModelAdmin):
    detail_url_name = 'result_detail'
    list_display = ('exam_name', 'organization', 'state', 'exam_year', 'result_date', 'is_official')
    search_fields = ('exam_name', 'organization__name', 'state__name')
    list_filter = ('is_official', 'organization', 'state', 'exam_year', 'result_date')
    prepopulated_fields = {'slug': ('exam_name',)}
    fieldsets = (
        ('Basic Information', {
            'fields': ('exam_name', 'slug', 'description', 'organization', 'exam_category', 'state')
        }),
        ('Result Details', {
            'fields': ('exam_year', 'result_date', 'total_posts', 'selected_candidates', 'is_official')
        }),
        ('Download Links', {
            'fields': ('result_pdf_link', 'merit_list_link', 'cutoff_marks_link')
        }),
        ('SEO', {
            'fields': ('meta_description',)
        }),
    )
    readonly_fields = ('created_at', 'updated_at')


@admin.register(AdmitCard)
class AdmitCardAdmin(IndexNowAdminMixin, admin.ModelAdmin):
    detail_url_name = 'admit_card_detail'
    list_display = ('exam_name', 'organization', 'exam_date', 'admit_card_date')
    search_fields = ('exam_name', 'organization__name')
    list_filter = ('organization', 'state', 'exam_date', 'admit_card_date')
    prepopulated_fields = {'slug': ('exam_name',)}
    fieldsets = (
        ('Basic Information', {
            'fields': ('exam_name', 'slug', 'description', 'organization', 'exam_category', 'state')
        }),
        ('Admit Card Details', {
            'fields': ('exam_date', 'admit_card_date', 'exam_time', 'exam_duration', 'download_link')
        }),
        ('Instructions', {
            'fields': ('instructions',)
        }),
    )
    readonly_fields = ('created_at', 'updated_at')


@admin.register(AnswerKey)
class AnswerKeyAdmin(admin.ModelAdmin):
    list_display = ('exam_name', 'organization', 'exam_year', 'shift_number', 'is_official', 'is_provisional')
    search_fields = ('exam_name', 'organization__name')
    list_filter = ('organization', 'state', 'exam_year', 'is_official', 'is_provisional')
    prepopulated_fields = {'slug': ('exam_name',)}
    fieldsets = (
        ('Basic Information', {
            'fields': ('exam_name', 'slug', 'description', 'organization', 'exam_category', 'state')
        }),
        ('Exam Details', {
            'fields': ('exam_year', 'exam_date', 'shift_number')
        }),
        ('Answer Key Links', {
            'fields': ('question_paper_link', 'answer_key_link', 'solution_pdf_link')
        }),
        ('Status', {
            'fields': ('is_official', 'is_provisional')
        }),
    )
    readonly_fields = ('created_at', 'updated_at')


@admin.register(Syllabus)
class SyllabusAdmin(IndexNowAdminMixin, admin.ModelAdmin):
    detail_url_name = 'syllabus_detail'
    list_display = ('exam_name', 'organization', 'exam_year')
    search_fields = ('exam_name', 'organization__name')
    list_filter = ('organization', 'state', 'exam_year')
    prepopulated_fields = {'slug': ('exam_name',)}
    fieldsets = (
        ('Basic Information', {
            'fields': ('exam_name', 'slug', 'organization', 'exam_category', 'state')
        }),
        ('Syllabus Details', {
            'fields': ('exam_year', 'subjects', 'detailed_syllabus_link')
        }),
        ('Study Material', {
            'fields': ('important_topics', 'previous_papers_link')
        }),
    )
    readonly_fields = ('created_at', 'updated_at')


# Hidden from the admin (never used; data kept): admin.register(AdmissionForm)
class AdmissionFormAdmin(admin.ModelAdmin):
    list_display = ('name', 'institution_name', 'form_start_date', 'form_end_date', 'status')
    search_fields = ('name', 'institution_name')
    list_filter = ('status', 'state', 'exam_category', 'form_start_date')
    prepopulated_fields = {'slug': ('name',)}
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'slug', 'institution_name', 'exam_category', 'state')
        }),
        ('Important Dates', {
            'fields': ('form_start_date', 'form_end_date', 'merit_list_date', 'counselling_date')
        }),
        ('Form Details', {
            'fields': ('form_link', 'application_fee', 'eligibility', 'status')
        }),
    )
    readonly_fields = ('created_at', 'updated_at')


# Hidden from the admin (never used; data kept): admin.register(CertificateVerification)
class CertificateVerificationAdmin(admin.ModelAdmin):
    list_display = ('exam_name', 'organization', 'year')
    search_fields = ('exam_name', 'organization__name')
    list_filter = ('organization', 'exam_category', 'year')
    prepopulated_fields = {'slug': ('exam_name',)}
    fieldsets = (
        ('Basic Information', {
            'fields': ('exam_name', 'slug', 'organization', 'exam_category', 'year')
        }),
        ('Verification Details', {
            'fields': ('verification_link', 'instructions')
        }),
    )
    readonly_fields = ('created_at', 'updated_at')


# Hidden from the admin (never used; data kept): admin.register(SavedJob)
class SavedJobAdmin(admin.ModelAdmin):
    list_display = ('user', 'job_title', 'saved_at')
    search_fields = ('user__username', 'user__email', 'job__title')
    list_filter = ('saved_at',)
    readonly_fields = ('saved_at', 'user', 'job')
    
    def job_title(self, obj):
        return obj.job.title
    job_title.short_description = 'Job Title'

@admin.register(DetectedNotice)
class DetectedNoticeAdmin(admin.ModelAdmin):
    """Notices found on official websites by content/notice_detector.py.
    Review them here; write any post by hand from the official PDF."""
    list_display = ('title_link', 'source', 'for_job', 'found_at', 'status')
    list_filter = ('status', ('job', admin.EmptyFieldListFilter), 'source')
    search_fields = ('title', 'url', 'job__title')
    list_editable = ('status',)
    readonly_fields = ('source', 'title', 'url', 'found_at', 'matched_on')
    autocomplete_fields = ('job',)
    actions = ['mark_done', 'mark_ignored', 'match_again']
    change_list_template = 'admin/content/detectednotice/change_list.html'

    def changelist_view(self, request, extra_context=None):
        # Open on the "to review" list unless the editor picked a filter
        if not request.GET and request.method == 'GET':
            from django.http import HttpResponseRedirect
            return HttpResponseRedirect(request.path + '?status__exact=new')
        extra_context = extra_context or {}
        extra_context['last_run'] = DetectorRun.objects.first()
        from .notice_detector import SOURCES
        extra_context['covered_sources'] = list(dict.fromkeys(s['name'] for s in SOURCES))
        return super().changelist_view(request, extra_context=extra_context)

    @admin.display(description='Notice', ordering='title')
    def title_link(self, obj):
        return format_html('<a href="{}" target="_blank" rel="noopener">{}</a>', obj.url, obj.title[:120])

    @admin.display(description='For job on the site', ordering='job__title')
    def for_job(self, obj):
        if not obj.job:
            return '-'
        from django.urls import reverse
        job = obj.job
        state = 'open' if job.is_open else 'closed: look for admit card / result'
        return format_html('<a href="{}">{}</a><br><small>{} &middot; matched "{}"</small>',
                           reverse('admin:content_jobposting_change', args=[job.pk]), job.title[:70],
                           state, obj.matched_on)

    @admin.action(description='Match to jobs on the site again')
    def match_again(self, request, queryset):
        from .notice_detector import match_notices
        n = match_notices(queryset.filter(job__isnull=True))
        self.message_user(request, f'{n} notice(s) matched to a job.')

    @admin.action(description='Mark as posted / handled')
    def mark_done(self, request, queryset):
        self.message_user(request, f'{queryset.update(status="done")} marked as handled.')

    @admin.action(description='Mark as ignored')
    def mark_ignored(self, request, queryset):
        self.message_user(request, f'{queryset.update(status="ignored")} marked as ignored.')

    def get_urls(self):
        from django.urls import path
        return [path('check-now/', self.admin_site.admin_view(self.check_now), name='content_detectednotice_check_now')] + super().get_urls()

    def check_now(self, request):
        import threading
        from django.contrib import messages
        from django.db import connection
        from django.http import HttpResponseRedirect
        from .notice_detector import run_detection

        def work():
            try:
                run_detection()
            finally:
                connection.close()
        threading.Thread(target=work, daemon=True).start()
        messages.info(request, 'Checking the official websites now. Reload this page in about a minute to see new notices; the result for each site is under "Notice checks".')
        return HttpResponseRedirect('../?status__exact=new')

    def has_add_permission(self, request):
        return False


@admin.register(DetectorRun)
class DetectorRunAdmin(admin.ModelAdmin):
    list_display = ('started_at', 'finished_at', 'new_count', 'summary')
    readonly_fields = ('slot', 'started_at', 'finished_at', 'new_count', 'report')

    @admin.display(description='Result per site')
    def summary(self, obj):
        return format_html('<span style="white-space:pre-line">{}</span>', obj.report or 'running...')

    def has_add_permission(self, request):
        return False


@admin.register(FinderSearch)
class FinderSearchAdmin(admin.ModelAdmin):
    """What students look for in the job eligibility finder: anonymous counts
    of the filters chosen, summarised above the list."""
    list_display = ('created_at', 'qualifications', 'category', 'state', 'scope', 'sectors', 'job_type', 'age_band', 'matches')
    list_filter = ('category', 'scope', 'job_type', 'age_band', 'pwbd', 'state')
    date_hierarchy = 'created_at'
    change_list_template = 'admin/content/findersearch/change_list.html'

    QUAL_NAMES = {'q10': '10th', 'iti': 'ITI', 'q12': '12th', 'dip': 'Diploma', 'grad': 'Graduate',
                  'eng': 'B.E./B.Tech', 'pg': 'Post graduate', 'ca': 'CA/CMA/CS', 'phd': 'Ph.D'}

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def changelist_view(self, request, extra_context=None):
        import datetime
        from collections import Counter
        from django.utils import timezone
        since = timezone.now() - datetime.timedelta(days=30)
        rows = list(FinderSearch.objects.filter(created_at__gte=since).values(
            'qualifications', 'category', 'state', 'scope', 'job_type', 'sectors', 'age_band', 'matches'))
        cat_names = dict(ExamCategory.objects.values_list('slug', 'name'))
        cat_names['other'] = 'Other'

        def top(counter, names=None, n=10):
            return [((names or {}).get(k, k) or 'Not chosen', v) for k, v in counter.most_common(n)]
        quals = Counter(q for r in rows for q in r['qualifications'].split(',') if q)
        sectors = Counter(s for r in rows for s in r['sectors'].split(',') if s)
        summary = [
            ('Qualifications ticked', top(quals, self.QUAL_NAMES)),
            ('States chosen', top(Counter(r['state'] or 'All India / none' for r in rows))),
            ('Sectors ticked', top(sectors, cat_names) or [('All sectors (none ticked)', len(rows))]),
            ('Category', top(Counter(r['category'] for r in rows),
                             {'gen': 'General/EWS', 'obc': 'OBC', 'scst': 'SC/ST'})),
            ('Age range', top(Counter(r['age_band'] for r in rows))),
            ('Job type', top(Counter(r['job_type'] for r in rows),
                             {'all': 'All', 'regular': 'Regular jobs', 'appr': 'Apprenticeships'})),
        ]
        no_match = sum(1 for r in rows if not r['matches'])
        extra_context = {**(extra_context or {}), 'finder_total': len(rows), 'finder_summary': summary,
                         'finder_no_match': no_match}
        return super().changelist_view(request, extra_context=extra_context)
