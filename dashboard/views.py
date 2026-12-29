from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from companies.mixins import company_required
from .services import DashboardService
from products.models import Product


@login_required
@company_required
def dashboard_home(request):
    """Main dashboard view"""
    company = request.user.company
    dashboard_service = DashboardService(company)
    
    # Get dashboard data
    metrics = dashboard_service.get_metrics()
    inventory_health = dashboard_service.get_inventory_health()
    top_products = dashboard_service.get_top_products()
    
    # Get recent products with stock info
    products = Product.objects.filter(
        company=company,
        is_active=True
    ).order_by('-updated_at')[:10]
    
    stock_availability = []
    for product in products:
        stock_availability.append({
            'product': product,
            'percentage': product.get_stock_percentage(),
            'status': product.get_stock_status()
        })
    
    context = {
        'metrics': metrics,
        'inventory_health': inventory_health,
        'top_products': top_products,
        'stock_availability': stock_availability,
    }
    
    return render(request, 'dashboard/home.html', context)


@login_required
@company_required
def dashboard_api_sales_chart(request):
    """API endpoint for sales chart data"""
    import json
    from django.http import JsonResponse
    
    company = request.user.company
    days = int(request.GET.get('days', 7))
    
    dashboard_service = DashboardService(company)
    sales_data = dashboard_service.get_sales_chart(days=days)
    
    return JsonResponse({'data': sales_data})
