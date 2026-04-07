from django.db import models

# Create your models here.
class Register_Form(models.Model):
    name = models.CharField(max_length=50)
    username = models.CharField(max_length=50, unique=True)
    email = models.EmailField(max_length=50, unique=True)
    phone = models.CharField(max_length=10)
    password = models.CharField(max_length=10)

    def __str__(self):
        return self.name


class Products_List(models.Model):
    name = models.CharField(max_length=100)
    price = models.IntegerField()
    description = models.TextField()
    image = models.ImageField(upload_to='products/')

    def __str__(self):
        return self.name


class CartDB(models.Model):
    username = models.CharField(max_length=50)
    productID = models.ForeignKey(Products_List, on_delete=models.CASCADE) 

    def __str__(self):
        return self.username  

class order_list(models.Model):
    user = models.CharField(max_length=50)
    productid = models.ForeignKey(Products_List, on_delete=models.CASCADE)
    quantities = models.IntegerField(max_length=10, default=1)
    order_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, default='Pending')

    def __str__(self):
        return self.user

