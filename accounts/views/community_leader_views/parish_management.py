# community_leader/views.py
# (or wherever your community leader views are located)

from datetime import timedelta
from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q, Sum, Count
from django.db import transaction
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect
from django.views import View
from django.views.generic import TemplateView, CreateView, UpdateView
from django.utils import timezone
from django.utils.decorators import method_decorator

from accounts.decorators import role_required
from accounts.forms.community_leader_forms import (
    HouseholdPledgeForm,
    ScopedContributionForm,
    ScopedHouseholdForm,
    ScopedMemberForm,
)
from accounts.views.admin_views.member_levy_report import member_levy_report
from accounts.views.admin_views.zaka_analysis_report import MONTH_NAME_BY_NUM, MONTHS, QUARTERS, community_quarterly_zaka_report, community_zaka_report
from fedha.models import BudgetHead, CollectionBatch, Contribution, FinancialYear, HouseholdPledge
from liturujia.models import Sacrament
from wanajumuiya.models import Attendance, Community, Household, Member


def correct_levy_report_for_unbaptized(report):
    """
    A member who is not baptized has no baptism-levy obligation at all —
    they are not "amelipa kikamilifu" (paid in full), they are simply not
    applicable (haihusiki). member_levy_report() currently has no concept
    of "not applicable" and folds these members into the "balance == 0 ->
    fully paid" bucket, which both mislabels them individually and
    inflates the collection-rate / fully-paid-count stats shown to
    community leaders (see the "Amelipa Kikamilifu" badge bug on an
    unbaptized member).

    This recomputes the affected aggregates AFTER the fact, scoped to
    only baptized ("eligible") members, without needing to touch
    member_levy_report() itself. If the report's internal shape ever
    changes, this fails safe (leaves totals untouched) instead of
    breaking the page.
    """
    try:
        members = report['members']
        eligible = [m for m in members if m.get('baptized')]
        not_applicable = [m for m in members if not m.get('baptized')]

        fully_paid = [m for m in eligible if (m.get('balance') or 0) == 0]
        owing = [m for m in eligible if (m.get('balance') or 0) > 0]

        report['totals']['not_applicable_count'] = len(not_applicable)
        report['totals']['eligible_count'] = len(eligible)
        report['totals']['fully_paid_count'] = len(fully_paid)
        report['totals']['owing_count'] = len(owing)
        report['totals']['collection_rate'] = (
            round(len(fully_paid) / len(eligible) * 100, 1) if eligible else 0
        )
    except (KeyError, TypeError, AttributeError):
        # Report shape wasn't what we assumed here — leave totals as-is
        # rather than crash the page. The per-row template fix (showing
        # "Haihusiki" instead of "Amelipa Kikamilifu") still applies
        # regardless, since it only depends on m.baptized being present.
        pass
    return report


# ================================================================
#  MIXINS
# ================================================================

class CommunityLeaderQuerysetMixin:
    """Provide filtered querysets for the logged‑in community leader."""

    def owned_communities(self):
        return Community.objects.filter(leader=self.request.user)

    def owned_households(self):
        return Household.objects.filter(
            community__leader=self.request.user
        ).select_related('community__zone')

    def owned_members(self):
        return Member.objects.filter(
            household__community__leader=self.request.user
        ).select_related('household__community__zone')

    def owned_contributions(self):
        return Contribution.objects.filter(
            member__household__community__leader=self.request.user
        ).select_related('member__household__community', 'budget_head')

    def owned_pledges(self):
        return HouseholdPledge.objects.filter(
            household__community__leader=self.request.user
        ).select_related('household', 'financial_year')

    def owned_batches(self):
        return CollectionBatch.objects.filter(
            community__leader=self.request.user
        ).select_related('community')


class LeaderOnlyMixin(CommunityLeaderQuerysetMixin):
    """Ensure only COMMUNITY_LEADER users can access these views."""
    @method_decorator(role_required(allowed_user_types=['COMMUNITY_LEADER']))
    def dispatch(self, *args, **kwargs):
        return super().dispatch(*args, **kwargs)




