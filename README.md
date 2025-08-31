# 🌍 Django Travel Website

A modern travel booking website built with Django featuring dynamic destination listings, user authentication, and responsive design. Users can browse travel destinations, register/login accounts, and view detailed travel information with a beautiful UI.

## ✨ Features

- **User Authentication System**
  - User registration and login
  - Secure password validation
  - Session management
  - Logout functionality

- **Dynamic Content Management**
  - Admin panel for managing destinations
  - Image upload functionality
  - Dynamic destination listings
  - Offer management system

- **Responsive Design**
  - Modern, mobile-friendly interface
  - Bootstrap 4 integration
  - Beautiful gradient backgrounds
  - Professional travel-themed styling

- **Database Integration**
  - PostgreSQL database support
  - Django ORM for data management
  - Media file handling

## 🛠️ Technology Stack

- **Backend:** Django 5.2.3
- **Database:** PostgreSQL
- **Frontend:** HTML5, CSS3, JavaScript
- **CSS Framework:** Bootstrap 4
- **Icons:** Font Awesome 4.7.0
- **Carousel:** Owl Carousel 2
- **Animations:** GSAP (GreenSock)

## 📋 Prerequisites

Before running this project, make sure you have the following installed:

- Python 3.8 or higher
- PostgreSQL database
- pip (Python package installer)

## 🚀 Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/django-travel-website.git
   cd django-travel-website
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up the database**
   - Create a PostgreSQL database named `telusko`
   - Update database credentials in `myproject/settings.py` if needed

5. **Run migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Create a superuser (admin account)**
   ```bash
   python manage.py createsuperuser
   ```

7. **Run the development server**
   ```bash
   python manage.py runserver
   ```

8. **Access the application**
   - Main site: http://127.0.0.1:8000/
   - Admin panel: http://127.0.0.1:8000/admin/

## 📁 Project Structure

```
django-travel-website/
├── myproject/                 # Main Django project
│   ├── settings.py           # Project settings
│   ├── urls.py               # Main URL configuration
│   └── wsgi.py               # WSGI configuration
├── travello/                 # Main app
│   ├── models.py             # Destination model
│   ├── views.py              # Views for homepage
│   ├── urls.py               # App URL configuration
│   └── admin.py              # Admin panel configuration
├── accounts/                 # Authentication app
│   ├── views.py              # Login/Register views
│   └── urls.py               # Auth URL configuration
├── templates/                # HTML templates
│   ├── index.html            # Homepage template
│   ├── register.html         # Registration page
│   └── login.html            # Login page
├── static/                   # Static files (CSS, JS, images)
├── media/                    # User-uploaded files
└── manage.py                 # Django management script
```

## 🎯 Usage

### For Users
1. **Browse Destinations**: Visit the homepage to see all available travel destinations
2. **Register Account**: Click "Register" to create a new account
3. **Login**: Use your credentials to access your account
4. **View Details**: Click on destinations to see more information

### For Administrators
1. **Access Admin Panel**: Go to `/admin/` and login with superuser credentials
2. **Manage Destinations**: Add, edit, or delete travel destinations
3. **Upload Images**: Add destination images through the admin interface
4. **Manage Users**: View and manage user accounts

## 🔧 Configuration

### Database Settings
Update the database configuration in `myproject/settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'your_database_name',
        'USER': 'your_username',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

### Static and Media Files
The project is configured to serve static and media files. Make sure to:
- Set `DEBUG = False` in production
- Configure your web server to serve static files
- Set up proper media file storage

## 🎨 Customization

### Adding New Destinations
1. Login to the admin panel
2. Navigate to "Destinations"
3. Click "Add Destination"
4. Fill in the required fields:
   - Name
   - Description
   - Price
   - Image
   - Offer (optional)

### Styling Changes
- Main styles: `static/styles/main_styles.css`
- Responsive styles: `static/styles/responsive.css`
- Custom styles are in the template files

## 🚀 Deployment

For production deployment:

1. **Set environment variables**
   ```bash
   export SECRET_KEY='your-secret-key'
   export DEBUG=False
   ```

2. **Collect static files**
   ```bash
   python manage.py collectstatic
   ```

3. **Configure your web server** (Nginx, Apache)
4. **Set up a production database**
5. **Configure media file storage**

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**Your Name**
- GitHub: [@yourusername](https://github.com/yourusername)

## 🙏 Acknowledgments

- Django Documentation
- Bootstrap Team
- Font Awesome
- All contributors and supporters

## 📞 Support

If you have any questions or need help, please open an issue on GitHub or contact the maintainer.

---

**Happy Traveling! ✈️**
