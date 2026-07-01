from django.urls import path
from . import views

urlpatterns = [
    # Home
    path('', views.home, name='home'),
    
    # Authentication
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    
    # Dashboard
    path('dashboard/', views.dashboard, name='dashboard'),
    
    # Features
    path('upload-image/', views.upload_image, name='upload_image'),
    path('webcam/', views.webcam_detection, name='webcam'),
    path('history/', views.history, name='history'),
    
    # History management
    path('delete/<int:detection_id>/', views.delete_detection, name='delete_detection'),
    path('clear-history/', views.clear_history, name='clear_history'),
    
    # About
    path('about/', views.about, name='about'),
]
