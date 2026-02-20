# AI Interview Analyzer

This project is a FastAPI application for analyzing interview videos. By default it uses SQLite, but you can configure it to use MySQL by setting the `DATABASE_URL` environment variable.

## MySQL Setup

1. Install requirements (includes `pymysql` driver):
   ```bash
   pip install -r requirements.txt
   ```

2. Ensure a MySQL database exists (default name `interview_ai`).
   ```sql
   CREATE DATABASE interview_ai;
   ```

3. The code now uses a hard‑coded MySQL URL by default (`user:password@localhost`).
   - Edit `backend/database.py` to supply the correct credentials/host if necessary.
   - You may still override the connection via the `DATABASE_URL` environment variable.

4. Launch the API:
   ```bash
   uvicorn backend.main:app --reload
   ```

The application will automatically create tables using SQLAlchemy's `Base.metadata.create_all` when it starts.

If the `DATABASE_URL` variable is not provided, the app will fall back to using `sqlite:///./interview_ai.db` for quick local development.
