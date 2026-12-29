from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Company


@login_required
def company_setup(request):
    """Company setup wizard"""
    # Check if user already has a company
    if hasattr(request.user, 'company'):
        return redirect('dashboard:home')
    
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        phone = request.POST.get('phone', '').strip()
        address = request.POST.get('address', '').strip()
        city = request.POST.get('city', '').strip()
        state = request.POST.get('state', '').strip()
        country = request.POST.get('country', 'India').strip()
        tax_number = request.POST.get('tax_number', '').strip()
        industry = request.POST.get('industry', 'other')
        
        # Validation
        if not all([name, email, phone, address, city, state]):
            messages.error(request, 'Please fill in all required fields.')
            return render(request, 'companies/setup.html')
        
        # Create company
        company = Company.objects.create(
            owner=request.user,
            name=name,
            email=email,
            phone=phone,
            address=address,
            city=city,
            state=state,
            country=country,
            tax_number=tax_number,
            industry=industry
        )
        
        messages.success(request, f'Company "{name}" created successfully!')
        return redirect('dashboard:home')
    
    return render(request, 'companies/setup.html')


@login_required
def company_settings(request):
    """Company settings page"""
    if not hasattr(request.user, 'company'):
        return redirect('companies:setup')
    
    company = request.user.company
    
    if request.method == 'POST':
        company.name = request.POST.get('name', company.name).strip()
        company.email = request.POST.get('email', company.email).strip()
        company.phone = request.POST.get('phone', company.phone).strip()
        company.address = request.POST.get('address', company.address).strip()
        company.city = request.POST.get('city', company.city).strip()
        company.state = request.POST.get('state', company.state).strip()
        company.country = request.POST.get('country', company.country).strip()
        company.tax_number = request.POST.get('tax_number', company.tax_number).strip()
        company.industry = request.POST.get('industry', company.industry)
        
        company.save()
        messages.success(request, 'Company settings updated successfully!')
        return redirect('companies:settings')
    
    return render(request, 'companies/settings.html', {'company': company})
