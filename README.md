# Face Emotion Recognition Using Machine Learning

A complete B.Tech mini project for real-time face emotion recognition using Django, TensorFlow, OpenCV, and Machine Learning.

## 📋 Project Overview

This project implements a web-based face emotion recognition system that can detect emotions from uploaded images or real-time webcam feeds. The system uses a Convolutional Neural Network (CNN) trained on the FER2013 dataset to classify emotions into seven categories: Happy, Sad, Angry, Fear, Surprise, Neutral, and Disgust.

## 🛠️ Technology Stack

- **Backend**: Django 5.0.7
- **Frontend**: HTML5, CSS3, Bootstrap 5, JavaScript
- **Database**: SQLite
- **Machine Learning**: TensorFlow 2.16.1, Keras 3.3.2
- **Computer Vision**: OpenCV 4.9.0.80
- **Image Processing**: Pillow 10.4.0
- **Data Processing**: NumPy 1.26.4, Pandas 2.2.2
- **Python Version**: 3.12

## ✨ Features

### 1. User Authentication
- User Registration with email validation
- Secure Login/Logout system
- Session management
- Password validation

### 2. Dashboard
- Welcome screen with user statistics
- Quick access to all features
- Recent detection history
- Emotion distribution overview

### 3. Image Upload Emotion Detection
- Upload JPG, JPEG, PNG images
- Automatic face detection using Haar Cascade
- Emotion prediction with confidence percentage
- Visual feedback with face rectangles
- Result analysis with processing time

### 4. Real-Time Webcam Detection
- Live webcam feed integration
- Real-time face detection
- Multiple face support
- Emotion labels with confidence scores
- Keyboard shortcut (Q) to exit

### 5. Detection History
- Complete history of all detections
- Image thumbnails
- Emotion and confidence display
- Delete individual records
- Clear all history option

### 6. CNN Model
- Custom CNN architecture for emotion recognition
- Trained on FER2013 dataset
- Seven emotion classes
- Automatic model loading
- Fallback to dummy model if not trained

## 📁 Project Structure

```
FaceEmotionRecognition/
├── manage.py                          # Django management script
├── requirements.txt                    # Python dependencies
├── install.sh                          # Installation script (Linux/Mac)
├── run.bat                             # Run script (Windows)
├── README.md                           # This file
├── .vscode/                            # VS Code configuration
│   ├── launch.json                     # Debug configurations
│   └── settings.json                   # Editor settings
├── emotion_project/                    # Django project
│   ├── __init__.py
│   ├── settings.py                     # Django settings
│   ├── urls.py                         # Project URLs
│   ├── wsgi.py                         # WSGI configuration
│   └── asgi.py                         # ASGI configuration
├── emotion_project/emotion_app/        # Django app
│   ├── __init__.py
│   ├── apps.py                         # App configuration
│   ├── models.py                       # Database models
│   ├── views.py                        # View functions
│   ├── urls.py                         # App URLs
│   ├── forms.py                        # Form classes
│   ├── admin.py                        # Admin configuration
│   ├── emotion_detector.py             # OpenCV face detection
│   ├── cnn_model.py                    # CNN model architecture
│   ├── train_model.py                  # Training script
│   ├── predict.py                      # Prediction utilities
│   ├── utils.py                        # Helper functions
│   ├── templates/emotion_app/          # HTML templates
│   │   ├── base.html                   # Base template
│   │   ├── register.html               # Registration page
│   │   ├── login.html                  # Login page
│   │   ├── dashboard.html              # Dashboard
│   │   ├── upload_image.html           # Image upload
│   │   ├── result.html                 # Result display
│   │   ├── webcam.html                 # Webcam detection
│   │   ├── history.html                # Detection history
│   │   └── logout.html                 # Logout page
│   ├── static/                         # Static files
│   │   ├── css/
│   │   │   └── style.css               # Custom styles
│   │   ├── js/
│   │   │   ├── main.js                 # Main JavaScript
│   │   │   └── webcam.js               # Webcam JavaScript
│   │   └── img/                        # Image assets
│   └── media/                          # Media files
│       └── uploads/                    # Uploaded images
├── emotion_project/models/             # Saved models directory
├── emotion_project/dataset/            # Dataset directory
└── emotion_project/trained_model/      # Trained models
```

