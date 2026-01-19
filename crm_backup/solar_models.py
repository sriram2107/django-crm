# crm/solar_models.py
"""
Solar Platform Database Models
Complete implementation for Users and Vendors with multiselect fields
"""

from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils import timezone


# ===================== CHOICE/LOOKUP TABLES (For Multiselect) =====================

class State(models.Model):
    """Indian States - for multiselect"""
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=10, blank=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return self.name


class PrimaryRole(models.Model):
    """Vendor Primary Roles - multiselect"""
    ROLE_CHOICES = [
        ('oem', 'OEM / Manufacturer'),
        ('distributor', 'Authorized Distributor'),
        ('epc', 'EPC / Installer'),
        ('service', 'Service Provider (O&M / AMC)'),
        ('consultant', 'Consultant'),
        ('financier', 'Financier'),
        ('insurance', 'Insurance Partner'),
    ]
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=20, choices=ROLE_CHOICES)
    
    def __str__(self):
        return self.name


class SecondaryCapability(models.Model):
    """Secondary capabilities - multiselect"""
    CAPABILITY_CHOICES = [
        ('residential', 'Residential (≤10 kW)'),
        ('commercial', 'Commercial (10–100 kW)'),
        ('industrial', 'Industrial (100 kW+)'),
        ('ground', 'Ground-mounted'),
        ('rooftop', 'Rooftop'),
    ]
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=20, choices=CAPABILITY_CHOICES)
    
    def __str__(self):
        return self.name


class ProductType(models.Model):
    """Products vendors can upload - multiselect"""
    PRODUCT_CHOICES = [
        ('panels', 'Solar Panels'),
        ('inverters', 'Inverters'),
        ('batteries', 'Batteries'),
        ('mounting', 'Mounting Structures'),
        ('complete', 'Complete Systems'),
        ('ev_chargers', 'EV Chargers'),
        ('bos', 'BOS Components'),
    ]
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=20, choices=PRODUCT_CHOICES)
    
    def __str__(self):
        return self.name


class ServiceOffered(models.Model):
    """Services vendors offer - multiselect"""
    SERVICE_CHOICES = [
        ('installation', 'Installation'),
        ('amc', 'AMC / O&M'),
        ('net_metering', 'Net Metering Support'),
        ('discom', 'DISCOM Approvals'),
        ('structural', 'Structural Audit'),
        ('monitoring', 'Monitoring'),
    ]
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=20, choices=SERVICE_CHOICES)
    
    def __str__(self):
        return self.name


class Certification(models.Model):
    """ISO and other certifications - multiselect"""
    name = models.CharField(max_length=200, unique=True)
    description = models.TextField(blank=True)
    
    def __str__(self):
        return self.name


class ComplianceDeclaration(models.Model):
    """Compliance declarations - multiselect checkbox"""
    declaration_text = models.TextField()
    is_required = models.BooleanField(default=True)
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['order']
    
    def __str__(self):
        return self.declaration_text[:50]


# ===================== MAIN USER TABLE =====================

