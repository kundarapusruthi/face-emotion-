// Main JavaScript file for Face Emotion Recognition

document.addEventListener('DOMContentLoaded', function() {
    // Initialize tooltips
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    var tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });

    // Initialize popovers
    var popoverTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="popover"]'));
    var popoverList = popoverTriggerList.map(function (popoverTriggerEl) {
        return new bootstrap.Popover(popoverTriggerEl);
    });

    // Auto-hide alerts after 5 seconds
    setTimeout(function() {
        var alerts = document.querySelectorAll('.alert');
        alerts.forEach(function(alert) {
            var bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        });
    }, 5000);

    // Smooth scroll for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            var target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth'
                });
            }
        });
    });

    // Add fade-in animation to cards
    var cards = document.querySelectorAll('.card');
    cards.forEach(function(card, index) {
        card.style.animationDelay = (index * 0.1) + 's';
        card.classList.add('fade-in');
    });

    // Form validation feedback
    var forms = document.querySelectorAll('.needs-validation');
    forms.forEach(function(form) {
        form.addEventListener('submit', function(event) {
            if (!form.checkValidity()) {
                event.preventDefault();
                event.stopPropagation();
            }
            form.classList.add('was-validated');
        });
    });

    // Image preview on upload
    var imageInput = document.querySelector('input[type="file"][accept*="image"]');
    if (imageInput) {
        imageInput.addEventListener('change', function(e) {
            var file = e.target.files[0];
            if (file) {
                var reader = new FileReader();
                reader.onload = function(e) {
                    var preview = document.getElementById('imagePreview');
                    if (preview) {
                        preview.src = e.target.result;
                        preview.style.display = 'block';
                    }
                };
                reader.readAsDataURL(file);
            }
        });
    }

    // Confirm before delete
    var deleteButtons = document.querySelectorAll('.btn-danger');
    deleteButtons.forEach(function(button) {
        if (button.type === 'submit') {
            button.addEventListener('click', function(e) {
                if (!confirm('Are you sure you want to delete this item?')) {
                    e.preventDefault();
                }
            });
        }
    });

    // Loading state for buttons
    var submitButtons = document.querySelectorAll('button[type="submit"]');
    submitButtons.forEach(function(button) {
        button.addEventListener('click', function() {
            if (!button.classList.contains('btn-danger')) {
                var originalText = button.innerHTML;
                button.innerHTML = '<span class="spinner-border spinner-border-sm" role="status" aria-hidden="true"></span> Loading...';
                button.disabled = true;
                
                setTimeout(function() {
                    button.innerHTML = originalText;
                    button.disabled = false;
                }, 2000);
            }
        });
    });

    // Navbar active state
    var currentPath = window.location.pathname;
    var navLinks = document.querySelectorAll('.nav-link');
    navLinks.forEach(function(link) {
        if (link.getAttribute('href') === currentPath) {
            link.classList.add('active');
        }
    });

    // Keyboard shortcuts
    document.addEventListener('keydown', function(e) {
        // Press 'H' to go to history
        if (e.key === 'h' || e.key === 'H') {
            if (window.location.pathname !== '/history/') {
                window.location.href = '/history/';
            }
        }
        
        // Press 'D' to go to dashboard
        if (e.key === 'd' || e.key === 'D') {
            if (window.location.pathname !== '/dashboard/') {
                window.location.href = '/dashboard/';
            }
        }
        
        // Press 'U' to go to upload
        if (e.key === 'u' || e.key === 'U') {
            if (window.location.pathname !== '/upload-image/') {
                window.location.href = '/upload-image/';
            }
        }
    });

    // Console welcome message
    console.log('%c Face Emotion Recognition ', 'background: #0d6efd; color: white; font-size: 20px; padding: 10px; border-radius: 5px;');
    console.log('%c Built with Django, TensorFlow, and OpenCV ', 'color: #0d6efd; font-size: 14px;');
});

// Utility function to format date
function formatDate(dateString) {
    var date = new Date(dateString);
    return date.toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'long',
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
    });
}

// Utility function to format confidence
function formatConfidence(confidence) {
    return confidence.toFixed(2) + '%';
}

// Utility function to get emotion emoji
function getEmotionEmoji(emotion) {
    var emojis = {
        'happy': '😊',
        'sad': '😢',
        'angry': '😠',
        'fear': '😨',
        'surprise': '😲',
        'neutral': '😐',
        'disgust': '🤢'
    };
    return emojis[emotion] || '❓';
}

// Utility function to get emotion color
function getEmotionColor(emotion) {
    var colors = {
        'happy': '#FFD700',
        'sad': '#4169E1',
        'angry': '#FF4500',
        'fear': '#800080',
        'surprise': '#FF69B4',
        'neutral': '#808080',
        'disgust': '#228B22'
    };
    return colors[emotion] || '#000000';
}
