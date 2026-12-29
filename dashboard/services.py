"""Dashboard Service - Data aggregation for dashboard"""
from django.db.models import Sum, Count, F, Q
from django.utils import timezone
from datetime import timedelta
from products.models import Product
from sales.models import Sale
from purchases.models import Purchase
from inventory.services import InventoryIntelligenceService


class DashboardService:
    """Service for dashboard data and metrics"""
    
    def __init__(self, company):
        self.company = company
        self.inventory_service = InventoryIntelligenceService(company)
    
    def get_metrics(self):
        """Get dashboard summary metrics"""
        today = timezone.now().date()
        
        total_products = Product.objects.filter(company=self.company, is_active=True).count()
        total_inventory_units = Product.objects.filter(
            company=self.company, is_active=True
        ).aggregate(total=Sum('current_quantity'))['total'] or 0
        
        low_stock_count = Product.objects.filter(
            company=self.company, is_active=True,
            current_quantity__lte=F('buffer_quantity'), current_quantity__gt=0
        ).count()
        
        out_of_stock_count = Product.objects.filter(
            company=self.company, is_active=True, current_quantity__lte=0
        ).count()
        
        today_sales = Sale.objects.filter(company=self.company, sale_date=today).aggregate(
            total=Sum(F('quantity') * F('selling_price')), count=Count('id')
        )
        
        inventory_value = self.inventory_service.get_inventory_value()
        
        return {
            'total_products': total_products,
            'total_inventory_units': total_inventory_units,
            'low_stock_count': low_stock_count,
            'out_of_stock_count': out_of_stock_count,
            'today_sales_amount': round(float(today_sales['total'] or 0), 2),
            'today_orders_count': today_sales['count'] or 0,
            'inventory_value': inventory_value,
            'estimated_stock_coverage': 0
        }
    
    def get_sales_chart(self, days=7):
        """Get sales data for chart"""
        end_date = timezone.now().date()
        start_date = end_date - timedelta(days=days-1)
        sales_data = []
        current_date = start_date
        
        while current_date <= end_date:
            day_sales = Sale.objects.filter(
                company=self.company, sale_date=current_date
            ).aggregate(total=Sum(F('quantity') * F('selling_price')))['total'] or 0
            
            sales_data.append({'date': current_date.strftime('%Y-%m-%d'), 'amount': float(day_sales)})
            current_date += timedelta(days=1)
        
        return sales_data
    
    def get_top_products(self, limit=5):
        """Get top selling products"""
        end_date = timezone.now().date()
        start_date = end_date - timedelta(days=30)
        
        return list(Sale.objects.filter(
            company=self.company, sale_date__gte=start_date
        ).values('product__product_name').annotate(
            total_sold=Sum('quantity')
        ).order_by('-total_sold')[:limit])
    
    def get_inventory_health(self):
        """Get inventory health distribution"""
        return self.inventory_service.get_inventory_health()
