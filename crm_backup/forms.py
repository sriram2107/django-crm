# crm/forms.py
"""
Registration forms for Solar Users and Vendors
"""

from django import forms
from django.contrib.auth.models import User
from django.core.validators import RegexValidator
from crm.solar_models import (
    SolarUser, Vendor, VendorBankDetails,
    State, PrimaryRole, SecondaryCapability,
    ProductType, ServiceOffered, ComplianceDeclaration
)


# ============= VALIDATORS =============

pan_validator = RegexValidator(
    regex=r'^[A-Z]{5}[0-9]{4}[A-Z]{1}$',
    message='Invalid PAN format. Must be like: ABCDE1234F'
)

gstin_validator = RegexValidator(
    regex=r'^[0-9]{2}[A-Z]{5}[0-9]{4}[A-Z]{1}[0-9A-Z]{1}[Z]{1}[0-9A-Z]{1}$',
    message='Invalid GSTIN format'
)

mobile_validator = RegexValidator(
    regex=r'^\+?91?[6-9]\d{9}$',
    message='Invalid mobile number. Must be 10 digits starting with 6-9'
)

pincode_validator = RegexValidator(
    regex=r'^[1-9][0-9]{5}$',
    message='Invalid PIN code. Must be 6 digits'
)


# ============= USER REGISTRATION FORM =============

class SolarUserRegistrationForm(forms.ModelForm):
    """Registration form for Solar Users/Customers"""
    
    # Auth fields
    username = forms.CharField(
        max_length=150,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Choose a username'
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Password'
        })
    )
    password_confirm = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Confirm Password'
        })
    )
    
    class Meta:
        model = SolarUser
        fields = [
            'full_name', 'mobile_number', 'email', 'account_type',
            'electricity_bill', 'ca_consumer_number', 'connection_type',
            'monthly_bill_amount', 'monthly_units_consumed', 'state',
            'available_roof_area'
        ]
        widgets = {
            'full_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your full name'
            }),
            'mobile_number': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '+91-XXXXXXXXXX'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'your@email.com (Optional)'
            }),
            'account_type': forms.Select(attrs={'class': 'form-control'}),
            'electricity_bill': forms.FileInput(attrs={
                'class': 'form-control',
                'accept': '.pdf,.jpg,.jpeg,.png'
            }),
            'ca_consumer_number': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'CA/Consumer Number'
            }),
            'connection_type': forms.Select(attrs={'class': 'form-control'}),
            'monthly_bill_amount': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '3000'
            }),
            'monthly_units_consumed': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '300 kWh'
            }),
            'state': forms.Select(attrs={'class': 'form-control'}),
            'available_roof_area': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Area in sq. ft (Optional)'
            }),
        }
    
    def clean_mobile_number(self):
        mobile = self.cleaned_data.get('mobile_number')
        # Remove spaces and dashes
        mobile = mobile.replace(' ', '').replace('-', '')
        return mobile
    
    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        password_confirm = cleaned_data.get('password_confirm')
        
        if password and password_confirm and password != password_confirm:
            raise forms.ValidationError("Passwords don't match")
        
        return cleaned_data
    
    def save(self, commit=True):
        # Create Django user
        user = User.objects.create_user(
            username=self.cleaned_data['username'],
            email=self.cleaned_data.get('email', ''),
            password=self.cleaned_data['password']
        )
        
        # Create solar user profile
        solar_user = super().save(commit=False)
        solar_user.user = user
        
        # Auto-calculate system size
        if solar_user.monthly_units_consumed:
            solar_user.recommended_system_size = round(
                solar_user.monthly_units_consumed / 120, 2
            )
        
        if commit:
            solar_user.save()
        
        return solar_user


# ============= VENDOR REGISTRATION FORM (STEP 1: ENTITY DETAILS) =============

class VendorRegistrationStep1Form(forms.ModelForm):
    """Step 1: Entity & Legal Details"""
    
    # Auth fields
    username = forms.CharField(max_length=150)
    password = forms.CharField(widget=forms.PasswordInput)
    password_confirm = forms.CharField(widget=forms.PasswordInput)
    
    class Meta:
        model = Vendor
        fields = [
            'legal_entity_name', 'trade_brand_name', 'entity_type',
            'year_of_incorporation', 'pan_number', 'gstin', 'cin_llpin'
        ]
        widgets = {
            'legal_entity_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Legal Entity Name'
            }),
            'trade_brand_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Trade/Brand Name (Optional)'
            }),
            'entity_type': forms.Select(attrs={'class': 'form-control'}),
            'year_of_incorporation': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '2020'
            }),
            'pan_number': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'ABCDE1234F'
            }),
            'gstin': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '29ABCDE1234F1Z5 (Optional)'
            }),
            'cin_llpin': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'CIN/LLPIN (Optional)'
            }),
        }
    
    def clean_pan_number(self):
        pan = self.cleaned_data.get('pan_number', '').upper()
        pan_validator(pan)
        
        # Check if PAN already exists
        if Vendor.objects.filter(pan_number=pan).exists():
            raise forms.ValidationError('A vendor with this PAN already exists')
        
        return pan
    
    def clean_gstin(self):
        gstin = self.cleaned_data.get('gstin', '').upper()
        if gstin:
            gstin_validator(gstin)
        return gstin


# ============= VENDOR REGISTRATION FORM (STEP 2: ADDRESS) =============

