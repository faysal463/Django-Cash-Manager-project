from django.shortcuts import render,redirect
from cashManagerApp.models import*
from cashManagerApp.forms import*
from django.db.models import Sum
from django.contrib.auth import login,logout
from django.contrib.auth.decorators import login_required

# Create your views here.
def Register_page(request):
    if request.method=="POST":
        form_data=RegisterForm(request.POST)
        if form_data.is_valid():
            form_data.save()
            return redirect('Login_page')
    
    form_data=RegisterForm()
    context={
        'form_data':form_data,
        'form_title':'Register Your account',
        'form_btn':'Register'
    }
    
    return render(request,'master/base-form.html',context)

def Login_page(request):
    if request.method=="POST":
        form_data=LoginForm(request,request.POST)
        if form_data.is_valid():
            user=form_data.get_user()
            login(request,user)
            return redirect('home_page')
            
    
    form_data=LoginForm()
    context={
        'form_data':form_data,
        'form_title':'Login Your account',
        'form_btn':'Login'
    }
    return render(request,'master/base-form.html',context)

def logout_page(request):
    logout(request)
    return redirect('Login_page')


@login_required
def home_page(request):
    cash_data=AddCashModel.objects.filter(user=request.user)
    expense_data=ExpenseModel.objects.filter(user=request.user)
    total_income=cash_data.aggregate(
        total=Sum('amount')
    )['total'] or 0
    
    total_expense=expense_data.aggregate(
        total=Sum('amount')
    )['total'] or 0

    current_balance=total_income-total_expense
    
    context={
        'total_income':total_income,
        'total_expense':total_expense,
        'current_balance':current_balance,
        'cash_data':cash_data,
        'expense_data':expense_data
    }
    
    return render(request,'home.html',context)

@login_required
def cash_list(request):
    cash_data=AddCashModel.objects.filter(user=request.user)
        
    context={
        'cash_data':cash_data
    }
    return render(request,'cash-list.html',context)

@login_required
def addCash_page(request):
    if request.method=="POST":
        form_data=AddCashForm(request.POST)
        if form_data.is_valid():
            data=form_data.save(commit=False)
            data.user=request.user
            data.save()
            return redirect('cash_list')
    
    form_data=AddCashForm()
    context={
        'form_data':form_data,
        'form_title':'Add Cash info',
        'form_btn':'Add'
    }
    
    
    return render(request,'master/base-form.html',context)


@login_required
def UpdateCash_page(request,id):
    cash_data=AddCashModel.objects.get(id=id)

    if request.method=="POST":
        form_data=AddCashForm(request.POST,instance=cash_data)
        if form_data.is_valid():
            data=form_data.save(commit=False)
            data.user=request.user
            data.save()
            return redirect('cash_list')
    
    form_data=AddCashForm(instance=cash_data)
    context={
        'form_data':form_data,
        'form_title':'Update Cash info',
        'form_btn':'Update'
    }
    
    
    return render(request,'master/base-form.html',context)

def delete_Cash(request,id):
        cash_data=AddCashModel.objects.get(id=id)
        cash_data.delete()
        return redirect('cash_list')


@login_required
def expense_list(request):
    expense_data=ExpenseModel.objects.filter(user=request.user)
        
    context={
        'expense_data':expense_data
    }
    return render(request,'expense-list.html',context)



@login_required
def addExpense_page(request):
    if request.method=="POST":
        form_data=ExpenseForm(request.POST)
        if form_data.is_valid():
            data=form_data.save(commit=False)
            data.user=request.user
            data.save()
            return redirect('expense_list')
    
    form_data=ExpenseForm()
    context={
        'form_data':form_data,
        'form_title':'Add Expense info',
        'form_btn':'Add'
    }
    
    
    return render(request,'master/base-form.html',context)


@login_required
def UpdateExpense_page(request,id):
    expense_data=ExpenseModel.objects.get(id=id)

    if request.method=="POST":
        form_data=ExpenseForm(request.POST,instance=expense_data)
        if form_data.is_valid():
            data=form_data.save(commit=False)
            data.user=request.user
            data.save()
            return redirect('expense_list')
    
    form_data=ExpenseForm(instance=expense_data)
    context={
        'form_data':form_data,
        'form_title':'Update Cash info',
        'form_btn':'Update'
    }
    
    
    return render(request,'master/base-form.html',context)


def delete_expense(request,id):
        expense_data=ExpenseModel.objects.get(id=id)
        expense_data.delete()
        return redirect('expense_list')
