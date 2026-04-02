from django.urls import path

from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('services/', views.services, name='services'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('api/services/', views.ServiceListAPI.as_view(), name='api-services'),
    path('api/attorneys/', views.AttorneyListAPI.as_view(), name='api-attorneys'),
    path('api/content/<str:page>/', views.SiteContentAPI.as_view(), name='api-site-content'),
    path('api/contact/', views.ContactMessageAPI.as_view(), name='api-contact'),
]