class VendorRegistrationStep2Form(forms.ModelForm):
    """Step 2: Registered & Operating Address"""
    
    class Meta:
        model = Vendor
        fields = [
            'reg_address_line1', 'reg_address_line2', 'reg_city',
            'reg_district', 'reg_state', 'reg_pincode',
            'op_address_line1', 'op_address_line2', 'op_city',
            'op_district', 'op_state', 'op_pincode'
        ]
        widgets = {
            'reg_address_line1': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Address Line 1'
            }),
            'reg_address_line2': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Address Line 2 (Optional)'
            }),
            'reg_city': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'City'
            }),
            'reg_district': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'District (Optional)'
            }),
            'reg_state': forms.Select(attrs={'class': 'form-control'}),
            'reg_pincode': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '560001'
            }),
            'op_address_line1': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Address Line 1'
            }),
            'op_address_line2': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Address Line 2 (Optional)'
            }),
            'op_city': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'City'
            }),
            'op_district': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'District (Optional)'
            }),
            'op_state': forms.Select(attrs={'class': 'form-control'}),
            'op_pincode': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '560001'
            }),
        }
    
    def clean_reg_pincode(self):
        pincode = self.cleaned_data.get('reg_pincode', '')
        pincode_validator(pincode)
        return pincode
    
    def clean_op_pincode(self):
        pincode = self.cleaned_data.get('op_pincode', '')
        pincode_validator(pincode)
        return pincode


# ============= VENDOR REGISTRATION FORM (STEP 3: SIGNATORY) =============

class VendorRegistrationStep3Form(forms.ModelForm):
    """Step 3: Authorized Signatory Details"""
    
    class Meta:
        model = Vendor
        fields = [
            'signatory_name', 'signatory_designation',
            'signatory_mobile', 'signatory_email',
            'signatory_pan', 'signatory_aadhaar_masked'
        ]
        widgets = {
            'signatory_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Full Name'
            }),
            'signatory_designation': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Director, CEO, etc.'
            }),
            'signatory_mobile': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '+91-XXXXXXXXXX'
            }),
            'signatory_email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'email@example.com'
            }),
            'signatory_pan': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'ABCDE1234F (Optional)'
            }),
            'signatory_aadhaar_masked': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'XXXX-XXXX-1234 (Optional)'
            }),
        }
    
    def clean_signatory_mobile(self):
        mobile = self.cleaned_data.get('signatory_mobile', '')
        mobile_validator(mobile)
        return mobile


# ============= VENDOR REGISTRATION FORM (STEP 4: CAPABILITIES) =============

class VendorRegistrationStep4Form(forms.ModelForm):
    """Step 4: Category, Capabilities & Coverage - MULTISELECT"""
    
    # Multiselect fields
    primary_roles = forms.ModelMultipleChoiceField(
        queryset=PrimaryRole.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=True,
        label='Primary Role(s)'
    )
    
    secondary_capabilities = forms.ModelMultipleChoiceField(
        queryset=SecondaryCapability.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=False,
        label='Secondary Capabilities'
    )
    
    products_to_upload = forms.ModelMultipleChoiceField(
        queryset=ProductType.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=False,
        label='Products You\'ll Upload'
    )
    
    services_offered = forms.ModelMultipleChoiceField(
        queryset=ServiceOffered.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=False,
        label='Services Offered'
    )
    
    states_covered = forms.ModelMultipleChoiceField(
        queryset=State.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=True,
        label='States Covered'
    )
    
    class Meta:
        model = Vendor
        fields = [
            'primary_roles', 'secondary_capabilities',
            'open_access_projects', 'products_to_upload',
            'services_offered', 'states_covered',
            'districts_cities_covered', 'coverage_type'
        ]
        widgets = {
            'open_access_projects': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
            'districts_cities_covered': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Enter districts/cities separated by commas'
            }),
            'coverage_type': forms.Select(attrs={'class': 'form-control'}),
        }


# ============= VENDOR BANK DETAILS FORM =============

class VendorBankDetailsForm(forms.ModelForm):
    """Bank details for vendor payouts"""
    
    class Meta:
        model = VendorBankDetails
        fields = [
            'account_holder_name', 'bank_name', 'branch_name',
            'account_number', 'ifsc_code', 'cancelled_cheque'
        ]
        widgets = {
            'account_holder_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Account Holder Name'
            }),
            'bank_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Bank Name'
            }),
            'branch_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Branch Name'
            }),
            'account_number': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Account Number'
            }),
            'ifsc_code': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'IFSC Code (11 characters)'
            }),
            'cancelled_cheque': forms.FileInput(attrs={
                'class': 'form-control',
                'accept': '.pdf,.jpg,.jpeg,.png'
            }),
        }
    
    def clean_ifsc_code(self):
        ifsc = self.cleaned_data.get('ifsc_code', '').upper()
        if len(ifsc) != 11:
            raise forms.ValidationError('IFSC code must be exactly 11 characters')
        return ifsc


# ============= COMPLIANCE FORM =============

class VendorComplianceForm(forms.Form):
    """Compliance declarations - all required"""
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        # Dynamically create checkbox fields for each compliance declaration
        for declaration in ComplianceDeclaration.objects.all():
            field_name = f'compliance_{declaration.id}'
            self.fields[field_name] = forms.BooleanField(
                required=declaration.is_required,
                label=declaration.declaration_text,
                widget=forms.CheckboxInput(attrs={'class': 'form-check-input'})
            )