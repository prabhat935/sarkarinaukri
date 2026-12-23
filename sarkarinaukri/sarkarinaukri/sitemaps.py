"""
Dynamic XML sitemaps for all content types.
Regenerated on every Google/Bing fetch — always reflects current data.
"""
from django.contrib.sitemaps import Sitemap
from django.urls import reverse

from content.models import (
    JobPosting, ExamResult, AdmitCard, Syllabus,
    AnswerKey, ImportantNotification, Article,
)

from .context_processors import content_section_flags


class HttpsSitemap(Sitemap):
    # The site is only served over HTTPS; Railway terminates TLS before Django
    protocol = 'https'


class StaticPagesSitemap(HttpsSitemap):
    """Home page, list pages, and legal pages."""
    changefreq = 'daily'

    # List pages that are left out while they have nothing to show
    OPTIONAL_PAGES = {
        'scholarships':            'has_scholarships',
        'important_notifications': 'has_notifications',
        'online_forms':            'has_online_forms',
        'faq':                     'has_faqs',
        'result_list':             'results_in_menu',
        'admit_card_list':         'admit_cards_in_menu',
        'answer_key_list':         'has_answer_keys',
        'syllabus_list':           'has_syllabus',
        'board_results':           'has_board_results',
    }

    def items(self):
        flags = content_section_flags()
        return [
            item for item in self._all_items()
            if flags.get(self.OPTIONAL_PAGES.get(item[0]), True)
        ]

    def _all_items(self):
        return [
            ('home',                      1.0),
            ('article_list',              0.9),
            ('faq',                       0.8),
            ('age_calculator',            0.8),
            ('photo_resizer',             0.8),
            ('typing_test',               0.8),
            ('salary_calculator',         0.8),
            ('score_calculator',          0.8),
            ('cgpa_converter',            0.8),
            ('exam_countdown',            0.8),
            ('eligibility_finder',        0.8),
            ('hindi_typing_test',         0.8),
            ('job_list',                  1.0),
            ('result_list',               0.9),
            ('admit_card_list',           0.9),
            ('answer_key_list',           0.8),
            ('syllabus_list',             0.8),
            ('board_results',             0.8),
            ('scholarships',              0.7),
            ('important_notifications',   0.8),
            ('online_forms',              0.7),
            ('about_us',                  0.4),
            ('about_authors',             0.4),
            ('contact',                   0.3),
            ('privacy_policy',            0.3),
            ('terms_of_service',          0.3),
            ('disclaimer',                0.3),
        ]

    def location(self, item):
        url_name, _ = item
        if url_name == 'home':
            return '/'  # Served by Wagtail, so it has no Django URL name
        return reverse(url_name)

    def priority(self, item):
        _, prio = item
        return prio


class JobPostingSitemap(HttpsSitemap):
    """Active jobs with real descriptions. Closed and boilerplate jobs are noindexed."""
    changefreq = 'weekly'
    priority = 0.8

    def items(self):
        return JobPosting.indexable().order_by('-created_at')

    def location(self, obj):
        return reverse('job_detail', args=[obj.pk])

    def lastmod(self, obj):
        return obj.updated_at


class ExamResultSitemap(HttpsSitemap):
    changefreq = 'monthly'
    priority = 0.7

    def items(self):
        # Only results with a written description; title-and-link pages are noindexed
        return [r for r in ExamResult.objects.order_by('-result_date') if r.is_indexable]

    def location(self, obj):
        return reverse('result_detail', args=[obj.pk])

    def lastmod(self, obj):
        return obj.updated_at


class AdmitCardSitemap(HttpsSitemap):
    changefreq = 'weekly'
    priority = 0.8

    def items(self):
        # Only admit cards with written details; title-and-link pages are noindexed
        return [a for a in AdmitCard.objects.order_by('-admit_card_date') if a.is_indexable]

    def location(self, obj):
        return reverse('admit_card_detail', args=[obj.pk])

    def lastmod(self, obj):
        return obj.updated_at


class SyllabusSitemap(HttpsSitemap):
    changefreq = 'monthly'
    priority = 0.6

    def items(self):
        # Only syllabus pages with a real write-up; the rest are noindexed
        return Syllabus.listed()

    def location(self, obj):
        return reverse('syllabus_detail', args=[obj.pk])

    def lastmod(self, obj):
        return obj.updated_at


class ArticleSitemap(HttpsSitemap):
    changefreq = 'monthly'
    priority = 0.8

    def items(self):
        return Article.published()

    def location(self, obj):
        return reverse('article_detail', args=[obj.slug])

    def lastmod(self, obj):
        return obj.updated_at


class PreparationSitemap(HttpsSitemap):
    """Exam-wise preparation pages: the index and one page per exam group."""
    changefreq = 'weekly'
    priority = 0.9

    def items(self):
        from content.prep_hubs import HUBS
        from content.study_plans import PLANS
        from content.cgl_quant import TOPICS as CGL_QUANT
        from content.cgl_reasoning import TOPICS as CGL_REASONING
        from content.cgl_ga import TOPICS as CGL_GA
        from content.cgl_english import TOPICS as CGL_ENGLISH
        from content.chsl_computer import TOPICS as CHSL_COMPUTER
        return ([''] + [h['slug'] for h in HUBS]
                + ['plan:' + k for k in PLANS]
                + ['cglq:'] + ['cglq:' + t['slug'] for t in CGL_QUANT]
                + ['cglr:'] + ['cglr:' + t['slug'] for t in CGL_REASONING] + ['cglm:']
                + ['cglg:'] + ['cglg:' + t['slug'] for t in CGL_GA]
                + ['cgle:'] + ['cgle:' + t['slug'] for t in CGL_ENGLISH]
                + ['chsl:', 'chslc:', 'chslm:', 'book:'] + ['chslc:' + t['slug'] for t in CHSL_COMPUTER])

    def location(self, slug):
        if not slug:
            return reverse('preparation_index')
        if slug == 'cglq:':
            return reverse('cgl_quant_index')
        if slug.startswith('cglq:'):
            return reverse('cgl_quant_topic', args=[slug[5:]])
        if slug == 'cglg:':
            return reverse('cgl_ga_index')
        if slug.startswith('cglg:'):
            return reverse('cgl_ga_topic', args=[slug[5:]])
        if slug == 'cgle:':
            return reverse('cgl_english_index')
        if slug.startswith('cgle:'):
            return reverse('cgl_english_topic', args=[slug[5:]])
        if slug == 'chsl:':
            return reverse('chsl_hub')
        if slug == 'chslc:':
            return reverse('chsl_computer_index')
        if slug == 'chslm:':
            return reverse('chsl_mock_index')
        if slug == 'book:':
            return reverse('prep_book')
        if slug.startswith('chslc:'):
            return reverse('chsl_computer_topic', args=[slug[6:]])
        if slug == 'cglm:':
            return reverse('cgl_mock_index')
        if slug == 'cglr:':
            return reverse('cgl_reasoning_index')
        if slug.startswith('cglr:'):
            return reverse('cgl_reasoning_topic', args=[slug[5:]])
        if slug.startswith('plan:'):
            return reverse('study_plan', args=[slug[5:]])
        return reverse('preparation_hub', args=[slug])


# Collected for use in urls.py
sitemaps = {
    'static':       StaticPagesSitemap,
    'articles':     ArticleSitemap,
    'jobs':         JobPostingSitemap,
    'results':      ExamResultSitemap,
    'admit-cards':  AdmitCardSitemap,
    'syllabus':     SyllabusSitemap,
    'preparation':  PreparationSitemap,
}
