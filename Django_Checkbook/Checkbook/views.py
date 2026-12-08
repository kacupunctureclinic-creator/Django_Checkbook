from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from .forms import AccountForm, TransactionForm
from .models import Account, Transaction


# 홈 페이지: 계좌 선택 드롭다운 및 신규 계좌 생성 링크
def home(request):
    form = TransactionForm(data=request.POST or None)
    if request.method == 'POST':
        pk = request.POST['account']
        return balance(request, pk)
    content = {'form': form}
    return render(request, 'checkbook/index.html', content)


# 계좌 생성 페이지
def create_account(request):
    form = AccountForm(data=request.POST or None)
    if request.method == 'POST':
        if form.is_valid():
            form.save()
            return redirect('index')
    content = {'form': form}
    return render(request, 'checkbook/CreateNewAccount.html', content)


# 거래 추가 페이지
def transaction(request):
    form = TransactionForm(data=request.POST or None)
    if request.method == 'POST':
        if form.is_valid():
            form.save()
            pk = request.POST['account']
            return balance(request, pk)
    content = {'form': form}
    return render(request, 'checkbook/AddTransaction.html', content)


# 잔액 조회 및 거래 내역 테이블 페이지
def balance(request, pk):
    account = get_object_or_404(Account, pk=pk)
    transactions = Transaction.Transactions.filter(account=pk)
    current_total = account.initial_deposit
    table_contents = {}

    for item in transactions:
        if item.type == 'Deposit':
            current_total += item.amount
            table_contents[item] = current_total
        elif item.type == 'Withdrawal':
            current_total -= item.amount
            table_contents[item] = current_total

    content = {
        'account': account,
        'table_contents': table_contents,
        'balance': current_total
    }
    return render(request, 'checkbook/BalanceSheet.html', content)