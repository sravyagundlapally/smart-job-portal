from django.shortcuts import render
from django.contrib.auth import logout

def home(request):
    if request.user.is_authenticated:
        logout(request)
    return render(request, 'home.html')

def custom_403_view(request, exception):
    return render(request, '403.html', status=403)
