from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
    TokenVerifyView
)
from .api_views import (
    SolarUserViewSet, SolarVendorViewSet, SolarLeadViewSet, SolarQuotationViewSet,
    register_user, register_vendor, get_choices, dashboard_stats
)

# Create router for ViewSets
router = DefaultRouter()
router.register(r'users', SolarUserViewSet, basename='solar-user')
router.register(r'vendors', SolarVendorViewSet, basename='solar-vendor')
router.register(r'leads', SolarLeadViewSet, basename='solar-lead')
router.register(r'quotations', SolarQuotationViewSet, basename='solar-quotation')

urlpatterns = [
    # Authentication endpoints (JWT)
    path('auth/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('auth/verify/', TokenVerifyView.as_view(), name='token_verify'),
    
    # Registration endpoints
    path('auth/register/user/', register_user, name='register-user'),
    path('auth/register/vendor/', register_vendor, name='register-vendor'),
    
    # Utility endpoints
    path('choices/', get_choices, name='api-choices'),
    path('dashboard/stats/', dashboard_stats, name='dashboard-stats'),
    
    # Include router URLs
    path('', include(router.urls)),
]

"""
API ENDPOINT DOCUMENTATION
===========================

AUTHENTICATION
--------------
POST   /api/auth/login/              - Login (get JWT tokens)
POST   /api/auth/refresh/            - Refresh access token
POST   /api/auth/verify/             - Verify token
POST   /api/auth/register/user/      - Register new solar user
POST   /api/auth/register/vendor/    - Register new vendor

USERS
-----
GET    /api/users/                   - List all users (admin) or current user
POST   /api/users/                   - Create new user
GET    /api/users/me/                - Get current user profile
GET    /api/users/{id}/              - Get specific user
PUT    /api/users/{id}/              - Update user
PATCH  /api/users/{id}/              - Partial update user
DELETE /api/users/{id}/              - Delete user
POST   /api/users/{id}/upload_bill/  - Upload electricity bill
POST   /api/users/{id}/calculate_system/ - Calculate recommended system

VENDORS
-------
GET    /api/vendors/                 - List all vendors
POST   /api/vendors/                 - Create new vendor
GET    /api/vendors/me/              - Get current vendor profile
GET    /api/vendors/search/          - Search vendors (public)
        ?state=karnataka&role=epc_installer&service=installation
GET    /api/vendors/{id}/            - Get specific vendor
PUT    /api/vendors/{id}/            - Update vendor
PATCH  /api/vendors/{id}/            - Partial update vendor
DELETE /api/vendors/{id}/            - Delete vendor
POST   /api/vendors/{id}/verify/     - Verify vendor (admin only)
POST   /api/vendors/{id}/upload_documents/ - Upload vendor documents

LEADS
-----
GET    /api/leads/                   - List all leads (filtered by user)
POST   /api/leads/                   - Create new lead
GET    /api/leads/{id}/              - Get specific lead
PUT    /api/leads/{id}/              - Update lead
PATCH  /api/leads/{id}/              - Partial update lead
DELETE /api/leads/{id}/              - Delete lead
POST   /api/leads/{id}/assign_vendor/ - Assign vendor to lead (admin)
POST   /api/leads/{id}/update_status/ - Update lead status

QUOTATIONS
----------
GET    /api/quotations/              - List all quotations (filtered by user)
POST   /api/quotations/              - Create new quotation
GET    /api/quotations/{id}/         - Get specific quotation
PUT    /api/quotations/{id}/         - Update quotation
PATCH  /api/quotations/{id}/         - Partial update quotation
DELETE /api/quotations/{id}/         - Delete quotation
POST   /api/quotations/{id}/accept/  - Accept quotation
POST   /api/quotations/{id}/reject/  - Reject quotation

UTILITIES
---------
GET    /api/choices/                 - Get all dropdown choices
GET    /api/dashboard/stats/         - Get dashboard statistics

"""

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from .solar_api_views import (
    SolarUserViewSet,
    SolarVendorViewSet,
    SolarLeadViewSet,
    SolarQuotationViewSet
)

# Create router and register viewsets
router = DefaultRouter()
router.register(r'users', SolarUserViewSet, basename='solar-user')
router.register(r'vendors', SolarVendorViewSet, basename='solar-vendor')
router.register(r'leads', SolarLeadViewSet, basename='solar-lead')
# router.register(r'quotations', SolarQuotationViewSet, basename='solar-quotation')

urlpatterns = [
    # JWT Authentication endpoints
    path('auth/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    
    # API routes
    path('', include(router.urls)),
]