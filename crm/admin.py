from django.contrib import admin
from crm.site.crmadminsite import crm_site
from crm.solar_models import (
    SolarUser, SolarVendor, SolarLead, SolarQuotation
)


# ==================== BASE ADMIN CLASS (Required by other apps) ====================

class TranslateNameModelAdmin(admin.ModelAdmin):
    """Base admin class with translation support - required by quality app"""
    pass


# ==================== SOLAR USER ADMIN ====================

@admin.register(SolarUser, site=crm_site)
class SolarUserAdmin(admin.ModelAdmin):
    list_display = [
        'id', 'full_name', 'mobile_number', 'email', 'account_type',
        'connection_type', 'state', 'recommended_system_size', 'is_active', 'created_at'
    ]
    list_filter = ['account_type', 'connection_type', 'state', 'is_active', 'created_at']
    search_fields = ['full_name', 'mobile_number', 'email', 'ca_consumer_number']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('user', 'full_name', 'mobile_number', 'email', 'account_type')
        }),
        ('Electricity Details', {
            'fields': (
                'electricity_bill', 'ca_consumer_number', 'connection_type',
                'monthly_bill_amount', 'monthly_units_consumed'
            )
        }),
        ('Location & System', {
            'fields': (
                'state', 'available_roof_area', 'recommended_system_size',
                'panels_needed', 'co2_reduced'
            )
        }),
        ('Status', {
            'fields': ('is_active', 'created_at', 'updated_at')
        }),
    )
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('user')


# ==================== SOLAR VENDOR ADMIN ====================

@admin.register(SolarVendor, site=crm_site)
class SolarVendorAdmin(admin.ModelAdmin):
    list_display = [
        'id', 'legal_entity_name', 'trade_brand_name', 'entity_type',
        'signatory_full_name', 'signatory_mobile', 'is_verified', 'is_active', 'created_at'
    ]
    list_filter = [
        'entity_type', 'is_verified', 'is_active', 'reg_state', 'op_state',
        'primary_roles', 'created_at'
    ]
    search_fields = [
        'legal_entity_name', 'trade_brand_name', 'pan_number', 'gstin',
        'signatory_full_name', 'signatory_email', 'signatory_mobile'
    ]
    readonly_fields = [
        'created_at', 'updated_at', 'verification_date',
        'signatory_mobile_verified', 'signatory_email_verified'
    ]
    
    fieldsets = (
        ('Entity Details', {
            'fields': (
                'user', 'legal_entity_name', 'trade_brand_name', 'entity_type',
                'year_of_incorporation', 'pan_number', 'gstin', 'cin_llpin'
            )
        }),
        ('Registered Address', {
            'fields': (
                'reg_address_line1', 'reg_address_line2', 'reg_city',
                'reg_district', 'reg_state', 'reg_pin_code'
            )
        }),
        ('Operating Address', {
            'fields': (
                'op_address_line1', 'op_address_line2', 'op_city',
                'op_district', 'op_state', 'op_pin_code'
            )
        }),
        ('Authorized Signatory', {
            'fields': (
                'signatory_full_name', 'signatory_designation', 'signatory_mobile',
                'signatory_mobile_verified', 'signatory_email', 'signatory_email_verified',
                'signatory_pan', 'signatory_aadhaar'
            )
        }),
        ('Capabilities & Services', {
            'fields': (
                'primary_roles', 'secondary_capabilities', 'open_access_projects',
                'products_offered', 'services_offered'
            )
        }),
        ('Service Geography', {
            'fields': (
                'states_covered', 'districts_cities_covered', 'coverage_type'
            )
        }),
        ('Certifications & Experience', {
            'fields': (
                'mnre_registration', 'electrical_contractor_license',
                'discom_empanelment', 'iso_certifications', 'oem_authorization_letters',
                'years_of_experience', 'total_installed_capacity', 'projects_completed',
                'largest_project_size', 'key_client_names'
            )
        }),
        ('Commercial & Pricing', {
            'fields': (
                'pricing_model', 'payment_terms', 'average_installation_timeline',
                'advance_percentage'
            )
        }),
        ('Bank Details', {
            'fields': (
                'bank_account_holder', 'bank_name', 'bank_branch',
                'bank_account_number', 'bank_ifsc', 'cancelled_cheque'
            )
        }),
        ('Compliance Declarations', {
            'fields': (
                'gst_compliance', 'authentic_products', 'safety_standards',
                'data_sharing_consent', 'terms_accepted'
            )
        }),
        ('Platform Integration', {
            'fields': (
                'inverter_api_available', 'monitoring_app_used', 'solar_coin_integration'
            )
        }),
        ('Status', {
            'fields': (
                'is_active', 'is_verified', 'verification_date',
                'created_at', 'updated_at'
            )
        }),
    )
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('user')


