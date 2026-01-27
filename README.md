# TerraRex Energy - Solar Platform CRM

Complete solar installation management platform with customer onboarding, vendor management, lead tracking, and quotation system.

## 🌟 Features

- **Solar User Management**: Customer registration with electricity bill analysis
- **Vendor Onboarding**: Complete vendor registration and verification system
- **Lead Management**: Track and assign solar installation leads
- **Quotation System**: Generate and manage quotations
- **REST API**: Complete API with JWT authentication
- **Admin Panel**: Comprehensive Django admin interface
- **Interactive API Docs**: Swagger/OpenAPI documentation

## 📋 Prerequisites

- Python 3.8+
- MySQL 5.7+ or 8.0+
- pip (Python package manager)

## 🚀 Installation Guide

### Step 1: Clone the Repository

```bash
git clone https://github.com/Rishabh-user/terrarexenergy.git
```

### Step 2: Create Virtual Environment

```bash
# Create virtual environment
python -m venv myvenv

# Activate virtual environment
# Windows:
myvenv\Scripts\activate
# macOS/Linux:
source myvenv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Database Setup

```bash
# Create MySQL database
mysql -u root -p
CREATE DATABASE terrarex_energy_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
EXIT;

# Update database credentials in webcrm/settings.py
# DATABASES = {
#     'default': {
#         'ENGINE': 'django.db.backends.mysql',
#         'NAME': 'terrarex_energy_db',
#         'USER': 'your_mysql_user',
#         'PASSWORD': 'your_mysql_password',
#         'HOST': 'localhost',
#         'PORT': '3306',
#     }
# }
```

### Step 5: Run Migrations

```bash
python manage.py migrate --fake-initial
```

### Step 6: Load Initial Data (Optional)

```bash
python manage.py setupdata
```

### Step 7: Create Superuser

```bash
python manage.py createsuperuser
```

### Step 8: Start Development Server

```bash
python manage.py runserver
```

## 🔗 Access Points

### Web Interfaces

| Interface | URL | Purpose |
|-----------|-----|---------|
| CRM Site | http://127.0.0.1:8000/en/123/ | Main CRM interface |
| Admin Panel | http://127.0.0.1:8000/en/456-admin/ | Administrator interface |
| API Documentation | http://127.0.0.1:8000/api/v1/docs/ | Interactive Swagger UI |

### Default Credentials

**Superuser:**
- Username: `superuser`
- Password: `Sri@18113`

**Vendor (Test Account):**
- Username: `vendor`
- Password: `ven12345678`

> ⚠️ **Security Note**: Change these credentials in production!

## 📡 API Documentation

### Authentication Flow

1. **Register** a new user or vendor
2. **Login** to get JWT access token
3. **Authorize** in Swagger UI: Click "Authorize" → Enter `Bearer <your_token>`
4. **Make requests** to protected endpoints

### API Endpoints

#### 🔐 Authentication

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/v1/auth/register/user/` | Register solar user |
| POST | `/api/v1/auth/register/vendor/` | Register solar vendor |
| POST | `/api/v1/auth/login/` | Login and get JWT token |
| POST | `/api/v1/auth/logout/` | Logout |
| POST | `/api/v1/auth/refresh/` | Refresh access token |

#### 👥 Solar Users

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/users/` | List all solar users |
| POST | `/api/v1/users/` | Create new user |
| GET | `/api/v1/users/{id}/` | Get user details |
| PUT | `/api/v1/users/{id}/` | Update user |
| PATCH | `/api/v1/users/{id}/` | Partial update |
| DELETE | `/api/v1/users/{id}/` | Delete user |
| GET | `/api/v1/users/me/` | Get current user profile |

#### 🏢 Vendors

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/vendors/` | List all vendors |
| POST | `/api/v1/vendors/` | Create new vendor |
| GET | `/api/v1/vendors/{id}/` | Get vendor details |
| PUT | `/api/v1/vendors/{id}/` | Update vendor |
| PATCH | `/api/v1/vendors/{id}/` | Partial update |
| DELETE | `/api/v1/vendors/{id}/` | Delete vendor |

