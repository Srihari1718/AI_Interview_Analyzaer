# AI Interview Analyzer - Quick Start Guide

## 🚀 Fast Setup (Windows)

### Step 1: Run Setup Script
```bash
cd c:\Users\talap\Downloads\AI_Interview_Analayzer
setup.bat
```

### Step 2: Configure Email (.env file)
Edit `.env` file in the project root and add your Gmail app password:
```env
EMAIL_ADDRESS=your-email@gmail.com
EMAIL_PASSWORD=your-app-specific-password
```

**How to get Gmail App Password:**
1. Go to https://myaccount.google.com/security
2. Enable 2FA if not already enabled
3. Create "App passwords" for Mail > Windows Computer
4. Use the 16-character password in .env

### Step 3: Start the Server
```bash
python -m uvicorn backend.main:app --reload
```

You should see:
```
INFO:     Started server process
INFO:     Application startup complete
Uvicorn running on http://127.0.0.1:8000
```

### Step 4: Open in Browser
- **Frontend:** http://127.0.0.1:8000
- **API Docs:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

---

## 📝 Registration Flow

### Step 1: Request Email OTP
1. Click "Sign Up" on login page
2. Enter email → "Request OTP"
3. Check email for 6-digit OTP (expires in 10 minutes)

### Step 2: Verify Email & Enter Details
4. Enter OTP code
5. Set username, age, gender, password
6. Enter mobile number

### Step 3: Mobile Verification
7. Receive OTP via SMS (simulated in logs)
8. Enter mobile OTP to complete registration

### Step 4: Login
9. Use username/password to login
10. Complete mobile verification check

---

## 🎥 Upload & Analyze Video

### Requirements:
- Video format: MP4, AVI, MOV, WebM
- Length: 1-10 minutes recommended
- Quality: Minimum 480p for accurate face detection
- Audio: Must have clear speech

### Analysis Steps:
1. Login to dashboard
2. Click "Upload Video"
3. Select interview type:
   - **Software Dev:** Tech focus, WPM importance
   - **HR:** Soft skills, sentiment analysis
   - **MBA:** Voice confidence, strategic thinking
   - **Sales:** Sentiment, engagement
   - **Government:** Professionalism, formality

4. Wait for analysis (1-5 minutes for 1min video)
5. View comprehensive report with:
   - Overall score (0-100)
   - Emotion breakdown
   - Speaking pace analysis
   - Eye contact detection
   - Body language assessment
   - AI personalized suggestions
   - PDF download option

---

## 📊 Features Overview

### ✅ Authentication
- OTP-based registration (email + mobile)
- Secure password with Argon2 hashing
- Forgot password recovery
- Forgot username recovery

### ✅ Interview Analysis
- **Emotion Detection:** Happy, Sad, Angry, Fear, Neutral, Disgust, Surprise
- **Voice Analysis:** Words per minute, filler words, pitch stability, confidence
- **Eye Contact:** Percentage and timeline tracking
- **Body Language:** Posture score, head movement, gesture frequency
- **Sentiment Analysis:** Overall emotional projection

### ✅ Domain-Specific Scoring
- Custom weights per interview type
- Component-level metrics
- Comparative analysis
- Personalized feedback

### ✅ Professional Reports
- Color-coded score gauge
- Metrics breakdown table
- Emotion distribution pie chart
- AI-generated suggestions
- PDF export with branding

### ✅ Progress Tracking
- Interview history with dates
- Score progression over time
- Trend analysis
- Best performance tracking

---

## 🔧 Configuration

### .env Variables
```env
# Database
DATABASE_URL=sqlite:///./test.db

# Email (Gmail SMTP)
EMAIL_ADDRESS=your-email@gmail.com
EMAIL_PASSWORD=app-specific-password
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587

# Security
SECRET_KEY=your-secret-key-min-32-chars-long-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=1440

# Server
SERVER_HOST=127.0.0.1
SERVER_PORT=8000
FRONTEND_URL=http://127.0.0.1:8000

# Environment
ENV=development
```

---

## 🐛 Troubleshooting

### Issue: Email not sending
**Solution:** 
- Verify Gmail app password (not regular password)
- Enable "Less secure app access" if using regular password
- Check SMTP_SERVER is "smtp.gmail.com"

### Issue: Video upload fails
**Solution:**
- Ensure video format is supported (MP4, AVI, MOV, WebM)
- Check video size < 500MB
- Verify browser storage quota available

