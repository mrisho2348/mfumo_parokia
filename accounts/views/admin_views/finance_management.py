from datetime import datetime

from django.views.generic import TemplateView
from django.views import View
from django.db.models import Q, Sum, F, Count
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from django.contrib.auth.mixins import LoginRequiredMixin
from django.utils.decorators import method_decorator
from accounts.decorators import role_required
from accounts.forms.admin_forms.budget_head_forms import BudgetHeadForm, CashbookEntryForm
from accounts.forms.admin_forms.contribution_forms import CashCategoryForm, ContributionForm
from fedha.models import BaptismLevyRate, BudgetHead, CashCategory, CashbookEntry, Contribution, FinancialYear
from accounts.forms.admin_forms.financial_year_forms import BaptismLevyRateForm, FinancialYearForm
from wanajumuiya.models import Community, Member

@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class FinancialYearListView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/financial_year_list.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        active_filter = self.request.GET.get('active')
        search = self.request.GET.get('search', '')

        years = FinancialYear.objects.order_by('-start_date')
        if active_filter == 'yes':
            years = years.filter(is_active=True)
        elif active_filter == 'no':
            years = years.filter(is_active=False)
        if search:
            years = years.filter(Q(name__icontains=search))

        ctx['years'] = years
        ctx['total_years'] = years.count()
        ctx['active_count'] = FinancialYear.objects.filter(is_active=True).count()
        ctx['inactive_count'] = FinancialYear.objects.filter(is_active=False).count()
        return ctx


@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class FinancialYearCRUDView(LoginRequiredMixin, View):
    
    def post(self, request):
        action = request.POST.get('action')
        is_ajax = request.headers.get('X-Requested-With') == 'XMLHttpRequest'
        if not is_ajax:
            return JsonResponse({'success': False, 'message': 'AJAX required'})
        
        if action == 'create':
            return self._create(request)
        elif action == 'update':
            return self._update(request)
        elif action == 'delete':
            return self._delete(request)
        else:
            return JsonResponse({'success': False, 'message': 'Invalid action'})
    
    def _create(self, request):
        form = FinancialYearForm(request.POST)
        if form.is_valid():
            try:
                fy = form.save()
                return JsonResponse({
                    'success': True,
                    'message': f'Financial year "{fy.name}" created successfully.',
                    'year': {'id': fy.pk, 'name': fy.name, 'is_active': fy.is_active}
                })
            except Exception as e:
                return JsonResponse({'success': False, 'message': str(e)})
        else:
            return JsonResponse({
                'success': False,
                'message': 'Please correct the errors below.',
                'errors': dict(form.errors)
            })
    
    def _update(self, request):
        year_id = request.POST.get('id')
        if not year_id:
            return JsonResponse({'success': False, 'message': 'Year ID required'})
        year = get_object_or_404(FinancialYear, pk=year_id)
        form = FinancialYearForm(request.POST, instance=year)
        if form.is_valid():
            try:
                fy = form.save()
                return JsonResponse({
                    'success': True,
                    'message': f'Financial year "{fy.name}" updated successfully.',
                    'year': {'id': fy.pk, 'name': fy.name, 'is_active': fy.is_active}
                })
            except Exception as e:
                return JsonResponse({'success': False, 'message': str(e)})
        else:
            return JsonResponse({
                'success': False,
                'message': 'Please correct the errors below.',
                'errors': dict(form.errors)
            })
    
    def _delete(self, request):
        year_id = request.POST.get('id')
        if not year_id:
            return JsonResponse({'success': False, 'message': 'Year ID required'})
        year = get_object_or_404(FinancialYear, pk=year_id)
        try:
            year_name = year.name
            year.delete()
            return JsonResponse({'success': True, 'message': f'Financial year "{year_name}" deleted.'})
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)})
        

