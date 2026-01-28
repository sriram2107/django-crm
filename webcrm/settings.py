import os
import sys
from pathlib import Path
from datetime import datetime as dt, timedelta
from django.utils.translation import gettext_lazy as _

# Load environment variables for production
from dotenv import load_dotenv
load_dotenv()

from crm.settings import *          # NOQA
from common.settings import *       # NOQA
from tasks.settings import *        # NOQA
from voip.settings import *         # NOQA
from .datetime_settings import *    # NOQA

# ---- Django settings ---- #

# Build paths inside the project like this: os.path.join(BASE_DIR, ...)
BASE_DIR = Path(__file__).resolve().parent.parent

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = os.environ.get('SECRET_KEY', 'j1c=6$s-dh#$ywt@(q4cm=j&0c*!0x!e-qm6k1%yoliec(15tn')

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = os.environ.get('DEBUG', 'False') == 'True'

# ============================================================================
# ALLOWED_HOSTS - Updated for Railway
# ============================================================================
ALLOWED_HOSTS = os.environ.get('ALLOWED_HOSTS', 'localhost,127.0.0.1').split(',')

# Automatically add Railway domains in production
if not DEBUG:
    ALLOWED_HOSTS.extend([
        '.railway.app',  # Allows all Railway subdomains
        'terrarexenergy-production.up.railway.app',
    ])

# Remove empty strings from ALLOWED_HOSTS
ALLOWED_HOSTS = [host.strip() for host in ALLOWED_HOSTS if host.strip()]

# Database configuration
if 'DATABASE_URL' in os.environ:
    # Production - Railway PostgreSQL
    import dj_database_url
    DATABASES = {
        'default': dj_database_url.config(
            default=os.environ.get('DATABASE_URL'),
            conn_max_age=600,
            conn_health_checks=True,
        )
    }
else:
    # Local Development - MySQL
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.mysql',
            'PORT': '3306',
            'NAME': 'terrarex_energy_db',
            'USER': 'root',
            'PASSWORD': 'Sri@18113',
            'HOST': 'localhost',
        }
    }

EMAIL_HOST = '<specify host>'
EMAIL_HOST_PASSWORD = '<specify password>'
EMAIL_HOST_USER = 'crm@example.com'
EMAIL_PORT = 587
EMAIL_SUBJECT_PREFIX = 'CRM: '
EMAIL_USE_TLS = True

SERVER_EMAIL = 'test@example.com'
DEFAULT_FROM_EMAIL = 'test@example.com'

ADMINS = [("<Admin1>", "<admin1_box@example.com>")]

FORMS_URLFIELD_ASSUME_HTTPS = True

# Internationalization
LANGUAGE_CODE = 'en'
LANGUAGES = [
    ('ar', 'Arabic'),
    ('cs', 'Czech'),
    ('de', 'German'),
    ('el', 'Greek'),
    ('en', 'English'),
    ('es', 'Spanish'),
    ('fr', 'French'),
    ('he', 'Hebrew'),
    ('hi', 'Hindi'),
    ('id', 'Indonesian'),
    ('it', 'Italian'),
    ('ja', 'Japanese'),
    ('ko', 'Korean'),
    ('nl', 'Nederlands'),
    ('pl', 'Polish'),
    ('pt-br', 'Portuguese'),
    ('ro', 'Romanian'),
    ('ru', 'Russian'),
    ('tr', 'Turkish'),
    ('uk', 'Ukrainian'),
    ('vi', 'Vietnamese'),
    ('zh-hans', 'Chinese'),
]

TIME_ZONE = 'Asia/Kolkata'  # Changed to India timezone

USE_I18N = True
USE_TZ = True

LOCALE_PATHS = [
    BASE_DIR / 'locale',
]

LOGIN_URL = '/admin/login/'