# ================================================================
#  COMMUNITY VIEWS (Read‑only list of assigned communities)
# ================================================================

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


# ================================================================
#  HOUSEHOLD CRUD
# ================================================================

@method_decorator(role_required(allowed_user_types=['COMMUNITY_LEADER']), name='dispatch')
class CommunityLeaderHouseholdListView(LoginRequiredMixin, CommunityLeaderQuerysetMixin, TemplateView):
    template_name = 'community_leader_panel/household_list.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        households = self.owned_households()
        search = self.request.GET.get('search', '').strip()
        if search:
            households = households.filter(
                Q(head_of_household__icontains=search) |
                Q(phone__icontains=search) |
                Q(community__name__icontains=search)
            )
        ctx['households'] = households
        ctx['search_query'] = search
        ctx['total_households'] = households.count()
        ctx['total_members'] = self.owned_members().count()
        ctx['household_form'] = ScopedHouseholdForm()
        return ctx


@method_decorator(role_required(allowed_user_types=['COMMUNITY_LEADER']), name='dispatch')
class CommunityLeaderHouseholdDetailView(LoginRequiredMixin, CommunityLeaderQuerysetMixin, TemplateView):
    template_name = 'community_leader_panel/household_detail.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        household = get_object_or_404(self.owned_households(), pk=kwargs['pk'])
        members = Member.objects.filter(household=household).order_by('role_in_household', 'christian_name')
        contributions = Contribution.objects.filter(member__household=household).select_related('member', 'collection_batch').order_by('-date')
        ctx.update({
            'household': household,
            'members': members,
            'attendance_records': Attendance.objects.filter(member__household=household).select_related('member').order_by('-date')[:15],
            'contributions': contributions[:15],
            'contribution_total': contributions.aggregate(total=Sum('amount'))['total'] or 0,
            'pledges': HouseholdPledge.objects.filter(household=household).select_related('financial_year'),
        })
        return ctx


@method_decorator(role_required(allowed_user_types=['COMMUNITY_LEADER']), name='dispatch')
class CommunityLeaderHouseholdCRUDView(LoginRequiredMixin, CommunityLeaderQuerysetMixin, View):
    """AJAX CRUD for households (create, update, delete)."""

    def post(self, request):
        if request.headers.get('X-Requested-With') != 'XMLHttpRequest':
            return JsonResponse({'success': False, 'message': 'AJAX required'}, status=400)

        action = request.POST.get('action')

        if action == 'create':
            community = self.owned_communities().first()
            if not community:
                return JsonResponse({'success': False, 'message': 'Hujakabidhiwa Jumuiya yoyote.'})
            form = ScopedHouseholdForm(request.POST)
            if form.is_valid():
                household = form.save(commit=False)
                household.community = community
                household.save()
                return JsonResponse({'success': True, 'message': 'Kaya imesajiliwa.'})
            return JsonResponse({'success': False, 'errors': dict(form.errors)})

        household = get_object_or_404(self.owned_households(), pk=request.POST.get('id'))

        if action == 'update':
            form = ScopedHouseholdForm(request.POST, instance=household)
            if form.is_valid():
                form.save()
                return JsonResponse({'success': True, 'message': 'Kaya imesasishwa.'})
            return JsonResponse({'success': False, 'errors': dict(form.errors)})

        if action == 'delete':
            if household.member_set.exists():
                return JsonResponse({
                    'success': False,
                    'message': 'Huwezi kufuta kaya yenye waumini waliosajiliwa.'
                })
            household.delete()
            return JsonResponse({'success': True, 'message': 'Kaya imefutwa.'})

        return JsonResponse({'success': False, 'message': 'Kitendo batili.'}, status=400)


# ================================================================
#  MEMBER CRUD
# ================================================================

