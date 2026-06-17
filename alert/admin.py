from django.contrib import admin
from .models import Alert
from django.contrib import admin

admin.site.site_header = "Lifeline Emergency Response Admin"
admin.site.site_title = "Lifeline Admin Portal"
admin.site.index_title = "Welcome to Lifeline Administration"

@admin.register(Alert)
class AlertAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'user',
        'status',
        'created_at',
    )

    list_filter = ('status',)
    search_fields = ('user__username',)
    readonly_fields = ('created_at',)