from django.db import models
from django.contrib.auth.models import User


class Company(models.Model):
    """Company/Business model - main tenant for multi-tenancy"""
    
    INDUSTRY_CHOICES = [
        ('retail', 'Retail'),
        ('manufacturing', 'Manufacturing'),
        ('wholesale', 'Wholesale'),
        ('ecommerce', 'E-commerce'),
        ('distribution', 'Distribution'),
        ('pharmacy', 'Pharmacy'),
        ('electronics', 'Electronics'),
        ('grocery', 'Grocery'),
        ('other', 'Other'),
    ]
    
    owner = models.OneToOneField(User, on_delete=models.CASCADE, related_name='company')
    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    address = models.TextField()
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    country = models.CharField(max_length=100, default='India')
    tax_number = models.CharField(max_length=50, blank=True, verbose_name='GST/VAT Number')
    industry = models.CharField(max_length=50, choices=INDUSTRY_CHOICES, default='other')
    logo = models.ImageField(upload_to='company_logos/', blank=True, null=True)
    
    # Inventory Settings
    default_minimum_stock = models.PositiveIntegerField(default=10)
    default_buffer_stock = models.PositiveIntegerField(default=20)
    allow_negative_stock = models.BooleanField(default=False)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name_plural = 'Companies'
        ordering = ['-created_at']
    
    def __str__(self):
        return self.name
