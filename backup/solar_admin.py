# crm/solar_admin.py
"""
Admin interface for Solar Platform
"""

from django.contrib import admin
from .solar_models import (
    State, PrimaryRole, SecondaryCapability, ProductType,
    ServiceOffered, Certification, ComplianceDeclaration,
    SolarUser, Vendor, VendorBankDetails, VendorDocument, UserProperty
)


# ===================== INLINE ADMINS =====================

class VendorBankDetailsInline(admin.TabularInline):
    model = VendorBankDetails
    extra = 1
    fields = ['account_holder_name', 'bank_name', 'account_number', 'ifsc_code', 'is_primary', 'is_verified']
    readonly_fields = ['verified_at', 'verified_by']


class VendorDocumentInline(admin.TabularInline):
    model = VendorDocument
    extra = 1
    fields = ['document_type', 'document_name', 'document_file', 'is_verified']


class UserPropertyInline(admin.TabularInline):
    model = UserProperty
    extra = 1
    fields = ['property_name', 'city', 'state', 'roof_area', 'is_primary']


# ===================== LOOKUP TABLE ADMINS =====================

@admin.register(State)
class StateAdmin(admin.ModelAdmin):
    list_display = ['name', 'code']
    search_fields = ['name', 'code']
    ordering = ['name']


@admin.register(PrimaryRole)
class PrimaryRoleAdmin(admin.ModelAdmin):
    list_display = ['name', 'code']
    search_fields = ['name']


@admin.register(SecondaryCapability)
class SecondaryCapabilityAdmin(admin.ModelAdmin):
    list_display = ['name', 'code']
    search_fields = ['name']


@admin.register(ProductType)
class ProductTypeAdmin(admin.ModelAdmin):
    list_display = ['name', 'code']
    search_fields = ['name']


@admin.register(ServiceOffered)
class ServiceOfferedAdmin(admin.ModelAdmin):
    list_display = ['name', 'code']
    search_fields = ['name']


@admin.register(Certification)
class CertificationAdmin(admin.ModelAdmin):
    list_display = ['name', 'description']
    search_fields = ['name']


@admin.register(ComplianceDeclaration)
class ComplianceDeclarationAdmin(admin.ModelAdmin):
    list_display = ['declaration_text', 'is_required', 'order']
    list_editable = ['is_required', 'order']
    list_filter = ['is_required']


# ===================== SOLAR USER ADMIN =====================

