from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = (
        'username',
        'email',
        'phone_number',
        'emergency_contact',
        'is_staff',
    )

    search_fields = ('username', 'email', 'phone_number')
    list_filter = ('is_staff', 'is_active')

    fieldsets = UserAdmin.fieldsets + (
        ('Emergency Information', {
            'fields': (
                'phone_number',
                'emergency_contact',
            )
        }),
    )