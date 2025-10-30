from django.db import models
from django.db.models import ImageField


# Create your models here.
class Category(models.Model):
    name=models.CharField(max_length=100)
    image=models.ImageField(upload_to='categories')
    descriptions=models.TextField()

class Product(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='product')
    descriptions = models.TextField()
    price=models.IntegerField()
    stock=models.IntegerField()
    available=models.BooleanField(default=True)
    create=models.DateTimeField(auto_now_add=True)
    update=models.DateTimeField(auto_now=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="products")