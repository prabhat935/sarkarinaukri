from django.core.management.base import BaseCommand

from content.notice_detector import run_detection


class Command(BaseCommand):
    help = 'Check official recruitment websites for new notices (lists them in the admin; publishes nothing)'

    def handle(self, *args, **options):
        run = run_detection()
        self.stdout.write(run.report)
        self.stdout.write(self.style.SUCCESS(f'{run.new_count} new notices'))
