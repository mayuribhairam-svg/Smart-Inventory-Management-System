from django.urls import path
from . import views

app_name = 'ai_agent'

urlpatterns = [
    path('', views.ai_assistant, name='chat'),
    path('query/', views.ai_query, name='query'),
]
