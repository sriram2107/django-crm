from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django_filters.rest_framework import DjangoFilterBackend
from django.utils import timezone
from django.db.models import Q

from .solar_models import SolarUser, SolarVendor, SolarLead, SolarQuotation
from .solar_serializers import (
    SolarUserSerializer,
    SolarVendorSerializer, SolarVendorListSerializer,
    SolarLeadSerializer, SolarLeadListSerializer,
    SolarQuotationSerializer, SolarQuotationListSerializer,
    QuotationStatusUpdateSerializer
)


class SolarUserViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Solar Users (Customers)
    
    list: Get all solar users
    retrieve: Get a specific solar user
    create: Create a new solar user
    update: Update a solar user
    partial_update: Partially update a solar user
    destroy: Delete a solar user
    """
    queryset = SolarUser.objects.all()
    serializer_class = SolarUserSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['state', 'connection_type', 'property_ownership']
    search_fields = ['user__first_name', 'user__last_name', 'user__email', 'phone_number']
    ordering_fields = ['created_at', 'monthly_bill']
    ordering = ['-created_at']
    
    @action(detail=False, methods=['get'])
    def my_profile(self, request):
        """Get the current user's solar user profile"""
        try:
            solar_user = SolarUser.objects.get(user=request.user)
            serializer = self.get_serializer(solar_user)
            return Response(serializer.data)
        except SolarUser.DoesNotExist:
            return Response(
                {'error': 'Solar user profile not found'},
                status=status.HTTP_404_NOT_FOUND
            )
    
    @action(detail=True, methods=['post'])
    def upload_bill(self, request, pk=None):
        """Upload electricity bill for a solar user"""
        solar_user = self.get_object()
        if 'electricity_bill' not in request.FILES:
            return Response(
                {'error': 'No file provided'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        solar_user.electricity_bill = request.FILES['electricity_bill']
        solar_user.save()
        
        serializer = self.get_serializer(solar_user)
        return Response(serializer.data)


class SolarVendorViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Solar Vendors
    
    list: Get all vendors (public)
    retrieve: Get a specific vendor
    create: Register as a vendor
    update: Update vendor profile
    partial_update: Partially update vendor profile
    """
    queryset = SolarVendor.objects.all()
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = [
        'entity_type', 'is_active', 'is_verified', 'coverage_type',
        'reg_state', 'primary_roles'
    ]
    search_fields = [
        'legal_entity_name', 'trade_brand_name', 'reg_city', 
        'reg_district', 'reg_state'
    ]
    ordering_fields = ['created_at', 'years_of_experience', 'total_installed_capacity']
    ordering = ['-created_at']
    
    def get_serializer_class(self):
        """Use lighter serializer for list view"""
        if self.action == 'list':
            return SolarVendorListSerializer
        return SolarVendorSerializer
    
    def get_permissions(self):
        """Allow public access to list and retrieve"""
        if self.action in ['list', 'retrieve']:
            return [AllowAny()]
        return [IsAuthenticated()]
    
    @action(detail=False, methods=['get'])
    def my_profile(self, request):
        """Get the current user's vendor profile"""
        try:
            vendor = SolarVendor.objects.get(user=request.user)
            serializer = SolarVendorSerializer(vendor)
            return Response(serializer.data)
        except SolarVendor.DoesNotExist:
            return Response(
                {'error': 'Vendor profile not found'},
                status=status.HTTP_404_NOT_FOUND
            )
    
    @action(detail=False, methods=['get'])
    def verified_vendors(self, request):
        """Get list of verified vendors"""
        vendors = self.queryset.filter(is_verified=True, is_active=True)
        
        # Apply filters if provided
        state = request.query_params.get('state')
        role = request.query_params.get('role')
        
        if state:
            vendors = vendors.filter(states_covered__contains=state)
        if role:
            vendors = vendors.filter(primary_roles__contains=role)
        
        page = self.paginate_queryset(vendors)
        serializer = SolarVendorListSerializer(page, many=True)
        return self.get_paginated_response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def upload_documents(self, request, pk=None):
        """Upload vendor documents"""
        vendor = self.get_object()
        
        if 'cancelled_cheque' in request.FILES:
            vendor.cancelled_cheque = request.FILES['cancelled_cheque']
        if 'oem_authorization_letters' in request.FILES:
            vendor.oem_authorization_letters = request.FILES['oem_authorization_letters']
        
        vendor.save()
        serializer = self.get_serializer(vendor)
        return Response(serializer.data)


class SolarLeadViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Solar Leads
    
    list: Get all leads
    retrieve: Get a specific lead
    create: Create a new lead
    update: Update a lead
    partial_update: Partially update a lead
    destroy: Delete a lead
    """
    queryset = SolarLead.objects.all()
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['status', 'priority', 'lead_source', 'assigned_to']
    search_fields = ['customer__user__first_name', 'customer__user__last_name', 'notes']
    ordering_fields = ['created_at', 'updated_at', 'expected_closure_date', 'estimated_value']
    ordering = ['-created_at']
    
    def get_serializer_class(self):
        """Use lighter serializer for list view"""
        if self.action == 'list':
            return SolarLeadListSerializer
        return SolarLeadSerializer
    
    def get_queryset(self):
        """Filter leads based on user role"""
        user = self.request.user
        queryset = super().get_queryset()
        
        # If user is a vendor, show only their assigned leads
        if hasattr(user, 'solar_vendor_profile'):
            queryset = queryset.filter(assigned_to=user.solar_vendor_profile)
        
        # If user is a customer, show only their leads
        elif hasattr(user, 'solar_user_profile'):
            queryset = queryset.filter(customer=user.solar_user_profile)
        
        return queryset
    
    @action(detail=False, methods=['get'])
    def my_leads(self, request):
        """Get leads for the current user"""
        queryset = self.get_queryset()
        
        # Apply additional filters
        status_filter = request.query_params.get('status')
        if status_filter:
            queryset = queryset.filter(status=status_filter)
        
        page = self.paginate_queryset(queryset)
        serializer = SolarLeadListSerializer(page, many=True)
        return self.get_paginated_response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def assign_vendor(self, request, pk=None):
        """Assign a vendor to a lead"""
        lead = self.get_object()
        vendor_id = request.data.get('vendor_id')
        
        if not vendor_id:
            return Response(
                {'error': 'vendor_id is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            vendor = SolarVendor.objects.get(id=vendor_id, is_active=True)
            lead.assigned_to = vendor
            lead.status = 'contacted'
            lead.save()
            
            serializer = self.get_serializer(lead)
            return Response(serializer.data)
        except SolarVendor.DoesNotExist:
            return Response(
                {'error': 'Vendor not found or inactive'},
                status=status.HTTP_404_NOT_FOUND
            )
    
    @action(detail=True, methods=['post'])
    def update_status(self, request, pk=None):
        """Update lead status"""
        lead = self.get_object()
        new_status = request.data.get('status')
        
        if not new_status:
            return Response(
                {'error': 'status is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Validate status
        valid_statuses = [choice[0] for choice in SolarLead.STATUS_CHOICES]
        if new_status not in valid_statuses:
            return Response(
                {'error': f'Invalid status. Must be one of: {", ".join(valid_statuses)}'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        lead.status = new_status
        if request.data.get('notes'):
            lead.notes = request.data['notes']
        lead.save()
        
        serializer = self.get_serializer(lead)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def dashboard_stats(self, request):
        """Get dashboard statistics for leads"""
        queryset = self.get_queryset()
        
        stats = {
            'total_leads': queryset.count(),
            'new_leads': queryset.filter(status='new').count(),
            'qualified_leads': queryset.filter(status='qualified').count(),
            'won_leads': queryset.filter(status='won').count(),
            'lost_leads': queryset.filter(status='lost').count(),
            'total_estimated_value': sum(
                lead.estimated_value or 0 for lead in queryset
            ),
        }
        
        return Response(stats)


class SolarQuotationViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Solar Quotations
    
    list: Get all quotations
    retrieve: Get a specific quotation
    create: Create a new quotation
    update: Update a quotation
    partial_update: Partially update a quotation
    destroy: Delete a quotation
    """
    queryset = SolarQuotation.objects.all()
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['status', 'vendor', 'customer', 'lead']
    search_fields = ['quotation_number', 'customer__user__first_name', 'vendor__legal_entity_name']
    ordering_fields = ['created_at', 'sent_date', 'total_amount']
    ordering = ['-created_at']
    
    def get_serializer_class(self):
        """Use lighter serializer for list view"""
        if self.action == 'list':
            return SolarQuotationListSerializer
        return SolarQuotationSerializer
    
    def get_queryset(self):
        """Filter quotations based on user role"""
        user = self.request.user
        queryset = super().get_queryset()
        
        # If user is a vendor, show only their quotations
        if hasattr(user, 'solar_vendor_profile'):
            queryset = queryset.filter(vendor=user.solar_vendor_profile)
        
        # If user is a customer, show only their quotations
        elif hasattr(user, 'solar_user_profile'):
            queryset = queryset.filter(customer=user.solar_user_profile)
        
        return queryset
    
    @action(detail=True, methods=['post'])
    def send_quotation(self, request, pk=None):
        """Send quotation to customer"""
        quotation = self.get_object()
        
        if quotation.status != 'draft':
            return Response(
                {'error': 'Only draft quotations can be sent'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        quotation.status = 'sent'
        quotation.sent_date = timezone.now()
        quotation.save()
        
        # TODO: Send email notification to customer
        
        serializer = self.get_serializer(quotation)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def accept_quotation(self, request, pk=None):
        """Accept a quotation (customer action)"""
        quotation = self.get_object()
        
        if quotation.status not in ['sent', 'viewed']:
            return Response(
                {'error': 'Only sent/viewed quotations can be accepted'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        quotation.status = 'accepted'
        quotation.accepted_date = timezone.now()
        quotation.save()
        
        # Update related lead status if exists
        if quotation.lead:
            quotation.lead.status = 'won'
            quotation.lead.save()
        
        serializer = self.get_serializer(quotation)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def reject_quotation(self, request, pk=None):
        """Reject a quotation (customer action)"""
        quotation = self.get_object()
        
        if quotation.status not in ['sent', 'viewed']:
            return Response(
                {'error': 'Only sent/viewed quotations can be rejected'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        quotation.status = 'rejected'
        quotation.save()
        
        serializer = self.get_serializer(quotation)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def my_quotations(self, request):
        """Get quotations for the current user"""
        queryset = self.get_queryset()
        
        # Apply status filter if provided
        status_filter = request.query_params.get('status')
        if status_filter:
            queryset = queryset.filter(status=status_filter)
        
        page = self.paginate_queryset(queryset)
        serializer = SolarQuotationListSerializer(page, many=True)
        return self.get_paginated_response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def dashboard_stats(self, request):
        """Get dashboard statistics for quotations"""
        queryset = self.get_queryset()
        
        stats = {
            'total_quotations': queryset.count(),
            'draft_quotations': queryset.filter(status='draft').count(),
            'sent_quotations': queryset.filter(status='sent').count(),
            'accepted_quotations': queryset.filter(status='accepted').count(),
            'rejected_quotations': queryset.filter(status='rejected').count(),
            'total_quoted_amount': sum(
                q.total_amount for q in queryset
            ),
            'total_accepted_amount': sum(
                q.total_amount for q in queryset.filter(status='accepted')
            ),
        }
        
        return Response(stats)