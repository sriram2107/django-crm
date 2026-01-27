"""
API Views for Solar Platform
Provides REST API endpoints for Solar Users, Vendors, Leads, and Quotations
"""

from rest_framework import viewsets, status, filters
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate
from django_filters.rest_framework import DjangoFilterBackend
from drf_spectacular.utils import extend_schema, extend_schema_view

from .solar_models import SolarUser, SolarVendor, SolarLead, SolarQuotation
from .serializers import (
    SolarUserSerializer,
    SolarVendorSerializer,
    SolarLeadSerializer,
    SolarQuotationSerializer,
    UserRegistrationSerializer,
    VendorRegistrationSerializer,
)


# ==================== AUTHENTICATION VIEWS ====================

@extend_schema(tags=['Authentication'])
@api_view(['POST'])
@permission_classes([AllowAny])
def register_user(request):
    """
    Register a new solar user/customer
    
    Creates a new user account and associated solar user profile.
    Returns JWT tokens for immediate authentication.
    """
    serializer = UserRegistrationSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()
        refresh = RefreshToken.for_user(user)
        return Response({
            'message': 'User registered successfully',
            'user_id': user.id,
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@extend_schema(tags=['Authentication'])
@api_view(['POST'])
@permission_classes([AllowAny])
def register_vendor(request):
    """
    Register a new solar vendor
    
    Creates a new vendor account and associated vendor profile.
    Returns JWT tokens for immediate authentication.
    """
    serializer = VendorRegistrationSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()
        refresh = RefreshToken.for_user(user)
        return Response({
            'message': 'Vendor registered successfully',
            'vendor_id': user.id,
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@extend_schema(tags=['Authentication'])
@api_view(['POST'])
@permission_classes([AllowAny])
def login_view(request):
    """
    Login and get JWT tokens
    
    Authenticates user and returns access and refresh tokens.
    Also returns user type (solar_user or vendor).
    """
    username = request.data.get('username')
    password = request.data.get('password')
    
    user = authenticate(username=username, password=password)
    if user:
        refresh = RefreshToken.for_user(user)
        
        # Determine user type
        user_type = None
        if hasattr(user, 'solaruser'):
            user_type = 'solar_user'
        elif hasattr(user, 'solarvendor'):
            user_type = 'vendor'
        
        return Response({
            'access': str(refresh.access_token),
            'refresh': str(refresh),
            'user_id': user.id,
            'username': user.username,
            'user_type': user_type,
        })
    return Response(
        {'error': 'Invalid credentials'}, 
        status=status.HTTP_401_UNAUTHORIZED
    )


@extend_schema(tags=['Authentication'])
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout_view(request):
    """
    Logout current user
    
    Client should discard the JWT tokens after logout.
    """
    return Response({'message': 'Logged out successfully'})


# ==================== SOLAR USER VIEWSET ====================

@extend_schema_view(
    list=extend_schema(
        tags=['Solar Users'],
        summary='List all solar users',
        description='Get a paginated list of all registered solar users/customers'
    ),
    create=extend_schema(
        tags=['Solar Users'],
        summary='Create solar user',
        description='Create a new solar user/customer profile'
    ),
    retrieve=extend_schema(
        tags=['Solar Users'],
        summary='Get user details',
        description='Get detailed information about a specific solar user'
    ),
    update=extend_schema(
        tags=['Solar Users'],
        summary='Update user',
        description='Update all fields of a solar user'
    ),
    partial_update=extend_schema(
        tags=['Solar Users'],
        summary='Partial update user',
        description='Update specific fields of a solar user'
    ),
    destroy=extend_schema(
        tags=['Solar Users'],
        summary='Delete user',
        description='Delete a solar user profile'
    ),
)
class SolarUserViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing Solar Users (Customers)
    
    Provides CRUD operations for solar users/customers who are interested
    in solar installations. Supports filtering, searching, and ordering.
    """
    queryset = SolarUser.objects.select_related('user').all()
    serializer_class = SolarUserSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['state', 'account_type', 'connection_type', 'is_active']
    search_fields = ['full_name', 'mobile_number', 'email', 'ca_consumer_number']
    ordering_fields = ['created_at', 'monthly_bill_amount', 'recommended_system_size']
    ordering = ['-created_at']
    
    @extend_schema(
        tags=['Solar Users'],
        summary='Get current user profile',
        description='Get the solar profile of the currently logged-in user'
    )
    @action(detail=False, methods=['get'])
    def me(self, request):
        """Get current user's solar profile"""
        try:
            solar_user = SolarUser.objects.get(user=request.user)
            serializer = self.get_serializer(solar_user)
            return Response(serializer.data)
        except SolarUser.DoesNotExist:
            return Response(
                {'error': 'Solar user profile not found'},
                status=status.HTTP_404_NOT_FOUND
            )


# ==================== VENDOR VIEWSET ====================

@extend_schema_view(
    list=extend_schema(
        tags=['Vendors'],
        summary='List all vendors',
        description='Get a paginated list of all registered solar vendors'
    ),
    create=extend_schema(
        tags=['Vendors'],
        summary='Create vendor',
        description='Create a new solar vendor profile'
    ),
    retrieve=extend_schema(
        tags=['Vendors'],
        summary='Get vendor details',
        description='Get detailed information about a specific vendor'
    ),
    update=extend_schema(
        tags=['Vendors'],
        summary='Update vendor',
        description='Update all fields of a vendor'
    ),
    partial_update=extend_schema(
        tags=['Vendors'],
        summary='Partial update vendor',
        description='Update specific fields of a vendor'
    ),
    destroy=extend_schema(
        tags=['Vendors'],
        summary='Delete vendor',
        description='Delete a vendor profile'
    ),
)
class VendorViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing Solar Vendors
    
    Provides CRUD operations for solar installation vendors.
    Supports filtering by verification status, entity type, and location.
    """
    queryset = SolarVendor.objects.select_related('user').all()
    serializer_class = SolarVendorSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['entity_type', 'is_verified', 'is_active', 'reg_state']
    search_fields = ['legal_entity_name', 'trade_brand_name', 'signatory_full_name', 'gstin']
    ordering_fields = ['created_at', 'verification_date', 'years_of_experience']
    ordering = ['-created_at']


# ==================== LEAD VIEWSET ====================

@extend_schema_view(
    list=extend_schema(
        tags=['Leads'],
        summary='List all leads',
        description='Get a paginated list of all solar installation leads'
    ),
    create=extend_schema(
        tags=['Leads'],
        summary='Create lead',
        description='Create a new solar installation lead'
    ),
    retrieve=extend_schema(
        tags=['Leads'],
        summary='Get lead details',
        description='Get detailed information about a specific lead'
    ),
    update=extend_schema(
        tags=['Leads'],
        summary='Update lead',
        description='Update all fields of a lead'
    ),
    partial_update=extend_schema(
        tags=['Leads'],
        summary='Partial update lead',
        description='Update specific fields of a lead'
    ),
    destroy=extend_schema(
        tags=['Leads'],
        summary='Delete lead',
        description='Delete a lead'
    ),
)
class LeadViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing Solar Leads
    
    Provides CRUD operations for tracking solar installation leads.
    Leads can be filtered by status, source, priority, and assigned vendor.
    """
    queryset = SolarLead.objects.select_related('solar_user', 'assigned_vendor').all()
    serializer_class = SolarLeadSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['status', 'source', 'priority', 'assigned_vendor']
    search_fields = ['solar_user__full_name', 'solar_user__mobile_number', 'notes']
    ordering_fields = ['created_at', 'next_follow_up', 'required_capacity']
    ordering = ['-created_at']


# ==================== QUOTATION VIEWSET ====================

@extend_schema_view(
    list=extend_schema(
        tags=['Quotations'],
        summary='List all quotations',
        description='Get a paginated list of all solar quotations'
    ),
    create=extend_schema(
        tags=['Quotations'],
        summary='Create quotation',
        description='Create a new solar quotation'
    ),
    retrieve=extend_schema(
        tags=['Quotations'],
        summary='Get quotation details',
        description='Get detailed information about a specific quotation'
    ),
    update=extend_schema(
        tags=['Quotations'],
        summary='Update quotation',
        description='Update all fields of a quotation'
    ),
    partial_update=extend_schema(
        tags=['Quotations'],
        summary='Partial update quotation',
        description='Update specific fields of a quotation'
    ),
    destroy=extend_schema(
        tags=['Quotations'],
        summary='Delete quotation',
        description='Delete a quotation'
    ),
)
class QuotationViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing Solar Quotations
    
    Provides CRUD operations for creating and managing quotations.
    Quotations can be filtered by status, vendor, and associated lead.
    """
    queryset = SolarQuotation.objects.select_related('lead__solar_user', 'vendor').all()
    serializer_class = SolarQuotationSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['status', 'vendor', 'lead']
    search_fields = ['quotation_number', 'panel_brand', 'inverter_brand']
    ordering_fields = ['created_at', 'valid_until', 'final_amount']
    ordering = ['-created_at']


# ==================== UTILITY VIEWS ====================

@extend_schema(
    tags=['Utilities'],
    summary='Get dropdown choices',
    description='Get all available choices for dropdown fields in forms'
)
@api_view(['GET'])
@permission_classes([AllowAny])
def get_choices(request):
    """
    Get all dropdown choices for forms
    
    Returns all available choices for various dropdown fields used
    throughout the application.
    """
    
    def get_field_choices(model, field_name):
        """Helper function to get choices from a model field"""
        try:
            field = model._meta.get_field(field_name)
            if hasattr(field, 'choices') and field.choices:
                return list(field.choices)
            return []
        except:
            return []
    
    # Extract choices from actual model fields
    choices_data = {
        # Solar User choices
        'account_types': get_field_choices(SolarUser, 'account_type'),
        'connection_types': get_field_choices(SolarUser, 'connection_type'),
        
        # Solar Vendor choices
        'entity_types': get_field_choices(SolarVendor, 'entity_type'),
        'coverage_types': get_field_choices(SolarVendor, 'coverage_type'),
        'pricing_models': get_field_choices(SolarVendor, 'pricing_model'),
        
        # Solar Lead choices
        'lead_statuses': get_field_choices(SolarLead, 'status'),
        'lead_sources': get_field_choices(SolarLead, 'source'),
        'priorities': get_field_choices(SolarLead, 'priority'),
        
        # Solar Quotation choices
        'quotation_statuses': get_field_choices(SolarQuotation, 'status'),
        
        # Indian states
        'states': [
            ('Andhra Pradesh', 'Andhra Pradesh'),
            ('Arunachal Pradesh', 'Arunachal Pradesh'),
            ('Assam', 'Assam'),
            ('Bihar', 'Bihar'),
            ('Chhattisgarh', 'Chhattisgarh'),
            ('Goa', 'Goa'),
            ('Gujarat', 'Gujarat'),
            ('Haryana', 'Haryana'),
            ('Himachal Pradesh', 'Himachal Pradesh'),
            ('Jharkhand', 'Jharkhand'),
            ('Karnataka', 'Karnataka'),
            ('Kerala', 'Kerala'),
            ('Madhya Pradesh', 'Madhya Pradesh'),
            ('Maharashtra', 'Maharashtra'),
            ('Manipur', 'Manipur'),
            ('Meghalaya', 'Meghalaya'),
            ('Mizoram', 'Mizoram'),
            ('Nagaland', 'Nagaland'),
            ('Odisha', 'Odisha'),
            ('Punjab', 'Punjab'),
            ('Rajasthan', 'Rajasthan'),
            ('Sikkim', 'Sikkim'),
            ('Tamil Nadu', 'Tamil Nadu'),
            ('Telangana', 'Telangana'),
            ('Tripura', 'Tripura'),
            ('Uttar Pradesh', 'Uttar Pradesh'),
            ('Uttarakhand', 'Uttarakhand'),
            ('West Bengal', 'West Bengal'),
            ('Delhi', 'Delhi'),
        ],
    }
    
    return Response(choices_data)


@extend_schema(
    tags=['Utilities'],
    summary='Dashboard statistics',
    description='Get statistical data for dashboard display'
)
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def dashboard_stats(request):
    """
    Get dashboard statistics
    
    Returns key metrics and counts for dashboard display.
    Shows user-specific stats if user is a vendor.
    """
    
    # Base statistics
    stats = {
        'total_users': SolarUser.objects.count(),
        'active_users': SolarUser.objects.filter(is_active=True).count(),
        'total_vendors': SolarVendor.objects.count(),
        'verified_vendors': SolarVendor.objects.filter(is_verified=True).count(),
        'total_leads': SolarLead.objects.count(),
        'new_leads': SolarLead.objects.filter(status='new').count(),
        'total_quotations': SolarQuotation.objects.count(),
        'pending_quotations': SolarQuotation.objects.filter(status='pending').count(),
    }
    
    # Add vendor-specific stats if user is a vendor
    try:
        vendor = SolarVendor.objects.get(user=request.user)
        stats['my_leads'] = SolarLead.objects.filter(assigned_vendor=vendor).count()
        stats['my_quotations'] = SolarQuotation.objects.filter(vendor=vendor).count()
        stats['my_accepted_quotations'] = SolarQuotation.objects.filter(
            vendor=vendor, 
            status='accepted'
        ).count()
    except SolarVendor.DoesNotExist:
        pass
    
    return Response(stats)