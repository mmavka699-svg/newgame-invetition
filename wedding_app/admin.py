from django.contrib import admin
from .models import GuestMessage, Guest

@admin.register(GuestMessage)
class GuestMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'message', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('name', 'message')

@admin.register(Guest)
class GuestAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'is_attending', 'plus_one', 'created_at')
    list_filter = ('is_attending', 'plus_one')
    search_fields = ('name', 'email')