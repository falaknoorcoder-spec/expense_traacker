from django.contrib.auth.models import User
from django.db import models

# Create your models here.

class Expense(models.Model):
    CHOICES =[
        ('Food','Food'),
        ('Travel','Travel'),
        ('Bills','Bills'),
        ('Others','Others')
    ]
    user = models.ForeignKey(User,on_delete=models.CASCADE,related_name='expense')
    amount = models.DecimalField(max_digits=10,decimal_places=2)
    category = models.CharField(max_length=10,choices=CHOICES)
    date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)