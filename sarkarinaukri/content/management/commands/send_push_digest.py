"""Browser push of new jobs. Run once or twice a day (Railway cron):

    python manage.py send_push_digest [--dry-run]

One notification per browser, covering jobs created since that browser's last one."""
import json
from django.conf import settings
from django.core.management.base import BaseCommand
from django.utils import timezone

from content.models import JobPosting
from notifications.models import PushSubscription

SITE = 'https://www.sarkarinaukriresult.online'


class Command(BaseCommand):
    help = 'Send new-job push notifications'

    def add_arguments(self, parser):
        parser.add_argument('--dry-run', action='store_true')

    def handle(self, *args, **opts):
        if not (settings.VAPID_PUBLIC_KEY and settings.VAPID_PRIVATE_KEY):
            self.stdout.write('VAPID keys not set; nothing to do')
            return
        from pywebpush import webpush, WebPushException
        now = timezone.now()
        sent = skipped = removed = failed = 0
        for sub in PushSubscription.objects.all():
            since = sub.last_sent_at or sub.created_at
            qs = JobPosting.objects.filter(created_at__gt=since, status='Active').order_by('-created_at')[:40]
            jobs = [j for j in qs if j.is_indexable]
            if not jobs:
                skipped += 1
                continue
            if len(jobs) == 1:
                payload = {'title': 'New govt job', 'body': jobs[0].title[:120], 'url': '%s/content/job/%d/' % (SITE, jobs[0].pk)}
            else:
                payload = {'title': '%d new government jobs' % len(jobs), 'body': jobs[0].title[:100] + ' and more',
                           'url': SITE + '/content/jobs/'}
            if opts['dry_run']:
                self.stdout.write('would push %d jobs to %s' % (len(jobs), sub.endpoint[:40]))
                continue
            try:
                webpush({'endpoint': sub.endpoint, 'keys': {'p256dh': sub.p256dh, 'auth': sub.auth}},
                        data=json.dumps(payload), vapid_private_key=settings.VAPID_PRIVATE_KEY,
                        vapid_claims={'sub': settings.VAPID_CONTACT}, ttl=86400)
                sub.last_sent_at = now
                sub.save(update_fields=['last_sent_at'])
                sent += 1
            except WebPushException as e:
                code = getattr(e.response, 'status_code', None)
                if code in (404, 410):
                    sub.delete()
                    removed += 1
                else:
                    failed += 1
                    self.stderr.write('push failed (%s): %s' % (code, str(e)[:120]))
            except Exception as e:
                failed += 1
                self.stderr.write('push error: %s' % str(e)[:120])
        self.stdout.write('sent %d, no new jobs %d, removed %d, failed %d' % (sent, skipped, removed, failed))
