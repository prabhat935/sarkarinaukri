from .base import *
import os
import dj_database_url

DEBUG = False

# SECRET_KEY must be set via the DJANGO_SECRET_KEY environment variable in Railway.
# Django will refuse to start if this is empty or None.
SECRET_KEY = os.environ.get('DJANGO_SECRET_KEY')
if not SECRET_KEY:
    raise ValueError(
        "The DJANGO_SECRET_KEY environment variable is not set. "
        "Add it to your Railway service variables."
    )

# Accept the hardcoded Railway domain plus any host supplied via ALLOWED_HOSTS env var
# (comma-separated). Also accept Railway's internal *.railway.app wildcard.
_extra_hosts = [
    h.strip()
    for h in os.environ.get('ALLOWED_HOSTS', '').split(',')
    if h.strip()
]
ALLOWED_HOSTS = [
    'gleaming-generosity-production-b80f.up.railway.app',
    '.railway.app',
    'sarkarinaukriresult.online',
    'www.sarkarinaukriresult.online',
] + _extra_hosts

# Railway terminates TLS and forwards plain HTTP; trust its header so
# request.scheme (sitemap, JSON-LD) reports https
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')

# WhiteNoise must come directly after SecurityMiddleware (index 1)
MIDDLEWARE.insert(1, 'whitenoise.middleware.WhiteNoiseMiddleware')

# One address for the whole site: sarkarinaukriresult.online -> www (301)
MIDDLEWARE.insert(0, 'sarkarinaukri.middleware.CanonicalHostMiddleware')
# Background check of official recruitment sites, at most every 6 hours
MIDDLEWARE.append('content.notice_detector.NoticeDetectorMiddleware')

# CompressedStaticFilesStorage serves gzip-compressed files without a
# manifest. Safe with Wagtail (whose admin CSS has url() references that
# can confuse manifest post-processing). Cache-busting is handled via
# STATIC_VERSION query string in base.html instead.
STORAGES["staticfiles"]["BACKEND"] = "whitenoise.storage.CompressedStaticFilesStorage"

# Bump this string on every deploy to force browsers to re-fetch CSS/JS.
STATIC_VERSION = "4.1"

# Database: use Railway's Postgres via DATABASE_URL
_database_url = os.environ.get("DATABASE_URL")
if not _database_url:
    raise ValueError(
        "The DATABASE_URL environment variable is not set. "
        "Add a Postgres database to your Railway project and link it to this service."
    )
DATABASES = {
    "default": dj_database_url.config(default=_database_url, conn_max_age=600)
}

# Trust Railway's HTTPS origins for CSRF
CSRF_TRUSTED_ORIGINS = [
    'https://gleaming-generosity-production-b80f.up.railway.app',
    'https://*.railway.app',
    'https://sarkarinaukriresult.online',
    'https://www.sarkarinaukriresult.online',
] + [
    f'https://{h}' for h in _extra_hosts if not h.startswith('http')
]

# Wagtail admin URL
WAGTAILADMIN_BASE_URL = "https://www.sarkarinaukriresult.online"

# Google AdSense Configuration
GOOGLE_ADSENSE_ENABLED = True
GOOGLE_ADSENSE_CLIENT_ID = "ca-pub-2969963906699889"

# Google Analytics
GOOGLE_ANALYTICS_ID = ""

# Site metadata
SITE_NAME = "Sarkari Naukri"
SITE_DESCRIPTION = "Government job notifications, results, admit cards and exam guides, written from official notices"
SITE_KEYWORDS = "sarkari naukri, government jobs, exam results, admit cards"

# Skip heavy sample data population during deployment
os.environ.setdefault('SKIP_SAMPLE_DATA', 'true')

# Logging: surface all errors to stderr so they appear in Railway's log stream.
# Without this, DEBUG=False silently swallows tracebacks and only returns 500.
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'verbose': {
            'format': '[{levelname}] {asctime} {module} {process:d} {thread:d} {message}',
            'style': '{',
        },
    },
    'handlers': {
        'stderr': {
            'class': 'logging.StreamHandler',
            'formatter': 'verbose',
        },
    },
    'root': {
        'handlers': ['stderr'],
        'level': 'WARNING',
    },
    'loggers': {
        'django': {
            'handlers': ['stderr'],
            'level': 'INFO',
            'propagate': False,
        },
        'django.request': {
            'handlers': ['stderr'],
            'level': 'ERROR',
            'propagate': False,
        },
        'django.security': {
            'handlers': ['stderr'],
            'level': 'ERROR',
            'propagate': False,
        },
    },
}

try:
    from .local import *
except ImportError:
    pass
