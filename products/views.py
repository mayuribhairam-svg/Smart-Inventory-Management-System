from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q, F, Count
from django.core.paginator import Paginator
from companies.mixins import company_required
from .models import Product, Category
from .forms import ProductForm



@login_required
@company_required
def product_list(request):
    """List all products"""
    company = request.user.company

    # Product Summary Cards
    summary = Product.objects.filter(company=company).aggregate(
        total=Count('id'),
        raw=Count('id', filter=Q(product_type='RAW')),
        semi=Count('id', filter=Q(product_type='SEMI')),
        finished=Count('id', filter=Q(product_type='FINISHED')),
    )

    products = Product.objects.filter(company=company).select_related('category')

    # Search
    search = request.GET.get('search', '')
    if search:
        products = products.filter(
            Q(product_name__icontains=search) |
            Q(product_code__icontains=search) |
            Q(description__icontains=search)
        )

    # Filter by category
    category_id = request.GET.get('category')
    if category_id:
        products = products.filter(category_id=category_id)

    # Filter by status
    status = request.GET.get('status')
    if status == 'low':
        products = products.filter(current_quantity__lte=F('buffer_quantity'))
    elif status == 'out':
        products = products.filter(current_quantity__lte=0)

    # Pagination
    paginator = Paginator(products, 20)
    page = request.GET.get('page')
    products = paginator.get_page(page)

    categories = Category.objects.filter(company=company)

    context = {
        'products': products,
        'categories': categories,
        'search': search,
        'summary': summary,
    }

    return render(request, 'products/list.html', context)






@login_required
@company_required
def product_create(request):
    """Create new product"""
    company = request.user.company
    categories = Category.objects.filter(company=company)

    if request.method == 'POST':
        product_name = request.POST.get('product_name')
        product_code = request.POST.get('product_code', '').strip()
        product_type = request.POST.get('product_type', 'FINISHED')

        # Validate product type
        valid_types = ['RAW', 'SEMI', 'FINISHED']
        if product_type not in valid_types:
            messages.error(request, 'Invalid inventory type!')
            return redirect('products:create')

        category_id = request.POST.get('category')
        description = request.POST.get('description', '')
        unit = request.POST.get('unit', 'pcs')

        purchase_price = request.POST.get('purchase_price', 0)
        selling_price = request.POST.get('selling_price', 0)
        mrp = request.POST.get('mrp', 0)
        discount = request.POST.get('discount', 0)

        initial_stock = int(request.POST.get('initial_stock', 0))
        minimum_quantity = request.POST.get('minimum_quantity', 10)
        buffer_quantity = request.POST.get('buffer_quantity', 20)
        maximum_quantity = request.POST.get('maximum_quantity', 1000)

        is_active = request.POST.get('is_active', '1') == '1'

        category = None
        if category_id:
            category = Category.objects.filter(
                id=category_id,
                company=company
            ).first()

        product = Product.objects.create(
            company=company,
            product_code=product_code,
            product_name=product_name,
            product_type=product_type,
            description=description,
            category=category,
            unit=unit,
            purchase_price=purchase_price,
            selling_price=selling_price,
            mrp=mrp,
            discount=discount,
            current_quantity=initial_stock,
            minimum_quantity=minimum_quantity,
            buffer_quantity=buffer_quantity,
            maximum_quantity=maximum_quantity,
            is_active=is_active
        )

        messages.success(
            request,
            f'{product.product_name} created successfully!'
        )

        return redirect('products:list')

    return render(request, 'products/form.html', {
        'title': 'Add Product',
        'categories': categories
    })




@login_required
@company_required
def product_detail(request, pk):
    """Product detail view"""
    company = request.user.company
    product = get_object_or_404(Product, pk=pk, company=company)
    
    context = {
        'product': product,
        'stock_status': product.get_stock_status(),
        'stock_percentage': product.get_stock_percentage(),
    }
    return render(request, 'products/detail.html', context)



