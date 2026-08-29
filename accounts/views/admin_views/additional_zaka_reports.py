# ============================================================
# ADDITIONAL ZAKA REPORTS - place these functions/views in the
# same file as ZakaAnalysisView (accounts/views/admin_views/reports.py)
# ============================================================

from django.db.models import Sum, Count, Q, F, FloatField, ExpressionWrapper, Case, When, Value
from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import get_object_or_404

from fedha.models import Contribution, CashbookEntry
from wanajumuiya.models import Community, Member

MONTH_CHOICES = [
    (1, 'Januari'), (2, 'Februari'), (3, 'Machi'), (4, 'Aprili'),
    (5, 'Mei'), (6, 'Juni'), (7, 'Julai'), (8, 'Agosti'),
    (9, 'Septemba'), (10, 'Oktoba'), (11, 'Novemba'), (12, 'Desemba'),
]


# ============================================================
# 1. NON-CONTRIBUTORS REPORT
# ============================================================

def community_noncontrib_summary(year, community_ids=None, month=None):
    """Per-community counts: registered, contributed, did-not-contribute, %."""
    contrib_filter = Q(household__member__contribution__contribution_type='ZAKA',
                        household__member__contribution__date__year=year)
    if month:
        contrib_filter &= Q(household__member__contribution__date__month=month)

    qs = Community.objects.all()
    if community_ids:
        qs = qs.filter(id__in=community_ids)

    qs = qs.annotate(
        total_members=Count('household__member', distinct=True),
        contributors=Count('household__member', filter=contrib_filter, distinct=True),
    ).annotate(
        non_contributors=F('total_members') - F('contributors'),
        non_contrib_pct=Case(
            When(total_members=0, then=Value(0.0)),
            default=ExpressionWrapper(
                (F('total_members') - F('contributors')) * 100.0 / F('total_members'),
                output_field=FloatField(),
            ),
        ),
    ).order_by('-non_contrib_pct')

    return qs


def community_noncontrib_detail(community_id, year, month=None):
    """Named list of members in one Jumuiya who gave nothing this period."""
    contrib_filter = Q(contribution__contribution_type='ZAKA', contribution__date__year=year)
    if month:
        contrib_filter &= Q(contribution__date__month=month)

    qs = Member.objects.filter(household__community_id=community_id).annotate(
        zaka_total=Sum('contribution__amount', filter=contrib_filter)
    ).filter(Q(zaka_total__isnull=True) | Q(zaka_total=0)).order_by('christian_name')

    return qs


class NonContributorsReportView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/non_contributors_report.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        year = int(self.request.GET.get('year', 2026))
        month = self.request.GET.get('month') or None
        month = int(month) if month else None
        selected_ids = self.request.GET.getlist('community')
        selected_ids = [int(c) for c in selected_ids if c.isdigit()]

        ctx['year'] = year
        ctx['month'] = month
        ctx['months_choices'] = MONTH_CHOICES
        ctx['communities'] = Community.objects.order_by('name')
        ctx['selected_communities'] = selected_ids

        if len(selected_ids) == 1:
            ctx['mode'] = 'detail'
            ctx['community'] = Community.objects.get(pk=selected_ids[0])
            ctx['members'] = community_noncontrib_detail(selected_ids[0], year, month)
        else:
            ctx['mode'] = 'summary'
            ctx['rows'] = community_noncontrib_summary(year, community_ids=selected_ids or None, month=month)

        return ctx


# ============================================================
# 2. COMMUNITY RANKING (PER-CAPITA)
# ============================================================

def community_ranking_report(year):
    qs = (
        Community.objects
        .annotate(
            total_zaka=Sum(
                'household__member__contribution__amount',
                filter=Q(
                    household__member__contribution__contribution_type='ZAKA',
                    household__member__contribution__date__year=year,
                ),
            ),
            total_members=Count('household__member', distinct=True),
            contributors=Count(
                'household__member',
                filter=Q(
                    household__member__contribution__contribution_type='ZAKA',
                    household__member__contribution__date__year=year,
                ),
                distinct=True,
            ),
        )
        .annotate(
            per_capita_all=Case(
                When(total_members=0, then=Value(0.0)),
                default=ExpressionWrapper(
                    F('total_zaka') * 1.0 / F('total_members'), output_field=FloatField()
                ),
            ),
            per_capita_contributors=Case(
                When(contributors=0, then=Value(0.0)),
                default=ExpressionWrapper(
                    F('total_zaka') * 1.0 / F('contributors'), output_field=FloatField()
                ),
            ),
        )
        .order_by('-per_capita_all')
    )
    return qs


