from django.urls import path
from .views import signup, login, createExpense, listExpense, updateExpense, deleteExpense, totalMonthlyExpense, \
    pagePagination

urlpatterns = [
    path('signup/',signup, name='signup' ),
    path('login/',login,name='login'),
    path('create/',createExpense,name='createExpense'),
    path('list/',listExpense,name='listExpense'),
    path('update/<int:pk>/',updateExpense,name='updateExpense'),
    path('delete/<int:pk>',deleteExpense,name='deleteExpense'),
    path('',totalMonthlyExpense,name='totalMonthlyExpense'),
    path('pagination/',pagePagination,name='pagePagination')
]
