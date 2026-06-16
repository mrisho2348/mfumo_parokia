from django.views.generic import TemplateView
from django.db.models import Count, Q
from django.views import View
from django.http import JsonResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from accounts.decorators import role_required
from fedha.models import Contribution
from liturujia.models import Sacrament
from wanajumuiya.models import Zone, Community, Household, Member
from accounts.forms.admin_forms import ZoneForm, CommunityForm, HouseholdForm, MemberForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.utils.decorators import method_decorator

# ---------- ZONE CRUD ----------
@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class ZoneListView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/zone_list.html'
    
    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        # Annotate zones with counts of communities, households, and members
        zones = Zone.objects.annotate(
            community_count=Count('community', distinct=True),
            household_count=Count('community__household', distinct=True),
            member_count=Count('community__household__member', distinct=True),
        )
        ctx['zones'] = zones
        
        # Statistics for top cards
        ctx['total_zones'] = zones.count()
        ctx['total_communities'] = Community.objects.count()
        ctx['total_households'] = Household.objects.count()
        ctx['total_members'] = Member.objects.count()
        
        return ctx
    
@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class ZoneCRUDView(LoginRequiredMixin, View):
    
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
        form = ZoneForm(request.POST)
        if form.is_valid():
            try:
                zone = form.save()
                return JsonResponse({
                    'success': True,
                    'message': f'Zone "{zone.name}" created successfully.',
                    'zone': {'id': zone.pk, 'name': zone.name, 'description': zone.description}
                })
            except Exception as e:
                return JsonResponse({'success': False, 'message': str(e)},)
        else:
            # Explicitly convert errors to a serializable format
            errors = dict(form.errors)
            return JsonResponse({
                'success': False,
                'message': 'Please correct the errors below.',
                'errors': errors
            })
    
    def _update(self, request):
        zone_id = request.POST.get('id')
        if not zone_id:
            return JsonResponse({'success': False, 'message': 'Zone ID required'})
        
        zone = get_object_or_404(Zone, pk=zone_id)
        form = ZoneForm(request.POST, instance=zone)
        
        if form.is_valid():
            try:
                zone = form.save()
                return JsonResponse({
                    'success': True,
                    'message': f'Zone "{zone.name}" updated successfully.',
                    'zone': {
                        'id': zone.pk,
                        'name': zone.name,
                        'description': zone.description,
                    }
                })
            except Exception as e:
                return JsonResponse({'success': False, 'message': str(e)})
        else:
            return JsonResponse({
                'success': False,
                'message': 'Please correct the errors below.',
                'errors': form.errors
            })
    
    def _delete(self, request):
        zone_id = request.POST.get('id')
        if not zone_id:
            return JsonResponse({'success': False, 'message': 'Zone ID required'})
        
        zone = get_object_or_404(Zone, pk=zone_id)
        
        # Check dependencies: if zone has communities, cannot delete
        if zone.community_set.exists():
            return JsonResponse({
                'success': False,
                'message': f'Cannot delete zone "{zone.name}" because it has associated communities.'
            })
        
        try:
            zone_name = zone.name
            zone.delete()
            return JsonResponse({
                'success': True,
                'message': f'Zone "{zone_name}" deleted successfully.'
            })
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)})    

# ---------- COMMUNITY CRUD ----------
@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class CommunityListView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/community_list.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        
        # Filter parameters
        zone_id = self.request.GET.get('zone')
        search_query = self.request.GET.get('search', '')
        
        # Base queryset with annotations
        communities = Community.objects.select_related('zone').annotate(
            household_count=Count('household', distinct=True),
            member_count=Count('household__member', distinct=True),
        ).order_by('zone__name', 'name')
        
        # Apply filters
        if zone_id:
            communities = communities.filter(zone_id=zone_id)
        if search_query:
            communities = communities.filter(
                Q(name__icontains=search_query) |
                Q(zone__name__icontains=search_query)
            )
        
        ctx['communities'] = communities
        ctx['total_communities'] = communities.count()
        
        # Statistics
        ctx['total_zones'] = Zone.objects.count()
        ctx['total_households'] = Household.objects.count()
        ctx['total_members'] = Member.objects.count()
        
        # Zone stats for progress bars
        zones_with_counts = Zone.objects.annotate(
            community_count=Count('community')
        ).values('id', 'name', 'community_count')
        ctx['zone_stats'] = zones_with_counts
        
        # Filter options
        ctx['zones'] = Zone.objects.all().order_by('name')
        ctx['selected_zone'] = int(zone_id) if zone_id else None
        ctx['search_query'] = search_query
        
        return ctx

