from rest_framework import serializers
from .models import AttorneyProfile, ContactMessage, Service, SiteContent


class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = ['id', 'title', 'description', 'order']


class AttorneyProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = AttorneyProfile
        fields = ['id', 'name', 'position', 'biography', 'photo']


class SiteContentSerializer(serializers.ModelSerializer):
    class Meta:
        model = SiteContent
        fields = ['page', 'heading', 'body', 'highlight', 'updated_at']


class ContactMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactMessage
        fields = ['id', 'name', 'email', 'subject', 'message', 'submitted_at']
        read_only_fields = ['submitted_at']
