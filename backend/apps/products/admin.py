from django.contrib import admin
from .models import Product, StockTransaction, Customer


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'name',
        'sku',
        'color',
        'buy_price',
        'sell_price',
        'current_stock',
    )


@admin.register(StockTransaction)
class StockTransactionAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'product',
        'transaction_type',
        'quantity',
        'created_at',
    )

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'name',
        'mobile',
        'gst_number',
        'city',
        'state',
    )    
  