from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from accounts.decorators import role_required
from django.contrib.admin.models import LogEntry
from wafanyakazi.models import CustomUser   # import custom user model

@login_required
@role_required(allowed_user_types=['ADMIN'])
def audit_logs(request):
    logs = LogEntry.objects.select_related('user').order_by('-action_time')
    
    # Filter parameters
    user_id = request.GET.get('user')
    action = request.GET.get('action')
    search = request.GET.get('search', '')
    
    if user_id:
        logs = logs.filter(user_id=user_id)
    if action:
        logs = logs.filter(action_flag=action)
    if search:
        logs = logs.filter(
            Q(user__username__icontains=search) |
            Q(user__first_name__icontains=search) |
            Q(user__last_name__icontains=search) |
            Q(content_type__model__icontains=search) |
            Q(object_repr__icontains=search) |
            Q(change_message__icontains=search)
        )
    
    # Get all active users (or staff users) – adjust as needed
    all_users = CustomUser.objects.filter(is_active=True).order_by('username')
    
    context = {
        'logs': logs,
        'users': all_users,
        'selected_user': int(user_id) if user_id else None,
        'selected_action': action,
        'search_query': search,
        'addition_count': logs.filter(action_flag=1).count(),
        'change_count': logs.filter(action_flag=2).count(),
        'deletion_count': logs.filter(action_flag=3).count(),
        'total_logs': logs.count(),
    }
    return render(request, 'admin_panel/audit_logs.html', context)