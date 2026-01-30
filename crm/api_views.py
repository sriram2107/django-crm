# crm/api_views.py
"""
API Views for Solar Platform
Handles user registration, vendor registration, authentication, and CRUD operations
"""

from rest_framework import viewsets, status
from rest_framework.decorators import api_view, permission_classes, action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate, get_user_model
from django.db import transaction
from drf_spectacular.utils import extend_schema, OpenApiParameter, OpenApiExample
from drf_spectacular.types import OpenApiTypes

from .solar_models import (
    SolarUser, SolarVendor, SolarLead, SolarQuotation,
    ACCOUNT_TYPE_CHOICES, CONNECTION_TYPE_CHOICES, ENTITY_TYPE_CHOICES,
    PRIMARY_ROLE_CHOICES, INDIAN_STATES
)
from .serializers import (
    SolarUserSerializer, SolarVendorSerializer,
    SolarLeadSerializer, SolarQuotationSerializer,
    UserRegistrationSerializer, VendorRegistrationSerializer,
    LoginSerializer
)

User = get_user_model()


# ==================== AUTHENTICATION ENDPOINTS ====================

@extend_schema(
    tags=['Authentication'],
    request=UserRegistrationSerializer,
    responses={201: SolarUserSerializer},
    description="Register a new solar user (consumer). Creates both auth.User and SolarUser.",
)
@api_view(['POST'])
@permission_classes([AllowAny])
def register_user(request):
    """
    Register a new solar user (consumer)
    Creates:
    1. Django auth.User (stored in auth_user table)
    2. SolarUser profile (stored in solar_users table)
    """
    serializer = UserRegistrationSerializer(data=request.data)
    
    if serializer.is_valid():
        try:
            with transaction.atomic():
                # Extract data
                username = serializer.validated_data['username']
                password = serializer.validated_data['password']
                email = serializer.validated_data.get('email', '')
                
                # Create Django User first
                user = User.objects.create_user(
                    username=username,
                    password=password,
                    email=email,
                    first_name=serializer.validated_data.get('full_name', '').split()[0] if serializer.validated_data.get('full_name') else '',
                )
                
                # Create SolarUser profile
                solar_user = SolarUser.objects.create(
                    user=user,
                    full_name=serializer.validated_data['full_name'],
                    mobile_number=serializer.validated_data['mobile_number'],
                    email=email,
                    account_type=serializer.validated_data.get('account_type', 'individual'),
                    connection_type=serializer.validated_data.get('connection_type', 'residential'),
                    monthly_bill_amount=serializer.validated_data.get('monthly_bill_amount'),
                    monthly_units_consumed=serializer.validated_data.get('monthly_units_consumed'),
                    state=serializer.validated_data.get('state'),
                )
                
                # Generate JWT tokens
                refresh = RefreshToken.for_user(user)
                
                return Response({
                    'message': 'User registered successfully',
                    'user_id': user.id,
                    'solar_user_id': solar_user.id,
                    'username': user.username,
                    'access': str(refresh.access_token),
                    'refresh': str(refresh),
                    'user_type': 'solar_user',
                }, status=status.HTTP_201_CREATED)
                
        except Exception as e:
            return Response({
                'error': str(e),
                'detail': 'Failed to create user account'
            }, status=status.HTTP_400_BAD_REQUEST)
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@extend_schema(
    tags=['Authentication'],
    request=VendorRegistrationSerializer,
    responses={201: SolarVendorSerializer},
    description="Register a new solar vendor. Creates both auth.User and SolarVendor.",
)
@api_view(['POST'])
@permission_classes([AllowAny])
def register_vendor(request):
    """
    Register a new solar vendor
    Creates:
    1. Django auth.User (stored in auth_user table)
    2. SolarVendor profile (stored in solar_vendors table)
    
    ✅ FIXED: Now maps serializer fields to correct SolarVendor model field names
    """
    serializer = VendorRegistrationSerializer(data=request.data)
    
    if serializer.is_valid():
        try:
            with transaction.atomic():
                # Extract data
                username = serializer.validated_data['username']
                password = serializer.validated_data['password']
                email = serializer.validated_data.get('signatory_email', '')
                
                # ✅ FIXED: Use signatory_full_name instead of signatory_name
                signatory_full_name = serializer.validated_data.get('signatory_full_name', '')
                
                # Create Django User first
                user = User.objects.create_user(
                    username=username,
                    password=password,
                    email=email,
                    first_name=signatory_full_name.split()[0] if signatory_full_name else '',
                )
                
                # ✅ FIXED: Create SolarVendor profile with CORRECT field names
                # The model uses: reg_*, op_*, signatory_full_name
                # NOT: registered_address, city, state, pincode, signatory_name
                vendor_data = {
                    'user': user,
                    'legal_entity_name': serializer.validated_data['legal_entity_name'],
                    'trade_brand_name': serializer.validated_data.get('trade_brand_name'),
                    'entity_type': serializer.validated_data['entity_type'],
                    'year_of_incorporation': serializer.validated_data.get('year_of_incorporation'),
                    'gstin': serializer.validated_data.get('gstin'),
                    'pan_number': serializer.validated_data.get('pan_number'),
                    
                    # ✅ FIXED: Registered Address - Use reg_* prefix
                    'reg_address_line1': serializer.validated_data.get('reg_address_line1', 'Not Provided'),
                    'reg_address_line2': serializer.validated_data.get('reg_address_line2'),
                    'reg_city': serializer.validated_data.get('reg_city', 'Not Provided'),
                    'reg_district': serializer.validated_data.get('reg_district'),
                    'reg_state': serializer.validated_data.get('reg_state', 'delhi'),
                    'reg_pin_code': serializer.validated_data.get('reg_pin_code', '000000'),
                    
                    # ✅ FIXED: Operating Address - Use op_* prefix
                    'op_address_line1': serializer.validated_data.get('op_address_line1', 'Not Provided'),
                    'op_address_line2': serializer.validated_data.get('op_address_line2'),
                    'op_city': serializer.validated_data.get('op_city', 'Not Provided'),
                    'op_district': serializer.validated_data.get('op_district'),
                    'op_state': serializer.validated_data.get('op_state', 'delhi'),
                    'op_pin_code': serializer.validated_data.get('op_pin_code', '000000'),
                    
                    # ✅ FIXED: Signatory - Use signatory_full_name NOT signatory_name
                    'signatory_full_name': signatory_full_name,
                    'signatory_designation': serializer.validated_data.get('signatory_designation'),
                    'signatory_mobile': serializer.validated_data.get('signatory_mobile'),
                    'signatory_email': email,
                    'signatory_pan': serializer.validated_data.get('signatory_pan'),
                    
                    # Business Details
                    'primary_roles': serializer.validated_data.get('primary_roles', ''),
                    'secondary_capabilities': serializer.validated_data.get('secondary_capabilities', ''),
                    'products_offered': serializer.validated_data.get('products_offered', ''),
                    'services_offered': serializer.validated_data.get('services_offered', ''),
                    'states_covered': serializer.validated_data.get('states_covered', ''),
                    'districts_cities_covered': serializer.validated_data.get('districts_cities_covered'),
                    'coverage_type': serializer.validated_data.get('coverage_type', 'both'),
                    
                    # Experience & Certifications
                    'mnre_registration': serializer.validated_data.get('mnre_registration'),
                    'electrical_contractor_license': serializer.validated_data.get('electrical_contractor_license'),
                    'years_of_experience': serializer.validated_data.get('years_of_experience'),
                    'total_installed_capacity': serializer.validated_data.get('total_installed_capacity'),
                    'projects_completed': serializer.validated_data.get('projects_completed'),
                    
                    # Commercial
                    'pricing_model': serializer.validated_data.get('pricing_model'),
                    'payment_terms': serializer.validated_data.get('payment_terms'),
                    
                    # Banking
                    'bank_account_holder': serializer.validated_data.get('bank_account_holder'),
                    'bank_name': serializer.validated_data.get('bank_name'),
                    'bank_account_number': serializer.validated_data.get('bank_account_number'),
                    'bank_ifsc': serializer.validated_data.get('bank_ifsc'),
                    
                    # Compliance
                    'gst_compliance': serializer.validated_data.get('gst_compliance', False),
                    'authentic_products': serializer.validated_data.get('authentic_products', False),
                    'safety_standards': serializer.validated_data.get('safety_standards', False),
                    'data_sharing_consent': serializer.validated_data.get('data_sharing_consent', False),
                    'terms_accepted': serializer.validated_data.get('terms_accepted', False),
                }
                
                solar_vendor = SolarVendor.objects.create(**vendor_data)
                
                # Generate JWT tokens
                refresh = RefreshToken.for_user(user)
                
                return Response({
                    'message': 'Vendor registered successfully',
                    'user_id': user.id,
                    'vendor_id': solar_vendor.id,
                    'username': user.username,
                    'access': str(refresh.access_token),
                    'refresh': str(refresh),
                    'user_type': 'solar_vendor',
                }, status=status.HTTP_201_CREATED)
                
        except Exception as e:
            return Response({
                'error': str(e),
                'detail': 'Failed to create vendor account'
            }, status=status.HTTP_400_BAD_REQUEST)
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@extend_schema(
    tags=['Authentication'],
    request=LoginSerializer,
    responses={200: {'access': 'string', 'refresh': 'string'}},
    description="Login with username and password to get JWT tokens",
)
@api_view(['POST'])
@permission_classes([AllowAny])
def login_view(request):
    """User/Vendor login"""
    serializer = LoginSerializer(data=request.data)
    
    if serializer.is_valid():
        username = serializer.validated_data['username']
        password = serializer.validated_data['password']
        
        user = authenticate(username=username, password=password)
        
        if user is not None:
            # Generate tokens
            refresh = RefreshToken.for_user(user)
            
            # Determine user type
            user_type = 'unknown'
            if hasattr(user, 'solar_profile'):
                user_type = 'solar_user'
            elif hasattr(user, 'vendor_profile'):
                user_type = 'solar_vendor'
            
            return Response({
                'access': str(refresh.access_token),
                'refresh': str(refresh),
                'user_id': user.id,
                'username': user.username,
                'user_type': user_type,
            }, status=status.HTTP_200_OK)
        else:
            return Response({
                'error': 'Invalid credentials'
            }, status=status.HTTP_401_UNAUTHORIZED)
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@extend_schema(
    tags=['Authentication'],
    description="Logout (blacklist refresh token)",
)
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout_view(request):
    """Logout user by blacklisting refresh token"""
    try:
        refresh_token = request.data.get('refresh')
        if refresh_token:
            token = RefreshToken(refresh_token)
            token.blacklist()
        return Response({'message': 'Logged out successfully'}, status=status.HTTP_200_OK)
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)