@method_decorator(role_required(allowed_user_types=['COMMUNITY_LEADER']), name='dispatch')
class CommunityLeaderMemberListView(LoginRequiredMixin, CommunityLeaderQuerysetMixin, TemplateView):
    template_name = 'community_leader_panel/member_list.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        members = self.owned_members()
        search = self.request.GET.get('search', '').strip()
        baptized_filter = self.request.GET.get('baptized')

        if search:
            members = members.filter(
                Q(christian_name__icontains=search) |
                Q(family_name__icontains=search) |
                Q(phone__icontains=search) |
                Q(household__head_of_household__icontains=search)
            )
        if baptized_filter in ('true', 'false'):
            members = members.filter(is_baptized=(baptized_filter == 'true'))

        # Get households once to avoid repeated DB hits
        households = self.owned_households()

        ctx.update({
            'members': members,
            'search_query': search,
            'selected_baptized': baptized_filter,
            'total_members': members.count(),
            'baptized_count': members.filter(is_baptized=True).count(),
            'confirmed_count': members.filter(is_confirmed=True).count(),
            'apostolate_count': members.filter(is_apostolate_member=True).count(),
            'total_households': households.count(),
            'member_form': ScopedMemberForm(households=households),
            'households': households,  # ← ADD THIS LINE
        })
        return ctx



@method_decorator(role_required(allowed_user_types=['COMMUNITY_LEADER']), name='dispatch')
class CommunityLeaderMemberDetailView(LoginRequiredMixin, CommunityLeaderQuerysetMixin, TemplateView):
    template_name = 'community_leader_panel/member_detail.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        member = get_object_or_404(self.owned_members(), pk=kwargs['pk'])
        
        # Contributions – already scoped by owned_members
        contributions = Contribution.objects.filter(member=member).select_related('collection_batch').order_by('-date')
        
        # Sacraments – show all sacraments for this member (read-only)
        sacraments = Sacrament.objects.filter(member=member).order_by('-date')
        
        # Total amount
        total_amount = contributions.aggregate(total=Sum('amount'))['total'] or 0
        
        ctx.update({
            'member': member,
            'contributions': contributions,
            'sacraments': sacraments,
            'total_amount': total_amount,
            'attendance': Attendance.objects.filter(member=member).order_by('-date'),  # optional
        })
        return ctx
    

@method_decorator(role_required(allowed_user_types=['COMMUNITY_LEADER']), name='dispatch')
class CommunityLeaderSacramentListView(LoginRequiredMixin, CommunityLeaderQuerysetMixin, TemplateView):
    """Read-only list of all sacraments for members in the leader's communities."""
    template_name = 'community_leader_panel/sacrament_list.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)

        # Base queryset: sacraments of members in owned communities
        sacraments = Sacrament.objects.filter(
            member__household__community__leader=self.request.user
        ).select_related('member__household__community__zone')

        # Apply filters
        search = self.request.GET.get('search', '').strip()
        sacrament_type = self.request.GET.get('type', '')

        if search:
            sacraments = sacraments.filter(
                Q(member__christian_name__icontains=search) |
                Q(member__family_name__icontains=search) |
                Q(minister__icontains=search) |
                Q(certificate_number__icontains=search)
            )

        if sacrament_type:
            sacraments = sacraments.filter(sacrament_type=sacrament_type)

        # Statistics by type (scoped)
        total_sacraments = sacraments.count()
        baptisms = sacraments.filter(sacrament_type='BAPTISM').count()
        first_communions = sacraments.filter(sacrament_type='FIRST_COMMUNION').count()
        confirmations = sacraments.filter(sacrament_type='CONFIRMATION').count()
        marriages = sacraments.filter(sacrament_type='MARRIAGE').count()

        ctx.update({
            'sacraments': sacraments.order_by('-date', 'member__christian_name'),
            'total_sacraments': total_sacraments,
            'baptisms': baptisms,
            'first_communions': first_communions,
            'confirmations': confirmations,
            'marriages': marriages,
            'sacrament_types': Sacrament.SACRAMENT_TYPES,
            'search_query': search,
            'selected_type': sacrament_type,
        })
        return ctx

