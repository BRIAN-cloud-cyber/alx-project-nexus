from django.db import models
from django.contrib.auth.models import AbstractUser 

# Create your models here.
class CustomUser(AbstractUser):
    email = models.EmailField(unique=True)
    is_seller = models.BooleanField(default=False)  
    date_joined = models.DateTimeField(auto_now_add=True)   

     
    REQUIRED_FIELDS = ['email']

    def __str__(self):
        return self.email