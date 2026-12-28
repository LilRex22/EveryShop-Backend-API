from django.db import models

# Create your models here.
class Category(models.Model):
    Name = models.CharField(max_length=20)

class Products(models.Model):
    Name = models.CharField(max_length=50)
    Description = models.TextField()
    Status = models.CharField(max_length=20, default='In Stock')
    Category = models.ForeignKey(Category, on_delete=models.CASCADE)
    Pricing_type = models.CharField(max_length=30, default='Retail Only')
    Retail_price = models.IntegerField()
    Wholesale_price = models.IntegerField()
    Seller = models.ForeignKey()
    Shop = models.ForeignKey()