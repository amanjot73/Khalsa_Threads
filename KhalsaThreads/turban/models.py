from django.db import models

# Create your models here.
class users(models.Model):
    username = models.CharField(max_length= 20)
    password = models.CharField(max_length=20)
    email = models.EmailField(unique=True)
    otpp = models.CharField(max_length=8)
    def __str__(self):
        return self.username
class orders(models.Model):
    product_name = models.CharField(max_length=20)
    color = models.CharField(max_length=30)
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    city = models.CharField(max_length=50)
    types = models.CharField(max_length=20)
    length = models.DecimalField(max_digits=5, decimal_places=2)
    pincode = models.CharField(max_length=10)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.color
class orders2(models.Model):
    product_name = models.CharField(max_length=20)
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    city = models.CharField(max_length=50)
    pincode = models.CharField(max_length=10)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.product_name



