# notifications/views.py

from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.http import JsonResponse
from .models import UserPreference


@login_required
def preferences(request):
    """User notification preferences page"""
    
    pref, created = UserPreference.objects.get_or_create(user=request.user)
    
    if request.method == 'POST':
        # Update preferences
        pref.email_alerts = request.POST.get('email_alerts') == 'on'
        pref.sms_alerts = request.POST.get('sms_alerts') == 'on'
        pref.push_notifications = request.POST.get('push_notifications') == 'on'
        pref.whatsapp_alerts = request.POST.get('whatsapp_alerts') == 'on'
        pref.alert_frequency = request.POST.get('alert_frequency', 'daily')
        pref.phone_number = request.POST.get('phone_number', '')
        
        # Update interests
        states = request.POST.getlist('states')
        categories = request.POST.getlist('categories')
        organizations = request.POST.getlist('organizations')
        
        pref.selected_states.set(states)
        pref.selected_categories.set(categories)
        pref.selected_organizations.set(organizations)
        
        pref.save()
        
        return render(request, 'notifications/preferences.html', {
            'pref': pref,
            'message': 'Preferences updated successfully!'
        })
    
    from content.models import State, ExamCategory, Organization
    
    context = {
        'pref': pref,
        'states': State.objects.all(),
        'categories': ExamCategory.objects.all(),
        'organizations': Organization.objects.all(),
        'frequencies': UserPreference.FREQUENCY_CHOICES,
    }
    
    return render(request, 'notifications/preferences.html', context)


@login_required
@require_POST
def save_job(request, job_id):
    """Save/unsave a job (AJAX)"""
    from content.models import JobPosting, SavedJob
    
    try:
        job = JobPosting.objects.get(id=job_id)
        saved_job, created = SavedJob.objects.get_or_create(
            user=request.user,
            job=job
        )
        
        if not created:
            saved_job.delete()
            return JsonResponse({'status': 'unsaved'})
        
        return JsonResponse({'status': 'saved'})
    
    except JobPosting.DoesNotExist:
        return JsonResponse({'status': 'error', 'message': 'Job not found'}, status=404)



# ---- Daily job email for visitors (no account; double opt-in) ----
from django.conf import settings
from django.core.cache import cache
from django.core.mail import send_mail
from django.core.validators import validate_email
from django.core.exceptions import ValidationError
from django.urls import reverse
from django.utils import timezone
from .models import EmailSubscriber


def _message(request, title, text, status=200):
    return render(request, 'notifications/message.html', {'title': title, 'text': text}, status=status)


def _abs(request, name, token):
    return 'https://www.sarkarinaukriresult.online' + reverse(name, args=[token])


@require_POST
def email_subscribe(request):
    if request.POST.get('website'):  # honeypot field, real visitors leave it empty
        return _message(request, 'Check your inbox', 'If the address is valid, a confirmation email is on its way.')
    email = (request.POST.get('email') or '').strip().lower()[:254]
    try:
        validate_email(email)
    except ValidationError:
        return _message(request, 'That email address does not look right', 'Please go back and try again.', 400)

    ip = (request.META.get('HTTP_X_FORWARDED_FOR', '').split(',')[0].strip() or request.META.get('REMOTE_ADDR', ''))
    key = 'emailsub:' + ip
    if cache.get(key, 0) >= 5:
        return _message(request, 'Too many requests', 'Please try again in an hour.', 429)
    cache.set(key, cache.get(key, 0) + 1, 3600)

    from content.models import State, QualificationLevel
    state = State.objects.filter(pk=request.POST.get('state') or 0).first()
    qual = QualificationLevel.objects.filter(pk=request.POST.get('qualification') or 0).first()
    sub, created = EmailSubscriber.objects.get_or_create(email=email, defaults={'state': state, 'qualification': qual})
    if not created and not sub.confirmed:
        sub.state, sub.qualification = state, qual
        sub.save()
    # Already confirmed addresses get no email (so nobody can be spammed through this form)
    if not sub.confirmed:
        link = _abs(request, 'email_confirm', sub.token)
        try:
            send_mail(
                'Confirm your Sarkari Naukri job alerts',
                'Please confirm that you want a daily email of new government jobs from Sarkari Naukri '
                '(www.sarkarinaukriresult.online).\n\nConfirm: %s\n\nIf you did not ask for this, ignore this email; '
                'nothing will be sent to you.' % link,
                settings.DEFAULT_FROM_EMAIL, [email])
        except Exception:
            import logging
            logging.getLogger('notifications').exception('confirmation email failed')
            return _message(request, 'Could not send the email', 'Please try again later.', 503)
    return _message(request, 'Check your inbox', 'We sent a confirmation link to %s. Click it to start the daily job email.' % email)


