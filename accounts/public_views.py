from django.shortcuts import render


def home(request):
    """Public landing page"""
    return render(request, 'index.html')


def about(request):
    """About page"""
    return render(request, 'public/about.html')


def features(request):
    """Features page"""
    return render(request, 'public/features.html')


def contact(request):
    """Contact page"""
    return render(request, 'public/contact.html')
