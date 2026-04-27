from django.db import models

# Create your models here.

class Coffee(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=5, decimal_places=2)
    quantity = models.IntegerField()
    img = models.ImageField(upload_to='images/', blank=True, null=True)
    def __str__(self):
        return self.name
