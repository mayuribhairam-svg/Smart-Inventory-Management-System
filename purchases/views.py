
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from django.db import transaction
from django.utils.dateparse import parse_date
from decimal import Decimal, InvalidOperation

from companies.mixins import company_required
from .models import Purchase
from products.models import Product


@login_required
@company_required
def purchase_list(request):
    """List all purchases"""
    company = request.user.company

    purchases = Purchase.objects.filter(
        company=company
    ).select_related('product').order_by(
        '-purchase_date', '-created_at'
    )[:50]

    context = {'purchases': purchases}
    return render(request, 'purchases/list.html', context)


@login_required
@company_required
def purchase_create(request):
    """Create purchase with multiple raw materials"""

    company = request.user.company

    products = Product.objects.filter(
        company=company,
        is_active=True,
        product_type='RAW'
    )

    if request.method == 'POST':

        product_ids = request.POST.getlist('product[]')
        quantities = request.POST.getlist('quantity[]')
        prices = request.POST.getlist('purchase_price[]')

        supplier = request.POST.get('supplier', '').strip()
        invoice_number = request.POST.get('invoice_number', '').strip()
        purchase_date = parse_date(
            request.POST.get('purchase_date', '')
        )

        try:
            if not invoice_number:
                raise ValueError("Invoice number is required.")

            if not purchase_date:
                raise ValueError("Please select a valid purchase date.")

            if not product_ids or not (
                len(product_ids) == len(quantities) == len(prices)
            ):
                raise ValueError("Please enter valid material details.")

            purchase_items = []

            for product_id, quantity, price in zip(
                product_ids, quantities, prices
            ):

                if not product_id or not quantity or not price:
                    raise ValueError("Please fill all material fields.")

                product = Product.objects.get(
                    pk=product_id,
                    company=company,
                    is_active=True,
                    product_type='RAW'
                )

                quantity = int(quantity)
                purchase_price = Decimal(price)

                if quantity <= 0:
                    raise ValueError("Quantity must be greater than zero.")

                if not purchase_price.is_finite() or purchase_price < 0:
                    raise ValueError("Enter a valid purchase price.")

                purchase_items.append({
                    'product': product,
                    'quantity': quantity,
                    'purchase_price': purchase_price
                })

            with transaction.atomic():

                for item in purchase_items:
                    Purchase.objects.create(
                        company=company,
                        product=item['product'],
                        quantity=item['quantity'],
                        purchase_price=item['purchase_price'],
                        supplier=supplier,
                        invoice_number=invoice_number,
                        purchase_date=purchase_date,
                        created_by=request.user
                    )

            messages.success(
                request,
                'All raw material purchases recorded successfully!'
            )

            return redirect('purchases:list')

        except (
            ValueError,
            InvalidOperation,
            Product.DoesNotExist,
            TypeError
        ) as e:

            messages.error(request, f'Error: {str(e)}')

        except Exception as e:
            messages.error(
                request,
                f'Purchase could not be recorded: {str(e)}'
            )

    context = {'products': products}
    return render(request, 'purchases/form.html', context)
