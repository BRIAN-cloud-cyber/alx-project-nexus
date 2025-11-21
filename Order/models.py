from django.db import models
from USERS.models import CustomUser
from Products.models import Product

# Create your models here.
class Order(models.Model):

    STATUS_CHOICES=[
        ('Pending','Pending'),
        ('Processing','Processing'),
        
        ('Delivered','Delivered'),
        ('Cancelled','Cancelled'),]
    order_id = models.AutoField(primary_key=True)
    user = models.ForeignKey('USERS.CustomUser', on_delete=models.CASCADE, related_name='orders')
    product = models.ForeignKey('Products.Product', on_delete=models.CASCADE, related_name='orders')
    quantity = models.IntegerField()
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    order_date = models.DateTimeField(auto_now_add=True)            
    status = models.CharField(max_length=50, default='Pending',choices=STATUS_CHOICES)

    def __str__(self):
        return f"order {self.order_id} by {self.user.username}"
    
    @property
    def total_price (self):
        return  sum(item.price * item.quantity for item in self.items.all())
    
class OrderItem(models.Model):
    order_item_id = models.AutoField(primary_key=True)
    product = models.ForeignKey('Products.Product', on_delete=models.CASCADE)
    order = models.ForeignKey('Order.Order', on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def save(self, *args, **kwargs):

        # Automatically set price if not provided
        if not self.price:
            self.price = self.product.price 
            super().save(*args, **kwargs)
            
    def __str__(self):
        return f"OrderItem: {self.product.name} (x{self.quantity})" 