from datetime import timedelta

from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Count, Sum
from django.utils import timezone
from django.utils.decorators import method_decorator
from django.views.generic import TemplateView
from django.shortcuts import get_object_or_404, redirect
from accounts.decorators import role_required
from accounts.views.community_leader_views.parish_management import CommunityLeaderQuerysetMixin
from fedha.models import Contribution
from wanajumuiya.models import Community, Household, Member


@method_decorator(role_required(allowed_user_types=['COMMUNITY_LEADER']), name='dispatch')
class CommunityLeaderDashboardView(LoginRequiredMixin, CommunityLeaderQuerysetMixin, TemplateView):
    template_name = 'community_leader_panel/dashboard.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)

        communities = self.owned_communities()
        members = self.owned_members()
        households = self.owned_households()
        contributions = self.owned_contributions()

        # Basic stats
        ctx['total_communities'] = communities.count()
        ctx['total_households'] = households.count()
        ctx['total_members'] = members.count()
        ctx['total_contributions'] = contributions.count()
        ctx['total_amount'] = contributions.aggregate(total=Sum('amount'))['total'] or 0
        ctx['baptized_members'] = members.filter(is_baptized=True).count()
        ctx['confirmed_members'] = members.filter(is_confirmed=True).count()
        ctx['apostolate_members'] = members.filter(is_apostolate_member=True).count()

        # Communities with counts – using correct reverse relation names
        annotated_communities = communities.annotate(
            household_count=Count('household', distinct=True),          # Community -> Household (reverse: household)
            member_count=Count('household__member', distinct=True),    # Community -> Household -> Member
        )
        ctx['communities'] = annotated_communities

        # Recent members (last 7 days)
        week_ago = timezone.now().date() - timedelta(days=7)
        ctx['recent_members'] = members.filter(created_at__date__gte=week_ago).order_by('-created_at')[:10]

        # Recent contributions (last 7 days)
        ctx['recent_contributions'] = contributions.filter(date__gte=week_ago).order_by('-date')[:10]

        # Top households by member count – using correct reverse relation
        ctx['top_households'] = households.annotate(
            member_count=Count('member')   # Household -> Member (reverse: member)
        ).order_by('-member_count')[:5]

        return ctx


@method_decorator(role_required(allowed_user_types=['COMMUNITY_LEADER']), name='dispatch')
class CommunityLeaderCommunityListView(LoginRequiredMixin, CommunityLeaderQuerysetMixin, TemplateView):
    template_name = 'community_leader_panel/community_list.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        communities = self.owned_communities().annotate(
            household_count=Count('household', distinct=True),
            member_count=Count('household__member', distinct=True),
        )
        ctx['communities'] = communities
        ctx['total_communities'] = communities.count()
        ctx['total_households'] = communities.aggregate(total=Sum('household_count'))['total'] or 0
        ctx['total_members'] = communities.aggregate(total=Sum('member_count'))['total'] or 0
        # Search filter (optional)
        search = self.request.GET.get('search', '').strip()
        if search:
            communities = communities.filter(name__icontains=search)
            ctx['communities'] = communities
            ctx['search_query'] = search
        return ctx    


@method_decorator(role_required(allowed_user_types=['COMMUNITY_LEADER']), name='dispatch')
class CommunityLeaderCommunityDetailView(LoginRequiredMixin, CommunityLeaderQuerysetMixin, TemplateView):
    template_name = 'community_leader_panel/community_detail.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        community = get_object_or_404(self.owned_communities(), pk=kwargs['pk'])
        households = Household.objects.filter(community=community).annotate(
            member_count=Count('member')
        ).order_by('head_of_household')
        members = Member.objects.filter(household__community=community).select_related('household')
        ctx.update({
            'community': community,
            'households': households,
            'members': members,
            'total_households': households.count(),
            'total_members': members.count(),
            'baptized_count': members.filter(is_baptized=True).count(),
        })
        return ctx    