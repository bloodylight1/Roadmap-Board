from django.contrib import admin

# Register your models here.
from .models import Idea

@admin.register(Idea)
class IdeaAdmin(admin.ModelAdmin):
    list_display = ['title', 'status', 'created_at']
    list_editable = ['status']
    list_filter = ['status']
    search_fields = ['title', 'description']