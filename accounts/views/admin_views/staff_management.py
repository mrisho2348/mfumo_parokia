from django.views import View
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from django.db import transaction
from django.contrib.auth.mixins import LoginRequiredMixin
from django.utils.decorators import method_decorator
from django.views.generic import TemplateView
from accounts.decorators import role_required
from accounts.forms.admin_forms.staff_forms import StaffProfileForm, UserAccountForm
from wafanyakazi.models import AdminHOD, CustomUser, Staff, UserType
from django.db.models import Q, Count, Sum
from wanajumuiya.models import Member

@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class StaffListView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/staff_list.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        position = self.request.GET.get('position')
        user_type = self.request.GET.get('user_type')
        search = self.request.GET.get('search', '').strip()

        # 1. Base Queryset for the table list (optimized with select_related)
        staff_queryset = Staff.objects.select_related('user', 'user__member_profile').order_by('-start_date')
        
        if position:
            staff_queryset = staff_queryset.filter(position=position)
        if user_type:
            staff_queryset = staff_queryset.filter(user__user_type=user_type)
        if search:
            staff_queryset = staff_queryset.filter(
                Q(user__first_name__icontains=search) |
                Q(user__last_name__icontains=search) |
                Q(user__username__icontains=search) |
                Q(phone__icontains=search) |
                Q(position__icontains=search)
            )

        # 2. Main List Context Metrics
        ctx['staff'] = staff_queryset
        ctx['total_staff'] = staff_queryset.count()
        ctx['total_salary'] = staff_queryset.aggregate(total=Sum('salary'))['total'] or 0

        # ========================================================
        # 3. FIXED & ROBUST STATISTICS BY POSITION
        # ========================================================
        # Pull aggregated counts directly from the database for active records
        raw_counts = Staff.objects.values('position').annotate(count=Count('id'))
        db_counts = {item['position']: item['count'] for item in raw_counts}
        
        # Build a complete dictionary for ALL defined position choices.
        # This ensures positions with 0 members explicitly display 0 instead of bleeding duplicate data.
        stats_by_position = {}
        for code, label in Staff.POSITION_CHOICES:
            stats_by_position[code] = {
                'label': label,
                'count': db_counts.get(code, 0)
            }
            
        ctx['position_stats'] = stats_by_position
        ctx['position_choices'] = Staff.POSITION_CHOICES
        ctx['user_type_choices'] = CustomUser._meta.get_field('user_type').choices
        ctx['selected_user_type'] = user_type
        ctx['selected_position'] = position
        ctx['search_query'] = search
        ctx['members'] = Member.objects.select_related(
            'household__community'
        ).order_by('christian_name', 'family_name')
        
        return ctx


