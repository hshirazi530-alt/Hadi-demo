from django import template

register = template.Library()


@register.filter
def price_comma(value):
    try:
        return f"{int(value):,}"
    except (TypeError, ValueError):
        return value
