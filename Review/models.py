from django.db import models
from USERS.models import CustomUser
from Products.models import Product 

# Create your models here.
class Review(models.Model): 

    RATING_CHOICES=(
        (1, '1 - Poor'),
        (2, '2 - Fair'),
        (3, '3 - Good'),
        (4, '4 - Very Good'),
        (5, '5 - Excellent'),
    )
    review_id = models.AutoField(primary_key=True)  
    product = models.ForeignKey(Product, on_delete=models.CASCADE,related_name='reviews')
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE ,related_name='reviews')
    rating = models.PositiveSmallIntegerField(choices=RATING_CHOICES)  # Rating from 1 to 5
    comment = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

class Meta:
    unique_together = ('product', 'user')  # Ensure one review per user per product

    def __str__(self):
        return f'Review by {self.user.username} for {self.product.name} for {self.rating} stars'