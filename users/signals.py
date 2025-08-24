# users/signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth import get_user_model
from django.apps import apps

User = get_user_model()

@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        if instance.user_type == 'job_seeker':
            JobSeekerProfile = apps.get_model('users', 'JobSeekerProfile')
            JobSeekerProfile.objects.create(user=instance)
        elif instance.user_type == 'job_recruiter':
            JobRecruiterProfile = apps.get_model('users', 'JobRecruiterProfile')
            JobRecruiterProfile.objects.create(user=instance)
