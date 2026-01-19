# crm/api_urls.py
"""
API URLs for Solar Platform
"""

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenRefreshView

from crm.api_views import (
    # Auth
    user_register, vendor_register, login_view,
    # Lookup data
    get_states, get_primary_roles, get_secondary_capabilities,
    get_product_types, get_services_offered, get_certifications,
    get_compliance_declarations,
    # ViewSets
    SolarUserViewSet, VendorViewSet, VendorBankDetailsViewSet
)

# Router for ViewSets
router = DefaultRouter()
router.register(r'users', SolarUserViewSet, basename='solaruser')
router.register(r'vendors', VendorViewSet, basename='vendor')
router.register(r'bank-details', VendorBankDetailsViewSet, basename='bankdetails')

urlpatterns = [
    # ===== AUTHENTICATION =====
    path('register/user/', user_register, name='api-user-register'),
    path('register/vendor/', vendor_register, name='api-vendor-register'),
    path('login/', login_view, name='api-login'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token-refresh'),
    
    # ===== LOOKUP DATA (for dropdown/multiselect) =====
    path('lookup/states/', get_states, name='api-states'),
    path('lookup/roles/', get_primary_roles, name='api-roles'),
    path('lookup/capabilities/', get_secondary_capabilities, name='api-capabilities'),
    path('lookup/products/', get_product_types, name='api-products'),
    path('lookup/services/', get_services_offered, name='api-services'),
    path('lookup/certifications/', get_certifications, name='api-certifications'),
    path('lookup/compliance/', get_compliance_declarations, name='api-compliance'),
    
    # ===== VIEWSETS (CRUD operations) =====
    path('', include(router.urls)),
]