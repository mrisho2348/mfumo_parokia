from django.utils import timezone
from django.shortcuts import redirect
from django.contrib.auth import logout
from datetime import timedelta

INACTIVITY_LIMIT = timedelta(seconds=3600)   # 1 hour

class SessionInactivityMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.user.is_authenticated:
            last_activity = request.session.get('last_activity')
            now = timezone.now()
            if last_activity:
                last_activity = timezone.datetime.fromisoformat(last_activity)
                if now - last_activity > INACTIVITY_LIMIT:
                    logout(request)
                    request.session.flush()
                    return redirect('login')  # name your login URL
            request.session['last_activity'] = now.isoformat()
        return self.get_response(request)