@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class BudgetHeadListView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/budget_head_list.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        year_id = self.request.GET.get('year')
        search = self.request.GET.get('search', '')

        budget_heads = BudgetHead.objects.select_related('financial_year').order_by('financial_year', 'name')
        if year_id:
            budget_heads = budget_heads.filter(financial_year_id=year_id)
        if search:
            budget_heads = budget_heads.filter(Q(name__icontains=search))

        ctx['budget_heads'] = budget_heads
        ctx['financial_years'] = FinancialYear.objects.order_by('-start_date')
        ctx['selected_year'] = int(year_id) if year_id else None
        ctx['search_query'] = search

        # 1. Kupiga hesabu ya jumla ya Planned Amount kutoka kwenye database direct
        total_planned = budget_heads.aggregate(total_planned=Sum('planned_amount'))['total_planned'] or 0
        
        # 2. Kupiga hesabu ya jumla ya Actual Amount (kwa sababu ni @property ya live, tunai-loop)
        total_actual = sum(budget.actual_amount for budget in budget_heads)
        
        ctx['total_planned'] = total_planned
        ctx['total_actual'] = total_actual
        ctx['total_balance'] = total_planned - total_actual
        ctx['overall_percentage'] = (total_actual / total_planned * 100) if total_planned > 0 else 0

        return ctx


@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class BudgetHeadCRUDView(LoginRequiredMixin, View):
    
    def post(self, request):
        action = request.POST.get('action')
        is_ajax = request.headers.get('X-Requested-With') == 'XMLHttpRequest'
        if not is_ajax:
            return JsonResponse({'success': False, 'message': 'AJAX required'})
        
        if action == 'create':
            return self._create(request)
        elif action == 'update':
            return self._update(request)
        elif action == 'delete':
            return self._delete(request)
        else:
            return JsonResponse({'success': False, 'message': 'Invalid action'})
    
    def _create(self, request):
        form = BudgetHeadForm(request.POST)
        if form.is_valid():
            try:
                budget = form.save()
                return JsonResponse({
                    'success': True,
                    'message': f'Budget head "{budget.name}" created successfully.',
                    'budget': {
                        'id': budget.pk,
                        'name': budget.name,
                        'year': budget.financial_year.name,
                        'planned': float(budget.planned_amount),
                        # Imebadilishwa hapa ili isome kutoka kwenye live property
                        'actual': float(budget.actual_amount), 
                        'balance': float(budget.balance()),
                        'percentage': round(budget.percentage_implementation(), 1),
                    }
                })
            except Exception as e:
                return JsonResponse({'success': False, 'message': str(e)})
        else:
            return JsonResponse({
                'success': False,
                'message': 'Please correct the errors below.',
                'errors': dict(form.errors)
            })
    
    def _update(self, request):
        budget_id = request.POST.get('id')
        if not budget_id:
            return JsonResponse({'success': False, 'message': 'Budget ID required'})
        budget = get_object_or_404(BudgetHead, pk=budget_id)
        form = BudgetHeadForm(request.POST, instance=budget)
        if form.is_valid():
            try:
                budget = form.save()
                return JsonResponse({
                    'success': True,
                    'message': f'Budget head "{budget.name}" updated successfully.',
                    'budget': {
                        'id': budget.pk,
                        'name': budget.name,
                        'year': budget.financial_year.name,
                        'planned': float(budget.planned_amount),
                        # Imebadilishwa hapa ili isome kutoka kwenye live property
                        'actual': float(budget.actual_amount),
                        'balance': float(budget.balance()),
                        'percentage': round(budget.percentage_implementation(), 1),
                    }
                })
            except Exception as e:
                return JsonResponse({'success': False, 'message': str(e)})
        else:
            return JsonResponse({
                'success': False,
                'message': 'Please correct the errors below.',
                'errors': dict(form.errors)
            })
    
    def _delete(self, request):
        budget_id = request.POST.get('id')
        if not budget_id:
            return JsonResponse({'success': False, 'message': 'Budget ID required'})
        budget = get_object_or_404(BudgetHead, pk=budget_id)
        try:
            budget_name = budget.name
            budget.delete()
            return JsonResponse({'success': True, 'message': f'Budget head "{budget_name}" deleted successfully.'})
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)}) 

        
@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class ContributionListView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/contribution_list.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        
        # Filter parameters
        member_id = self.request.GET.get('member')
        contrib_type = self.request.GET.get('type')
        date_from = self.request.GET.get('date_from')
        date_to = self.request.GET.get('date_to')
        search = self.request.GET.get('search', '')
        
        # Imeboreshwa: select_related imejumuisha pia budget_head kwa ajili ya optimization
        contributions = Contribution.objects.select_related(
            'member__household__community__zone', 
            'budget_head'
        ).order_by('-date')
        
        if member_id:
            contributions = contributions.filter(member_id=member_id)
        if contrib_type:
            contributions = contributions.filter(contribution_type=contrib_type)
        if date_from:
            try:
                contributions = contributions.filter(date__gte=datetime.strptime(date_from, '%Y-%m-%d').date())
            except ValueError:
                pass
        if date_to:
            try:
                contributions = contributions.filter(date__lte=datetime.strptime(date_to, '%Y-%m-%d').date())
            except ValueError:
                pass
        if search:
            contributions = contributions.filter(
                Q(receipt_number__icontains=search) |
                Q(member__christian_name__icontains=search) |
                Q(member__family_name__icontains=search) |
                Q(budget_head__name__icontains=search) |  # Inatafuta pia kwa jina la bajeti
                Q(remarks__icontains=search)
            )
        
        ctx['contributions'] = contributions
        ctx['total_count'] = contributions.count()
        ctx['total_amount'] = contributions.aggregate(total=Sum('amount'))['total'] or 0
        
        # Summary by type
        type_summary = Contribution.objects.values('contribution_type').annotate(
            total=Sum('amount'), count=Count('id')
        ).order_by('-total')
        ctx['type_summary'] = {item['contribution_type']: item['total'] for item in type_summary}
        ctx['budget_heads'] = BudgetHead.objects.filter(
                financial_year=FinancialYear.objects.get(is_active=True)
            ).order_by('name')
        # Filter options
        ctx['members'] = Member.objects.select_related('household__community__zone').order_by('christian_name')
        ctx['contribution_types'] = Contribution.CONTRIBUTION_TYPES
        ctx['selected_member'] = int(member_id) if member_id else None
        ctx['selected_type'] = contrib_type
        ctx['date_from'] = date_from
        ctx['date_to'] = date_to
        ctx['search_query'] = search
        
        return ctx


