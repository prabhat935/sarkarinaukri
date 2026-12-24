from datetime import date, timedelta

from django.db import models
from django.db.models import Q
from wagtail.models import Page
from content.models import (
    JobPosting, ExamResult, AdmitCard, Organization, ImportantNotification, AnswerKey, Article,
    MIN_INDEXABLE_WORDS, word_count, written_up_jobs,
)


class HomePage(Page):
    def get_context(self, request, *args, **kwargs):
        context = super().get_context(request, *args, **kwargs)

        # Latest open jobs, soonest-closing last date first
        context['latest_jobs'] = written_up_jobs(JobPosting.open_jobs().select_related('organization').order_by('application_end_date'))[:12]
        context['active_jobs_count'] = JobPosting.open_jobs().count()

        # Latest exam guides
        context['latest_articles'] = Article.published()[:6]
        context['total_articles'] = Article.published().count()

        # Recent results
        # Only entries with a real write-up; title-and-link placeholders stay hidden
        listed_results = ExamResult.listed(ExamResult.objects.select_related('organization').order_by('-result_date'))
        listed_admit_cards = AdmitCard.listed(AdmitCard.objects.select_related('organization').order_by('-admit_card_date'))
        context['recent_results'] = listed_results[:8]

        # Recent admit cards
        context['recent_admit_cards'] = listed_admit_cards[:6]

        # Important notifications
        context['important_notifications'] = ImportantNotification.objects.order_by('-is_urgent', '-published_date')[:6]

        # Statistics
        context['latest_jobs_count'] = JobPosting.objects.filter(year=2026).count()
        context['recent_results_count'] = len(listed_results)
        context['admit_cards_count'] = len(listed_admit_cards)
        context['notifications_count'] = ImportantNotification.objects.count()

        # Overall stats
        context['total_jobs'] = JobPosting.objects.count()
        context['total_results'] = len(listed_results)
        context['total_admit_cards'] = len(listed_admit_cards)
        context['total_organizations'] = Organization.objects.count()

        # Featured organizations
        context['featured_organizations'] = Organization.objects.filter(is_featured=True)[:8]

        # Recent answer keys
        context['recent_answer_keys'] = AnswerKey.listed(AnswerKey.objects.select_related('organization').order_by('-exam_date'))[:6]

        # Top-of-page scrolling lines: open jobs, three per line
        top = list(context['latest_jobs'][:9])
        context['highlight_lines'] = [top[i:i + 3] for i in range(0, len(top), 3)]

        context['jobs_by_state'] = jobs_by_state()
        context['book_totals'] = book_totals()

        context.update(job_highlights())
        context.update(notice_board(listed_admit_cards, listed_results, context['recent_answer_keys']))

        return context


def jobs_by_state():
    """Open, written-up jobs counted by state, most first, for the homepage "Jobs by State" row.
    Only states that have at least one open job are listed, so no link leads to an empty page."""
    from collections import Counter
    jobs = written_up_jobs(JobPosting.open_jobs().select_related('state'))
    counts = Counter(j.state for j in jobs if j.state_id)
    return [{'name': s.name, 'code': s.code, 'count': n}
            for s, n in sorted(counts.items(), key=lambda x: (-x[1], x[0].name))]


def book_totals():
    """Chapter and question counts of the SSC preparation book, for the homepage card."""
    from content.book import contents
    from content.views import _book_subjects
    parts = contents(_book_subjects())
    return {'chapters': sum(len(p['chapters']) for p in parts),
            'questions': sum(p['question_count'] for p in parts)}


def board_title(name):
    """Short name for a notice-board line: the title up to its first colon or bracket, e.g.
    'HTET 2026 Exam Date' for 'HTET 2026 Exam Date: 26 and 27 December; ...', with bracketed details
    dropped. The full title is on the page itself."""
    import re
    short = re.sub(r'\s*\([^)]*\)', '', name.split(':')[0])
    short = ' '.join(short.split()).strip(' ,;')
    return short if len(short) >= 12 else name


BOARD_SIZE = 30  # entries in each homepage board column (phones show the first 10)


