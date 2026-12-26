"""
Context processors for passing global settings to templates
"""
from django.conf import settings
from django.core.cache import cache

SECTION_FLAGS_SECONDS = 300


def content_section_flags():
    """Section flags, cached for a few minutes: they run about ten queries and
    only change when content does, but every page needs them for the menus."""
    return cache.get_or_set('content_section_flags', _compute_section_flags, SECTION_FLAGS_SECONDS)


def _compute_section_flags():
    """
    Which optional sections have something to show. Empty sections are hidden
    from navigation and the sitemap so visitors never land on a blank page.
    """
    from content.models import (
        FAQ, AdmitCard, AnswerKey, ExamResult, ImportantNotification, JobPosting, OnlineForm,
        Scholarship, Syllabus, written_up_jobs,
    )

    results = ExamResult.listed()
    admit_cards = AdmitCard.listed()

    return {
        'has_scholarships': Scholarship.objects.filter(status='Open').exists(),
        'has_notifications': ImportantNotification.objects.exists(),
        'has_online_forms': OnlineForm.objects.filter(status='Active').exists(),
        'has_faqs': FAQ.objects.exists(),
        # Results, admit cards, answer keys and syllabus count only when an
        # entry has a real write-up, not just a title and a link
        'has_results': bool(results),
        'has_admit_cards': bool(admit_cards),
        # Menus link these sections only once they have a few entries
        'results_in_menu': len(results) >= 3,
        'admit_cards_in_menu': len(admit_cards) >= 3,
        'has_answer_keys': bool(AnswerKey.listed()),
        'has_syllabus': bool(Syllabus.listed()),
        # Closed jobs link only once a written-up post has closed
        'has_closed_jobs': bool(written_up_jobs(JobPosting.objects.exclude(JobPosting.open_q()))),
        # Board results are bare links to board websites with no write-up
        'has_board_results': False,
    }


from content.states import STATE_NAMES

NO_ADS_COOKIE = 'sn_no_ads'


def is_owner_device(request):
    """True for staff users and for any browser a staff user has logged in
    from (the no-ads cookie set by OwnerNoAdsMiddleware stays after logout)."""
    user = getattr(request, 'user', None)
    return bool((user is not None and user.is_authenticated and user.is_staff)
                or request.COOKIES.get(NO_ADS_COOKIE) == '1')


def monetization_context(request):
    """
    Add monetization settings (Google AdSense, Analytics) to template context
    """
    return {
        'vapid_public_key': settings.VAPID_PUBLIC_KEY if settings.VAPID_PRIVATE_KEY else '',
        'google_adsense_client_id': settings.GOOGLE_ADSENSE_CLIENT_ID,
        'google_adsense_enabled': settings.GOOGLE_ADSENSE_ENABLED,
        # The site owner's devices never load ads, so they cannot click their
        # own ads by accident (an AdSense invalid-traffic risk)
        'show_ads': bool(settings.GOOGLE_ADSENSE_ENABLED and settings.GOOGLE_ADSENSE_CLIENT_ID
                         and not is_owner_device(request)),
        'google_analytics_id': settings.GOOGLE_ANALYTICS_ID,
        'site_name': settings.SITE_NAME,
        'site_description': settings.SITE_DESCRIPTION,
        'site_keywords': settings.SITE_KEYWORDS,
        'static_version': getattr(settings, 'STATIC_VERSION', '1'),
        'indian_states': STATE_NAMES,
        **content_section_flags(),
    }