# ============================================================================
# APPLICATION DEFINITION - JAZZMIN ADDED
# ============================================================================
INSTALLED_APPS = [
    'jazzmin',  # ← MUST BE FIRST (before django.contrib.admin)
    
    'django.contrib.sites',
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'crm.apps.CrmConfig',
    'massmail.apps.MassmailConfig',
    'analytics.apps.AnalyticsConfig',
    'help',
    'tasks.apps.TasksConfig',
    'chat.apps.ChatConfig',
    'voip',
    'common.apps.CommonConfig',
    'settings',
    'rest_framework',
    'corsheaders',
    'drf_spectacular',
    'rest_framework_simplejwt',
    'django_filters',
    'multiselectfield',
    'quality'
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',  # Add WhiteNoise for static files
    'django.contrib.sessions.middleware.SessionMiddleware',
    'corsheaders.middleware.CorsMiddleware',  # Moved CORS to top
    'django.middleware.locale.LocaleMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
    'common.utils.admin_redirect_middleware.AdminRedirectMiddleware',
    'common.utils.usermiddleware.UserMiddleware'
]

ROOT_URLCONF = 'webcrm.urls'

# ============================================================================
# TEMPLATES
# ============================================================================
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [
            BASE_DIR / 'templates',  # Keep for other templates if needed
        ],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'webcrm.wsgi.application'

# Password validation
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'
    }
]

# ============================================================================
# STATIC FILES - NO CUSTOM STATIC FILES NEEDED FOR JAZZMIN
# ============================================================================
STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'

# No custom static files needed for Jazzmin (unless adding logo/custom CSS)
STATICFILES_DIRS = []

MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# WhiteNoise static files configuration
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'

FIXTURE_DIRS = ['tests/fixtures']

MESSAGE_STORAGE = 'django.contrib.messages.storage.session.SessionStorage'

SITE_ID = 1

# Security settings for production
if not DEBUG:
    # Railway handles SSL termination, so we don't need Django to redirect
    SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
    SECURE_SSL_REDIRECT = False  # Railway handles this
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
    SECURE_HSTS_SECONDS = 31536000  # 1 year
    SECURE_HSTS_INCLUDE_SUBDOMAINS = True
    SECURE_HSTS_PRELOAD = True
else:
    SECURE_HSTS_SECONDS = 0
    SECURE_HSTS_INCLUDE_SUBDOMAINS = False
    SECURE_SSL_REDIRECT = False
    SESSION_COOKIE_SECURE = False
    CSRF_COOKIE_SECURE = False
    SECURE_HSTS_PRELOAD = False

X_FRAME_OPTIONS = "SAMEORIGIN"

# ---- CRM settings ---- #

SECRET_CRM_PREFIX = '123/'
SECRET_ADMIN_PREFIX = '456-admin/'
SECRET_LOGIN_PREFIX = '789-login/'

CRM_IP = "127.0.0.1"
CRM_REPLY_TO = ["'Do not reply' <crm@example.com>"]
NOT_ALLOWED_EMAILS = []

APP_ON_INDEX_PAGE = [
    'tasks', 'crm', 'analytics',
    'massmail', 'common', 'settings'
]

MODEL_ON_INDEX_PAGE = {
    'tasks': {
        'app_model_list': ['Task', 'Memo']
    },
    'crm': {
        'app_model_list': [
            'Request', 'Deal', 'Lead', 'Company',
            'CrmEmail', 'Payment', 'Shipment',
            # Solar Platform Models
            'SolarUser', 'SolarVendor', 'SolarLead', 'SolarQuotation'
        ]
    },
    'analytics': {
        'app_model_list': [
            'IncomeStat', 'RequestStat'
        ]
    },
    'massmail': {
        'app_model_list': [
            'MailingOut', 'EmlMessage'
        ]
    },
    'common': {
        'app_model_list': [
            'UserProfile', 'Reminder'
        ]
    },
    'settings': {
        'app_model_list': [
            'PublicEmailDomain', 'StopPhrase'
        ]
    },
}

VAT = 0

# OAuth 2.0
CLIENT_ID = ''
CLIENT_SECRET = ''
OAUTH2_DATA = {
    'smtp.gmail.com': {
        'scope': "https://mail.google.com/",
        'accounts_base_url': 'https://accounts.google.com',
        'auth_command': 'o/oauth2/auth',
        'token_command': 'o/oauth2/token',
    }
}
REDIRECT_URI = ''

