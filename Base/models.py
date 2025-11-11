from django.db import models
from django.utils import timezone

# Create your models here.
class Contact(models.Model):
    name=models.CharField(max_length=40)
    email=models.EmailField(max_length=40)
    number=models.CharField(max_length=14)
    content=models.TextField(max_length=600)

    def __str__(self):
        return self.name
class EmailOTP(models.Model):
    email =models.EmailField(unique=True)
    otp = models.CharField(max_length=6)
    created_at=models.DateTimeField(default=timezone.now)
    def __str__(self):
        return self.email
