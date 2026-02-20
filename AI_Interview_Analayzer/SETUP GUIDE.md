# AI Interview Analyzer - Setup Guide

## 🚀 Project Overview

The AI Interview Analyzer is a comprehensive system that uses advanced AI and machine learning to analyze interview performance. It provides real-time feedback on speaking pace, emotion detection, body language, pitch stability, eye contact, and more.

### ✨ Features

1. **AI-Powered Analysis**
   - Speech-to-Text transcription (OpenAI Whisper)
   - Emotion detection (DeepFace + CNN)
   - Body language analysis (MediaPipe Pose)
   - Eye contact tracking
   - Advanced voice analysis (pitch, tone, stability)
   - NLP sentiment analysis

2. **User Authentication**
   - OTP-based registration with email verification
   - Mobile number verification
   - Forgot password/username recovery
   - Profile management with picture upload
   - Password change functionality

3. **Domain-Based Interviews**
   - Software Developer interviews
   - HR/Behavioral interviews
   - MBA interviews
   - Sales interviews
   - Government job interviews
   - Each with customized scoring weights

4. **Comprehensive Reports**
   - Professional PDF reports with visualizations
   - Performance graphs and charts
   - AI-generated improvement suggestions
   - Domain-specific recommendations
   - Interview history and progress tracking

5. **Beautiful UI**
   - Modern gradient backgrounds
   - Glassmorphism effects
   - Smooth animations
   - Responsive design
   - Professional styling

---

## 📋 Prerequisites

- **Python 3.8+** (3.10+ recommended)
- **pip** (Python package manager)
- **Git**
- **Gmail account** (for OTP email sending)
- **4GB+ RAM** (for AI models)
- **Webcam** (for video recording)

---

## 🔧 Installation Steps

### Step 1: Clone or Download the Project

```bash
cd path/to/your/project
cd AI_Interview_Analyzer
```

### Step 2: Create Virtual Environment

```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# macOS/Linux
python3 -m venv .venv
source .venv/bin/activate
```

### Step 3: Upgrade pip

```bash
pip install --upgrade pip
```

### Step 4: Install Requirements

```bash
pip install -r requirements.txt
```

**Note:** This may take 5-10 minutes as it downloads large ML models (DeepFace, Whisper).

### Step 5: Setup Environment Variables

Create a `.env` file in the project root (copy from `.env.example`):

```bash
cp .env.example .env
```

Edit `.env` and configure:

```
# Email Configuration (Gmail)
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_app_specific_password
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587

# Secret Key (generate a random string)
SECRET_KEY=your-super-secret-key-change-this

# Other settings
DATABASE_URL=sqlite:///./interview_analyzer.db
```

#### How to Get Gmail App Password:

