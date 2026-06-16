from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.utils.decorators import method_decorator
from django.db.models import Sum, Count
from accounts.decorators import role_required
from django.contrib.admin.models import LogEntry
from wafanyakazi.models import CustomUser, Staff
from wanajumuiya.models import Zone, Community, Household, Member
from liturujia.models import Sacrament
from fedha.models import Contribution, BudgetHead, FinancialYear
from matukio.models import Event
from mali.models import AssetItem
from datetime import datetime, timedelta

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

        # ========== Financial Summary ==========
        # Total planned vs actual for active financial year
        active_fy = FinancialYear.objects.filter(is_active=True).first()
        if active_fy:
            budget_heads = BudgetHead.objects.filter(financial_year=active_fy)
            ctx['active_fy_name'] = active_fy.name
            ctx['total_planned'] = budget_heads.aggregate(total=Sum('planned_amount'))['total'] or 0
            ctx['total_actual'] = budget_heads.aggregate(total=Sum('actual_amount'))['total'] or 0
            ctx['budget_balance'] = ctx['total_planned'] - ctx['total_actual']
            if ctx['total_planned'] > 0:
                ctx['budget_percentage'] = (ctx['total_actual'] / ctx['total_planned']) * 100
            else:
                ctx['budget_percentage'] = 0
        else:
            ctx['active_fy_name'] = 'None'
            ctx['total_planned'] = 0
            ctx['total_actual'] = 0
            ctx['budget_balance'] = 0
            ctx['budget_percentage'] = 0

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