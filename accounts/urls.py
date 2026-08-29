from django import views
from django.urls import path

from accounts.views.admin_views.additional_zaka_reports import CommunityRankingReportView, LeaderboardReportView, MemberZakaStatementView, NonContributorsReportView, ZakaIntegrityCheckView
from accounts.views.admin_views.budget_analysis_report import BudgetAnalysisView, ExportBudgetAnalysisExcelView, ExportBudgetAnalysisPDFView
from accounts.views.admin_views.cashbook_analysis_report import CashbookAnalysisView, ExportCashbookExcelView, ExportCashbookPDFView
from accounts.views.admin_views.dashboard import AdminDashboardView
from accounts.views.admin_views.finance_management import *
from accounts.views.admin_views.logs import audit_logs
from accounts.views.admin_views.logs import audit_logs
from accounts.views.admin_views.member_levy_exports import ExportMemberLevyAnalysisExcelView, ExportMemberLevyAnalysisPDFView
from accounts.views.admin_views.member_levy_report import MemberLevyAnalysisView
from accounts.views.admin_views.membership_analysis_exports import ExportMembershipAnalysisExcelView, ExportMembershipAnalysisPDFView
from accounts.views.admin_views.membership_analysis_report import MembershipAnalysisView
from accounts.views.admin_views.parish_management import *
from accounts.views.admin_views.asset_management import *
from accounts.views.admin_views.reports import AssetsReportView, BudgetReportView, ContributionReportView, EventsReportView, ExportAssetsReportExcelView, ExportBudgetReportExcelView, ExportContributionsExcelView, ExportEventsReportExcelView, ExportMemberContributionMatrixView, ExportMembersReportExcelView, ExportSacramentsReportExcelView, MemberContributionMatrixView, MembersReportView, ReportIndexView, SacramentsReportView, get_communities_by_zone
from accounts.views.admin_views.staff_management import *
from accounts.views.admin_views.users import *
from accounts.views.admin_views.zaka_analysis_report import ExportZakaAnalysisExcelView, ZakaAnalysisView
from accounts.views.admin_views.zaka_reports_exports import ExportCommunityRankingExcelView, ExportCommunityRankingPDFView, ExportLeaderboardExcelView, ExportLeaderboardPDFView, ExportMemberStatementExcelView, ExportMemberStatementPDFView, ExportNonContributorsExcelView, ExportNonContributorsPDFView
from .views.admin_views import parish_data

app_name = 'accounts'

