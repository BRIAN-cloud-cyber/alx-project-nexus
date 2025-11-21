from django.db import models
from USERS.models import CustomUser
from Products.models import Product

class Add_to_Cart(models.Model):
    user=models.ForeignKey(CustomUser,on_delete=models.CASCADE,related_name="cart_items")
    product=models.ForeignKey(Product,on_delete=models.CASCADE)
    quantity=models.PositiveIntegerField(default=1)
    added_at=models.DateTimeField(auto_now_add=True)

    class Meta:
       # Constraints=[UniqueConstraint(fields=['user','product'],name='unique_user_product_Add_to_cart')]
       unique_together = ('user', 'product')    
    @property
    def total_price(self):
        return self.product.price * self.quantity
    
    def __str__(self):
        return (f"{self.product.name} {self.quantity}")

 