@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class ContributionCRUDView(LoginRequiredMixin, View):
    
    def post(self, request):
        action = request.POST.get('action')
        is_ajax = request.headers.get('X-Requested-With') == 'XMLHttpRequest'
        if not is_ajax:
            return JsonResponse({'success': False, 'message': 'AJAX required'})
        
        if action == 'create':
            return self._create(request)
        elif action == 'update':
            return self._update(request)
        elif action == 'delete':
            return self._delete(request)
        else:
            return JsonResponse({'success': False, 'message': 'Invalid action'})
    
    def _create(self, request):
        form = ContributionForm(request.POST)
        if form.is_valid():
            try:
                contrib = form.save()
                budget_name = contrib.budget_head.name if contrib.budget_head else 'N/A'
                return JsonResponse({
                    'success': True,
                    'message': f'Contribution of TZS {contrib.amount:,.2f} from {contrib.member.christian_name} recorded successfully.',
                    'contribution': {
                        'id': contrib.pk,
                        'member': f"{contrib.member.christian_name} {contrib.member.family_name}".strip(),
                        'type': contrib.get_contribution_type_display(),
                        'budget_head': budget_name,  # Imerudishwa hapa kwa ajili ya frontend UI
                        'amount': float(contrib.amount),
                        'date': contrib.date.strftime('%Y-%m-%d'),
                        'receipt': contrib.receipt_number,
                    }
                })
            except Exception as e:
                return JsonResponse({'success': False, 'message': str(e)})
        else:
            return JsonResponse({
                'success': False,
                'message': 'Please correct the errors below.',
                'errors': dict(form.errors)
            })
    
    def _update(self, request):
        contrib_id = request.POST.get('id')
        if not contrib_id:
            return JsonResponse({'success': False, 'message': 'Contribution ID required'})
        contrib = get_object_or_404(Contribution, pk=contrib_id)
        form = ContributionForm(request.POST, instance=contrib)
        if form.is_valid():
            try:
                contrib = form.save()
                budget_name = contrib.budget_head.name if contrib.budget_head else 'N/A'
                return JsonResponse({
                    'success': True,
                    'message': f'Contribution updated successfully for {contrib.member.christian_name}.',
                    'contribution': {
                        'id': contrib.pk,
                        'member': f"{contrib.member.christian_name} {contrib.member.family_name}".strip(),
                        'type': contrib.get_contribution_type_display(),
                        'budget_head': budget_name,  # Imerudishwa hapa kwa ajili ya frontend UI
                        'amount': float(contrib.amount),
                        'date': contrib.date.strftime('%Y-%m-%d'),
                        'receipt': contrib.receipt_number,
                    }
                })
            except Exception as e:
                return JsonResponse({'success': False, 'message': str(e)})
        else:
            return JsonResponse({
                'success': False,
                'message': 'Please correct the errors below.',
                'errors': dict(form.errors)
            })
    
    def _delete(self, request):
        contrib_id = request.POST.get('id')
        if not contrib_id:
            return JsonResponse({'success': False, 'message': 'Contribution ID required'})
        contrib = get_object_or_404(Contribution, pk=contrib_id)
        try:
            contrib.delete()
            return JsonResponse({'success': True, 'message': 'Contribution deleted successfully.'})
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)})