class SolarUser(models.Model):
    """
    Main User/Customer table
    Users who want to install solar panels
    """
    # Link to Django auth user
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='solar_profile')
    
    # Basic Details
    full_name = models.CharField(max_length=200)
    mobile_number = models.CharField(max_length=15)
    email = models.EmailField(blank=True, null=True)
    
    # Account Type
    ACCOUNT_TYPE_CHOICES = [
        ('individual', 'Individual'),
        ('business', 'Business'),
    ]
    account_type = models.CharField(max_length=20, choices=ACCOUNT_TYPE_CHOICES)
    
    # Electricity Bill Upload
    electricity_bill = models.FileField(upload_to='bills/', blank=True, null=True)
    ca_consumer_number = models.CharField(max_length=50, blank=True)
    
    # Connection Details
    CONNECTION_TYPE_CHOICES = [
        ('residential', 'Residential'),
        ('commercial', 'Commercial'),
    ]
    connection_type = models.CharField(max_length=20, choices=CONNECTION_TYPE_CHOICES, blank=True)
    
    # Monthly Details
    monthly_bill_amount = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    monthly_units_consumed = models.IntegerField(null=True, blank=True, help_text='in kWh')
    
    # Location (multiselect possible - user might have multiple properties)
    state = models.ForeignKey(State, on_delete=models.SET_NULL, null=True, blank=True)
    
    # Roof Details
    available_roof_area = models.IntegerField(null=True, blank=True, help_text='in sq. ft')
    
    # System Recommendations (Auto-calculated or manually entered)
    recommended_system_size = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, help_text='in kW')
    panels_needed = models.IntegerField(null=True, blank=True)
    co2_reduced = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, help_text='in tons/year')
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    # Status
    is_active = models.BooleanField(default=True)
    is_verified = models.BooleanField(default=False)
    
    class Meta:
        db_table = 'solar_user'
        verbose_name = 'Solar User'
        verbose_name_plural = 'Solar Users'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.full_name} - {self.mobile_number}"


# ===================== MAIN VENDOR TABLE =====================

