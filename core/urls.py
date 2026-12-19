
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('skill-analysis/', views.skill_analysis, name='skill_analysis'),
    path('skill-management/', views.skill_management, name='skill_management'),
    path('profile/', views.profile_management, name='profile_management'),
    path('job-roles/', views.job_roles, name='job_roles'),
    path('career-recommendations/', views.career_recommendations, name='career_recommendations'),
    path('learning-roadmap/', views.learning_roadmap, name='learning_roadmap'),
    path('register/', views.register, name='register'),
]
