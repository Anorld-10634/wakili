from django.contrib import admin
from .models import AuditLog, Case, CaseDocument, CaseMessage, CaseTimeline, ClientProfile, ExpiringLink


@admin.register(ClientProfile)
class ClientProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'phone', 'created_at')
    search_fields = ('user__username', 'user__email', 'phone')


@admin.register(Case)
class CaseAdmin(admin.ModelAdmin):
    list_display = ('title', 'client', 'progress', 'last_updated')
    list_filter = ('progress',)
    search_fields = ('title', 'client__user__username', 'client__user__email')


@admin.register(CaseTimeline)
class CaseTimelineAdmin(admin.ModelAdmin):
    list_display = ('milestone', 'case', 'date')
    list_filter = ('date',)


@admin.register(CaseMessage)
class CaseMessageAdmin(admin.ModelAdmin):
    list_display = ('case', 'sender', 'created_at', 'is_attorney_note')
    list_filter = ('is_attorney_note',)


@admin.register(CaseDocument)
class CaseDocumentAdmin(admin.ModelAdmin):
    list_display = ('title', 'case', 'uploaded_at', 'expires_at')
    search_fields = ('title', 'case__title')


@admin.register(ExpiringLink)
class ExpiringLinkAdmin(admin.ModelAdmin):
    list_display = ('document', 'token', 'expires_at', 'created_at')


@admin.register(AuditLog)
class AuditLogAdmin(admin.ModelAdmin):
    list_display = ('action', 'user', 'ip_address', 'created_at')
    search_fields = ('action', 'details', 'user__username')
