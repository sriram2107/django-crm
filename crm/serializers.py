# crm/serializers.py
"""
Serializers for Solar Platform API
"""

from rest_framework import serializers
from django.contrib.auth import get_user_model
from .solar_models import SolarUser, SolarVendor, SolarLead, SolarQuotation

User = get_user_model()


# ==================== AUTHENTICATION SERIALIZERS ====================

class UserRegistrationSerializer(serializers.Serializer):
    """Serializer for user registration"""
    username = serializers.CharField(max_length=150)
    password = serializers.CharField(write_only=True, min_length=8)
    confirm_password = serializers.CharField(write_only=True, min_length=8)
    
    # SolarUser fields
    full_name = serializers.CharField(max_length=200)
    mobile_number = serializers.CharField(max_length=15)
    email = serializers.EmailField(required=False, allow_blank=True)
    account_type = serializers.ChoiceField(
        choices=['individual', 'business'],
        default='individual'
    )
    connection_type = serializers.ChoiceField(
        choices=['residential', 'commercial', 'industrial'],
        default='residential'
    )
    monthly_bill_amount = serializers.DecimalField(
        max_digits=10, decimal_places=2, required=False, allow_null=True
    )
    monthly_units_consumed = serializers.DecimalField(
        max_digits=10, decimal_places=2, required=False, allow_null=True
    )
    state = serializers.CharField(max_length=50, required=False, allow_blank=True, allow_null=True)
    
    def validate(self, data):
        # Check if passwords match
        if data.get('password') != data.get('confirm_password'):
            raise serializers.ValidationError("Passwords do not match")
        
        # Check if username already exists
        if User.objects.filter(username=data['username']).exists():
            raise serializers.ValidationError({
                'username': 'This username is already taken'
            })
        
        # Check if mobile number already exists
        if SolarUser.objects.filter(mobile_number=data['mobile_number']).exists():
            raise serializers.ValidationError({
                'mobile_number': 'This mobile number is already registered'
            })
        
        return data


