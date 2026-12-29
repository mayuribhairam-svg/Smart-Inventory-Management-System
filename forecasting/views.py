from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from companies.mixins import company_required
from products.models import Product
from .services import ForecastingService
from inventory.services import InventoryIntelligenceService


@login_required
@company_required
def forecasting_home(request):
    """Forecasting dashboard"""
    company = request.user.company
    forecasting_service = ForecastingService(company)
    inventory_service = InventoryIntelligenceService(company)
    
    products = Product.objects.filter(company=company, is_active=True).order_by('product_name')
    
    forecast_data = []
    for product in products:
        velocity = forecasting_service.calculate_daily_sales_velocity(product, days=30)
        forecast_7 = forecasting_service.forecast_demand(product, 7)
        forecast_30 = forecasting_service.forecast_demand(product, 30)
        stockout_date = forecasting_service.estimate_stockout_date(product)
        recommended_qty = inventory_service.calculate_recommended_purchase(product)
        
        forecast_data.append({
            'product': product,
            'velocity': velocity,
            'forecast_7': forecast_7,
            'forecast_30': forecast_30,
            'stockout_date': stockout_date,
            'recommended_qty': recommended_qty,
            'has_history': forecasting_service.has_sufficient_history(product)
        })
    
    context = {'forecast_data': forecast_data}
    return render(request, 'forecasting/home.html', context)
