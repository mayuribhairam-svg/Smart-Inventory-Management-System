from django.contrib import admin
from .models import Company


@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ['name', 'owner', 'email', 'phone', 'industry', 'created_at']
    list_filter = ['industry', 'created_at']
    search_fields = ['name', 'email', 'owner__username']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('owner', 'name', 'email', 'phone', 'industry')
        }),
        ('Address', {
            'fields': ('address', 'city', 'state', 'country', 'tax_number')
        }),
        ('Inventory Settings', {
            'fields': ('default_minimum_stock', 'default_buffer_stock', 'allow_negative_stock')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at')
        }),
    )
