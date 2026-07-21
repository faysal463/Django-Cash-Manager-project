from django.urls import path
from cashManagerApp.views import*

urlpatterns = [
    path('',Register_page,name='Register_page'),
    path('login/',Login_page,name='Login_page'),
    path('login/',logout_page,name='logout'),
    path('home/',home_page,name='home_page'),
    
    
    path('cashList/',cash_list,name='cash_list'),
    path('add-cash/',addCash_page,name='addCash_page'),
    path('update-cash/<str:id>/',UpdateCash_page,name='update_cash'),
    path('delete-cash/<str:id>/',delete_Cash,name='deleteCash'),

    

    path('expense/',expense_list,name='expense_list'),
    path('add-expense/',addExpense_page,name='addExpense_page'),
    path('update-expense/<str:id>/',UpdateExpense_page,name='UpdateExpense_page'),
    path('delete-expense/<str:id>/',delete_expense,name='delete_expense'),


    
    
    
]
