from rest_framework import serializers
from django.contrib.auth import get_user_model
from .solar_models import SolarUser, SolarVendor, SolarLead, SolarQuotation

User = get_user_model()


class UserSerializer(serializers.ModelSerializer):
    """Serializer for User model"""
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name']
        read_only_fields = ['id']


class SolarUserSerializer(serializers.ModelSerializer):
    """Serializer for SolarUser (Customer) model"""
    user_details = UserSerializer(source='user', read_only=True)
    electricity_bill = serializers.FileField(required=False, allow_null=True)
    
    class Meta:
        model = SolarUser
        fields = '__all__'
        read_only_fields = ['id', 'created_at', 'updated_at']
    
    def create(self, validated_data):
        # Handle file upload
        electricity_bill = validated_data.pop('electricity_bill', None)
        solar_user = SolarUser.objects.create(**validated_data)
        if electricity_bill:
            solar_user.electricity_bill = electricity_bill
            solar_user.save()
        return solar_user


class SolarVendorSerializer(serializers.ModelSerializer):
    """Serializer for SolarVendor model"""
    user_details = UserSerializer(source='user', read_only=True)
    cancelled_cheque = serializers.FileField(required=False, allow_null=True)
    oem_authorization_letters = serializers.FileField(required=False, allow_null=True)
    
    class Meta:
        model = SolarVendor
        fields = '__all__'
        read_only_fields = ['id', 'created_at', 'updated_at', 'is_verified', 'verification_date']
    
    def validate_pan_number(self, value):
        """Validate PAN number format"""
        if len(value) != 10:
            raise serializers.ValidationError("PAN must be 10 characters")
        return value.upper()
    
    def validate_gstin(self, value):
        """Validate GSTIN format"""
        if len(value) != 15:
            raise serializers.ValidationError("GSTIN must be 15 characters")
        return value.upper()


class SolarVendorListSerializer(serializers.ModelSerializer):
    """Lightweight serializer for vendor listing"""
    user_email = serializers.EmailField(source='user.email', read_only=True)
    
    class Meta:
        model = SolarVendor
        fields = [
            'id', 'legal_entity_name', 'trade_brand_name', 'user_email',
            'primary_roles', 'states_covered', 'years_of_experience',
            'total_installed_capacity', 'projects_completed', 'is_verified',
            'is_active', 'created_at'
        ]


class SolarLeadSerializer(serializers.ModelSerializer):
    """Serializer for SolarLead model"""
    customer_details = SolarUserSerializer(source='customer', read_only=True)
    vendor_details = SolarVendorListSerializer(source='assigned_to', read_only=True)
    
    class Meta:
        model = SolarLead
        fields = '__all__'
        read_only_fields = ['id', 'created_at', 'updated_at']
    
    def validate_estimated_capacity(self, value):
        """Ensure capacity is positive"""
        if value and value <= 0:
            raise serializers.ValidationError("Capacity must be greater than 0")
        return value


class SolarLeadListSerializer(serializers.ModelSerializer):
    """Lightweight serializer for lead listing"""
    customer_name = serializers.CharField(source='customer.user.get_full_name', read_only=True)
    vendor_name = serializers.CharField(source='assigned_to.legal_entity_name', read_only=True)
    
    class Meta:
        model = SolarLead
        fields = [
            'id', 'customer_name', 'vendor_name', 'status', 'priority',
            'estimated_capacity', 'estimated_value', 'expected_closure_date',
            'created_at', 'updated_at'
        ]


class SolarQuotationSerializer(serializers.ModelSerializer):
    """Serializer for SolarQuotation model"""
    customer_details = SolarUserSerializer(source='customer', read_only=True)
    vendor_details = SolarVendorListSerializer(source='vendor', read_only=True)
    lead_details = SolarLeadListSerializer(source='lead', read_only=True)
    
    class Meta:
        model = SolarQuotation
        fields = '__all__'
        read_only_fields = ['id', 'created_at', 'updated_at', 'sent_date', 'accepted_date']
    
    def validate(self, data):
        """Validate quotation amounts"""
        if data.get('total_amount') and data.get('subsidy_amount'):
            if data['subsidy_amount'] > data['total_amount']:
                raise serializers.ValidationError("Subsidy cannot exceed total amount")
        
        if data.get('total_amount') and data.get('net_amount'):
            expected_net = data['total_amount'] - data.get('subsidy_amount', 0)
            if abs(data['net_amount'] - expected_net) > 0.01:
                raise serializers.ValidationError("Net amount doesn't match calculation")
        
        return data


class SolarQuotationListSerializer(serializers.ModelSerializer):
    """Lightweight serializer for quotation listing"""
    customer_name = serializers.CharField(source='customer.user.get_full_name', read_only=True)
    vendor_name = serializers.CharField(source='vendor.legal_entity_name', read_only=True)
    
    class Meta:
        model = SolarQuotation
        fields = [
            'id', 'quotation_number', 'customer_name', 'vendor_name',
            'system_capacity', 'total_amount', 'net_amount', 'status',
            'validity_days', 'created_at', 'sent_date'
        ]


class QuotationStatusUpdateSerializer(serializers.Serializer):
    """Serializer for updating quotation status"""
    status = serializers.ChoiceField(choices=SolarQuotation.STATUS_CHOICES)
    notes = serializers.CharField(required=False, allow_blank=True)