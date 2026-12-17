from django.core.management.base import BaseCommand

from content.notice_detector import job_watch_words, match_notices, run_detection, watched_jobs


class Command(BaseCommand):
    help = 'Check official recruitment websites for new notices (lists them in the admin; publishes nothing)'

    def add_arguments(self, parser):
        parser.add_argument('--match-only', action='store_true',
                            help='Do not read any website; only tie unmatched new notices to jobs')
        parser.add_argument('--show-words', action='store_true',
                            help='List the match words of every watched job and stop')

    def handle(self, *args, **options):
        if options['show_words']:
            for job in watched_jobs().order_by('organization__slug'):
                words = ', '.join(w.strip() for w in job_watch_words(job))
                self.stdout.write(f'{job.pk:5} {job.organization.slug if job.organization else "-":24} '
                                  f'{job.title[:55]:55} | {words or "(none)"}')
            return
        if options['match_only']:
            self.stdout.write(self.style.SUCCESS(f'{match_notices()} notices matched to jobs'))
            return
        run = run_detection()
        self.stdout.write(run.report)
        self.stdout.write(self.style.SUCCESS(f'{run.new_count} new notices'))
