from django.contrib.auth.decorators import login_required
from django.shortcuts import render


@login_required
def staff_dashboard(request):
    return render(request, 'staff_panel/dashboard.html')
