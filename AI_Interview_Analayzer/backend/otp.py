import random
import smtplib

def generate_otp():
    return str(random.randint(100000, 999999))

def send_otp(email, otp):
    message = f"Your OTP is {otp}"
    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login("your_email@gmail.com", "your_app_password")
    server.sendmail("your_email@gmail.com", email, message)
    server.quit()
