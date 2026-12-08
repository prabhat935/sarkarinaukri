"""The data the browser needs to check a visitor's age and qualification
against one job. Shared by the job eligibility finder and the "Am I eligible?"
box on each job page, so both always give the same answer. The visitor's own
details never leave their browser."""
import datetime
import re

AGE_ON_RE = re.compile(r'\b[Aa]ge (?:on|as on) (\d{1,2} [A-Z][a-z]+ \d{4})')


def job_eligibility_data(job):
    text = job.eligibility or ''
    age_on, assumed = None, False
    m = AGE_ON_RE.search(text)
    if m:
        try:
            age_on = datetime.datetime.strptime(m.group(1), '%d %B %Y').date()
        except ValueError:
            age_on = None
    if age_on is None and job.application_end_date:
        age_on, assumed = job.application_end_date, True
    # The paragraph of the eligibility text that sets out the age rules
    age_rule = next((p.strip() for p in text.split('\n\n') if re.search(r'\b[Aa]ge\b', p)), '')
    return {
        'title': job.short_title,
        'url': f'/content/job/{job.pk}/',
        'org': job.organization.name,
        'last': job.application_end_date.isoformat() if job.application_end_date else '',
        'qual': job.qualification_level.level if job.qualification_level else '',
        'minAge': job.min_age or 0,
        'maxAge': job.max_age or 0,
        'ageOn': age_on.isoformat() if age_on else '',
        'ageOnAssumed': assumed,
        'ageRule': age_rule[:600],
        'state': job.state.name if job.state else '',
        # Engineering posts need an engineering degree or diploma, not just any qualification at that level
        'eng': bool(job.exam_category and job.exam_category.slug == 'engineering'),
        # Apprenticeships (training with a stipend, not a regular post)
        'appr': 'apprentice' in job.title.lower(),
        'sector': job.exam_category.slug if job.exam_category else 'other',
    }
