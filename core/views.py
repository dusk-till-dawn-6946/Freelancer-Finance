from django.http import JsonResponse, HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from .models import Client, Invoice, Expense, ExpenseCategory
from .forms import InvoiceForm, ExpenseForm, ExpenseCategoryForm, ClientForm
from . import choices


# Invoice End-Points Region

def add_client_popup(request):
    form = ClientForm()
    if request.method == 'POST':
        form = ClientForm(request.POST)
        if form.is_valid():
            client = form.save()
            return HttpResponse(
                f'<script>'
                f'opener.dismissAddClientPopup({client.id}, "{client.name}");'
                f' window.close();'
                f'</script>'
            )
    return render(
        request,
        'core/add_client_popup.html',
        {'form': form}
    )


def invoice_list_by_client(request, client_id):
    client = get_object_or_404(Client, pk=client_id)
    invoices = Invoice.objects.filter(client=client).order_by('-created_at')
    total_amount = sum(invoice.amount for invoice in invoices)
    return render(
        request,
        'core/invoice_list.html',
        {
            'invoices': invoices,
            'total_amount': total_amount,
            'filtered_client': client,
            'invoice_status': choices.INVOICE_STATUS
        }
    )


def invoice_list(request):
    invoices = Invoice.objects.all().order_by('-created_at')
    total_amount = sum(invoice.amount for invoice in invoices)
    return render(
        request,
        'core/invoice_list.html',
        {
            'invoices': invoices,
            'total_amount': total_amount,
            'invoice_status': choices.INVOICE_STATUS
        }
    )


def create_invoice(request):
    form = InvoiceForm()
    if request.method == 'POST':
        form = InvoiceForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('core:invoice_list')

    return render(
        request,
        'core/create_invoice.html',
        {'form': form}
    )


# Expense End-Point Region
def expense_list(request):
    expenses = Expense.objects.all().order_by('-date')
    total_amount = sum(expenses.amount for expenses in expenses)
    return render(
        request,
        'core/expense_list.html',
        {
            'expenses': expenses,
            'total_amount': total_amount
        }
    )


def create_expense(request):
    form = ExpenseForm()
    if request.method == 'POST':
        form = ExpenseForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('core:expense_list')

    return render(
        request,
        'core/create_expense.html',
        {'form': form}
    )


def expense_list_by_category(request, category_id):
    category = get_object_or_404(ExpenseCategory, pk=category_id)
    expenses = Expense.objects.filter(category=category).order_by('-date')
    total_amount = sum(expenses.amount for expenses in expenses)
    return render(
        request,
        'core/expense_list.html',
        {
            'expenses': expenses,
            'filtered_category': category,
            'total_amount': total_amount
        }
    )


def add_expense_category_popup(request):
    form = ExpenseCategoryForm()
    if request.method == 'POST':
        form = ExpenseCategoryForm(request.POST)
        if form.is_valid():
            category = form.save()
            return HttpResponse(
                f'<script>'
                f'opener.dismissAddCategoryPopup({category.id}, "{category.name}");'
                f' window.close();'
                f'</script>'
            )
    return render(
        request,
        'core/add_expense_category_popup.html',
        {'form': form}
    )
