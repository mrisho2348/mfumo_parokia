from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from accounts.decorators import role_required


@login_required
@role_required(allowed_positions=['CATECHIST'])
def catechist_dashboard(request):
    return render(request, 'catechist_panel/dashboard.html')
