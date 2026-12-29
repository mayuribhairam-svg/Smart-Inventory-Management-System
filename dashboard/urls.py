from django.urls import path
from . import views, reports_views

app_name = 'dashboard'

urlpatterns = [
    path('', views.dashboard_home, name='home'),
    path('api/sales-chart/', views.dashboard_api_sales_chart, name='api_sales_chart'),
    
    # Reports
    path('reports/', reports_views.reports_home, name='reports'),
    path('reports/inventory/', reports_views.inventory_report, name='inventory_report'),
    path('reports/sales/', reports_views.sales_report, name='sales_report'),
    path('reports/purchases/', reports_views.purchase_report, name='purchase_report'),
    path('reports/low-stock/', reports_views.low_stock_report, name='low_stock_report'),
    path('reports/export-inventory/', reports_views.export_inventory_csv, name='export_inventory'),
]
