from django.urls import path

from accounts.views.community_leader_views.dashboard import CommunityLeaderDashboardView
from accounts.views.community_leader_views.parish_management import *


app_name = 'community_leader'

urlpatterns = [
    # Dashboard
    path('', CommunityLeaderDashboardView.as_view(), name='dashboard'),

    # Communities (leader's assigned communities)
    path('communities/', CommunityLeaderCommunityListView.as_view(), name='communities'),
    path('communities/<int:pk>/', CommunityLeaderCommunityDetailView.as_view(), name='community_detail'),

    # Households
    path('households/', CommunityLeaderHouseholdListView.as_view(), name='households'),
    path('households/<int:pk>/', CommunityLeaderHouseholdDetailView.as_view(), name='household_detail'),
    path('households/crud/', CommunityLeaderHouseholdCRUDView.as_view(), name='household_crud'),

    # Members
    path('members/', CommunityLeaderMemberListView.as_view(), name='members'),
    path('members/<int:pk>/', CommunityLeaderMemberDetailView.as_view(), name='member_detail'),
    path('members/crud/', CommunityLeaderMemberCRUDView.as_view(), name='member_crud'),

    # Contributions (read-only list)
    path('contributions/', CommunityLeaderContributionListView.as_view(), name='contributions'),
    # community_leader_urls.py
    path('contributions/crud/', CommunityLeaderContributionCRUDView.as_view(), name='contribution_crud'),
    # Sacraments (read-only)
    path('sacraments/', CommunityLeaderSacramentListView.as_view(), name='sacraments'),
    # Zaka Analysis
    path('zaka-analysis/', CommunityLeaderZakaAnalysisView.as_view(), name='zaka_analysis'),
    # Baptism Levy Analysis (Member-level)
    path('member-levy-analysis/', CommunityLeaderMemberLevyAnalysisView.as_view(), name='member_levy_analysis'),

    # Collection Batches
    path('collections/', CommunityLeaderBatchListView.as_view(), name='batches'),
    path('collections/<int:pk>/', CommunityLeaderBatchDetailView.as_view(), name='batch_detail'),

    # Pledges
    path('pledges/', CommunityLeaderPledgeListView.as_view(), name='pledges'),

    # Tithe Compliance Report
    path('tithe-compliance/', CommunityLeaderTitheComplianceView.as_view(), name='tithe_compliance'),
]