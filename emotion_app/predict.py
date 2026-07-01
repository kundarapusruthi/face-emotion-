"""
Prediction utilities for emotion recognition
"""

import numpy as np
from .cnn_model import CNNModel
from .emotion_detector import EmotionDetector
import os


class EmotionPredictor:
    """Main predictor class combining detection and prediction"""
    
    def __init__(self, model_path='emotion_project/trained_model/emotion_model.keras'):
        self.detector = EmotionDetector()
        self.model = CNNModel()
        self.model_path = model_path
        self.load_model()
    
    def load_model(self):
        """Load trained model"""
        try:
            if os.path.exists(self.model_path):
                self.model.load_model(self.model_path)
            else:
                # Try to train a dummy model if not exists
                print("Model not found. Creating dummy model...")
                from .train_model import create_dummy_model
                os.makedirs(os.path.dirname(self.model_path), exist_ok=True)
                create_dummy_model(self.model_path)
                self.model.load_model(self.model_path)
        except Exception as e:
            print(f"Error loading model: {e}")
            raise
    
    def predict_image(self, image_path):
        """
        Predict emotion from image file
        
        Args:
            image_path: Path to image file
            
        Returns:
            Dictionary with prediction results
        """
        import time
        start_time = time.time()
        
        # Process image
        preprocessed_faces, faces, original_image = self.detector.process_image_for_prediction(image_path)
        
        if len(preprocessed_faces) == 0:
            return {
                'success': False,
                'message': 'No face detected in the image',
                'emotion': None,
                'confidence': 0,
                'processing_time': time.time() - start_time
            }
        
        # Predict emotion for each face
        emotions = []
        confidences = []
        
        for face in preprocessed_faces:
            emotion, confidence = self.model.predict(face)
            emotions.append(emotion)
            confidences.append(confidence)
        
        # Draw rectangles on image
        result_image = self.detector.draw_face_rectangle(original_image, faces, emotions, confidences)
        
        processing_time = time.time() - start_time
        
        return {
            'success': True,
            'emotions': emotions,
            'confidences': confidences,
            'faces': faces,
            'result_image': result_image,
            'processing_time': processing_time,
            'num_faces': len(faces)
        }
    
    def predict_face_array(self, face_array):
        """
        Predict emotion from preprocessed face array
        
        Args:
            face_array: Preprocessed face array (1, 48, 48, 1)
            
        Returns:
            Tuple of (emotion, confidence)
        """
        return self.model.predict(face_array)
    
    def predict_webcam_frame(self, frame):
        """
        Predict emotion from webcam frame
        
        Args:
            frame: Webcam frame (numpy array)
            
        Returns:
            Tuple of (frame_with_detections, emotions, confidences, faces)
        """
        # Detect faces
        faces, gray = self.detector.detect_faces(image_array=frame)
        
        if len(faces) == 0:
            return frame, [], [], faces
        
        # Preprocess faces
        preprocessed_faces = []
        for face_coords in faces:
            face_region = self.detector.extract_face_region(gray, face_coords)
            preprocessed = self.detector.preprocess_face(face_region)
            preprocessed_faces.append(preprocessed)
        
        # Predict emotions
        emotions = []
        confidences = []
        
        for face in preprocessed_faces:
            emotion, confidence = self.model.predict(face)
            emotions.append(emotion)
            confidences.append(confidence)
        
        # Draw on frame
        frame_with_detections = self.detector.draw_face_rectangle(frame, faces, emotions, confidences)
        
        return frame_with_detections, emotions, confidences, faces


def get_emotion_emoji(emotion):
    """Get emoji for emotion"""
    emotion_emojis = {
        'happy': '😊',
        'sad': '😢',
        'angry': '😠',
        'fear': '😨',
        'surprise': '😲',
        'neutral': '😐',
        'disgust': '🤢'
    }
    return emotion_emojis.get(emotion, '❓')


def get_emotion_color(emotion):
    """Get color for emotion"""
    emotion_colors = {
        'happy': '#FFD700',
        'sad': '#4169E1',
        'angry': '#FF4500',
        'fear': '#800080',
        'surprise': '#FF69B4',
        'neutral': '#808080',
        'disgust': '#228B22'
    }
    return emotion_colors.get(emotion, '#000000')
