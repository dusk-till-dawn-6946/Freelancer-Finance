from django.urls import path
from . import views


app_name = 'core'
urlpatterns = [
    path('invoices/', views.invoice_list, name='invoice_list'),
    path('invloces/client/<int:client_id>', views.invoice_list_by_client, name='invoice_list_by_client'),
    path('invoices/new/', views.create_invoice, name='create_invoice'),
    path('add-client/', views.add_client_popup, name='add_client_popup'),
    path('expenses/', views.expense_list, name='expense_list'),
    path('expenses/category/<int:category_id>/', views.expense_list_by_category, name='expense_by_category'),
    path('expenses/new/', views.create_expense, name='create_expense'),
    path('add-category/', views.add_expense_category_popup, name='add_expense_category_popup'),
]

