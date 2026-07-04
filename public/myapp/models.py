from django.contrib.auth.models import AbstractUser
from django.db import models
from django.conf import settings
from django.contrib.auth.models import User

class Login(AbstractUser):
    user_type=models.CharField(max_length=100)
    view_pss=models.CharField(max_length=100)

class Registration(models.Model):
    user = models.ForeignKey(Login,on_delete=models.CASCADE, related_name="registrations")
    name = models.CharField(max_length=255)  
    email = models.EmailField(unique=True)
    address = models.TextField()  
    phone = models.CharField(max_length=20)  
    profile_pic = models.ImageField(upload_to="profile/")  

class Customer(models.Model):
    user= user = models.ForeignKey(Login,on_delete=models.CASCADE, related_name="customer")
    username = models.CharField(max_length=200)
    email = models.EmailField(unique=True)
    address = models.TextField()
    phone = models.CharField(max_length=20)

class Manager(models.Model):
    user= user = models.ForeignKey(Login,on_delete=models.CASCADE, related_name="manager")
    username = models.CharField(max_length=200)
    email = models.EmailField(unique=True)
    address = models.TextField()
    phone = models.CharField(max_length=20)

class Product(models.Model):
    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=True, null=True)
    image = models.ImageField(
    upload_to='products/',
    null=True,
    blank=True
)

class Order(models.Model):
    user= user = models.ForeignKey(Login,on_delete=models.CASCADE, related_name="order")
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, default="Placed")  
    

class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name="items", on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

class Feedback(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
