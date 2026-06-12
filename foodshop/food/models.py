
from django.contrib.auth.models import User
from django.db import models

# Create your models here.

class Category(models.Model):
    cat_name=models.CharField(max_length=50)

    def __str__(self):
        return self.cat_name



class Product(models.Model):
    cat=models.ForeignKey(Category, on_delete=models.CASCADE)
    name=models.CharField(max_length=20)
    price=models.IntegerField()
    quantity=models.IntegerField(default=1)
    description=models.CharField(max_length=20)
    image=models.ImageField(upload_to='images')
    is_published=models.BooleanField(default=False)


class Cart(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    cart_item=models.ForeignKey(Product,on_delete=models.CASCADE)
    name = models.CharField(max_length=20)
    price = models.IntegerField()
    quantity = models.IntegerField(default=1)
    image = models.ImageField(upload_to='images')
    total_price=models.IntegerField()


class Checkout(models.Model):
    STATUS_CHOICES=[
        ('PENDING','pending'),
        ('CONFIRMED','Confirmed'),
    ]

    status=models.CharField(max_length=20,choices=STATUS_CHOICES,default='PENDING')
    name=models.CharField(max_length=50)
    email=models.EmailField()
    address=models.CharField(max_length=30)
    numbers=models.IntegerField()
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    total_amount=models.IntegerField()
    payment_method = models.CharField(max_length=50,choices=(('RAZORPAY','Razorpay'),('COD','Cash on Delivery')))
    razorpay_order_id = models.CharField(max_length=100,blank=True,null=True)


class Order(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    status=models.CharField(max_length=50,default='PENDING')
    name=models.CharField(max_length=30)
    email=models.EmailField(max_length=40)
    address=models.CharField(max_length=40)
    numbers=models.IntegerField()
    total_amount = models.IntegerField()


class Contact(models.Model):
    name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=15)
    email = models.EmailField(max_length=40)
    message = models.TextField()
    created= models.DateTimeField(auto_now_add=True)

