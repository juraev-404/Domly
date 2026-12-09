from django.utils.translation import get_language, gettext_lazy as _


CITIES = {
    "Москва": {"latitude": 55.755800, "longitude": 37.617600, "zoom": 11},
    "Санкт-Петербург": {"latitude": 59.934300, "longitude": 30.335100, "zoom": 11},
    "Новосибирск": {"latitude": 55.008400, "longitude": 82.935700, "zoom": 11},
    "Екатеринбург": {"latitude": 56.838900, "longitude": 60.605700, "zoom": 11},
    "Казань": {"latitude": 55.796100, "longitude": 49.106400, "zoom": 12},
    "Нижний Новгород": {"latitude": 56.326900, "longitude": 44.005900, "zoom": 12},
    "Краснодар": {"latitude": 45.035500, "longitude": 38.975300, "zoom": 12},
    "Сочи": {"latitude": 43.585500, "longitude": 39.723100, "zoom": 12},
}

# Database, session, URL, search, and geocoding values remain the canonical
# Russian names above. Only labels shown to a user are localized.
CITY_LABELS = {
    "Москва": _("Москва"),
    "Санкт-Петербург": _("Санкт-Петербург"),
    "Новосибирск": _("Новосибирск"),
    "Екатеринбург": _("Екатеринбург"),
    "Казань": _("Казань"),
    "Нижний Новгород": _("Нижний Новгород"),
    "Краснодар": _("Краснодар"),
    "Сочи": _("Сочи"),
}

DEFAULT_CITY = "Москва"
CITY_SESSION_KEY = "selected_city"

_RUSSIAN_CITY_CASES = {
    # Prepositional (в Москве), genitive (карта Москвы).
    "Москва": ("Москве", "Москвы"),
    "Санкт-Петербург": ("Санкт-Петербурге", "Санкт-Петербурга"),
    "Новосибирск": ("Новосибирске", "Новосибирска"),
    "Екатеринбург": ("Екатеринбурге", "Екатеринбурга"),
    "Казань": ("Казани", "Казани"),
    "Нижний Новгород": ("Нижнем Новгороде", "Нижнего Новгорода"),
    "Краснодар": ("Краснодаре", "Краснодара"),
    "Сочи": ("Сочи", "Сочи"),
}


def get_selected_city(request):
    city = request.session.get(CITY_SESSION_KEY, DEFAULT_CITY)
    return city if city in CITIES else DEFAULT_CITY


def localize_city_name(city_name):
    """Return a translated city label without changing its canonical value."""
    if not city_name:
        return city_name
    canonical_name = str(city_name)
    return CITY_LABELS.get(canonical_name, canonical_name)


def localize_city_case(city_name, case):
    """Inflect display text in Russian; keep localized names in other languages."""
    language = (get_language() or "ru").split("-", 1)[0]
    forms = _RUSSIAN_CITY_CASES.get(str(city_name))
    if language == "ru" and forms is not None:
        return forms[{"prepositional": 0, "genitive": 1}[case]]
    return localize_city_name(city_name)