# Google reCAPTCHA
GOOGLE_RECAPTCHA_SITE_KEY = ''
GOOGLE_RECAPTCHA_SECRET_KEY = ''

GEOIP = False
GEOIP_PATH = MEDIA_ROOT / 'geodb'

SHOW_USER_CURRENT_TIME_ZONE = False
NO_NAME_STR = _('Untitled')

LOAD_EXCHANGE_RATE = False
LOADING_EXCHANGE_RATE_TIME = "6:30"
LOAD_RATE_BACKEND = ""

MARK_PAYMENTS_THROUGH_REP = False

# Site headers
SITE_TITLE = 'TerraRex Energy CRM'
ADMIN_HEADER = "TerraRex Energy Admin"
ADMIN_TITLE = "TerraRex Energy CRM"
INDEX_TITLE = _('Main Menu')

MAILING = True

NAME_PREFIXES = [
    "Mr.", "Mrs.", "Ms.", "Miss", "Mx.", "Dr.", "Prof.", "Eng.", "Md.",
    "PhD", "Ph.D.", "Rev.", "Fr.", "Sr.", "Sra.", "Sir", "Lady", "Hon.",
    "Capt.", "Col.", "Lt.", "Maj.", "Gen.", "Judge", "Mister", "Mme.", "Mlle."
]

WEB_HELP = True

COPYRIGHT_STRING = f"TerraRex Energy Solar Platform. Copyright (c) {dt.now().year}"
PROJECT_NAME = "TerraRex Energy"
PROJECT_SITE = "https://terrarexenergy.com/"

TESTING = sys.argv[1:2] == ['test']
if TESTING:
    SECURE_SSL_REDIRECT = False
    LANGUAGE_CODE = 'en'
    LANGUAGES = [('en', ''), ('uk', '')]

# File upload settings
DATA_UPLOAD_MAX_MEMORY_SIZE = 10485760  # 10MB
FILE_UPLOAD_MAX_MEMORY_SIZE = 10485760  # 10MB

# ============================================================================
# REST FRAMEWORK & API SETTINGS
# ============================================================================

REST_FRAMEWORK = {
    'DEFAULT_SCHEMA_CLASS': 'drf_spectacular.openapi.AutoSchema',
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework_simplejwt.authentication.JWTAuthentication',
        'rest_framework.authentication.SessionAuthentication',
    ],
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticatedOrReadOnly',
    ],
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 100,
    'DEFAULT_FILTER_BACKENDS': [
        'django_filters.rest_framework.DjangoFilterBackend',
        'rest_framework.filters.SearchFilter',
        'rest_framework.filters.OrderingFilter',
    ],
    'DEFAULT_RENDERER_CLASSES': [
        'rest_framework.renderers.JSONRenderer',
        'rest_framework.renderers.BrowsableAPIRenderer',
    ],
}

# ============================================================================
# JWT SETTINGS
# ============================================================================

SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(hours=1),
    'REFRESH_TOKEN_LIFETIME': timedelta(days=7),
    'ROTATE_REFRESH_TOKENS': True,
    'BLACKLIST_AFTER_ROTATION': True,
    'UPDATE_LAST_LOGIN': True,
    'ALGORITHM': 'HS256',
    'SIGNING_KEY': SECRET_KEY,
    'AUTH_HEADER_TYPES': ('Bearer',),
    'AUTH_HEADER_NAME': 'HTTP_AUTHORIZATION',
    'USER_ID_FIELD': 'id',
    'USER_ID_CLAIM': 'user_id',
    'AUTH_TOKEN_CLASSES': ('rest_framework_simplejwt.tokens.AccessToken',),
    'TOKEN_TYPE_CLAIM': 'token_type',
}

# ============================================================================
# DRF SPECTACULAR SETTINGS (CLEAN - NO DUPLICATE AUTH)
# ============================================================================

