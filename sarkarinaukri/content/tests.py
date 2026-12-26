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


class CompetitorGapTests(TestCase):
    def test_rss_title_parser(self):
        xml = ('<rss><channel><item><title>UIIC AO Result 2026 Out &amp; PDF</title>'
               '<link>https://x.test/a</link></item></channel></rss>')
        self.assertEqual(nd._items_rss_title(xml, {}), [('https://x.test/a', 'UIIC AO Result 2026 Out & PDF')])

    def test_kind_detection(self):
        self.assertEqual(nd._kind_of('RRB JE Result 04/2026 Out'), 'result')
        self.assertEqual(nd._kind_of('RRB NTPC City Intimation Slip 2026'), 'admit')
        self.assertEqual(nd._kind_of('UPESSC TGT Answer Key 2026'), 'key')
        self.assertEqual(nd._kind_of('OSSC CTSRE Recruitment 2027 Notification Out'), 'job')

    def test_gap_vs_covered(self):
        sets = {'job': [nd._tokens('OSSC CTSRE Junior Engineer Recruitment 2027 Odisha Staff Selection Commission')],
                'result': [], 'admit': [], 'key': []}
        self.assertTrue(nd.is_covered('OSSC CTSRE Recruitment 2027 Notification Out - Apply Online for 294 Junior Engineer', sets))
        self.assertFalse(nd.is_covered('JIPMER Recruitment 2026 - Apply Online for Project Nurse Posts', sets))
        # a result is not covered just because the job exists
        self.assertFalse(nd.is_covered('OSSC CTSRE Junior Engineer Result 2027 Out', sets))

    def test_gap_run_marks_covered_ignored_and_keeps_gaps(self):
        run = DetectorRun.objects.create(slot=-3)
        DetectedNotice.objects.create(source='Competitor FreeJobAlert', page='http://f.test/feed/',
                                      title='JIPMER Recruitment 2026 Apply Online for Project Nurse',
                                      url='http://f.test/1', status='new')
        DetectedNotice.objects.create(source='Competitor FreeJobAlert', page='http://f.test/feed/',
                                      title='CM Kamal Yojana Online Form 2026', url='http://f.test/2', status='new')
        with mock.patch.object(nd, '_site_token_sets', return_value={'job': [], 'result': [], 'admit': [], 'key': []}):
            self.assertEqual(nd.find_competitor_gaps(run), 1)
        self.assertEqual(DetectedNotice.objects.get(url='http://f.test/1').status, 'new')
        self.assertEqual(DetectedNotice.objects.get(url='http://f.test/2').status, 'ignored')

    def test_alert_has_separate_competitor_section(self):
        run = DetectorRun.objects.create(slot=-4)
        DetectedNotice.objects.create(source='UPSC', page='http://u.test/', title='Official thing',
                                      url='http://u.test/1', status='new')
        DetectedNotice.objects.create(source='Competitor FreeJobAlert', page='http://f.test/feed/',
                                      title='Gap thing', url='http://f.test/9', status='new')
        sent = []
        with mock.patch.object(nd, 'send_telegram', sent.append):
            nd.send_new_notice_alert(run)
        self.assertEqual(len(sent), 2)
        self.assertIn('Official thing', sent[0])
        self.assertNotIn('Gap thing', sent[0])
        self.assertIn('Gap thing', sent[1])


class TestMessageTests(TestCase):
    KEY = '0123456789abcdef0123'

    def test_test_option_sends_and_starts_no_run(self):
        with mock.patch.dict('os.environ', {'DETECTOR_CRON_KEY': self.KEY}), \
                mock.patch.object(nd, 'send_telegram', return_value=True) as send:
            r = self.client.get(f'/internal/run-detector/?test=1&key={self.KEY}')
        self.assertEqual((r.status_code, r.json()), (200, {'sent': True}))
        send.assert_called_once()
        self.assertEqual(DetectorRun.objects.count(), 0)

    def test_test_option_reports_missing_variables(self):
        env = {'DETECTOR_CRON_KEY': self.KEY, 'TELEGRAM_ALERT_BOT_TOKEN': '', 'TELEGRAM_ALERT_CHAT_ID': ''}
        with mock.patch.dict('os.environ', env):
            r = self.client.get(f'/internal/run-detector/?test=1&key={self.KEY}')
        self.assertEqual(r.status_code, 503)

    def test_test_option_needs_the_key(self):
        with mock.patch.dict('os.environ', {'DETECTOR_CRON_KEY': self.KEY}):
            self.assertEqual(self.client.get('/internal/run-detector/?test=1').status_code, 404)


