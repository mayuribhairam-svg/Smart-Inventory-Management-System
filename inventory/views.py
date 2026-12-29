from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from companies.mixins import company_required
from .models import InventoryTransaction
from products.models import Product


@login_required
@company_required
def inventory_list(request):
    """Inventory overview"""
    company = request.user.company
    products = Product.objects.filter(company=company, is_active=True).order_by('product_name')
    
    context = {'products': products}
    return render(request, 'inventory/list.html', context)


@login_required
@company_required
def transaction_list(request):
    """Inventory transaction history"""
    company = request.user.company
    transactions = InventoryTransaction.objects.filter(
        company=company
    ).select_related('product').order_by('-created_at')[:100]
    
    context = {'transactions': transactions}
    return render(request, 'inventory/transactions.html', context)