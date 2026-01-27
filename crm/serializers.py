from rest_framework import serializers
from django.contrib.auth import get_user_model
from .solar_models import (
    SolarUser, SolarVendor, SolarLead, SolarQuotation,
    ACCOUNT_TYPE_CHOICES, ENTITY_TYPE_CHOICES, CONNECTION_TYPE_CHOICES,
    PRIMARY_ROLE_CHOICES, SECONDARY_CAPABILITY_CHOICES, PRODUCT_CHOICES,
    SERVICE_CHOICES, INDIAN_STATES, COVERAGE_TYPE_CHOICES,
    PRICING_MODEL_CHOICES, PAYMENT_TERMS_CHOICES
)

User = get_user_model()


# ==================== USER SERIALIZERS ====================

class UserRegistrationSerializer(serializers.ModelSerializer):
    """Serializer for user registration"""
    password = serializers.CharField(write_only=True, min_length=8)
    confirm_password = serializers.CharField(write_only=True)
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'confirm_password', 'first_name', 'last_name']
        
    def validate(self, data):
        if data['password'] != data['confirm_password']:
            raise serializers.ValidationError({"password": "Passwords do not match"})
        return data
    
    def create(self, validated_data):
        validated_data.pop('confirm_password')
        user = User.objects.create_user(**validated_data)
        return user


class SolarUserSerializer(serializers.ModelSerializer):
    """Serializer for Solar User profile"""
    username = serializers.CharField(source='user.username', read_only=True)
    email = serializers.EmailField(required=False, allow_blank=True)
    
    class Meta:
        model = SolarUser
        fields = [
            'id', 'user', 'username', 'full_name', 'mobile_number', 'email',
            'account_type', 'electricity_bill', 'ca_consumer_number',
            'connection_type', 'monthly_bill_amount', 'monthly_units_consumed',
            'state', 'available_roof_area', 'recommended_system_size',
            'panels_needed', 'co2_reduced', 'created_at', 'updated_at', 'is_active'
        ]
        read_only_fields = ['id', 'user', 'username', 'created_at', 'updated_at']
        
    def validate_mobile_number(self, value):
        """Validate mobile number format"""
        if not value.isdigit() or len(value) != 10:
            raise serializers.ValidationError("Mobile number must be 10 digits")
        return value
    
    def validate_ca_consumer_number(self, value):
        """Validate CA/Consumer number"""
        if value and len(value) < 5:
            raise serializers.ValidationError("CA/Consumer number must be at least 5 characters")
        return value


class SolarUserCreateSerializer(serializers.Serializer):
    """Combined serializer for creating user and solar profile"""
    # User fields
    username = serializers.CharField(max_length=150)
    password = serializers.CharField(write_only=True, min_length=8)
    confirm_password = serializers.CharField(write_only=True)
    
    # Solar user fields
    full_name = serializers.CharField(max_length=200)
    mobile_number = serializers.CharField(max_length=15)
    email = serializers.EmailField(required=False, allow_blank=True)
    account_type = serializers.ChoiceField(choices=ACCOUNT_TYPE_CHOICES)
    connection_type = serializers.ChoiceField(choices=CONNECTION_TYPE_CHOICES, default='residential')
    monthly_bill_amount = serializers.DecimalField(max_digits=10, decimal_places=2, required=False)
    monthly_units_consumed = serializers.DecimalField(max_digits=10, decimal_places=2, required=False)
    state = serializers.ChoiceField(choices=INDIAN_STATES, required=False)
    
    def validate(self, data):
        if data['password'] != data['confirm_password']:
            raise serializers.ValidationError({"password": "Passwords do not match"})
        
        if User.objects.filter(username=data['username']).exists():
            raise serializers.ValidationError({"username": "Username already exists"})
            
        return data
    
    def create(self, validated_data):
        validated_data.pop('confirm_password')
        password = validated_data.pop('password')
        username = validated_data.pop('username')
        
        # Create user
        user = User.objects.create_user(username=username, password=password)
        
        # Create solar profile
        solar_user = SolarUser.objects.create(user=user, **validated_data)
        
        return solar_user


# ==================== VENDOR SERIALIZERS ====================

