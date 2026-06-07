# Email Verification JWT

A Django authentication system with email OTP verification and JWT tokens.

## Features

- User registration with email OTP verification
- JWT access/refresh token authentication
- Rate limiting on all API endpoints
- Responsive frontend with real-time feedback

## Project Structure

AuthSystem/ - Project settings

- settings.py - Django configuration
- urls.py - URL routing

auth/ - Main application

- models.py - MyUser model with OTP field
- views.py - API endpoints (signup, login, verify_otp)
- serializers.py - DRF serializers
- utlis.py - Email OTP sending logic
- forms.py - Django forms
- migrations/ - Database migrations

templates/ - HTML templates

- signup.html - Registration page
- signin.html - Login page
- otp.html - OTP verification page

static/ - Frontend assets

- script.js - API calls and UI logic
- style.css - Styling

## Security Features

- OTP has null=True, blank=True to allow unverified users
- Login requires verified (is_active) accounts
- Rate throttling prevents brute force attacks

## API Endpoints

| Endpoint | Method | Description | Rate Limit |
| --- | --- | --- | --- |
| /api/signup/ | POST | Register user, send OTP | 10/hour |
| /api/login/ | POST | Login, return JWT tokens | 5/minute |
| /api/verify_otp/ | POST | Verify OTP, activate account | 10/hour |

## Setup

```bash
pip install djangorestframework djangorestframework-simplejwt
python manage.py migrate
python manage.py runserver
```

## Default User Flow

1. Register at / with name, email, password
2. Check email for 6-digit OTP code
3. Enter OTP at /otp/ to verify account
4. Sign in at /signin/ to get JWT tokens
