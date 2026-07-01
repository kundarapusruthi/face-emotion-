"""
Training script for Emotion Recognition CNN Model
Uses FER2013 dataset for training
"""

import numpy as np
import pandas as pd
import tensorflow as tf
from tensorflow import keras
from sklearn.model_selection import train_test_split
from .cnn_model import CNNModel
import os


class FER2013DataLoader:
    """Loader for FER2013 dataset"""
    
    EMOTIONS = ['angry', 'disgust', 'fear', 'happy', 'sad', 'surprise', 'neutral']
    
    def __init__(self, data_path=None):
        self.data_path = data_path
        self.data = None
        self.labels = None
    
    def load_from_csv(self, csv_path):
        """
        Load FER2013 dataset from CSV file
        
        Args:
            csv_path: Path to fer2013.csv file
            
        Returns:
            Tuple of (images, labels)
        """
        if not os.path.exists(csv_path):
            raise Exception(f"CSV file not found at {csv_path}")
        
        # Read CSV
        df = pd.read_csv(csv_path)
        
        # Parse pixels
        pixels = df['pixels'].tolist()
        
        # Convert to numpy array
        images = []
        for pixel_sequence in pixels:
            face = [int(pixel) for pixel in pixel_sequence.split(' ')]
            face = np.asarray(face).reshape(48, 48)
            images.append(face)
        
        images = np.asarray(images)
        images = np.expand_dims(images, -1)  # Add channel dimension
        
        # Get labels
        labels = df['emotion'].values
        
        # Convert to one-hot encoding
        labels = keras.utils.to_categorical(labels, num_classes=7)
        
        return images, labels
    
    def load_training_data(self, csv_path='fer2013.csv'):
        """
        Load and split training data
        
        Args:
            csv_path: Path to fer2013.csv file
            
        Returns:
            Tuple of (X_train, y_train, X_val, y_val, X_test, y_test)
        """
        images, labels = self.load_from_csv(csv_path)
        
        # Normalize pixel values
        images = images / 255.0
        
        # Split data
        X_train, X_temp, y_train, y_temp = train_test_split(
            images, labels, test_size=0.3, random_state=42, stratify=labels
        )
        X_val, X_test, y_val, y_test = train_test_split(
            X_temp, y_temp, test_size=0.5, random_state=42, stratify=y_temp
        )
        
        return X_train, y_train, X_val, y_val, X_test, y_test


def train_emotion_model(csv_path='fer2013.csv', model_save_path='emotion_model.keras'):
    """
    Train emotion recognition model
    
    Args:
        csv_path: Path to FER2013 dataset CSV
        model_save_path: Path to save trained model
    """
    print("Loading FER2013 dataset...")
    
    # Load data
    loader = FER2013DataLoader()
    try:
        X_train, y_train, X_val, y_val, X_test, y_test = loader.load_training_data(csv_path)
        print(f"Training samples: {len(X_train)}")
        print(f"Validation samples: {len(X_val)}")
        print(f"Test samples: {len(X_test)}")
    except Exception as e:
        print(f"Error loading dataset: {e}")
        print("Please download FER2013 dataset from Kaggle and place fer2013.csv in the dataset folder")
        return None
    
    # Build model
    print("\nBuilding CNN model...")
    cnn = CNNModel(input_shape=(48, 48, 1), num_classes=7)
    model = cnn.build_model()
    cnn.get_model_summary()
    
    # Train model
    print("\nTraining model...")
    history = cnn.train(
        X_train, y_train,
        X_val, y_val,
        epochs=50,
        batch_size=64
    )
    
    # Evaluate on test set
    print("\nEvaluating on test set...")
    test_loss, test_accuracy = cnn.model.evaluate(X_test, y_test, verbose=0)
    print(f"Test Accuracy: {test_accuracy * 100:.2f}%")
    
    # Save model
    print(f"\nSaving model to {model_save_path}...")
    cnn.save_model(model_save_path)
    
    return cnn, history


def create_dummy_model(model_save_path='emotion_model.keras'):
    """
    Create a simple dummy model for demonstration when dataset is not available
    This model will have random weights but correct architecture
    """
    print("Creating dummy model for demonstration...")
    
    # Create model
    cnn = CNNModel(input_shape=(48, 48, 1), num_classes=7)
    model = cnn.build_model()
    
    # Save model
    cnn.save_model(model_save_path)
    print(f"Dummy model saved to {model_save_path}")
    print("Note: This model has random weights and will not provide accurate predictions")
    print("For accurate predictions, train with FER2013 dataset")
    
    return cnn


if __name__ == "__main__":
    import sys
    
    # Check if dataset exists
    dataset_path = 'emotion_project/dataset/fer2013.csv'
    model_save_path = 'emotion_project/trained_model/emotion_model.keras'
    
    # Create directories if they don't exist
    os.makedirs('emotion_project/dataset', exist_ok=True)
    os.makedirs('emotion_project/trained_model', exist_ok=True)
    
    if os.path.exists(dataset_path):
        print("Training with FER2013 dataset...")
        train_emotion_model(dataset_path, model_save_path)
    else:
        print("FER2013 dataset not found.")
        print("Creating dummy model for demonstration...")
        print("To train with real data:")
        print("1. Download FER2013 dataset from: https://www.kaggle.com/datasets/msambare/fer2013")
        print("2. Extract and place fer2013.csv in emotion_project/dataset/")
        print("3. Run this script again")
        create_dummy_model(model_save_path)
