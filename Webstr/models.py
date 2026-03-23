from django.db import models

# Create your models here.
class Profile(models.Model):
    address = models.CharField(max_length=50)

class Category(models.Model):
    name_category = models.CharField(max_length=40)


class Product(models.Model):
    categories = models.ManyToManyField(Category, related_name='products')
    name = models.CharField(max_length=40)
    description = models.CharField(max_length=70)
    price = models.FloatField()