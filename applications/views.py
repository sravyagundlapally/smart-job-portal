from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from accounts.utils import recruiter_required
from accounts.utils import jobseeker_required
from .models import Application
from jobs.models import Job
from django.contrib import messages

@login_required
@jobseeker_required
def apply_job(request, job_id):
    job = Job.objects.get(id=job_id)

    if request.method == 'POST':
        Application.objects.create(
            job=job,
            applicant=request.user,
            resume=request.FILES['resume']
        )
        messages.success(request, "Application submitted successfully!")
        return redirect('dashboard')

    return render(request, 'applications/apply_job.html', {'job': job})


@login_required
@recruiter_required
def view_applicants(request, job_id):
    job = Job.objects.get(id=job_id)
    applications = Application.objects.filter(job=job)

    return render(request, 'applications/view_applicants.html', {
        'job': job,
        'applications': applications
    })
