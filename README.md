# Mfumo Parokia - Parish Management System

A Django-based Parish Management System designed for managing church operations, staff, finances, events, and community members.

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- MySQL Server
- pip (Python package manager)

### Installation Steps

#### 1. Clone the Repository
```bash
cd mfumo_parokia
```

#### 2. Create Virtual Environment
```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

#### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

#### 4. Configure Environment Variables
```bash
# Copy the example environment file
copy .env.example .env   # Windows
# or
cp .env.example .env     # macOS/Linux

# Edit .env with your settings (especially database credentials)
```

#### 5. Database Setup
```bash
# Create database in MySQL
mysql -u root -p
CREATE DATABASE mfumo_parokia_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
EXIT;

# Run migrations
python manage.py migrate
```

#### 6. Create Superuser (Admin)
```bash
python manage.py createsuperuser
# When prompted, enter username, email, and password
```

#### 7. Run Development Server
```bash
python manage.py runserver
```

Visit `http://localhost:8000` in your browser.

---

## 🔐 Default Login

- **Username**: (use the superuser created in step 6)
- **Password**: (use the password set in step 6)

---

## 📊 Dashboard Access by Role

| Role | URL | Features |
|------|-----|----------|
| Admin | `/accounts/dashboard/admin/` | Full system access, staff management |
| Secretary | `/accounts/dashboard/secretary/` | Scheduling, communications, member directory |
| Accountant | `/accounts/dashboard/accountant/` | Financial management, payroll, reports |
| Priest | `/accounts/dashboard/priest/` | Liturgy, services, pastoral care |
| Catechist | `/accounts/dashboard/catechist/` | Classes, students, attendance |
| Staff | `/accounts/dashboard/staff/` | Basic dashboard |

---

## 📁 Project Structure

```
mfumo_parokia/
├── manage.py                 # Django management script
├── requirements.txt          # Python dependencies
├── .env                      # Environment variables (local, not committed)
├── .env.example              # Template for .env
├── .gitignore                # Git ignore rules
│
├── mfumo_parokia/            # Project configuration
│   ├── settings.py           # Django settings
│   ├── urls.py               # Main URL configuration
│   ├── wsgi.py               # WSGI configuration
│   └── asgi.py               # ASGI configuration
│
├── accounts/                 # Authentication & authorization
│   ├── views.py              # Login, dashboards
│   ├── urls.py               # Account URLs
│   ├── models.py             # User models
│   ├── decorators.py         # Role-based decorators
│   └── middleware.py         # Session timeout middleware
│
├── wafanyakazi/              # Staff/Users management
│   ├── models.py             # CustomUser, Staff, AdminHOD
│   ├── admin.py              # Admin interface
│   └── urls.py               # Staff URLs
│
├── wanajumuiya/              # Community members
├── mali/                     # Financial management
├── fedha/                    # Funds/Donations
├── liturujia/                # Liturgy/Services
├── matukio/                  # Events
├── ripoti/                   # Reports
│
├── templates/
│   ├── registration/
│   │   └── login.html        # Login page
│   └── dashboards/           # Role-specific dashboards
│       ├── admin.html
│       ├── secretary.html
│       ├── accountant.html
│       ├── priest.html
│       ├── catechist.html
│       └── staff.html
│
├── static/                   # Static files (CSS, JS, Images)
└── media/                    # User uploads
```

---

## 🔒 Security Features

- ✅ Custom user authentication with role-based access
- ✅ Session inactivity timeout (1 hour)
- ✅ CSRF protection
- ✅ Password validation
- ✅ User activation/deactivation
- ✅ Role-based view decorators

---

## 🛠️ Useful Commands

```bash
# Create a new Django app
python manage.py startapp appname

# Run migrations
python manage.py migrate

# Create migration files
python manage.py makemigrations

# Create superuser
python manage.py createsuperuser

# Access Django shell
python manage.py shell

# Collect static files (production)
python manage.py collectstatic

# Run tests
python manage.py test
```

---

## 📱 Creating Users

### Via Django Admin
1. Login to `http://localhost:8000/admin/`
2. Navigate to **Wafanyakazi > Staff**
3. Click **Add Staff**
4. Fill in staff details
5. Create user account if needed

### Via Shell
```bash
python manage.py shell
from wafanyakazi.models import CustomUser, Staff
user = CustomUser.objects.create_user('username', 'email@example.com', 'password', user_type='STAFF')
staff = Staff.objects.create(user=user, full_name='John Doe', position='SECRETARY')
```

---

## 🐛 Troubleshooting

### Database Connection Error
- Check MySQL is running
- Verify database credentials in `.env`
- Ensure database exists

### Templates Not Found
- Verify `TEMPLATES['DIRS']` includes `BASE_DIR / 'templates'`
- Check template file exists in correct directory

### Module Not Found
- Ensure all dependencies installed: `pip install -r requirements.txt`
- Check Python path is correct

---

## 📞 Support

For issues or questions, refer to:
- [Django Documentation](https://docs.djangoproject.com/)
- [PROJECT_CONFIG_ANALYSIS.md](PROJECT_CONFIG_ANALYSIS.md) - Detailed configuration guide

---

## 📄 License

This project is configured and managed for parish use.

---

## ✅ Checklist - First Time Setup

- [ ] Python and MySQL installed
- [ ] Virtual environment created and activated
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] `.env` file created with database credentials
- [ ] Database created in MySQL
- [ ] Migrations run (`python manage.py migrate`)
- [ ] Superuser created (`python manage.py createsuperuser`)
- [ ] Development server started (`python manage.py runserver`)
- [ ] Login page accessible at `http://localhost:8000`
- [ ] Admin dashboard accessible after login