# ==================== UTILITY ENDPOINTS ====================

@extend_schema(
    tags=['Utilities'],
    description="Get all choice field options for forms",
)
@api_view(['GET'])
@permission_classes([AllowAny])
def get_choices(request):
    """Return all choice fields for frontend forms"""
    return Response({
        'account_types': ACCOUNT_TYPE_CHOICES,
        'connection_types': CONNECTION_TYPE_CHOICES,
        'entity_types': ENTITY_TYPE_CHOICES,
        'primary_roles': PRIMARY_ROLE_CHOICES,
        'states': INDIAN_STATES,
    })


@extend_schema(
    tags=['Dashboard'],
    description="Get dashboard statistics",
)
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def dashboard_stats(request):
    """Get basic dashboard statistics"""
    user = request.user
    
    stats = {
        'total_users': SolarUser.objects.count(),
        'total_vendors': SolarVendor.objects.count(),
        'total_leads': SolarLead.objects.count(),
        'total_quotations': SolarQuotation.objects.count(),
    }
    
    # Add user-specific stats
    if hasattr(user, 'solar_profile'):
        stats['my_leads'] = SolarLead.objects.filter(solar_user=user.solar_profile).count()
    elif hasattr(user, 'vendor_profile'):
        stats['my_leads'] = SolarLead.objects.filter(assigned_vendor=user.vendor_profile).count()
        stats['my_quotations'] = SolarQuotation.objects.filter(vendor=user.vendor_profile).count()
    
    return Response(stats)


