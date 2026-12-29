"""Forecasting Service - Demand forecasting and stock prediction"""
from django.db.models import Sum, Avg
from django.utils import timezone
from datetime import timedelta
from sales.models import Sale


class ForecastingService:
    """Service for sales forecasting and demand prediction"""
    
    def __init__(self, company):
        self.company = company
    
    def calculate_daily_sales_velocity(self, product, days=30):
        """Calculate average daily sales"""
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
    
    def forecast_demand(self, product, forecast_days):
        """Forecast demand for next N days"""
        velocity = self.calculate_daily_sales_velocity(product, days=30)
        forecasted_demand = velocity * forecast_days
        return round(forecasted_demand, 0)
    
    def estimate_stockout_date(self, product):
        """Estimate when product will run out"""
        velocity = self.calculate_daily_sales_velocity(product, days=30)
        
        if velocity <= 0:
            return None  # No sales data
        
        if product.current_quantity <= 0:
            return timezone.now().date()  # Already out
        
        days_until_stockout = product.current_quantity / velocity
        stockout_date = timezone.now().date() + timedelta(days=int(days_until_stockout))
        return stockout_date
    
    def recommend_purchase_quantity(self, product, target_days=30):
        """Recommend purchase quantity to maintain stock for target days"""
        velocity = self.calculate_daily_sales_velocity(product, days=30)
        current_stock = product.current_quantity
        target_stock = product.buffer_quantity + (velocity * target_days)
        
        if current_stock < target_stock:
            recommended = target_stock - current_stock
            return max(int(recommended), 0)
        
        return 0
    
    def get_sales_history(self, product, days=30):
        """Get sales history for a product"""
        end_date = timezone.now().date()
        start_date = end_date - timedelta(days=days)
        
        return Sale.objects.filter(
            company=self.company,
            product=product,
            sale_date__gte=start_date,
            sale_date__lte=end_date
        ).count()
    
    def has_sufficient_history(self, product, min_sales=3):
        """Check if product has sufficient sales history"""
        sales_count = self.get_sales_history(product, days=30)
        return sales_count >= min_sales