@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class CommunityCRUDView(LoginRequiredMixin, View):
    
    def post(self, request):
        action = request.POST.get('action')
        is_ajax = request.headers.get('X-Requested-With') == 'XMLHttpRequest'
        
        if not is_ajax:
            return JsonResponse({'success': False, 'message': 'AJAX required'}, status=400)
        
        if action == 'create':
            return self._create(request)
        elif action == 'update':
            return self._update(request)
        elif action == 'delete':
            return self._delete(request)
        else:
            return JsonResponse({'success': False, 'message': 'Invalid action'}, status=400)
    
    def _create(self, request):
        form = CommunityForm(request.POST)
        if form.is_valid():
            try:
                community = form.save()
                return JsonResponse({
                    'success': True,
                    'message': f'Community "{community.name}" created successfully.',
                    'community': {
                        'id': community.pk,
                        'name': community.name,
                        'zone': community.zone.name if community.zone else '',
                        'zone_id': community.zone_id,
                        'description': community.description or '',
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
        community_id = request.POST.get('id')
        if not community_id:
            return JsonResponse({'success': False, 'message': 'Community ID required'})
        
        community = get_object_or_404(Community, pk=community_id)
        form = CommunityForm(request.POST, instance=community)
        
        if form.is_valid():
            try:
                community = form.save()
                return JsonResponse({
                    'success': True,
                    'message': f'Community "{community.name}" updated successfully.',
                    'community': {
                        'id': community.pk,
                        'name': community.name,
                        'zone': community.zone.name if community.zone else '',
                        'zone_id': community.zone_id,
                        'description': community.description or '',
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
        community_id = request.POST.get('id')
        if not community_id:
            return JsonResponse({'success': False, 'message': 'Community ID required'})
        
        community = get_object_or_404(Community, pk=community_id)
        
        # Check if community has households
        if community.household_set.exists():
            return JsonResponse({
                'success': False,
                'message': f'Cannot delete community "{community.name}" because it has {community.household_set.count()} household(s).'
            })
        
        try:
            community_name = community.name
            community.delete()
            return JsonResponse({
                'success': True,
                'message': f'Community "{community_name}" deleted successfully.'
            })
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)})
        

# ---------- HOUSEHOLD CRUD ----------
@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class HouseholdListView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/household_list.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        
        # Filters
        community_id = self.request.GET.get('community')
        zone_id = self.request.GET.get('zone')
        search_query = self.request.GET.get('search', '')
        
        # Base queryset with counts
        households = Household.objects.select_related('community__zone').annotate(
            member_count=Count('member', distinct=True)
        ).order_by('-registration_date', 'head_of_household')
        
        if community_id:
            households = households.filter(community_id=community_id)
        if zone_id:
            households = households.filter(community__zone_id=zone_id)
        if search_query:
            households = households.filter(
                Q(head_of_household__icontains=search_query) |
                Q(phone__icontains=search_query) |
                Q(community__name__icontains=search_query)
            )
        
        ctx['households'] = households
        ctx['total_households'] = households.count()
        
        # Statistics
        ctx['total_zones'] = Zone.objects.count()
        ctx['total_communities'] = Community.objects.count()
        ctx['total_members'] = Member.objects.count()
        
        # Filter options
        ctx['zones'] = Zone.objects.all().order_by('name')
        ctx['communities'] = Community.objects.select_related('zone').all().order_by('zone__name', 'name')
        ctx['selected_zone'] = int(zone_id) if zone_id else None
        ctx['selected_community'] = int(community_id) if community_id else None
        ctx['search_query'] = search_query
        
        return ctx


@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class HouseholdCRUDView(LoginRequiredMixin, View):
    
    def post(self, request):
        action = request.POST.get('action')
        is_ajax = request.headers.get('X-Requested-With') == 'XMLHttpRequest'
        if not is_ajax:
            return JsonResponse({'success': False, 'message': 'AJAX required'}, status=400)
        
        if action == 'create':
            return self._create(request)
        elif action == 'update':
            return self._update(request)
        elif action == 'delete':
            return self._delete(request)
        else:
            return JsonResponse({'success': False, 'message': 'Invalid action'}, status=400)
    
    def _create(self, request):
        form = HouseholdForm(request.POST)
        if form.is_valid():
            try:
                household = form.save()
                return JsonResponse({
                    'success': True,
                    'message': f'Household "{household.head_of_household}" created successfully.',
                    'household': {
                        'id': household.pk,
                        'head': household.head_of_household,
                        'community': household.community.name if household.community else '',
                        'community_id': household.community_id,
                        'phone': household.phone,
                        'address': household.address,
                        # 'members': household.member_count,
                        'reg_date': household.registration_date.strftime('%Y-%m-%d'),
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
        household_id = request.POST.get('id')
        if not household_id:
            return JsonResponse({'success': False, 'message': 'Household ID required'})
        household = get_object_or_404(Household, pk=household_id)
        form = HouseholdForm(request.POST, instance=household)
        if form.is_valid():
            try:
                household = form.save()
                return JsonResponse({
                    'success': True,
                    'message': f'Household "{household.head_of_household}" updated successfully.',
                    'household': {
                        'id': household.pk,
                        'head': household.head_of_household,
                        'community': household.community.name if household.community else '',
                        'community_id': household.community_id,
                        'phone': household.phone,
                        'address': household.address,
                        # 'members': household.member_count,
                        'reg_date': household.registration_date.strftime('%Y-%m-%d'),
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
        household_id = request.POST.get('id')
        if not household_id:
            return JsonResponse({'success': False, 'message': 'Household ID required'})
        household = get_object_or_404(Household, pk=household_id)
        # Prevent deletion if members exist
        if household.member_set.exists():
            return JsonResponse({
                'success': False,
                'message': f'Cannot delete household "{household.head_of_household}" because it has {household.member_set.count()} member(s).'
            })
        try:
            household_name = household.head_of_household
            household.delete()
            return JsonResponse({'success': True, 'message': f'Household "{household_name}" deleted successfully.'})
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)})
        

# ---------- MEMBER CRUD ----------
@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class MemberListView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/member_list.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        
        # Filters
        household_id = self.request.GET.get('household')
        community_id = self.request.GET.get('community')
        zone_id = self.request.GET.get('zone')
        baptized = self.request.GET.get('baptized')
        apostolate = self.request.GET.get('apostolate')
        search_query = self.request.GET.get('search', '')
        
        # Base queryset with related data
        members = Member.objects.select_related('household__community__zone').order_by('christian_name')
        
        # Apply filters
        if household_id:
            members = members.filter(household_id=household_id)
        if community_id:
            members = members.filter(household__community_id=community_id)
        if zone_id:
            members = members.filter(household__community__zone_id=zone_id)
        if baptized is not None and baptized != '':
            members = members.filter(is_baptized=baptized == 'true')
        if apostolate is not None and apostolate != '':
            members = members.filter(is_apostolate_member=apostolate == 'true')
        if search_query:
            members = members.filter(
                Q(christian_name__icontains=search_query) |
                Q(family_name__icontains=search_query) |
                Q(phone__icontains=search_query) |
                Q(household__head_of_household__icontains=search_query)
            )
        
        ctx['members'] = members
        ctx['total_members'] = members.count()
        
        # Statistics
        ctx['total_zones'] = Zone.objects.count()
        ctx['total_communities'] = Community.objects.count()
        ctx['total_households'] = Household.objects.count()
        
        # Counts for summary cards (all time)
        ctx['baptized_count'] = Member.objects.filter(is_baptized=True).count()
        ctx['apostolate_count'] = Member.objects.filter(is_apostolate_member=True).count()
        
        # Filter options
        ctx['zones'] = Zone.objects.all().order_by('name')
        ctx['communities'] = Community.objects.select_related('zone').all().order_by('zone__name', 'name')
        ctx['households'] = Household.objects.select_related('community__zone').all().order_by('head_of_household')
        
        ctx['selected_zone'] = int(zone_id) if zone_id else None
        ctx['selected_community'] = int(community_id) if community_id else None
        ctx['selected_household'] = int(household_id) if household_id else None
        ctx['selected_baptized'] = baptized
        ctx['selected_apostolate'] = apostolate
        ctx['search_query'] = search_query
        
        return ctx


@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class MemberCRUDView(LoginRequiredMixin, View):
    
    def post(self, request):
        action = request.POST.get('action')
        is_ajax = request.headers.get('X-Requested-With') == 'XMLHttpRequest'
        if not is_ajax:
            return JsonResponse({'success': False, 'message': 'AJAX required'}, status=400)
        
        if action == 'create':
            return self._create(request)
        elif action == 'update':
            return self._update(request)
        elif action == 'delete':
            return self._delete(request)
        else:
            return JsonResponse({'success': False, 'message': 'Invalid action'}, status=400)
    
    def _create(self, request):
        form = MemberForm(request.POST)
        if form.is_valid():
            try:
                member = form.save()
                return JsonResponse({
                    'success': True,
                    'message': f'Member "{member.christian_name} {member.family_name}" created successfully.',
                    'member': {
                        'id': member.pk,
                        'name': f"{member.christian_name} {member.family_name}",
                        'household': member.household.head_of_household,
                        'household_id': member.household_id,
                        'gender': member.get_gender_display(),
                        'baptized': member.is_baptized,
                        'apostolate': member.is_apostolate_member,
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
        member_id = request.POST.get('id')
        if not member_id:
            return JsonResponse({'success': False, 'message': 'Member ID required'})
        member = get_object_or_404(Member, pk=member_id)
        form = MemberForm(request.POST, instance=member)
        if form.is_valid():
            try:
                member = form.save()
                return JsonResponse({
                    'success': True,
                    'message': f'Member "{member.christian_name} {member.family_name}" updated successfully.',
                    'member': {
                        'id': member.pk,
                        'name': f"{member.christian_name} {member.family_name}",
                        'household': member.household.head_of_household,
                        'household_id': member.household_id,
                        'gender': member.get_gender_display(),
                        'baptized': member.is_baptized,
                        'apostolate': member.is_apostolate_member,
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
        member_id = request.POST.get('id')
        if not member_id:
            return JsonResponse({'success': False, 'message': 'Member ID required'})
        member = get_object_or_404(Member, pk=member_id)
        try:
            member_name = f"{member.christian_name} {member.family_name}"
            member.delete()
            return JsonResponse({'success': True, 'message': f'Member "{member_name}" deleted successfully.'})
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)})


# ---------- ZONE SPECIFIC VIEWS ----------
@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class ZoneCommunitiesView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/zone_communities.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        zone_id = self.kwargs.get('zone_id')
        zone = get_object_or_404(Zone, pk=zone_id)
        ctx['zone'] = zone
        # Get communities for this zone with counts
        communities = Community.objects.filter(zone=zone).annotate(
            household_count=Count('household'),
            member_count=Count('household__member')
        ).order_by('name')
        ctx['communities'] = communities
        ctx['total_communities'] = communities.count()
        return ctx


@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class ZoneHouseholdsView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/zone_households.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        zone_id = self.kwargs.get('zone_id')
        zone = get_object_or_404(Zone, pk=zone_id)
        ctx['zone'] = zone
        
        # Households in this zone (via community) with member count
        households = Household.objects.filter(community__zone=zone).select_related('community').annotate(
            member_count=Count('member')
        ).order_by('head_of_household')
        ctx['households'] = households
        ctx['total_households'] = households.count()
        
        # Statistics
        ctx['total_communities'] = Community.objects.filter(zone=zone).count()
        ctx['total_members'] = Member.objects.filter(household__community__zone=zone).count()
        
        # Communities within this zone (for the dropdown in add/edit forms)
        ctx['communities'] = Community.objects.filter(zone=zone).order_by('name')
        
        return ctx


@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class ZoneMembersView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/zone_members.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        zone_id = self.kwargs.get('zone_id')
        zone = get_object_or_404(Zone, pk=zone_id)
        ctx['zone'] = zone
        
        # Members in this zone (via community -> household)
        members = Member.objects.filter(household__community__zone=zone).select_related(
            'household', 'household__community'
        ).order_by('christian_name')
        ctx['members'] = members
        ctx['total_members'] = members.count()
        
        # Statistics
        ctx['total_communities'] = Community.objects.filter(zone=zone).count()
        ctx['total_households'] = Household.objects.filter(community__zone=zone).count()
        
        # Households within this zone (for the member form dropdown)
        ctx['households'] = Household.objects.filter(community__zone=zone).select_related('community').order_by('head_of_household')
        
        return ctx


# ---------- COMMUNITY SPECIFIC VIEWS ----------
@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class CommunityHouseholdsView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/community_households.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        community_id = self.kwargs.get('community_id')
        community = get_object_or_404(Community, pk=community_id)
        ctx['community'] = community
        households = Household.objects.filter(community=community).annotate(
            member_count=Count('member')
        ).order_by('head_of_household')
        ctx['households'] = households
        ctx['total_households'] = households.count()
        ctx['total_members'] = Member.objects.filter(household__community=community).count()
        return ctx


@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class CommunityMembersView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/community_members.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        community_id = self.kwargs.get('community_id')
        community = get_object_or_404(Community, pk=community_id)
        ctx['community'] = community
        members = Member.objects.filter(household__community=community).select_related('household').order_by('christian_name')
        ctx['members'] = members
        ctx['total_members'] = members.count()
        ctx['total_households'] = Household.objects.filter(community=community).count()
        # Add households in this community for the dropdown in the member form
        ctx['households'] = Household.objects.filter(community=community).order_by('head_of_household')
        return ctx


@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class HouseholdMembersView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/household_members.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        household_id = self.kwargs.get('household_id')
        household = get_object_or_404(Household, pk=household_id)
        ctx['household'] = household
        members = Member.objects.filter(household=household).order_by('christian_name')
        ctx['members'] = members
        ctx['total_members'] = members.count()
        return ctx
    

@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class MemberDetailView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/member_detail.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        member_id = self.kwargs.get('member_id')
        member = get_object_or_404(Member.objects.select_related('household__community__zone'), pk=member_id)
        ctx['member'] = member
        ctx['sacraments'] = Sacrament.objects.filter(member=member).order_by('-date')
        ctx['contributions'] = Contribution.objects.filter(member=member).order_by('-date')
        return ctx


# ---------- SACRAMENT CRUD ----------
@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class SacramentListView(LoginRequiredMixin, TemplateView):
    template_name = 'admin_panel/sacrament_list.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        
        # Filter parameters
        member_id = self.request.GET.get('member')
        sacrament_type = self.request.GET.get('type')
        search_query = self.request.GET.get('search', '')
        
        # Base queryset with related data
        sacraments = Sacrament.objects.select_related(
            'member__household__community__zone'
        ).order_by('-date', 'member__christian_name')
        
        # Apply filters
        if member_id:
            try:
                sacraments = sacraments.filter(member_id=int(member_id))
            except (ValueError, TypeError):
                pass
        
        if sacrament_type:
            sacraments = sacraments.filter(sacrament_type=sacrament_type)
        
        if search_query:
            sacraments = sacraments.filter(
                Q(member__christian_name__icontains=search_query) |
                Q(member__family_name__icontains=search_query) |
                Q(minister__icontains=search_query) |
                Q(certificate_number__icontains=search_query)
            )
        
        ctx['sacraments'] = sacraments
        ctx['sacrament_types'] = Sacrament.SACRAMENT_TYPES
        ctx['members'] = Member.objects.select_related('household__community__zone').order_by('christian_name')
        # Statistics
        ctx['total_sacraments'] = Sacrament.objects.count()
        ctx['baptisms'] = Sacrament.objects.filter(sacrament_type='BAPTISM').count()
        ctx['first_communions'] = Sacrament.objects.filter(sacrament_type='FIRST_COMMUNION').count()
        ctx['confirmations'] = Sacrament.objects.filter(sacrament_type='CONFIRMATION').count()
        ctx['marriages'] = Sacrament.objects.filter(sacrament_type='MARRIAGE').count()
        
        return ctx


@method_decorator(role_required(allowed_user_types=['ADMIN']), name='dispatch')
class SacramentCRUDView(LoginRequiredMixin, View):
    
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
        from accounts.forms.admin_forms import SacramentForm
        form = SacramentForm(request.POST)
        if form.is_valid():
            try:
                sacrament = form.save()
                member = sacrament.member
                return JsonResponse({
                    'success': True,
                    'message': f'Sacrament record for {member.christian_name} created successfully.',
                    'sacrament': {
                        'id': sacrament.pk,
                        'member': member.christian_name,
                        'sacrament_type': sacrament.get_sacrament_type_display(),
                        'date': sacrament.date.strftime('%Y-%m-%d'),
                        'minister': sacrament.minister,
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
        sacrament_id = request.POST.get('id')
        if not sacrament_id:
            return JsonResponse({'success': False, 'message': 'Sacrament ID required'})
        
        sacrament = get_object_or_404(Sacrament, pk=sacrament_id)
        from accounts.forms.admin_forms import SacramentForm
        form = SacramentForm(request.POST, instance=sacrament)
        
        if form.is_valid():
            try:
                sacrament = form.save()
                member = sacrament.member
                return JsonResponse({
                    'success': True,
                    'message': f'Sacrament record for {member.christian_name} updated successfully.',
                    'sacrament': {
                        'id': sacrament.pk,
                        'member': member.christian_name,
                        'sacrament_type': sacrament.get_sacrament_type_display(),
                        'date': sacrament.date.strftime('%Y-%m-%d'),
                        'minister': sacrament.minister,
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
        sacrament_id = request.POST.get('id')
        if not sacrament_id:
            return JsonResponse({'success': False, 'message': 'Sacrament ID required'})
        
        sacrament = get_object_or_404(Sacrament, pk=sacrament_id)
        try:
            member_name = sacrament.member.christian_name
            sacrament_type = sacrament.get_sacrament_type_display()
            sacrament.delete()
            return JsonResponse({
                'success': True,
                'message': f'{sacrament_type} record for {member_name} deleted successfully.'
            })
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)})