# crm/views.py
"""
Views for Solar Platform User and Vendor Registration
"""

from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction
from django.utils import timezone

from crm.forms import (
    SolarUserRegistrationForm,
    VendorRegistrationStep1Form,
    VendorRegistrationStep2Form,
    VendorRegistrationStep3Form,
    VendorRegistrationStep4Form,
    VendorBankDetailsForm,
    VendorComplianceForm
)
from crm.solar_models import Vendor, VendorBankDetails, ComplianceDeclaration


# ============= USER REGISTRATION =============

def user_registration(request):
    """User/Customer registration view"""
    if request.method == 'POST':
        form = SolarUserRegistrationForm(request.POST, request.FILES)
        if form.is_valid():
            try:
                solar_user = form.save()
                
                # Auto-login after registration
                user = authenticate(
                    username=form.cleaned_data['username'],
                    password=form.cleaned_data['password']
                )
                if user:
                    login(request, user)
                    messages.success(
                        request,
                        f'Welcome {solar_user.full_name}! Your account has been created.'
                    )
                    return redirect('user_dashboard')
            except Exception as e:
                messages.error(request, f'Error creating account: {str(e)}')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = SolarUserRegistrationForm()
    
    return render(request, 'registration/user_register.html', {'form': form})


# ============= VENDOR REGISTRATION (MULTI-STEP) =============

def vendor_registration_step1(request):
    """Vendor registration - Step 1: Entity & Legal Details"""
    if request.method == 'POST':
        form = VendorRegistrationStep1Form(request.POST)
        if form.is_valid():
            # Store form data in session
            request.session['vendor_step1'] = form.cleaned_data
            request.session['vendor_step1']['username'] = form.cleaned_data['username']
            request.session['vendor_step1']['password'] = form.cleaned_data['password']
            return redirect('vendor_register_step2')
    else:
        # Pre-fill if coming back
        initial_data = request.session.get('vendor_step1', {})
        form = VendorRegistrationStep1Form(initial=initial_data)
    
    return render(request, 'registration/vendor_register_step1.html', {
        'form': form,
        'step': 1,
        'total_steps': 6
    })


def vendor_registration_step2(request):
    """Vendor registration - Step 2: Address Details"""
    if 'vendor_step1' not in request.session:
        return redirect('vendor_register_step1')
    
    if request.method == 'POST':
        form = VendorRegistrationStep2Form(request.POST)
        if form.is_valid():
            request.session['vendor_step2'] = form.cleaned_data
            return redirect('vendor_register_step3')
    else:
        initial_data = request.session.get('vendor_step2', {})
        form = VendorRegistrationStep2Form(initial=initial_data)
    
    return render(request, 'registration/vendor_register_step2.html', {
        'form': form,
        'step': 2,
        'total_steps': 6
    })


def vendor_registration_step3(request):
    """Vendor registration - Step 3: Authorized Signatory"""
    if 'vendor_step2' not in request.session:
        return redirect('vendor_register_step2')
    
    if request.method == 'POST':
        form = VendorRegistrationStep3Form(request.POST)
        if form.is_valid():
            request.session['vendor_step3'] = form.cleaned_data
            return redirect('vendor_register_step4')
    else:
        initial_data = request.session.get('vendor_step3', {})
        form = VendorRegistrationStep3Form(initial=initial_data)
    
    return render(request, 'registration/vendor_register_step3.html', {
        'form': form,
        'step': 3,
        'total_steps': 6
    })


def vendor_registration_step4(request):
    """Vendor registration - Step 4: Capabilities & Coverage (MULTISELECT)"""
    if 'vendor_step3' not in request.session:
        return redirect('vendor_register_step3')
    
    if request.method == 'POST':
        form = VendorRegistrationStep4Form(request.POST)
        if form.is_valid():
            # Store multiselect field IDs
            cleaned_data = form.cleaned_data.copy()
            
            # Convert QuerySets to lists of IDs for session storage
            cleaned_data['primary_roles'] = list(
                cleaned_data['primary_roles'].values_list('id', flat=True)
            )
            cleaned_data['secondary_capabilities'] = list(
                cleaned_data['secondary_capabilities'].values_list('id', flat=True)
            )
            cleaned_data['products_to_upload'] = list(
                cleaned_data['products_to_upload'].values_list('id', flat=True)
            )
            cleaned_data['services_offered'] = list(
                cleaned_data['services_offered'].values_list('id', flat=True)
            )
            cleaned_data['states_covered'] = list(
                cleaned_data['states_covered'].values_list('id', flat=True)
            )
            
            request.session['vendor_step4'] = cleaned_data
            return redirect('vendor_register_step5')
    else:
        initial_data = request.session.get('vendor_step4', {})
        form = VendorRegistrationStep4Form(initial=initial_data)
    
    return render(request, 'registration/vendor_register_step4.html', {
        'form': form,
        'step': 4,
        'total_steps': 6
    })


def vendor_registration_step5(request):
    """Vendor registration - Step 5: Bank Details"""
    if 'vendor_step4' not in request.session:
        return redirect('vendor_register_step4')
    
    if request.method == 'POST':
        form = VendorBankDetailsForm(request.POST, request.FILES)
        if form.is_valid():
            request.session['vendor_step5'] = form.cleaned_data
            # Store file separately
            if 'cancelled_cheque' in request.FILES:
                request.session['cancelled_cheque_name'] = request.FILES['cancelled_cheque'].name
            return redirect('vendor_register_step6')
    else:
        initial_data = request.session.get('vendor_step5', {})
        form = VendorBankDetailsForm(initial=initial_data)
    
    return render(request, 'registration/vendor_register_step5.html', {
        'form': form,
        'step': 5,
        'total_steps': 6
    })


