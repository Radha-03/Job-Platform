from django.db import models
from django.contrib.auth.models import User

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    user_type = models.CharField(max_length=20, choices=[('job_seeker', 'Job Seeker'), ('job_recruiter', 'Job Recruiter')])

# In accounts/models.py
from django.contrib.auth.models import AbstractUser 
from django.db import models

class CustomUser (AbstractUser ):
    user_type = models.CharField(max_length=20, choices=[('job_seeker', 'Job Seeker'), ('job_recruiter', 'Job Recruiter')])