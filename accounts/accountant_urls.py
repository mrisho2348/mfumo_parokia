from django.urls import path

from accounts.views.accountant_views import accountant_dashboard, pending_collection_batches

app_name = 'accountant'

urlpatterns = [
    path('', accountant_dashboard, name='dashboard'),
    path('collection-approvals/', pending_collection_batches, name='collection_approvals'),
]
