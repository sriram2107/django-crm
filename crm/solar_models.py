from django.db import models
from django.contrib.auth import get_user_model
from django.core.validators import MinValueValidator, MaxValueValidator, EmailValidator
from multiselectfield import MultiSelectField  # pip install django-multiselectfield

User = get_user_model()


# ==================== CHOICE CONSTANTS ====================
# We define both UPPERCASE (standard) and CamelCase (for imports) 
# to satisfy all dependencies in serializers.py and models/__init__.py

ACCOUNT_TYPE_CHOICES = [
    ('individual', 'Individual'),
    ('business', 'Business'),
]
AccountType = ACCOUNT_TYPE_CHOICES  # Alias for compatibility

ENTITY_TYPE_CHOICES = [
    ('sole_proprietorship', 'Sole Proprietorship'),
    ('partnership', 'Partnership'),
    ('private_limited', 'Private Limited'),
    ('public_limited', 'Public Limited'),
    ('llp', 'Limited Liability Partnership (LLP)'),
    ('opc', 'One Person Company (OPC)'),
]
EntityType = ENTITY_TYPE_CHOICES

CONNECTION_TYPE_CHOICES = [
    ('residential', 'Residential'),
    ('commercial', 'Commercial'),
    ('industrial', 'Industrial'),
]
ConnectionType = CONNECTION_TYPE_CHOICES

PRIMARY_ROLE_CHOICES = [
    ('oem_manufacturer', 'OEM / Manufacturer'),
    ('authorized_distributor', 'Authorized Distributor'),
    ('epc_installer', 'EPC / Installer'),
    ('service_provider', 'Service Provider (O&M / AMC)'),
    ('consultant', 'Consultant'),
    ('financier', 'Financier'),
    ('insurance_partner', 'Insurance Partner'),
]
PrimaryRole = PRIMARY_ROLE_CHOICES

SECONDARY_CAPABILITY_CHOICES = [
    ('residential_10kw', 'Residential (≤10 kW)'),
    ('commercial_10_100kw', 'Commercial (10–100 kW)'),
    ('industrial_100kw_plus', 'Industrial (100 kW+)'),
    ('ground_mounted', 'Ground-mounted'),
    ('rooftop', 'Rooftop'),
]
SecondaryCapability = SECONDARY_CAPABILITY_CHOICES

PRODUCT_CHOICES = [
    ('solar_panels', 'Solar Panels'),
    ('inverters', 'Inverters'),
    ('batteries', 'Batteries'),
    ('mounting_structures', 'Mounting Structures'),
    ('complete_systems', 'Complete Systems'),
    ('ev_chargers', 'EV Chargers'),
    ('bos_components', 'BOS Components'),
]
Product = PRODUCT_CHOICES

SERVICE_CHOICES = [
    ('installation', 'Installation'),
    ('amc_om', 'AMC / O&M'),
    ('net_metering_support', 'Net Metering Support'),
    ('discom_approvals', 'DISCOM Approvals'),
    ('structural_audit', 'Structural Audit'),
    ('monitoring', 'Monitoring'),
]
Service = SERVICE_CHOICES

INDIAN_STATES = [
    ('andhra_pradesh', 'Andhra Pradesh'),
    ('arunachal_pradesh', 'Arunachal Pradesh'),
    ('assam', 'Assam'),
    ('bihar', 'Bihar'),
    ('chhattisgarh', 'Chhattisgarh'),
    ('goa', 'Goa'),
    ('gujarat', 'Gujarat'),
    ('haryana', 'Haryana'),
    ('himachal_pradesh', 'Himachal Pradesh'),
    ('jharkhand', 'Jharkhand'),
    ('karnataka', 'Karnataka'),
    ('kerala', 'Kerala'),
    ('madhya_pradesh', 'Madhya Pradesh'),
    ('maharashtra', 'Maharashtra'),
    ('manipur', 'Manipur'),
    ('meghalaya', 'Meghalaya'),
    ('mizoram', 'Mizoram'),
    ('nagaland', 'Nagaland'),
    ('odisha', 'Odisha'),
    ('punjab', 'Punjab'),
    ('rajasthan', 'Rajasthan'),
    ('sikkim', 'Sikkim'),
    ('tamil_nadu', 'Tamil Nadu'),
    ('telangana', 'Telangana'),
    ('tripura', 'Tripura'),
    ('uttar_pradesh', 'Uttar Pradesh'),
    ('uttarakhand', 'Uttarakhand'),
    ('west_bengal', 'West Bengal'),
    ('delhi', 'Delhi'),
]
State = INDIAN_STATES

