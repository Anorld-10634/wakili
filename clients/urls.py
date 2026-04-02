from django.urls import path

from . import views

urlpatterns = [
    path('login/', views.portal_login, name='portal_login'),
    path('logout/', views.portal_logout, name='portal_logout'),
    path('', views.dashboard, name='dashboard'),
    path('case/<int:case_id>/', views.case_detail, name='case_detail'),
    path('download/<uuid:token>/', views.download_document, name='download_document'),
    path('api/cases/', views.CaseListAPI.as_view(), name='api-cases'),
    path('api/audit/', views.AuditLogAPI.as_view(), name='api-audit'),
]