def email_confirm(request, token):
    sub = EmailSubscriber.objects.filter(token=token).first()
    if not sub:
        return _message(request, 'Link not valid', 'This confirmation link is not valid or was removed.', 404)
    if not sub.confirmed:
        sub.confirmed, sub.confirmed_at = True, timezone.now()
        sub.save()
    return _message(request, 'You are subscribed', 'You will get an email on days when new jobs match your choices. Every email has an unsubscribe link.')


def email_unsubscribe(request, token):
    sub = EmailSubscriber.objects.filter(token=token).first()
    if sub:
        sub.delete()
    return _message(request, 'Unsubscribed', 'Your email address has been removed. You will get no more emails from us.')



# ---- Browser push (no account, no personal data) ----
import json
from django.http import HttpResponse
from .models import PushSubscription

SW_JS = """self.addEventListener('push', function (e) {
  var d = {};
  try { d = e.data.json(); } catch (x) {}
  e.waitUntil(self.registration.showNotification(d.title || 'New government jobs', {
    body: d.body || '', icon: '/static/img/apple-touch-icon.png', badge: '/static/img/favicon.png',
    data: { url: d.url || '/' }, tag: 'new-jobs', renotify: true
  }));
});
self.addEventListener('notificationclick', function (e) {
  e.notification.close();
  var url = (e.notification.data && e.notification.data.url) || '/';
  e.waitUntil(clients.openWindow(url));
});
"""


def service_worker(request):
    r = HttpResponse(SW_JS, content_type='application/javascript')
    r['Service-Worker-Allowed'] = '/'
    r['Cache-Control'] = 'no-cache'
    return r


def _json_body(request):
    try:
        return json.loads(request.body.decode('utf-8') or '{}')
    except ValueError:
        return {}


@require_POST
def push_subscribe(request):
    ip = (request.META.get('HTTP_X_FORWARDED_FOR', '').split(',')[0].strip() or request.META.get('REMOTE_ADDR', ''))
    key = 'pushsub:' + ip
    if cache.get(key, 0) >= 20:
        return JsonResponse({'ok': False}, status=429)
    cache.set(key, cache.get(key, 0) + 1, 3600)
    d = _json_body(request)
    keys = d.get('keys') or {}
    endpoint, p256dh, auth = d.get('endpoint', ''), keys.get('p256dh', ''), keys.get('auth', '')
    if not (isinstance(endpoint, str) and endpoint.startswith('https://') and len(endpoint) <= 1000
            and isinstance(p256dh, str) and isinstance(auth, str)
            and 0 < len(p256dh) <= 200 and 0 < len(auth) <= 100):
        return JsonResponse({'ok': False}, status=400)
    PushSubscription.objects.update_or_create(endpoint=endpoint, defaults={'p256dh': p256dh, 'auth': auth})
    return JsonResponse({'ok': True})


@require_POST
def push_unsubscribe(request):
    endpoint = _json_body(request).get('endpoint', '')
    if isinstance(endpoint, str):
        PushSubscription.objects.filter(endpoint=endpoint).delete()
    return JsonResponse({'ok': True})



# ---- Daily trigger for the two digests, called by an outside scheduler (e.g. cron-job.org) ----
import hmac
import os
import tempfile
import threading
import time
from django.http import Http404
from django.views.decorators.csrf import csrf_exempt

_LOCK_PATH = os.path.join(tempfile.gettempdir(), 'sn_digest.lock')


def _run_digests():
    import logging
    from django.core.management import call_command
    from django import db
    log = logging.getLogger('digests')
    try:
        for name in ('send_job_digest', 'send_push_digest'):
            try:
                call_command(name)
            except Exception:
                log.exception('%s failed', name)
    finally:
        db.close_old_connections()
        try:
            os.remove(_LOCK_PATH)
        except OSError:
            pass


@csrf_exempt
def run_digests(request):
    """GET/POST /internal/run-digests/ with the secret in header X-Cron-Key (or ?key=).
    404 unless DIGEST_CRON_KEY is set, so the URL does not exist by default."""
    secret = os.environ.get('DIGEST_CRON_KEY', '')
    given = request.headers.get('X-Cron-Key') or request.GET.get('key', '')
    if len(secret) < 16 or not hmac.compare_digest(given.encode(), secret.encode()):
        raise Http404()
    # One run at a time across both gunicorn workers; a lock older than 30 minutes is stale
    try:
        if os.path.exists(_LOCK_PATH) and time.time() - os.path.getmtime(_LOCK_PATH) > 1800:
            os.remove(_LOCK_PATH)
        os.close(os.open(_LOCK_PATH, os.O_CREAT | os.O_EXCL | os.O_WRONLY))
    except FileExistsError:
        return JsonResponse({'started': False, 'reason': 'already running'}, status=409)
    threading.Thread(target=_run_digests, daemon=True).start()
    return JsonResponse({'started': True}, status=202)



def alerts_page(request):
    return render(request, 'notifications/alerts.html')