COVERAGE_TYPE_CHOICES = [
    ('urban_only', 'Urban only'),
    ('rural_only', 'Rural only'),
    ('both', 'Both'),
]
CoverageType = COVERAGE_TYPE_CHOICES

PRICING_MODEL_CHOICES = [
    ('fixed_price', 'Fixed Price'),
    ('location_based', 'Location-Based'),
    ('system_size_based', 'System Size-Based'),
]
PricingModel = PRICING_MODEL_CHOICES

PAYMENT_TERMS_CHOICES = [
    ('100_advance', '100% Advance'),
    ('50_50', '50% Advance + 50% on Delivery'),
    ('milestone_based', 'Milestone-based'),
    ('post_installation', 'Post-installation'),
]
PaymentTerms = PAYMENT_TERMS_CHOICES


# ==================== USER MODEL ====================

class SolarUser(models.Model):
    """Solar platform user registration"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='solar_profile')
    
    # Basic Details
    full_name = models.CharField(max_length=200)
    mobile_number = models.CharField(max_length=15)
    email = models.EmailField(blank=True, null=True, validators=[EmailValidator()])
    account_type = models.CharField(max_length=20, choices=ACCOUNT_TYPE_CHOICES)
    
    # Electricity Details
    electricity_bill = models.FileField(upload_to='electricity_bills/', blank=True, null=True)
    ca_consumer_number = models.CharField(max_length=100, blank=True, null=True, verbose_name="CA/Consumer Number")
    connection_type = models.CharField(max_length=20, choices=CONNECTION_TYPE_CHOICES, default='residential')
    monthly_bill_amount = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    monthly_units_consumed = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True, verbose_name="Monthly Units (kWh)")
    
    # Location & System Details
    state = models.CharField(max_length=50, choices=INDIAN_STATES, blank=True, null=True)
    available_roof_area = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True, verbose_name="Available Roof Area (sq. ft)")
    
    # Calculated Fields
    recommended_system_size = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True, verbose_name="Recommended System Size (kW)")
    panels_needed = models.IntegerField(blank=True, null=True)
    co2_reduced = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True, verbose_name="CO₂ Reduced (tons/year)")
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        db_table = 'solar_users'
        verbose_name = 'Solar User'
        verbose_name_plural = 'Solar Users'
        
    def __str__(self):
        return f"{self.full_name} ({self.account_type})"


# ==================== VENDOR MODEL ====================

class SolarVendor(models.Model):
    """Solar vendor/partner registration"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='vendor_profile')
    
    # Entity & Legal Details
    legal_entity_name = models.CharField(max_length=300)
    trade_brand_name = models.CharField(max_length=300, blank=True, null=True)
    entity_type = models.CharField(max_length=50, choices=ENTITY_TYPE_CHOICES)
    year_of_incorporation = models.IntegerField(validators=[MinValueValidator(1900), MaxValueValidator(2100)], blank=True, null=True)
    pan_number = models.CharField(max_length=10)
    gstin = models.CharField(max_length=15, blank=True, null=True, verbose_name="GSTIN")
    cin_llpin = models.CharField(max_length=21, blank=True, null=True, verbose_name="CIN/LLPIN")
    
    # ✅ FIXED: Registered Address - all fields required except line2 and district
    reg_address_line1 = models.CharField(max_length=300, verbose_name="Registered Address Line 1")
    reg_address_line2 = models.CharField(max_length=300, blank=True, null=True, verbose_name="Registered Address Line 2")
    reg_city = models.CharField(max_length=100, verbose_name="Registered City")
    reg_district = models.CharField(max_length=100, blank=True, null=True, verbose_name="Registered District")
    reg_state = models.CharField(max_length=50, choices=INDIAN_STATES, verbose_name="Registered State")
    reg_pin_code = models.CharField(max_length=6, verbose_name="Registered PIN Code")
    
    # ✅ FIXED: Operating Address - all fields required except line2 and district
    op_address_line1 = models.CharField(max_length=300, verbose_name="Operating Address Line 1")
    op_address_line2 = models.CharField(max_length=300, blank=True, null=True, verbose_name="Operating Address Line 2")
    op_city = models.CharField(max_length=100, verbose_name="Operating City")
    op_district = models.CharField(max_length=100, blank=True, null=True, verbose_name="Operating District")
    op_state = models.CharField(max_length=50, choices=INDIAN_STATES, verbose_name="Operating State")
    op_pin_code = models.CharField(max_length=6, verbose_name="Operating PIN Code")
    
    # ✅ FIXED: Authorized Signatory Details - using signatory_full_name NOT signatory_name
    signatory_full_name = models.CharField(max_length=200)
    signatory_designation = models.CharField(max_length=100)
    signatory_mobile = models.CharField(max_length=15)
    signatory_mobile_verified = models.BooleanField(default=False)
    signatory_email = models.EmailField(validators=[EmailValidator()])
    signatory_email_verified = models.BooleanField(default=False)
    signatory_pan = models.CharField(max_length=10, blank=True, null=True)
    signatory_aadhaar = models.CharField(max_length=12, blank=True, null=True, verbose_name="Signatory Aadhaar (Masked)")
    
    # Category, Capabilities & Coverage - MULTI-SELECT FIELDS
    primary_roles = MultiSelectField(choices=PRIMARY_ROLE_CHOICES, max_length=500)
    secondary_capabilities = MultiSelectField(choices=SECONDARY_CAPABILITY_CHOICES, max_length=500, blank=True)
    open_access_projects = models.BooleanField(default=False)
    products_offered = MultiSelectField(choices=PRODUCT_CHOICES, max_length=500, blank=True)
    services_offered = MultiSelectField(choices=SERVICE_CHOICES, max_length=500, blank=True)
    
    # Service Geography - MULTI-SELECT
    states_covered = MultiSelectField(choices=INDIAN_STATES, max_length=1000)
    districts_cities_covered = models.TextField(blank=True, null=True, help_text="Comma-separated list of districts/cities")
    coverage_type = models.CharField(max_length=20, choices=COVERAGE_TYPE_CHOICES, default='both')
    
    # Certifications & Experience
    mnre_registration = models.CharField(max_length=100, blank=True, null=True, verbose_name="MNRE Registration Number")
    electrical_contractor_license = models.CharField(max_length=100, blank=True, null=True)
    discom_empanelment = models.CharField(max_length=200, blank=True, null=True, verbose_name="DISCOM Empanelment")
    iso_certifications = models.CharField(max_length=200, blank=True, null=True)
    oem_authorization_letters = models.FileField(upload_to='vendor_docs/oem_letters/', blank=True, null=True)
    
    # Experience & Track Record
    years_of_experience = models.IntegerField(validators=[MinValueValidator(0)], blank=True, null=True)
    total_installed_capacity = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True, verbose_name="Total Installed Capacity (kW)")
    projects_completed = models.IntegerField(validators=[MinValueValidator(0)], blank=True, null=True)
    largest_project_size = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True, verbose_name="Largest Project Size (kW)")
    key_client_names = models.TextField(blank=True, null=True)
    
    # Commercial & Pricing
    pricing_model = models.CharField(max_length=30, choices=PRICING_MODEL_CHOICES, blank=True, null=True)
    payment_terms = models.CharField(max_length=30, choices=PAYMENT_TERMS_CHOICES, blank=True, null=True)
    average_installation_timeline = models.CharField(max_length=100, blank=True, null=True, help_text="e.g., 15-30 days")
    advance_percentage = models.IntegerField(validators=[MinValueValidator(0), MaxValueValidator(100)], blank=True, null=True)
    
    # Bank Details
    bank_account_holder = models.CharField(max_length=200, blank=True, null=True)
    bank_name = models.CharField(max_length=200, blank=True, null=True)
    bank_branch = models.CharField(max_length=200, blank=True, null=True)
    bank_account_number = models.CharField(max_length=30, blank=True, null=True)
    bank_ifsc = models.CharField(max_length=11, blank=True, null=True, verbose_name="IFSC Code")
    cancelled_cheque = models.FileField(upload_to='vendor_docs/cheques/', blank=True, null=True)
    
    # Compliance Declarations
    gst_compliance = models.BooleanField(default=False)
    authentic_products = models.BooleanField(default=False)
    safety_standards = models.BooleanField(default=False)
    data_sharing_consent = models.BooleanField(default=False)
    terms_accepted = models.BooleanField(default=False)
    
    # Platform Integration
    inverter_api_available = models.BooleanField(default=False)
    monitoring_app_used = models.CharField(max_length=100, blank=True, null=True)
    solar_coin_integration = models.BooleanField(default=False)
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)
    is_verified = models.BooleanField(default=False)
    verification_date = models.DateTimeField(blank=True, null=True)
    
    class Meta:
        db_table = 'solar_vendors'
        verbose_name = 'Solar Vendor'
        verbose_name_plural = 'Solar Vendors'
        
    def __str__(self):
        return f"{self.legal_entity_name} ({self.entity_type})"