class ParallelFetchTests(TestCase):
    def test_fetch_all_keeps_order_and_isolates_errors(self):
        sources = [{'name': str(i), 'url': f'http://x.test/{i}', 'kind': 'links'} for i in range(20)]

        def fake(source):
            if source['name'] == '7':
                raise OSError('down')
            return [(source['url'], source['name'])]

        with mock.patch.object(nd, 'check_source', fake):
            out = nd.fetch_all(sources)
        self.assertEqual(len(out), 20)
        for i, (items, err) in enumerate(out):
            if i == 7:
                self.assertIsInstance(err, OSError)
                self.assertEqual(items, [])
            else:
                self.assertIsNone(err)
                self.assertEqual(items, [(f'http://x.test/{i}', str(i))])

    def test_run_detection_stores_new_and_reports_unreadable(self):
        sources = [{'name': 'Good', 'url': 'http://g.test/', 'kind': 'links'},
                   {'name': 'Bad', 'url': 'http://b.test/', 'kind': 'links'}]

        def fake(source):
            if source['name'] == 'Bad':
                raise OSError('timed out')
            return [('http://g.test/a.pdf', 'A notice title')]

        with mock.patch.object(nd, 'SOURCES', sources), mock.patch.object(nd, 'check_source', fake), \
                mock.patch.object(nd, 'send_telegram'):
            first = nd.run_detection()
            DetectedNotice.objects.all().delete()  # forget it, but the first run's report stays
            DetectedNotice.objects.create(source='Good', page='http://g.test/', title='old',
                                          url='http://g.test/old.pdf', status='baseline')
            second = nd.run_detection()
        self.assertIn('Bad (http://b.test/): could not read', first.report)
        self.assertEqual(second.new_count, 1)
        self.assertEqual(DetectedNotice.objects.get(url='http://g.test/a.pdf').status, 'new')


