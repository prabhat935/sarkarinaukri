"""
Views for legal and informational pages
"""
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods


@require_http_methods(["GET"])
def privacy_policy(request):
    """Render privacy policy page"""
    return render(request, 'home/privacy_policy.html')


@require_http_methods(["GET"])
def terms_of_service(request):
    """Render terms of service page"""
    return render(request, 'home/terms_of_service.html')


@require_http_methods(["GET"])
def disclaimer(request):
    """Render disclaimer page"""
    return render(request, 'home/disclaimer.html')


@require_http_methods(["GET"])
def about_us(request):
    """Render about us page"""
    return render(request, 'home/about_us.html')


@require_http_methods(["GET"])
def contact(request):
    """Contact page: how to reach the site and what we can help with"""
    return render(request, 'home/contact.html')


@require_http_methods(["GET"])
def about_authors(request):
    """Render about authors page - E-E-A-T credibility signal"""
    return render(request, 'home/about_authors.html')


@require_http_methods(["GET"])
def age_calculator(request):
    """Age eligibility calculator; the calculation runs in the browser"""
    return render(request, 'home/age_calculator.html')


@require_http_methods(["GET"])
def photo_resizer(request):
    """Photo and signature resizer for exam forms; runs in the browser"""
    return render(request, 'home/tools/photo_resizer.html')


@require_http_methods(["GET"])
def typing_test(request):
    """SSC typing test practice; runs in the browser"""
    return render(request, 'home/tools/typing_test.html')


@require_http_methods(["GET"])
def score_calculator(request):
    """Exam score calculator with negative marking; runs in the browser"""
    return render(request, 'home/tools/score_calculator.html')


@require_http_methods(["GET"])
def cgpa_converter(request):
    """CGPA to percentage converter; runs in the browser"""
    return render(request, 'home/tools/cgpa_converter.html')


@require_http_methods(["GET"])
def exam_countdown(request):
    """Upcoming exam dates and application last dates from the site's own posts"""
    import datetime
    from content.models import AdmitCard, JobPosting, written_up_jobs

    today = datetime.date.today()
    jobs = written_up_jobs(JobPosting.objects.select_related('organization'))
    events = []
    for j in jobs:
        if j.exam_date and j.exam_date >= today:
            events.append({'date': j.exam_date, 'kind': 'exam', 'name': j.short_title,
                           'org': j.organization.name, 'url': f'/content/job/{j.pk}/'})
    for a in AdmitCard.listed(AdmitCard.objects.filter(exam_date__gte=today).select_related('organization')):
        events.append({'date': a.exam_date, 'kind': 'exam', 'name': a.exam_name,
                       'org': a.organization.name, 'url': f'/content/admit-card/{a.pk}/'})
    deadlines = sorted(
        ({'date': j.application_end_date, 'kind': 'apply', 'name': j.short_title,
          'org': j.organization.name, 'url': f'/content/job/{j.pk}/'}
         for j in jobs if j.is_open and j.application_end_date),
        key=lambda e: e['date'])
    events.sort(key=lambda e: e['date'])
    for e in events + deadlines:
        e['days'] = (e['date'] - today).days
    return render(request, 'home/tools/exam_countdown.html',
                  {'exams': events, 'deadlines': deadlines, 'today': today})