@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class CashCategoryListView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/cash_category_list.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        
        # Vigezo vya kuchujia (Filters)
        category_filter = self.request.GET.get('type', '')
        search = self.request.GET.get('search', '')

        # select_related kuzuia N+1 queries kwenye financial_year na budget_head
        categories = CashCategory.objects.select_related('default_budget_head__financial_year').order_by('category_type', 'name')
        
        if category_filter:
            categories = categories.filter(category_type=category_filter)
        if search:
            categories = categories.filter(
                Q(name__icontains=search) |
                Q(default_budget_head__name__icontains=search)
            )

        ctx['categories'] = categories
        ctx['category_types'] = CashCategory.CATEGORY_TYPE
        ctx['selected_type'] = category_filter
        ctx['search_query'] = search
        
        # Kupata list ya bajeti za kuonyesha kwenye Modal fomu ya HTML kama mhasibu anataka kuongeza mpya
        try:
            active_fy = FinancialYear.objects.get(is_active=True)
            ctx['active_budget_heads'] = BudgetHead.objects.filter(financial_year=active_fy).order_by('name')
        except (FinancialYear.DoesNotExist, FinancialYear.MultipleObjectsReturned):
            ctx['active_budget_heads'] = BudgetHead.objects.none()

        return ctx


@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class BudgetHeadCategoriesView(LoginRequiredMixin, TemplateView):
    """Kasma Ndogo (CashCategory) zote zinazoangukia chini ya Kasma Kuu (BudgetHead) hii."""
    template_name = 'admin_panel/budget_head_categories.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        budget_head = get_object_or_404(
            BudgetHead.objects.select_related('financial_year'), pk=kwargs['budget_head_id']
        )

        categories = (
            CashCategory.objects.filter(default_budget_head=budget_head)
            .annotate(
                total_amount=Sum('entries__amount'),
                entries_count=Count('entries', distinct=True),
            )
            .order_by('category_type', 'name')
        )

        ctx['budget_head'] = budget_head
        ctx['categories'] = categories
        ctx['total_from_categories'] = categories.aggregate(t=Sum('entries__amount'))['t'] or 0
        return ctx


