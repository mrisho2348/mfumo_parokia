from asyncio import Event
from datetime import datetime
from xml.parsers.expat import errors

from django.views.generic import TemplateView
from django.db.models import Count, Q
from django.views import View
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from django.contrib.auth.decorators import login_required
from accounts.decorators import role_required
from accounts.forms.admin_forms.event_forms import EventForm
from mali.models import AssetCategory, AssetItem
from accounts.forms.admin_forms import AssetCategoryForm, AssetItemForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.utils.decorators import method_decorator
from matukio.models import Event

# ---------- ASSET CATEGORY CRUD ----------
@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class AssetCategoryListView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/asset_category_list.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        
        search_query = self.request.GET.get('search', '')
        
        # Base queryset with annotations
        categories = AssetCategory.objects.annotate(
            item_count=Count('assetitem', distinct=True)
        ).order_by('name')
        
        # Apply search filter
        if search_query:
            categories = categories.filter(
                Q(name__icontains=search_query) |
                Q(description__icontains=search_query)
            )
        
        ctx['categories'] = categories
        ctx['total_categories'] = AssetCategory.objects.count()
        ctx['total_items'] = AssetItem.objects.count()
        
        return ctx


@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class AssetCategoryCRUDView(LoginRequiredMixin, View):
    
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
        form = AssetCategoryForm(request.POST)
        if form.is_valid():
            try:
                category = form.save()
                return JsonResponse({
                    'success': True,
                    'message': f'Category "{category.name}" created successfully.',
                    'category': {
                        'id': category.pk,
                        'name': category.name,
                        'description': category.description,
                    }
                })
            except Exception as e:
                return JsonResponse({'success': False, 'message': str(e)})
        else:
            errors = dict(form.errors)
            return JsonResponse({
                'success': False,
                'message': 'Please correct the errors below.',
                'errors': errors
            })
    
    def _update(self, request):
        category_id = request.POST.get('id')
        if not category_id:
            return JsonResponse({'success': False, 'message': 'Category ID required'})
        
        category = get_object_or_404(AssetCategory, pk=category_id)
        form = AssetCategoryForm(request.POST, instance=category)
        
        if form.is_valid():
            try:
                category = form.save()
                return JsonResponse({
                    'success': True,
                    'message': f'Category "{category.name}" updated successfully.',
                    'category': {
                        'id': category.pk,
                        'name': category.name,
                        'description': category.description,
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
        category_id = request.POST.get('id')
        if not category_id:
            return JsonResponse({'success': False, 'message': 'Category ID required'})
        
        category = get_object_or_404(AssetCategory, pk=category_id)
        
        # Check dependencies: if category has items, cannot delete
        if category.assetitem_set.exists():
            return JsonResponse({
                'success': False,
                'message': f'Cannot delete category "{category.name}" because it has associated items.'
            })
        
        try:
            category_name = category.name
            category.delete()
            return JsonResponse({
                'success': True,
                'message': f'Category "{category_name}" deleted successfully.'
            })
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)})


# ---------- ASSET ITEM CRUD ----------
@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class AssetItemListView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/asset_item_list.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        
        # Filter parameters
        category_id = self.request.GET.get('category')
        condition = self.request.GET.get('condition')
        search_query = self.request.GET.get('search', '')
        
        # Base queryset
        items = AssetItem.objects.select_related('category').order_by('-entry_date', 'name')
        
        # Apply filters
        if category_id:
            try:
                items = items.filter(category_id=int(category_id))
            except (ValueError, TypeError):
                pass
        
        if condition:
            items = items.filter(condition=condition)
        
        if search_query:
            items = items.filter(
                Q(name__icontains=search_query) |
                Q(location__icontains=search_query) |
                Q(remarks__icontains=search_query)
            )
        
        ctx['items'] = items
        ctx['categories'] = AssetCategory.objects.order_by('name')
        ctx['condition_choices'] = AssetItem.CONDITION_CHOICES
        
        # Statistics
        ctx['total_items'] = AssetItem.objects.count()
        ctx['in_use_count'] = AssetItem.objects.filter(condition='IN_USE').count()
        ctx['not_in_use_count'] = AssetItem.objects.filter(condition='NOT_IN_USE').count()
        ctx['broken_count'] = AssetItem.objects.filter(condition='BROKEN').count()
        ctx['needs_repair_count'] = AssetItem.objects.filter(condition='NEEDS_REPAIR').count()
        
        return ctx


