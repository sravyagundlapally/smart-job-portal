from django.shortcuts import redirect
from django.core.exceptions import PermissionDenied
from .models import Profile

def recruiter_required(view_func):
    def wrapper(request, *args, **kwargs):
        profile = Profile.objects.get(user=request.user)
        if profile.role == 'recruiter':
            return view_func(request, *args, **kwargs)
        raise PermissionDenied
    return wrapper


def jobseeker_required(view_func):
    def wrapper(request, *args, **kwargs):
        profile = Profile.objects.get(user=request.user)
        if profile.role == 'jobseeker':
            return view_func(request, *args, **kwargs)
        raise PermissionDenied
    return wrapper