urlpatterns = [
    # Admin panel
    path('admin/dashboard/', AdminDashboardView.as_view(), name='admin_dashboard'),
    path('admin/users/', UserListView.as_view(), name='admin_user_list'),
    path('admin/users/<int:user_id>/', UserDetailView.as_view(), name='user_detail'),
    path('admin/users/crud/', UserCRUDView.as_view(), name='user_crud'),
    path('admin/logs/', audit_logs, name='admin_audit_logs'),
    path('admin/parish-data/', parish_data, name='admin_parish_data'),

    # Parish Management (Zones, Communities, Households, Members)
       # Zones
    path('admin/zones/', ZoneListView.as_view(), name='zone_list'),
    path('admin/zones/crud/', ZoneCRUDView.as_view(), name='zone_crud'),

    path('admin/communities/', CommunityListView.as_view(), name='community_list'),
    path('admin/communities/crud/', CommunityCRUDView.as_view(), name='community_crud'),

    path('admin/households/', HouseholdListView.as_view(), name='household_list'),
    path('admin/households/crud/', HouseholdCRUDView.as_view(), name='household_crud'),

    path('admin/members/', MemberListView.as_view(), name='member_list'),
    path('admin/members/crud/', MemberCRUDView.as_view(), name='member_crud'),

    path('admin/zones/<int:zone_id>/communities/', ZoneCommunitiesView.as_view(), name='zone_communities'),
    path('admin/zones/<int:zone_id>/households/', ZoneHouseholdsView.as_view(), name='zone_households'),
    path('admin/zones/<int:zone_id>/members/', ZoneMembersView.as_view(), name='zone_members'),

    path('admin/communities/<int:community_id>/households/', CommunityHouseholdsView.as_view(), name='community_households'),
    path('admin/communities/<int:community_id>/members/', CommunityMembersView.as_view(), name='community_members'),
    path('admin/households/<int:household_id>/members/', HouseholdMembersView.as_view(), name='household_members'),
    path('admin/members/<int:member_id>/', MemberDetailView.as_view(), name='member_detail'),

    # Sacraments
    path('admin/sacraments/', SacramentListView.as_view(), name='sacrament_list'),
    path('admin/sacraments/crud/', SacramentCRUDView.as_view(), name='sacrament_crud'),

    # Assets
    path('admin/asset-categories/', AssetCategoryListView.as_view(), name='asset_category_list'),
    path('admin/asset-categories/crud/', AssetCategoryCRUDView.as_view(), name='asset_category_crud'),

    # Cash Categories (new)
    path('admin/cash-categories/', CashCategoryListView.as_view(), name='cash_category_list'),
    path('admin/cash-categories/crud/', CashCategoryCRUDView.as_view(), name='cash_category_crud'),

    
    path('admin/baptism-levy-rates/', BaptismLevyRateListView.as_view(), name='baptism_levy_rate_list'),
    path('admin/baptism-levy-rates/crud/', BaptismLevyRateCRUDView.as_view(), name='baptism_levy_rate_crud'),
    
    path('reports/member-levy-analysis/', MemberLevyAnalysisView.as_view(), name='report_member_levy_analysis'),
    path('reports/member-levy-analysis/export/excel/', ExportMemberLevyAnalysisExcelView.as_view(), name='export_member_levy_analysis_excel'),
    path('reports/member-levy-analysis/export/pdf/', ExportMemberLevyAnalysisPDFView.as_view(), name='export_member_levy_analysis_pdf'),

    path('admin/asset-items/', AssetItemListView.as_view(), name='asset_item_list'),
    path('admin/asset-items/crud/', AssetItemCRUDView.as_view(), name='asset_item_crud'),
    path('admin/asset-categories/<int:category_id>/items/', CategoryItemsView.as_view(), name='category_items'),

    path('admin/events/', EventListView.as_view(), name='event_list'),
    path('admin/events/crud/', EventCRUDView.as_view(), name='event_crud'),

    path('admin/financial-years/', FinancialYearListView.as_view(), name='financial_year_list'),
    path('admin/financial-years/crud/', FinancialYearCRUDView.as_view(), name='financial_year_crud'),

    path('admin/budget-heads/', BudgetHeadListView.as_view(), name='budget_head_list'),
    path('admin/budget-heads/crud/', BudgetHeadCRUDView.as_view(), name='budget_head_crud'),
    path('admin/budget-heads/<int:budget_head_id>/categories/', BudgetHeadCategoriesView.as_view(), name='budget_head_categories'),

    path('admin/contributions/', ContributionListView.as_view(), name='contribution_list'),
    path('admin/contributions/crud/', ContributionCRUDView.as_view(), name='contribution_crud'),

    path('admin/staff/', StaffListView.as_view(), name='staff_list'),
    path('admin/staff/crud/', UserStaffCRUDView.as_view(), name='staff_crud'),
    path('admin/staff/<int:staff_id>/', StaffDetailView.as_view(), name='staff_detail'),

    path('reports/', ReportIndexView.as_view(), name='report_index'),
    path('reports/contributions/', ContributionReportView.as_view(), name='report_contributions'),
    path('reports/contributions/export/', ExportContributionsExcelView.as_view(), name='export_contributions_excel'),

        # Cashbook Entries (NEW)
    path('admin/cashbook/', CashbookEntryListView.as_view(), name='cashbook_list'),
    path('admin/cashbook/crud/', CashbookEntryCRUDView.as_view(), name='cashbook_crud'),

    path('reports/member-contribution-matrix/', MemberContributionMatrixView.as_view(), name='member_contribution_matrix'),
    path('reports/member-contribution-matrix/export/', ExportMemberContributionMatrixView.as_view(), name='export_member_contribution_matrix'),
    path('reports/get-communities-by-zone/', get_communities_by_zone, name='get_communities_by_zone'),

    path('reports/members/', MembersReportView.as_view(), name='report_members'),
    path('reports/members/export/', ExportMembersReportExcelView.as_view(), name='export_members_report'),

    path('reports/sacraments/', SacramentsReportView.as_view(), name='report_sacraments'),
    path('reports/sacraments/export/', ExportSacramentsReportExcelView.as_view(), name='export_sacraments_report'),

    path('reports/budget/', BudgetReportView.as_view(), name='report_budget'),
    path('reports/budget/export/', ExportBudgetReportExcelView.as_view(), name='export_budget_report'),

    path('reports/events/', EventsReportView.as_view(), name='report_events'),
    path('reports/events/export/', ExportEventsReportExcelView.as_view(), name='export_events_report'),

    path('reports/assets/', AssetsReportView.as_view(), name='report_assets'),
    path('reports/assets/export/', ExportAssetsReportExcelView.as_view(), name='export_assets_report'),


    path('reports/zaka-analysis/', ZakaAnalysisView.as_view(), name='report_zaka_analysis'),
    path('reports/zaka-analysis/export/', ExportZakaAnalysisExcelView.as_view(), name='export_zaka_analysis'),

        # 5 additional Zaka reports
    path('reports/zaka/non-contributors/', NonContributorsReportView.as_view(), name='report_non_contributors'),
    path('reports/zaka/community-ranking/', CommunityRankingReportView.as_view(), name='report_community_ranking'),
    path('reports/zaka/leaderboard/', LeaderboardReportView.as_view(), name='report_leaderboard'),
    path('reports/zaka/integrity-check/', ZakaIntegrityCheckView.as_view(), name='report_zaka_integrity_check'),
    path('reports/zaka/member-statement/', MemberZakaStatementView.as_view(), name='report_member_zaka_statement'),

    path('reports/cashbook-analysis/', CashbookAnalysisView.as_view(), name='report_cashbook_analysis'),
    path('reports/cashbook-analysis/export/excel/', ExportCashbookExcelView.as_view(), name='export_cashbook_excel'),
    path('reports/cashbook-analysis/export/pdf/', ExportCashbookPDFView.as_view(), name='export_cashbook_pdf'),

     # Budget Analysis (KASMA / MUHTASARI - planned vs actual)
    path('reports/budget-analysis/', BudgetAnalysisView.as_view(), name='report_budget_analysis'),
    path('reports/budget-analysis/export/excel/', ExportBudgetAnalysisExcelView.as_view(), name='export_budget_analysis_excel'),
    path('reports/budget-analysis/export/pdf/', ExportBudgetAnalysisPDFView.as_view(), name='export_budget_analysis_pdf'),

        # Taarifa za Waumini (Membership Analysis - demographics + baptism levy)
    path('reports/membership-analysis/', MembershipAnalysisView.as_view(), name='report_membership_analysis'),
    path('reports/membership-analysis/export/excel/', ExportMembershipAnalysisExcelView.as_view(), name='export_membership_analysis_excel'),
    path('reports/membership-analysis/export/pdf/', ExportMembershipAnalysisPDFView.as_view(), name='export_membership_analysis_pdf'),
    
        # Excel + PDF exports for the 4 additional reports
    path('reports/zaka/non-contributors/export/excel/', ExportNonContributorsExcelView.as_view(), name='export_non_contributors_excel'),
    path('reports/zaka/non-contributors/export/pdf/', ExportNonContributorsPDFView.as_view(), name='export_non_contributors_pdf'),
    path('reports/zaka/community-ranking/export/excel/', ExportCommunityRankingExcelView.as_view(), name='export_community_ranking_excel'),
    path('reports/zaka/community-ranking/export/pdf/', ExportCommunityRankingPDFView.as_view(), name='export_community_ranking_pdf'),
    path('reports/zaka/leaderboard/export/excel/', ExportLeaderboardExcelView.as_view(), name='export_leaderboard_excel'),
    path('reports/zaka/leaderboard/export/pdf/', ExportLeaderboardPDFView.as_view(), name='export_leaderboard_pdf'),
    path('reports/zaka/member-statement/export/excel/', ExportMemberStatementExcelView.as_view(), name='export_member_statement_excel'),
    path('reports/zaka/member-statement/export/pdf/', ExportMemberStatementPDFView.as_view(), name='export_member_statement_pdf'),

]