from rest_framework import serializers
from .models import MyUser
from django.contrib.auth.hashers import make_password


class SignupSerializer(serializers.ModelSerializer):
    class Meta:
        model = MyUser
        fields = ['name', 'email', 'password']

    def create(self, validated_data):
        return MyUser.objects.create_user(**validated_data)

class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField(required=True)
    password = serializers.CharField(write_only=True, required=True)


class VerifySerializers(serializers.Serializer):
    email = serializers.EmailField()
    otp = serializers.CharField()
