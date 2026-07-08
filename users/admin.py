from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User
from .forms import CustomUserCreationForm


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    add_form = CustomUserCreationForm

    list_display = (
        'username',
        'email',
        'phone_number',
        'emergency_contact',
        'role',
        'organization',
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

    add_fieldsets = (
     (None, {
        'classes': ('wide',),
        'fields': (
            'username',
            'email',
            'phone_number',
            'emergency_contact',
            'password1',
            'password2',
        ),
    }),
)