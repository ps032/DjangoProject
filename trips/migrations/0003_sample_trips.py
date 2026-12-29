from datetime import date
from django.db import migrations


SAMPLES = [
    {
        "title": "Изгрев над Рилските езера",
        "country": "България",
        "date": date(2025, 8, 17),
        "story": "Тръгнахме по пътеката още преди изгрев. Когато слънцето освети езерата, планината се събуди в синьо и златно. Следобедът мина в бавен преход, чай от термоса и гледки, които трудно се побират във снимка.",
    },
    {
        "title": "Няколко дни сред уличките на Флоренция",
        "country": "Италия",
        "date": date(2025, 5, 9),
        "story": "Флоренция е град за бавно ходене. Започвахме деня с кафе на малък площад, губехме се из тесните улици и всеки път откривахме нова гледка към купола на Дуомо. Най-хубавият спомен остана залезът над Арно.",
    },
    {
        "title": "Вятър, водопади и черни плажове",
        "country": "Исландия",
        "date": date(2024, 9, 22),
        "story": "Пътят на юг ни водеше покрай водопади, полета от мъх и брегове, където вълните се разбиваха в черен пясък. Времето се сменяше за минути, но точно тази сурова красота направи пътуването незабравимо.",
    },
]


def add_sample_trips(apps, schema_editor):
    Country = apps.get_model("trips", "Country")
    Trip = apps.get_model("trips", "Trip")
    database = schema_editor.connection.alias
    for sample in SAMPLES:
        country = Country.objects.using(database).get(name=sample["country"])
        Trip.objects.using(database).get_or_create(
            title=sample["title"],
            defaults={
                "country_id": country.pk,
                "date": sample["date"],
                "story": sample["story"],
            },
        )


def remove_sample_trips(apps, schema_editor):
    Trip = apps.get_model("trips", "Trip")
    Trip.objects.using(schema_editor.connection.alias).filter(
        title__in=[sample["title"] for sample in SAMPLES]
    ).delete()


class Migration(migrations.Migration):
    dependencies = [("trips", "0002_seed_countries")]
    operations = [migrations.RunPython(add_sample_trips, remove_sample_trips)]