@method_decorator(role_required(allowed_user_types=['COMMUNITY_LEADER']), name='dispatch')
class CommunityLeaderMemberCRUDView(LoginRequiredMixin, CommunityLeaderQuerysetMixin, View):
    """AJAX CRUD for members (create, update, delete)."""

    def post(self, request):
        if request.headers.get('X-Requested-With') != 'XMLHttpRequest':
            return JsonResponse({'success': False, 'message': 'AJAX required'}, status=400)

        action = request.POST.get('action')

        if action == 'create':
            form = ScopedMemberForm(request.POST, households=self.owned_households())
            if form.is_valid():
                form.save()
                return JsonResponse({'success': True, 'message': 'Muumini amesajiliwa.'})
            return JsonResponse({'success': False, 'errors': dict(form.errors)})

        member = get_object_or_404(self.owned_members(), pk=request.POST.get('id'))

        if action == 'update':
            form = ScopedMemberForm(request.POST, instance=member, households=self.owned_households())
            if form.is_valid():
                form.save()
                return JsonResponse({'success': True, 'message': 'Taarifa za muumini zimesasishwa.'})
            return JsonResponse({'success': False, 'errors': dict(form.errors)})

        if action == 'delete':
            member.delete()
            return JsonResponse({'success': True, 'message': 'Muumini amefutwa.'})

        return JsonResponse({'success': False, 'message': 'Kitendo batili.'}, status=400)


@method_decorator(role_required(allowed_user_types=['COMMUNITY_LEADER']), name='dispatch')
class CommunityLeaderZakaAnalysisView(LoginRequiredMixin, CommunityLeaderQuerysetMixin, TemplateView):
    """
    Zaka analysis for the leader's own communities.
    If the leader leads exactly one community, that community is used.
    If the leader leads multiple, the user can select one via a dropdown.
    """
    template_name = 'community_leader_panel/zaka_analysis.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)

        # Get the list of communities this leader leads
        communities = self.owned_communities().order_by('name')
        if not communities.exists():
            ctx['error'] = 'Hujakabidhiwa Jumuiya yoyote.'
            return ctx

        # If multiple communities, allow selection via GET parameter
        community_id = self.request.GET.get('community')
        if community_id and community_id.isdigit():
            community = communities.filter(pk=int(community_id)).first()
        else:
            community = communities.first()  # default to the first

        if not community:
            community = communities.first()

        year = int(self.request.GET.get('year', timezone.now().year))
        quarter_param = self.request.GET.get('quarter', '')  # '', '1', '2', '3', '4'

        # ---------------------------
        # 1. Build the report using the same functions as admin
        # ---------------------------
        if quarter_param in ('1', '2', '3', '4'):
            quarter = int(quarter_param)
            report = community_quarterly_zaka_report(community.id, year, quarter)
            period = 'quarterly'
            quarter_meta = QUARTERS[quarter]
            months = [(MONTH_NAME_BY_NUM[m], MONTH_NAME_BY_NUM[m].upper()) for m in QUARTERS[quarter]['months']]
            quarter_columns = [(f'quarter_{q}_total', QUARTERS[q]['label']) for q in range(1, quarter + 1)]
            selected_quarter = quarter_param
        else:
            report = community_zaka_report(community.id, year)
            period = 'annual'
            quarter_meta = None
            months = [(label, label.upper()) for _, label in MONTHS]
            quarter_columns = []
            selected_quarter = ''

        # ---------------------------
        # 2. Statistics: total amount, number of rows, etc.
        # ---------------------------
        total_amount = report['totals'].get('total', 0)
        rows_count = len(report['rows'])

        # ---------------------------
        # 3. Non‑contributors (members with zero total in the period)
        # ---------------------------
        # We'll compute this by checking each member's total from the report
        # But we can also get them directly from the database.
        from django.db.models import Sum, Q
        member_ids_with_contribution = Contribution.objects.filter(
            contribution_type='ZAKA',
            date__year=year,
            member__household__community=community
        ).values_list('member_id', flat=True).distinct()

        # If quarter selected, further filter by months
        if quarter_param in ('1', '2', '3', '4'):
            q_months = QUARTERS[int(quarter_param)]['months']
            member_ids_with_contribution = Contribution.objects.filter(
                contribution_type='ZAKA',
                date__year=year,
                date__month__in=q_months,
                member__household__community=community
            ).values_list('member_id', flat=True).distinct()

        non_contributors = Member.objects.filter(
            household__community=community
        ).exclude(id__in=member_ids_with_contribution).order_by('christian_name')

        total_members = Member.objects.filter(household__community=community).count()
        contributors_count = member_ids_with_contribution.count()
        non_contributors_count = non_contributors.count()
        participation_rate = (contributors_count / total_members * 100) if total_members else 0

        # For monthly totals in the footer, we'll compute per month from the report's totals
        # But the report totals already contain the monthly sums (keys are month names like 'january', 'february'...)
        # We'll pass them as a dict.
        monthly_totals = {}
        if period == 'annual':
            for m_num, m_name in MONTHS:
                monthly_totals[m_name] = report['totals'].get(m_name, 0)
        else:
            # quarterly: only the three months in that quarter
            for m in QUARTERS[int(quarter_param)]['months']:
                month_name = MONTH_NAME_BY_NUM[m]
                monthly_totals[month_name] = report['totals'].get(month_name, 0)

        # Convert month names to uppercase for display in the table foot
        month_labels_uppercase = {m_name: m_name.upper() for m_name in monthly_totals.keys()}

        # ---------------------------
        # 4. Populate context
        # ---------------------------
        ctx.update({
            'community': community,
            'communities': communities,  # for dropdown if multiple
            'year': year,
            'selected_quarter': selected_quarter,
            'period': period,
            'quarter_meta': quarter_meta,
            'months': months,            # list of (key, label) for columns
            'quarter_columns': quarter_columns,
            'report': report,            # rows and totals
            'total_amount': total_amount,
            'rows_count': rows_count,
            'non_contributors': non_contributors,
            'total_members': total_members,
            'contributors_count': contributors_count,
            'non_contributors_count': non_contributors_count,
            'participation_rate': participation_rate,
            'monthly_totals': monthly_totals,
            'month_labels_uppercase': month_labels_uppercase,
            'quarters': QUARTERS,        # for the filter dropdown
        })
        return ctx


