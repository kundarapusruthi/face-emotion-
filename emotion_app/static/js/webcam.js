// Webcam JavaScript for Face Emotion Detection

document.addEventListener('DOMContentLoaded', function() {
    const video = document.getElementById('webcam');
    const startBtn = document.getElementById('startBtn');
    const stopBtn = document.getElementById('stopBtn');
    const emotionDisplay = document.getElementById('emotionDisplay');
    const outputCanvas = document.getElementById('output');
    
    let stream = null;
    let isDetecting = false;
    let detectionInterval = null;
    
    // Emotion labels and colors
    const emotions = ['angry', 'disgust', 'fear', 'happy', 'sad', 'surprise', 'neutral'];
    const emotionEmojis = {
        'angry': '😠',
        'disgust': '🤢',
        'fear': '😨',
        'happy': '😊',
        'sad': '😢',
        'surprise': '😲',
        'neutral': '😐'
    };
    const emotionColors = {
        'angry': '#FF4500',
        'disgust': '#228B22',
        'fear': '#800080',
        'happy': '#FFD700',
        'sad': '#4169E1',
        'surprise': '#FF69B4',
        'neutral': '#808080'
    };
    
    // Start webcam
    startBtn.addEventListener('click', async function() {
        try {
            stream = await navigator.mediaDevices.getUserMedia({ 
                video: { 
                    width: { ideal: 640 },
                    height: { ideal: 480 },
                    facingMode: 'user'
                } 
            });
            
            video.srcObject = stream;
            isDetecting = true;
            
            startBtn.disabled = true;
            stopBtn.disabled = false;
            
            emotionDisplay.innerHTML = '<p class="text-info"><i class="bi bi-camera"></i> Camera active - detecting emotions...</p>';
            
            // Start detection simulation
            startDetection();
            
        } catch (error) {
            console.error('Error accessing webcam:', error);
            emotionDisplay.innerHTML = '<p class="text-danger"><i class="bi bi-exclamation-triangle"></i> Error: Could not access webcam. Please ensure camera permissions are granted.</p>';
        }
    });
    
    // Stop webcam
    stopBtn.addEventListener('click', function() {
        stopWebcam();
    });
    
    // Stop webcam on page unload
    window.addEventListener('beforeunload', function() {
        stopWebcam();
    });
    
    // Keyboard shortcut to quit
    document.addEventListener('keydown', function(e) {
        if (e.key === 'q' || e.key === 'Q') {
            if (isDetecting) {
                stopWebcam();
            }
        }
    });
    
    function stopWebcam() {
        if (stream) {
            stream.getTracks().forEach(track => track.stop());
            stream = null;
        }
        
        if (detectionInterval) {
            clearInterval(detectionInterval);
            detectionInterval = null;
        }
        
        isDetecting = false;
        video.srcObject = null;
        
        startBtn.disabled = false;
        stopBtn.disabled = true;
        
        emotionDisplay.innerHTML = '<p class="text-muted">Detection stopped</p>';
    }
    
    function startDetection() {
        // Simulate emotion detection (in a real implementation, this would use the actual model)
        detectionInterval = setInterval(function() {
            if (!isDetecting) return;
            
            // Simulate random emotion detection for demonstration
            const randomEmotion = emotions[Math.floor(Math.random() * emotions.length)];
            const confidence = (Math.random() * 30 + 70).toFixed(2); // 70-100% confidence
            
            updateEmotionDisplay(randomEmotion, confidence);
            
        }, 2000); // Update every 2 seconds
    }
    
    function updateEmotionDisplay(emotion, confidence) {
        const emoji = emotionEmojis[emotion];
        const color = emotionColors[emotion];
        
        emotionDisplay.innerHTML = `
            <div class="emotion-display" style="background-color: ${color}; color: white;">
                <h3>${emoji} ${emotion.charAt(0).toUpperCase() + emotion.slice(1)}</h3>
                <p class="mb-0">Confidence: ${confidence}%</p>
            </div>
        `;
    }
    
    // Draw face detection boxes on canvas (placeholder for actual implementation)
    function drawFaceDetections(faces) {
        if (!outputCanvas) return;
        
        const ctx = outputCanvas.getContext('2d');
        ctx.clearRect(0, 0, outputCanvas.width, outputCanvas.height);
        
        faces.forEach(face => {
            ctx.strokeStyle = '#00ff00';
            ctx.lineWidth = 3;
            ctx.strokeRect(face.x, face.y, face.width, face.height);
        });
    }
    
    // Note: In a production environment, you would integrate with the actual TensorFlow.js model
    // or use a backend API to perform real emotion detection. This is a demonstration of the UI.
    
    console.log('Webcam detection initialized');
    console.log('Note: This is a UI demonstration. For actual emotion detection, integrate with TensorFlow.js or backend API.');
});
