from django import template
from content.models import State, QualificationLevel

register = template.Library()


@register.inclusion_tag('notifications/signup_box.html', takes_context=True)
def signup_box(context, box_id='box'):
    return {
        'request': context.get('request'),
        'hindi': context.get('hindi'),
        'csrf_token': context.get('csrf_token'),
        'states': State.objects.all(),
        'qualifications': QualificationLevel.objects.all(),
        'box_id': box_id,
    }
