from django.shortcuts import render
from rest_framework_simplejwt.tokens import RefreshToken
from .models import MyUser
from .forms import SignupForm
from .serializers import *
from rest_framework import status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.throttling import AnonRateThrottle
from rest_framework import generics
from django.contrib.auth.hashers import check_password
from .utlis import *
# Create your views here.

def register(request):
    return render(request, 'signup.html')

def otp(request):
    return render(request, 'otp.html')

def signin(request):
    return render(request, 'signin.html')


class SignupThrottle(AnonRateThrottle):
    scope = 'signup'

class VerifyOTPThrottle(AnonRateThrottle):
    scope = 'verify_otp'

class signup(generics.CreateAPIView):
    queryset = MyUser.objects.all()
    serializer_class = SignupSerializer
    permission_classes = [AllowAny]
    throttle_classes = [SignupThrottle]

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            send_opt(user)
            return Response({'message': 'User created. OTP sent.'}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



class LoginThrottle(AnonRateThrottle):
    scope = 'login'

class login(generics.GenericAPIView):
    serializer_class = LoginSerializer
    permission_classes = [AllowAny]
    throttle_classes = [LoginThrottle]

    def post(self, request):
        data = request.data
        email = data.get('email')
        password = data.get('password')
        user = MyUser.objects.filter(email=email).first()
        if user and check_password(password, user.password):
            if not user.is_active:
                return Response({'message': 'Account not verified. Please check your email for OTP.'}, status=status.HTTP_403_FORBIDDEN)
            refresh = RefreshToken.for_user(user)
            serializer = SignupSerializer(user)
            return Response({
                'User' : serializer.data,
                'refresh' : str(refresh),
                'access' : str(refresh.access_token),
            }, status=status.HTTP_202_ACCEPTED)
        return Response({'message':'Invalid email or password.'}, status=status.HTTP_401_UNAUTHORIZED)

class verify_otp(generics.GenericAPIView):
    serializer_class = VerifySerializers
    permission_classes = [AllowAny]
    throttle_classes = [VerifyOTPThrottle]

    def post(self, request):
        data = request.data
        serializer = VerifySerializers(data = data)
        if serializer.is_valid():
            email = serializer.validated_data['email']
            otp = serializer.validated_data['otp']
            user = MyUser.objects.filter(email=email).first()
            
            if user and user.otp == otp:
                user.is_active = True
                user.otp = "" 
                user.save()
                return Response({'message': "Account Successfully Verified."}, status=status.HTTP_200_OK)
            return Response({'message': 'Otp is not valid!!!'}, status=status.HTTP_401_UNAUTHORIZED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


