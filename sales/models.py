from django.db import models
from django.contrib.auth.models import User
from django.db import transaction
from django.core.exceptions import ValidationError
from companies.models import Company
from products.models import Product


class Sale(models.Model):
    """Sales/Stock Out model"""
    
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='sales')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='sales')
    quantity = models.PositiveIntegerField()
    selling_price = models.DecimalField(max_digits=10, decimal_places=2)
    customer = models.CharField(max_length=200, blank=True)
    invoice_number = models.CharField(max_length=100, blank=True)
    sale_date = models.DateField()
    discount = models.DecimalField(max_digits=5, decimal_places=2, default=0.00)
    notes = models.TextField(blank=True)
    
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='sales')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-sale_date', '-created_at']
        indexes = [
            models.Index(fields=['company', '-sale_date']),
        ]
    
    def __str__(self):
        return f"Sale - {self.product.product_name} ({self.quantity})"
    
    def get_total_amount(self):
        base_amount = self.quantity * self.selling_price
        if self.discount > 0:
            discount_amount = (base_amount * self.discount) / 100
            return base_amount - discount_amount
        return base_amount
    
    def clean(self):
        """Validate stock availability"""
        if self.product and self.quantity:
            if self.product.current_quantity < self.quantity:
                if not self.company.allow_negative_stock:
                    raise ValidationError(
                        f'Insufficient stock. Available: {self.product.current_quantity}, '
                        f'Required: {self.quantity}'
                    )
    
    def save(self, *args, **kwargs):
        is_new = self.pk is None
        
        # Validate before saving
        self.clean()
        
        with transaction.atomic():
            super().save(*args, **kwargs)
            
            if is_new:
                # Update product stock
                self.product.current_quantity -= self.quantity
                self.product.save(update_fields=['current_quantity', 'updated_at'])
                
                # Create inventory transaction
                from inventory.models import InventoryTransaction
                InventoryTransaction.objects.create(
                    company=self.company,
                    product=self.product,
                    transaction_type='SALE',
                    quantity=self.quantity,
                    reference=self.invoice_number,
                    notes=f"Sale to {self.customer}" if self.customer else "Sale",
                    created_by=self.created_by
                )