# ==================== LEAD MODEL ====================

class SolarLead(models.Model):
    """Solar leads generated from user inquiries"""
    
    STATUS_CHOICES = [
        ('new', 'New'),
        ('contacted', 'Contacted'),
        ('qualified', 'Qualified'),
        ('proposal_sent', 'Proposal Sent'),
        ('negotiation', 'Negotiation'),
        ('won', 'Won'),
        ('lost', 'Lost'),
    ]
    
    SOURCE_CHOICES = [
        ('website', 'Website'),
        ('referral', 'Referral'),
        ('direct', 'Direct'),
        ('campaign', 'Campaign'),
    ]
    
    solar_user = models.ForeignKey(SolarUser, on_delete=models.CASCADE, related_name='leads')
    assigned_vendor = models.ForeignKey(SolarVendor, on_delete=models.SET_NULL, null=True, blank=True, related_name='assigned_leads')
    
    # Lead Details
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    source = models.CharField(max_length=20, choices=SOURCE_CHOICES, default='website')
    priority = models.CharField(max_length=10, choices=[('low', 'Low'), ('medium', 'Medium'), ('high', 'High')], default='medium')
    
    # Requirements
    required_capacity = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True, verbose_name="Required Capacity (kW)")
    budget_range = models.CharField(max_length=100, blank=True, null=True)
    installation_timeline = models.CharField(max_length=100, blank=True, null=True)
    
    # Notes & Follow-up
    notes = models.TextField(blank=True, null=True)
    next_follow_up = models.DateTimeField(blank=True, null=True)
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    closed_at = models.DateTimeField(blank=True, null=True)
    
    class Meta:
        db_table = 'solar_leads'
        verbose_name = 'Solar Lead'
        verbose_name_plural = 'Solar Leads'
        ordering = ['-created_at']
        
    def __str__(self):
        return f"Lead #{self.id} - {self.solar_user.full_name} ({self.status})"