@login_required
@company_required
def product_edit(request, pk):
    """Edit product"""
    company = request.user.company

    product = get_object_or_404(
        Product,
        pk=pk,
        company=company
    )

    categories = Category.objects.filter(company=company)

    if request.method == 'POST':

        product.product_name = request.POST.get('product_name')
        product.product_code = request.POST.get(
            'product_code',
            product.product_code
        )

        product_type = request.POST.get(
            'product_type',
            product.product_type
        )

        valid_types = ['RAW', 'SEMI', 'FINISHED']

        if product_type not in valid_types:
            messages.error(request, 'Invalid inventory type!')
            return redirect('products:edit', pk=product.pk)

        product.product_type = product_type

        category_id = request.POST.get('category')

        if category_id:
            product.category = Category.objects.filter(
                id=category_id,
                company=company
            ).first()
        else:
            product.category = None

        product.description = request.POST.get('description', '')
        product.unit = request.POST.get('unit', 'pcs')

        product.purchase_price = request.POST.get('purchase_price', 0)
        product.selling_price = request.POST.get('selling_price', 0)
        product.mrp = request.POST.get('mrp', 0)
        product.discount = request.POST.get('discount', 0)

        product.minimum_quantity = request.POST.get('minimum_quantity', 10)
        product.buffer_quantity = request.POST.get('buffer_quantity', 20)
        product.maximum_quantity = request.POST.get('maximum_quantity', 1000)

        product.is_active = request.POST.get('is_active', '1') == '1'

        product.save()

        messages.success(request, 'Product updated successfully!')

        return redirect('products:detail', pk=product.pk)

    return render(request, 'products/form.html', {
        'title': 'Edit Product',
        'product': product,
        'categories': categories
    })



@login_required
@company_required
def product_delete(request, pk):
    """Delete product"""
    company = request.user.company
    product = get_object_or_404(Product, pk=pk, company=company)
    
    if request.method == 'POST':
        product_name = product.product_name
        product.delete()
        messages.success(request, f'Product "{product_name}" deleted successfully!')
        return redirect('products:list')
    
    return render(request, 'products/delete.html', {'product': product})



# Category Management
@login_required
@company_required
def category_list(request):
    """List all categories"""
    company = request.user.company
    categories = Category.objects.filter(company=company)
    
    # Count products per category
    from django.db.models import Count
    categories = categories.annotate(product_count=Count('products'))
    
    context = {'categories': categories}
    return render(request, 'products/category_list.html', context)



@login_required
@company_required
def category_create(request):
    """Create new category"""
    company = request.user.company

    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description', '')

        if Category.objects.filter(company=company, name=name).exists():
            messages.error(request, f'Category "{name}" already exists!')

        else:
            category = Category.objects.create(
                company=company,
                name=name,
                description=description
            )

            messages.success(
                request,
                f'Category "{category.name}" created successfully!'
            )

            # AJAX request handling
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                from django.http import JsonResponse
                return JsonResponse({
                    'success': True,
                    'id': category.id,
                    'name': category.name
                })

            # Return to Add Product page
            if request.GET.get('next') == 'product_create':
                return redirect('products:create')

            return redirect('products:category_list')

    return render(request, 'products/category_form.html', {
        'title': 'Add Category'
    })



@login_required
@company_required
def category_edit(request, pk):
    """Edit category"""
    company = request.user.company
    category = get_object_or_404(Category, pk=pk, company=company)
    
    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description', '')
        
        # Check for duplicate name
        if Category.objects.filter(company=company, name=name).exclude(pk=pk).exists():
            messages.error(request, f'Category "{name}" already exists!')
        else:
            category.name = name
            category.description = description
            category.save()
            messages.success(request, 'Category updated successfully!')
            return redirect('products:category_list')
    
    return render(request, 'products/category_form.html', {'title': 'Edit Category', 'category': category})


@login_required
@company_required
def category_delete(request, pk):
    """Delete category"""
    company = request.user.company
    category = get_object_or_404(Category, pk=pk, company=company)
    
    if request.method == 'POST':
        category_name = category.name
        product_count = category.products.count()
        
        if product_count > 0:
            # Set products category to None instead of deleting
            category.products.update(category=None)
        
        category.delete()
        messages.success(request, f'Category "{category_name}" deleted successfully!')
        return redirect('products:category_list')
    
    return render(request, 'products/category_delete.html', {'category': category})
