from datetime import datetime, timedelta
from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.utils.decorators import method_decorator
from django.db.models import Sum, Count, Q
from accounts.decorators import role_required
from django.contrib.admin.models import LogEntry

# Imports za mifumo mingine ya Parokia
from wafanyakazi.models import Staff
from wanajumuiya.models import Zone, Community, Household, Member
from liturujia.models import Sacrament
from fedha.models import Contribution, BudgetHead, FinancialYear, CashbookEntry  # CashbookEntry imeongezwa hapa
from matukio.models import Event
from mali.models import AssetItem


@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class AdminDashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/dashboard.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        today = datetime.now().date()

        # ========== Core Parish Statistics ==========
        ctx['total_zones'] = Zone.objects.count()
        ctx['total_communities'] = Community.objects.count()
        ctx['total_households'] = Household.objects.count()
        ctx['total_members'] = Member.objects.count()
        ctx['total_sacraments'] = Sacrament.objects.count()
        ctx['total_contributions'] = Contribution.objects.count()
        ctx['total_events'] = Event.objects.count()
        ctx['total_assets'] = AssetItem.objects.count()
        ctx['total_staff'] = Staff.objects.count()
        ctx['active_staff'] = Staff.objects.filter(user__is_active=True).count()

        # ========== Financial & Budget Summary (Active FY) ==========
        active_fy = FinancialYear.objects.filter(is_active=True).first()
        if active_fy:
            ctx['active_fy_name'] = active_fy.name
            
            # Kuchukua bajeti zote za mwaka huu ulio hai optimized
            budget_heads = BudgetHead.objects.filter(financial_year=active_fy)
            
            # 1. Kupata jumla ya makadirio ya bajeti (Planned) kutoka database
            total_planned = budget_heads.aggregate(total=Sum('planned_amount'))['total'] or 0
            ctx['total_planned'] = total_planned
            
            # 2. Kupata jumla ya utekelezaji halisi (Actual) live kutoka kwenye @property yetu
            total_actual = sum(budget.actual_amount for budget in budget_heads)
            ctx['total_actual'] = total_actual
            
            # 3. Mahesabu ya baki la bajeti na asilimia ya utekelezaji parokiani
            ctx['budget_balance'] = total_planned - total_actual
            if total_planned > 0:
                ctx['budget_percentage'] = (total_actual / total_planned) * 100
            else:
                ctx['budget_percentage'] = 0

            # 4. Taswira ya Uhasibu wa Jumla: Mapato Halisi (Incomes) vs Matumizi Halisi (Expenses)
            # Kupata jumla ya sadaka za kapu n.k.
            cashbook_income = CashbookEntry.objects.filter(
                category__category_type='INCOME',
                date__range=(active_fy.start_date, active_fy.end_date)
            ).aggregate(total=Sum('amount'))['total'] or 0
            
            # Kupata jumla ya michango yote ya waumini (Zaka, mavuno n.k.) ya mwaka huu
            member_contributions_income = Contribution.objects.filter(
                date__range=(active_fy.start_date, active_fy.end_date)
            ).aggregate(total=Sum('amount'))['total'] or 0
            
            # Jumla kuu ya mapato yote ya Parokia
            ctx['parish_total_income'] = cashbook_income + member_contributions_income

            # Kupata jumla kuu ya matumizi yote ya parokia (Luku, mishahara, ukarabati n.k.)
            ctx['parish_total_expense'] = CashbookEntry.objects.filter(
                category__category_type='EXPENSE',
                date__range=(active_fy.start_date, active_fy.end_date)
            ).aggregate(total=Sum('amount'))['total'] or 0
            
            # Baki halisi lililopo kwenye akaunti/kasiki ya Parokia kwa mwaka huu wa fedha
            ctx['parish_net_cash'] = ctx['parish_total_income'] - ctx['parish_total_expense']

        else:
            ctx['active_fy_name'] = 'None'
            ctx['total_planned'] = 0
            ctx['total_actual'] = 0
            ctx['budget_balance'] = 0
            ctx['budget_percentage'] = 0
            ctx['parish_total_income'] = 0
            ctx['parish_total_expense'] = 0
            ctx['parish_net_cash'] = 0

        # ========== Contribution Summary by Type ==========
        contrib_by_type = Contribution.objects.values('contribution_type').annotate(
            total=Sum('amount'), count=Count('id')
        ).order_by('-total')
        ctx['contrib_by_type'] = contrib_by_type

        # ========== Recent Activity (last 7 days) ==========
        last_week = today - timedelta(days=7)
        ctx['recent_members'] = Member.objects.filter(created_at__gte=last_week).order_by('-created_at')[:5]
        ctx['recent_contributions'] = Contribution.objects.filter(date__gte=last_week).order_by('-date')[:5]
        ctx['upcoming_events'] = Event.objects.filter(date__gte=today).order_by('date')[:5]
        ctx['recent_logs'] = LogEntry.objects.order_by('-action_time')[:10]

        # ========== Quick Stats (cards) ==========
        ctx['baptized_count'] = Member.objects.filter(is_baptized=True).count()
        ctx['confirmed_count'] = Member.objects.filter(is_confirmed=True).count()
        ctx['apostolate_count'] = Member.objects.filter(is_apostolate_member=True).count()
        ctx['broken_assets'] = AssetItem.objects.filter(condition='BROKEN').count()

        return ctx
