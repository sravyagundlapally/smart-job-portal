from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Profile
from jobs.models import Job
from applications.models import Application

from .forms import UserRegisterForm
from .models import Profile
def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(
                request,
                "Registration successful! Please login to continue."
            )
            return redirect('login')
    else:
        form = UserRegisterForm()

    return render(request, 'accounts/register.html', {'form': form})
def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(
                request,
                f"Welcome {user.username}! Login successful."
            )
            return redirect('dashboard')
        else:
            messages.error(request, "Invalid username or password")

    return render(request, 'accounts/login.html')
@login_required
def user_logout(request):
    logout(request)
    messages.success(request, "You have been logged out successfully.")
    return redirect('login')

@login_required
def dashboard(request):
    profile = Profile.objects.get(user=request.user)

    # 👨‍💼 RECRUITER DASHBOARD
    if profile.role == 'recruiter':
        jobs = Job.objects.filter(recruiter=request.user)

        job_data = []
        for job in jobs:
            applications_count = Application.objects.filter(job=job).count()
            job_data.append({
                'job': job,
                'count': applications_count
            })

        context = {
            'total_jobs': jobs.count(),
            'job_data': job_data
        }

        return render(request, 'accounts/recruiter_dashboard.html', context)

    # 👤 JOB SEEKER DASHBOARD
    applications = Application.objects.filter(applicant=request.user)

    context = {
        'total_applied': applications.count(),
        'applications': applications
    }

    return render(request, 'accounts/jobseeker_dashboard.html', context)
