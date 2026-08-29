from django.contrib.auth.views import LoginView
from django.shortcuts import redirect
from django.contrib import messages
from django.urls import reverse_lazy
from django.contrib.auth import authenticate, login
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from accounts.decorators import role_required


class CustomLoginView(LoginView):
    template_name = 'registration/login.html'
    redirect_authenticated_user = True  # redirect if already logged in

    def form_valid(self, form):
        # Check if user is active before login
        user = form.get_user()
        if not user.is_active:
            messages.error(self.request, "Your account is deactivated. Please contact the administrator.")
            return self.form_invalid(form)
        # Perform login
        login(self.request, user)
        return redirect(self.get_success_url())

    def get_success_url(self):
        user = self.request.user
        if user.user_type == 'ADMIN':
            return reverse_lazy('admin_dashboard')
        # For staff users, check position from staff_profile
        try:
            position = user.staff_profile.position
        except:
            # fallback (should not happen)
            return reverse_lazy('login')
        
        # Map position to dashboard URL names
        role_dashboards = {
            'SECRETARY': 'secretary_dashboard',
            'ACCOUNTANT': 'accountant_dashboard',
            'PRIEST': 'priest_dashboard',
            'CATECHIST': 'catechist_dashboard',
            # Others can go to a default staff dashboard
        }
        return reverse_lazy(role_dashboards.get(position, 'staff_dashboard'))
    

@login_required
@role_required(allowed_user_types=['ADMIN'])
def admin_dashboard(request):
    return render(request, 'dashboards/admin.html')


@login_required
@role_required(allowed_positions=['SECRETARY'])
def secretary_dashboard(request):
    return render(request, 'dashboards/secretary.html')


@login_required
@role_required(allowed_positions=['ACCOUNTANT'])
def accountant_dashboard(request):
    return render(request, 'dashboards/accountant.html')


@login_required
@role_required(allowed_positions=['PRIEST'])
def priest_dashboard(request):
    return render(request, 'dashboards/priest.html')


@login_required
@role_required(allowed_positions=['CATECHIST'])
def catechist_dashboard(request):
    return render(request, 'dashboards/catechist.html')


@login_required
def staff_dashboard(request):
    """Default dashboard for staff members"""
    return render(request, 'dashboards/staff.html')

@login_required
@role_required(allowed_positions=['ACCOUNTANT'])
def accountant_dashboard(request):
    return render(request, 'dashboards/accountant.html')