from django.apps import apps
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from crm.site.crmadminsite import crm_site
from django.urls import path, include
from django.views.generic.detail import DetailView

# --- API & Documentation Imports ---
from rest_framework.routers import DefaultRouter
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

# --- Import Standard CRM Views ---
from common.views.export_objects import export_objects_view
from crm.views.create_email import create_email
from crm.views.add_request import add_request
from crm.views.delete_duplicate_object import DeleteDuplicateObject
from crm.views.download_original_email import download_original_email
from crm.views.reply_email import reply_email
from crm.views.got_massmails import got_company_massmails
from crm.views.got_massmails import got_contacts_massmails
from crm.views.got_massmails import got_leads_massmails
from crm.views.view_original_email import view_original_email
from crm.views.change_owner_companies import change_owner_companies

# --- Import New API Views ---
from crm.views import (
    VendorViewSet, 
    SolarUserViewSet,
    # Commented out - these ViewSets don't exist yet
    # StateViewSet, RoleViewSet,
    # CapabilityViewSet, ProductTypeViewSet, ServiceViewSet, VendorDocumentViewSet
)

# ---------------------------------------------------------
# CRITICAL FIX: This namespace is required for the old dashboard
# ---------------------------------------------------------
app_name = 'site'

# ---------------------------------------------------------
# API Router Configuration
# ---------------------------------------------------------
router = DefaultRouter()
router.register(r'vendors', VendorViewSet)
router.register(r'solar-users', SolarUserViewSet)
# Commented out - these routes don't have ViewSets yet
# router.register(r'documents', VendorDocumentViewSet)
# router.register(r'states', StateViewSet)
# router.register(r'roles', RoleViewSet)
# router.register(r'capabilities', CapabilityViewSet)
# router.register(r'products', ProductTypeViewSet)
# router.register(r'services', ServiceViewSet)


urlpatterns = [
    # 1. Main Dashboard (Legacy CRM)
    path('', crm_site.urls),

    # 2. Standard CRM Features & Utilities
    path(
        'delete-duplicate/<int:content_type_id>/<int:object_id>/',
        login_required(DeleteDuplicateObject.as_view()),
        name='delete_duplicate'
    ),

    path('change-owner-companies/', login_required(change_owner_companies), name='change_owner_companies'),

    path(
        'export-objects/', staff_member_required(export_objects_view),
        name="export_objects"
    ),

    path(
        'create-email/<int:object_id>',
        staff_member_required(create_email),
        name='create_email'
    ),
    path('reply_email/<int:object_id>/', staff_member_required(reply_email), name='reply_email'),

    path(
        'print-email/<int:object_id>',
        staff_member_required(DetailView.as_view(
            model=apps.get_model('crm', 'CrmEmail'),
            pk_url_kwarg='object_id',
            template_name='crm/print_email.html'
        )),
        name='print_email'
    ),
    path(
        'print-request/<int:object_id>',
        staff_member_required(DetailView.as_view(
            model=apps.get_model('crm', 'Request'),
            pk_url_kwarg='object_id',
            template_name='crm/print_request.html'
        )),
        name='print_request'
    ),
    path('add-request/', add_request, name='add_request'),
    path(
        'got-contacts-massmails/<int:object_id>/',
        staff_member_required(got_contacts_massmails),
        name='got_contacts_massmails'
    ),
    path(
        'got-company-massmails/<int:object_id>/',
        staff_member_required(got_company_massmails),
        name='got_company_massmails'
    ),
    path(
        'got-leads-massmails/<int:object_id>/',
        staff_member_required(got_leads_massmails),
        name='got_leads_massmails'
    ),
    path(
        'view-original-email/<int:object_id>/',
        staff_member_required(view_original_email),
        name='view_original_email'
    ),
    path(
        'view-original-email-uid/<int:ea_id>/<int:uid>/',
        staff_member_required(view_original_email),
        name='view_original_email_uid'
    ),
    
    # Include Massmail URLs
    path('', include('massmail.urls')),
    
    path(
        'download-original-email/<int:object_id>/',
        staff_member_required(download_original_email),
        name='download_original_email'
    ),

    # 3. New API & Documentation Endpoints
    path('api/', include(router.urls)),
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    # Note: We use 'site:schema' because we are inside the 'site' namespace
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='site:schema'), name='swagger-ui'),
]

