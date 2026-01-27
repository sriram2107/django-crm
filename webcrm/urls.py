# webcrm/urls.py

from django.contrib import admin
from django.contrib.admin.views.decorators import staff_member_required
from django.urls import include, path
from django.conf import settings
from django.conf.urls.static import static
from django.conf.urls.i18n import i18n_patterns
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
    SpectacularRedocView
)

from common.views.favicon import FaviconRedirect
from crm.views.contact_form import contact_form
from massmail.views.get_oauth2_tokens import get_refresh_token


# ========== NON-i18n URLs (No language prefix) ==========
# These URLs are accessible without /en/ prefix
urlpatterns = [
    path("i18n/", include("django.conf.urls.i18n")),
    path("favicon.ico", FaviconRedirect.as_view()),
    path("voip/", include("voip.urls")),
    path(
        "OAuth-2/authorize/",
        staff_member_required(get_refresh_token),
        name="get_refresh_token",
    ),
    
    # ========== SOLAR PLATFORM API (No language prefix) ==========
    # API Schema & Documentation
    path("api/schema/", SpectacularAPIView.as_view(), name="api-schema"),
    path(
        "api/schema/swagger-ui/",
        SpectacularSwaggerView.as_view(url_name="api-schema"),
        name="swagger-ui"
    ),
    path(
        "api/schema/redoc/",
        SpectacularRedocView.as_view(url_name="api-schema"),
        name="redoc"
    ),
    
    # API Endpoints (without language prefix)
    path("api/v1/", include("crm.api_urls")),
]

# Media files
urlpatterns += static(
    settings.MEDIA_URL,
    document_root=settings.MEDIA_ROOT
)

# Rosetta (translation interface)
if "rosetta" in settings.INSTALLED_APPS:
    urlpatterns += [
        path("rosetta/", include("rosetta.urls")),
    ]

# ========== i18n URLs (With language prefix like /en/) ==========
# These URLs require language prefix
urlpatterns += i18n_patterns(
    # CRM and related apps
    path(settings.SECRET_CRM_PREFIX, include("common.urls")),
    path(settings.SECRET_CRM_PREFIX, include("crm.urls")),
    path(settings.SECRET_CRM_PREFIX, include("massmail.urls")),
    path(settings.SECRET_CRM_PREFIX, include("tasks.urls")),
    
    # Admin panel
    path(settings.SECRET_ADMIN_PREFIX, admin.site.urls),
    
    # Contact form
    path("contact-form/<uuid:uuid>/", contact_form, name="contact_form"),
)

# Static files (only in development)
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)