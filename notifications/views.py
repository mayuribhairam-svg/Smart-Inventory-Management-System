
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from companies.mixins import company_required
from .models import Notification

@login_required
@company_required
def notification_list(request):
    company = request.user.company

    notifications = Notification.objects.filter(
        company=company
    ).select_related('product')

    context = {
        'notifications': notifications,
    }

    return render(
        request,
        'notifications/list.html',
        context
    )