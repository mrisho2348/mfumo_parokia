from django import template

register = template.Library()

@register.filter
def index(sequence, position):
    """Return the element at the given position of a list or tuple."""
    try:
        return sequence[position]
    except (IndexError, TypeError):
        return 0