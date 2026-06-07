from django.core.mail import send_mail
from django.conf import settings
import random

def send_opt(user):
    number = random.randint(100000, 999999)
    subject = "OTP Verification Mail"
    message = f"""
    Dear {user.name},

    Your OTP verification code is: {number}

    Please enter this code in the verification page to activate your account.
    Note: This code will expire in 10 minutes.

    Regards,
    Your Website Team
    """
    email_from = settings.EMAIL_HOST_USER

    send_mail(subject, message, email_from, [user.email])

    user.otp = str(number)
    user.save()
        
    