1. Go to [Google Account Security](https://myaccount.google.com/security)
2. Enable 2-Step Verification
3. Go to "App passwords"
4. Select "Mail" and "Windows Computer" (or your device)
5. Copy the generated 16-character password
6. Paste it as EMAIL_PASSWORD in `.env`

### Step 6: Initialize Database

```bash
python
>>> from backend.database import Base, engine
>>> from backend.models import User, Interview, OTP
>>> Base.metadata.create_all(bind=engine)
>>> exit()
```

### Step 7: Run the Application

```bash
cd path/to/AI_Interview_Analyzer
.venv\Scripts\activate  # Activate virtual environment

python -m uvicorn backend.main:app --reload --host 127.0.0.1 --port 8000
```

### Step 8: Access the Application

Open your browser and navigate to:

```
http://127.0.0.1:8000
```

- **Login**: http://127.0.0.1:8000/login
- **Register**: http://127.0.0.1:8000/register
- **API Docs**: http://127.0.0.1:8000/docs
- **ReDoc**: http://127.0.0.1:8000/redoc

---

## 📝 Usage Guide

### Registration Flow

1. Go to `/register`
2. Enter your email
3. Receive and verify OTP
4. Enter username, age, gender, password
5. Enter mobile number
6. Receive and verify mobile OTP
7. Account created! Ready to login

### Login Process

1. Go to `/login`
2. Enter username and password
3. Click "Login"
4. Access dashboard

### Forgot Features

- **Forgot Password**: Enter email → verify OTP → set new password
- **Forgot Username**: Enter email → verify OTP → receive credentials via email

### Video Analysis

1. Go to Dashboard
2. Click "Upload Interview"
3. Select interview type (Software Dev, HR, MBA, Sales, Government)
4. Upload video
5. Wait for analysis (2-5 minutes depending on video length)
6. View detailed report with:
   - Overall score (0-100)
   - Component scores
   - Recommendations
   - PDF report download

### Analysis Metrics

| Metric | What It Measures | Ideal Range |
|--------|------------------|-------------|
| **WPM** | Words per minute | 120-150 |
| **Fillers** | Um, uh, like count | < 5 |
| **Eye Contact** | % looking at camera | 70-80% |
| **Sentiment** | Positive/Negative tone | Positive |
| **Emotion** | Primary emotion detected | Happy/Neutral |
| **Pitch Stability** | Voice steadiness | 0.7-1.0 |
| **Voice Confidence** | Overall voice confidence | 0.7-1.0 |
| **Posture** | Sitting/standing upright | 0.8-1.0 |

---

## 📁 Project Structure

```
AI_Interview_Analyzer/
├── backend/
│   ├── main.py                      # FastAPI app initialization
│   ├── auth.py                      # JWT & password hashing
│   ├── database.py                  # SQLAlchemy setup
│   ├── models.py                    # Database models
│   ├── schemas.py                   # Pydantic schemas
│   ├── dependencies.py              # Dependency injection
│   ├── services/
│   │   ├── otp_service.py           # OTP generation & verification
│   │   └── email_service.py         # Email sending
│   ├── utils/
│   │   ├── video_processor.py       # Audio/frame extraction
│   │   ├── eye_contact.py           # Eye contact detection
│   │   ├── emotion_detection.py     # Emotion analysis
│   │   ├── body_language_detection.py  # Posture & movement
│   │   ├── advanced_voice_analysis.py  # Pitch & tone
│   │   ├── domain_scoring_engine.py    # Domain-specific scoring
│   │   ├── professional_report_generator.py  # PDF reports
│   │   ├── nlp_analysis.py          # Speech-to-text & sentiment
│   │   └── ai_feedback.py           # AI suggestions
│   └── routes/
│       ├── auth_routes_enhanced.py  # Authentication with OTP
│       ├── user_routes_enhanced.py  # Profile management
│       ├── video_routes_enhanced.py # Video analysis
│       └── frontend_routes.py       # HTML page serving
├── frontend/
│   ├── templates/
│   │   ├── login.html              # Login with forgot options
│   │   ├── register.html           # Registration with OTP
│   │   ├── dashboard.html          # Main dashboard
│   │   ├── profile.html            # User profile
│   │   └── interview.html          # Interview page (create if needed)
│   └── static/
│       ├── css/
│       │   └── auth.css            # Styling
│       ├── image/
│       │   ├── auth-bg-pattern.svg # Background pattern
│       │   └── interviews-bg.svg   # Interview icon
│       ├── uploads/              # Video uploads (created automatically)
│       └── profile_pictures/     # Profile photos (created automatically)
├── requirements.txt               # Python dependencies
├── .env.example                   # Environment template
├── README.md                      # Project documentation
└── interview_analyzer.db         # SQLite database (created after first run)
```

---

## 🛠 Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'deepface'"

**Solution:**
```bash
pip install deepface
pip install tensorflow
```

### Issue: "No module named 'youtube_dl'"

**Solution:** This is a deprecated dependency. Skip it or:
```bash
pip install yt-dlp
```

### Issue: "CORS error when uploading video"

**Solution:** The frontend should be on the same domain. If using separate servers, add CORS middleware:
```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### Issue: "Email not sending"

**Solution:** Check:
1. Gmail app-specific password in `.env`
2. 2-Step Verification is enabled
3. Less secure apps is allowed (or use app password)
4. Check internet connection

### Issue: "Port 8000 already in use"

**Solution:** Use a different port:
```bash
python -m uvicorn backend.main:app --reload --host 127.0.0.1 --port 8001
```

### Issue: "Video analysis takes too long"

**Solution:**
1. Reduce video resolution/length for testing
2. Use a more powerful machine with GPU
3. Enable GPU for TensorFlow (for emotion detection)

---

## 🚀 Deployment

### Using Gunicorn (Production)

```bash
pip install gunicorn
gunicorn -w 4 -k uvicorn.workers.UvicornWorker backend.main:app
```

### Using Docker

Create `Dockerfile`:
```dockerfile
FROM python:3.10
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "-m", "uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

Build and run:
```bash
docker build -t ai-interview-analyzer .
docker run -p 8000:8000 ai-interview-analyzer
```

### Environment Variables for Production

Update `.env` for production:
```
ENV=production
SECRET_KEY=your-production-secret-key
DATABASE_URL=mysql+pymysql://user:pass@prod-db:3306/interview
EMAIL_PASSWORD=your-gmail-app-password
```

---

## 📚 API Endpoints

### Authentication
- POST `/auth/register/request-otp` - Request registration OTP
- POST `/auth/register/verify-otp` - Verify email OTP
- POST `/auth/register/complete` - Complete registration
- POST `/auth/register/verify-mobile-otp` - Verify mobile OTP
- POST `/auth/login` - Login
- POST `/auth/forgot-password/request` - Request password reset
- POST `/auth/forgot-password/verify-otp` - Verify password reset OTP
- POST `/auth/forgot-password/reset` - Reset password
- POST `/auth/forgot-username/request` - Request username recovery
- POST `/auth/forgot-username/verify-otp` - Verify username recovery

### User Profile
- GET `/user/profile/{user_id}` - Get profile
- PUT `/user/profile/{user_id}/update` - Update profile
- POST `/user/profile/{user_id}/change-password` - Change password
- POST `/user/profile/{user_id}/upload-picture` - Upload profile picture
- GET `/user/interviews/{user_id}` - Get interview history
- GET `/user/interview/{interview_id}` - Get interview details
- GET `/user/stats/{user_id}` - Get statistics

### Video Analysis
- POST `/video/analyze` - Analyze interview video
- GET `/video/analyze/status/{interview_id}` - Check analysis status

### Frontend Pages
- GET `/` - Home (login page)
- GET `/login` - Login page
- GET `/register` - Registration page
- GET `/dashboard` - Dashboard (after login)
- GET `/profile` - Profile page

### API Documentation
- GET `/docs` - Swagger UI
- GET `/redoc` - ReDoc
- GET `/openapi.json` - OpenAPI Schema

---

## 🔐 Security Considerations

1. **Change SECRET_KEY** before production deployment
2. **Use environment variables** for sensitive data
3. **Enable HTTPS** in production
4. **Validate all user inputs** on backend
5. **Use strong passwords** for database/email
6. **Implement rate limiting** for API endpoints
7. **Setup firewall rules** for database access
8. **Regular backups** of interview data

---

## 📞 Support & Troubleshooting

For issues, check:
1. Console logs for error messages
2. `.env` file configuration
3. Database connection
4. Email service configuration
5. Required packages installation

---

## 📄 License

This project is provided as-is for educational and commercial use.

---

## 👨‍💻 Development Notes

- **AI Models**: DeepFace, OpenAI Whisper, MediaPipe (downloaded on first use)
- **Database**: SQLite (dev) or MySQL (production)
- **Frontend**: HTML, CSS, JavaScript (vanilla + jQuery optional)
- **Backend**: FastAPI, SQLAlchemy, Python 3.8+

---

## 🎉 Getting Started Quickly

1. **Windows CMD:**
   ```
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   cp .env.example .env
   (Edit .env with your email credentials)
   python -m uvicorn backend.main:app --reload
   ```

2. **macOS/Linux Terminal:**
   ```
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   cp .env.example .env
   (Edit .env with your email credentials)
   python -m uvicorn backend.main:app --reload
   ```

3. **Open Browser:** Navigate to `http://127.0.0.1:8000`

4. **Register** and start analyzing interviews!

---

**Enjoy your AI Interview Analyzer! 🎯**
