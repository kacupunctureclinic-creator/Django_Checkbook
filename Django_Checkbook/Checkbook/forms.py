from django.forms import ModelForm
from .models import Account, Transaction


# Form for creating a new bank account
class AccountForm(ModelForm):
    class Meta:
        model = Account
        fields = '__all__'


# Form for adding a new transaction
class TransactionForm(ModelForm):
    class Meta:
        model = Transaction
        fields = '__all__'