from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

class CustomUser(AbstractUser):
    
    status ={
        ('Farmer', 'farmer'),
        ('Buyer', 'buyer'),
    }
    locate = {
        ('NG', 'Nigeria'),
        ('CM', 'Cameroon'),
        ('TD', 'Chad'),
    }
    username = models.CharField(max_length=200, unique=True)
    email = models.EmailField()
    role = models.CharField(max_length=7,choices= status)
    location = models.CharField(max_length=20,choices= locate)
    phone_number = models.CharField(max_length=10)