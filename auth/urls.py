from django.urls import path
from . import views


urlpatterns = [
    path('', views.register, name='register'),
    path('signin/', views.signin, name='signin'),
    path('otp/', views.otp, name='otp'),
    path('api/signup/', views.signup.as_view(), name='signup'),
    path('api/login/', views.login.as_view(), name='login'),
    path('api/verify_otp/', views.verify_otp.as_view(), name='verify_otp'),
]