# ==================== VIEWSETS ====================

class SolarUserViewSet(viewsets.ModelViewSet):
    """ViewSet for SolarUser CRUD operations"""
    queryset = SolarUser.objects.all()
    serializer_class = SolarUserSerializer
    permission_classes = [IsAuthenticated]
    
    @extend_schema(tags=['Solar Users'])
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)
    
    @extend_schema(tags=['Solar Users'])
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)
    
    @extend_schema(tags=['Solar Users'])
    def create(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)
    
    @extend_schema(tags=['Solar Users'])
    def update(self, request, *args, **kwargs):
        return super().update(request, *args, **kwargs)
    
    @extend_schema(tags=['Solar Users'])
    def destroy(self, request, *args, **kwargs):
        return super().destroy(request, *args, **kwargs)


class VendorViewSet(viewsets.ModelViewSet):
    """ViewSet for SolarVendor CRUD operations"""
    queryset = SolarVendor.objects.all()
    serializer_class = SolarVendorSerializer
    permission_classes = [IsAuthenticated]
    
    @extend_schema(tags=['Vendors'])
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)
    
    @extend_schema(tags=['Vendors'])
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)
    
    @extend_schema(tags=['Vendors'])
    def create(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)
    
    @extend_schema(tags=['Vendors'])
    def update(self, request, *args, **kwargs):
        return super().update(request, *args, **kwargs)
    
    @extend_schema(tags=['Vendors'])
    def destroy(self, request, *args, **kwargs):
        return super().destroy(request, *args, **kwargs)


class LeadViewSet(viewsets.ModelViewSet):
    """ViewSet for SolarLead CRUD operations"""
    queryset = SolarLead.objects.all()
    serializer_class = SolarLeadSerializer
    permission_classes = [IsAuthenticated]
    
    @extend_schema(tags=['Leads'])
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)
    
    @extend_schema(tags=['Leads'])
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)
    
    @extend_schema(tags=['Leads'])
    def create(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)
    
    @extend_schema(tags=['Leads'])
    def update(self, request, *args, **kwargs):
        return super().update(request, *args, **kwargs)
    
    @extend_schema(tags=['Leads'])
    def destroy(self, request, *args, **kwargs):
        return super().destroy(request, *args, **kwargs)


class QuotationViewSet(viewsets.ModelViewSet):
    """ViewSet for SolarQuotation CRUD operations"""
    queryset = SolarQuotation.objects.all()
    serializer_class = SolarQuotationSerializer
    permission_classes = [IsAuthenticated]
    
    @extend_schema(tags=['Quotations'])
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)
    
    @extend_schema(tags=['Quotations'])
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)
    
    @extend_schema(tags=['Quotations'])
    def create(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)
    
    @extend_schema(tags=['Quotations'])
    def update(self, request, *args, **kwargs):
        return super().update(request, *args, **kwargs)
    
    @extend_schema(tags=['Quotations'])
    def destroy(self, request, *args, **kwargs):
        return super().destroy(request, *args, **kwargs)