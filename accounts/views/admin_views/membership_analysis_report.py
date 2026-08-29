# ============================================================
# TAARIFA ZA WAUMINI (Membership Analysis) - per-community
# demographics, sacrament counts, and baptism levy tracking.
# Place in accounts/views/admin_views/reports.py.
# ============================================================

from django.db.models import Sum, Count, Q
from django.utils import timezone
from django.shortcuts import get_object_or_404
from wanajumuiya.models import Community, Household, Member
from fedha.models import FinancialYear, Contribution, BaptismLevyRate
from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin


AGE_BANDS = [
    ('0-15', 0, 15),
    ('16-30', 16, 30),
    ('31-45', 31, 45),
    ('46-55', 46, 55),
    ('56+', 56, None),
]


def _member_age(member):
    """Tumia date_of_birth kama ipo; la sivyo rudi kwenye Member.age (fallback)."""
    if member.date_of_birth:
        today = timezone.now().date()
        dob = member.date_of_birth
        return today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
    return member.age


def _age_bucket(age):
    if age is None:
        return None
    for label, low, high in AGE_BANDS:
        if high is None:
            if age >= low:
                return label
        elif low <= age <= high:
            return label
    return None


def membership_report(financial_year_id, community_ids=None):
    """Mstari mmoja kwa kila Jumuiya - demografia, sakramenti, na ada ya ubatizo."""
    financial_year = get_object_or_404(FinancialYear, pk=financial_year_id)

    communities = Community.objects.order_by('name')
    if community_ids:
        communities = communities.filter(id__in=community_ids)

    levy_rates = {
        lr.community_id: lr.amount_per_member
        for lr in BaptismLevyRate.objects.filter(financial_year=financial_year)
    }

    rows = []
    for community in communities:
        members = list(
            Member.objects.filter(household__community=community)
            .only('gender', 'date_of_birth', 'age', 'is_baptized',
                  'has_first_communion', 'is_confirmed', 'is_married')
        )

        male = female = 0
        age_counts = {label: 0 for label, _, _ in AGE_BANDS}
        baptized = not_baptized = communion = confirmed = married = 0

        for m in members:
            if m.gender == 'M':
                male += 1
            elif m.gender == 'F':
                female += 1

            bucket = _age_bucket(_member_age(m))
            if bucket:
                age_counts[bucket] += 1

            if m.is_baptized:
                baptized += 1
            else:
                not_baptized += 1
            if m.has_first_communion:
                communion += 1
            if m.is_confirmed:
                confirmed += 1
            if m.is_married:
                married += 1

        household_count = Household.objects.filter(community=community).count()

        levy_rate = levy_rates.get(community.id, 0)
        amount_expected = baptized * levy_rate  # live - inasasika yenyewe kila ubatizo mpya unapoongezwa

        amount_paid = Contribution.objects.filter(
            contribution_type='ADA_YA_UBATIZO',
            member__household__community=community,
            date__range=(financial_year.start_date, financial_year.end_date),
        ).aggregate(t=Sum('amount'))['t'] or 0

        balance = amount_expected - amount_paid  # chanya = deni lililobaki, hasi = kimezidi

        rows.append({
            'community': community,
            'male': male, 'female': female,
            'age_counts': age_counts,
            'baptized': baptized, 'not_baptized': not_baptized,
            'communion': communion, 'confirmed': confirmed, 'married': married,
            'total_members': len(members),
            'household_count': household_count,
            'levy_rate': levy_rate,
            'amount_expected': amount_expected,
            'amount_paid': amount_paid,
            'balance': balance,
        })

    totals = {
        'male': sum(r['male'] for r in rows),
        'female': sum(r['female'] for r in rows),
        'age_counts': {label: sum(r['age_counts'][label] for r in rows) for label, _, _ in AGE_BANDS},
        'baptized': sum(r['baptized'] for r in rows),
        'not_baptized': sum(r['not_baptized'] for r in rows),
        'communion': sum(r['communion'] for r in rows),
        'confirmed': sum(r['confirmed'] for r in rows),
        'married': sum(r['married'] for r in rows),
        'total_members': sum(r['total_members'] for r in rows),
        'household_count': sum(r['household_count'] for r in rows),
        'amount_expected': sum(r['amount_expected'] for r in rows),
        'amount_paid': sum(r['amount_paid'] for r in rows),
        'balance': sum(r['balance'] for r in rows),
    }

    return {'financial_year': financial_year, 'rows': rows, 'totals': totals}


# ------------------------------------------------------------
# VIEW
# ------------------------------------------------------------
class MembershipAnalysisView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/membership_analysis.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)

        fy_id = self.request.GET.get('financial_year')
        financial_year = get_object_or_404(FinancialYear, pk=fy_id) if fy_id else \
            (FinancialYear.objects.filter(is_active=True).first() or FinancialYear.objects.order_by('-start_date').first())

        selected_ids = self.request.GET.getlist('community')
        selected_ids = [int(c) for c in selected_ids if c.isdigit()]

        ctx['financial_years'] = FinancialYear.objects.order_by('-start_date')
        ctx['financial_year'] = financial_year
        ctx['communities'] = Community.objects.order_by('name')
        ctx['selected_communities'] = selected_ids
        ctx['age_bands'] = [label for label, _, _ in AGE_BANDS]

        if financial_year:
            ctx['report'] = membership_report(financial_year.id, community_ids=selected_ids or None)
        else:
            ctx['report'] = None

        return ctx
