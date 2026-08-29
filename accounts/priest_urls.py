from django.urls import path

from accounts.views.priest_views import priest_dashboard

app_name = 'priest'

urlpatterns = [
    path('', priest_dashboard, name='dashboard'),
]
