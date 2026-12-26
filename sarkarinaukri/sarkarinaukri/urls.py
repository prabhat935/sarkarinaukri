from django.conf import settings
from django.views.decorators.csrf import csrf_exempt
from sarkarinaukri.lang import set_language
from django.urls import include, path
from django.contrib import admin
from django.contrib.sitemaps.views import sitemap
from django.http import HttpResponse
from django.views.generic.base import RedirectView

from wagtail.admin import urls as wagtailadmin_urls
from wagtail import urls as wagtail_urls
from wagtail.documents import urls as wagtaildocs_urls

from content.feed_views import notices_feed
from content.notice_detector import ingest_notices_view, run_detector_view
from search import views as search_views
from home import views as home_views
from notifications import views as notification_views
from .sitemaps import sitemaps
from content.search_ping import INDEXNOW_KEY, SITE_URL


def robots_txt(request):
    # Always the www address, the one the site is served on
    host = SITE_URL if request.get_host().split(':')[0].endswith('sarkarinaukriresult.online')         else request.build_absolute_uri('/').rstrip('/')
    lines = [
        "User-agent: *",
        "Disallow: /django-admin/",
        "Disallow: /admin/",
        "Disallow: /notifications/",
        "Disallow: /internal/",
        "Disallow: /lang/",
        "Disallow: /search/?*",
        "Allow: /search/",
        "",
        f"Sitemap: {host}/sitemap.xml",
    ]
    return HttpResponse('\n'.join(lines), content_type='text/plain')


def indexnow_key(request):
    # IndexNow checks this file to confirm the pings really come from us
    return HttpResponse(INDEXNOW_KEY, content_type='text/plain')


def ads_txt(request):
    content = "google.com, pub-2969963906699889, DIRECT, f08c47fec0942fa0\n"
    return HttpResponse(content, content_type='text/plain')



urlpatterns = [
    path("django-admin/", admin.site.urls),
    path("admin/", include(wagtailadmin_urls)),
    path("documents/", include(wagtaildocs_urls)),
    path("search/", search_views.search, name="search"),
    path("content/", include("content.urls")),
    path("notifications/", include("notifications.urls")),

    # SEO
    path("sitemap.xml", sitemap, {"sitemaps": sitemaps},
         name="django.contrib.sitemaps.views.sitemap"),
    path("robots.txt", robots_txt, name="robots_txt"),
    path("sw.js", notification_views.service_worker, name="service_worker"),
    path("job-alerts/", notification_views.alerts_page, name="job_alerts"),
    path("ads.txt", ads_txt, name="ads_txt"),
    path("favicon.ico", RedirectView.as_view(url="/static/img/favicon.ico", permanent=True)),
    path(f"{INDEXNOW_KEY}.txt", indexnow_key, name="indexnow_key"),

    # Legal and Info Pages
    path("privacy-policy/", home_views.privacy_policy, name="privacy_policy"),
    path("terms-of-service/", home_views.terms_of_service, name="terms_of_service"),
    path("disclaimer/", home_views.disclaimer, name="disclaimer"),
    path("about-us/", home_views.about_us, name="about_us"),
    path("tools/age-eligibility-calculator/", home_views.age_calculator, name="age_calculator"),
    # Private read-only feed for the editor's assistant (404 unless NOTICE_FEED_TOKEN is set and sent)
    path("internal/notices-feed/", notices_feed, name="notices_feed"),
    path("internal/run-digests/", notification_views.run_digests, name="run_digests"),
    path("internal/run-detector/", run_detector_view, name="run_detector"),
    path("internal/ingest-notices/", csrf_exempt(ingest_notices_view), name="ingest_notices"),
    path("tools/photo-signature-resizer/", home_views.photo_resizer, name="photo_resizer"),
    path("tools/ssc-typing-test/", home_views.typing_test, name="typing_test"),
    path("tools/7th-pay-commission-salary-calculator/", home_views.salary_calculator, name="salary_calculator"),
    path("tools/exam-score-calculator/", home_views.score_calculator, name="score_calculator"),
    path("tools/cgpa-to-percentage/", home_views.cgpa_converter, name="cgpa_converter"),
    path("tools/exam-countdown/", home_views.exam_countdown, name="exam_countdown"),
    path("tools/job-eligibility-finder/", home_views.eligibility_finder, name="eligibility_finder"),
    path("tools/job-eligibility-finder/log/", home_views.eligibility_finder_log, name="eligibility_finder_log"),
    path("tools/hindi-typing-test/", home_views.hindi_typing_test, name="hindi_typing_test"),
    path("about-authors/", home_views.about_authors, name="about_authors"),
    path("contact/", home_views.contact, name="contact"),
    path("lang/", set_language, name="set_language"),
]


if settings.DEBUG:
    from django.conf.urls.static import static
    from django.contrib.staticfiles.urls import staticfiles_urlpatterns

    # Serve static and media files from development server
    urlpatterns += staticfiles_urlpatterns()
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

urlpatterns = urlpatterns + [
    # For anything not caught by a more specific rule above, hand over to
    # Wagtail's page serving mechanism. This should be the last pattern in
    # the list:
    path("", include(wagtail_urls)),
    # Alternatively, if you want Wagtail pages to be served from a subpath
    # of your site, rather than the site root:
    #    path("pages/", include(wagtail_urls)),
]
