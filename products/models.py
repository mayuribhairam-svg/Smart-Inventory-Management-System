from django.db import models
from companies.models import Company


class Category(models.Model):
    """Product Category"""
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='categories')
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name_plural = 'Categories'
        ordering = ['name']
        unique_together = ['company', 'name']
    
    def __str__(self):
        return self.name


class Product(models.Model):
    """Product model with pricing and inventory fields"""

    
    UNIT_CHOICES = [
        ('pcs', 'Pieces'),
        ('kg', 'Kilogram'),
        ('ltr', 'Liter'),
        ('mtr', 'Meter'),
        ('set', 'Set'),
        ('pack', 'Pack'),
    ]

    PRODUCT_TYPE_CHOICES = [
        ('RAW', 'Raw Material'),
        ('SEMI', 'Semi-Finished Goods'),
        ('FINISHED', 'Finished Goods'),
    ]

    product_type = models.CharField(
        max_length=20,
        choices=PRODUCT_TYPE_CHOICES,
        default='FINISHED',
        verbose_name='Inventory Type'
    )
    
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='products')
    product_code = models.CharField(max_length=50, verbose_name='SKU', db_index=True)
    product_name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True, related_name='products')
    unit = models.CharField(max_length=20, choices=UNIT_CHOICES, default='pcs')
    
    # Pricing
    purchase_price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    selling_price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    mrp = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, verbose_name='MRP')
    discount = models.DecimalField(max_digits=5, decimal_places=2, default=0.00, help_text='Discount percentage')
    
    # Inventory
    current_quantity = models.IntegerField(default=0)
    minimum_quantity = models.PositiveIntegerField(default=10)
    buffer_quantity = models.PositiveIntegerField(default=20)
    maximum_quantity = models.PositiveIntegerField(default=1000)
    
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        unique_together = ['company', 'product_code']
        indexes = [
            models.Index(fields=['company', 'product_code']),
            models.Index(fields=['company', 'product_name']),
        ]
    
    def __str__(self):
        return f"{self.product_name} ({self.product_code})"
    
    def get_stock_status(self):
        """Calculate stock status"""
        if self.current_quantity <= 0:
            return 'out_of_stock'
        elif self.current_quantity <= self.minimum_quantity:
            return 'critical'
        elif self.current_quantity <= self.buffer_quantity:
            return 'low_stock'
        elif self.current_quantity > self.maximum_quantity:
            return 'overstocked'
        return 'healthy'
    
    def get_stock_percentage(self):
        """Calculate stock percentage based on maximum quantity"""
        if self.maximum_quantity > 0:
            percentage = (self.current_quantity / self.maximum_quantity) * 100
            return min(max(percentage, 0), 100)
        return 0
    
    def get_effective_selling_price(self):
        """Calculate selling price after discount"""
        if self.discount > 0:
            discount_amount = (self.selling_price * self.discount) / 100
            return self.selling_price - discount_amount
        return self.selling_price
    
    def save(self, *args, **kwargs):
        # Auto-generate SKU if not provided
        if not self.product_code:
            last_product = Product.objects.filter(company=self.company).order_by('-id').first()
            if last_product and last_product.product_code.startswith('PROD-'):
                try:
                    last_num = int(last_product.product_code.split('-')[1])
                    self.product_code = f'PROD-{last_num + 1:05d}'
                except:
                    self.product_code = f'PROD-{Product.objects.filter(company=self.company).count() + 1:05d}'
            else:
                self.product_code = f'PROD-{Product.objects.filter(company=self.company).count() + 1:05d}'
        super().save(*args, **kwargs)
