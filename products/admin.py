from django.contrib import admin
from .models import Category, Product


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'company', 'created_at']
    list_filter = ['company', 'created_at']
    search_fields = ['name', 'description']


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['product_name', 'product_code', 'company', 'category', 'current_quantity', 'selling_price', 'is_active']
    list_filter = ['company', 'category', 'is_active', 'created_at']
    search_fields = ['product_name', 'product_code', 'description']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('company', 'product_code', 'product_name', 'description', 'category', 'unit')
        }),
        ('Pricing', {
            'fields': ('purchase_price', 'selling_price', 'mrp', 'discount')
        }),
        ('Inventory', {
            'fields': ('current_quantity', 'minimum_quantity', 'buffer_quantity', 'maximum_quantity')
        }),
        ('Status', {
            'fields': ('is_active', 'created_at', 'updated_at')
        }),
    )
