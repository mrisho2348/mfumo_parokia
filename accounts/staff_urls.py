from django.urls import path

from accounts.views.staff_views import staff_dashboard

app_name = 'staff_portal'

urlpatterns = [
    path('', staff_dashboard, name='dashboard'),
]
