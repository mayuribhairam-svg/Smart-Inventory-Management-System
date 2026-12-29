from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from companies.mixins import company_required
from products.models import Product
from sales.models import Sale
from purchases.models import Purchase
from django.db.models import Sum, F, Count
import csv


@login_required
@company_required
def reports_home(request):
    """Reports dashboard"""
    company = request.user.company
    
    context = {
        'company': company
    }
    return render(request, 'reports/home.html', context)


@login_required
@company_required
def inventory_report(request):
    """Inventory report"""
    company = request.user.company
    products = Product.objects.filter(company=company, is_active=True).select_related('category')
    
    context = {
        'products': products,
        'title': 'Inventory Report'
    }
    return render(request, 'reports/inventory_report.html', context)


@login_required
@company_required
def sales_report(request):
    """Sales report"""
    company = request.user.company
    sales = Sale.objects.filter(company=company).select_related('product').order_by('-sale_date')[:100]
    
    total_sales = sales.aggregate(
        total_amount=Sum(F('quantity') * F('selling_price')),
        total_units=Sum('quantity')
    )
    
    context = {
        'sales': sales,
        'total_sales': total_sales,
        'title': 'Sales Report'
    }
    return render(request, 'reports/sales_report.html', context)


@login_required
@company_required
def purchase_report(request):
    """Purchase report"""
    company = request.user.company
    purchases = Purchase.objects.filter(company=company).select_related('product').order_by('-purchase_date')[:100]
    
    total_purchases = purchases.aggregate(
        total_amount=Sum(F('quantity') * F('purchase_price')),
        total_units=Sum('quantity')
    )
    
    context = {
        'purchases': purchases,
        'total_purchases': total_purchases,
        'title': 'Purchase Report'
    }
    return render(request, 'reports/purchase_report.html', context)


@login_required
@company_required
def low_stock_report(request):
    """Low stock report"""
    company = request.user.company
    products = Product.objects.filter(
        company=company,
        is_active=True,
        current_quantity__lte=F('buffer_quantity')
    ).select_related('category')
    
    context = {
        'products': products,
        'title': 'Low Stock Report'
    }
    return render(request, 'reports/low_stock_report.html', context)


@login_required
@company_required
def export_inventory_csv(request):
    """Export inventory as CSV"""
    company = request.user.company
    products = Product.objects.filter(company=company, is_active=True)
    
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="inventory_report.csv"'
    
    writer = csv.writer(response)
    writer.writerow(['Product Code', 'Product Name', 'Category', 'Current Stock', 'Minimum Stock', 'Selling Price', 'Status'])
    
    for product in products:
        writer.writerow([
            product.product_code,
            product.product_name,
            product.category.name if product.category else '-',
            product.current_quantity,
            product.minimum_quantity,
            product.selling_price,
            product.get_stock_status()
        ])
    
    return response
