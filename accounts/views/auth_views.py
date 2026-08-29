from django.contrib.auth.views import LoginView
from django.shortcuts import redirect
from django.contrib import messages
from django.urls import reverse_lazy
from django.contrib.auth import login
from wafanyakazi.models import CustomUser


class CustomLoginView(LoginView):
    template_name = 'registration/login.html'
    redirect_authenticated_user = True

    def form_invalid(self, form):
        username = self.request.POST.get('username', '').strip()
        password = self.request.POST.get('password', '')
        inactive_user = CustomUser.objects.filter(username=username).first()
        if inactive_user and inactive_user.check_password(password) and not inactive_user.is_active:
            messages.error(
                self.request,
                'Account yako haijawezeshwa kwa sasa. Tafadhali wasiliana na Administrator kwa msaada.',
            )
            self.extra_context = {'inactive_account': True}
        return super().form_invalid(form)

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

        role_dashboards = {
            'MEMBER': 'member:dashboard',
            'APOSTOLATE_LEADER': 'apostolate_leader:dashboard',
        }
        if user.user_type == 'COMMUNITY_LEADER':
            return reverse_lazy('community_leader:dashboard')
        if user.user_type in role_dashboards:
            return reverse_lazy(role_dashboards[user.user_type])

        try:
            position = user.staff_profile.position
        except Exception:
            return reverse_lazy('login')

        return reverse_lazy({
            'SECRETARY': 'secretary:dashboard',
            'ACCOUNTANT': 'accountant:dashboard',
            'PRIEST': 'priest:dashboard',
            'CATECHIST': 'catechist:dashboard',
        }.get(position, 'staff_portal:dashboard'))
