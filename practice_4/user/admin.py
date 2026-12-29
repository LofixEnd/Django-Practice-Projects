from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .forms import CustomUserCreationForm, CustomUserChangeForm
from .models import customuser
# Register your models here.

class CustomUserAdmin(UserAdmin):
    add_form = CustomUserCreationForm
    form = CustomUserChangeForm
    model = customuser
    list_display = ['email', 'username', 'age', 'is_staff', ]


admin.site.register(customuser, CustomUserAdmin)


