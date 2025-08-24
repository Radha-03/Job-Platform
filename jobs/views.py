from django.shortcuts import render
from django.shortcuts import render, redirect
from .models import Job,JobApplication
from .forms import JobForm
from django.contrib.auth.decorators import login_required

@login_required
def job_list(request):
    jobs = Job.objects.all()
    return render(request, 'jobs/job_list.html', {'jobs': jobs})

@login_required
def post_job(request):
    if request.method == 'POST':
        form = JobForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.recruiter = request.user
            job.save()
            return redirect('job_list')
    else:
        form = JobForm()
    return render(request, 'jobs/post_job.html', {'form': form})

@login_required
def apply_job(request, job_id):
    job = Job.objects.get(id=job_id)
    JobApplication.objects.create(job=job, job_seeker=request.user)
    return redirect('job_list')