# ==================== QUOTATION MODEL ====================

class SolarQuotation(models.Model):
    """Vendor quotations for solar installations"""
    
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('sent', 'Sent'),
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected'),
        ('expired', 'Expired'),
    ]
    
    lead = models.ForeignKey(SolarLead, on_delete=models.CASCADE, related_name='quotations')
    vendor = models.ForeignKey(SolarVendor, on_delete=models.CASCADE, related_name='quotations')
    
    # Quotation Details
    quotation_number = models.CharField(max_length=50, unique=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
    
    # System Details
    system_capacity = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="System Capacity (kW)")
    panel_brand = models.CharField(max_length=100)
    panel_wattage = models.IntegerField()
    number_of_panels = models.IntegerField()
    inverter_brand = models.CharField(max_length=100)
    inverter_capacity = models.DecimalField(max_digits=10, decimal_places=2)
    
    # Pricing
    total_amount = models.DecimalField(max_digits=12, decimal_places=2)
    gst_amount = models.DecimalField(max_digits=12, decimal_places=2)
    final_amount = models.DecimalField(max_digits=12, decimal_places=2)
    subsidy_applicable = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True)
    
    # Timeline & Warranty
    installation_timeline = models.CharField(max_length=100)
    panel_warranty_years = models.IntegerField(default=25)
    inverter_warranty_years = models.IntegerField(default=5)
    
    # Documents
    quotation_pdf = models.FileField(upload_to='quotations/', blank=True, null=True)
    
    # Validity
    valid_until = models.DateField()
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    accepted_at = models.DateTimeField(blank=True, null=True)
    
    class Meta:
        db_table = 'solar_quotations'
        verbose_name = 'Solar Quotation'
        verbose_name_plural = 'Solar Quotations'
        ordering = ['-created_at']
        
    def __str__(self):
        return f"Quote #{self.quotation_number} - {self.vendor.legal_entity_name}"