class PcIngestTests(TestCase):
    KEY = '0123456789abcdef0123'

    def post(self, results, key=KEY, **extra):
        import json
        return self.client.post('/internal/ingest-notices/', data=json.dumps({'results': results}),
                                content_type='application/json', HTTP_X_CRON_KEY=key, **extra)

    def test_needs_post_and_key(self):
        with mock.patch.dict('os.environ', {'DETECTOR_CRON_KEY': self.KEY}):
            self.assertEqual(self.client.get('/internal/ingest-notices/', HTTP_X_CRON_KEY=self.KEY).status_code, 404)
            self.assertEqual(self.post([], key='wrong' * 5).status_code, 404)

    def test_bad_body(self):
        with mock.patch.dict('os.environ', {'DETECTOR_CRON_KEY': self.KEY}):
            r = self.client.post('/internal/ingest-notices/', data='nonsense', content_type='application/json',
                                 HTTP_X_CRON_KEY=self.KEY)
        self.assertEqual(r.status_code, 400)

    def test_baseline_then_new_and_alert(self):
        page = sorted(nd.PC_ONLY_URLS)[0]
        name = next(s['name'] for s in nd.SOURCES if s['url'] == page)
        sent = []
        with mock.patch.dict('os.environ', {'DETECTOR_CRON_KEY': self.KEY}), \
                mock.patch.object(nd, 'send_telegram', sent.append):
            first = self.post([{'url': page, 'items': [['http://s.test/a.pdf', 'Old notice A']], 'error': None},
                               {'url': 'http://not-a-known-page.test/', 'items': [['http://x.test/z', 'Z']], 'error': None}])
            self.assertEqual(first.json(), {'ok': True, 'pages': 1, 'new': 0})
            self.assertEqual(DetectedNotice.objects.get(url='http://s.test/a.pdf').status, 'baseline')
            self.assertFalse(DetectedNotice.objects.filter(url='http://x.test/z').exists())  # unknown page ignored
            self.assertEqual(sent, [])
            second = self.post([{'url': page, 'items': [['http://s.test/a.pdf', 'Old notice A'],
                                                        ['http://s.test/b.pdf', 'Fresh notice B']], 'error': None}])
            self.assertEqual(second.json()['new'], 1)
        n = DetectedNotice.objects.get(url='http://s.test/b.pdf')
        self.assertEqual((n.status, n.source), ('new', name))
        self.assertEqual(len(sent), 1)
        self.assertIn('Fresh notice B', sent[0])
        self.assertTrue(DetectorRun.objects.filter(slot__lt=-nd.PC_SLOT_OFFSET // 2, report__startswith='PC runner').exists())

    def test_error_page_is_reported(self):
        page = sorted(nd.PC_ONLY_URLS)[0]
        with mock.patch.dict('os.environ', {'DETECTOR_CRON_KEY': self.KEY}), mock.patch.object(nd, 'send_telegram'):
            self.post([{'url': page, 'items': [], 'error': 'URLError: timed out'}])
        self.assertIn('could not read (URLError: timed out)', DetectorRun.objects.latest('started_at').report)

    def test_server_run_skips_pc_pages_and_warns_when_pc_is_silent(self):
        from django.utils import timezone
        import datetime
        page = sorted(nd.PC_ONLY_URLS)[0]
        old = DetectorRun.objects.create(slot=-(nd.PC_SLOT_OFFSET + 5), report='PC runner')
        DetectorRun.objects.filter(pk=old.pk).update(finished_at=timezone.now() - datetime.timedelta(hours=30))
        sources = [{'name': 'Server', 'url': 'http://srv.test/', 'kind': 'links'},
                   {'name': 'PCOnly', 'url': page, 'kind': 'links'}]
        called = []

        def fake(source):
            called.append(source['url'])
            return []

        with mock.patch.object(nd, 'SOURCES', sources), mock.patch.object(nd, 'check_source', fake), \
                mock.patch.object(nd, 'send_telegram'):
            run = nd.run_detection()
        self.assertEqual(called, ['http://srv.test/'])
        self.assertIn('PC runner has not reported for 30 hours', run.report)


class ChangingLinksTests(TestCase):
    def test_by_title_source_ignores_same_title_with_new_link(self):
        src = {'name': 'Tok', 'url': 'http://tok.test/', 'kind': 'links', 'by_title': True}
        run = DetectorRun.objects.create(slot=-9)
        nd.store_source(src, [('http://tok.test/f?x=1', 'Notice A'), ('http://tok.test/f?x=2', 'Notice B')], set(), run)
        # next read: same notices, new tokens, plus one genuinely new notice
        line, new = nd.store_source(
            src, [('http://tok.test/f?x=3', 'Notice A'), ('http://tok.test/f?x=4', 'Notice B'),
                  ('http://tok.test/f?x=5', 'Notice C')], {'http://tok.test/'}, run)
        self.assertEqual(new, 1)
        self.assertEqual(list(DetectedNotice.objects.filter(status='new').values_list('title', flat=True)), ['Notice C'])

    def test_old_duplicates_are_healed(self):
        src = {'name': 'Tok', 'url': 'http://tok.test/', 'kind': 'links', 'by_title': True}
        run = DetectorRun.objects.create(slot=-10)
        for i, st in enumerate(['baseline', 'new', 'new']):
            DetectedNotice.objects.create(source='Tok', page=src['url'], title='Same title',
                                          url=f'http://tok.test/f?x={i}', status=st)
        nd.store_source(src, [], {'http://tok.test/'}, run)
        self.assertEqual(DetectedNotice.objects.filter(status='new').count(), 0)
        self.assertEqual(DetectedNotice.objects.filter(status='ignored').count(), 2)
