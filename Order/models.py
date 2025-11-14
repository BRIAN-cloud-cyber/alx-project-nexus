from pyclbr import Class
from django.db import models

import Order

# Create your models here.
class Order(models.Model):
    order_id = models.AutoField(primary_key=True)
    user = models.ForeignKey('USERS.CustomUser', on_delete=models.CASCADE, related_name='orders')
    product = models.ForeignKey('Products.Product', on_delete=models.CASCADE, related_name='orders')
    quantity = models.IntegerField()
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    order_date = models.DateTimeField(auto_now_add=True)            
    status = models.CharField(max_length=50, default='Pending')
    def __str__(self):
        return f"Order {self.order_id} by {self.user.username}"
    
from django.db import models

# Create your models here.
class OrderItem(models.Model):
    order_item_id = models.AutoField(primary_key=True)
    product = models.ForeignKey('Products.Product', on_delete=models.CASCADE)
    order = models.ForeignKey('Order.Order', on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"OrderItem: {self.product.name} (x{self.quantity})" 