## 🚀 Installation Guide

### Prerequisites

- Python 3.12 or higher
- pip (Python package manager)
- Virtual environment (recommended)

### Step 1: Clone or Download the Project

```bash
# Navigate to the project directory
cd "c:\Users\kunda\OneDrive\face emotin"
```

### Step 2: Create Virtual Environment

**Windows:**
```bash
python -m venv venv
```

**Linux/Mac:**
```bash
python3 -m venv venv
```

### Step 3: Activate Virtual Environment

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Run Database Migrations

```bash
python manage.py migrate
```

### Step 6: Create Superuser (Admin Account)

```bash
python manage.py createsuperuser
```

Follow the prompts to create an admin account.

### Step 7: Start the Development Server

```bash
python manage.py runserver
```

The application will be available at: `http://127.0.0.1:8000`

## 🎯 Quick Start (Windows)

For Windows users, simply run the `run.bat` file:

```bash
run.bat
```

This will automatically:
- Create virtual environment if not exists
- Install dependencies
- Run migrations
- Start the development server

## 🎯 Quick Start (Linux/Mac)

For Linux/Mac users, run the installation script:

```bash
chmod +x install.sh
./install.sh
```

Then activate the virtual environment and start the server:

```bash
source venv/bin/activate
python manage.py runserver
```

## 📊 Training the Model

### Option 1: With FER2013 Dataset

1. Download the FER2013 dataset from Kaggle:
   - URL: https://www.kaggle.com/datasets/msambare/fer2013
2. Extract and place `fer2013.csv` in `emotion_project/dataset/`
3. Run the training script:

```bash
python emotion_project/emotion_app/train_model.py
```

The trained model will be saved to `emotion_project/trained_model/emotion_model.keras`

### Option 2: Without Dataset (Demo Mode)

If you don't have the dataset, the system will automatically create a dummy model with the correct architecture. This model will have random weights and is for demonstration purposes only.

## 🌐 Usage

### 1. Register a New Account

- Navigate to `http://127.0.0.1:8000/register`
- Fill in username, email, password, and confirm password
- Click "Register"

### 2. Login

- Navigate to `http://127.0.0.1:8000/login`
- Enter your username and password
- Click "Login"

### 3. Upload Image for Emotion Detection

- Go to Dashboard
- Click "Upload Image"
- Select an image file (JPG, JPEG, PNG)
- Click "Detect Emotion"
- View the results with emotion, confidence, and processing time

### 4. Use Webcam for Real-Time Detection

- Go to Dashboard
- Click "Start Webcam"
- Allow camera access when prompted
- View real-time emotion detection
- Press 'Q' to stop detection

### 5. View Detection History

- Go to Dashboard
- Click "History"
- View all past detections
- Delete individual records or clear all history

## 🔧 Configuration

### Django Settings

Edit `emotion_project/settings.py` to configure:

- `SECRET_KEY`: Change for production
- `DEBUG`: Set to False for production
- `ALLOWED_HOSTS`: Add your domain for production
- `DATABASES`: Configure for PostgreSQL/MySQL if needed

### Model Configuration

Edit `emotion_project/emotion_app/cnn_model.py` to modify:

- CNN architecture
- Training parameters
- Learning rate
- Batch size

## 🐛 Troubleshooting

### Issue: ModuleNotFoundError

**Solution:** Ensure virtual environment is activated and dependencies are installed:

```bash
pip install -r requirements.txt
```

### Issue: Database Migration Error

**Solution:** Delete the database file and run migrations again:

```bash
rm db.sqlite3
python manage.py migrate
```