@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class UserStaffCRUDView(LoginRequiredMixin, View):
    
    def post(self, request):
        action = request.POST.get('action')
        is_ajax = request.headers.get('X-Requested-With') == 'XMLHttpRequest'
        
        if not is_ajax:
            return JsonResponse({'success': False, 'message': 'AJAX operations required.'})
            
        if action == 'create':
            return self._create(request)
        elif action == 'update':
            return self._update(request)
        elif action == 'delete':
            return self._delete(request)
        elif action == 'toggle_active':
            return self._toggle_active(request)
        return JsonResponse({'success': False, 'message': 'Invalid system route action.'})

    def _toggle_active(self, request):
        staff = get_object_or_404(
            Staff.objects.select_related('user'),
            pk=request.POST.get('staff_id'),
        )
        if not staff.user:
            return JsonResponse({
                'success': False,
                'message': 'This Staff record has no linked user account. Create or link an account before changing its status.',
            }, status=400)
        staff.user.is_active = not staff.user.is_active
        staff.user.save(update_fields=['is_active'])
        state = 'activated' if staff.user.is_active else 'deactivated'
        return JsonResponse({
            'success': True,
            'message': f'Staff account {staff.user.username} {state} successfully.',
            'is_active': staff.user.is_active,
        })
    def _create(self, request):
        form_data = request.POST.copy()
        form_data['user_type'] = UserType.STAFF
        user_form = UserAccountForm(form_data)
        profile_form = StaffProfileForm(request.POST, request.FILES)
        member_id = request.POST.get('member_id')
        linked_member = None
        if member_id:
            linked_member = get_object_or_404(Member, pk=member_id)
            if linked_member.user_id:
                return JsonResponse({'success': False, 'message': 'That member is already linked to another account.'})

        # Evaluate validation rules across both forms concurrently
        profile_required = True
        profile_valid = profile_form.is_valid()
        if user_form.is_valid() and profile_valid:
            try:
                with transaction.atomic():
                    # 1. Commit Core Account Record
                    user = user_form.save(commit=False)
                    user.user_type = UserType.STAFF
                    if linked_member:
                        user.first_name = linked_member.christian_name
                        user.last_name = linked_member.family_name
                    password = user_form.cleaned_data.get('password')
                    if password:
                        user.set_password(password)
                    else:
                        user.set_unusable_password()
                    user.save()

                    # 2. Assign Corresponding System Profile
                    if user.user_type == UserType.ADMIN:
                        AdminHOD.objects.create(
                            user=user,
                            phone_number=request.POST.get('phone', ''),
                            bio=f"System Administrator Account for {user.username}."
                        )
                    elif user.user_type == UserType.STAFF:
                        # Only employment accounts receive a Staff profile.
                        staff_profile = profile_form.save(commit=False)
                        staff_profile.user = user
                        staff_profile.save()
                    if linked_member:
                        linked_member.user = user
                        linked_member.save(update_fields=['user'])

                return JsonResponse({
                    'success': True,
                    'message': f'System Account "{user.username}" created successfully.',
                    'user': {'id': user.pk, 'username': user.username, 'type': user.user_type}
                })
            except Exception as e:
                return JsonResponse({'success': False, 'message': f'Transaction error: {str(e)}'})
        else:
            # Consolidate standard field validation errors across forms
            errors = {}
            errors.update(user_form.errors)
            if profile_required:
                errors.update(profile_form.errors)
            return JsonResponse({
                'success': False,
                'message': 'Please correct the errors highlighted below.',
                'errors': errors
            })

    def _update(self, request):
        user_id = request.POST.get('id')
        if not user_id:
            return JsonResponse({'success': False, 'message': 'User identifier key is required.'})

        user = get_object_or_404(CustomUser, pk=user_id)
        
        # Fetch or initialize the corresponding profile record
        staff_instance = getattr(user, 'staff_profile', None)

        form_data = request.POST.copy()
        form_data['user_type'] = UserType.STAFF
        user_form = UserAccountForm(form_data, instance=user)
        profile_form = StaffProfileForm(request.POST, request.FILES, instance=staff_instance)
        member_id = request.POST.get('member_id')
        linked_member = None
        if member_id:
            linked_member = get_object_or_404(Member, pk=member_id)
            if linked_member.user_id and linked_member.user_id != user.id:
                return JsonResponse({'success': False, 'message': 'That member is already linked to another account.'})

        profile_required = True
        profile_valid = profile_form.is_valid()
        if user_form.is_valid() and profile_valid:
            try:
                with transaction.atomic():
                    # Save user modifications
                    updated_user = user_form.save(commit=False)
                    updated_user.user_type = UserType.STAFF
                    if linked_member:
                        updated_user.first_name = linked_member.christian_name
                        updated_user.last_name = linked_member.family_name
                    password = user_form.cleaned_data.get('password')
                    if password:
                        updated_user.set_password(password)
                    updated_user.save()

                    # Sync relational profile blocks if the user is a staff member
                    if updated_user.user_type == UserType.MEMBER:
                        if staff_instance:
                            staff_instance.delete()
                    elif updated_user.user_type == UserType.STAFF:
                        if hasattr(updated_user, 'hod_profile'):
                            updated_user.hod_profile.delete()
                        profile = profile_form.save(commit=False)
                        profile.user = updated_user
                        profile.save()
                    Member.objects.filter(user=updated_user).exclude(pk=member_id or 0).update(user=None)
                    if linked_member:
                        linked_member.user = updated_user
                        linked_member.save(update_fields=['user'])
                    else:
                        if staff_instance:
                            staff_instance.delete()
                        if updated_user.user_type == UserType.ADMIN:
                            AdminHOD.objects.get_or_create(
                                user=updated_user,
                                defaults={'phone_number': request.POST.get('phone', '')}
                            )

                return JsonResponse({
                    'success': True,
                    'message': f'Account registration settings for "{updated_user.username}" synchronized.',
                    'user': {'id': updated_user.pk, 'username': updated_user.username, 'type': updated_user.user_type}
                })
            except Exception as e:
                return JsonResponse({'success': False, 'message': str(e)})
        else:
            errors = {}
            errors.update(user_form.errors)
            if profile_required:
                errors.update(profile_form.errors)
            return JsonResponse({
                'success': False,
                'message': 'Please correct errors on active tabs.',
                'errors': errors
            })

    def _delete(self, request):
        user_id = request.POST.get('id')
        if not user_id:
            return JsonResponse({'success': False, 'message': 'Target profile key missing.'})
        
        user = get_object_or_404(CustomUser, pk=user_id)
        try:
            username = user.username
            # On cascade, OneToOne fields automatically delete linked profiles securely
            user.delete()
            return JsonResponse({
                'success': True, 
                'message': f'Account record for user "{username}" has been purged safely.'
            })
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)})
        

@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class StaffDetailView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/staff_detail.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        staff_id = self.kwargs.get('staff_id')
        staff = get_object_or_404(
            Staff.objects.select_related(
                'user', 'user__member_profile__household__community__zone'
            ),
            pk=staff_id,
        )
        ctx['staff'] = staff
        return ctx