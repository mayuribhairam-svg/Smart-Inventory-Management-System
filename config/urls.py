from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from accounts import public_views

urlpatterns = [
    path("admin/", admin.site.urls),
    
    # Public pages
    path("", public_views.home, name='home'),
    path("about/", public_views.about, name='about'),
    path("features/", public_views.features, name='features'),
    path("contact/", public_views.contact, name='contact'),
    
    # App URLs
    path("accounts/", include("accounts.urls")),
    path("companies/", include("companies.urls")),
    path("dashboard/", include("dashboard.urls")),
    path("products/", include("products.urls")),
    path("inventory/", include("inventory.urls")),
    path("purchases/", include("purchases.urls")),
    path("sales/", include("sales.urls")),
    path("forecasting/", include("forecasting.urls")),
    path("notifications/", include("notifications.urls")),
    path("ai-assistant/", include("ai_agent.urls")),
    path("apriori/", include("apriori.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)