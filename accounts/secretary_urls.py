from django.urls import path

from accounts.views.secretary_views import secretary_dashboard

app_name = 'secretary'

urlpatterns = [
    path('', secretary_dashboard, name='dashboard'),
]
