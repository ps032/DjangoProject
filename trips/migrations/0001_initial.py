import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(name="Country", fields=[("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")), ("name", models.CharField(max_length=100, unique=True, verbose_name="държава"))], options={"verbose_name": "държава", "verbose_name_plural": "държави", "ordering": ["name"]}),
        migrations.CreateModel(name="Trip", fields=[("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")), ("title", models.CharField(max_length=200, verbose_name="заглавие")), ("date", models.DateField(verbose_name="дата на пътуването")), ("story", models.TextField(verbose_name="разказ")), ("country", models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name="trips", to="trips.country", verbose_name="държава"))], options={"verbose_name": "пътуване", "verbose_name_plural": "пътувания", "ordering": ["-date", "title"]}),
    ]
