from django.db import models
from Order.models import Order
from USERS.models import CustomUser

class payment(models.Model):

    PAYMENT_METHODS=[
        ('mpesa','mpesa'),
        ('credit_card','credit_card'),
        ('paypal','paypal'),
        ('bank_transfer','bank_transfer'),
        ('cash','cash_on_delivery'),
    ]

    PAYMENT_STATUS=[
        ("Pending",'Pending'),('Completed','Completed'),('Failed','Failed'),('Refunded','Refunded')
    ]
    payment_id = models.AutoField(primary_key=True)
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='payments')
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='payments')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_date = models.DateTimeField(auto_now_add=True)
    payment_method = models.CharField(max_length=50 ,choices=PAYMENT_METHODS)
    status = models.CharField(max_length=50,choices=PAYMENT_STATUS, default='Pending')

    def __str__(self):
        return f"Payment {self.payment_id} for Order {self.order.order_id}"


# Create your models here.