def notice_board(admit_cards, results, answer_keys, today=None):
    """The homepage notice board, newest first: latest jobs, admit cards, and
    results with answer keys, plus a mixed "latest updates" line."""
    from django.urls import reverse
    today = today or date.today()
    jobs = sorted(written_up_jobs(JobPosting.open_jobs().select_related('organization')),
                  key=lambda j: j.created_at, reverse=True)
    board_jobs = jobs[:BOARD_SIZE]
    for j in board_jobs:
        j.is_new = (today - j.created_at.date()).days <= 7
        left = (j.application_end_date - today).days if j.application_end_date else None
        j.days_left = left if left is not None and 0 <= left <= 10 else None

    # Upcoming exams first (soonest first), then exams already held (latest first),
    # so the column never leads with an exam that is over.
    # A multi-day exam counts as upcoming until its last day.
    upcoming = sorted((c for c in admit_cards if not c.exam_held), key=lambda c: c.exam_date)
    held = sorted((c for c in admit_cards if c.exam_held),
                  key=lambda c: c.last_exam_date or c.created_at.date(), reverse=True)
    cards = (upcoming + held)[:BOARD_SIZE]
    for c in cards:
        c.board_name = board_title(c.exam_name)
        c.is_new = (today - c.created_at.date()).days <= 7
        c.is_new = c.is_new and not c.exam_held

    res = [{'title': board_title(r.display_name), 'url': reverse('result_detail', args=[r.pk]),
            'kind': r.kind,
            'date': r.result_date or r.created_at.date(), 'created': r.created_at,
             'has_hi': bool(r.summary_hi)} for r in results]
    res += [{'title': f'{a.exam_name} Answer Key', 'url': reverse('answer_key_list'), 'kind': 'Answer Key',
             'date': a.publication_date, 'created': a.created_at} for a in answer_keys]
    res.sort(key=lambda x: x['created'], reverse=True)
    for x in res:
        x['is_new'] = (today - x['created'].date()).days <= 7

    updates = [{'title': j.short_title, 'label': 'Job', 'url': reverse('job_detail', args=[j.pk]),
                'created': j.created_at} for j in jobs[:8]]
    updates += [{'title': c.exam_name, 'label': 'Admit Card', 'url': reverse('admit_card_detail', args=[c.pk]),
                 'created': c.created_at} for c in cards[:4]]
    updates += [{'title': x['title'], 'label': x['kind'], 'url': x['url'], 'created': x['created']} for x in res[:4]]
    updates.sort(key=lambda u: u['created'], reverse=True)

    # All three columns show the same number of entries: as many as the shortest column has
    rows = min(len(board_jobs), len(cards), len(res), BOARD_SIZE) or BOARD_SIZE
    return {'board_jobs': board_jobs[:rows], 'board_admit_cards': cards[:rows], 'board_results': res[:rows],
            'latest_updates': updates[:12]}


# Homepage qualification buttons: (key, label, icon). "engineering" is matched
# on the job category; the rest on the job's qualification level.
QUALIFICATION_BUCKETS = [
    ('10th', '10th / ITI', 'fa-tools'),
    ('12th', '12th Pass', 'fa-school'),
    ('graduate', 'Graduate', 'fa-user-graduate'),
    ('engineering', 'Engineering', 'fa-cogs'),
    ('pg', 'PG / CA / MBA', 'fa-briefcase'),
]


def _written_up(job):
    """A post with a real write-up, not an old one-line placeholder."""
    return word_count(job.description) >= MIN_INDEXABLE_WORDS


