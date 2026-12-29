from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from companies.mixins import company_required
from .models import Sale
from products.models import Product


@login_required
@company_required
def sale_list(request):
    """List all sales"""
    company = request.user.company
    sales = Sale.objects.filter(company=company).select_related('product').order_by('-sale_date', '-created_at')[:50]
    
    context = {'sales': sales}
    return render(request, 'sales/list.html', context)


@login_required
@company_required
def sale_create(request):
    """Create new sale"""
    company = request.user.company
    products = Product.objects.filter(company=company, is_active=True)
    
    if request.method == 'POST':
        product_id = request.POST.get('product')
        quantity = int(request.POST.get('quantity', 0))
        selling_price = float(request.POST.get('selling_price', 0))
        customer = request.POST.get('customer', '').strip()
        invoice_number = request.POST.get('invoice_number', '').strip()
        sale_date = request.POST.get('sale_date', timezone.now().date())
        
        try:
            product = Product.objects.get(pk=product_id, company=company)
            
            # Create sale
            sale = Sale.objects.create(
                company=company,
                product=product,
                quantity=quantity,
                selling_price=selling_price,
                customer=customer,
                invoice_number=invoice_number,
                sale_date=sale_date,
                created_by=request.user
            )
            
            messages.success(request, f'Sale recorded successfully for {product.product_name}!')
            return redirect('sales:list')
        except Exception as e:
            messages.error(request, f'Error recording sale: {str(e)}')
    
    context = {'products': products}
    return render(request, 'sales/form.html', context)