@admin.register(SolarUser)
class SolarUserAdmin(admin.ModelAdmin):
    list_display = [
        'full_name', 'mobile_number', 'email', 'account_type',
        'connection_type', 'state', 'monthly_units_consumed',
        'recommended_system_size', 'is_verified', 'created_at'
    ]
    
    list_filter = [
        'account_type', 'connection_type', 'state',
        'is_verified', 'is_active', 'created_at'
    ]
    
    search_fields = [
        'full_name', 'mobile_number', 'email',
        'ca_consumer_number'
    ]
    
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Basic Details', {
            'fields': ('user', 'full_name', 'mobile_number', 'email', 'account_type')
        }),
        ('Electricity Bill Details', {
            'fields': ('electricity_bill', 'ca_consumer_number')
        }),
        ('Connection & Consumption', {
            'fields': (
                'connection_type', 'monthly_bill_amount',
                'monthly_units_consumed', 'state'
            )
        }),
        ('Roof & System Details', {
            'fields': (
                'available_roof_area', 'recommended_system_size',
                'panels_needed', 'co2_reduced'
            )
        }),
        ('Status', {
            'fields': ('is_active', 'is_verified')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    inlines = [UserPropertyInline]
    
    def save_model(self, request, obj, form, change):
        # Auto-calculate system size if not set
        if not obj.recommended_system_size and obj.monthly_units_consumed:
            # Simple formula: 1 kW produces ~120 units/month
            obj.recommended_system_size = round(obj.monthly_units_consumed / 120, 2)
        
        super().save_model(request, obj, form, change)


# ===================== VENDOR ADMIN =====================

@admin.register(Vendor)
class VendorAdmin(admin.ModelAdmin):
    list_display = [
        'legal_entity_name', 'trade_brand_name', 'entity_type',
        'pan_number', 'get_primary_roles', 'get_states_covered',
        'is_verified', 'created_at'
    ]
    
    list_filter = [
        'entity_type', 'primary_roles', 'states_covered',
        'is_verified', 'is_active', 'created_at'
    ]
    
    search_fields = [
        'legal_entity_name', 'trade_brand_name', 'pan_number',
        'gstin', 'signatory_name', 'signatory_email'
    ]
    
    filter_horizontal = [
        'primary_roles', 'secondary_capabilities',
        'products_to_upload', 'services_offered',
        'states_covered', 'iso_certifications',
        'compliance_declarations'
    ]
    
    readonly_fields = ['created_at', 'updated_at', 'verification_date']
    
    fieldsets = (
        ('Entity & Legal Details', {
            'fields': (
                'user', 'legal_entity_name', 'trade_brand_name',
                'entity_type', 'year_of_incorporation',
                'pan_number', 'gstin', 'cin_llpin'
            )
        }),
        ('Registered Address', {
            'fields': (
                'reg_address_line1', 'reg_address_line2',
                'reg_city', 'reg_district', 'reg_state', 'reg_pincode'
            )
        }),
        ('Operating Address', {
            'fields': (
                'op_address_line1', 'op_address_line2',
                'op_city', 'op_district', 'op_state', 'op_pincode'
            )
        }),
        ('Authorized Signatory', {
            'fields': (
                'signatory_name', 'signatory_designation',
                'signatory_mobile', 'signatory_mobile_verified',
                'signatory_email', 'signatory_email_verified',
                'signatory_pan', 'signatory_aadhaar_masked'
            )
        }),
        ('Category & Capabilities (Multiselect)', {
            'fields': (
                'primary_roles', 'secondary_capabilities',
                'open_access_projects', 'products_to_upload',
                'services_offered'
            ),
            'description': 'Use Ctrl+Click (Cmd+Click on Mac) to select multiple'
        }),
        ('Service Geography (Multiselect)', {
            'fields': (
                'states_covered', 'districts_cities_covered',
                'coverage_type'
            )
        }),
        ('Certifications & Experience', {
            'fields': (
                'mnre_registration', 'electrical_contractor_license',
                'discom_empanelment', 'iso_certifications',
                'oem_authorization_letters', 'years_of_experience',
                'total_installed_capacity', 'projects_completed',
                'largest_project_size', 'key_client_names'
            )
        }),
        ('Commercial & Pricing', {
            'fields': (
                'pricing_model', 'payment_terms',
                'average_installation_timeline', 'advance_percentage'
            )
        }),
        ('Platform Integration', {
            'fields': (
                'inverter_api_available', 'monitoring_app_used',
                'willing_to_integrate'
            ),
            'classes': ('collapse',)
        }),
        ('Compliance (Multiselect)', {
            'fields': ('compliance_declarations', 'compliance_accepted_at')
        }),
        ('Status & Verification', {
            'fields': (
                'is_active', 'is_verified', 'verification_date'
            )
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    inlines = [VendorBankDetailsInline, VendorDocumentInline]
    
    def get_primary_roles(self, obj):
        roles = obj.primary_roles.all()[:3]
        return ", ".join([r.name for r in roles])
    get_primary_roles.short_description = 'Primary Roles'
    
    def get_states_covered(self, obj):
        states = obj.states_covered.all()[:3]
        count = obj.states_covered.count()
        result = ", ".join([s.name for s in states])
        if count > 3:
            result += f" (+{count-3} more)"
        return result
    get_states_covered.short_description = 'States Covered'
    
    actions = ['mark_as_verified', 'mark_as_unverified']
    
    def mark_as_verified(self, request, queryset):
        from django.utils import timezone
        queryset.update(is_verified=True, verification_date=timezone.now())
    mark_as_verified.short_description = "Mark selected vendors as verified"
    
    def mark_as_unverified(self, request, queryset):
        queryset.update(is_verified=False, verification_date=None)
    mark_as_unverified.short_description = "Mark selected vendors as unverified"


# ===================== BANK DETAILS ADMIN =====================

@admin.register(VendorBankDetails)
class VendorBankDetailsAdmin(admin.ModelAdmin):
    list_display = [
        'vendor', 'account_holder_name', 'bank_name',
        'account_number_masked', 'ifsc_code',
        'is_primary', 'is_verified', 'created_at'
    ]
    
    list_filter = ['is_primary', 'is_verified', 'bank_name']
    
    search_fields = [
        'vendor__legal_entity_name', 'account_holder_name',
        'bank_name', 'account_number', 'ifsc_code'
    ]
    
    readonly_fields = ['verified_at', 'verified_by', 'created_at', 'updated_at']
    
    fieldsets = (
        ('Vendor', {
            'fields': ('vendor',)
        }),
        ('Bank Details', {
            'fields': (
                'account_holder_name', 'bank_name', 'branch_name',
                'account_number', 'ifsc_code'
            )
        }),
        ('Documents', {
            'fields': ('cancelled_cheque',)
        }),
        ('Verification', {
            'fields': (
                'is_verified', 'verified_at', 'verified_by', 'is_primary'
            )
        }),
    )
    
    def account_number_masked(self, obj):
        """Show masked account number for security"""
        if len(obj.account_number) > 4:
            return 'XXXX' + obj.account_number[-4:]
        return obj.account_number
    account_number_masked.short_description = 'Account Number'
    
    def save_model(self, request, obj, form, change):
        if obj.is_verified and not obj.verified_at:
            from django.utils import timezone
            obj.verified_at = timezone.now()
            obj.verified_by = request.user
        super().save_model(request, obj, form, change)
    
    actions = ['mark_as_verified']
    
    def mark_as_verified(self, request, queryset):
        from django.utils import timezone
        queryset.update(
            is_verified=True,
            verified_at=timezone.now(),
            verified_by=request.user
        )
    mark_as_verified.short_description = "Mark selected bank accounts as verified"


# ===================== VENDOR DOCUMENT ADMIN =====================

@admin.register(VendorDocument)
class VendorDocumentAdmin(admin.ModelAdmin):
    list_display = [
        'vendor', 'document_type', 'document_name',
        'is_verified', 'uploaded_at'
    ]
    
    list_filter = ['document_type', 'is_verified', 'uploaded_at']
    
    search_fields = ['vendor__legal_entity_name', 'document_name']
    
    readonly_fields = ['uploaded_at', 'verified_at']


# ===================== USER PROPERTY ADMIN =====================

@admin.register(UserProperty)
class UserPropertyAdmin(admin.ModelAdmin):
    list_display = [
        'user', 'property_name', 'city', 'state',
        'roof_area', 'connection_type', 'is_primary'
    ]
    
    list_filter = ['state', 'connection_type', 'is_primary']
    
    search_fields = ['user__full_name', 'property_name', 'city']