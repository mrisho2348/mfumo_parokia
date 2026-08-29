# ============================================================
# UCHAMBUZI WA ADA KWA MUUMINI (Member-level Baptism Levy Analysis)
# Ni "drill-down" ya membership_report() - badala ya mstari
# mmoja kwa Jumuiya, kila mstari ni Muumini mmoja mmoja.
# Place in accounts/views/admin_views/reports.py, karibu na
# MembershipAnalysisView (inatumia BaptismLevyRate na Contribution
# yale yale).
# ============================================================

from django.db.models import Sum, Q
from django.shortcuts import get_object_or_404
from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin

from wanajumuiya.models import Community, Member
from fedha.models import FinancialYear, Contribution, BaptismLevyRate


def member_levy_report(financial_year_id, community_ids=None, status=None, search=None):
    """
    Mstari mmoja kwa kila Muumini - ada ya ubatizo inayopaswa (kulingana
    na hali ya sasa ya ubatizo x kiwango cha Jumuiya yake) dhidi ya
    iliyolipwa kwa Mwaka wa Fedha uliochaguliwa.

    status: 'paid' | 'owing' | 'excess' | None - huchuja baada ya
    salio kuhesabiwa (ni bei nafuu zaidi ku-filter kwa Python hapa
    kuliko kujenga annotate ngumu ya SQL kwa balance inayotegemea
    is_baptized ya sasa).
    """
    financial_year = get_object_or_404(FinancialYear, pk=financial_year_id)

    levy_rates = {
        lr.community_id: lr.amount_per_member
        for lr in BaptismLevyRate.objects.filter(financial_year=financial_year)
    }

    members_qs = Member.objects.select_related('household__community').only(
        'christian_name', 'family_name', 'card_number', 'is_baptized',
        'household__id', 'household__community__id', 'household__community__name',
    )

    if community_ids:
        members_qs = members_qs.filter(household__community_id__in=community_ids)

    if search:
        members_qs = members_qs.filter(
            Q(christian_name__icontains=search) |
            Q(family_name__icontains=search) |
            Q(card_number__icontains=search)
        )

    members_qs = members_qs.order_by(
        'household__community__name', 'christian_name', 'family_name'
    )

    member_ids = list(members_qs.values_list('id', flat=True))

    # Kuchota kiasi kilicholipwa kwa kila muumini kwa query MOJA (kuzuia N+1),
    # badala ya kupiga Sum() ndani ya loop kwa kila muumini.
    paid_map = {
        row['member_id']: row['total']
        for row in Contribution.objects.filter(
            contribution_type='ADA_YA_UBATIZO',
            member_id__in=member_ids,
            date__range=(financial_year.start_date, financial_year.end_date),
        ).values('member_id').annotate(total=Sum('amount'))
    }

    members_data = []
    community_totals = {}  # community_id -> {'name', 'expected', 'paid'}

    for m in members_qs:
        household = m.household
        community = household.community if household else None
        community_id = community.id if community else None
        community_name = community.name if community else 'Hana Jumuiya'

        levy_rate = levy_rates.get(community_id, 0) if community_id else 0
        # Ada inayopaswa inafuata Kanuni ile ile ya membership_report():
        # inategemea hali ya SASA ya ubatizo, hivyo inasasika yenyewe.
        amount_expected = levy_rate if m.is_baptized else 0
        amount_paid = paid_map.get(m.id, 0)
        balance = amount_expected - amount_paid  # chanya = deni, hasi = kimezidi

        if status == 'paid' and balance != 0:
            continue
        if status == 'owing' and balance <= 0:
            continue
        if status == 'excess' and balance >= 0:
            continue

        members_data.append({
            'id': m.id,
            'christian_name': m.christian_name,
            'family_name': m.family_name,
            'card_number': m.card_number,
            'community_name': community_name,
            'baptized': m.is_baptized,
            'amount_expected': amount_expected,
            'amount_paid': amount_paid,
            'balance': balance,
        })

        if community_id:
            ct = community_totals.setdefault(
                community_id, {'name': community_name, 'expected': 0, 'paid': 0}
            )
            ct['expected'] += amount_expected
            ct['paid'] += amount_paid

    total_expected = sum(m['amount_expected'] for m in members_data)
    total_paid = sum(m['amount_paid'] for m in members_data)
    owing = [m for m in members_data if m['balance'] > 0]
    excess = [m for m in members_data if m['balance'] < 0]
    fully_paid = [m for m in members_data if m['balance'] == 0]

    collection_rate = (float(total_paid) / float(total_expected) * 100) if total_expected else 100.0

    top_debtors = sorted(owing, key=lambda m: m['balance'], reverse=True)[:10]

    community_collection_rates = sorted(
        [
            {
                'name': ct['name'],
                'rate': (float(ct['paid']) / float(ct['expected']) * 100) if ct['expected'] else 100.0,
            }
            for ct in community_totals.values()
        ],
        key=lambda c: c['rate'],  # zenye deni kubwa zaidi (asilimia ndogo) juu
    )

    totals = {
        'member_count': len(members_data),
        'fully_paid_count': len(fully_paid),
        'owing_count': len(owing),
        'excess_count': len(excess),
        'collection_rate': collection_rate,
        'total_expected': total_expected,
        'total_paid': total_paid,
        'total_owed': sum(m['balance'] for m in owing),
        'total_excess': abs(sum(m['balance'] for m in excess)),
    }

    return {
        'financial_year': financial_year,
        'members': members_data,
        'top_debtors': top_debtors,
        'community_collection_rates': community_collection_rates,
        'totals': totals,
    }


# ------------------------------------------------------------
# VIEW
# ------------------------------------------------------------
class MemberLevyAnalysisView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/member_levy_analysis.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)

        fy_id = self.request.GET.get('financial_year')
        financial_year = get_object_or_404(FinancialYear, pk=fy_id) if fy_id else \
            (FinancialYear.objects.filter(is_active=True).first()
             or FinancialYear.objects.order_by('-start_date').first())

        selected_ids = self.request.GET.getlist('community')
        selected_ids = [int(c) for c in selected_ids if c.isdigit()]
        status = self.request.GET.get('status') or None
        search = self.request.GET.get('search') or None

        ctx['financial_years'] = FinancialYear.objects.order_by('-start_date')
        ctx['selected_fy_id'] = financial_year.id if financial_year else None
        ctx['communities'] = Community.objects.order_by('name')
        ctx['selected_communities'] = selected_ids
        ctx['selected_status'] = status or ''
        ctx['search_query'] = search or ''

        if financial_year:
            ctx['report'] = member_levy_report(
                financial_year.id,
                community_ids=selected_ids or None,
                status=status,
                search=search,
            )
        else:
            ctx['report'] = None

        return ctx
