from django.http import HttpResponsePermanentRedirect

CANONICAL_HOST = 'www.sarkarinaukriresult.online'
BARE_HOST = 'sarkarinaukriresult.online'


class CanonicalHostMiddleware:
    """Send visitors and crawlers on the bare domain to the www address with a
    301, so the site exists at one address only. Other hosts (Railway's own
    domain, health checks) are left alone."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        host = request.get_host().split(':')[0].lower()
        # ads.txt and robots.txt are answered on both addresses: crawlers such
        # as AdSense's check them at the bare domain and should not need a redirect
        if host == BARE_HOST and request.path not in ('/ads.txt', '/robots.txt'):
            return HttpResponsePermanentRedirect(f'https://{CANONICAL_HOST}{request.get_full_path()}')
        return self.get_response(request)


class OwnerNoAdsMiddleware:
    """Mark every browser a staff user logs in from with a long-lived cookie,
    so that device never loads AdSense, even after logging out. Clicking your
    own ads, even by accident, counts as invalid traffic and can get an
    AdSense account limited or closed.

    Note: if a page cache or CDN is ever added in front of Django, it must vary
    on this cookie (or skip caching HTML), or one visitor's ad state would be
    served to another."""

    MAX_AGE = 10 * 365 * 24 * 60 * 60

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        from .context_processors import NO_ADS_COOKIE
        response = self.get_response(request)
        user = getattr(request, 'user', None)
        if (user is not None and user.is_authenticated and user.is_staff
                and request.COOKIES.get(NO_ADS_COOKIE) != '1'):
            response.set_cookie(NO_ADS_COOKIE, '1', max_age=self.MAX_AGE, httponly=True,
                                secure=request.is_secure(), samesite='Lax')
        return response
