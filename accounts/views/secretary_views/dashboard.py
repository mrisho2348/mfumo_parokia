from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from accounts.decorators import role_required


@login_required
@role_required(allowed_positions=['SECRETARY'])
def secretary_dashboard(request):
    return render(request, 'secretary_panel/dashboard.html')
