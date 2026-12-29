from django import forms
from django.contrib.auth.forms import AdminUserCreationForm, UserChangeForm
from .models import customuser

class CustomUserCreationForm(AdminUserCreationForm):

    class Meta:
        model = customuser
        fields = ('username','email','age')



class CustomUserChangeForm(UserChangeForm):

    class Meta:
        model = customuser
        fields = ('username','email')