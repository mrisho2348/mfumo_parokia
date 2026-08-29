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
from wanajumuiya.models import Attendance, Community, Member
from fedha.models import Contribution

@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class UserListView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/user_list.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        search = self.request.GET.get('search', '')
        user_type = self.request.GET.get('user_type')
        is_active = self.request.GET.get('is_active')

        users = CustomUser.objects.select_related(
            'staff_profile', 'member_profile'
        ).prefetch_related('led_communities').order_by('-date_joined')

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
        ctx['position_choices'] = Staff.POSITION_CHOICES
        ctx['communities'] = Community.objects.select_related('zone').order_by('zone__name', 'name')
        ctx['members'] = Member.objects.select_related('household').order_by('christian_name', 'family_name')
        return ctx

@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class UserCRUDView(LoginRequiredMixin, View):

    @staticmethod
    def _copy_member_name(user, member):
        user.first_name = member.christian_name
        user.last_name = member.family_name
    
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
        elif action == 'toggle_active':
            return self._toggle_active(request)
        return JsonResponse({'success': False, 'message': 'Invalid action'})

    def _toggle_active(self, request):
        user = get_object_or_404(CustomUser, pk=request.POST.get('id'))
        user.is_active = not user.is_active
        user.save(update_fields=['is_active'])
        state = 'activated' if user.is_active else 'deactivated'
        return JsonResponse({
            'success': True,
            'message': f'User {user.username} {state} successfully.',
            'is_active': user.is_active,
        })
    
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
        user_type = data.get('user_type')
        position = data.get('position')
        member_id = data.get('member_id')
        community_ids = data.getlist('communities') or data.getlist('communities[]')
        if user_type == UserType.STAFF and not position:
            return JsonResponse({'success': False, 'message': 'Staff position is required.'})
        if user_type == UserType.COMMUNITY_LEADER and not community_ids:
            return JsonResponse({'success': False, 'message': 'Assign at least one community leader community.'})
        if user_type in (UserType.MEMBER, UserType.APOSTOLATE_LEADER) and not member_id:
            return JsonResponse({'success': False, 'message': 'Assign a member record to this account.'})
        if user_type in (UserType.MEMBER, UserType.APOSTOLATE_LEADER):
            member = get_object_or_404(Member, pk=member_id)
            if member.user_id:
                return JsonResponse({'success': False, 'message': 'That member is already linked to another account.'})
        elif member_id:
            member = get_object_or_404(Member, pk=member_id)
            if member.user_id:
                return JsonResponse({'success': False, 'message': 'That member is already linked to another account.'})

        user = CustomUser(
            username=data.get('username'),
            email=data.get('email'),
            first_name=data.get('first_name', ''),
            last_name=data.get('last_name', ''),
            user_type=user_type,
            is_active=data.get('is_active') == 'on',
        )
        user.set_password(password)
        user.save()
        if user_type == UserType.STAFF:
            Staff.objects.create(user=user, position=position, start_date=timezone.now(), salary=0)
        elif user_type == UserType.COMMUNITY_LEADER:
            Community.objects.filter(id__in=community_ids).update(leader=user)
        if member_id:
            member = get_object_or_404(Member, pk=member_id)
            self._copy_member_name(user, member)
            user.save(update_fields=['first_name', 'last_name'])
            member.user = user
            member.save(update_fields=['user'])
        return JsonResponse({'success': True, 'message': f'User {user.username} created successfully.'})
    
    def _update(self, request):
        user_id = request.POST.get('id')
        user = get_object_or_404(CustomUser, pk=user_id)
        user.username = request.POST.get('username')
        user.email = request.POST.get('email')
        user.first_name = request.POST.get('first_name', '')
        user.last_name = request.POST.get('last_name', '')
        user_type = request.POST.get('user_type')
        user.user_type = user_type
        user.is_active = request.POST.get('is_active') == 'on'
        new_password = request.POST.get('password')
        if new_password:
            user.set_password(new_password)
        position = request.POST.get('position')
        member_id = request.POST.get('member_id')
        community_ids = request.POST.getlist('communities') or request.POST.getlist('communities[]')

        if user_type == UserType.STAFF and not position:
            return JsonResponse({'success': False, 'message': 'Staff position is required.'})
        if user_type == UserType.COMMUNITY_LEADER and not community_ids:
            return JsonResponse({'success': False, 'message': 'Assign at least one community leader community.'})
        if user_type in (UserType.MEMBER, UserType.APOSTOLATE_LEADER) and not member_id:
            return JsonResponse({'success': False, 'message': 'Assign a member record to this account.'})
        if user_type in (UserType.MEMBER, UserType.APOSTOLATE_LEADER):
            member = get_object_or_404(Member, pk=member_id)
            if member.user_id and member.user_id != user.id:
                return JsonResponse({'success': False, 'message': 'That member is already linked to another account.'})
        elif member_id:
            member = get_object_or_404(Member, pk=member_id)
            if member.user_id and member.user_id != user.id:
                return JsonResponse({'success': False, 'message': 'That member is already linked to another account.'})

        user.save()

        # Update or create the role-specific relationship.
        if user_type == UserType.STAFF and position:
            staff, created = Staff.objects.get_or_create(user=user)
            staff.position = position
            staff.save()
            if hasattr(user, 'hod_profile'):
                user.hod_profile.delete()
        elif hasattr(user, 'staff_profile'):
            user.staff_profile.delete()

        if user_type == UserType.COMMUNITY_LEADER:
            Community.objects.filter(leader=user).exclude(id__in=community_ids).update(leader=None)
            Community.objects.filter(id__in=community_ids).update(leader=user)
        else:
            Community.objects.filter(leader=user).update(leader=None)

        if member_id:
            Member.objects.filter(user=user).exclude(pk=member_id).update(user=None)
            member = get_object_or_404(Member, pk=member_id)
            self._copy_member_name(user, member)
            user.save(update_fields=['first_name', 'last_name'])
            member.user = user
            member.save(update_fields=['user'])
        else:
            Member.objects.filter(user=user).update(user=None)
        if user_type != UserType.ADMIN and hasattr(user, 'hod_profile'):
            user.hod_profile.delete()
        return JsonResponse({'success': True, 'message': f'User {user.username} updated successfully.'})
    
    def _delete(self, request):
        user_id = request.POST.get('id')
        user = get_object_or_404(CustomUser, pk=user_id)
        username = user.username
        user.delete()
        return JsonResponse({'success': True, 'message': f'User {username} deleted.'})


@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class UserDetailView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/user_detail.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['user_record'] = get_object_or_404(
            CustomUser.objects.select_related('staff_profile', 'member_profile')
            .prefetch_related('led_communities'),
            pk=self.kwargs['user_id'],
        )
        member = getattr(context['user_record'], 'member_profile', None)
        if member:
            context['member_attendance'] = Attendance.objects.filter(
                member=member
            ).order_by('-date')[:10]
            context['member_contributions'] = Contribution.objects.filter(
                member=member
            ).select_related('budget_head').order_by('-date')
            context['member_contribution_total'] = context['member_contributions'].aggregate(
                total=Sum('amount')
            )['total'] or 0
        return context