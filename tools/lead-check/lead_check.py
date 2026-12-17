"""Lead check: list post titles on another job portal that our site does not seem to cover.

Read-only and run by hand from the PC (never on the server). It only reads the other
site's public homepage titles, as leads. Nothing from it is copied: every page we add
is written from the official notice, in our own words.

Usage: python -I tools/lead-check/lead_check.py [--all]
"""
import html
import pathlib
import re
import sys
import urllib.request

SOURCE = 'https://sarkariresult.com.cm/'
ROOT = pathlib.Path(__file__).resolve().parents[2]
SEEDS = ROOT / 'sarkarinaukri' / 'content' / 'management' / 'commands'

# Sections that are not government jobs or exams; skipped
SKIP = re.compile(r'(?i)aadha?r|pan card|voter|dakhil|income, cast|yojana|scholarship|tablet|laptop|'
                  r'admission|counsel|muit|polytechnic|deled|nielit|clat|cmat|aissee|niftee|'
                  r'sanskrit university|^bharat result|^up police result|^bihar police result|^sarkari result')
STOP = set('''online form result results admit card answer key exam date dates city details final revised
out post posts various the and of for to in with list short dv merit score marks level last today
start extend extended updated new batch iit recruitment notification 2024 2025 2026 2027 2028 i ii iii
paper status application date wise subject other cbt tier pre mains main'''.split())


def words(text):
    text = re.sub(r'[^a-z0-9 ]', ' ', text.lower())
    return [w for w in text.split() if w not in STOP and len(w) > 1]


def our_titles():
    titles = []
    for f in SEEDS.glob('*.py'):
        src = f.read_text(encoding='utf-8', errors='ignore')
        titles += re.findall(r"'(?:title|exam_name)':\s*'((?:[^'\\]|\\.)*)'", src)
    return [set(words(t)) for t in titles]


def their_titles():
    req = urllib.request.Request(SOURCE, headers={'User-Agent': 'Mozilla/5.0 (lead check)'})
    page = urllib.request.urlopen(req, timeout=30).read().decode('utf-8', 'ignore')
    page = re.sub(r'<script.*?</script>|<style.*?</style>', '', page, flags=re.S)
    seen, out = set(), []
    for href, inner in re.findall(r'<a[^>]+href=["\'](https?://sarkariresult\.com\.cm/[^"\']+)["\'][^>]*>(.*?)</a>', page, re.S):
        text = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', inner))).strip()
        if len(text) > 12 and href not in seen:
            seen.add(href)
            out.append(text)
    return out


def main():
    ours = our_titles()
    gaps, covered = [], []
    for title in their_titles():
        if SKIP.search(title):
            continue
        key = set(words(title))
        # A post count such as (2954 Posts) must match too, or it is a different recruitment
        nums = {w for w in key if w.isdigit() and len(w) >= 3}
        best = max((len(key & t) / max(1, len(key)) for t in ours if nums <= t), default=0)
        (covered if best >= 0.6 else gaps).append((best, title))
    print(f'{len(gaps)} possible gaps ({len(covered)} look covered)\n')
    for score, title in sorted(gaps):
        print(f'  {score:.2f}  {title}')
    if '--all' in sys.argv:
        print('\nLook covered:')
        for score, title in sorted(covered):
            print(f'  {score:.2f}  {title}')


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    main()
