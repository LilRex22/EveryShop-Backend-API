from django.db import models
from django.contrib.auth.models import AbstractUser
import uuid
from django.conf import settings

# Create your models here.
class Seller(AbstractUser):
    phone_number = models.CharField(max_length=20)


class Category(models.Model):
    Name = models.CharField(max_length=20)

class Products(models.Model):
    class Pricing_type(models.TextChoices):
        RETAIL = 'retail', 'Retail' # retail (version stored in the db), Retail (version displayed on the frontend)
        WHOLESALE = 'wholesale', 'Wholesale'
        BOTH = 'both', 'Retail and Wholesale'
        
    class Status(models.TextChoices):
        IN_STOCK = 'in stock', 'In Stock'
        OUT_OF_STOCK = 'out of stock', 'Out of stock'
    
    Id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    Name = models.CharField(max_length=50)
    Description = models.TextField()
    Image = models.ImageField()
    Category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name='products') #models.PROTECT so that if the category associated with this product cannot be deleted as long as a product is still under that category
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.IN_STOCK)
    pricing_type = models.CharField(max_length=30, choices=Pricing_type.choices, default=Pricing_type.RETAIL)
    Retail_price = models.IntegerField()
    Wholesale_price = models.IntegerField()
    seller = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    Shop = models.ForeignKey()
    Created_at = models.DateTimeField(auto_now_add=True)
    Updated_at = models.DateTimeField(auto_now=True)
    Views_count = models.PositiveIntegerField(default=0)