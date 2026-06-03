from django.db import models

class Customer(models.Model):
    name = models.CharField(max_length=100)
    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    account_number = models.CharField(max_length=12, unique=True, blank=True, null=True) # Introducing new field

class Account(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    balance = models.DecimalField(max_digits=10, decimal_places=2)

class Transaction(models.Model):
    account = models.ForeignKey(Account, on_delete=models.CASCADE)
    amount = models.FloatField()
    transaction_type = models.CharField(max_length=10)
    created_at = models.DateTimeField(auto_now_add=True)