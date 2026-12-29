from django.contrib import admin
from .models import InventoryTransaction


@admin.register(InventoryTransaction)
class InventoryTransactionAdmin(admin.ModelAdmin):
    list_display = ['product', 'company', 'transaction_type', 'quantity', 'reference', 'created_at']
    list_filter = ['company', 'transaction_type', 'created_at']
    search_fields = ['product__product_name', 'reference']
    readonly_fields = ['created_at']
    date_hierarchy = 'created_at'
