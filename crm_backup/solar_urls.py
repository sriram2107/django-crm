"""
URL configuration for Solar Platform
Add this to your main urls.py
"""

from django.urls import path
from crm import views

urlpatterns = [
    # User Registration & Dashboard
    path('register/user/', views.user_registration, name='user_register'),
    path('dashboard/user/', views.user_dashboard, name='user_dashboard'),
    
    # Vendor Registration (Multi-step)
    path('register/vendor/step1/', views.vendor_registration_step1, name='vendor_register_step1'),
    path('register/vendor/step2/', views.vendor_registration_step2, name='vendor_register_step2'),
    path('register/vendor/step3/', views.vendor_registration_step3, name='vendor_register_step3'),
    path('register/vendor/step4/', views.vendor_registration_step4, name='vendor_register_step4'),
    path('register/vendor/step5/', views.vendor_registration_step5, name='vendor_register_step5'),
    path('register/vendor/step6/', views.vendor_registration_step6, name='vendor_register_step6'),
    
    # Vendor Dashboard
    path('dashboard/vendor/', views.vendor_dashboard, name='vendor_dashboard'),
]
