from django.http import JsonResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from accounts.decorators import role_required
from wafanyakazi.models import CustomUser, Staff, UserType
from django.contrib import messages
from accounts.forms.admin_forms import UserCreateForm, UserEditForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.utils.decorators import method_decorator
from django.views.generic import TemplateView, View
from django.db.models import Q, Count, Sum
from django.utils import timezone

@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class UserListView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/user_list.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        search = self.request.GET.get('search', '')
        user_type = self.request.GET.get('user_type')
        is_active = self.request.GET.get('is_active')

        users = CustomUser.objects.select_related('staff_profile').order_by('-date_joined')

        if search:
            users = users.filter(
                Q(username__icontains=search) |
                Q(email__icontains=search) |
                Q(first_name__icontains=search) |
                Q(last_name__icontains=search)
            )
        if user_type:
            users = users.filter(user_type=user_type)
        if is_active is not None and is_active != '':
            users = users.filter(is_active=is_active == 'true')

        ctx['users'] = users
        ctx['total_users'] = users.count()
        ctx['active_users'] = CustomUser.objects.filter(is_active=True).count()
        ctx['staff_count'] = CustomUser.objects.filter(user_type='STAFF').count()
        ctx['admin_count'] = CustomUser.objects.filter(user_type='ADMIN').count()

        # For filter dropdowns
        ctx['user_type_choices'] = CustomUser._meta.get_field('user_type').choices
        return ctx

@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class UserCRUDView(LoginRequiredMixin, View):
    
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
        return JsonResponse({'success': False, 'message': 'Invalid action'})
    
    def _create(self, request):
        data = request.POST
        password = data.get('password')
        password2 = data.get('password2')
        if password != password2:
            return JsonResponse({'success': False, 'message': 'Passwords do not match.'})
        if CustomUser.objects.filter(username=data.get('username')).exists():
            return JsonResponse({'success': False, 'message': 'Username already exists.'})
        if CustomUser.objects.filter(email=data.get('email')).exists():
            return JsonResponse({'success': False, 'message': 'Email already exists.'})
        user = CustomUser(
            username=data.get('username'),
            email=data.get('email'),
            first_name=data.get('first_name', ''),
            last_name=data.get('last_name', ''),
            user_type=data.get('user_type'),
            is_active=data.get('is_active') == 'on',
        )
        user.set_password(password)
        user.save()
        # Create staff profile if user_type is STAFF and position provided
        position = data.get('position')
        if data.get('user_type') == 'STAFF' and position:
            Staff.objects.create(user=user, position=position, start_date=timezone.now(), salary=0)
        return JsonResponse({'success': True, 'message': f'User {user.username} created successfully.'})
    
    def _update(self, request):
        user_id = request.POST.get('id')
        user = get_object_or_404(CustomUser, pk=user_id)
        user.username = request.POST.get('username')
        user.email = request.POST.get('email')
        user.first_name = request.POST.get('first_name', '')
        user.last_name = request.POST.get('last_name', '')
        user.user_type = request.POST.get('user_type')
        user.is_active = request.POST.get('is_active') == 'on'
        new_password = request.POST.get('password')
        if new_password:
            user.set_password(new_password)
        user.save()
        # Update or create staff profile if needed
        position = request.POST.get('position')
        if user.user_type == 'STAFF' and position:
            staff, created = Staff.objects.get_or_create(user=user)
            staff.position = position
            staff.save()
        elif user.user_type == 'ADMIN':
            # Remove staff profile if exists
            if hasattr(user, 'staff_profile'):
                user.staff_profile.delete()
        return JsonResponse({'success': True, 'message': f'User {user.username} updated successfully.'})
    
    def _delete(self, request):
        user_id = request.POST.get('id')
        user = get_object_or_404(CustomUser, pk=user_id)
        username = user.username
        user.delete()
        return JsonResponse({'success': True, 'message': f'User {username} deleted.'})