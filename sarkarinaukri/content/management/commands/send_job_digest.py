"""Daily email of new jobs to confirmed subscribers.

    python manage.py send_job_digest [--dry-run]

Run once a day (Railway cron). Sends only jobs created since the subscriber's last email,
only jobs that are open and have a real write-up, at most 10 per email."""
from django.conf import settings
from django.core.mail import send_mail
from django.core.management.base import BaseCommand
from django.db.models import Q
from django.utils import timezone

from content.models import JobPosting
from notifications.models import EmailSubscriber

SITE = 'https://www.sarkarinaukriresult.online'


class Command(BaseCommand):
    help = 'Email new jobs to confirmed subscribers'

    def add_arguments(self, parser):
        parser.add_argument('--dry-run', action='store_true')

    def handle(self, *args, **opts):
        sent = skipped = failed = 0
        now = timezone.now()
        for sub in EmailSubscriber.objects.filter(confirmed=True).select_related('state', 'qualification'):
            since = sub.last_sent_at or sub.confirmed_at or sub.created_at
            qs = JobPosting.objects.filter(created_at__gt=since, status='Active').select_related('organization', 'state')
            if sub.state_id:
                qs = qs.filter(Q(state=sub.state) | Q(state__isnull=True))
            if sub.qualification_id:
                qs = qs.filter(Q(qualification_level=sub.qualification) | Q(qualification_level__isnull=True))
            jobs = [j for j in qs.order_by('-created_at')[:40] if j.is_indexable][:10]
            if not jobs:
                skipped += 1
                continue
            lines = []
            for j in jobs:
                end = ' (last date %s)' % j.application_end_date.strftime('%d %b %Y') if j.application_end_date else ''
                lines.append('- %s%s\n  %s/content/job/%d/' % (j.title, end, SITE, j.pk))
            body = ('New government jobs on Sarkari Naukri:\n\n' + '\n\n'.join(lines) +
                    '\n\nAlways check the official notification before applying.\n\n'
                    'Unsubscribe: %s/notifications/email/unsubscribe/%s/\n' % (SITE, sub.token))
            if opts['dry_run']:
                self.stdout.write('would send %d jobs to %s' % (len(jobs), sub.email))
                continue
            try:
                send_mail('%d new government job%s today' % (len(jobs), '' if len(jobs) == 1 else 's'),
                          body, settings.DEFAULT_FROM_EMAIL, [sub.email])
                sub.last_sent_at = now
                sub.save(update_fields=['last_sent_at'])
                sent += 1
            except Exception as e:
                failed += 1
                self.stderr.write('failed %s: %s' % (sub.email, e))
        self.stdout.write('sent %d, no new jobs %d, failed %d' % (sent, skipped, failed))
