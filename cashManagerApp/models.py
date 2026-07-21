from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.


class User(AbstractUser):
    def __str__(self):
        return f'{self.username}'

class AddCashModel(models.Model):
    
    user=models.ForeignKey(User,related_name='user_cash',on_delete=models.CASCADE)
    source=models.CharField(max_length=200,null=True)    
    datetime=models.DateTimeField(null=True)
    amount=models.FloatField(null=True)
    description=models.TextField(null=True)
    
    def __str__(self):
        return f'{self.user}'
    

class ExpenseModel(models.Model):
    user=models.ForeignKey(User,related_name='user_expense',on_delete=models.CASCADE)
    description=models.TextField(null=True)
    amount=models.FloatField(null=True)
    datetime=models.DateTimeField(null=True)
    
    def __str__(self):
        return f'{self.user}'
   
        