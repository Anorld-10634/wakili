from datetime import timedelta
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils import timezone
from rest_framework import generics, permissions

from .models import AuditLog, Case, CaseDocument, ExpiringLink
from .serializers import AuditLogSerializer, CaseSerializer


def portal_login(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '').strip()
        user = authenticate(request, username=username, password=password)
        if user is not None and not user.is_staff:
            login(request, user)
            AuditLog.objects.create(
                user=user,
                action='Client login',
                details='Client portal login successful',
                ip_address=request.META.get('REMOTE_ADDR'),
            )
            return redirect('dashboard')
        messages.error(request, 'Invalid credentials or unauthorized access.')
    return render(request, 'portal/login.html')


@login_required
def portal_logout(request):
    AuditLog.objects.create(
        user=request.user,
        action='Client logout',
        details='Client portal logout',
        ip_address=request.META.get('REMOTE_ADDR'),
    )
    logout(request)
    return redirect(reverse('portal_login'))


@login_required
def dashboard(request):
    if request.user.is_staff:
        return redirect('/admin/')
    client_profile = getattr(request.user, 'client_profile', None)
    cases = client_profile.cases.all() if client_profile else []
    return render(request, 'portal/dashboard.html', {
        'cases': cases,
    })


@login_required
def case_detail(request, case_id):
    case = get_object_or_404(Case, id=case_id, client__user=request.user)
    return render(request, 'portal/case_detail.html', {
        'case': case,
    })


@login_required
def download_document(request, token):
    link = get_object_or_404(ExpiringLink, token=token)
    if not link.is_valid() or link.document.case.client.user != request.user:
        messages.error(request, 'This download link has expired or is invalid.')
        return redirect('dashboard')
    AuditLog.objects.create(
        user=request.user,
        action='Document download',
        details=f'Downloaded document {link.document.title}',
        ip_address=request.META.get('REMOTE_ADDR'),
    )
    response = redirect(link.document.file.url)
    return response


class CaseListAPI(generics.ListAPIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = CaseSerializer

    def get_queryset(self):
        if self.request.user.is_staff:
            return Case.objects.none()
        profile = getattr(self.request.user, 'client_profile', None)
        return Case.objects.filter(client=profile)


class AuditLogAPI(generics.ListAPIView):
    permission_classes = [permissions.IsAdminUser]
    queryset = AuditLog.objects.all()
    serializer_class = AuditLogSerializer
