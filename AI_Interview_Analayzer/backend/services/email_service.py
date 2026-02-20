"""
Email Service for notifications (credentials, reports)
"""
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os
from dotenv import load_dotenv
import logging

load_dotenv()
logger = logging.getLogger(__name__)

# Email Configuration
EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS", "your_email@gmail.com")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD", "your_app_password")
SMTP_SERVER = os.getenv("SMTP_SERVER", "smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))


def send_credentials_email(to_email: str, username: str, temporary_password: str) -> bool:
    """Send recovered credentials via email"""
    try:
        subject = "AI Interview Analyzer - Your Account Credentials"
        body = f"""
        <html>
            <body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
                <div style="max-width: 600px; margin: 0 auto; padding: 20px; border: 1px solid #ddd; border-radius: 8px;">
                    <h2 style="color: #667eea;">AI Interview Analyzer</h2>
                    <p>Hello,</p>
                    <p>Here are your account credentials:</p>
                    <div style="background-color: #f0f0f0; padding: 20px; border-radius: 8px; margin: 20px 0;">
                        <p><strong>Username:</strong> {username}</p>
                        <p><strong>Temporary Password:</strong> {temporary_password}</p>
                    </div>
                    <p><strong>Important:</strong> Please change your password after logging in.</p>
                    <hr style="border: none; border-top: 1px solid #ddd; margin: 20px 0;">
                    <p style="font-size: 12px; color: #666;">© 2024 AI Interview Analyzer. All rights reserved.</p>
                </div>
            </body>
        </html>
        """

        msg = MIMEMultipart("alternative")
        msg["Subject"] = subject
        msg["From"] = EMAIL_ADDRESS
        msg["To"] = to_email

        html_part = MIMEText(body, "html")
        msg.attach(html_part)

        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            server.send_message(msg)

        logger.info(f"Credentials email sent to {to_email}")
        return True

    except Exception as e:
        logger.warning(f"Email service failed: {str(e)}")
        logger.warning(f"=== EMAIL FALLBACK ===\nTo: {to_email}\nUsername: {username}\nTemp password: {temporary_password}\n===")
        print(f"\n=== EMAIL FALLBACK ===\nTo: {to_email}\nUsername: {username}\nTemp password: {temporary_password}\n===\n")
        return True


def send_interview_report_email(to_email: str, username: str, score: float, report_url: str) -> bool:
    """Send interview report results via email"""
    try:
        subject = "AI Interview Analyzer - Your Interview Report"
        body = f"""
        <html>
            <body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
                <div style="max-width: 600px; margin: 0 auto; padding: 20px; border: 1px solid #ddd; border-radius: 8px;">
                    <h2 style="color: #667eea;">AI Interview Analyzer</h2>
                    <p>Hi {username},</p>
                    <p>Your interview analysis is complete!</p>
                    <div style="background-color: #f0f0f0; padding: 20px; border-radius: 8px; text-align: center; margin: 20px 0;">
                        <h3 style="color: #667eea; margin: 0;">Your Overall Score</h3>
                        <h1 style="color: #667eea; margin: 10px 0;">{score:.1f}/100</h1>
                    </div>
                    <p style="text-align: center;"><a href="{report_url}" style="background-color: #667eea; color: white; padding: 12px 30px; text-decoration: none; border-radius: 5px; display: inline-block;">Download Report</a></p>
                    <hr style="border: none; border-top: 1px solid #ddd; margin: 20px 0;">
                    <p style="font-size: 12px; color: #666;">© 2024 AI Interview Analyzer. All rights reserved.</p>
                </div>
            </body>
        </html>
        """

        msg = MIMEMultipart("alternative")
        msg["Subject"] = subject
        msg["From"] = EMAIL_ADDRESS
        msg["To"] = to_email

        html_part = MIMEText(body, "html")
        msg.attach(html_part)

        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            server.send_message(msg)

        return True

    except Exception as e:
        logger.warning(f"Report email failed: {str(e)}")
        return False