SPECTACULAR_SETTINGS = {
    'TITLE': 'TerraRex Energy - Solar Platform API',
    'DESCRIPTION': '''
## 🌞 Solar Platform API Documentation

Complete REST API for managing solar users, vendors, leads, and quotations.

### 🔐 Authentication

This API uses **JWT (JSON Web Token)** authentication.

**How to authenticate:**

1. **Register** via `/api/v1/auth/register/user/` or `/api/v1/auth/register/vendor/`
2. **Login** via `/api/v1/auth/login/` to get your access token
3. Click the **"Authorize"** button below
4. Enter: `Bearer <your_access_token>`
5. Click **"Authorize"**

**Example:**
```
Bearer eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJ0b2tlbl90eXBlIjoiYWNjZXNzIiwiZXhwIjoxNzM...
```

### 🚀 Quick Start Example

```python
# 1. Register a new user
POST /api/v1/auth/register/user/
{
  "username": "john_solar",
  "email": "john@example.com",
  "password": "SecurePass123",
  "confirm_password": "SecurePass123"
}

# 2. Login to get tokens
POST /api/v1/auth/login/
{
  "username": "john_solar",
  "password": "SecurePass123"
}

# Response:
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}

# 3. Use the access token in all authenticated requests
GET /api/v1/users/me/
Headers: 
  Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGc...
```

### 🔄 Token Refresh

Access tokens expire after 1 hour. Use the refresh endpoint:

```python
POST /api/v1/auth/refresh/
{
  "refresh": "your_refresh_token_here"
}
```

### 📚 API Features

- ✅ User & Vendor Registration
- ✅ JWT Authentication
- ✅ Solar User Management
- ✅ Vendor Management
- ✅ Lead Tracking
- ✅ Quotation Generation
- ✅ Filtering & Search
- ✅ Pagination Support
    ''',
    'VERSION': '1.0.0',
    'SERVE_INCLUDE_SCHEMA': False,
    'COMPONENT_SPLIT_REQUEST': True,
    'SCHEMA_PATH_PREFIX': '/api/v1',
    
    # ===== CLEAN SECURITY CONFIGURATION (NO DUPLICATES) =====
    'APPEND_COMPONENTS': {
        'securitySchemes': {
            'Bearer': {
                'type': 'http',
                'scheme': 'bearer',
                'bearerFormat': 'JWT',
                'description': 'Enter your JWT token obtained from /api/v1/auth/login/'
            },
            'cookieAuth': {
                'type': 'apiKey',
                'in': 'cookie',
                'name': 'sessionid',
                'description': 'Session authentication for browsing API in browser'
            }
        }
    },
    
    # Only specify Bearer and cookieAuth - NO jwtAuth
    'SECURITY': [
        {'Bearer': []},
        {'cookieAuth': []},
    ],
    
    # API Organization Tags
    'TAGS': [
        {'name': 'Authentication', 'description': 'User authentication and registration'},
        {'name': 'Solar Users', 'description': 'Solar customer management'},
        {'name': 'Vendors', 'description': 'Solar vendor management'},
        {'name': 'Leads', 'description': 'Lead tracking and management'},
        {'name': 'Quotations', 'description': 'Quotation creation and management'},
        {'name': 'Utilities', 'description': 'Helper endpoints'},
    ],
    
    # UI Customization
    'SWAGGER_UI_SETTINGS': {
        'deepLinking': True,
        'persistAuthorization': True,
        'displayOperationId': False,
        'filter': True,
        'docExpansion': 'list',
        'defaultModelsExpandDepth': 3,
        'defaultModelExpandDepth': 3,
        'tagsSorter': 'alpha',
        'operationsSorter': 'alpha',
    },
    
    # Schema customization
    'PREPROCESSING_HOOKS': [],
    'POSTPROCESSING_HOOKS': [
        'webcrm.spectacular_hooks.remove_duplicate_jwt_auth',
    ],
    'ENUM_NAME_OVERRIDES': {},
    'ENUM_ADD_EXPLICIT_BLANK_NULL_CHOICE': True,
}

# ============================================================================
# CORS SETTINGS - Updated for Production
# ============================================================================

CORS_ALLOW_ALL_ORIGINS = False  # Security best practice

