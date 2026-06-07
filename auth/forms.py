from django import forms
from .models import MyUser

class SignupForm(forms.ModelForm):
    class Meta:
        model = MyUser
        fields = ['name', 'email', 'password']
        exclude = ['otp', 'is_active']

    def __str__(self):
        return self.email