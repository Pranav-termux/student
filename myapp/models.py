from django.db import models

class Student(models.Model):
    STATUS_CHOICES = [
        ('active', 'Active'),
        ('inactive', 'Inactive'),
    ]
    id = models.AutoField(primary_key=True, unique=True)
    name = models.CharField(blank=False, max_length=255)
    mail = models.EmailField(blank=False, max_length=255,unique=True)
    num = models.CharField(blank=False, max_length=255)
    dob = models.DateField(blank=False, max_length=255)
    course = models.CharField(blank=False, max_length=255)
    status = models.CharField(blank=False, max_length=255 , choices=STATUS_CHOICES, default='active')
    created_at = models.DateTimeField(auto_now_add=True)
    profile_pic = models.ImageField(upload_to="User profile", blank=True, null=True)
    def __str__(self):
        return self.name

# Create your models here.
