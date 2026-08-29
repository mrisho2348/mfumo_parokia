from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q, Sum
from django.utils import timezone
from django.utils.decorators import method_decorator
from django.views.generic import TemplateView
from django.shortcuts import get_object_or_404

from accounts.decorators import role_required
from fedha.models import Contribution
from liturujia.models import Sacrament
from wanajumuiya.models import Member


@method_decorator(role_required(allowed_user_types=['MEMBER']), name='dispatch')
class MemberDashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'member_panel/dashboard.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)

        # Get the Member profile linked to the logged-in user
        member = get_object_or_404(Member, user=self.request.user)

        # Contributions
        contributions = Contribution.objects.filter(member=member).order_by('-date')

        # Sacraments
        sacraments = Sacrament.objects.filter(member=member).order_by('-date')

        # Stats
        total_contributions = contributions.count()
        total_amount = contributions.aggregate(total=Sum('amount'))['total'] or 0

        # Recent contributions (last 6 months)
        six_months_ago = timezone.now().date() - timezone.timedelta(days=180)
        recent_contributions = contributions.filter(date__gte=six_months_ago)[:10]

        ctx.update({
            'member': member,
            'total_contributions': total_contributions,
            'total_amount': total_amount,
            'sacraments': sacraments[:5],  # Show last 5 sacraments
            'recent_contributions': recent_contributions,
        })
        return ctx


@method_decorator(role_required(allowed_user_types=['MEMBER']), name='dispatch')
class MemberContributionsView(LoginRequiredMixin, TemplateView):
    template_name = 'member_panel/contributions.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)

        member = get_object_or_404(Member, user=self.request.user)

        contributions = Contribution.objects.filter(member=member).select_related('budget_head').order_by('-date')

        # Filters
        search = self.request.GET.get('search', '').strip()
        contrib_type = self.request.GET.get('type', '')
        date_from = self.request.GET.get('date_from', '')
        date_to = self.request.GET.get('date_to', '')

        if search:
            contributions = contributions.filter(
                Q(receipt_number__icontains=search) |
                Q(remarks__icontains=search)
            )
        if contrib_type:
            contributions = contributions.filter(contribution_type=contrib_type)
        if date_from:
            contributions = contributions.filter(date__gte=date_from)
        if date_to:
            contributions = contributions.filter(date__lte=date_to)

        total_amount = contributions.aggregate(total=Sum('amount'))['total'] or 0

        ctx.update({
            'member': member,
            'contributions': contributions,
            'total_count': contributions.count(),
            'total_amount': total_amount,
            'contribution_types': Contribution.CONTRIBUTION_TYPES,
            'selected_type': contrib_type,
            'date_from': date_from,
            'date_to': date_to,
            'search_query': search,
        })
        return ctx