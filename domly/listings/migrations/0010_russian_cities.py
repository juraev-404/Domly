from django.db import migrations


LEGACY_SLUGS = (
    "dushanbe", "khujand", "bokhtar", "kulob", "istaravshan",
    "tursunzoda", "panjakent", "khorugh",
)
NEW_CITIES = (
    ("Москва", "moscow", "55.755800", "37.617600", 11),
    ("Санкт-Петербург", "saint-petersburg", "59.934300", "30.335100", 11),
    ("Новосибирск", "novosibirsk", "55.008400", "82.935700", 11),
    ("Екатеринбург", "yekaterinburg", "56.838900", "60.605700", 11),
    ("Казань", "kazan", "55.796100", "49.106400", 12),
    ("Нижний Новгород", "nizhny-novgorod", "56.326900", "44.005900", 12),
    ("Краснодар", "krasnodar", "45.035500", "38.975300", 12),
    ("Сочи", "sochi", "43.585500", "39.723100", 12),
)


def enable_russian_cities(apps, schema_editor):
    cities = apps.get_model("listings", "City").objects.using(schema_editor.connection.alias)
    for name, slug, latitude, longitude, zoom in NEW_CITIES:
        cities.update_or_create(
            slug=slug,
            defaults=dict(name=name, latitude=latitude, longitude=longitude,
                          map_zoom=zoom, is_active=True),
        )
    # Keep old rows so existing listings retain their real locations.
    cities.filter(slug__in=LEGACY_SLUGS).update(is_active=False)


def restore_previous_catalog(apps, schema_editor):
    cities = apps.get_model("listings", "City").objects.using(schema_editor.connection.alias)
    cities.filter(slug__in=[city[1] for city in NEW_CITIES]).update(is_active=False)
    cities.filter(slug__in=LEGACY_SLUGS).update(is_active=True)


class Migration(migrations.Migration):
    dependencies = [("listings", "0009_listingimage_thumbnail")]

    operations = [migrations.RunPython(enable_russian_cities, restore_previous_catalog)]