@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class CashCategoryCRUDView(LoginRequiredMixin, View):
    
    def post(self, request):
        action = request.POST.get('action')
        is_ajax = request.headers.get('X-Requested-With') == 'XMLHttpRequest'
        if not is_ajax:
            return JsonResponse({'success': False, 'message': 'AJAX required'})
        
        if action == 'create':
            return self._create(request)
        elif action == 'update':
            return self._update(request)
        elif action == 'delete':
            return self._delete(request)
        else:
            return JsonResponse({'success': False, 'message': 'Kitendo batili'})
    
    def _create(self, request):
        form = CashCategoryForm(request.POST)
        if form.is_valid():
            try:
                category = form.save()
                budget_name = category.default_budget_head.name if category.default_budget_head else 'Haina Fungu'
                return JsonResponse({
                    'success': True,
                    'message': f'Kundi la "{category.name}" limetengenezwa kikamilifu.',
                    'category': {
                        'id': category.pk,
                        'name': category.name,
                        'type': category.get_category_type_display(),
                        'budget_head': budget_name,
                        'is_active': category.is_active,
                    }
                })
            except Exception as e:
                return JsonResponse({'success': False, 'message': str(e)})
        else:
            return JsonResponse({
                'success': False,
                'message': 'Tafadhali rekebisha makosa hapo chini.',
                'errors': dict(form.errors)
            })
    
    def _update(self, request):
        category_id = request.POST.get('id')
        if not category_id:
            return JsonResponse({'success': False, 'message': 'ID ya kundi inahitajika'})
        category = get_object_or_404(CashCategory, pk=category_id)
        form = CashCategoryForm(request.POST, instance=category)
        if form.is_valid():
            try:
                category = form.save()
                budget_name = category.default_budget_head.name if category.default_budget_head else 'Haina Fungu'
                return JsonResponse({
                    'success': True,
                    'message': f'Kundi la "{category.name}" limesasishwa kikamilifu.',
                    'category': {
                        'id': category.pk,
                        'name': category.name,
                        'type': category.get_category_type_display(),
                        'budget_head': budget_name,
                        'is_active': category.is_active,
                    }
                })
            except Exception as e:
                return JsonResponse({'success': False, 'message': str(e)})
        else:
            return JsonResponse({
                'success': False,
                'message': 'Tafadhali rekebisha makosa hapo chini.',
                'errors': dict(form.errors)
            })
    
    def _delete(self, request):
        category_id = request.POST.get('id')
        if not category_id:
            return JsonResponse({'success': False, 'message': 'ID ya kundi inahitajika'})
        category = get_object_or_404(CashCategory, pk=category_id)
        
        # Ulinzi wa Database (Uhasibu): Kuzuia kufuta kundi ambalo tayari lina miamala (Cashbook entries)
        if category.entries.exists():
            return JsonResponse({
                'success': False, 
                'message': f'Huwezi kufuta kundi la "{category.name}" kwa sababu lina miamala ya fedha iliyorekodiwa chini yake. Badala yake, izime (Deactivate).'
            })
            
        try:
            category_name = category.name
            category.delete()
            return JsonResponse({'success': True, 'message': f'Kundi la "{category_name}" limefutwa rasmi.'})
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)})


@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class CashbookEntryListView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/cashbook_list.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        
        # Kuchukua vigezo vya vichungi (Filters) kutoka kwenye URL GET request
        category_id = self.request.GET.get('category')
        entry_type = self.request.GET.get('type')
        date_from = self.request.GET.get('date_from')
        date_to = self.request.GET.get('date_to')
        search = self.request.GET.get('search', '')

        # Optimization: select_related kwenye category na default_budget_head kuzuia mzigo DB
        entries = CashbookEntry.objects.select_related('category__default_budget_head').order_by('-date', '-created_at')

        # Utumiaji wa Filters
        if category_id:
            entries = entries.filter(category_id=category_id)
        if entry_type:
            entries = entries.filter(category__category_type=entry_type)
        if date_from:
            try:
                entries = entries.filter(date__gte=datetime.strptime(date_from, '%Y-%m-%d').date())
            except ValueError:
                pass
        if date_to:
            try:
                entries = entries.filter(date__lte=datetime.strptime(date_to, '%Y-%m-%d').date())
            except ValueError:
                pass
        if search:
            entries = entries.filter(
                Q(description__icontains=search) |
                Q(category__name__icontains=search) |
                Q(system_notes__icontains=search)
            )

        # Mahesabu ya Majumuisho ya Kifedha (Summary Columns) kwa data zilizochujwa
        total_income = entries.filter(category__category_type='INCOME').aggregate(total=Sum('amount'))['total'] or 0
        total_expense = entries.filter(category__category_type='EXPENSE').aggregate(total=Sum('amount'))['total'] or 0

        ctx['entries'] = entries
        ctx['total_income'] = total_income
        ctx['total_expense'] = total_expense
        ctx['net_cash_flow'] = total_income - total_expense

        # Data za kuandaa dropdown menus kwenye HTML filters na modal form
        ctx['categories'] = CashCategory.objects.filter(is_active=True).order_by('category_type', 'name')
        ctx['category_types'] = CashCategory.CATEGORY_TYPE
        
        # Kurudisha vigezo vilivyochaguliwa ili vibaki vikiandikwa kwenye Form (Form retention)
        ctx['selected_category'] = int(category_id) if category_id else None
        ctx['selected_type'] = entry_type
        ctx['date_from'] = date_from
        ctx['date_to'] = date_to
        ctx['search_query'] = search

        return ctx