class VendorRegistrationSerializer(serializers.Serializer):
    """Serializer for vendor registration - FIXED to match SolarVendor model fields"""
    username = serializers.CharField(max_length=150)
    password = serializers.CharField(write_only=True, min_length=8)
    confirm_password = serializers.CharField(write_only=True, min_length=8)
    
    # Required fields
    legal_entity_name = serializers.CharField(max_length=300)
    entity_type = serializers.ChoiceField(choices=[
        'sole_proprietorship', 'partnership', 'private_limited',
        'public_limited', 'llp', 'opc'
    ])
    
    # ✅ FIXED: Model uses signatory_full_name not signatory_name
    signatory_full_name = serializers.CharField(max_length=200)
    signatory_mobile = serializers.CharField(max_length=15)
    signatory_email = serializers.EmailField()
    
    # Optional fields - Step 1 (Entity Details)
    trade_brand_name = serializers.CharField(max_length=300, required=False, allow_blank=True)
    year_of_incorporation = serializers.IntegerField(required=False, allow_null=True)
    gstin = serializers.CharField(max_length=15, required=False, allow_blank=True)
    pan_number = serializers.CharField(max_length=10, required=False, allow_blank=True)
    
    # ✅ FIXED: Registered Address fields - Model uses reg_* prefix
    reg_address_line1 = serializers.CharField(max_length=300, required=False, allow_blank=True)
    reg_address_line2 = serializers.CharField(max_length=300, required=False, allow_blank=True)
    reg_city = serializers.CharField(max_length=100, required=False, allow_blank=True)
    reg_district = serializers.CharField(max_length=100, required=False, allow_blank=True)
    reg_state = serializers.CharField(max_length=50, required=False, allow_blank=True)
    reg_pin_code = serializers.CharField(max_length=6, required=False, allow_blank=True)
    
    # ✅ FIXED: Operating Address fields - Model uses op_* prefix
    op_address_line1 = serializers.CharField(max_length=300, required=False, allow_blank=True)
    op_address_line2 = serializers.CharField(max_length=300, required=False, allow_blank=True)
    op_city = serializers.CharField(max_length=100, required=False, allow_blank=True)
    op_district = serializers.CharField(max_length=100, required=False, allow_blank=True)
    op_state = serializers.CharField(max_length=50, required=False, allow_blank=True)
    op_pin_code = serializers.CharField(max_length=6, required=False, allow_blank=True)
    
    # Optional fields - Step 2 (Signatory)
    signatory_designation = serializers.CharField(max_length=100, required=False, allow_blank=True)
    signatory_pan = serializers.CharField(max_length=10, required=False, allow_blank=True)
    
    # Optional fields - Step 3 (Business Details)
    primary_roles = serializers.CharField(required=False, allow_blank=True)
    secondary_capabilities = serializers.CharField(required=False, allow_blank=True)
    products_offered = serializers.CharField(required=False, allow_blank=True)
    services_offered = serializers.CharField(required=False, allow_blank=True)
    states_covered = serializers.CharField(required=False, allow_blank=True)
    districts_cities_covered = serializers.CharField(required=False, allow_blank=True)
    coverage_type = serializers.ChoiceField(
        choices=['urban_only', 'rural_only', 'both'],
        default='both',
        required=False
    )
    
    # Optional fields - Step 4 (Experience)
    mnre_registration = serializers.CharField(max_length=100, required=False, allow_blank=True)
    electrical_contractor_license = serializers.CharField(max_length=100, required=False, allow_blank=True)
    years_of_experience = serializers.IntegerField(required=False, allow_null=True)
    total_installed_capacity = serializers.DecimalField(
        max_digits=10, decimal_places=2, required=False, allow_null=True
    )
    projects_completed = serializers.IntegerField(required=False, allow_null=True)
    
    # Optional fields - Step 5 (Commercial)
    pricing_model = serializers.CharField(max_length=30, required=False, allow_blank=True)
    payment_terms = serializers.CharField(max_length=30, required=False, allow_blank=True)
    
    # Optional fields - Step 6 (Banking)
    bank_account_holder = serializers.CharField(max_length=200, required=False, allow_blank=True)
    bank_name = serializers.CharField(max_length=200, required=False, allow_blank=True)
    bank_account_number = serializers.CharField(max_length=30, required=False, allow_blank=True)
    bank_ifsc = serializers.CharField(max_length=11, required=False, allow_blank=True)
    
    # Compliance fields
    gst_compliance = serializers.BooleanField(default=False)
    authentic_products = serializers.BooleanField(default=False)
    safety_standards = serializers.BooleanField(default=False)
    data_sharing_consent = serializers.BooleanField(default=False)
    terms_accepted = serializers.BooleanField(default=False)
    
    def validate(self, data):
        # Check if passwords match
        if data.get('password') != data.get('confirm_password'):
            raise serializers.ValidationError("Passwords do not match")
        
        # Check if username already exists
        if User.objects.filter(username=data['username']).exists():
            raise serializers.ValidationError({
                'username': 'This username is already taken'
            })
        
        # Check if mobile number already exists
        if SolarVendor.objects.filter(signatory_mobile=data['signatory_mobile']).exists():
            raise serializers.ValidationError({
                'signatory_mobile': 'This mobile number is already registered'
            })
        
        # Check if email already exists
        if SolarVendor.objects.filter(signatory_email=data['signatory_email']).exists():
            raise serializers.ValidationError({
                'signatory_email': 'This email is already registered'
            })
        
        return data


class LoginSerializer(serializers.Serializer):
    """Serializer for user login"""
    username = serializers.CharField(max_length=150)
    password = serializers.CharField(write_only=True)


# ==================== MODEL SERIALIZERS ====================

class SolarUserSerializer(serializers.ModelSerializer):
    """Serializer for SolarUser model"""
    username = serializers.CharField(source='user.username', read_only=True)
    email = serializers.EmailField(source='user.email', read_only=True)
    
    class Meta:
        model = SolarUser
        fields = '__all__'
        read_only_fields = ['user', 'created_at', 'updated_at']


class SolarVendorSerializer(serializers.ModelSerializer):
    """Serializer for SolarVendor model"""
    username = serializers.CharField(source='user.username', read_only=True)
    
    class Meta:
        model = SolarVendor
        fields = '__all__'
        read_only_fields = ['user', 'created_at', 'updated_at', 'is_verified', 'verification_date']


class SolarLeadSerializer(serializers.ModelSerializer):
    """Serializer for SolarLead model"""
    user_name = serializers.CharField(source='solar_user.full_name', read_only=True)
    vendor_name = serializers.CharField(source='assigned_vendor.legal_entity_name', read_only=True)
    
    class Meta:
        model = SolarLead
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']


class SolarQuotationSerializer(serializers.ModelSerializer):
    """Serializer for SolarQuotation model"""
    vendor_name = serializers.CharField(source='vendor.legal_entity_name', read_only=True)
    lead_user = serializers.CharField(source='lead.solar_user.full_name', read_only=True)
    
    class Meta:
        model = SolarQuotation
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at', 'quotation_number']
    
    def create(self, validated_data):
        # Auto-generate quotation number
        import uuid
        validated_data['quotation_number'] = f"QT-{uuid.uuid4().hex[:8].upper()}"
        return super().create(validated_data)