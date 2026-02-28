from django import template

register = template.Library()

@register.filter
def index(sequence, position):
    """Get item at index from list"""
    try:
        return sequence[int(position)]
    except (IndexError, ValueError, TypeError):
        return ''
