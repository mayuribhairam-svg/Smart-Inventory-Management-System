"""Inventory Intelligence Service - Business logic for inventory analysis"""
from django.db.models import Sum, F, Q, Count
from django.utils import timezone
from datetime import timedelta
from products.models import Product
from sales.models import Sale


class InventoryIntelligenceService:
    """Service for inventory intelligence and stock analysis"""
    
    def __init__(self, company):
        self.company = company
    
    def get_stock_status(self, product):
        """Get stock status for a product"""
        return product.get_stock_status()
    
    def get_low_stock_products(self):
        """Get products that are low in stock"""
        return Product.objects.filter(
            company=self.company,
            is_active=True,
            current_quantity__lte=F('buffer_quantity'),
            current_quantity__gt=0
        ).order_by('current_quantity')
    
    def get_critical_products(self):
        """Get products in critical stock level"""
        return Product.objects.filter(
            company=self.company,
            is_active=True,
            current_quantity__lte=F('minimum_quantity'),
            current_quantity__gt=0
        ).order_by('current_quantity')
    
    def get_out_of_stock_products(self):
        """Get products that are out of stock"""
        return Product.objects.filter(
            company=self.company,
            is_active=True,
            current_quantity__lte=0
        )
    
    def get_overstock_products(self):
        """Get products that are overstocked"""
        return Product.objects.filter(
            company=self.company,
            is_active=True,
            current_quantity__gt=F('maximum_quantity')
        )
    
    def calculate_sales_velocity(self, product, days=30):
        """Calculate average daily sales for a product"""
        end_date = timezone.now().date()
        start_date = end_date - timedelta(days=days)
        
        total_sold = Sale.objects.filter(
            company=self.company,
            product=product,
            sale_date__gte=start_date,
            sale_date__lte=end_date
        ).aggregate(total=Sum('quantity'))['total'] or 0
        
        if days > 0:
            return round(total_sold / days, 2)
        return 0
    
    def calculate_stock_coverage(self, product):
        """Calculate how many days the current stock will last"""
        velocity = self.calculate_sales_velocity(product, days=30)
        if velocity > 0:
            return round(product.current_quantity / velocity, 1)
        return float('inf')  # No sales, infinite coverage
    
    def calculate_stockout_date(self, product):
        """Estimate when product will run out of stock"""
        velocity = self.calculate_sales_velocity(product, days=30)
        if velocity > 0 and product.current_quantity > 0:
            days_remaining = product.current_quantity / velocity
            stockout_date = timezone.now().date() + timedelta(days=int(days_remaining))
            return stockout_date
        return None
    
    def calculate_recommended_purchase(self, product):
        """Calculate recommended purchase quantity"""
        velocity = self.calculate_sales_velocity(product, days=30)
        current_stock = product.current_quantity
        target_stock = product.buffer_quantity
        
        # If below target, recommend bringing it to target + 30 days supply
        if current_stock < target_stock:
            recommended = target_stock - current_stock + (velocity * 30)
            return max(int(recommended), 0)
        
        return 0
    
    def get_inventory_health(self):
        """Get inventory health statistics"""
        products = Product.objects.filter(company=self.company, is_active=True)
        
        health_stats = {
            'healthy': 0,
            'low_stock': 0,
            'critical': 0,
            'out_of_stock': 0,
            'overstocked': 0
        }
        
        for product in products:
            status = product.get_stock_status()
            health_stats[status] = health_stats.get(status, 0) + 1
        
        return health_stats
    
    def get_inventory_value(self):
        """Calculate total inventory value"""
        products = Product.objects.filter(company=self.company, is_active=True)
        total_value = sum(
            p.current_quantity * float(p.purchase_price) 
            for p in products
        )
        return round(total_value, 2)