def job_highlights(today=None):
    """Closing soon, newly added, qualification counts, upcoming exams and
    recently closed jobs, all built from job posts that have a real write-up."""
    today = today or date.today()
    open_jobs = list(JobPosting.indexable().select_related('organization', 'exam_category', 'qualification_level'))
    open_jobs = [j for j in open_jobs if _written_up(j)]

    closing_soon = sorted(
        [j for j in open_jobs if j.application_end_date and 0 <= (j.application_end_date - today).days <= 10],
        key=lambda j: j.application_end_date,
    )

    newly_added = sorted(open_jobs, key=lambda j: j.created_at, reverse=True)[:6]
    for j in newly_added:
        j.is_new = (today - j.created_at.date()).days <= 7

    qualification_counts = []
    for key, label, icon in QUALIFICATION_BUCKETS:
        if key == 'engineering':
            n = sum(1 for j in open_jobs if j.exam_category and j.exam_category.slug == 'engineering')
        else:
            n = sum(1 for j in open_jobs if j.qualification_level and j.qualification_level.level == key)
        qualification_counts.append({'key': key, 'label': label, 'icon': icon, 'count': n})

    recent_window = today - timedelta(days=45)
    written = [
        j for j in JobPosting.objects.select_related('organization').filter(
            Q(exam_date__gte=today) | Q(application_end_date__gte=recent_window, application_end_date__lt=today)
            | Q(status='Closed', application_end_date__gte=recent_window)
        )
        if _written_up(j)
    ]
    upcoming_exams = sorted([j for j in written if j.exam_date and j.exam_date >= today], key=lambda j: j.exam_date)[:8]
    for j in upcoming_exams:
        j.days_to_exam = (j.exam_date - today).days

    recently_closed = sorted(
        [j for j in written if not j.is_open and j.application_end_date and j.application_end_date >= recent_window],
        key=lambda j: j.application_end_date, reverse=True,
    )[:6]
    for j in recently_closed:
        if j.exam_date and j.exam_date >= today:
            j.next_step = f"Exam on {j.exam_date.strftime('%d %b %Y')}"
        elif 'apprentice' in j.title.lower():
            j.next_step = 'Merit list awaited'  # apprentice selection is on marks, no exam
        else:
            j.next_step = 'Admit card and exam date awaited'

    # Category cards: only categories that have open jobs right now
    styles = {
        'railway': ('fa-train', 'cc-railway'), 'bank': ('fa-piggy-bank', 'cc-banking'),
        'police': ('fa-shield-alt', 'cc-police'), 'teaching': ('fa-chalkboard-teacher', 'cc-teaching'),
        'ssc-central': ('fa-landmark', 'cc-ssc'), 'engineering': ('fa-cogs', 'cc-upsc'),
        'medical': ('fa-notes-medical', 'cc-teaching'), 'state-psc': ('fa-university', 'cc-ssc'),
    }
    by_category = {}
    for j in open_jobs:
        if j.exam_category:
            by_category.setdefault(j.exam_category.slug, [j.exam_category, 0])[1] += 1
    job_categories = []
    for slug, (cat, count) in sorted(by_category.items(), key=lambda kv: -kv[1][1]):
        icon, css = styles.get(slug, ('fa-briefcase', 'cc-upsc'))
        job_categories.append({'slug': slug, 'name': cat.name, 'count': count, 'icon': icon, 'css': css})

    return {
        'job_categories': job_categories,
        'closing_soon': closing_soon[:8],
        'newly_added': newly_added,
        'qualification_counts': qualification_counts,
        'upcoming_exams': upcoming_exams,
        'recently_closed': recently_closed,
    }


GUIDE_TOPICS = [
    ('exam-guide', 'Exam Guides', 'fa-book'),
    ('preparation', 'Preparation Tips', 'fa-pencil-alt'),
    ('career', 'Career and Salary', 'fa-briefcase'),
    ('news', 'News and Updates', 'fa-newspaper'),
]


GUIDES_PER_TOPIC_MIN, GUIDES_PER_TOPIC_MAX = 5, 8


def guides_by_topic():
    """Published guides grouped by topic, newest first. Every column shows the same number of guides
    (the smallest topic's count, kept between 5 and 8) so the columns line up; each column links to
    its full list."""
    articles = list(Article.published())
    groups = []
    for key, label, icon in GUIDE_TOPICS:
        items = [a for a in articles if a.category == key]
        if items:
            groups.append({'key': key, 'label': label, 'icon': icon, 'articles': items, 'total': len(items)})
    if groups:
        shown = max(GUIDES_PER_TOPIC_MIN, min(GUIDES_PER_TOPIC_MAX, min(g['total'] for g in groups)))
        for g in groups:
            g['articles'] = g['articles'][:shown]
    return groups
