from unittest import mock

from django.test import TestCase, override_settings

from content import notice_detector as nd
from content.models import DetectedNotice, DetectorRun


class DetectorEndpointTests(TestCase):
    def test_endpoint_hidden_without_key(self):
        with mock.patch.dict('os.environ', {'DETECTOR_CRON_KEY': '', 'DIGEST_CRON_KEY': ''}):
            self.assertEqual(self.client.get('/internal/run-detector/').status_code, 404)

    def test_endpoint_rejects_wrong_key(self):
        with mock.patch.dict('os.environ', {'DETECTOR_CRON_KEY': '0123456789abcdef0123'}):
            self.assertEqual(self.client.get('/internal/run-detector/?key=nope').status_code, 404)

    def test_endpoint_starts_and_refuses_overlap(self):
        with mock.patch.dict('os.environ', {'DETECTOR_CRON_KEY': '0123456789abcdef0123'}), \
                mock.patch.object(nd.threading, 'Thread') as thread:
            ok = self.client.get('/internal/run-detector/', HTTP_X_CRON_KEY='0123456789abcdef0123')
            self.assertEqual(ok.status_code, 202)
            thread.return_value.start.assert_called_once()
            # the first run never finished (thread mocked), so a second call must be refused
            again = self.client.get('/internal/run-detector/', HTTP_X_CRON_KEY='0123456789abcdef0123')
            self.assertEqual(again.status_code, 409)


class AlertTests(TestCase):
    def test_alert_lists_only_this_runs_new_notices(self):
        old = DetectedNotice.objects.create(source='OLD', page='http://x.test/', title='old',
                                            url='http://x.test/old.pdf', status='new')
        run = DetectorRun.objects.create(slot=-1)
        DetectedNotice.objects.create(source='UPSC', page='http://x.test/', title='Fresh notice',
                                      url='http://x.test/new.pdf', status='new')
        DetectedNotice.objects.create(source='UPSC', page='http://x.test/', title='Baseline',
                                      url='http://x.test/base.pdf', status='baseline')
        # make the "old" notice predate the run
        DetectedNotice.objects.filter(pk=old.pk).update(found_at=run.started_at.replace(year=2020))
        sent = []
        with mock.patch.object(nd, 'send_telegram', sent.append):
            nd.send_new_notice_alert(run)
        self.assertEqual(len(sent), 1)
        self.assertIn('Fresh notice', sent[0])
        self.assertNotIn('Baseline', sent[0])
        self.assertNotIn('old.pdf', sent[0])

    def test_no_message_when_nothing_new(self):
        run = DetectorRun.objects.create(slot=-2)
        sent = []
        with mock.patch.object(nd, 'send_telegram', sent.append):
            nd.send_new_notice_alert(run)
        self.assertEqual(sent, [])

    def test_telegram_skipped_without_env(self):
        with mock.patch.dict('os.environ', {'TELEGRAM_ALERT_BOT_TOKEN': '', 'TELEGRAM_ALERT_CHAT_ID': ''}):
            self.assertFalse(nd.send_telegram('hello'))