@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class CashbookEntryCRUDView(LoginRequiredMixin, View):
    
    def post(self, request):
        action = request.POST.get('action')
        is_ajax = request.headers.get('X-Requested-With') == 'XMLHttpRequest'
        if not is_ajax:
            return JsonResponse({'success': False, 'message': 'AJAX required'})
        
        if action == 'create':
            return self._create(request)
        elif action == 'update':
            return self._update(request)
        elif action == 'delete':
            return self._delete(request)
        else:
            return JsonResponse({'success': False, 'message': 'Kitendo batili'})
            
    def _create(self, request):
        form = CashbookEntryForm(request.POST)
        if form.is_valid():
            try:
                entry = form.save()
                # Kuvuta upya data baada ya signal kurefusha system_notes (kama bajeti ilizidi)
                entry.refresh_from_db()
                return JsonResponse({
                    'success': True,
                    'message': f'Muamala wa TZS {entry.amount:,.2f} chini ya kundi la "{entry.category.name}" umerekodiwa rasmi.',
                    'entry': {
                        'id': entry.pk,
                        'category': entry.category.name,
                        'type': entry.category.get_category_type_display(),
                        'amount': float(entry.amount),
                        'date': entry.date.strftime('%Y-%m-%d'),
                        'description': entry.description,
                        'system_notes': entry.system_notes or '',
                    }
                })
            except Exception as e:
                return JsonResponse({'success': False, 'message': str(e)})
        else:
            return JsonResponse({
                'success': False,
                'message': 'Tafadhali rekebisha makosa ya fomu.',
                'errors': dict(form.errors)
            })

    def _update(self, request):
        entry_id = request.POST.get('id')
        if not entry_id:
            return JsonResponse({'success': False, 'message': 'ID ya muamala inahitajika'})
        entry = get_object_or_404(CashbookEntry, pk=entry_id)
        form = CashbookEntryForm(request.POST, instance=entry)
        if form.is_valid():
            try:
                entry = form.save()
                entry.refresh_from_db()
                return JsonResponse({
                    'success': True,
                    'message': f'Muamala wa kundi la "{entry.category.name}" umesasishwa kikamilifu.',
                    'entry': {
                        'id': entry.pk,
                        'category': entry.category.name,
                        'type': entry.category.get_category_type_display(),
                        'amount': float(entry.amount),
                        'date': entry.date.strftime('%Y-%m-%d'),
                        'description': entry.description,
                        'system_notes': entry.system_notes or '',
                    }
                })
            except Exception as e:
                return JsonResponse({'success': False, 'message': str(e)})
        else:
            return JsonResponse({
                'success': False,
                'message': 'Tafadhali rekebisha makosa ya fomu.',
                'errors': dict(form.errors)
            })

    def _delete(self, request):
        entry_id = request.POST.get('id')
        if not entry_id:
            return JsonResponse({'success': False, 'message': 'ID ya muamala inahitajika'})
        entry = get_object_or_404(CashbookEntry, pk=entry_id)
        try:
            category_name = entry.category.name
            amount = entry.amount
            entry.delete()
            return JsonResponse({'success': True, 'message': f'Muamala wa TZS {amount:,.2f} wa kundi la "{category_name}" umefutwa rasmi.'})
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)})


