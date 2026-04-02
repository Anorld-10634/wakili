from rest_framework import serializers
from .models import AuditLog, Case, CaseDocument, CaseMessage, CaseTimeline, ClientProfile


class CaseTimelineSerializer(serializers.ModelSerializer):
    class Meta:
        model = CaseTimeline
        fields = ['id', 'milestone', 'description', 'date']


class CaseMessageSerializer(serializers.ModelSerializer):
    sender = serializers.CharField(source='sender.username', read_only=True)

    class Meta:
        model = CaseMessage
        fields = ['id', 'sender', 'message', 'created_at', 'is_attorney_note']


class CaseDocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = CaseDocument
        fields = ['id', 'title', 'file', 'uploaded_at', 'expires_at']


class CaseSerializer(serializers.ModelSerializer):
    timeline = CaseTimelineSerializer(many=True, read_only=True)
    messages = CaseMessageSerializer(many=True, read_only=True)
    documents = CaseDocumentSerializer(many=True, read_only=True)

    class Meta:
        model = Case
        fields = ['id', 'title', 'description', 'progress', 'last_updated', 'timeline', 'messages', 'documents']


class ClientProfileSerializer(serializers.ModelSerializer):
    user = serializers.CharField(source='user.username', read_only=True)

    class Meta:
        model = ClientProfile
        fields = ['id', 'user', 'phone', 'created_at']


class AuditLogSerializer(serializers.ModelSerializer):
    user = serializers.CharField(source='user.username', read_only=True)

    class Meta:
        model = AuditLog
        fields = ['id', 'user', 'action', 'details', 'ip_address', 'created_at']
