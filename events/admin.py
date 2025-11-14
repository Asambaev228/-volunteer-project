from django.contrib import admin
from .models import EventCategory, Event, VolunteerApplication

@admin.register(EventCategory)
class EventCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_at', 'updated_at']
    search_fields = ['name']

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'organizer', 'event_date', 'status', 'created_at']
    list_filter = ['status', 'category', 'event_date']
    search_fields = ['title', 'description']
    date_hierarchy = 'event_date'

@admin.register(VolunteerApplication)
class VolunteerApplicationAdmin(admin.ModelAdmin):
    list_display = ['volunteer', 'event', 'status', 'created_at']
    list_filter = ['status', 'created_at']
    search_fields = ['volunteer__username', 'event__title']