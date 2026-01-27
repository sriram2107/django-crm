# crm/api_urls.py
"""
API URLs with proper grouping for Swagger documentation
"""

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenRefreshView
from .api_views import (
    SolarUserViewSet,
    VendorViewSet,
    LeadViewSet,
    QuotationViewSet,
    register_user,
    register_vendor,
    login_view,
    logout_view,
    get_choices,
    dashboard_stats,
)

# Create router and register viewsets
router = DefaultRouter()
router.register(r'users', SolarUserViewSet, basename='solaruser')
router.register(r'vendors', VendorViewSet, basename='vendor')
router.register(r'leads', LeadViewSet, basename='lead')
router.register(r'quotations', QuotationViewSet, basename='quotation')

urlpatterns = [
    # Authentication endpoints (grouped under "Authentication")
    path('auth/register/user/', register_user, name='register-user'),
    path('auth/register/vendor/', register_vendor, name='register-vendor'),
    path('auth/login/', login_view, name='login'),
    path('auth/logout/', logout_view, name='logout'),
    path('auth/refresh/', TokenRefreshView.as_view(), name='token-refresh'),
    
    # Utility endpoints (grouped under "Utilities")
    path('choices/', get_choices, name='choices'),
    path('dashboard/stats/', dashboard_stats, name='dashboard-stats'),
    
    # Router URLs (automatically grouped by ViewSet tags)
    path('', include(router.urls)),
]