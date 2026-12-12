from django import template

from sarkarinaukri.lang import t as translate

register = template.Library()


@register.simple_tag(takes_context=True)
def t(context, text):
    """{% t "Latest Jobs" %}: the Hindi label when the visitor chose Hindi."""
    return translate(text, context.get('hindi', False))
