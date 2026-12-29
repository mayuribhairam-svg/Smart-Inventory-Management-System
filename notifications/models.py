from django.db import models
from django.contrib.auth.models import User
from companies.models import Company
from products.models import Product


class Notification(models.Model):
    """Inventory notifications for low stock, out of stock, etc."""
    
    NOTIFICATION_TYPES = [
        ('low_stock', 'Low Stock'),
        ('critical_stock', 'Critical Stock'),
        ('out_of_stock', 'Out of Stock'),
        ('overstock', 'Overstock'),
        ('stockout_prediction', 'Stockout Prediction'),
    ]
    
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='notifications')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='notifications')
    notification_type = models.CharField(max_length=30, choices=NOTIFICATION_TYPES)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['company', 'is_read', '-created_at']),
        ]
    
    def __str__(self):
        return f"{self.notification_type} - {self.product.product_name}"
