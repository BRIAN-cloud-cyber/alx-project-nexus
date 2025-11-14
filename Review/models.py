from django.db import models

# Create your models here.
class Review(models.Model): 
    review_id = models.AutoField(primary_key=True)  
    product = models.ForeignKey('Products.Product', on_delete=models.CASCADE)
    user = models.ForeignKey('USERS.CustomUser', on_delete=models.CASCADE)
    rating = models.PositiveSmallIntegerField(choices=[(i, i) for i in range(1, 6)])  # Rating from 1 to 5
    comment = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

class Meta:
    unique_together = ('product', 'user')  # Ensure one review per user per product

    def __str__(self):
        return f'Review by {self.user.username} for {self.product.name}'