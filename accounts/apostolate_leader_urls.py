from django.urls import path

from accounts.views.apostolate_leader_views import apostolate_leader_dashboard

app_name = 'apostolate_leader'

urlpatterns = [
    path('', apostolate_leader_dashboard, name='dashboard'),
]
