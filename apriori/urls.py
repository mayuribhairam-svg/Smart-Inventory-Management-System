
from django.urls import path
from . import views

app_name = 'apriori'

urlpatterns = [
    path('analysis/', views.apriori_analysis, name='analysis'),
]
