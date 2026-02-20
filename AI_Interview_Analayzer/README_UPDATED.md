# AI Interview Analyzer

An AI-powered system for comprehensive analysis of interview videos, analyzing speech patterns, body language, emotion, and more.

## Features

- **User Authentication**: Secure registration and login
- **Video Analysis**: 
  - Speech pattern analysis (WPM calculation)
  - Eye contact detection
  - Voice analysis (pitch variation)
  - NLP sentiment analysis
  - Filler word detection
- **Scoring Engine**: Comprehensive interview scoring
- **PDF Reports**: Automatic report generation
- **RESTful API**: Complete API documentation with Swagger UI

## Quick Start

### 1. Navigate to Project Directory
```bash
cd AI_Interview_Analayzer
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the Server
```bash
# Using Uvicorn directly
uvicorn backend.main:app --reload --host 127.0.0.1 --port 8000

# Or use Python
python -m uvicorn backend.main:app --reload --host 127.0.0.1 --port 8000
```

The server will start at: **http://127.0.0.1:8000**

## API Access

Once the server is running, visit:
- **Interactive API Docs (Swagger UI)**: http://127.0.0.1:8000/docs
- **Alternative API Docs (ReDoc)**: http://127.0.0.1:8000/redoc
- **OpenAPI Schema**: http://127.0.0.1:8000/openapi.json

## Available Endpoints

### 1. Authentication

#### Register User
**POST** `/auth/register`
```json
{
  "username": "john_doe",
  "age": 25,
  "gender": "Male",
  "email": "john@example.com",
  "password": "SecurePassword123"
}
```

Response:
```json
{
  "msg": "Registered Successfully",
  "user_id": 1
}
```

#### Login User
**POST** `/auth/login`
```json
{
  "username": "john_doe",
  "password": "SecurePassword123"
}
```

Response:
```json
{
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI...",
  "user_id": 1,
  "username": "john_doe"
}
```

### 2. User Profile

#### Get User Profile
**GET** `/user/profile/{user_id}`

Response:
```json
{
  "id": 1,
  "username": "john_doe",
  "email": "john@example.com",
  "mobile": null,
  "profile_pic": "default.png"
}
```

### 3. Video Analysis

#### Analyze Interview Video
**POST** `/video/analyze`

- **Content-Type**: multipart/form-data
- **Parameter**: `file` (video file)
- **Supported formats**: MP4, AVI, MOV, MKV

Response:
```json
{
  "success": true,
  "score": 75,
  "wpm": 145.5,
  "fillers": 3,
  "sentiment": 0.85,
  "eye_contact": 82.5,
  "pitch_variation": 45.2,
  "report": "frontend/static/uploads/video.pdf"
}
```

### 4. Health Check
**GET** `/health`

Response:
```json
{
  "status": "healthy",
  "message": "API is running"
}
```

## Database Configuration

### SQLite (Default - Recommended for Local Development)
- **Default location**: `interview_ai.db`
- **Automatic setup**: Database is created on first run
- **No configuration needed**: Works out of the box

### MySQL (For Production)

1. Create a MySQL database:
```sql
CREATE DATABASE interview_ai;
```

2. Set environment variable (Windows):
```bash
set DATABASE_URL=mysql+pymysql://username:password@localhost/interview_ai
```

Or (macOS/Linux):
```bash
export DATABASE_URL=mysql+pymysql://username:password@localhost/interview_ai
```

3. Run the server - it will use MySQL instead of SQLite

## Project Structure

```
AI_Interview_Analayzer/
├── backend/
│   ├── auth.py                 # Authentication & password hashing
│   ├── database.py             # Database configuration
│   ├── dependencies.py         # Dependency injection
│   ├── main.py                 # FastAPI application entry
│   ├── models.py               # Database models
│   ├── schemas.py              # Request/response schemas
│   ├── otp.py                  # OTP functionality
│   ├── routes/
│   │   ├── auth_routes.py      # Authentication endpoints
│   │   ├── user_routes.py      # User profile endpoints
│   │   └── video_routes.py     # Video analysis endpoints
│   └── utils/
│       ├── ai_feedback.py      # AI feedback generation
│       ├── body_languuage.py   # Body language detection
│       ├── emotion.py          # Emotion detection
│       ├── eye_contact.py      # Eye contact calculation
│       ├── nlp_analysis.py     # Speech-to-text & NLP
│       ├── pdf_report.py       # PDF report generation
│       ├── score_engine.py     # Interview scoring
│       ├── video_processor.py  # Video processing
│       └── voice_analysis.py   # Voice/pitch analysis
├── frontend/
│   ├── static/
│   │   ├── css/                # Stylesheets
│   │   ├── js/                 # JavaScript files
│   │   ├── image/              # Images
│   │   └── uploads/            # Video uploads
│   └── templates/
│       ├── login.html          # Login page
│       ├── register.html       # Registration page
│       ├── dashboard.html      # Dashboard
│       └── profile.html        # Profile page
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## Testing the API

### Method 1: Using Swagger UI (Recommended)
1. Go to http://127.0.0.1:8000/docs
2. Click on each endpoint to test
3. Try it out directly in the browser

### Method 2: Using cURL

