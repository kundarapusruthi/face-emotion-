from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class EmotionDetection(models.Model):
    """Model to store emotion detection history"""
    
    EMOTION_CHOICES = [
        ('happy', 'Happy'),
        ('sad', 'Sad'),
        ('angry', 'Angry'),
        ('fear', 'Fear'),
        ('surprise', 'Surprise'),
        ('neutral', 'Neutral'),
        ('disgust', 'Disgust'),
    ]
    
    DETECTION_TYPE_CHOICES = [
        ('image', 'Image Upload'),
        ('webcam', 'Webcam Real-Time'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='emotion_detections')
    emotion = models.CharField(max_length=20, choices=EMOTION_CHOICES)
    confidence = models.FloatField(help_text="Confidence percentage")
    detection_type = models.CharField(max_length=20, choices=DETECTION_TYPE_CHOICES, default='image')
    image = models.ImageField(upload_to='uploads/', null=True, blank=True)
    processing_time = models.FloatField(help_text="Processing time in seconds")
    timestamp = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-timestamp']
        verbose_name = 'Emotion Detection'
        verbose_name_plural = 'Emotion Detections'
    
    def __str__(self):
        return f"{self.user.username} - {self.emotion} ({self.confidence:.2f}%)"
    
    @property
    def formatted_timestamp(self):
        return self.timestamp.strftime('%Y-%m-%d %H:%M:%S')


class UserProfile(models.Model):
    """Extended user profile"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    phone = models.CharField(max_length=15, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'User Profile'
        verbose_name_plural = 'User Profiles'
    
    def __str__(self):
        return f"{self.user.username}'s Profile"
