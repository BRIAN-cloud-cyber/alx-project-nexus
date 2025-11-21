from rest_framework import serializers
from .models import payment

class paymentSerializer(serializers.ModelSerializer):
    order_id=serializers.IntegerField(source='order.order_id',read_only=True)
    class Meta:
        model=payment
        fields=['id','user','order','order_id','amount','method','status','created_at']
        read_only_fields=['user','status','created_at']