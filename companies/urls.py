from django.urls import path
from . import views

app_name = 'companies'

urlpatterns = [
    path('setup/', views.company_setup, name='setup'),
    path('settings/', views.company_settings, name='settings'),
]
