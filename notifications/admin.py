from django.contrib import admin
from .models import Notification


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ['product', 'company', 'notification_type', 'is_read', 'created_at']
    list_filter = ['company', 'notification_type', 'is_read', 'created_at']
    search_fields = ['product__product_name', 'message']
    readonly_fields = ['created_at']
