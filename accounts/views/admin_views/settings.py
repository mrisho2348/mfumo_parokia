from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from accounts.decorators import role_required


@login_required
@role_required(allowed_user_types=['ADMIN'])
def settings_overview(request):
    return render(request, 'admin_panel/settings/overview.html')
