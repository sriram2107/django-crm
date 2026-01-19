from rest_framework import viewsets
from crm.site.crmadminsite import crm_site

# --- Import Standard Views ---
from .contact_form import contact_form

# --- Import Models & Serializers ---
from crm.models import (
    SolarVendor as Vendor,  # Use alias
    SolarUser,
    # Commented out - these don't exist as separate models yet
    # State, PrimaryRole, SecondaryCapability,
    # ProductType, ServiceOffered, VendorDocument
)

from crm.serializers import (
    SolarVendorSerializer as VendorSerializer,  # Use the correct serializer
    SolarUserSerializer,
    # Commented out - these serializers don't exist yet
    # StateSerializer, 
    # PrimaryRoleSerializer, SecondaryCapabilitySerializer,
    # ProductTypeSerializer, ServiceOfferedSerializer, VendorDocumentSerializer
)

# --- Main ViewSets ---

class VendorViewSet(viewsets.ModelViewSet):
    queryset = Vendor.objects.all()
    serializer_class = VendorSerializer
    filterset_fields = ['is_verified', 'entity_type']

class SolarUserViewSet(viewsets.ModelViewSet):
    queryset = SolarUser.objects.all()
    serializer_class = SolarUserSerializer

# Commented out - VendorDocument model doesn't exist
# class VendorDocumentViewSet(viewsets.ModelViewSet):
#     queryset = VendorDocument.objects.all()
#     serializer_class = VendorDocumentSerializer

# --- Dropdown/Lookup ViewSets ---
# These are commented out because State, PrimaryRole, etc. are not separate models
# They are defined as CHOICES in solar_models.py
# You can create API endpoints that return these choices instead

# class StateViewSet(viewsets.ModelViewSet):
#     queryset = State.objects.all()
#     serializer_class = StateSerializer
#     pagination_class = None

# class RoleViewSet(viewsets.ModelViewSet):
#     queryset = PrimaryRole.objects.all()
#     serializer_class = PrimaryRoleSerializer
#     pagination_class = None

# class CapabilityViewSet(viewsets.ModelViewSet):
#     queryset = SecondaryCapability.objects.all()
#     serializer_class = SecondaryCapabilitySerializer
#     pagination_class = None

# class ProductTypeViewSet(viewsets.ModelViewSet):
#     queryset = ProductType.objects.all()
#     serializer_class = ProductTypeSerializer
#     pagination_class = None

# class ServiceViewSet(viewsets.ModelViewSet):
#     queryset = ServiceOffered.objects.all()
#     serializer_class = ServiceOfferedSerializer
#     pagination_class = None

# from .userprofile import userprofile_change
# common/views/__init__.py
# from .profile import userprofile_change  # Change '.profile' to the actual filename