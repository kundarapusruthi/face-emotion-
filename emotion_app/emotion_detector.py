import cv2
import numpy as np
from PIL import Image
import os


class EmotionDetector:
    """Face detection and emotion prediction using OpenCV Haar Cascade"""
    
    def __init__(self):
        self.face_cascade = None
        self.load_haar_cascade()
    
    def load_haar_cascade(self):
        """Load Haar Cascade classifier for face detection"""
        try:
            # Try to load from OpenCV's built-in data
            self.face_cascade = cv2.CascadeClassifier(
                cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
            )
            
            # Verify it loaded correctly
            if self.face_cascade.empty():
                raise Exception("Haar Cascade classifier failed to load")
                
        except Exception as e:
            print(f"Error loading Haar Cascade: {e}")
            # Try alternative path
            try:
                self.face_cascade = cv2.CascadeClassifier(
                    'haarcascade_frontalface_default.xml'
                )
                if self.face_cascade.empty():
                    raise Exception("Haar Cascade classifier failed to load from alternative path")
            except:
                raise Exception("Could not load Haar Cascade classifier from any location")
    
    def detect_faces(self, image_path=None, image_array=None):
        """
        Detect faces in an image
        
        Args:
            image_path: Path to image file
            image_array: numpy array of image
            
        Returns:
            List of face coordinates [(x, y, w, h), ...]
        """
        if image_path:
            image = cv2.imread(image_path)
            if image is None:
                raise Exception(f"Could not read image from {image_path}")
        elif image_array is not None:
            image = image_array
        else:
            raise Exception("Either image_path or image_array must be provided")
        
        # Convert to grayscale for face detection
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        
        # Detect faces
        faces = self.face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(30, 30)
        )
        
        return faces, gray
    
    def preprocess_face(self, face_region, target_size=(48, 48)):
        """
        Preprocess face region for emotion prediction
        
        Args:
            face_region: Face region from image
            target_size: Target size for resizing
            
        Returns:
            Preprocessed face array
        """
        # Resize to target size
        face_resized = cv2.resize(face_region, target_size)
        
        # Normalize pixel values to [0, 1]
        face_normalized = face_resized / 255.0
        
        # Reshape for model input (1, 48, 48, 1)
        face_reshaped = face_normalized.reshape(1, target_size[0], target_size[1], 1)
        
        return face_reshaped
    
    def draw_face_rectangle(self, image, faces, emotions=None, confidences=None):
        """
        Draw rectangles around detected faces with emotion labels
        
        Args:
            image: Original image
            faces: List of face coordinates
            emotions: List of emotion labels (optional)
            confidences: List of confidence scores (optional)
            
        Returns:
            Image with rectangles and labels drawn
        """
        image_copy = image.copy()
        
        for i, (x, y, w, h) in enumerate(faces):
            # Draw rectangle around face
            cv2.rectangle(image_copy, (x, y), (x + w, y + h), (0, 255, 0), 2)
            
            # Add emotion label if provided
            if emotions and i < len(emotions):
                emotion = emotions[i]
                confidence = confidences[i] if confidences and i < len(confidences) else 0
                
                label = f"{emotion}: {confidence:.1f}%"
                
                # Draw label background
                label_size, _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.7, 2)
                cv2.rectangle(
                    image_copy,
                    (x, y - label_size[1] - 10),
                    (x + label_size[0], y),
                    (0, 255, 0),
                    -1
                )
                
                # Draw label text
                cv2.putText(
                    image_copy,
                    label,
                    (x, y - 5),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (0, 0, 0),
                    2
                )
        
        return image_copy
    
    def extract_face_region(self, gray_image, face_coords):
        """
        Extract face region from grayscale image
        
        Args:
            gray_image: Grayscale image
            face_coords: Face coordinates (x, y, w, h)
            
        Returns:
            Face region
        """
        x, y, w, h = face_coords
        face_region = gray_image[y:y + h, x:x + w]
        return face_region
    
    def process_image_for_prediction(self, image_path):
        """
        Complete pipeline: detect faces and preprocess for prediction
        
        Args:
            image_path: Path to image file
            
        Returns:
            Tuple of (preprocessed_faces, faces_coords, original_image)
        """
        # Read image
        image = cv2.imread(image_path)
        if image is None:
            raise Exception(f"Could not read image from {image_path}")
        
        # Detect faces
        faces, gray = self.detect_faces(image_array=image)
        
        if len(faces) == 0:
            return [], faces, image
        
        # Preprocess each face
        preprocessed_faces = []
        for face_coords in faces:
            face_region = self.extract_face_region(gray, face_coords)
            preprocessed = self.preprocess_face(face_region)
            preprocessed_faces.append(preprocessed)
        
        return preprocessed_faces, faces, image
