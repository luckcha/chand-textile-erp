from django.contrib import admin
from .models import Purchase, PurchaseItem


@admin.register(Purchase)
class PurchaseAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'invoice_number',
        'supplier',
        'purchase_date',
        'total_amount',
    )


@admin.register(PurchaseItem)
class PurchaseItemAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'purchase',
        'product',
        'quantity',
        'rate',
        'amount',
    )