@method_decorator(role_required(allowed_user_types=['COMMUNITY_LEADER']), name='dispatch')
class CommunityLeaderMemberLevyAnalysisView(LoginRequiredMixin, CommunityLeaderQuerysetMixin, TemplateView):
    """
    Member-level baptism levy analysis for the leader's own communities.
    Shows each member's expected levy, paid amount, and balance.
    Read-only – no add/edit/delete actions.
    """
    template_name = 'community_leader_panel/member_levy_analysis.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)

        # Get the leader's communities (only those they lead)
        communities = self.owned_communities().order_by('name')
        if not communities.exists():
            ctx['error'] = 'Hujakabidhiwa Jumuiya yoyote.'
            return ctx

        # Allow filtering by specific community (if multiple)
        community_ids = self.request.GET.getlist('community')
        if community_ids:
            community_ids = [int(c) for c in community_ids if c.isdigit()]
            # Ensure the selected communities are within the leader's scope
            community_ids = list(communities.filter(id__in=community_ids).values_list('id', flat=True))
        else:
            community_ids = list(communities.values_list('id', flat=True))

        # Financial year
        fy_id = self.request.GET.get('financial_year')
        financial_year = get_object_or_404(FinancialYear, pk=fy_id) if fy_id else \
            FinancialYear.objects.filter(is_active=True).first() or \
            FinancialYear.objects.order_by('-start_date').first()

        status = self.request.GET.get('status') or None
        search = self.request.GET.get('search') or None

        # 'not_applicable' (Haihusiki) is a status this view adds on top —
        # member_levy_report() itself doesn't know about it, so don't pass
        # it through; fetch everyone and filter locally instead (below).
        backend_status = None if status == 'not_applicable' else status

        # Generate the report using the same function as admin
        report = member_levy_report(
            financial_year.id,
            community_ids=community_ids or None,
            status=backend_status,
            search=search,
        ) if financial_year else None

        if report:
            report = correct_levy_report_for_unbaptized(report)
            if status == 'not_applicable':
                try:
                    report['members'] = [m for m in report['members'] if not m.get('baptized')]
                except (KeyError, TypeError, AttributeError):
                    pass
        ctx['report'] = report

        ctx['financial_years'] = FinancialYear.objects.order_by('-start_date')
        ctx['selected_fy_id'] = financial_year.id if financial_year else None
        ctx['communities'] = communities
        ctx['selected_communities'] = community_ids
        ctx['selected_status'] = status or ''
        ctx['search_query'] = search or ''

        return ctx

