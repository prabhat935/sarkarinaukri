"""Daily email of new jobs to confirmed subscribers.

    python manage.py send_job_digest [--dry-run]

Run once a day (Railway cron). Sends only jobs created since the subscriber's last email,
only jobs that are open and have a real write-up, at most 10 per email."""
from datetime import timedelta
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
        if 'console' in settings.EMAIL_BACKEND and not opts['dry_run']:
            # Without SMTP settings mail only prints to the log; sending would mark every subscriber as
            # emailed while nothing was delivered
            self.stdout.write('Email is not configured (EMAIL_HOST_USER not set); nothing sent')
            return
        sent = skipped = failed = 0
        now = timezone.now()
        deadline = timezone.localdate() + timedelta(days=2)  # each job is mentioned once, two days before its last date
        for sub in EmailSubscriber.objects.filter(confirmed=True).select_related('state', 'qualification'):
            since = sub.last_sent_at or sub.confirmed_at or sub.created_at
            def match(qs):
                if sub.state_id:
                    qs = qs.filter(Q(state=sub.state) | Q(state__isnull=True))
                if sub.qualification_id:
                    qs = qs.filter(Q(qualification_level=sub.qualification) | Q(qualification_level__isnull=True))
                return qs

            base = JobPosting.objects.filter(status='Active').select_related('organization', 'state')
            jobs = [j for j in match(base.filter(created_at__gt=since)).order_by('-created_at')[:40] if j.is_indexable][:10]
            ids = {j.pk for j in jobs}
            closing = [j for j in match(base.filter(application_end_date=deadline))[:20]
                       if j.is_indexable and j.pk not in ids][:5]
            if not jobs and not closing:
                skipped += 1
                continue

            def line(j):
                end = ' (last date %s)' % j.application_end_date.strftime('%d %b %Y') if j.application_end_date else ''
                return '- %s%s\n  %s/content/job/%d/' % (j.title, end, SITE, j.pk)

            parts = []
            if jobs:
                parts.append('New government jobs on Sarkari Naukri:\n\n' + '\n\n'.join(line(j) for j in jobs))
            if closing:
                parts.append('Last date in 2 days:\n\n' + '\n\n'.join(line(j) for j in closing))
            body = ('\n\n'.join(parts) +
                    '\n\nAlways check the official notification before applying.\n\n'
                    'Unsubscribe: %s/notifications/email/unsubscribe/%s/\n' % (SITE, sub.token))
            subject = ('%d new government job%s today' % (len(jobs), '' if len(jobs) == 1 else 's')) if jobs \
                else 'Last date in 2 days: %d job%s' % (len(closing), '' if len(closing) == 1 else 's')
            if opts['dry_run']:
                self.stdout.write('would send %d new + %d closing to %s' % (len(jobs), len(closing), sub.email))
                continue
            try:
                send_mail(subject, body, settings.DEFAULT_FROM_EMAIL, [sub.email])
                sub.last_sent_at = now
                sub.save(update_fields=['last_sent_at'])
                sent += 1
            except Exception as e:
                failed += 1
                self.stderr.write('failed %s: %s' % (sub.email, e))
        self.stdout.write('sent %d, no new jobs %d, failed %d' % (sent, skipped, failed))