### Issue: Model Not Found

**Solution:** The system will automatically create a dummy model. For accurate predictions, train with FER2013 dataset.

### Issue: Webcam Not Working

**Solution:** Ensure camera permissions are granted in your browser. Check if another application is using the camera.

### Issue: Face Not Detected

**Solution:** Ensure the image has clear, well-lit faces. Front-facing faces work best.

## 📝 API Endpoints| Endpoint | Method | Description |
|---------|--------|-------------|
| `/` | GET | Home page (redirects to login/dashboard) |
| `/register/` | GET/POST | User registration |
| `/login/` | GET/POST | User login |
| `/logout/` | GET | User logout |
| `/dashboard/` | GET | User dashboard |
| `/upload-image/` | GET/POST | Upload image for emotion detection |
| `/webcam/` | GET | Webcam detection page |
| `/history/` | GET | Detection history |
| `/delete/<id>/` | POST | Delete detection record |
| `/clear-history/` | POST | Clear all history |
| `/admin/` | GET | Django admin panel |

## 🎨 UI Features

- **Responsive Design**: Works on desktop, tablet, and mobile
- **Modern UI**: Bootstrap 5 with custom styling
- **Animations**: Smooth transitions and hover effects
- **Color-coded Emotions**: Each emotion has a unique color
- **Emoji Support**: Visual emotion representation
- **Dark/Light Mode**: Professional color scheme

## 🔒 Security Features

- Password validation
- CSRF protection
- Session management
- Secure file upload validation
- SQL injection prevention (Django ORM)

## 📈 Performance

- Fast image processing with OpenCV
- Optimized CNN model
- Efficient database queries
- Caching support
- Lazy loading for images

## 🧪 Testing

Run Django tests:

```bash
python manage.py test
```

## 📦 Deployment

### For Production:

1. Set `DEBUG = False` in settings.py
2. Configure `ALLOWED_HOSTS`
3. Use PostgreSQL or MySQL instead of SQLite
4. Set up static files serving
5. Configure a production server (Gunicorn, uWSGI)
6. Set up a web server (Nginx, Apache)
7. Configure environment variables
8. Use a production WSGI server

### Environment Variables

Create a `.env` file:

```
SECRET_KEY=your-secret-key
DEBUG=False
ALLOWED_HOSTS=yourdomain.com
DATABASE_URL=postgresql://user:password@localhost/dbname
```

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## 📄 License

This project is created for educational purposes as a B.Tech mini project.

## 👥 Authors

- **Student Name** - Initial implementation

## 🙏 Acknowledgments

- FER2013 dataset providers
- Django documentation
- TensorFlow documentation
- OpenCV documentation
- Bootstrap documentation

## 📞 Support

For issues or questions, please contact:
- Email: your.email@example.com
- GitHub Issues: [Create an issue]

## 🔄 Version History

- **v1.0.0** - Initial release
  - User authentication
  - Image upload emotion detection
  - Webcam real-time detection
  - Detection history
  - CNN model integration

## 📚 References

- [Django Documentation](https://docs.djangoproject.com/)
- [TensorFlow Documentation](https://www.tensorflow.org/docs)
- [OpenCV Documentation](https://docs.opencv.org/)
- [FER2013 Dataset](https://www.kaggle.com/datasets/msambare/fer2013)
- [Bootstrap Documentation](https://getbootstrap.com/docs/)

## 🎯 Future Enhancements

- [ ] Add more emotion classes
- [ ] Improve model accuracy with transfer learning
- [ ] Add video emotion detection
- [ ] Implement emotion trend analysis
- [ ] Add multi-language support
- [ ] Create mobile app version
- [ ] Add API for third-party integration
- [ ] Implement real-time notifications
- [ ] Add emotion-based music recommendations
- [ ] Create emotion-based content filtering

---

**Note**: This project is for educational purposes. The emotion detection accuracy depends on the quality of training data and input images.
