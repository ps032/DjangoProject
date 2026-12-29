from django.db import models


class Country(models.Model):
    name = models.CharField("държава", max_length=100, unique=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "държава"
        verbose_name_plural = "държави"

    def __str__(self):
        return self.name


class Trip(models.Model):
    title = models.CharField("заглавие", max_length=200)
    date = models.DateField("дата на пътуването")
    story = models.TextField("разказ")
    country = models.ForeignKey(Country, on_delete=models.PROTECT, related_name="trips", verbose_name="държава")

    class Meta:
        ordering = ["-date", "title"]
        verbose_name = "пътуване"
        verbose_name_plural = "пътувания"

    def __str__(self):
        return self.title
