from django.db import models

# Create your models here.
from django.db import models


# Model for managing bank accounts
class Account(models.Model):
    first_name = models.CharField(max_length=50, default="", blank=True, null=False)
    last_name = models.CharField(max_length=50, default="", blank=True, null=False)
    initial_deposit = models.DecimalField(max_digits=15, decimal_places=2, default=0.00)

    # Model Manager
    Accounts = models.Manager()

    # Admin display string: "First Name Last Name"
    def __str__(self):
        return f"{self.first_name} {self.last_name}"


# Choices tuple for transaction type
TransactionTypes = [
    ('Deposit', 'Deposit'),
    ('Withdrawal', 'Withdrawal'),
]


# Model for recording transactions applied to an account
class Transaction(models.Model):
    date = models.DateField()
    type = models.CharField(max_length=15, choices=TransactionTypes)
    amount = models.DecimalField(max_digits=15, decimal_places=2)
    description = models.CharField(max_length=100)
    account = models.ForeignKey(Account, on_delete=models.CASCADE)

    # Model Manager
    Transactions = models.Manager()