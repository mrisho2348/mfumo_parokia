from django.urls import path

from accounts.views.catechist_views import catechist_dashboard

app_name = 'catechist'

urlpatterns = [
    path('', catechist_dashboard, name='dashboard'),
]