# ================================================================
#  CONTRIBUTION LIST (Read‑only)
# ================================================================

@method_decorator(role_required(allowed_user_types=['COMMUNITY_LEADER']), name='dispatch')
class CommunityLeaderContributionListView(LoginRequiredMixin, CommunityLeaderQuerysetMixin, TemplateView):
    template_name = 'community_leader_panel/contribution_list.html'
 
    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
 
        # 1. Scoped contributions with select_related for performance
        contributions = self.owned_contributions().select_related(
            'member__household__community', 'budget_head'
        ).order_by('-date')
 
        # 2. Jumuiya - kiongozi anaweza kuwa na Jumuiya moja au zaidi.
        #    Kichujio hiki kinaonekana kwenye template TU kama ana zaidi ya moja.
        communities = self.owned_communities().order_by('name')
        selected_community_ids = self.request.GET.getlist('community')
        selected_community_ids = [int(c) for c in selected_community_ids if c.isdigit()]
        if selected_community_ids:
            # Hakikisha Jumuiya alizochagua ziko ndani ya wigo wake pekee
            selected_community_ids = list(
                communities.filter(id__in=selected_community_ids).values_list('id', flat=True)
            )
            contributions = contributions.filter(
                member__household__community_id__in=selected_community_ids
            )
 
        # 3. Aina ya Mchango
        selected_type = self.request.GET.get('type', '').strip()
        if selected_type:
            contributions = contributions.filter(contribution_type=selected_type)
 
        # 4. Kuanzia / Hadi Tarehe
        date_from = self.request.GET.get('date_from', '').strip()
        date_to = self.request.GET.get('date_to', '').strip()
        if date_from:
            contributions = contributions.filter(date__gte=date_from)
        if date_to:
            contributions = contributions.filter(date__lte=date_to)
 
        # 5. Tafuta kwa maandishi (ilivyokuwepo tayari)
        search = self.request.GET.get('search', '').strip()
        if search:
            contributions = contributions.filter(
                Q(receipt_number__icontains=search) |
                Q(member__christian_name__icontains=search) |
                Q(member__family_name__icontains=search) |
                Q(remarks__icontains=search)
            )
 
        # 6. Members for the dropdown - only those in the leader's communities
        members = self.owned_members().select_related('household__community').order_by('christian_name')
 
        # 7. Budget heads for the active financial year (for modal dropdowns)
        try:
            active_fy = FinancialYear.objects.get(is_active=True)
            budget_heads = BudgetHead.objects.filter(financial_year=active_fy).order_by('name')
        except (FinancialYear.DoesNotExist, FinancialYear.MultipleObjectsReturned):
            budget_heads = BudgetHead.objects.none()
 
        # 8. Contribution types (from the model)
        contribution_types = Contribution.CONTRIBUTION_TYPES
 
        ctx.update({
            'contributions': contributions,
            'communities': communities,
            'selected_communities': selected_community_ids,
            'selected_type': selected_type,
            'date_from': date_from,
            'date_to': date_to,
            'search_query': search,
            'total_count': contributions.count(),
            'total_amount': contributions.aggregate(total=Sum('amount'))['total'] or 0,
            'members': members,
            'budget_heads': budget_heads,
            'contribution_types': contribution_types,
        })
        return ctx