class CommunityRankingReportView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/community_ranking_report.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        year = int(self.request.GET.get('year', 2026))
        ctx['year'] = year
        ctx['rows'] = community_ranking_report(year)
        return ctx


# ============================================================
# 3. LEADERBOARD (TOP CONTRIBUTORS / DROPPED OFF)
# ============================================================

def top_contributors(year, limit=20, community_id=None):
    qs = Member.objects.select_related('household__community').annotate(
        zaka_total=Sum('contribution__amount', filter=Q(
            contribution__contribution_type='ZAKA', contribution__date__year=year
        ))
    ).filter(zaka_total__gt=0)
    if community_id:
        qs = qs.filter(household__community_id=community_id)
    return qs.order_by('-zaka_total')[:limit]


def dropped_off_contributors(year):
    """Gave in H1 (Jan-Jun) but nothing in H2 (Jul-Dec)."""
    return Member.objects.select_related('household__community').annotate(
        h1_total=Sum('contribution__amount', filter=Q(
            contribution__contribution_type='ZAKA', contribution__date__year=year,
            contribution__date__month__lte=6,
        )),
        h2_total=Sum('contribution__amount', filter=Q(
            contribution__contribution_type='ZAKA', contribution__date__year=year,
            contribution__date__month__gte=7,
        )),
    ).filter(h1_total__gt=0).filter(
        Q(h2_total=0) | Q(h2_total__isnull=True)
    ).order_by('-h1_total')


class LeaderboardReportView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/leaderboard_report.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        year = int(self.request.GET.get('year', 2026))
        community_id = self.request.GET.get('community')
        community_id = int(community_id) if community_id and community_id.isdigit() else None
        limit = int(self.request.GET.get('limit', 20))

        ctx['year'] = year
        ctx['limit'] = limit
        ctx['communities'] = Community.objects.order_by('name')
        ctx['selected_community'] = community_id
        ctx['top_contributors'] = top_contributors(year, limit=limit, community_id=community_id)
        ctx['dropped_off'] = dropped_off_contributors(year)
        return ctx


# ============================================================
# 4. DATA INTEGRITY CHECK (ZAKA double-counting guard)
# ============================================================

def zaka_data_integrity_check(year):
    """
    Any CashbookEntry filed under a category whose name mentions Zaka
    should NOT exist - Zaka must live only in Contribution. If found,
    it's being double-counted somewhere in the financial reports.
    """
    suspicious_entries = CashbookEntry.objects.filter(
        category__name__icontains='zaka', date__year=year
    ).select_related('category')

    return {
        'has_issues': suspicious_entries.exists(),
        'entries': suspicious_entries,
        'total_double_counted': suspicious_entries.aggregate(t=Sum('amount'))['t'] or 0,
        'count': suspicious_entries.count(),
    }


class ZakaIntegrityCheckView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/zaka_integrity_check.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        year = int(self.request.GET.get('year', 2026))
        ctx['year'] = year
        ctx['check'] = zaka_data_integrity_check(year)
        return ctx


# ============================================================
# 5. MEMBER PERSONAL STATEMENT
# ============================================================

def member_zaka_statement(member_id, year):
    member = get_object_or_404(Member.objects.select_related('household__community'), pk=member_id)
    contributions = Contribution.objects.filter(
        member_id=member_id, contribution_type='ZAKA', date__year=year
    ).order_by('date')
    total = contributions.aggregate(t=Sum('amount'))['t'] or 0
    return {'member': member, 'contributions': contributions, 'total': total}


class MemberZakaStatementView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/member_zaka_statement.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        year = int(self.request.GET.get('year', 2026))
        member_id = self.request.GET.get('member')

        ctx['year'] = year
        ctx['members'] = Member.objects.select_related('household__community').order_by('christian_name')
        ctx['selected_member_id'] = int(member_id) if member_id and member_id.isdigit() else None

        if ctx['selected_member_id']:
            ctx['statement'] = member_zaka_statement(ctx['selected_member_id'], year)

        return ctx
