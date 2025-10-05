from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser, Wish
from django import forms

class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = CustomUser
        fields = ("username", "email", "password1", "password2")

class WishListCreationForm(forms.ModelForm):
    class Meta:
        model = Wish
        fields = ("name", "description", "link", "image")