@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class AssetItemCRUDView(LoginRequiredMixin, View):
    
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
        form = AssetItemForm(request.POST)
        if form.is_valid():
            try:
                item = form.save()
                return JsonResponse({
                    'success': True,
                    'message': f'Asset item "{item.name}" created successfully.',
                    'item': {
                        'id': item.pk,
                        'name': item.name,
                        'category': item.category.name,
                        'quantity': item.quantity,
                        'condition': item.get_condition_display(),
                    }
                })
            except Exception as e:
                return JsonResponse({'success': False, 'message': str(e)})
        else:
            errors = dict(form.errors)
            return JsonResponse({
                'success': False,
                'message': 'Please correct the errors below.',
                'errors': errors
            })
    
    def _update(self, request):
        item_id = request.POST.get('id')
        if not item_id:
            return JsonResponse({'success': False, 'message': 'Item ID required'})
        
        item = get_object_or_404(AssetItem, pk=item_id)
        form = AssetItemForm(request.POST, instance=item)
        
        if form.is_valid():
            try:
                item = form.save()
                return JsonResponse({
                    'success': True,
                    'message': f'Asset item "{item.name}" updated successfully.',
                    'item': {
                        'id': item.pk,
                        'name': item.name,
                        'category': item.category.name,
                        'quantity': item.quantity,
                        'condition': item.get_condition_display(),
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
        item_id = request.POST.get('id')
        if not item_id:
            return JsonResponse({'success': False, 'message': 'Item ID required'})
        
        item = get_object_or_404(AssetItem, pk=item_id)
        
        try:
            item_name = item.name
            item.delete()
            return JsonResponse({
                'success': True,
                'message': f'Asset item "{item_name}" deleted successfully.'
            })
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)})


@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class CategoryItemsView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/category_items.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        category_id = self.kwargs.get('category_id')
        category = get_object_or_404(AssetCategory, pk=category_id)
        ctx['category'] = category
        
        items = AssetItem.objects.filter(category=category).order_by('-entry_date', 'name')
        ctx['items'] = items
        ctx['total_items'] = items.count()
        
        # Statistics (scoped to this category)
        ctx['in_use_count'] = items.filter(condition='IN_USE').count()
        ctx['not_in_use_count'] = items.filter(condition='NOT_IN_USE').count()
        ctx['broken_count'] = items.filter(condition='BROKEN').count()
        ctx['needs_repair_count'] = items.filter(condition='NEEDS_REPAIR').count()
        
        # Pass through for possible reuse (e.g., if you want to show condition choices)
        ctx['condition_choices'] = AssetItem.CONDITION_CHOICES
        return ctx
    

# ---------- EVENT LIST VIEW ----------
@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class EventListView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/event_list.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        
        # Filter parameters
        search_query = self.request.GET.get('search', '')
        date_from = self.request.GET.get('date_from')
        date_to = self.request.GET.get('date_to')
        security = self.request.GET.get('security')  # 'yes' or 'no'
        
        events = Event.objects.order_by('-date', '-start_time')
        
        if search_query:
            events = events.filter(
                Q(name__icontains=search_query) |
                Q(location__icontains=search_query) |
                Q(description__icontains=search_query) |
                Q(police_response__icontains=search_query)
            )
        if date_from:
            try:
                events = events.filter(date__gte=datetime.strptime(date_from, '%Y-%m-%d'))
            except ValueError:
                pass
        if date_to:
            try:
                events = events.filter(date__lte=datetime.strptime(date_to, '%Y-%m-%d'))
            except ValueError:
                pass
        if security == 'yes':
            events = events.filter(requires_security=True)
        elif security == 'no':
            events = events.filter(requires_security=False)
        
        ctx['events'] = events
        ctx['total_events'] = events.count()
        
        # Statistics
        ctx['upcoming_events'] = Event.objects.filter(date__gte=datetime.now().date()).count()
        ctx['past_events'] = Event.objects.filter(date__lt=datetime.now().date()).count()
        ctx['security_required'] = Event.objects.filter(requires_security=True).count()
        ctx['letter_sent'] = Event.objects.filter(police_letter_sent=True).count()
        
        return ctx