# Base CORS allowed origins
CORS_ALLOWED_ORIGINS = [
    "http://localhost:3000",
    "http://localhost:5173",
    "http://localhost:8080",
    "http://127.0.0.1:3000",
    "http://127.0.0.1:5173",
    "http://127.0.0.1:8080",
    "https://terrarexenergy.vercel.app",  # Your production frontend
]

# Add custom origins from environment variable
custom_origins = os.environ.get('CORS_ALLOWED_ORIGINS', '').split(',')
for origin in custom_origins:
    if origin.strip():
        CORS_ALLOWED_ORIGINS.append(origin.strip())

# Remove duplicates and empty strings
CORS_ALLOWED_ORIGINS = list(set([origin for origin in CORS_ALLOWED_ORIGINS if origin]))

CORS_ALLOW_CREDENTIALS = True

CORS_ALLOW_METHODS = [
    'DELETE',
    'GET',
    'OPTIONS',
    'PATCH',
    'POST',
    'PUT',
]

CORS_ALLOW_HEADERS = [
    'accept',
    'accept-encoding',
    'authorization',
    'content-type',
    'dnt',
    'origin',
    'user-agent',
    'x-csrftoken',
    'x-requested-with',
]

# ============================================================================
# CSRF SETTINGS - Updated for Production
# ============================================================================

# Base CSRF trusted origins
CSRF_TRUSTED_ORIGINS = [
    'http://localhost:3000',
    'http://localhost:5173',
    'http://localhost:8080',
    'http://127.0.0.1:3000',
    'http://127.0.0.1:5173',
    'http://127.0.0.1:8080',
    'https://terrarexenergy.vercel.app',  # Your production frontend
    'https://terrarexenergy-production.up.railway.app',  # Your Railway backend
]

# Add Railway domains automatically
if not DEBUG:
    CSRF_TRUSTED_ORIGINS.extend([
        'https://*.railway.app',
    ])

# Add custom origins from environment variable
custom_csrf_origins = os.environ.get('CSRF_TRUSTED_ORIGINS', '').split(',')
for origin in custom_csrf_origins:
    if origin.strip():
        CSRF_TRUSTED_ORIGINS.append(origin.strip())

# Remove duplicates and empty strings
CSRF_TRUSTED_ORIGINS = list(set([origin for origin in CSRF_TRUSTED_ORIGINS if origin]))

# ============================================================================
# DEFAULT AUTO FIELD
# ============================================================================

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# ============================================================================
# JAZZMIN CONFIGURATION - TerraRex Energy Solar Platform
# ============================================================================

