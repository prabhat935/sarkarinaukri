"""
Private, read-only feed of the notice detector's findings, so the editor's
assistant can read new official notices without logging into the admin.

Enabled only when the NOTICE_FEED_TOKEN environment variable is set. Requests
must send `Authorization: Bearer <token>`; anything else gets a plain 404, so
the address does not reveal that it exists. The feed only lists public links
found on official websites and the last check's report; it changes nothing.
"""
import hmac
import os

from django.http import Http404, JsonResponse
from django.views.decorators.http import require_GET

from .models import DetectedNotice, DetectorRun


def _authorised(request):
    token = os.environ.get('NOTICE_FEED_TOKEN', '')
    if len(token) < 24:  # unset or too short to be safe: feed disabled
        return False
    header = request.headers.get('Authorization', '')
    sent = header[7:] if header.startswith('Bearer ') else ''
    return hmac.compare_digest(sent.encode(), token.encode())


@require_GET
def notices_feed(request):
    if not _authorised(request):
        raise Http404()
    try:
        limit = max(1, min(200, int(request.GET.get('limit', 60))))
    except ValueError:
        limit = 60
    status = request.GET.get('status', 'new')
    qs = DetectedNotice.objects.select_related('job')
    if status != 'all':
        qs = qs.filter(status=status)
    if request.GET.get('matched') == '1':
        qs = qs.filter(job__isnull=False)
    notices = [
        {'id': n.id, 'source': n.source, 'title': n.title, 'url': n.url, 'page': n.page,
         'found_at': n.found_at.isoformat(), 'status': n.status,
         # the job on the site the notice seems to be about (None if no match)
         'job': {'id': n.job.pk, 'slug': n.job.slug, 'title': n.job.title, 'is_open': n.job.is_open,
                 'matched_on': n.matched_on} if n.job else None}
        for n in qs.order_by('-found_at')[:limit]
    ]
    last = DetectorRun.objects.order_by('-started_at').first()
    response = JsonResponse({
        'notices': notices,
        'count': len(notices),
        'last_check': {
            'started_at': last.started_at.isoformat(),
            'finished_at': last.finished_at.isoformat() if last.finished_at else None,
            'new_count': last.new_count,
            'report': last.report,
        } if last else None,
    })
    response['X-Robots-Tag'] = 'noindex, nofollow'
    response['Cache-Control'] = 'no-store'
    return response
