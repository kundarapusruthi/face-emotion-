from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.conf import settings
import os
import time
import cv2
import numpy as np
from datetime import datetime
from .forms import RegistrationForm, LoginForm, ImageUploadForm
from .models import EmotionDetection, UserProfile
from .predict import EmotionPredictor, get_emotion_emoji, get_emotion_color
from .utils import save_uploaded_image, save_result_image, get_media_url, format_processing_time


def home(request):
    """Home page - redirect to login if not authenticated"""
    if request.user.is_authenticated:
        return redirect('dashboard')
    return redirect('login')


def register(request):
    """User registration view"""
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, 'Registration successful! Please login.')
            return redirect('login')
        else:
            messages.error(request, 'Registration failed. Please correct the errors.')
    else:
        form = RegistrationForm()
    
    return render(request, 'emotion_app/register.html', {'form': form})


def user_login(request):
    """User login view"""
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = LoginForm(request.POST)
        username = form.cleaned_data.get('username')
        password = form.cleaned_data.get('password')
        
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {username}!')
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    else:
        form = LoginForm()
    
    return render(request, 'emotion_app/login.html', {'form': form})


@login_required
def dashboard(request):
    """Dashboard view"""
    user = request.user
    
    # Get recent detections
    recent_detections = EmotionDetection.objects.filter(user=user).order_by('-timestamp')[:5]
    
    # Get statistics
    total_detections = EmotionDetection.objects.filter(user=user).count()
    
    # Get emotion counts
    emotion_counts = {}
    for detection in EmotionDetection.objects.filter(user=user):
        emotion = detection.emotion
        emotion_counts[emotion] = emotion_counts.get(emotion, 0) + 1
    
    context = {
        'user': user,
        'recent_detections': recent_detections,
        'total_detections': total_detections,
        'emotion_counts': emotion_counts,
        'get_emotion_emoji': get_emotion_emoji,
        'get_emotion_color': get_emotion_color,
    }
    
    return render(request, 'emotion_app/dashboard.html', context)


@login_required
def upload_image(request):
    """Image upload view"""
    if request.method == 'POST':
        form = ImageUploadForm(request.POST, request.FILES)
        if form.is_valid():
            try:
                uploaded_file = request.FILES['image']
                
                # Save uploaded image
                image_path = save_uploaded_image(uploaded_file, request.user.id)
                
                # Predict emotion
                predictor = EmotionPredictor()
                result = predictor.predict_image(image_path)
                
                if not result['success']:
                    messages.error(request, result['message'])
                    return render(request, 'emotion_app/upload_image.html', {'form': form})
                
                # Save result image
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                result_image_path = save_result_image(result['result_image'], request.user.id, timestamp)
                
                # Get media URL
                original_image_url = get_media_url(image_path)
                result_image_url = get_media_url(result_image_path)
                
                # Save detection to database
                detection = EmotionDetection.objects.create(
                    user=request.user,
                    emotion=result['emotions'][0] if result['emotions'] else 'neutral',
                    confidence=result['confidences'][0] if result['confidences'] else 0,
                    detection_type='image',
                    image=uploaded_file,
                    processing_time=result['processing_time']
                )
                
                context = {
                    'original_image_url': original_image_url,
                    'result_image_url': result_image_url,
                    'emotion': result['emotions'][0] if result['emotions'] else 'neutral',
                    'confidence': result['confidences'][0] if result['confidences'] else 0,
                    'processing_time': format_processing_time(result['processing_time']),
                    'timestamp': detection.formatted_timestamp,
                    'num_faces': result['num_faces'],
                    'get_emotion_emoji': get_emotion_emoji,
                    'get_emotion_color': get_emotion_color,
                }
                
                return render(request, 'emotion_app/result.html', context)
                
            except Exception as e:
                messages.error(request, f'Error processing image: {str(e)}')
                return render(request, 'emotion_app/upload_image.html', {'form': form})
    else:
        form = ImageUploadForm()
    
    return render(request, 'emotion_app/upload_image.html', {'form': form})


@login_required
def webcam_detection(request):
    """Webcam detection view"""
    return render(request, 'emotion_app/webcam.html')


@login_required
def history(request):
    """Detection history view"""
    detections = EmotionDetection.objects.filter(user=request.user).order_by('-timestamp')
    
    context = {
        'detections': detections,
        'get_emotion_emoji': get_emotion_emoji,
        'get_emotion_color': get_emotion_color,
    }
    
    return render(request, 'emotion_app/history.html', context)


@login_required
def user_logout(request):
    """User logout view"""
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return render(request, 'emotion_app/logout.html')


@login_required
def delete_detection(request, detection_id):
    """Delete a detection record"""
    if request.method == 'POST':
        try:
            detection = EmotionDetection.objects.get(id=detection_id, user=request.user)
            if detection.image:
                if os.path.exists(detection.image.path):
                    os.remove(detection.image.path)
            detection.delete()
            messages.success(request, 'Detection record deleted successfully.')
        except EmotionDetection.DoesNotExist:
            messages.error(request, 'Detection record not found.')
    
    return redirect('history')


@login_required
def clear_history(request):
    """Clear all detection history for user"""
    if request.method == 'POST':
        try:
            detections = EmotionDetection.objects.filter(user=request.user)
            count = detections.count()
            
            for detection in detections:
                if detection.image:
                    if os.path.exists(detection.image.path):
                        os.remove(detection.image.path)
                detection.delete()
            
            messages.success(request, f'{count} detection records deleted successfully.')
        except Exception as e:
            messages.error(request, f'Error clearing history: {str(e)}')
    
    return redirect('history')


def about(request):
    """About page"""
    return render(request, 'emotion_app/about.html')


def handle_404(request, exception):
    """Custom 404 handler"""
    return render(request, 'emotion_app/404.html', status=404)


def handle_500(request):
    """Custom 500 handler"""
    return render(request, 'emotion_app/500.html', status=500)
