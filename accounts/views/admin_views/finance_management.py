from datetime import datetime

from django.views.generic import TemplateView
from django.views import View
from django.db.models import Q, Sum, F, Count
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from django.contrib.auth.mixins import LoginRequiredMixin
from django.utils.decorators import method_decorator
from accounts.decorators import role_required
from accounts.forms.admin_forms.budget_head_forms import BudgetHeadForm
from accounts.forms.admin_forms.contribution_forms import ContributionForm
from fedha.models import BudgetHead, Contribution, FinancialYear
from accounts.forms.admin_forms.financial_year_forms import FinancialYearForm
from wanajumuiya.models import Member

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

        # Totals for the filtered list
        totals = budget_heads.aggregate(
            total_planned=Sum('planned_amount'),
            total_actual=Sum('actual_amount')
        )
        total_planned = totals['total_planned'] or 0
        total_actual = totals['total_actual'] or 0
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
        
        contributions = Contribution.objects.select_related('member__household__community__zone').order_by('-date')
        
        if member_id:
            contributions = contributions.filter(member_id=member_id)
        if contrib_type:
            contributions = contributions.filter(contribution_type=contrib_type)
        if date_from:
            try:
                contributions = contributions.filter(date__gte=datetime.strptime(date_from, '%Y-%m-%d'))
            except ValueError:
                pass
        if date_to:
            try:
                contributions = contributions.filter(date__lte=datetime.strptime(date_to, '%Y-%m-%d'))
            except ValueError:
                pass
        if search:
            contributions = contributions.filter(
                Q(receipt_number__icontains=search) |
                Q(member__christian_name__icontains=search) |
                Q(member__family_name__icontains=search) |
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
                return JsonResponse({
                    'success': True,
                    'message': f'Contribution of TZS {contrib.amount} from {contrib.member.christian_name} recorded.',
                    'contribution': {
                        'id': contrib.pk,
                        'member': contrib.member.christian_name,
                        'type': contrib.get_contribution_type_display(),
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
                return JsonResponse({
                    'success': True,
                    'message': f'Contribution updated for {contrib.member.christian_name}.',
                    'contribution': {
                        'id': contrib.pk,
                        'member': contrib.member.christian_name,
                        'type': contrib.get_contribution_type_display(),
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