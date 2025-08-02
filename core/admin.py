from django.contrib import admin
from . import models


@admin.register(models.Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    pass


@admin.register(models.ExpenseCategory)
class ExpenseCategoryAdmin(admin.ModelAdmin):
    pass


@admin.register(models.Expense)
class ExpenseAdmin(admin.ModelAdmin):
    pass
