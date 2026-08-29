from django.urls import path


from accounts.views.member_views.dashboard import MemberContributionsView, MemberDashboardView

app_name = 'member'

urlpatterns = [
     path('', MemberDashboardView.as_view(), name='dashboard'),
     path('contributions/', MemberContributionsView.as_view(), name='contributions'),
]
