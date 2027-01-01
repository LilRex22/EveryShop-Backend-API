from django.db import models
from django.contrib.auth.models import AbstractUser
import uuid
from django.conf import settings

# Create your models here.

class Seller(AbstractUser):
    phone_number = models.CharField(max_length=20)
    # seller.shop works because the shop model's seller field has a one to one relationship with the Seller model and we could do seller.shop because of related_name = 'shop'

class ProductCategory(models.Model):
    Name = models.CharField(max_length=20)
    Slug = models.SlugField(unique=True)
    
class ShopCategory(models.Model):
    Name = models.CharField(max_lenght=20)
    Slug = models.SlugField(unique=True)


class Shop(models.Model):
    Name = models.CharField(max_length=200)
    Slogan = models.CharField(max_length=20)
    Description = models.TextField()
    
    seller = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='shop') # a one to one relationship is both directions: you don't need to add another shop field to the seller model. Django automatically gives you access from both directions.
    Category = models.ForeignKey(ShopCategory, on_delete=models.PROTECT, related_name='shops')
    Image = models.ImageField(upload_to='Shops/')
    
    Area = models.CharField(max_length=100)
    Line = models.CharField(max_length=100)
    AddressDetail = models.TextField()
    
    Whatsapp = models.CharField(max_length=20)
    Call = models.CharField(max_length=20)
    Email = models.EmailField(max_length=100, unique=True)
    
    WorkingDays = models.CharField(max_length=30)
    WorkingHours = models.CharField(max_length=30)
    
    Created_at = models.DateTimeField(auto_now_add=True)
    Updated_at = models.DateField(auto_now=True)
    
    Views_count = models.PositiveIntegerField(default=0)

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
    Image = models.ImageField(upload_to='Products/')
    Category = models.ForeignKey(ProductCategory, on_delete=models.PROTECT, related_name='products') #models.PROTECT so that if the category associated with this product cannot be deleted as long as a product is still under that category
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.IN_STOCK)
    
    pricing_type = models.CharField(max_length=30, choices=Pricing_type.choices, default=Pricing_type.RETAIL)
    Retail_price = models.IntegerField()
    Wholesale_price = models.IntegerField()
    
    seller = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    shop = models.ForeignKey()
    
    Created_at = models.DateTimeField(auto_now_add=True)
    Updated_at = models.DateTimeField(auto_now=True)
    
    Views_count = models.PositiveIntegerField(default=0)