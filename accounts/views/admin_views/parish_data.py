from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from accounts.decorators import role_required

@login_required
@role_required(allowed_user_types=['ADMIN'])
def parish_data(request):
    return render(request, 'admin_panel/parish_data.html')