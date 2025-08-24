#users/urls.py
#url patterns for the users app

from django.urls import path
from .views import signup
from .views import Home, Job_Listing, About, Blog, Blog_Details, Elements, Job_Details, Contact, Login,Single_Blog

urlpatterns = [
    path('signup/', signup, name='signup'),
    path('job_listing/',Job_Listing, name='job_listing'),
    path('about/', About, name='about'),
    path('blog/', Blog, name='blog'),
    path('elements/', Elements, name='elements'),
    path('job-details/', Job_Details, name='job_details'),
    path('contact/', Contact, name='contact'),
    path('login/', Login, name='login'),
    path('single-blog/', Single_Blog, name='single_blog'),
]


