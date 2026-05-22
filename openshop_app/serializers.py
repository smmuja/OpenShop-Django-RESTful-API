from rest_framework import serializers
from rest_framework.reverse import reverse
from openshop_app.models import Product

class ProductSerializer(serializers.HyperlinkedModelSerializer):
    
    class Meta:
        model = Product
        fields = [
            'id',
            'name',
            'shop',
            'price',
            'sku',
            'description',
            'location',
            'discount',
            'category',
            'stock',
            'is_available',
            'picture'
        ]