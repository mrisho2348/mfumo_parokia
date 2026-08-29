# Place at: fedha/templatetags/report_extras.py
# (create an empty __init__.py in fedha/templatetags/ if it doesn't exist yet)

from django import template

register = template.Library()


@register.filter
def dict_get(d, key):
    """Usage in template: {{ row|dict_get:key }}"""
    if d is None:
        return None
    return d.get(key)