```bash
# Register a user
curl -X POST "http://127.0.0.1:8000/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "age": 28,
    "gender": "Male",
    "email": "test@example.com",
    "password": "Test@123456"
  }'

# Login
curl -X POST "http://127.0.0.1:8000/auth/login" \
  -H "Content-Type: application/json" \
  -d '{"username": "testuser", "password": "Test@123456"}'

# Get profile
curl "http://127.0.0.1:8000/user/profile/1"

# Health check
curl "http://127.0.0.1:8000/health"
```

### Method 3: Using Python Requests

```python
import requests

BASE_URL = "http://127.0.0.1:8000"

# Register
register_data = {
    "username": "testuser",
    "age": 28,
    "gender": "Male",
    "email": "test@example.com",
    "password": "Test@123456"
}
response = requests.post(f"{BASE_URL}/auth/register", json=register_data)
print(response.json())

# Login
login_data = {"username": "testuser", "password": "Test@123456"}
response = requests.post(f"{BASE_URL}/auth/login", json=login_data)
token = response.json()["token"]
print(f"Token: {token}")

# Get Profile
response = requests.get(f"{BASE_URL}/user/profile/1")
print(response.json())

# Upload and analyze video
with open("interview.mp4", "rb") as f:
    files = {"file": f}
    response = requests.post(f"{BASE_URL}/video/analyze", files=files)
    print(response.json())
```

## Key Features Explained

### Interview Analysis Metrics

1. **WPM (Words Per Minute)**
   - Measures speaking pace
   - Target: 120-160 WPM for professionalism
   - Ideal for complete, fluent speech

2. **Eye Contact Score**
   - Based on face and eyes detection using MediaPipe
   - Percentage of frames with good eye contact
   - Higher score indicates better engagement

3. **Filler Word Detection**
   - Counts occurrences of: "um", "uh", "like", "basically"
   - Lower count indicates more professional speech
   - Processed using NLP analysis

4. **Sentiment Analysis**
   - Uses TextBlob for polarity analysis
   - Range: -1 (negative) to +1 (positive)
   - Helps assess tone and demeanor

5. **Pitch Variation**
   - Analyzes voice pitch using librosa
   - Higher variation indicates more vocal dynamics
   - Shows confidence and expressiveness

### Scoring Algorithm

Final Score = Sum of following metrics:
- Speech Pace (120-160 WPM): **20 points**
- Fewer Fillers (< 5): **20 points**
- Positive Sentiment: **15 points**
- Good Eye Contact (> 70%): **25 points**
- Pitch Variation: **20 points**

**Total Possible: 100 points**

## Troubleshooting

### Issue: Port 8000 Already in Use
```bash
# Use a different port
uvicorn backend.main:app --reload --port 8001
```

### Issue: Module Not Found
```bash
# Reinstall dependencies
pip install --upgrade -r requirements.txt
```

### Issue: Database Lock Error
```bash
# Delete SQLite database and restart
del interview_ai.db
python -m uvicorn backend.main:app --reload
```

### Issue: Video Upload Directory Missing
```bash
# Create the directory (Windows)
mkdir frontend\static\uploads

# Create the directory (macOS/Linux)
mkdir -p frontend/static/uploads
```

### Issue: Whisper Model Download Takes Time
- First run downloads the Whisper model (~140MB)
- Subsequent runs use cached model
- Be patient on first video analysis

## Performance Tips

1. **Use SQLite for development** - Faster setup than MySQL
2. **Cache Whisper model** - Download happens once
3. **Optimize video size** - Use compressed videos for faster processing
4. **Use separate machine for GPU** - Video analysis can be resource-intensive

## Requirements Installed

- **FastAPI**: Web framework
- **Uvicorn**: ASGI server
- **SQLAlchemy**: ORM
- **Pydantic**: Data validation
- **OpenCV**: Video processing
- **MediaPipe**: Face/pose detection
- **Librosa**: Audio analysis
- **OpenAI Whisper**: Speech-to-text
- **TextBlob**: Sentiment analysis
- **MoviePy**: Video manipulation
- **ReportLab**: PDF generation
- **PyMySQL**: MySQL driver
- **python-multipart**: File upload support
- **PyJWT**: Token management
- **argon2-cffi**: Password hashing
- **email-validator**: Email validation

## Future Enhancements

- [ ] Real-time video stream analysis
- [ ] Advanced emotion detection (multiple emotions)
- [ ] Interview tips and recommendations engine
- [ ] Historical performance tracking and trends
- [ ] Comparative analytics between interviews
- [ ] Mobile app support
- [ ] WebSocket support for live analysis
- [ ] Multi-language support
- [ ] Video playback with analysis overlay
- [ ] Interview templates for different job types

## Known Limitations

- Video analysis is time-consuming (depends on video length and system specs)
- First Whisper model download is large (~140MB)
- Heavy computation may slow server on low-end machines
- SQLite not recommended for multi-user production environment

## License

MIT License - Open source for educational purposes

## Support & Contributions

For issues, suggestions, or contributions:
1. Open an issue describing the problem
2. Fork the repository and create a feature branch
3. Submit a pull request with improvements

---

**Version**: 0.1.0  
**Last Updated**: February 2026  
**Status**: ✅ Fully Functional

