from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from accounts.decorators import role_required


@login_required
@role_required(allowed_user_types=['APOSTOLATE_LEADER'])
def apostolate_leader_dashboard(request):
    member = getattr(request.user, 'member_profile', None)
    return render(request, 'apostolate_leader_panel/dashboard.html', {'member': member})
