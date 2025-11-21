from rest_framework import serializers
from django.contrib.auth import authenticate
from .models import Category,Product

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model=Category
        fields=['category_id','name']

class ProductSerializer(serializers.ModelSerializer):
    category=CategorySerializer(read_only=True)
    category_id=serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        source='category',write_only=True
    )
    class Meta:
        model=Product
        fields=['product_id','name','description','price','category','category_id','created_at','updated_at']
        
    def  validate_price(self,value):
        if value <=0:
            return serializers.ValidationError('Price must be greater than 0')
        return value 