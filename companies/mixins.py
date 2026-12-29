"""Authorization mixins for company-based access control"""
from django.shortcuts import redirect
from django.contrib import messages


class CompanyRequiredMixin:
    """Mixin to ensure user has a company"""
    
    def dispatch(self, request, *args, **kwargs):
        if not hasattr(request.user, 'company'):
            messages.warning(request, 'Please set up your company first.')
            return redirect('companies:setup')
        return super().dispatch(request, *args, **kwargs)


def company_required(view_func):
    """Decorator to ensure user has a company"""
    def wrapper(request, *args, **kwargs):
        if not hasattr(request.user, 'company'):
            messages.warning(request, 'Please set up your company first.')
            return redirect('companies:setup')
        return view_func(request, *args, **kwargs)
    return wrapper
