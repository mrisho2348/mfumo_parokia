from functools import wraps
from django.core.exceptions import PermissionDenied
from django.contrib.auth import REDIRECT_FIELD_NAME
from django.shortcuts import resolve_url
from django.http import HttpResponseRedirect
from django.shortcuts import render

def role_required(allowed_positions=None, allowed_user_types=None):
    def decorator(view_func):
        @wraps(view_func)
        def wrapper(request, *args, **kwargs):
            if not request.user.is_authenticated:
                return HttpResponseRedirect(resolve_url('login'))
            user = request.user
            if not user.is_active:
                return render(request, '403.html', 
                              {'message': 'Your account is deactivated. Please contact the administrator.'}, 
                              status=403)
            if allowed_user_types and user.user_type in allowed_user_types:
                return view_func(request, *args, **kwargs)
            if allowed_positions:
                try:
                    position = user.staff_profile.position
                    if position in allowed_positions:
                        return view_func(request, *args, **kwargs)
                except:
                    pass
            # Access denied
            return render(request, '403.html', 
                          {'message': 'You do not have permission to access this page.'}, 
                          status=403)
        return wrapper
    return decorator