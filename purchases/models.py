from django.db import models
from django.contrib.auth.models import User
from django.db import transaction
from companies.models import Company
from products.models import Product


class Purchase(models.Model):
    """Purchase/Stock In model"""
    
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='purchases')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='purchases')
    quantity = models.PositiveIntegerField()
    purchase_price = models.DecimalField(max_digits=10, decimal_places=2)
    supplier = models.CharField(max_length=200, blank=True)
    invoice_number = models.CharField(max_length=100, blank=True)
    purchase_date = models.DateField()
    notes = models.TextField(blank=True)
    
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='purchases')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-purchase_date', '-created_at']
        indexes = [
            models.Index(fields=['company', '-purchase_date']),
        ]
    
    def __str__(self):
        return f"Purchase - {self.product.product_name} ({self.quantity})"
    
    def get_total_amount(self):
        return self.quantity * self.purchase_price
    
    def save(self, *args, **kwargs):
        is_new = self.pk is None
        
        with transaction.atomic():
            super().save(*args, **kwargs)
            
            if is_new:
                # Update product stock
                self.product.current_quantity += self.quantity
                self.product.save(update_fields=['current_quantity', 'updated_at'])
                
                # Create inventory transaction
                from inventory.models import InventoryTransaction
                InventoryTransaction.objects.create(
                    company=self.company,
                    product=self.product,
                    transaction_type='PURCHASE',
                    quantity=self.quantity,
                    reference=self.invoice_number,
                    notes=f"Purchase from {self.supplier}" if self.supplier else "Purchase",
                    created_by=self.created_by
                )
