from rest_framework import viewsets, status, permissions
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.parsers import MultiPartParser, FormParser, JSONParser
from django.contrib.auth import get_user_model
from django.shortcuts import get_object_or_404
from .solar_models import SolarUser, SolarVendor, SolarLead, SolarQuotation
from .serializers import (
    UserRegistrationSerializer, SolarUserSerializer, SolarUserCreateSerializer,
    SolarVendorSerializer, SolarVendorCreateSerializer,
    SolarLeadSerializer, SolarLeadCreateSerializer,
    SolarQuotationSerializer, ChoicesSerializer
)

User = get_user_model()


# ==================== AUTHENTICATION VIEWS ====================

@api_view(['POST'])
@permission_classes([AllowAny])
def register_user(request):
    """
    Register a new solar user
    POST /api/users/register/
    """
    serializer = SolarUserCreateSerializer(data=request.data)
    if serializer.is_valid():
        solar_user = serializer.save()
        return Response({
            'message': 'User registered successfully',
            'user_id': solar_user.id,
            'username': solar_user.user.username
        }, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([AllowAny])
def register_vendor(request):
    """
    Register a new solar vendor
    POST /api/vendors/register/
    """
    serializer = SolarVendorCreateSerializer(data=request.data)
    if serializer.is_valid():
        vendor = serializer.save()
        return Response({
            'message': 'Vendor registered successfully',
            'vendor_id': vendor.id,
            'username': vendor.user.username
        }, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# ==================== SOLAR USER VIEWS ====================

class SolarUserViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Solar Users
    
    list: GET /api/users/
    retrieve: GET /api/users/{id}/
    create: POST /api/users/
    update: PUT /api/users/{id}/
    partial_update: PATCH /api/users/{id}/
    destroy: DELETE /api/users/{id}/
    """
    queryset = SolarUser.objects.all().select_related('user')
    serializer_class = SolarUserSerializer
    permission_classes = [IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser, JSONParser]
    
    def get_queryset(self):
        """Filter users - regular users see only their profile"""
        user = self.request.user
        if user.is_staff or user.is_superuser:
            return SolarUser.objects.all().select_related('user')
        return SolarUser.objects.filter(user=user)
    
    @action(detail=False, methods=['get'])
    def me(self, request):
        """
        Get current user's solar profile
        GET /api/users/me/
        """
        try:
            solar_user = SolarUser.objects.get(user=request.user)
            serializer = self.get_serializer(solar_user)
            return Response(serializer.data)
        except SolarUser.DoesNotExist:
            return Response(
                {'error': 'Solar profile not found'},
                status=status.HTTP_404_NOT_FOUND
            )
    
    @action(detail=True, methods=['post'])
    def upload_bill(self, request, pk=None):
        """
        Upload electricity bill
        POST /api/users/{id}/upload_bill/
        """
        solar_user = self.get_object()
        if 'electricity_bill' not in request.FILES:
            return Response(
                {'error': 'No file provided'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        solar_user.electricity_bill = request.FILES['electricity_bill']
        solar_user.save()
        
        return Response({
            'message': 'Electricity bill uploaded successfully',
            'file_url': solar_user.electricity_bill.url
        })
    
    @action(detail=True, methods=['post'])
    def calculate_system(self, request, pk=None):
        """
        Calculate recommended system size based on consumption
        POST /api/users/{id}/calculate_system/
        """
        solar_user = self.get_object()
        
        if not solar_user.monthly_units_consumed:
            return Response(
                {'error': 'Monthly units consumed is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Simple calculation: 1 kW system produces ~120 units/month
        units_per_kw = 120
        system_size = float(solar_user.monthly_units_consumed) / units_per_kw
        
        # Round to nearest 0.5 kW
        system_size = round(system_size * 2) / 2
        
        # Calculate panels needed (assuming 540W panels)
        panel_wattage = 540
        panels_needed = int((system_size * 1000) / panel_wattage) + 1
        
        # Calculate CO2 reduction (approx 0.7 kg CO2 per kWh)
        annual_generation = system_size * units_per_kw * 12
        co2_reduced = (annual_generation * 0.7) / 1000  # in tons
        
        # Update the user profile
        solar_user.recommended_system_size = system_size
        solar_user.panels_needed = panels_needed
        solar_user.co2_reduced = co2_reduced
        solar_user.save()
        
        return Response({
            'system_size_kw': system_size,
            'panels_needed': panels_needed,
            'co2_reduced_tons_per_year': round(co2_reduced, 2),
            'estimated_annual_generation_kwh': round(annual_generation, 2)
        })


# ==================== SOLAR VENDOR VIEWS ====================

class SolarVendorViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Solar Vendors
    
    list: GET /api/vendors/
    retrieve: GET /api/vendors/{id}/
    create: POST /api/vendors/
    update: PUT /api/vendors/{id}/
    partial_update: PATCH /api/vendors/{id}/
    destroy: DELETE /api/vendors/{id}/
    """
    queryset = SolarVendor.objects.all().select_related('user')
    serializer_class = SolarVendorSerializer
    permission_classes = [IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser, JSONParser]
    
    def get_queryset(self):
        """Filter vendors - regular vendors see only their profile"""
        user = self.request.user
        if user.is_staff or user.is_superuser:
            return SolarVendor.objects.all().select_related('user')
        return SolarVendor.objects.filter(user=user)
    
    @action(detail=False, methods=['get'])
    def me(self, request):
        """
        Get current vendor's profile
        GET /api/vendors/me/
        """
        try:
            vendor = SolarVendor.objects.get(user=request.user)
            serializer = self.get_serializer(vendor)
            return Response(serializer.data)
        except SolarVendor.DoesNotExist:
            return Response(
                {'error': 'Vendor profile not found'},
                status=status.HTTP_404_NOT_FOUND
            )
    
    @action(detail=False, methods=['get'], permission_classes=[AllowAny])
    def search(self, request):
        """
        Search vendors by various filters
        GET /api/vendors/search/?state=karnataka&role=epc_installer
        """
        queryset = SolarVendor.objects.filter(is_active=True, is_verified=True)
        
        # Filter by state
        state = request.query_params.get('state', None)
        if state:
            queryset = queryset.filter(states_covered__contains=state)
        
        # Filter by primary role
        role = request.query_params.get('role', None)
        if role:
            queryset = queryset.filter(primary_roles__contains=role)
        
        # Filter by service
        service = request.query_params.get('service', None)
        if service:
            queryset = queryset.filter(services_offered__contains=service)
        
        # Filter by product
        product = request.query_params.get('product', None)
        if product:
            queryset = queryset.filter(products_offered__contains=product)
        
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def verify(self, request, pk=None):
        """
        Verify a vendor (admin only)
        POST /api/vendors/{id}/verify/
        """
        if not request.user.is_staff:
            return Response(
                {'error': 'Permission denied'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        vendor = self.get_object()
        vendor.is_verified = True
        from django.utils import timezone
        vendor.verification_date = timezone.now()
        vendor.save()
        
        return Response({
            'message': 'Vendor verified successfully',
            'vendor_id': vendor.id,
            'verified_at': vendor.verification_date
        })
    
    @action(detail=True, methods=['post'])
    def upload_documents(self, request, pk=None):
        """
        Upload vendor documents
        POST /api/vendors/{id}/upload_documents/
        """
        vendor = self.get_object()
        
        # Handle OEM authorization letter
        if 'oem_authorization' in request.FILES:
            vendor.oem_authorization_letters = request.FILES['oem_authorization']
        
        # Handle cancelled cheque
        if 'cancelled_cheque' in request.FILES:
            vendor.cancelled_cheque = request.FILES['cancelled_cheque']
        
        vendor.save()
        
        return Response({
            'message': 'Documents uploaded successfully'
        })


# ==================== SOLAR LEAD VIEWS ====================

class SolarLeadViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Solar Leads
    
    list: GET /api/leads/
    retrieve: GET /api/leads/{id}/
    create: POST /api/leads/
    update: PUT /api/leads/{id}/
    partial_update: PATCH /api/leads/{id}/
    destroy: DELETE /api/leads/{id}/
    """
    queryset = SolarLead.objects.all().select_related('solar_user', 'assigned_vendor')
    serializer_class = SolarLeadSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        """Filter leads based on user type"""
        user = self.request.user
        
        if user.is_staff or user.is_superuser:
            return SolarLead.objects.all()
        
        # Check if user is a solar user
        try:
            solar_user = SolarUser.objects.get(user=user)
            return SolarLead.objects.filter(solar_user=solar_user)
        except SolarUser.DoesNotExist:
            pass
        
        # Check if user is a vendor
        try:
            vendor = SolarVendor.objects.get(user=user)
            return SolarLead.objects.filter(assigned_vendor=vendor)
        except SolarVendor.DoesNotExist:
            pass
        
        return SolarLead.objects.none()
    
    @action(detail=True, methods=['post'])
    def assign_vendor(self, request, pk=None):
        """
        Assign a vendor to a lead (admin/staff only)
        POST /api/leads/{id}/assign_vendor/
        Body: {"vendor_id": 123}
        """
        if not request.user.is_staff:
            return Response(
                {'error': 'Permission denied'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        lead = self.get_object()
        vendor_id = request.data.get('vendor_id')
        
        if not vendor_id:
            return Response(
                {'error': 'vendor_id is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            vendor = SolarVendor.objects.get(id=vendor_id)
            lead.assigned_vendor = vendor
            lead.status = 'contacted'
            lead.save()
            
            return Response({
                'message': 'Vendor assigned successfully',
                'vendor': vendor.legal_entity_name
            })
        except SolarVendor.DoesNotExist:
            return Response(
                {'error': 'Vendor not found'},
                status=status.HTTP_404_NOT_FOUND
            )
    
    @action(detail=True, methods=['post'])
    def update_status(self, request, pk=None):
        """
        Update lead status
        POST /api/leads/{id}/update_status/
        Body: {"status": "qualified", "notes": "Customer interested"}
        """
        lead = self.get_object()
        new_status = request.data.get('status')
        notes = request.data.get('notes', '')
        
        if not new_status:
            return Response(
                {'error': 'status is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        lead.status = new_status
        if notes:
            lead.notes = f"{lead.notes}\n{notes}" if lead.notes else notes
        
        if new_status in ['won', 'lost']:
            from django.utils import timezone
            lead.closed_at = timezone.now()
        
        lead.save()
        
        return Response({
            'message': 'Lead status updated',
            'new_status': new_status
        })


# ==================== SOLAR QUOTATION VIEWS ====================

class SolarQuotationViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Solar Quotations
    
    list: GET /api/quotations/
    retrieve: GET /api/quotations/{id}/
    create: POST /api/quotations/
    update: PUT /api/quotations/{id}/
    partial_update: PATCH /api/quotations/{id}/
    destroy: DELETE /api/quotations/{id}/
    """
    queryset = SolarQuotation.objects.all().select_related('lead', 'vendor')
    serializer_class = SolarQuotationSerializer
    permission_classes = [IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser, JSONParser]
    
    def get_queryset(self):
        """Filter quotations based on user type"""
        user = self.request.user
        
        if user.is_staff or user.is_superuser:
            return SolarQuotation.objects.all()
        
        # Check if user is a vendor
        try:
            vendor = SolarVendor.objects.get(user=user)
            return SolarQuotation.objects.filter(vendor=vendor)
        except SolarVendor.DoesNotExist:
            pass
        
        # Check if user is a solar user
        try:
            solar_user = SolarUser.objects.get(user=user)
            return SolarQuotation.objects.filter(lead__solar_user=solar_user)
        except SolarUser.DoesNotExist:
            pass
        
        return SolarQuotation.objects.none()
    
    @action(detail=True, methods=['post'])
    def accept(self, request, pk=None):
        """
        Accept a quotation
        POST /api/quotations/{id}/accept/
        """
        quotation = self.get_object()
        
        quotation.status = 'accepted'
        from django.utils import timezone
        quotation.accepted_at = timezone.now()
        quotation.save()
        
        # Update lead status
        quotation.lead.status = 'won'
        quotation.lead.save()
        
        return Response({
            'message': 'Quotation accepted successfully',
            'quotation_number': quotation.quotation_number
        })
    
    @action(detail=True, methods=['post'])
    def reject(self, request, pk=None):
        """
        Reject a quotation
        POST /api/quotations/{id}/reject/
        Body: {"reason": "Price too high"}
        """
        quotation = self.get_object()
        reason = request.data.get('reason', 'No reason provided')
        
        quotation.status = 'rejected'
        quotation.save()
        
        # Add note to lead
        quotation.lead.notes = f"{quotation.lead.notes}\nQuotation rejected: {reason}" if quotation.lead.notes else f"Quotation rejected: {reason}"
        quotation.lead.save()
        
        return Response({
            'message': 'Quotation rejected',
            'reason': reason
        })


# ==================== UTILITY VIEWS ====================

@api_view(['GET'])
@permission_classes([AllowAny])
def get_choices(request):
    """
    Get all choice options for frontend dropdowns
    GET /api/choices/
    """
    serializer = ChoicesSerializer({})
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def dashboard_stats(request):
    """
    Get dashboard statistics
    GET /api/dashboard/stats/
    """
    user = request.user
    
    stats = {}
    
    # Check if vendor
    try:
        vendor = SolarVendor.objects.get(user=user)
        stats = {
            'type': 'vendor',
            'total_leads': SolarLead.objects.filter(assigned_vendor=vendor).count(),
            'active_leads': SolarLead.objects.filter(assigned_vendor=vendor, status__in=['contacted', 'qualified', 'proposal_sent', 'negotiation']).count(),
            'won_leads': SolarLead.objects.filter(assigned_vendor=vendor, status='won').count(),
            'total_quotations': SolarQuotation.objects.filter(vendor=vendor).count(),
            'pending_quotations': SolarQuotation.objects.filter(vendor=vendor, status='sent').count(),
        }
    except SolarVendor.DoesNotExist:
        pass
    
    # Check if solar user
    try:
        solar_user = SolarUser.objects.get(user=user)
        stats = {
            'type': 'user',
            'total_leads': SolarLead.objects.filter(solar_user=solar_user).count(),
            'active_leads': SolarLead.objects.filter(solar_user=solar_user, status__in=['new', 'contacted', 'qualified']).count(),
            'quotations_received': SolarQuotation.objects.filter(lead__solar_user=solar_user).count(),
            'recommended_system_size': str(solar_user.recommended_system_size) if solar_user.recommended_system_size else None,
        }
    except SolarUser.DoesNotExist:
        pass
    
    return Response(stats)