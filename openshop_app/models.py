import uuid
from django.db import models

class Product(models.Model):
    id = models.UUIDField(
        primary_key=True, 
        unique=True,
        default=uuid.uuid4, 
        editable=False
    )
    name = models.CharField(max_length=255)
    sku = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)
    shop = models.CharField(max_length=255)
    location = models.CharField(max_length=255)
    
    price = models.DecimalField(max_digits=12, decimal_places=2)
    discount = models.IntegerField(default=0)
    
    category = models.CharField(max_length=100)
    stock = models.PositiveIntegerField(default=0)
    is_available = models.BooleanField(default=True)
    picture = models.URLField(max_length=500, blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