class SolarVendorSerializer(serializers.ModelSerializer):
    """Serializer for Solar Vendor profile"""
    username = serializers.CharField(source='user.username', read_only=True)
    
    # Display choices as readable text
    primary_roles_display = serializers.SerializerMethodField()
    secondary_capabilities_display = serializers.SerializerMethodField()
    products_offered_display = serializers.SerializerMethodField()
    services_offered_display = serializers.SerializerMethodField()
    states_covered_display = serializers.SerializerMethodField()
    
    class Meta:
        model = SolarVendor
        fields = '__all__'
        read_only_fields = ['id', 'user', 'username', 'created_at', 'updated_at', 
                           'is_verified', 'verification_date', 
                           'signatory_mobile_verified', 'signatory_email_verified']
    
    def get_primary_roles_display(self, obj):
        """Get readable names for primary roles"""
        if not obj.primary_roles:
            return []
        roles_dict = dict(PRIMARY_ROLE_CHOICES)
        return [roles_dict.get(role, role) for role in obj.primary_roles]
    
    def get_secondary_capabilities_display(self, obj):
        """Get readable names for secondary capabilities"""
        if not obj.secondary_capabilities:
            return []
        caps_dict = dict(SECONDARY_CAPABILITY_CHOICES)
        return [caps_dict.get(cap, cap) for cap in obj.secondary_capabilities]
    
    def get_products_offered_display(self, obj):
        """Get readable names for products"""
        if not obj.products_offered:
            return []
        products_dict = dict(PRODUCT_CHOICES)
        return [products_dict.get(prod, prod) for prod in obj.products_offered]
    
    def get_services_offered_display(self, obj):
        """Get readable names for services"""
        if not obj.services_offered:
            return []
        services_dict = dict(SERVICE_CHOICES)
        return [services_dict.get(svc, svc) for svc in obj.services_offered]
    
    def get_states_covered_display(self, obj):
        """Get readable names for states"""
        if not obj.states_covered:
            return []
        states_dict = dict(INDIAN_STATES)
        return [states_dict.get(state, state) for state in obj.states_covered]
    
    def validate_pan_number(self, value):
        """Validate PAN number format"""
        import re
        if not re.match(r'^[A-Z]{5}[0-9]{4}[A-Z]{1}$', value):
            raise serializers.ValidationError("Invalid PAN format. Format should be: ABCDE1234F")
        return value.upper()
    
    def validate_gstin(self, value):
        """Validate GSTIN format"""
        import re
        if value and not re.match(r'^[0-9]{2}[A-Z]{5}[0-9]{4}[A-Z]{1}[1-9A-Z]{1}Z[0-9A-Z]{1}$', value):
            raise serializers.ValidationError("Invalid GSTIN format")
        return value.upper() if value else value
    
    def validate_reg_pin_code(self, value):
        """Validate PIN code"""
        if not value.isdigit() or len(value) != 6:
            raise serializers.ValidationError("PIN code must be 6 digits")
        return value
    
    def validate_op_pin_code(self, value):
        """Validate PIN code"""
        if not value.isdigit() or len(value) != 6:
            raise serializers.ValidationError("PIN code must be 6 digits")
        return value
    
    def validate(self, data):
        """Validate compliance declarations"""
        if not all([
            data.get('gst_compliance'),
            data.get('authentic_products'),
            data.get('safety_standards'),
            data.get('data_sharing_consent'),
            data.get('terms_accepted')
        ]):
            raise serializers.ValidationError(
                "All compliance declarations must be accepted"
            )
        return data


class VendorRegistrationSerializer(serializers.Serializer):
    """
    Combined serializer for creating user and vendor profile.
    Renamed from SolarVendorCreateSerializer to match api_views import.
    """
    # User fields
    username = serializers.CharField(max_length=150)
    password = serializers.CharField(write_only=True, min_length=8)
    confirm_password = serializers.CharField(write_only=True)
    email = serializers.EmailField()
    
    # Vendor basic fields
    legal_entity_name = serializers.CharField(max_length=300)
    trade_brand_name = serializers.CharField(max_length=300, required=False, allow_blank=True)
    entity_type = serializers.ChoiceField(choices=ENTITY_TYPE_CHOICES)
    pan_number = serializers.CharField(max_length=10)
    
    # Registered address
    reg_address_line1 = serializers.CharField(max_length=300)
    reg_city = serializers.CharField(max_length=100)
    reg_state = serializers.ChoiceField(choices=INDIAN_STATES)
    reg_pin_code = serializers.CharField(max_length=6)
    
    # Operating address
    op_address_line1 = serializers.CharField(max_length=300)
    op_city = serializers.CharField(max_length=100)
    op_state = serializers.ChoiceField(choices=INDIAN_STATES)
    op_pin_code = serializers.CharField(max_length=6)
    
    # Signatory
    signatory_full_name = serializers.CharField(max_length=200)
    signatory_designation = serializers.CharField(max_length=100)
    signatory_mobile = serializers.CharField(max_length=15)
    signatory_email = serializers.EmailField()
    
    # Multi-select fields
    primary_roles = serializers.MultipleChoiceField(choices=PRIMARY_ROLE_CHOICES)
    states_covered = serializers.MultipleChoiceField(choices=INDIAN_STATES)
    
    # Compliance
    gst_compliance = serializers.BooleanField()
    authentic_products = serializers.BooleanField()
    safety_standards = serializers.BooleanField()
    data_sharing_consent = serializers.BooleanField()
    terms_accepted = serializers.BooleanField()
    
    def validate(self, data):
        if data['password'] != data['confirm_password']:
            raise serializers.ValidationError({"password": "Passwords do not match"})
        
        if User.objects.filter(username=data['username']).exists():
            raise serializers.ValidationError({"username": "Username already exists"})
        
        if not all([
            data.get('gst_compliance'),
            data.get('authentic_products'),
            data.get('safety_standards'),
            data.get('data_sharing_consent'),
            data.get('terms_accepted')
        ]):
            raise serializers.ValidationError("All compliance declarations must be accepted")
            
        return data
    
    def create(self, validated_data):
        validated_data.pop('confirm_password')
        password = validated_data.pop('password')
        username = validated_data.pop('username')
        email = validated_data.pop('email')
        
        # Create user
        user = User.objects.create_user(username=username, email=email, password=password)
        
        # Create vendor profile
        vendor = SolarVendor.objects.create(user=user, **validated_data)
        
        return vendor


