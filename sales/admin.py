from django.contrib import admin
from .models import Sale


@admin.register(Sale)
class SaleAdmin(admin.ModelAdmin):
    list_display = ['product', 'company', 'quantity', 'selling_price', 'customer', 'sale_date', 'created_at']
    list_filter = ['company', 'sale_date', 'created_at']
    search_fields = ['product__product_name', 'customer', 'invoice_number']
    readonly_fields = ['created_at', 'updated_at']
    date_hierarchy = 'sale_date'