class Vendor(models.Model):
    """
    Main Vendor table
    Companies/individuals providing solar products/services
    """
    # Link to Django auth user
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='vendor_profile')
    
    # ============= ENTITY & LEGAL DETAILS =============
    legal_entity_name = models.CharField(max_length=300)
    trade_brand_name = models.CharField(max_length=300, blank=True)
    
    ENTITY_TYPE_CHOICES = [
        ('proprietorship', 'Proprietorship'),
        ('partnership', 'Partnership'),
        ('llp', 'LLP'),
        ('private_limited', 'Private Limited'),
        ('public_limited', 'Public Limited'),
        ('section_8', 'Section 8 Company'),
    ]
    entity_type = models.CharField(max_length=50, choices=ENTITY_TYPE_CHOICES)
    year_of_incorporation = models.IntegerField(
        null=True, 
        blank=True,
        validators=[MinValueValidator(1900), MaxValueValidator(2100)]
    )
    
    pan_number = models.CharField(max_length=10, unique=True)
    gstin = models.CharField(max_length=15, blank=True)
    cin_llpin = models.CharField(max_length=21, blank=True, help_text='CIN / LLPIN')
    
    # ============= REGISTERED ADDRESS =============
    reg_address_line1 = models.CharField(max_length=300)
    reg_address_line2 = models.CharField(max_length=300, blank=True)
    reg_city = models.CharField(max_length=100)
    reg_district = models.CharField(max_length=100, blank=True)
    reg_state = models.ForeignKey(State, on_delete=models.PROTECT, related_name='vendors_registered')
    reg_pincode = models.CharField(max_length=6)
    
    # ============= OPERATING ADDRESS =============
    op_address_line1 = models.CharField(max_length=300)
    op_address_line2 = models.CharField(max_length=300, blank=True)
    op_city = models.CharField(max_length=100)
    op_district = models.CharField(max_length=100, blank=True)
    op_state = models.ForeignKey(State, on_delete=models.PROTECT, related_name='vendors_operating')
    op_pincode = models.CharField(max_length=6)
    
    # ============= AUTHORIZED SIGNATORY =============
    signatory_name = models.CharField(max_length=200)
    signatory_designation = models.CharField(max_length=100)
    signatory_mobile = models.CharField(max_length=15)
    signatory_mobile_verified = models.BooleanField(default=False)
    signatory_email = models.EmailField()
    signatory_email_verified = models.BooleanField(default=False)
    signatory_pan = models.CharField(max_length=10, blank=True)
    signatory_aadhaar_masked = models.CharField(max_length=12, blank=True, help_text='Masked Aadhaar')
    
    # ============= CATEGORY & CAPABILITIES (MULTISELECT) =============
    primary_roles = models.ManyToManyField(
        PrimaryRole,
        related_name='vendors',
        help_text='Multi-select: OEM, Distributor, EPC, etc.'
    )
    
    secondary_capabilities = models.ManyToManyField(
        SecondaryCapability,
        blank=True,
        related_name='vendors',
        help_text='Multi-select: Residential, Commercial, etc.'
    )
    
    open_access_projects = models.BooleanField(default=False)
    
    products_to_upload = models.ManyToManyField(
        ProductType,
        blank=True,
        related_name='vendors',
        help_text='Multi-select: Panels, Inverters, etc.'
    )
    
    services_offered = models.ManyToManyField(
        ServiceOffered,
        blank=True,
        related_name='vendors',
        help_text='Multi-select: Installation, AMC, etc.'
    )
    
    # ============= SERVICE GEOGRAPHY (MULTISELECT) =============
    states_covered = models.ManyToManyField(
        State,
        related_name='vendors_servicing',
        help_text='Multi-select states where vendor operates'
    )
    
    districts_cities_covered = models.TextField(
        blank=True,
        help_text='Comma-separated list of districts/cities'
    )
    
    COVERAGE_TYPE_CHOICES = [
        ('urban', 'Urban only'),
        ('rural', 'Rural only'),
        ('both', 'Both'),
    ]
    coverage_type = models.CharField(max_length=20, choices=COVERAGE_TYPE_CHOICES, blank=True)
    
    # ============= CERTIFICATIONS & EXPERIENCE =============
    mnre_registration = models.CharField(max_length=100, blank=True)
    electrical_contractor_license = models.CharField(max_length=100, blank=True)
    discom_empanelment = models.CharField(max_length=200, blank=True)
    
    iso_certifications = models.ManyToManyField(
        Certification,
        blank=True,
        related_name='vendors'
    )
    
    oem_authorization_letters = models.FileField(upload_to='vendor_docs/oem/', blank=True, null=True)
    
    # Experience
    years_of_experience = models.IntegerField(
        null=True,
        blank=True,
        validators=[MinValueValidator(0), MaxValueValidator(100)]
    )
    total_installed_capacity = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        help_text='in MW'
    )
    projects_completed = models.IntegerField(null=True, blank=True)
    largest_project_size = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        help_text='in MW'
    )
    key_client_names = models.TextField(blank=True, help_text='Comma-separated')
    
    # ============= COMMERCIAL & PRICING =============
    PRICING_MODEL_CHOICES = [
        ('fixed', 'Fixed Price'),
        ('location', 'Location-Based'),
        ('system_size', 'System Size-Based'),
    ]
    pricing_model = models.CharField(max_length=20, choices=PRICING_MODEL_CHOICES, blank=True)
    
    PAYMENT_TERMS_CHOICES = [
        ('100_advance', '100% Advance'),
        ('50_50', '50% Advance + 50% on Delivery'),
        ('milestone', 'Milestone-based'),
        ('post_installation', 'Post-installation'),
    ]
    payment_terms = models.CharField(max_length=30, choices=PAYMENT_TERMS_CHOICES, blank=True)
    
    average_installation_timeline = models.IntegerField(
        null=True,
        blank=True,
        help_text='in days'
    )
    advance_percentage = models.IntegerField(
        null=True,
        blank=True,
        validators=[MinValueValidator(0), MaxValueValidator(100)]
    )
    
    # ============= PLATFORM INTEGRATION =============
    inverter_api_available = models.BooleanField(default=False)
    monitoring_app_used = models.CharField(max_length=100, blank=True)
    willing_to_integrate = models.BooleanField(default=False)
    
    # ============= COMPLIANCE (MULTISELECT CHECKBOXES) =============
    compliance_declarations = models.ManyToManyField(
        ComplianceDeclaration,
        blank=True,
        related_name='vendors_complied'
    )
    compliance_accepted_at = models.DateTimeField(null=True, blank=True)
    
    # ============= STATUS & TIMESTAMPS =============
    is_active = models.BooleanField(default=True)
    is_verified = models.BooleanField(default=False)
    verification_date = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'vendor'
        verbose_name = 'Vendor'
        verbose_name_plural = 'Vendors'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.legal_entity_name} ({self.pan_number})"
    
    def get_primary_roles_list(self):
        return list(self.primary_roles.values_list('name', flat=True))
    
    def get_states_covered_list(self):
        return list(self.states_covered.values_list('name', flat=True))


