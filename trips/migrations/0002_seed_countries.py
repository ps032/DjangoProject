from django.db import migrations


COUNTRIES = [
    "България", "Гърция", "Италия", "Франция", "Испания", "Португалия",
    "Турция", "Япония", "Исландия", "Австрия", "Германия", "Нидерландия",
]


def add_countries(apps, schema_editor):
    Country = apps.get_model("trips", "Country")
    Country.objects.using(schema_editor.connection.alias).bulk_create(
        [Country(name=name) for name in COUNTRIES], ignore_conflicts=True
    )


class Migration(migrations.Migration):
    dependencies = [("trips", "0001_initial")]
    operations = [migrations.RunPython(add_countries, migrations.RunPython.noop)]
