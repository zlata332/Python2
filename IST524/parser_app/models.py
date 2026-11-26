
from django.db import models


class RawgModel(models.Model):
    title = models.CharField(max_length=700)
    image = models.URLField(blank=True)

    def __str__(self):
        return self.title