@method_decorator(role_required(allowed_user_types=['COMMUNITY_LEADER']), name='dispatch')
class CommunityLeaderContributionCRUDView(LoginRequiredMixin, CommunityLeaderQuerysetMixin, View):
    """AJAX CRUD for contributions (create, update, delete) – scoped to leader's communities."""

    def post(self, request):
        if request.headers.get('X-Requested-With') != 'XMLHttpRequest':
            return JsonResponse({'success': False, 'message': 'AJAX required'}, status=400)

        action = request.POST.get('action')
        if action == 'create':
            return self._create(request)
        elif action == 'update':
            return self._update(request)
        elif action == 'delete':
            return self._delete(request)
        return JsonResponse({'success': False, 'message': 'Kitendo batili.'}, status=400)

    def _create(self, request):
        form = ScopedContributionForm(request.POST, members=self.owned_members())
        if form.is_valid():
            contribution = form.save()
            return JsonResponse({
                'success': True,
                'message': f'Mchango wa TZS {contribution.amount:,.2f} kutoka {contribution.member.christian_name} umerekodiwa.',
                'contribution': {
                    'id': contribution.pk,
                    'member': f"{contribution.member.christian_name} {contribution.member.family_name}".strip(),
                    'type': contribution.get_contribution_type_display(),
                    'budget_head': contribution.budget_head.name if contribution.budget_head else 'N/A',
                    'amount': float(contribution.amount),
                    'date': contribution.date.strftime('%Y-%m-%d'),
                    'receipt': contribution.receipt_number,
                }
            })
        return JsonResponse({'success': False, 'errors': dict(form.errors)})

    def _update(self, request):
        contrib_id = request.POST.get('id')
        if not contrib_id:
            return JsonResponse({'success': False, 'message': 'ID ya mchango inahitajika.'})
        contribution = get_object_or_404(self.owned_contributions(), pk=contrib_id)
        form = ScopedContributionForm(request.POST, instance=contribution, members=self.owned_members())
        if form.is_valid():
            contribution = form.save()
            return JsonResponse({
                'success': True,
                'message': f'Mchango wa {contribution.member.christian_name} umesasishwa.',
                'contribution': {
                    'id': contribution.pk,
                    'member': f"{contribution.member.christian_name} {contribution.member.family_name}".strip(),
                    'type': contribution.get_contribution_type_display(),
                    'budget_head': contribution.budget_head.name if contribution.budget_head else 'N/A',
                    'amount': float(contribution.amount),
                    'date': contribution.date.strftime('%Y-%m-%d'),
                    'receipt': contribution.receipt_number,
                }
            })
        return JsonResponse({'success': False, 'errors': dict(form.errors)})

    def _delete(self, request):
        contrib_id = request.POST.get('id')
        if not contrib_id:
            return JsonResponse({'success': False, 'message': 'ID ya mchango inahitajika.'})
        contribution = get_object_or_404(self.owned_contributions(), pk=contrib_id)
        try:
            contribution.delete()
            return JsonResponse({'success': True, 'message': 'Mchango umefutwa.'})
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)})

# ================================================================
#  BATCH (COLLECTION BATCH) MANAGEMENT
# ================================================================

@method_decorator(role_required(allowed_user_types=['COMMUNITY_LEADER']), name='dispatch')
class CommunityLeaderBatchListView(LoginRequiredMixin, CommunityLeaderQuerysetMixin, TemplateView):
    template_name = 'community_leader_panel/batch_list.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['batches'] = self.owned_batches().prefetch_related('contributions')
        return ctx

    def post(self, request, *args, **kwargs):
        community = self.owned_communities().filter(pk=request.POST.get('community')).first() or self.owned_communities().first()
        if not community:
            messages.error(request, 'Huna Jumuiya iliyokabidhiwa.')
            return redirect('community_leader:batches')

        batch = CollectionBatch.objects.create(
            community=community,
            created_by=request.user,
            notes=request.POST.get('notes', '')
        )
        messages.success(request, f'Rasimu ya makusanyo #{batch.pk} imefunguliwa.')
        return redirect('community_leader:batch_detail', pk=batch.pk)


