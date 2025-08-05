from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import CustomUser

class SignUpForm(UserCreationForm):
    class Meta:
        model = CustomUser
        fields = ['first_name', 'last_name', 'dob', 'email', 'password1', 'password2']

class SignInForm(AuthenticationForm):
    username = forms.EmailField(label='Email')