# ---------- EVENT CRUD VIEW (without Django forms) ----------
@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class EventCRUDView(LoginRequiredMixin, View):
    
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
    
    def _validate_event_data(self, data):
        """Validate all fields and return (is_valid, errors_dict)"""
        errors = {}
        
        # Required fields
        name = data.get('name', '').strip()
        if not name:
            errors['name'] = ['Event name is required.']
        
        date_str = data.get('date', '').strip()
        if not date_str:
            errors['date'] = ['Event date is required.']
        else:
            try:
                date = datetime.strptime(date_str, '%Y-%m-%d').date()
            except ValueError:
                errors['date'] = ['Invalid date format.']
        
        start_time_str = data.get('start_time', '').strip()
        if not start_time_str:
            errors['start_time'] = ['Start time is required.']
        else:
            try:
                start_time = datetime.strptime(start_time_str, '%H:%M').time()
            except ValueError:
                errors['start_time'] = ['Invalid start time format.']
        
        end_time_str = data.get('end_time', '').strip()
        if not end_time_str:
            errors['end_time'] = ['End time is required.']
        else:
            try:
                end_time = datetime.strptime(end_time_str, '%H:%M').time()
            except ValueError:
                errors['end_time'] = ['Invalid end time format.']
        
        description = data.get('description', '').strip()
        if not description:
            errors['description'] = ['Description is required.']
        
        # Optional fields
        location = data.get('location', '').strip()
        requires_security = data.get('requires_security') == 'on'
        police_letter_sent = data.get('police_letter_sent') == 'on'
        police_response = data.get('police_response', '').strip()
        
       # ========================================================
        # 2. FIXED & IMPROVED CROSS-MIDNIGHT TIME VALIDATION
        # ========================================================
        if 'date' not in errors and 'start_time' not in errors and 'end_time' not in errors:
            if date and start_time and end_time:
                # Combine date with times to create precise tracking objects
                start_datetime = datetime.combine(date, start_time)
                end_datetime = datetime.combine(date, end_time)
                
                # If the end time is less than start time, assume it ends the next day (e.g., Vigil)
                if end_time < start_time:
                    from datetime import timedelta
                    end_datetime += timedelta(days=1)
                
                # Catch absolute equality duplicates (e.g., 12:00 PM to 12:00 PM)
                if start_datetime == end_datetime:
                    errors['__all__'] = ['End time cannot be exactly the same as start time.']
        
        is_valid = len(errors) == 0
        return is_valid, errors, {
            'name': name,
            'date': date if 'date' not in errors else None,
            'start_time': start_time if 'start_time' not in errors else None,
            'end_time': end_time if 'end_time' not in errors else None,
            'location': location,
            'description': description,
            'requires_security': requires_security,
            'police_letter_sent': police_letter_sent,
            'police_response': police_response,
        }
    
    def _create(self, request):
        is_valid, errors, cleaned = self._validate_event_data(request.POST)
        if not is_valid:
            return JsonResponse({
                'success': False,
                'message': 'Please correct the errors below.',
                'errors': errors
            })
        
        try:
            event = Event.objects.create(
                name=cleaned['name'],
                date=cleaned['date'],
                start_time=cleaned['start_time'],
                end_time=cleaned['end_time'],
                location=cleaned['location'],
                description=cleaned['description'],
                requires_security=cleaned['requires_security'],
                police_letter_sent=cleaned['police_letter_sent'],
                police_response=cleaned['police_response'],
            )
            return JsonResponse({
                'success': True,
                'message': f'Event "{event.name}" created successfully.',
                'event': {
                    'id': event.pk,
                    'name': event.name,
                    'date': event.date.strftime('%Y-%m-%d'),
                    'start_time': event.start_time.strftime('%H:%M'),
                    'end_time': event.end_time.strftime('%H:%M'),
                    'location': event.location or '',
                    'requires_security': event.requires_security,
                }
            })
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)})
    
    def _update(self, request):
        event_id = request.POST.get('id')
        if not event_id:
            return JsonResponse({'success': False, 'message': 'Event ID required'})
        
        event = get_object_or_404(Event, pk=event_id)
        is_valid, errors, cleaned = self._validate_event_data(request.POST)
        if not is_valid:
            return JsonResponse({
                'success': False,
                'message': 'Please correct the errors below.',
                'errors': errors
            })
        
        try:
            event.name = cleaned['name']
            event.date = cleaned['date']
            event.start_time = cleaned['start_time']
            event.end_time = cleaned['end_time']
            event.location = cleaned['location']
            event.description = cleaned['description']
            event.requires_security = cleaned['requires_security']
            event.police_letter_sent = cleaned['police_letter_sent']
            event.police_response = cleaned['police_response']
            event.save()
            return JsonResponse({
                'success': True,
                'message': f'Event "{event.name}" updated successfully.',
                'event': {
                    'id': event.pk,
                    'name': event.name,
                    'date': event.date.strftime('%Y-%m-%d'),
                    'start_time': event.start_time.strftime('%H:%M'),
                    'end_time': event.end_time.strftime('%H:%M'),
                    'location': event.location or '',
                    'requires_security': event.requires_security,
                }
            })
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)})
    
    def _delete(self, request):
        event_id = request.POST.get('id')
        if not event_id:
            return JsonResponse({'success': False, 'message': 'Event ID required'})
        event = get_object_or_404(Event, pk=event_id)
        try:
            event_name = event.name
            event.delete()
            return JsonResponse({
                'success': True,
                'message': f'Event "{event_name}" deleted successfully.'
            })
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)})