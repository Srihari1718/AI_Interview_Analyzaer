from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from fastapi import Request
from fastapi.middleware.cors import CORSMiddleware
from .database import Base, engine
from .routes import auth_routes_enhanced, user_routes_enhanced, frontend_routes
import os
import logging

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="AI Interview Analyzer",
    version="1.0.0",
    description="AI-powered interview analysis system with advanced features"
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create database tables
Base.metadata.create_all(bind=engine)

# Mount static files (CSS, JS, images, uploads)
static_path = os.path.join(os.path.dirname(__file__), "..", "frontend", "static")
if os.path.exists(static_path):
    app.mount("/static", StaticFiles(directory=static_path), name="static")
else:
    logger.warning(f"Static files path not found: {static_path}")

# Setup Jinja2 templates
templates_path = os.path.join(os.path.dirname(__file__), "..", "frontend", "templates")
if os.path.exists(templates_path):
    templates = Jinja2Templates(directory=templates_path)
else:
    logger.warning(f"Templates path not found: {templates_path}")

# Include Enhanced API routes
app.include_router(auth_routes_enhanced.router, tags=["Authentication"])
app.include_router(user_routes_enhanced.router, tags=["User Management"])
app.include_router(frontend_routes.router, tags=["Frontend"])

# Try to include video routes if optional heavy deps are available
try:
    from .routes import video_routes_enhanced
    app.include_router(video_routes_enhanced.router, tags=["Video Analysis"])
except Exception as e:
    logger.warning(f"Video routes not loaded (optional features): {e}")

# Health check endpoint
@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "message": "API is running",
        "version": "1.0.0"
    }

# Frontend Pages
@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    """Serve the login page as home"""
    try:
        return templates.TemplateResponse("login.html", {"request": request})
    except Exception as e:
        logger.error(f"Error rendering home page: {str(e)}")
        return HTMLResponse("<h1>Error loading page</h1>")

@app.get("/login", response_class=HTMLResponse)
async def login_page(request: Request):
    """Serve login page"""
    try:
        return templates.TemplateResponse("login.html", {"request": request})
    except Exception as e:
        logger.error(f"Error rendering login page: {str(e)}")
        return HTMLResponse("<h1>Error loading page</h1>")

@app.get("/register", response_class=HTMLResponse)
async def register_page(request: Request):
    """Serve registration page"""
    try:
        return templates.TemplateResponse("register.html", {"request": request})
    except Exception as e:
        logger.error(f"Error rendering register page: {str(e)}")
        return HTMLResponse("<h1>Error loading page</h1>")

@app.get("/dashboard", response_class=HTMLResponse)
async def dashboard_page(request: Request):
    """Serve dashboard page"""
    try:
        return templates.TemplateResponse("dashboard.html", {"request": request})
    except Exception as e:
        logger.error(f"Error rendering dashboard page: {str(e)}")
        return HTMLResponse("<h1>Error loading page</h1>")

@app.get("/profile", response_class=HTMLResponse)
async def profile_page(request: Request):
    """Serve profile page"""
    try:
        return templates.TemplateResponse("profile.html", {"request": request})
    except Exception as e:
        logger.error(f"Error rendering profile page: {str(e)}")
        return HTMLResponse("<h1>Error loading page</h1>")

@app.get("/forgot-password", response_class=HTMLResponse)
async def forgot_password_page(request: Request):
    """Serve forgot password page (integrated in login.html as modal)"""
    try:
        return templates.TemplateResponse("login.html", {"request": request})
    except Exception as e:
        logger.error(f"Error rendering forgot password page: {str(e)}")
        return HTMLResponse("<h1>Error loading page</h1>")

# Startup event
@app.on_event("startup")
async def startup_event():
    """Initialize application on startup"""
    logger.info("AI Interview Analyzer starting up...")
    logger.info("Available endpoints:")
    logger.info("  - Frontend: http://127.0.0.1:8000")
    logger.info("  - API Docs: http://127.0.0.1:8000/docs")
    logger.info("  - ReDoc: http://127.0.0.1:8000/redoc")
    logger.info("")
    logger.info("Features enabled:")
    logger.info("  ✓ OTP-based authentication")
    logger.info("  ✓ Emotion detection (DeepFace)")
    logger.info("  ✓ Body language analysis (MediaPipe)")
    logger.info("  ✓ Advanced voice analysis (Librosa)")
    logger.info("  ✓ Domain-based interview scoring")
    logger.info("  ✓ Professional PDF reports")
    logger.info("  ✓ Progress tracking and statistics")

# Shutdown event
@app.on_event("shutdown")
async def shutdown_event():
    """Cleanup on shutdown"""
    logger.info("AI Interview Analyzer shutting down...")
