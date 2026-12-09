from django import template

from listings.locations import localize_city_case, localize_city_name


register = template.Library()


@register.filter
def city_label(value):
    """Translate a known city for display while preserving its stored value."""
    return localize_city_name(value)


@register.filter
def city_in(value):
    return localize_city_case(value, "prepositional")


@register.filter
def city_of(value):
    return localize_city_case(value, "genitive")
