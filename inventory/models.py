from django.db import models
from django.contrib.auth.models import User
from companies.models import Company
from products.models import Product


class InventoryTransaction(models.Model):
    """Track all inventory movements"""
    
    TRANSACTION_TYPES = [
        ('PURCHASE', 'Purchase'),
        ('SALE', 'Sale'),
        ('RETURN', 'Return'),
        ('ADJUSTMENT_IN', 'Adjustment In'),
        ('ADJUSTMENT_OUT', 'Adjustment Out'),
    ]
    
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='inventory_transactions')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='transactions')
    transaction_type = models.CharField(max_length=20, choices=TRANSACTION_TYPES)
    quantity = models.IntegerField()
    reference = models.CharField(max_length=100, blank=True, help_text='Invoice number or reference')
    notes = models.TextField(blank=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='inventory_transactions')
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['company', 'product', '-created_at']),
        ]
    
    def __str__(self):
        return f"{self.transaction_type} - {self.product.product_name} ({self.quantity})"