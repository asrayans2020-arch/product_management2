from django.db import models

class Product(models.Model):

    product_name = models.CharField(max_length=100)
    category = models.CharField(max_length=100)
    price = models.FloatField()
    quantity = models.IntegerField()

    def _str_(self):
        return self.product_name
