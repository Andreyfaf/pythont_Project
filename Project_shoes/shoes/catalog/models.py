from django.db import models

# Create your models here.
class Catalog(models.Model):
    name_choes = models.TextField(max_length=20)
    