### Issue: Face detection not working
**Solution:**
- Ensure good lighting in video
- Face clearly visible for 80%+ of video
- Video resolution at least 480p
- No heavy filters or masks

### Issue: Dependencies installation fails
**Solution:**
- Use Python 3.8+: `python --version`
- Clear pip cache: `pip cache purge`
- Try install with `--no-cache-dir`: `pip install --no-cache-dir -r requirements.txt`

### Issue: Server won't start
**Solution:**
- Check port 8000 not in use: `netstat -an | find ":8000"`
- Update dependencies: `pip install --upgrade -r requirements.txt`
- Check .env file exists and is readable
- Verify database path is writable

---

## 📱 Mobile Number Entry

- Format accepted: +91-XXXXXXXXXX (India)
- Will receive OTP via email (simulated)
- For production: Integrate with Twilio/AWS SNS

---

## 📦 Installed Packages (30+)

**Core Framework:**
- fastapi, uvicorn, sqlalchemy, pydantic

**Computer Vision:**
- opencv-python, mediapipe, pillow

**Audio Processing:**
- librosa, openai-whisper, soundfile, scipy

**Machine Learning:**
- deepface, tensorflow, numpy

**NLP & Sentiment:**
- textblob, nltk

**Video Processing:**
- moviepy, imageio

**PDF & Reports:**
- reportlab, matplotlib, pandas

**Security:**
- argon2-cffi, passlib, python-jose, email-validator

**Utilities:**
- python-dotenv, python-multipart, requests

---

## 🔐 Security Notes

- Passwords hashed with Argon2 (no 72-byte limit like bcrypt)
- OTP expires after 10 minutes
- JWT tokens expire after 24 hours
- All routes authenticated with token verification
- CORS enabled for local development
- Environment variables not stored in git

---

## 📞 API Overview

### Authentication Endpoints
- `POST /auth/register/request-otp` - Initiate registration
- `POST /auth/register/verify-otp` - Verify email OTP
- `POST /auth/register/complete` - Complete registration
- `POST /auth/register/verify-mobile-otp` - Mobile verification
- `POST /auth/login` - Login
- `POST /auth/forgot-password/request` - Request password reset
- `POST /auth/forgot-password/verify-otp` - Verify reset OTP
- `POST /auth/forgot-password/reset` - Set new password
- `POST /auth/forgot-username/request` - Request username
- `POST /auth/forgot-username/verify-otp` - Send credentials to email

### User Management
- `GET /user/profile/{user_id}` - Get profile with stats
- `PUT /user/profile/{user_id}/update` - Update profile
- `POST /user/profile/{user_id}/change-password` - Change password
- `POST /user/profile/{user_id}/upload-picture` - Update profile photo
- `GET /user/interviews/{user_id}` - Get interview history
- `GET /user/interview/{interview_id}` - Get detailed report
- `GET /user/stats/{user_id}` - Get progress stats

### Video Analysis
- `POST /video/analyze` - Upload & analyze video (returns comprehensive metrics + PDF URL)
- `GET /video/analyze/status/{interview_id}` - Check analysis progress

### Utility
- `GET /health` - Health check
- `GET /` - Home (login page)
- `GET /login` - Login page
- `GET /register` - Registration page
- `GET /dashboard` - Dashboard page
- `GET /profile` - Profile page

---

## 🚀 Production Deployment

### Using Gunicorn (Linux/Mac)
```bash
pip install gunicorn
gunicorn backend.main:app --workers 4 --worker-class uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

### Using Docker
```bash
docker build -t ai-interview-analyzer .
docker run -p 8000:8000 --env-file .env ai-interview-analyzer
```

### Database
- Development: SQLite (local file)
- Production: MySQL/PostgreSQL
- Update `DATABASE_URL` in .env for production database

---

## ✨ Next Steps

1. ✅ Run setup.bat
2. ✅ Configure .env with Gmail credentials
3. ✅ Start server
4. ✅ Register a test account
5. ✅ Upload a test video
6. ✅ Analyze and view report
7. ✅ Download PDF
8. 📈 Optional: Set up production database
9. 🌐 Optional: Deploy to cloud (AWS, GCP, Azure, Heroku)

---

## 📚 Documentation

- **Setup Guide:** [SETUP GUIDE.md](SETUP GUIDE.md)
- **API Docs:** http://127.0.0.1:8000/docs (Swagger UI)
- **ReDoc:** http://127.0.0.1:8000/redoc

---

**Questions?** Check logs in terminal for detailed error messages and traces.
