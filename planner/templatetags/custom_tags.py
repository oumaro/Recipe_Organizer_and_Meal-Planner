# planner/templatetags/custom_tags.py
from django import template

register = template.Library()

@register.filter
def get_item(dictionary, key):
    """Allows accessing dict items by key in template."""
    return dictionary.get(key)


