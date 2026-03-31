from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=100)

    # better for money
    price = models.DecimalField(max_digits=10, decimal_places=2)

    # optional image
    image = models.URLField(blank=True, null=True)

    # better than boolean
    stock = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.name