@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class BaptismLevyRateListView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/baptism_levy_rate_list.html'
 
    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        fy_id = self.request.GET.get('financial_year', '')
        search = self.request.GET.get('search', '')
 
        rates = BaptismLevyRate.objects.select_related('financial_year', 'community').order_by(
            '-financial_year__start_date', 'community__name'
        )
        if fy_id:
            rates = rates.filter(financial_year_id=fy_id)
        if search:
            rates = rates.filter(Q(community__name__icontains=search))
 
        ctx['rates'] = rates
        ctx['financial_years'] = FinancialYear.objects.order_by('-start_date')
        ctx['communities'] = Community.objects.order_by('name')
        ctx['selected_year'] = int(fy_id) if fy_id.isdigit() else None
        ctx['search_query'] = search
 
        # Jumuiya ambazo BADO hazina kiwango kwa mwaka uliochaguliwa (au mwaka hai)
        active_fy = FinancialYear.objects.filter(pk=fy_id).first() if fy_id.isdigit() else \
            FinancialYear.objects.filter(is_active=True).first()
        if active_fy:
            covered_ids = BaptismLevyRate.objects.filter(financial_year=active_fy).values_list('community_id', flat=True)
            ctx['communities_without_rate'] = Community.objects.exclude(id__in=covered_ids).order_by('name')
            ctx['active_fy_for_gap_check'] = active_fy
        else:
            ctx['communities_without_rate'] = Community.objects.none()
            ctx['active_fy_for_gap_check'] = None
 
        return ctx
 
 
@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class BaptismLevyRateCRUDView(LoginRequiredMixin, View):
 
    def post(self, request):
        action = request.POST.get('action')
        is_ajax = request.headers.get('X-Requested-With') == 'XMLHttpRequest'
        if not is_ajax:
            return JsonResponse({'success': False, 'message': 'AJAX required'})
 
        if action == 'create':
            return self._create(request)
        elif action == 'update':
            return self._update(request)
        elif action == 'delete':
            return self._delete(request)
        return JsonResponse({'success': False, 'message': 'Kitendo batili'})
 
    def _create(self, request):
        form = BaptismLevyRateForm(request.POST)
        if form.is_valid():
            rate = form.save()
            return JsonResponse({
                'success': True,
                'message': f'Kiwango cha "{rate.community.name}" ({rate.financial_year.name}) kimewekwa: TZS {rate.amount_per_member:,.0f}',
                'rate': {
                    'id': rate.pk, 'community': rate.community.name,
                    'financial_year': rate.financial_year.name,
                    'amount': float(rate.amount_per_member),
                }
            })
        return JsonResponse({'success': False, 'message': 'Tafadhali rekebisha makosa.', 'errors': dict(form.errors)})
 
    def _update(self, request):
        rate_id = request.POST.get('id')
        if not rate_id:
            return JsonResponse({'success': False, 'message': 'ID inahitajika'})
        rate = get_object_or_404(BaptismLevyRate, pk=rate_id)
        form = BaptismLevyRateForm(request.POST, instance=rate)
        if form.is_valid():
            rate = form.save()
            return JsonResponse({
                'success': True,
                'message': f'Kiwango cha "{rate.community.name}" kimesasishwa: TZS {rate.amount_per_member:,.0f}',
                'rate': {
                    'id': rate.pk, 'community': rate.community.name,
                    'financial_year': rate.financial_year.name,
                    'amount': float(rate.amount_per_member),
                }
            })
        return JsonResponse({'success': False, 'message': 'Tafadhali rekebisha makosa.', 'errors': dict(form.errors)})
 
    def _delete(self, request):
        rate_id = request.POST.get('id')
        if not rate_id:
            return JsonResponse({'success': False, 'message': 'ID inahitajika'})
        rate = get_object_or_404(BaptismLevyRate, pk=rate_id)
        name = f"{rate.community.name} ({rate.financial_year.name})"
        rate.delete()
        return JsonResponse({'success': True, 'message': f'Kiwango cha "{name}" kimefutwa.'})
         