#### 📊 Leads

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/leads/` | List all leads |
| POST | `/api/v1/leads/` | Create new lead |
| GET | `/api/v1/leads/{id}/` | Get lead details |
| PUT | `/api/v1/leads/{id}/` | Update lead |
| DELETE | `/api/v1/leads/{id}/` | Delete lead |

#### 💰 Quotations

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/quotations/` | List all quotations |
| POST | `/api/v1/quotations/` | Create quotation |
| GET | `/api/v1/quotations/{id}/` | Get quotation details |
| PUT | `/api/v1/quotations/{id}/` | Update quotation |
| DELETE | `/api/v1/quotations/{id}/` | Delete quotation |

#### 🔧 Utilities

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/choices/` | Get dropdown choices |
| GET | `/api/v1/dashboard/stats/` | Dashboard statistics |

## 🧪 Testing the API

### Using Swagger UI

1. Visit http://127.0.0.1:8000/api/v1/docs/
2. Register a new user:
   ```json
   POST /api/v1/auth/register/user/
   {
     "username": "test_user",
     "email": "test@example.com",
     "password": "SecurePass123",
     "confirm_password": "SecurePass123",
     "full_name": "Test User",
     "mobile_number": "9876543210"
   }
   ```
3. Login to get token:
   ```json
   POST /api/v1/auth/login/
   {
     "username": "test_user",
     "password": "SecurePass123"
   }
   ```
4. Copy the `access` token from response
5. Click "Authorize" button at top
6. Enter: `Bearer eyJ0eXAiOiJKV1QiLCJhbGc...`
7. Test protected endpoints!

### Using cURL

```bash
# Register
curl -X POST http://127.0.0.1:8000/api/v1/auth/register/user/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "test_user",
    "email": "test@example.com",
    "password": "SecurePass123",
    "confirm_password": "SecurePass123"
  }'

# Login
curl -X POST http://127.0.0.1:8000/api/v1/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "test_user",
    "password": "SecurePass123"
  }'

# Get user profile (use token from login response)
curl -X GET http://127.0.0.1:8000/api/v1/users/me/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN_HERE"
```

## 🏗️ Project Structure

```
terrarex-energy/
├── crm/                    # Main CRM app
│   ├── models.py          # Core CRM models
│   ├── solar_models.py    # Solar platform models
│   ├── api_views.py       # API ViewSets
│   ├── serializers.py     # API serializers
│   ├── admin.py           # Admin interface
│   └── urls.py            # URL routing
├── webcrm/                # Project settings
│   ├── settings.py        # Django settings
│   └── urls.py            # Main URL config
├── requirements.txt       # Python dependencies
└── manage.py             # Django management
```

## 🛠️ Tech Stack

- **Backend**: Django 5.2.9
- **API**: Django REST Framework
- **Authentication**: Simple JWT
- **API Docs**: drf-spectacular (OpenAPI 3.0)
- **Database**: MySQL 8.0
- **Admin**: Django Admin + Custom CRM Admin

## 📝 Environment Variables

Create a `.env` file in the project root:

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
DATABASE_NAME=terrarex_energy_db
DATABASE_USER=root
DATABASE_PASSWORD=your-db-password
DATABASE_HOST=localhost
DATABASE_PORT=3306
ALLOWED_HOSTS=localhost,127.0.0.1
```

## 🚀 Deployment

### Production Checklist

- [ ] Set `DEBUG = False` in settings.py
- [ ] Update `SECRET_KEY` with secure random value
- [ ] Configure `ALLOWED_HOSTS`
- [ ] Set up proper database credentials
- [ ] Configure static files serving
- [ ] Set up HTTPS/SSL
- [ ] Configure CORS for frontend domain
- [ ] Enable database backups
- [ ] Set up error monitoring (Sentry)
- [ ] Configure email settings

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open Pull Request

## 📄 License

This project is licensed under the MIT License - see LICENSE file for details.

## 👥 Authors

- **TerraRex Energy Team**

## 🆘 Support

For issues and questions:
- Create an issue on GitHub
- Email: support@terrarexenergy.com
- Documentation: https://docs.terrarexenergy.com

## 🎉 Acknowledgments

- Django Community
- Django REST Framework
- drf-spectacular for amazing API docs

---

**Made with ❤️ by TerraRex Energy**