def vendor_registration_step6(request):
    """Vendor registration - Step 6: Compliance & Final Submit"""
    if 'vendor_step5' not in request.session:
        return redirect('vendor_register_step5')
    
    if request.method == 'POST':
        form = VendorComplianceForm(request.POST)
        if form.is_valid():
            # All steps completed - create vendor
            try:
                with transaction.atomic():
                    # Create Django user
                    from django.contrib.auth.models import User
                    
                    step1 = request.session['vendor_step1']
                    user = User.objects.create_user(
                        username=step1['username'],
                        password=step1['password'],
                        email=request.session['vendor_step3']['signatory_email']
                    )
                    
                    # Create vendor
                    step2 = request.session['vendor_step2']
                    step3 = request.session['vendor_step3']
                    step4 = request.session['vendor_step4']
                    
                    vendor = Vendor.objects.create(
                        user=user,
                        # Step 1 data
                        legal_entity_name=step1['legal_entity_name'],
                        trade_brand_name=step1.get('trade_brand_name', ''),
                        entity_type=step1['entity_type'],
                        year_of_incorporation=step1.get('year_of_incorporation'),
                        pan_number=step1['pan_number'],
                        gstin=step1.get('gstin', ''),
                        cin_llpin=step1.get('cin_llpin', ''),
                        # Step 2 data
                        reg_address_line1=step2['reg_address_line1'],
                        reg_address_line2=step2.get('reg_address_line2', ''),
                        reg_city=step2['reg_city'],
                        reg_district=step2.get('reg_district', ''),
                        reg_state_id=step2['reg_state'].id,
                        reg_pincode=step2['reg_pincode'],
                        op_address_line1=step2['op_address_line1'],
                        op_address_line2=step2.get('op_address_line2', ''),
                        op_city=step2['op_city'],
                        op_district=step2.get('op_district', ''),
                        op_state_id=step2['op_state'].id,
                        op_pincode=step2['op_pincode'],
                        # Step 3 data
                        signatory_name=step3['signatory_name'],
                        signatory_designation=step3['signatory_designation'],
                        signatory_mobile=step3['signatory_mobile'],
                        signatory_email=step3['signatory_email'],
                        signatory_pan=step3.get('signatory_pan', ''),
                        signatory_aadhaar_masked=step3.get('signatory_aadhaar_masked', ''),
                        # Step 4 data
                        open_access_projects=step4.get('open_access_projects', False),
                        districts_cities_covered=step4.get('districts_cities_covered', ''),
                        coverage_type=step4.get('coverage_type', ''),
                        # Timestamps
                        compliance_accepted_at=timezone.now()
                    )
                    
                    # Add multiselect relationships
                    vendor.primary_roles.set(step4['primary_roles'])
                    vendor.secondary_capabilities.set(step4['secondary_capabilities'])
                    vendor.products_to_upload.set(step4['products_to_upload'])
                    vendor.services_offered.set(step4['services_offered'])
                    vendor.states_covered.set(step4['states_covered'])
                    
                    # Add compliance declarations
                    compliance_ids = [
                        int(key.replace('compliance_', ''))
                        for key in form.cleaned_data.keys()
                        if key.startswith('compliance_') and form.cleaned_data[key]
                    ]
                    vendor.compliance_declarations.set(compliance_ids)
                    
                    # Create bank details
                    step5 = request.session['vendor_step5']
                    VendorBankDetails.objects.create(
                        vendor=vendor,
                        account_holder_name=step5['account_holder_name'],
                        bank_name=step5['bank_name'],
                        branch_name=step5['branch_name'],
                        account_number=step5['account_number'],
                        ifsc_code=step5['ifsc_code'],
                        is_primary=True
                    )
                    
                    # Clear session data
                    for key in ['vendor_step1', 'vendor_step2', 'vendor_step3',
                                'vendor_step4', 'vendor_step5']:
                        if key in request.session:
                            del request.session[key]
                    
                    # Auto-login
                    user = authenticate(
                        username=step1['username'],
                        password=step1['password']
                    )
                    if user:
                        login(request, user)
                    
                    messages.success(
                        request,
                        f'Welcome {vendor.legal_entity_name}! Your vendor account has been created and is pending verification.'
                    )
                    return redirect('vendor_dashboard')
                    
            except Exception as e:
                messages.error(request, f'Error creating vendor account: {str(e)}')
    else:
        form = VendorComplianceForm()
    
    # Show summary of all entered data
    summary = {
        'step1': request.session.get('vendor_step1', {}),
        'step2': request.session.get('vendor_step2', {}),
        'step3': request.session.get('vendor_step3', {}),
        'step4': request.session.get('vendor_step4', {}),
        'step5': request.session.get('vendor_step5', {}),
    }
    
    return render(request, 'registration/vendor_register_step6.html', {
        'form': form,
        'summary': summary,
        'step': 6,
        'total_steps': 6
    })


# ============= DASHBOARDS =============

@login_required
def user_dashboard(request):
    """Dashboard for solar users/customers"""
    solar_user = request.user.solar_profile
    
    context = {
        'user': solar_user,
        'system_size': solar_user.recommended_system_size,
        'panels_needed': solar_user.panels_needed,
        'co2_reduced': solar_user.co2_reduced,
    }
    
    return render(request, 'dashboards/user_dashboard.html', context)


@login_required
def vendor_dashboard(request):
    """Dashboard for vendors"""
    vendor = request.user.vendor_profile
    
    context = {
        'vendor': vendor,
        'is_verified': vendor.is_verified,
        'primary_roles': vendor.primary_roles.all(),
        'states_covered': vendor.states_covered.all(),
    }
    
    return render(request, 'dashboards/vendor_dashboard.html', context)