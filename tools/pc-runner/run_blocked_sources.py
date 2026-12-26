"""
PC runner for the notice detector.

Some official recruitment sites cannot be read from the web server (it is in the US and they time out or
refuse it) but load fine from India. This script reads those pages from this PC, with the same code the
server uses, and posts the headlines to the site, which does the rest: it stores new ones, ties them to
jobs, and sends the Telegram alert. Nothing is published; it only feeds the private notice list.

    python run_blocked_sources.py            read the pages and post them
    python run_blocked_sources.py --dry-run  read the pages and only print what was found

Needs only Python 3 (no packages). The secret key is read from the SARKARI_CRON_KEY environment
variable or from the file  ~/.sarkari-cron-key  (the same value as DIGEST_CRON_KEY on Railway).
SARKARI_SITE overrides the site address. A log is kept in ~/sarkari-pc-runner.log.
"""
import importlib.util
import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
DETECTOR = HERE.parent.parent / 'sarkarinaukri' / 'content' / 'notice_detector.py'
LOG = Path.home() / 'sarkari-pc-runner.log'
KEY_FILE = Path.home() / '.sarkari-cron-key'
SITE = os.environ.get('SARKARI_SITE', 'https://www.sarkarinaukriresult.online').rstrip('/')


def log(message):
    line = f"{time.strftime('%Y-%m-%d %H:%M:%S')} {message}"
    print(line)
    try:
        old = LOG.read_text(encoding='utf-8') if LOG.exists() else ''
        LOG.write_text((old + line + '\n')[-200_000:], encoding='utf-8')
    except OSError:
        pass


def load_detector():
    spec = importlib.util.spec_from_file_location('notice_detector', DETECTOR)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)  # standard library only; Django is not needed to read pages
    return module


def get_key():
    key = os.environ.get('SARKARI_CRON_KEY', '').strip()
    if not key and KEY_FILE.exists():
        key = KEY_FILE.read_text(encoding='utf-8').strip()
    return key


def post(payload, key):
    body = json.dumps(payload).encode('utf-8')
    req = urllib.request.Request(
        f'{SITE}/internal/ingest-notices/', data=body, method='POST',
        headers={'Content-Type': 'application/json', 'X-Cron-Key': key,
                 'User-Agent': 'SarkariNaukriPCRunner/1.0'})
    return json.load(urllib.request.urlopen(req, timeout=90))


def main():
    dry = '--dry-run' in sys.argv
    nd = load_detector()
    sources = nd.pc_sources()
    fetched = nd.fetch_all(sources)
    results, unreadable = [], 0
    for source, (items, err) in zip(sources, fetched):
        if err is not None:
            unreadable += 1
            results.append({'url': source['url'], 'items': [], 'error': f'{type(err).__name__}: {str(err)[:120]}'})
        else:
            results.append({'url': source['url'], 'items': [list(i) for i in items], 'error': None})
    total = sum(len(r['items']) for r in results)
    log(f'read {len(sources) - unreadable} of {len(sources)} pages, {total} links')
    if dry:
        for r in results:
            print(f"  {'ERR' if r['error'] else 'ok '} {len(r['items']):4} {r['url']} {r['error'] or ''}")
        return 0
    key = get_key()
    if not key:
        log('no key: set SARKARI_CRON_KEY or create ~/.sarkari-cron-key')
        return 2
    for attempt in (1, 2, 3):
        try:
            reply = post({'results': results}, key)
            log(f"posted: {reply}")
            return 0
        except urllib.error.HTTPError as e:
            log(f'post failed: HTTP {e.code}')
            if e.code in (401, 403, 404):  # wrong key or endpoint not deployed: retrying will not help
                return 3
        except Exception as e:
            log(f'post failed: {type(e).__name__}: {str(e)[:100]}')
        time.sleep(10 * attempt)
    return 1


if __name__ == '__main__':
    sys.exit(main())
