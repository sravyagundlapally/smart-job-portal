from django.db import models
from django.contrib.auth.models import User
from jobs.models import Job

class Application(models.Model):
    job = models.ForeignKey(Job, on_delete=models.CASCADE)
    applicant = models.ForeignKey(User, on_delete=models.CASCADE)
    resume = models.FileField(upload_to='resumes/')
    status = models.CharField(max_length=20, default='Applied')

    def __str__(self):
        return f"{self.applicant.username} - {self.job.title}"


