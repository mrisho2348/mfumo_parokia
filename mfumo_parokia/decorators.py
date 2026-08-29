from django.http import HttpResponseForbidden
from functools import wraps

def role_required(allowed_roles):
    def decorator(view_func):
        @wraps(view_func)
        def wrapper(request, *args, **kwargs):
            if not request.user.is_authenticated:
                return HttpResponseForbidden("You must be logged in.")
            try:
                profile = request.user.userprofile
                if profile.role not in allowed_roles:
                    return HttpResponseForbidden("You do not have permission to view this page.")
            except UserProfile.DoesNotExist:
                return HttpResponseForbidden("User profile not found.")
            return view_func(request, *args, **kwargs)
        return wrapper
    return decorator