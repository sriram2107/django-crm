# from rest_framework import viewsets
# from crm.models import (
#     Vendor, SolarUser, State, PrimaryRole, SecondaryCapability,
#     ProductType, ServiceOffered, VendorDocument
# )
# from crm.serializers import (
#     VendorSerializer, SolarUserSerializer, StateSerializer, 
#     PrimaryRoleSerializer, SecondaryCapabilitySerializer,
#     ProductTypeSerializer, ServiceOfferedSerializer, VendorDocumentSerializer
# )

# # --- Main ViewSets ---

# class VendorViewSet(viewsets.ModelViewSet):
#     queryset = Vendor.objects.all()
#     serializer_class = VendorSerializer
#     filterset_fields = ['is_verified', 'entity_type'] # Allows ?is_verified=true

# class SolarUserViewSet(viewsets.ModelViewSet):
#     queryset = SolarUser.objects.all()
#     serializer_class = SolarUserSerializer

# class VendorDocumentViewSet(viewsets.ModelViewSet):
#     queryset = VendorDocument.objects.all()
#     serializer_class = VendorDocumentSerializer

# # --- Dropdown/Lookup ViewSets ---
# # Frontend calls these to populate select boxes

# class StateViewSet(viewsets.ModelViewSet):
#     queryset = State.objects.all()
#     serializer_class = StateSerializer
#     pagination_class = None  # Dropdowns usually don't need pagination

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

# crm/views/__init__.py

# This restores access to the contact form and other standard views
# from .contact_form import contact_form

# crm/views/__init__.py

# Import standard CRM views here as needed.
# Based on your logs, we know 'contact_form' is used by the main urls.
from .contact_form import contact_form