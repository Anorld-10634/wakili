from django.contrib import admin
from .models import AttorneyProfile, ContactMessage, Service, SiteContent


@admin.register(SiteContent)
class SiteContentAdmin(admin.ModelAdmin):
    list_display = ('page', 'heading', 'updated_at')
    search_fields = ('page', 'heading')


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'order')
    ordering = ('order',)


@admin.register(AttorneyProfile)
class AttorneyProfileAdmin(admin.ModelAdmin):
    list_display = ('name', 'position')


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('subject', 'name', 'email', 'submitted_at', 'handled')
    list_filter = ('handled',)
    search_fields = ('name', 'email', 'subject', 'message')
