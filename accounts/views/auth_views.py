from django.contrib.auth.views import LoginView
from django.shortcuts import redirect
from django.contrib import messages
from django.urls import reverse_lazy
from django.contrib.auth import login


class CustomLoginView(LoginView):
    template_name = 'registration/login.html'
    redirect_authenticated_user = True

    def form_valid(self, form):
        user = form.get_user()
        if not user.is_active:
            messages.error(self.request, 'Your account is deactivated. Please contact the administrator.')
            return self.form_invalid(form)
        login(self.request, user)
        return redirect(self.get_success_url())

    def get_success_url(self):
        user = self.request.user
        if user.user_type == 'ADMIN':
            return reverse_lazy('accounts:admin_dashboard')
        try:
            position = user.staff_profile.position
        except Exception:
            return reverse_lazy('login')

        role_dashboards = {
            'SECRETARY': 'secretary_dashboard',
            'ACCOUNTANT': 'accountant_dashboard',
            'PRIEST': 'priest_dashboard',
            'CATECHIST': 'catechist_dashboard',
        }
        return reverse_lazy(role_dashboards.get(position, 'staff_dashboard'))