# ===================== BANK DETAILS - SEPARATE TABLE =====================

class VendorBankDetails(models.Model):
    """
    Separate table for vendor bank details
    One vendor can have multiple bank accounts
    """
    vendor = models.ForeignKey(Vendor, on_delete=models.CASCADE, related_name='bank_accounts')
    
    # Bank Details
    account_holder_name = models.CharField(max_length=200)
    bank_name = models.CharField(max_length=200)
    branch_name = models.CharField(max_length=200)
    account_number = models.CharField(max_length=30)
    ifsc_code = models.CharField(max_length=11)
    
    # Cancelled Cheque
    cancelled_cheque = models.FileField(upload_to='vendor_docs/cheques/', blank=True, null=True)
    
    # Verification
    is_verified = models.BooleanField(default=False)
    verified_at = models.DateTimeField(null=True, blank=True)
    verified_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='verified_bank_accounts')
    
    # Primary account flag
    is_primary = models.BooleanField(default=False)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'vendor_bank_details'
        verbose_name = 'Vendor Bank Detail'
        verbose_name_plural = 'Vendor Bank Details'
        unique_together = ['vendor', 'account_number']
    
    def __str__(self):
        return f"{self.vendor.legal_entity_name} - {self.bank_name} ({self.account_number[-4:]})"
    
    def save(self, *args, **kwargs):
        # If this is set as primary, unset others
        if self.is_primary:
            VendorBankDetails.objects.filter(vendor=self.vendor).update(is_primary=False)
        super().save(*args, **kwargs)


# ===================== ADDITIONAL SUPPORTING TABLES =====================

class VendorDocument(models.Model):
    """
    Store additional vendor documents
    """
    vendor = models.ForeignKey(Vendor, on_delete=models.CASCADE, related_name='documents')
    
    DOCUMENT_TYPE_CHOICES = [
        ('pan', 'PAN Card'),
        ('gst', 'GST Certificate'),
        ('incorporation', 'Incorporation Certificate'),
        ('license', 'Electrical License'),
        ('mnre', 'MNRE Registration'),
        ('iso', 'ISO Certificate'),
        ('oem', 'OEM Authorization'),
        ('other', 'Other'),
    ]
    document_type = models.CharField(max_length=20, choices=DOCUMENT_TYPE_CHOICES)
    document_name = models.CharField(max_length=200)
    document_file = models.FileField(upload_to='vendor_docs/')
    
    # Verification
    is_verified = models.BooleanField(default=False)
    verified_at = models.DateTimeField(null=True, blank=True)
    
    uploaded_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'vendor_document'
        ordering = ['-uploaded_at']
    
    def __str__(self):
        return f"{self.vendor.legal_entity_name} - {self.get_document_type_display()}"


class UserProperty(models.Model):
    """
    Users can have multiple properties
    """
    user = models.ForeignKey(SolarUser, on_delete=models.CASCADE, related_name='properties')
    
    property_name = models.CharField(max_length=200, blank=True)
    address = models.TextField()
    city = models.CharField(max_length=100)
    state = models.ForeignKey(State, on_delete=models.PROTECT)
    pincode = models.CharField(max_length=6)
    
    # Property specific details
    roof_area = models.IntegerField(help_text='in sq. ft')
    connection_type = models.CharField(max_length=20, choices=SolarUser.CONNECTION_TYPE_CHOICES)
    
    is_primary = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'user_property'
        verbose_name_plural = 'User Properties'
    
    def __str__(self):
        return f"{self.user.full_name} - {self.property_name or self.city}"