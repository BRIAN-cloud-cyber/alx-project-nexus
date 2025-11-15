from rest_framework import serializers
from .models import Order, OrderItem    

class OrderItemSerializer(serializers.ModelSerializer):
    product_name=serializers.CharField(source='product.name', read_only=True)
    class Meta:
        model = OrderItem
        fields = ['order_item_id', 'product', 'quantity', 'price', 'product_name']

class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    total_price = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)

    class Meta:
        model = Order
        fields = ['order_id', 'user', 'product', 'quantity', 'total_price', 'order_date', 'status', 'items']
        read_only_fields = ['order_date', 'total_price' ,'user','status']

        def create(self, validated_data):  
            items_data = validated_data.pop('items', [])
            order = Order.objects.create(**validated_data)
            for item_data in items_data:
                OrderItem.objects.create(order=order, **item_data)
                product = item_data['product']
                quantity = item_data['quantity']
                price=item_data['product'].price
            return order