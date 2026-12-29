from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from companies.mixins import company_required
from .services import AIService
from inventory.services import InventoryIntelligenceService


@login_required
@company_required
def ai_assistant(request):
    """AI Assistant chat interface"""
    company = request.user.company
    inventory_service = InventoryIntelligenceService(company)
    
    # Get insights for sidebar
    low_stock_count = inventory_service.get_low_stock_products().count()
    out_of_stock_count = inventory_service.get_out_of_stock_products().count()
    top_products = []
    
    context = {
        'low_stock_count': low_stock_count,
        'out_of_stock_count': out_of_stock_count,
        'top_products': top_products,
    }
    return render(request, 'ai_agent/chat.html', context)


@login_required
@company_required
def ai_query(request):
    """Process AI query via AJAX"""
    if request.method == 'POST':
        import json
        data = json.loads(request.body)
        query = data.get('query', '')
        
        company = request.user.company
        ai_service = AIService(company)
        
        response = ai_service.process_query(query)
        return JsonResponse(response)
    
    return JsonResponse({'success': False, 'message': 'Invalid request'})
