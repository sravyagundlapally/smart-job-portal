from django.urls import path
from .views import apply_job,view_applicants

urlpatterns = [
    path('apply/<int:job_id>/', apply_job, name='apply_job'),
    path('applicants/<int:job_id>/', view_applicants, name='view_applicants'),
]