@method_decorator(role_required(allowed_user_types=['COMMUNITY_LEADER']), name='dispatch')
class CommunityLeaderBatchDetailView(LoginRequiredMixin, CommunityLeaderQuerysetMixin, TemplateView):
    template_name = 'community_leader_panel/batch_detail.html'

    def get_batch(self):
        return get_object_or_404(self.owned_batches(), pk=self.kwargs['pk'])

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        batch = self.get_batch()
        ctx.update({
            'batch': batch,
            'contributions': batch.contributions.select_related('member').all(),
            'form': ScopedContributionForm(members=self.owned_members()),
            'members': self.owned_members(),
        })
        return ctx

    def post(self, request, *args, **kwargs):
        batch = self.get_batch()
        if batch.status != 'DRAFT':
            messages.error(request, 'Batch hii haiwezi kubadilishwa baada ya kuwasilishwa.')
            return redirect(request.path)

        if request.POST.get('action') == 'submit':
            if not batch.contributions.exists():
                messages.error(request, 'Ongeza angalau mchango mmoja kwanza.')
            else:
                batch.status = 'SUBMITTED'
                batch.submitted_at = timezone.now()
                batch.save(update_fields=['status', 'submitted_at', 'updated_at'])
                messages.success(request, 'Makusanyo yamewasilishwa kwa mhasibu ili yaidhinishwe.')
        else:
            form = ScopedContributionForm(request.POST, members=self.owned_members())
            if form.is_valid():
                contribution = form.save(commit=False)
                contribution.collection_batch = batch
                contribution.save()
                messages.success(request, 'Mchango umeongezwa kwenye batch.')
            else:
                messages.error(request, 'Rekebisha makosa kwenye fomu ya mchango.')

        return redirect(request.path)


# ================================================================
#  HOUSEHOLD PLEDGES
# ================================================================

@method_decorator(role_required(allowed_user_types=['COMMUNITY_LEADER']), name='dispatch')
class CommunityLeaderPledgeListView(LoginRequiredMixin, CommunityLeaderQuerysetMixin, TemplateView):
    template_name = 'community_leader_panel/pledge_list.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['pledges'] = self.owned_pledges()
        ctx['form'] = HouseholdPledgeForm(households=self.owned_households())
        return ctx

    def post(self, request, *args, **kwargs):
        form = HouseholdPledgeForm(request.POST, households=self.owned_households())
        if form.is_valid():
            pledge = form.save(commit=False)
            pledge.created_by = request.user
            pledge.save()
            messages.success(request, 'Ahadi imehifadhiwa.')
        else:
            messages.error(request, 'Rekebisha makosa; kaya na mwaka vinaweza kuwa tayari vina ahadi.')
        return redirect('community_leader:pledges')


# ================================================================
#  TITHE COMPLIANCE REPORT
# ================================================================

@method_decorator(role_required(allowed_user_types=['COMMUNITY_LEADER']), name='dispatch')
class CommunityLeaderTitheComplianceView(LoginRequiredMixin, CommunityLeaderQuerysetMixin, TemplateView):
    template_name = 'community_leader_panel/tithe_compliance.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        months = max(1, int(self.request.GET.get('months', 3) or 3))
        since = timezone.localdate() - timedelta(days=months * 30)

        paid_households = Contribution.objects.filter(
            member__household__community__leader=self.request.user,
            contribution_type='ZAKA',
            date__gte=since,
        ).values_list('member__household_id', flat=True).distinct()

        compliant_households = self.owned_households().filter(pk__in=paid_households)
        non_compliant_households = self.owned_households().exclude(pk__in=paid_households)

        ctx.update({
            'months': months,
            'since': since,
            'compliant_households': compliant_households,
            'non_compliant_households': non_compliant_households,
            'total_non_compliant': non_compliant_households.count(),
            'total_households': self.owned_households().count(),
        })
        return ctx