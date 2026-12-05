from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ("اطلاعات تکمیلی", {"fields": ("phone", "role", "phone_verified_at")}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("اطلاعات تکمیلی", {"fields": ("phone", "role")}),
    )
    list_display = ("username", "phone", "role", "is_staff", "is_active")
    list_filter = ("role", "is_staff", "is_active")
    search_fields = ("username", "phone", "first_name", "last_name")
