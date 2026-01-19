from rest_framework import serializers
from django.contrib.auth.models import User
# Ensure you are importing all your new models here
from crm.models import (
    Vendor, SolarUser, State, PrimaryRole, BankDetail,
    SecondaryCapability, ProductType, ServiceOffered,
    Certification, ComplianceDeclaration, VendorDocument
)

# --- 1. Dropdown/Lookup Serializers ---
# These are simple tables used for dropdown menus in the frontend
class StateSerializer(serializers.ModelSerializer):
    class Meta:
        model = State
        fields = ['id', 'name', 'code']

class PrimaryRoleSerializer(serializers.ModelSerializer):
    class Meta:
        model = PrimaryRole
        fields = ['id', 'name', 'code']

class SecondaryCapabilitySerializer(serializers.ModelSerializer):
    class Meta:
        model = SecondaryCapability
        fields = ['id', 'name', 'code']

class ProductTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductType
        fields = ['id', 'name', 'code']

class ServiceOfferedSerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceOffered
        fields = ['id', 'name', 'code']

class CertificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Certification
        fields = ['id', 'name', 'code']

# --- 2. Sub-Detail Serializers ---
class BankDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = BankDetail
        fields = ['id', 'bank_name', 'account_number', 'ifsc_code', 'branch_name', 'is_primary']

class VendorDocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = VendorDocument
        fields = ['id', 'document_type', 'file', 'uploaded_at', 'is_verified']

# --- 3. Main Entity Serializers ---

class VendorSerializer(serializers.ModelSerializer):
    # Nested serializers for read operations (so frontend sees names, not just IDs)
    reg_state_details = StateSerializer(source='reg_state', read_only=True)
    op_state_details = StateSerializer(source='op_state', read_only=True)
    primary_roles_details = PrimaryRoleSerializer(source='primary_roles', many=True, read_only=True)
    services_offered_details = ServiceOfferedSerializer(source='services_offered', many=True, read_only=True)
    bank_details = BankDetailSerializer(many=True, read_only=True)
    documents = VendorDocumentSerializer(many=True, read_only=True)

    class Meta:
        model = Vendor
        fields = '__all__'

class SolarUserSerializer(serializers.ModelSerializer):
    state_details = StateSerializer(source='state', read_only=True)

    class Meta:
        model = SolarUser
        fields = '__all__'