from django.contrib.auth import authenticate,login as auth_login
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db import IntegrityError
from django.db.models import Sum
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from .models import Expense


# Create your views here.
def signup(request):
   if(request.method == 'POST'):
       username = request.POST.get('username')
       email = request.POST.get('email')
       password = request.POST.get('password')
       confirm_password = request.POST.get('confirm-password')

       # empty username and password validation
       if not username or not password or not email:
           return render(request, 'expenses/signup.html', {
               'error': 'Username,email and password are required'
           })

       #when passwords are not matched
       if (password != confirm_password):
           return render(request,
                         'expenses/signup.html',
                         {'error': 'password is not matched'}
                         )

       #run database here
       try:
               User.objects.create_user(
                   username=username,
                   email=email,
                   password=password
               )
               return redirect('login')
       except IntegrityError:
           return render(request,'expenses/signup.html',{'error':'username must be unique'})


   return render(request,'expenses/signup.html')




def login(request):
    if(request.method == 'POST'):
        username = request.POST.get('username')
        password = request.POST.get('password')

        #empty username and password
        if(not username or not password):
            return render(request,
                      'expenses/login.html',
                      {'error':'username and password are required'})
        user = authenticate(request,username=username,password=password)
        if(user is not None):
            auth_login(request,user)
            return redirect('listExpense')
        else:
            return render(request,'expenses/login.html',{'error':'invalid username or password'})

    return render(request,'expenses/login.html')

@login_required(login_url='login')
def createExpense(request):
    if(request.method == 'POST'):
        amount = request.POST.get('amount')
        category =request.POST.get('category')
        date = request.POST.get('date')

        Expense.objects.create(
            user = request.user,
            amount = amount,
            category = category,
            date = date
        )
        return redirect('listExpense')
    return render(request,'expenses/createExpense.html')


@login_required(login_url='login')
def listExpense(request):
    allExpenses = Expense.objects.filter(user=request.user).order_by('-date')

    category = request.GET.get('category')
    start_date = request.GET.get('startDate')
    end_date = request.GET.get('endDate')

    if (start_date and end_date and category):
        allExpenses = Expense.objects.filter(
            user=request.user,
            category=category,
            date__range=[start_date, end_date]
        )
    if start_date and end_date:
        allExpenses = allExpenses.filter(date__range=[start_date, end_date])

    elif start_date:
        allExpenses = allExpenses.filter(date__gte=start_date)

    elif end_date:
        allExpenses = allExpenses.filter(date__lte=end_date)

    if(category):
        allExpenses = Expense.objects.filter(
            user=request.user,
            category = category
        )


    return render(request,
                  'expenses/listExpense.html',
                  {'allExpenses':allExpenses}
                  )

@login_required(login_url='login')
def updateExpense(request,pk):
    expense = get_object_or_404(Expense,user=request.user,id=pk)

    if(request.method == 'POST'):
        expense.amount = request.POST.get('amount')
        expense.category = request.POST.get('category')
        expense.date = request.POST.get('date')
        expense.save()

        return redirect('listExpense')
    return render(request,'expenses/updateExpense.html',{'expense':expense})


@login_required(login_url='login')
def deleteExpense(request,pk):
    expense = get_object_or_404(Expense,user=request.user,id=pk)
    if(request.method == 'POST'):
        expense.delete()
        return redirect('listExpense')
    return render(request,'expenses/deleteExpense.html',{'expense':expense})


@login_required(login_url='login')
def totalMonthlyExpense(request):
    month_value = request.GET.get('month')
    if month_value:
        year,month = month_value.split('-')
        total = Expense.objects.filter(
            user=request.user,
            date__year = int(year),
            date__month = int(month),

        ).aggregate(Sum("amount"))["amount__sum"] or 0
        return render(request,'expenses/home.html',{'total':total})

    return render(request,'expenses/home.html')

@login_required(login_url='login')
def pagePagination(request):
    allExpenses = Expense.objects.all().order_by('-date')

    page_number = request.GET.get('page',1)
    paginator = Paginator(allExpenses,3)

    expenses = paginator.get_page(page_number)

    return render(request,
                  'expenses/paginator.html',
                  {'expenses': expenses}
                  )
