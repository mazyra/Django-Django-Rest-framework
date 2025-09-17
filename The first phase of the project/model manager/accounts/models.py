from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    class Gender(models.TextChoices):
        MALE = 'M' , 'Male'
        FEMALE = 'F' , 'Female'
    address = models.TextField(max_length=300 , blank=True , null=True)
    age = models.PositiveSmallIntegerField(blank=True , null=True)
    description = models.TextField(max_length=500 , blank=True , null=True)
    gender = models.CharField(max_length=1 , choices=Gender.choices , blank=True , null=True)
    phone = models.CharField(max_length=15 , blank=True , null=True)
