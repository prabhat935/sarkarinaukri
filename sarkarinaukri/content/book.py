"""
The SSC preparation book: the practice topics arranged as one book with parts
and numbered chapters, read in order from the contents page.

Each part is one practice subject (CGL_SUBJECTS in views.py) and each chapter
is one of its topics, in the order the topic module lists them. Chapter numbers
run through the whole book, so a reader can go from the last chapter of one part
straight to the first chapter of the next.
"""
from importlib import import_module

BOOK = {
    'title': 'SSC Exam Preparation Book',
    'title_hi': 'SSC परीक्षा तैयारी पुस्तक',
    'subtitle': 'For SSC CGL and CHSL Tier-I and Tier-II, following the 2026 notices',
    'edition': 'December 2026 edition',
}

# Order of parts in the book, with the subject key used by the practice pages
PARTS = [
    {'subject': 'quant', 'numeral': 'I', 'title': 'Quantitative Aptitude', 'title_hi': 'गणित',
     'intro': 'Arithmetic is the largest scoring block in both CGL and CHSL. Start with percentage, because '
              'profit and loss, interest and ratio questions are percentage questions underneath.'},
    {'subject': 'reasoning', 'numeral': 'II', 'title': 'General Intelligence and Reasoning', 'title_hi': 'तर्कशक्ति',
     'intro': 'Reasoning rewards method more than memory. Each chapter gives one way of working that you can '
              'use on every question of that type.'},
    {'subject': 'english', 'numeral': 'III', 'title': 'English Language', 'title_hi': 'अंग्रेज़ी',
     'intro': 'English has the most questions in CGL Tier-II and a full section in Tier-I. Grammar rules come '
              'first, then vocabulary, which needs a little every day.'},
    {'subject': 'ga', 'numeral': 'IV', 'title': 'General Awareness', 'title_hi': 'सामान्य जागरूकता',
     'intro': 'Static general knowledge: polity, history, geography and science. Pair these chapters with one '
              'monthly current affairs source of your choice.'},
    {'subject': 'chsl_computer', 'numeral': 'V', 'title': 'Computer Knowledge', 'title_hi': 'कंप्यूटर ज्ञान',
     'intro': 'Needed for the qualifying Computer Knowledge Test in CHSL Tier-II and the computer module in CGL '
              'Tier-II. Short, factual and easy marks if revised.'},
]


def _topics(module_path):
    return import_module(module_path).TOPICS


def contents(subjects):
    """Parts with their numbered chapters. `subjects` is the merged subject config
    keyed like CGL_SUBJECTS, so each chapter knows its URL name."""
    parts, number = [], 0
    for part in PARTS:
        subj = subjects[part['subject']]
        chapters = []
        for t in _topics(subj['module']):
            number += 1
            chapters.append({
                'number': number, 'slug': t['slug'], 'name': t['name'], 'name_hi': t.get('name_hi', ''),
                'subject': part['subject'], 'topic_url': subj['topic_url'],
                'questions': len(t['questions']), 'examples': len(t.get('examples', [])),
                'tutorial': t.get('tutorial', ''),
            })
        parts.append({**part, 'chapters': chapters, 'index_url': subj['index_url'],
                      'daily_url': subj['daily_url'],
                      'question_count': sum(c['questions'] for c in chapters)})
    return parts


def locate(subjects, subject, slug):
    """The chapter for one topic page, with its part and the chapters before and after it."""
    parts = contents(subjects)
    flat = [(p, c) for p in parts for c in p['chapters']]
    for i, (part, ch) in enumerate(flat):
        if ch['subject'] == subject and ch['slug'] == slug:
            prev = flat[i - 1] if i > 0 else None
            nxt = flat[i + 1] if i + 1 < len(flat) else None
            return {
                **ch, 'part': part, 'total': len(flat),
                'in_part': part['chapters'].index(ch) + 1, 'part_size': len(part['chapters']),
                'prev': {**prev[1], 'part_title': prev[0]['title']} if prev else None,
                'next': {**nxt[1], 'part_title': nxt[0]['title']} if nxt else None,
            }
    return None


def chapter_for_guide(subjects, guide_slug):
    """The book chapter whose topic is taught by this guide, so the guide can send
    readers on to the chapter's rules and practice questions. None if no chapter
    uses the guide."""
    for part in contents(subjects):
        for ch in part['chapters']:
            if ch['tutorial'] and ch['tutorial'] == guide_slug:
                return {**ch, 'part': part}
    return None
