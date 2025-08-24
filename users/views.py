#users/views.py

from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import UserRegistrationForm
from django.contrib.auth.models import User
from .models import UserProfile

def signup(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            user_profile = UserProfile(user=user, user_type=request.POST['type'])
            user_profile.save()
            return redirect('about.html')  # Redirect to a login page or wherever you want
    else:
        form = UserRegistrationForm()
    return render(request, 'base.html', {'form': form})

# for a row code 
def register_job_seeker(request):
    if request.method == 'POST':
        form = JobSeekerRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = JobSeekerRegistrationForm()
    return render(request, 'registration/register.html', {'form': form})

def register_job_recruiter(request):
    if request.method == 'POST':
        form = JobRecruiterRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = JobRecruiterRegistrationForm()
    return render(request, 'registration/register.html', {'form': form})

def Home(request):
    return render(request, 'users/templates/home.html')

def Job_Listing(request):
    return render(request, 'users/templates/job_listing.html')

def About(request):
    return render(request, "users/templates/about.html")

def Blog(request):
    return render(request, "users/templates/blog.html")

def Blog_Details(request):
    return render(request, "users/templates/blog_details.html")

def Elements(request):
    return render(request, "users/templates/elements.html")

def Job_Details(request):
    return render(request, "users/templates/job_details.html")

def Contact(request):
    return render(request, "users/templates/contact.html")

def Login(request):
    return render(request, "users/templates/login.html")

def Single_Blog(request):
    return render(request, "users/templates/single-blog.html")