JAZZMIN_SETTINGS = {
    # Title on the login screen and in the admin
    "site_title": "TerraRex Energy",
    "site_header": "TerraRex Energy Solar Platform",
    "site_brand": "TerraRex Energy",
    "site_logo": None,  # Path to your logo (optional)
    "login_logo": None,  # Logo for login page (optional)
    "login_logo_dark": None,
    
    # Welcome text on the login screen
    "welcome_sign": "Welcome to TerraRex Energy Solar Platform",
    
    # Copyright on the footer
    "copyright": "TerraRex Energy Ltd",
    
    # The model admin to search from the search bar
    "search_model": "crm.SolarUser",
    
    # Field name on user model that contains avatar
    "user_avatar": None,
    
    ############
    # Top Menu #
    ############
    
    # Links to put along the top menu
    "topmenu_links": [
        {"name": "Home", "url": "admin:index", "permissions": ["auth.view_user"]},
        {"name": "API Documentation", "url": "/api/schema/swagger-ui/", "new_window": True},
        {"model": "auth.User"},
        {"app": "crm"},
    ],
    
    #############
    # User Menu #
    #############
    
    # Additional links to include in the user menu
    "usermenu_links": [
        {"name": "API Docs", "url": "/api/schema/swagger-ui/", "new_window": True},
        {"model": "auth.user"}
    ],
    
    #############
    # Side Menu #
    #############
    
    # Whether to display the side menu
    "show_sidebar": True,
    
    # Whether to auto expand the menu
    "navigation_expanded": True,
    
    # Hide these apps when generating side menu
    "hide_apps": [],
    
    # Hide these models when generating side menu
    "hide_models": [],
    
    # List of apps to base side menu ordering off of
    "order_with_respect_to": ["crm", "tasks", "auth"],
    
    # Custom icons for side menu apps/models
    "icons": {
        "auth": "fas fa-users-cog",
        "auth.user": "fas fa-user",
        "auth.Group": "fas fa-users",
        
        # CRM Solar Models
        "crm.SolarUser": "fas fa-user-check",
        "crm.SolarVendor": "fas fa-building",
        "crm.SolarLead": "fas fa-chart-line",
        "crm.SolarQuotation": "fas fa-file-invoice-dollar",
        
        # Traditional CRM Models
        "crm.Request": "fas fa-envelope",
        "crm.Deal": "fas fa-handshake",
        "crm.Lead": "fas fa-user-plus",
        "crm.Company": "fas fa-industry",
        "crm.Contact": "fas fa-address-book",
        "crm.CrmEmail": "fas fa-at",
        "crm.Payment": "fas fa-money-bill-wave",
        "crm.Shipment": "fas fa-truck",
        
        # Tasks
        "tasks.Task": "fas fa-tasks",
        "tasks.Memo": "fas fa-sticky-note",
        
        # Analytics
        "analytics.IncomeStat": "fas fa-chart-pie",
        "analytics.RequestStat": "fas fa-chart-bar",
        
        # Massmail
        "massmail.MailingOut": "fas fa-paper-plane",
        "massmail.EmlMessage": "fas fa-envelope-open-text",
        
        # Common
        "common.UserProfile": "fas fa-user-circle",
        "common.Reminder": "fas fa-bell",
        
        # Settings
        "settings.PublicEmailDomain": "fas fa-globe",
        "settings.StopPhrase": "fas fa-ban",
    },
    
    # Icons that are used when one is not manually specified
    "default_icon_parents": "fas fa-chevron-circle-right",
    "default_icon_children": "fas fa-circle",
    
    #################
    # Related Modal #
    #################
    
    # Use modals instead of popups
    "related_modal_active": False,
    
    #############
    # UI Tweaks #
    #############
    
    # Relative paths to custom CSS/JS scripts
    "custom_css": None,
    "custom_js": None,
    
    # Whether to show the UI customizer on the sidebar
    "show_ui_builder": False,
    
    ###############
    # Change view #
    ###############
    
    # Render out the change view as a single form or tabs
    "changeform_format": "horizontal_tabs",
    
    # Override change forms
    "changeform_format_overrides": {
        "auth.user": "collapsible",
        "auth.group": "vertical_tabs",
    },
    
    # Add a language dropdown to the admin
    "language_chooser": True,
}

# ============================================================================
# JAZZMIN UI TWEAKS
# ============================================================================

JAZZMIN_UI_TWEAKS = {
    "navbar_small_text": False,
    "footer_small_text": False,
    "body_small_text": False,
    "brand_small_text": False,
    "brand_colour": "navbar-primary",
    "accent": "accent-primary",
    "navbar": "navbar-white navbar-light",
    "no_navbar_border": False,
    "navbar_fixed": True,
    "layout_boxed": False,
    "footer_fixed": False,
    "sidebar_fixed": True,
    "sidebar": "sidebar-dark-primary",
    "sidebar_nav_small_text": False,
    "sidebar_disable_expand": False,
    "sidebar_nav_child_indent": False,
    "sidebar_nav_compact_style": False,
    "sidebar_nav_legacy_style": False,
    "sidebar_nav_flat_style": False,
    
    # Theme options: default, cerulean, cosmo, cyborg, darkly, flatly, 
    # journal, litera, lumen, lux, materia, minty, pulse, sandstone, 
    # simplex, sketchy, slate, solar, spacelab, superhero, united, yeti
    "theme": "minty",  # Modern and clean - perfect for solar energy!
    
    "dark_mode_theme": None,
    "button_classes": {
        "primary": "btn-primary",
        "secondary": "btn-secondary",
        "info": "btn-info",
        "warning": "btn-warning",
        "danger": "btn-danger",
        "success": "btn-success"
    }
}