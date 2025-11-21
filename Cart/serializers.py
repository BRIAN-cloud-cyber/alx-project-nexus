from rest_framework import serializers
from .models import Add_to_Cart

class Add_to_CartSerializer(serializers.ModelSerializer):

    product_name=serializers.CharField(source='product.name',read_only=True)
    product_price=serializers.SerializerMethodField()
    total_price=serializers.SerializerMethodField()

    class Meta:
        model=Add_to_Cart
        fields=['product_name','product_price','quantity','total_price','added_at']
        read_only=['added_at']

    def get_roduct_price(self,obj):  # gets price tag
        return obj.product.price

    def get_total_price(self,obj): 
        return obj.total_price
    
        