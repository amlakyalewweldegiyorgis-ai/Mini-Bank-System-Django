from django.db import models, transaction
from django.core.exceptions import ValidationError
from decimal import Decimal

class Customer(models.Model):
    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    account_number = models.CharField(max_length=12, unique=True, blank=True, null=True) # Introducing new field

class Account(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    balance = models.DecimalField(max_digits=10, decimal_places=2)

class Transaction(models.Model):
    TRANSACTION_DEPOSIT = 'D'
    TRANSACTION_WITHDRAW = 'W'
    TRANSACTION_TRANSFER = 'T'

    TRANSACTION_CHOICES = [
        (TRANSACTION_DEPOSIT, 'DEPOSIT'),
        (TRANSACTION_WITHDRAW, 'WITHDRAW'),
        (TRANSACTION_TRANSFER, 'TRANSFER')
    ]

    account = models.ForeignKey(Account, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    transaction_type = models.CharField(max_length=1, choices=TRANSACTION_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)
    transfer_account = models.ForeignKey(Account, on_delete=models.CASCADE, null=True, blank=True, related_name='transfered_accounts')

    @classmethod
    def make_deposit(cls, account, amount):
        if amount < 0:
            raise ValidationError('Amount can not be negative. ')
        

        with transaction.atomic():
            locked_account = Account.objects.select_for_update().get(pk=account.pk)
            
            locked_account.balance += amount
            locked_account.save()

            return cls.objects.create(
                account=account,
                amount=amount, 
                transaction_type=cls.TRANSACTION_DEPOSIT
            )
    
    @classmethod
    def make_withdraw(cls, account, amount):
        if amount < 0:
            raise ValidationError('Amount can not be negative.')


        with transaction.atomic():
            locked_account = Account.objects.select_for_update().get(pk=account.pk)

            if locked_account.balance < amount:
                raise ValidationError('Account balance is not sufficient.')
            locked_account.balance -= amount
            locked_account.save()

            return cls.objects.create(
                account=account,
                amount=amount,
                transaction_type=cls.TRANSACTION_WITHDRAW
            )

    @classmethod
    def make_transfer(cls, sender_account, reciever_account, amount):
        if amount < 0:
            raise ValidationError('Amount can not be negative.')


        with transaction.atomic():
            locked_sender_account = Account.objects.select_for_update().get(pk=sender_account.pk)
            locked_reciever_account = Account.objects.select_for_update().get(pk=reciever_account.pk)

            if locked_sender_account.balance < amount:
                raise ValidationError('Account balance is not sufficient to transfer.')
            if locked_sender_account == locked_reciever_account:
                raise ValidationError('Can not transfer to the same account.')

            locked_sender_account.balance -= amount
            locked_sender_account.save()

            locked_reciever_account.balance += amount
            locked_reciever_account.save()

            return cls.objects.create(
                account=sender_account,
                amount=amount,
                transaction_type=cls.TRANSACTION_TRANSFER,
                transfer_account=locked_reciever_account
            )