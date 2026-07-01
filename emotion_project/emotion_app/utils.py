"""
Utility functions for the emotion recognition application
"""

import os
import time
from datetime import datetime
from django.conf import settings
import cv2
import numpy as np


def save_uploaded_image(uploaded_file, user_id):
    """
    Save uploaded image to media directory
    
    Args:
        uploaded_file: Uploaded file object
        user_id: User ID for folder organization
        
    Returns:
        Path to saved image
    """
    # Create user-specific directory
    user_dir = os.path.join(settings.MEDIA_ROOT, 'uploads', str(user_id))
    os.makedirs(user_dir, exist_ok=True)
    
    # Generate unique filename
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f"{timestamp}_{uploaded_file.name}"
    filepath = os.path.join(user_dir, filename)
    
    # Save the file
    with open(filepath, 'wb+') as destination:
        for chunk in uploaded_file.chunks():
            destination.write(chunk)
    
    return filepath


def save_result_image(image_array, user_id, timestamp):
    """
    Save result image with detections drawn
    
    Args:
        image_array: Image as numpy array
        user_id: User ID
        timestamp: Timestamp string
        
    Returns:
        Path to saved image
    """
    user_dir = os.path.join(settings.MEDIA_ROOT, 'uploads', str(user_id))
    os.makedirs(user_dir, exist_ok=True)
    
    filename = f"result_{timestamp}.jpg"
    filepath = os.path.join(user_dir, filename)
    
    cv2.imwrite(filepath, image_array)
    
    return filepath


def get_media_url(filepath):
    """
    Convert absolute file path to media URL
    
    Args:
        filepath: Absolute file path
        
    Returns:
        Media URL
    """
    media_root = settings.MEDIA_ROOT
    if filepath.startswith(media_root):
        relative_path = filepath[len(media_root):].lstrip('/\\')
        return os.path.join(settings.MEDIA_URL, relative_path.replace('\\', '/'))
    return None


def format_processing_time(seconds):
    """
    Format processing time for display
    
    Args:
        seconds: Processing time in seconds
        
    Returns:
        Formatted string
    """
    if seconds < 1:
        return f"{seconds * 1000:.2f} ms"
    else:
        return f"{seconds:.2f} seconds"


def validate_image_file(file):
    """
    Validate uploaded image file
    
    Args:
        file: Uploaded file object
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    # Check file extension
    valid_extensions = ['.jpg', '.jpeg', '.png']
    file_ext = os.path.splitext(file.name)[1].lower()
    
    if file_ext not in valid_extensions:
        return False, "Only JPG, JPEG, and PNG files are allowed"
    
    # Check file size (5MB limit)
    if file.size > 5 * 1024 * 1024:
        return False, "File size should not exceed 5MB"
    
    return True, None


def get_emotion_statistics(user):
    """
    Get emotion detection statistics for a user
    
    Args:
        user: User object
        
    Returns:
        Dictionary with statistics
    """
    from emotion_app.models import EmotionDetection
    
    detections = EmotionDetection.objects.filter(user=user)
    
    total_detections = detections.count()
    
    if total_detections == 0:
        return {
            'total': 0,
            'by_emotion': {},
            'avg_confidence': 0,
            'avg_processing_time': 0
        }
    
    # Count by emotion
    emotion_counts = {}
    for detection in detections:
        emotion = detection.emotion
        emotion_counts[emotion] = emotion_counts.get(emotion, 0) + 1
    
    # Calculate averages
    avg_confidence = detections.aggregate(
        avg_confidence=models.Avg('confidence')
    )['avg_confidence']
    
    avg_processing_time = detections.aggregate(
        avg_processing_time=models.Avg('processing_time')
    )['avg_processing_time']
    
    return {
        'total': total_detections,
        'by_emotion': emotion_counts,
        'avg_confidence': avg_confidence if avg_confidence else 0,
        'avg_processing_time': avg_processing_time if avg_processing_time else 0
    }


def cleanup_old_images(days=30):
    """
    Delete images older than specified days
    
    Args:
        days: Number of days to keep images
    """
    from emotion_app.models import EmotionDetection
    from django.utils import timezone
    import datetime
    
    cutoff_date = timezone.now() - datetime.timedelta(days=days)
    
    old_detections = EmotionDetection.objects.filter(timestamp__lt=cutoff_date)
    
    for detection in old_detections:
        if detection.image:
            if os.path.exists(detection.image.path):
                os.remove(detection.image.path)
        detection.delete()
    
    return old_detections.count()


def get_recent_detections(user, limit=10):
    """
    Get recent emotion detections for a user
    
    Args:
        user: User object
        limit: Maximum number of detections to return
        
    Returns:
        QuerySet of recent detections
    """
    from emotion_app.models import EmotionDetection
    
    return EmotionDetection.objects.filter(user=user).order_by('-timestamp')[:limit]


def create_chart_data(user):
    """
    Create data for emotion distribution chart
    
    Args:
        user: User object
        
    Returns:
        Dictionary with chart data
    """
    from emotion_app.models import EmotionDetection
    
    detections = EmotionDetection.objects.filter(user=user)
    
    emotions = ['happy', 'sad', 'angry', 'fear', 'surprise', 'neutral', 'disgust']
    counts = {emotion: 0 for emotion in emotions}
    
    for detection in detections:
        if detection.emotion in counts:
            counts[detection.emotion] += 1
    
    return {
        'labels': emotions,
        'data': [counts[emotion] for emotion in emotions]
    }
