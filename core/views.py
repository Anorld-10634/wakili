from django.contrib import messages
from django.core.mail import send_mail
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils import timezone
from rest_framework import generics

from .models import AttorneyProfile, ContactMessage, Service, SiteContent
from .serializers import AttorneyProfileSerializer, ContactMessageSerializer, ServiceSerializer, SiteContentSerializer


def home(request):
    content = SiteContent.objects.filter(page='home').first()
    services = Service.objects.all()
    attorneys = AttorneyProfile.objects.all()
    return render(request, 'home.html', {
        'content': content,
        'services': services,
        'attorneys': attorneys,
    })


def services(request):
    content = SiteContent.objects.filter(page='services').first()
    services = Service.objects.all()
    return render(request, 'services.html', {
        'content': content,
        'services': services,
    })


def about(request):
    content = SiteContent.objects.filter(page='about').first()
    attorneys = AttorneyProfile.objects.all()
    return render(request, 'about.html', {
        'content': content,
        'attorneys': attorneys,
    })


def contact(request):
    content = SiteContent.objects.filter(page='contact').first()
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        subject = request.POST.get('subject', '').strip()
        message = request.POST.get('message', '').strip()
        if name and email and subject and message:
            ContactMessage.objects.create(
                name=name,
                email=email,
                subject=subject,
                message=message,
            )
            send_mail(
                f'New contact from {name}',
                message,
                email,
                ['anorldmwamuye@gmail.com'],
                fail_silently=True,
            )
            messages.success(request, 'Your message has been sent. We will respond shortly.')
            return redirect(reverse('contact'))
        messages.error(request, 'Please complete every field before sending your message.')

    return render(request, 'contact.html', {'content': content})


class ServiceListAPI(generics.ListAPIView):
    queryset = Service.objects.all()
    serializer_class = ServiceSerializer


class AttorneyListAPI(generics.ListAPIView):
    queryset = AttorneyProfile.objects.all()
    serializer_class = AttorneyProfileSerializer


class SiteContentAPI(generics.RetrieveAPIView):
    lookup_field = 'page'
    queryset = SiteContent.objects.all()
    serializer_class = SiteContentSerializer


class ContactMessageAPI(generics.CreateAPIView):
    queryset = ContactMessage.objects.all()
    serializer_class = ContactMessageSerializer

    def perform_create(self, serializer):
        instance = serializer.save()
        send_mail(
            f'New contact from {instance.name}',
            instance.message,
            instance.email,
            ['anorldmwamuye@gmail.com'],
            fail_silently=True,
        )
