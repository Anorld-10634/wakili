import uuid
from django.contrib.auth.models import User
from django.db import models
from django.utils import timezone


def client_upload_path(instance, filename):
    return f'clients/{instance.case.client.user.username}/documents/{filename}'


class ClientProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='client_profile')
    phone = models.CharField(max_length=30, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.get_full_name() or self.user.username


class Case(models.Model):
    client = models.ForeignKey(ClientProfile, on_delete=models.CASCADE, related_name='cases')
    title = models.CharField(max_length=220)
    description = models.TextField(blank=True)
    progress = models.PositiveSmallIntegerField(default=0)
    last_updated = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-last_updated']

    def __str__(self):
        return f'{self.title} — {self.client}'


class CaseTimeline(models.Model):
    case = models.ForeignKey(Case, on_delete=models.CASCADE, related_name='timeline')
    milestone = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    date = models.DateField(default=timezone.now)

    class Meta:
        ordering = ['date']

    def __str__(self):
        return f'{self.milestone} ({self.case})'


class CaseMessage(models.Model):
    case = models.ForeignKey(Case, on_delete=models.CASCADE, related_name='messages')
    sender = models.ForeignKey(User, on_delete=models.CASCADE)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_attorney_note = models.BooleanField(default=True)

    class Meta:
        ordering = ['created_at']

    def __str__(self):
        return f'Message by {self.sender.username} on {self.case}'


class CaseDocument(models.Model):
    case = models.ForeignKey(Case, on_delete=models.CASCADE, related_name='documents')
    title = models.CharField(max_length=220)
    file = models.FileField(upload_to=client_upload_path)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f'{self.title} for {self.case}'


class ExpiringLink(models.Model):
    document = models.ForeignKey(CaseDocument, on_delete=models.CASCADE, related_name='links')
    token = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    expires_at = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)

    def is_valid(self):
        return timezone.now() <= self.expires_at

    def __str__(self):
        return f'Link {self.token} for {self.document}'


class AuditLog(models.Model):
    user = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL)
    action = models.CharField(max_length=255)
    details = models.TextField(blank=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.action} by {self.user or "system"}'
