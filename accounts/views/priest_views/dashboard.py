from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from accounts.decorators import role_required


@login_required
@role_required(allowed_positions=['PRIEST'])
def priest_dashboard(request):
    return render(request, 'priest_panel/dashboard.html')