# ==================== SOLAR LEAD ADMIN ====================

@admin.register(SolarLead, site=crm_site)
class SolarLeadAdmin(admin.ModelAdmin):
    list_display = [
        'id', 'get_user_name', 'get_user_mobile', 'status', 'source',
        'priority', 'assigned_vendor', 'required_capacity', 'created_at'
    ]
    list_filter = ['status', 'source', 'priority', 'created_at']
    search_fields = [
        'solar_user__full_name', 'solar_user__mobile_number',
        'assigned_vendor__legal_entity_name', 'notes'
    ]
    readonly_fields = ['created_at', 'updated_at', 'closed_at']
    raw_id_fields = ['solar_user', 'assigned_vendor']
    
    fieldsets = (
        ('Lead Information', {
            'fields': ('solar_user', 'assigned_vendor', 'status', 'source', 'priority')
        }),
        ('Requirements', {
            'fields': ('required_capacity', 'budget_range', 'installation_timeline')
        }),
        ('Notes & Follow-up', {
            'fields': ('notes', 'next_follow_up')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at', 'closed_at')
        }),
    )
    
    def get_user_name(self, obj):
        return obj.solar_user.full_name
    get_user_name.short_description = 'Customer Name'
    
    def get_user_mobile(self, obj):
        return obj.solar_user.mobile_number
    get_user_mobile.short_description = 'Mobile'
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('solar_user', 'assigned_vendor')


# ==================== SOLAR QUOTATION ADMIN ====================

@admin.register(SolarQuotation, site=crm_site)
class SolarQuotationAdmin(admin.ModelAdmin):
    list_display = [
        'quotation_number', 'get_customer_name', 'vendor', 'system_capacity',
        'final_amount', 'status', 'valid_until', 'created_at'
    ]
    list_filter = ['status', 'created_at', 'valid_until']
    search_fields = [
        'quotation_number', 'lead__solar_user__full_name',
        'vendor__legal_entity_name', 'panel_brand', 'inverter_brand'
    ]
    readonly_fields = ['created_at', 'updated_at', 'accepted_at']
    raw_id_fields = ['lead', 'vendor']
    
    fieldsets = (
        ('Quotation Details', {
            'fields': ('quotation_number', 'lead', 'vendor', 'status', 'valid_until')
        }),
        ('System Configuration', {
            'fields': (
                'system_capacity', 'panel_brand', 'panel_wattage', 'number_of_panels',
                'inverter_brand', 'inverter_capacity'
            )
        }),
        ('Pricing', {
            'fields': (
                'total_amount', 'gst_amount', 'final_amount', 'subsidy_applicable'
            )
        }),
        ('Timeline & Warranty', {
            'fields': (
                'installation_timeline', 'panel_warranty_years', 'inverter_warranty_years'
            )
        }),
        ('Documents', {
            'fields': ('quotation_pdf',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at', 'accepted_at')
        }),
    )
    
    def get_customer_name(self, obj):
        return obj.lead.solar_user.full_name
    get_customer_name.short_description = 'Customer'
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related(
            'lead__solar_user', 'vendor'
        )
    

from django.contrib import admin
from crm.models import SolarUser, SolarVendor, SolarLead, SolarQuotation

@admin.register(SolarUser)
class SolarUserAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'account_type', 'mobile_number', 'state', 'created_at')
    list_filter = ('account_type', 'state', 'created_at')
    search_fields = ('full_name', 'mobile_number', 'email')

@admin.register(SolarVendor)
class SolarVendorAdmin(admin.ModelAdmin):
    list_display = ('legal_entity_name', 'entity_type', 'reg_state', 'is_verified')
    list_filter = ('entity_type', 'is_verified', 'gst_compliance')
    search_fields = ('legal_entity_name', 'pan_number', 'signatory_mobile')

@admin.register(SolarLead)
class SolarLeadAdmin(admin.ModelAdmin):
    list_display = ('solar_user', 'status', 'source', 'priority', 'created_at')
    list_filter = ('status', 'source', 'priority')
    search_fields = ('solar_user__full_name', 'notes')

@admin.register(SolarQuotation)
class SolarQuotationAdmin(admin.ModelAdmin):
    list_display = ('quotation_number', 'vendor', 'lead', 'final_amount', 'status')
    list_filter = ('status', 'created_at')
    search_fields = ('quotation_number', 'vendor__legal_entity_name')