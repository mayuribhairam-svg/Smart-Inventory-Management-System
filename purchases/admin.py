from django.contrib import admin
from .models import Purchase


@admin.register(Purchase)
class PurchaseAdmin(admin.ModelAdmin):
    list_display = ['product', 'company', 'quantity', 'purchase_price', 'supplier', 'purchase_date', 'created_at']
    list_filter = ['company', 'purchase_date', 'created_at']
    search_fields = ['product__product_name', 'supplier', 'invoice_number']
    readonly_fields = ['created_at', 'updated_at']
    date_hierarchy = 'purchase_date'
