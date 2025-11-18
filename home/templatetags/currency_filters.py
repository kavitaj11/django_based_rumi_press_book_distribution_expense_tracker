from django import template

register = template.Library()

@register.filter
def cents_to_dollars(value):
    """Convert cents to dollars with 2 decimal places"""
    try:
        return "{:.2f}".format(float(value) / 100)
    except (ValueError, TypeError):
        return "0.00"