@require_http_methods(["GET"])
def eligibility_finder(request):
    """Open jobs with the data the browser needs to match them against a
    visitor's date of birth and qualification (nothing is sent back to us)"""
    import datetime
    import re
    from content.models import JobPosting, written_up_jobs

    age_on_re = re.compile(r'\b[Aa]ge (?:on|as on) (\d{1,2} [A-Z][a-z]+ \d{4})')
    jobs = []
    for j in written_up_jobs(JobPosting.objects.filter(JobPosting.open_q())
                             .select_related('organization', 'qualification_level', 'state', 'exam_category')):
        if not j.is_open:
            continue
        text = j.eligibility or ''
        age_on, assumed = None, False
        m = age_on_re.search(text)
        if m:
            try:
                age_on = datetime.datetime.strptime(m.group(1), '%d %B %Y').date()
            except ValueError:
                age_on = None
        if age_on is None and j.application_end_date:
            age_on, assumed = j.application_end_date, True
        # The paragraph of the eligibility text that sets out the age rules
        age_rule = next((p.strip() for p in text.split('\n\n') if re.search(r'\b[Aa]ge\b', p)), '')
        jobs.append({
            'title': j.short_title,
            'url': f'/content/job/{j.pk}/',
            'org': j.organization.name,
            'last': j.application_end_date.isoformat() if j.application_end_date else '',
            'qual': j.qualification_level.level if j.qualification_level else '',
            'minAge': j.min_age or 0,
            'maxAge': j.max_age or 0,
            'ageOn': age_on.isoformat() if age_on else '',
            'ageOnAssumed': assumed,
            'ageRule': age_rule[:600],
            'state': j.state.name if j.state else '',
            # Engineering posts need an engineering degree or diploma, not just any qualification at that level
            'eng': bool(j.exam_category and j.exam_category.slug == 'engineering'),
            # Apprenticeships (training with a stipend, not a regular post)
            'appr': 'apprentice' in j.title.lower(),
            'sector': j.exam_category.slug if j.exam_category else 'other',
        })
    jobs.sort(key=lambda x: x['last'] or '9999')
    from collections import Counter
    from content.models import ExamCategory
    from content.states import STATE_NAMES
    # Sectors that have open jobs, biggest first, with how many each has
    counts = Counter(j['sector'] for j in jobs)
    names = dict(ExamCategory.objects.filter(slug__in=counts).values_list('slug', 'name'))
    names['other'] = 'Other'
    sectors = sorted(((slug, names.get(slug, slug.replace('-', ' ').title()), n) for slug, n in counts.items()),
                     key=lambda s: (s[0] == 'other', -s[2], s[1]))
    return render(request, 'home/tools/eligibility_finder.html',
                  {'jobs': jobs, 'states': STATE_NAMES, 'sectors': sectors})


FINDER_VALUES = {
    'quals': {'q10', 'iti', 'q12', 'dip', 'grad', 'eng', 'pg', 'ca', 'phd'},
    'category': {'gen', 'obc', 'scst'},
    'scope': {'cmine', 'mine', 'central', 'all'},
    'job_type': {'all', 'regular', 'appr'},
    'age_band': {'under-18', '18-20', '21-24', '25-28', '29-32', '33-40', '41-plus'},
}


@csrf_exempt
@require_http_methods(["POST"])
def eligibility_finder_log(request):
    """Count one finder search: only the filters chosen and an age band, never
    a date of birth or anything that identifies the visitor. Bad or repeated
    requests are ignored quietly."""
    import hashlib
    import json
    from django.core.cache import cache
    from django.http import HttpResponse
    from content.models import ExamCategory, FinderSearch
    from content.states import STATE_NAMES

    done = HttpResponse(status=204)
    if len(request.body) > 2000:
        return done
    # At most one record every few seconds from the same address (the address is not stored)
    ip = request.META.get('HTTP_X_FORWARDED_FOR', request.META.get('REMOTE_ADDR', '')).split(',')[0].strip()
    key = 'finderlog:' + hashlib.sha256(ip.encode()).hexdigest()[:24]
    if cache.get(key):
        return done
    cache.set(key, 1, 5)
    try:
        d = json.loads(request.body)
        quals = [q for q in d.get('quals', []) if q in FINDER_VALUES['quals']][:9]
        sectors = set(ExamCategory.objects.values_list('slug', flat=True)) | {'other'}
        chosen = [s for s in d.get('sectors', []) if s in sectors][:12]
        state = d.get('state') if d.get('state') in STATE_NAMES else ''
        row = {k: (d.get(k) if d.get(k) in FINDER_VALUES[k] else '') for k in ('category', 'scope', 'job_type', 'age_band')}
        if not quals:
            return done
        FinderSearch.objects.create(
            qualifications=','.join(sorted(quals)), sectors=','.join(sorted(chosen)), state=state,
            pwbd=bool(d.get('pwbd')), matches=min(max(int(d.get('matches') or 0), 0), 9999), **row)
    except (ValueError, TypeError, AttributeError):
        pass
    return done


@require_http_methods(["GET"])
def hindi_typing_test(request):
    """Hindi (Unicode) typing test practice; runs in the browser"""
    return render(request, 'home/tools/hindi_typing_test.html')


@require_http_methods(["GET"])
def salary_calculator(request):
    """7th CPC in-hand salary calculator; runs in the browser"""
    return render(request, 'home/tools/salary_calculator.html')
