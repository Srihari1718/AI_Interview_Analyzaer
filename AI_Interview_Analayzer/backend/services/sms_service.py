"""
SMS service using Twilio (optional)
"""
import os
import logging
from dotenv import load_dotenv

load_dotenv()
logger = logging.getLogger(__name__)

TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
TWILIO_FROM_NUMBER = os.getenv("TWILIO_FROM_NUMBER")


def send_otp_sms(to_mobile: str, otp_code: str, otp_type: str) -> bool:
    """
    Send OTP via Twilio SMS. If Twilio not configured, falls back to logging.

    Args:
        to_mobile: recipient mobile number in E.164 format (e.g. +1234567890)
        otp_code: OTP code
        otp_type: type of OTP (registration, forgot_password, forgot_username)

    Returns:
        True if sent (or logged as fallback)
    """
    try:
        if not (TWILIO_ACCOUNT_SID and TWILIO_AUTH_TOKEN and TWILIO_FROM_NUMBER):
            raise RuntimeError("Twilio is not configured. Set TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN, TWILIO_FROM_NUMBER in .env")

        from twilio.rest import Client
        client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)

        body = f"Your {otp_type.replace('_', ' ')} OTP is: {otp_code}. It expires in 10 minutes."

        message = client.messages.create(
            body=body,
            from_=TWILIO_FROM_NUMBER,
            to=to_mobile
        )

        logger.info(f"Sent OTP SMS to {to_mobile}. Message SID: {message.sid}")
        return True

    except Exception as e:
        # Fallback: log OTP to console for development/testing
        logger.warning(f"SMS service failed or not configured: {e}")
        logger.warning("=== SMS FALLBACK ===")
        logger.warning(f"Mobile: {to_mobile}")
        logger.warning(f"OTP Code: {otp_code}")
        logger.warning(f"Type: {otp_type}")
        logger.warning("=== Use this OTP to complete verification ===")
        print(f"\n{'='*50}")
        print("📱 SMS SERVICE FALLBACK (Development Mode)")
        print(f"Recipient: {to_mobile}")
        print(f"OTP Code: {otp_code}")
        print(f"Type: {otp_type}")
        print("Expires in: 10 minutes")
        print(f"{'='*50}\n")
        return True
