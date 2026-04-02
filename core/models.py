from django.db import models


class SiteContent(models.Model):
    PAGE_CHOICES = [
        ('home', 'Home'),
        ('services', 'Services'),
        ('about', 'About'),
        ('contact', 'Contact'),
    ]
    page = models.CharField(max_length=32, choices=PAGE_CHOICES, unique=True)
    heading = models.CharField(max_length=255)
    body = models.TextField(blank=True)
    highlight = models.TextField(blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Site Content'
        verbose_name_plural = 'Site Content'

    def __str__(self):
        return f'{self.page.title()}'


class Service(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    order = models.PositiveIntegerField(default=100)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title


class AttorneyProfile(models.Model):
    name = models.CharField(max_length=200)
    position = models.CharField(max_length=120, default='Lead Attorney')
    biography = models.TextField(blank=True)
    photo = models.ImageField(upload_to='attorneys/', blank=True, null=True)

    def __str__(self):
        return self.name


class ContactMessage(models.Model):
    name = models.CharField(max_length=150)
    email = models.EmailField()
    subject = models.CharField(max_length=255)
    message = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)
    handled = models.BooleanField(default=False)

    class Meta:
        ordering = ['-submitted_at']

    def __str__(self):
        return f'{self.subject} from {self.name}'
