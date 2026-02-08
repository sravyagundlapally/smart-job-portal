from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from accounts.utils import recruiter_required
from .models import Job
from applications.models import Application
from django.contrib import messages
from django.db.models import Q
from django.shortcuts import get_object_or_404

@login_required
def job_list(request):
    query = request.GET.get('q', '')
    jobs = Job.objects.all()

    if query:
        jobs = jobs.filter(
            Q(title__icontains=query) |
            Q(skills__icontains=query) |
            Q(location__icontains=query)
        )

    applied_jobs = []
    if request.user.profile.role == 'jobseeker':
        applied_jobs = Application.objects.filter(
            applicant=request.user
        ).values_list('job_id', flat=True)

    return render(request, 'jobs/job_list.html', {
        'jobs': jobs,
        'applied_jobs': applied_jobs,
        'query': query
    })
@login_required
@recruiter_required
def post_job(request):
    if request.method == 'POST':
        Job.objects.create(
            recruiter=request.user,
            title=request.POST['title'],
            description=request.POST['description'],
            skills=request.POST['skills'],
            location=request.POST['location']
        )
        messages.success(request, "Job posted successfully!")
        return redirect('dashboard')

    return render(request, 'jobs/post_job.html')

@login_required
@recruiter_required
def edit_job(request, job_id):
    job = get_object_or_404(Job, id=job_id, recruiter=request.user)

    if request.method == 'POST':
        job.title = request.POST['title']
        job.description = request.POST['description']
        job.skills = request.POST['skills']
        job.location = request.POST['location']
        job.save()
        messages.success(request, "Job updated successfully!")
        return redirect('dashboard')

    return render(request, 'jobs/edit_job.html', {'job': job})


@login_required
@recruiter_required
def delete_job(request, job_id):
    job = get_object_or_404(Job, id=job_id, recruiter=request.user)
    job.delete()
    messages.success(request, "Job deleted successfully!")
    return redirect('dashboard')