# ==================== LEAD SERIALIZERS ====================

class SolarLeadSerializer(serializers.ModelSerializer):
    """Serializer for Solar Leads"""
    user_full_name = serializers.CharField(source='solar_user.full_name', read_only=True)
    user_mobile = serializers.CharField(source='solar_user.mobile_number', read_only=True)
    vendor_name = serializers.CharField(source='assigned_vendor.legal_entity_name', read_only=True, allow_null=True)
    
    class Meta:
        model = SolarLead
        fields = '__all__'
        read_only_fields = ['id', 'created_at', 'updated_at', 'closed_at']


class SolarLeadCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating leads"""
    
    class Meta:
        model = SolarLead
        fields = [
            'solar_user', 'status', 'source', 'priority',
            'required_capacity', 'budget_range', 'installation_timeline', 'notes'
        ]


# ==================== QUOTATION SERIALIZERS ====================

class SolarQuotationSerializer(serializers.ModelSerializer):
    """Serializer for Solar Quotations"""
    vendor_name = serializers.CharField(source='vendor.legal_entity_name', read_only=True)
    lead_customer = serializers.CharField(source='lead.solar_user.full_name', read_only=True)
    
    class Meta:
        model = SolarQuotation
        fields = '__all__'
        read_only_fields = ['id', 'created_at', 'updated_at', 'accepted_at']
    
    def validate_quotation_number(self, value):
        """Ensure unique quotation number"""
        if SolarQuotation.objects.filter(quotation_number=value).exists():
            raise serializers.ValidationError("Quotation number already exists")
        return value
    
    def validate(self, data):
        """Validate quotation amounts"""
        if data['final_amount'] != (data['total_amount'] + data['gst_amount']):
            raise serializers.ValidationError(
                "Final amount must equal total amount + GST amount"
            )
        return data


# ==================== CHOICE SERIALIZERS (for frontend dropdowns) ====================

class ChoicesSerializer(serializers.Serializer):
    """Serializer to return all choice options for frontend"""
    
    def to_representation(self, instance):
        return {
            'account_types': [{'value': k, 'label': v} for k, v in ACCOUNT_TYPE_CHOICES],
            'entity_types': [{'value': k, 'label': v} for k, v in ENTITY_TYPE_CHOICES],
            'connection_types': [{'value': k, 'label': v} for k, v in CONNECTION_TYPE_CHOICES],
            'primary_roles': [{'value': k, 'label': v} for k, v in PRIMARY_ROLE_CHOICES],
            'secondary_capabilities': [{'value': k, 'label': v} for k, v in SECONDARY_CAPABILITY_CHOICES],
            'products': [{'value': k, 'label': v} for k, v in PRODUCT_CHOICES],
            'services': [{'value': k, 'label': v} for k, v in SERVICE_CHOICES],
            'indian_states': [{'value': k, 'label': v} for k, v in INDIAN_STATES],
            'coverage_types': [{'value': k, 'label': v} for k, v in COVERAGE_TYPE_CHOICES],
            'pricing_models': [{'value': k, 'label': v} for k, v in PRICING_MODEL_CHOICES],
            'payment_terms': [{'value': k, 'label': v} for k, v in PAYMENT_TERMS_CHOICES],
        }