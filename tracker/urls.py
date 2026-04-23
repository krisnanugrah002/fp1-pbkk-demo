from django.urls import path
from django.contrib.auth import views as auth_views
from django.views.generic import RedirectView  # <--- 1. Tambahkan import ini
from . import views

urlpatterns = [
    path('', RedirectView.as_view(pattern_name='dashboard'), name='home'),
    
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('history/', views.history, name='history'),
    path('delete/<int:pk>/', views.delete_log, name='delete_log'),
]