# 🔷 InternQuest – Find Your Perfect Internship

A professional internship management platform built with Django (Python) for the backend and Bootstrap 5 for the frontend. InternQuest connects Students, Companies, and Admins with powerful features for finding, applying, posting, and managing internships.

## 🚀 Features

### For Students
- Browse and search internships by location, company, and field
- Apply to internships with detailed application forms
- Track application status and receive notifications
- Upload resumes and cover letters
- View internship details and company information

### For Companies
- Post and manage internship opportunities
- Review and manage applications
- Communicate with applicants
- Update internship status and requirements
- View applicant profiles and documents

### For Admins
- Manage user accounts and permissions
- Monitor platform activity
- Approve/reject internship postings
- Generate reports and analytics
- Manage categories and locations

## 🛠️ Technology Stack

- **Backend**: Django 4.2.7 (Python)
- **Frontend**: Bootstrap 5, HTML5, CSS3, JavaScript
- **Database**: SQLite (development), PostgreSQL (production)
- **Authentication**: Django Allauth
- **Forms**: Django Crispy Forms with Bootstrap 5
- **File Upload**: Pillow for image processing

## 📦 Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd InternQuest_Python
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

4. **Run migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create a superuser**
   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server**
   ```bash
   python manage.py runserver
   ```

7. **Access the application**
   - Main site: http://127.0.0.1:8000/
   - Admin panel: http://127.0.0.1:8000/admin/

## 🏗️ Project Structure

```
InternQuest_Python/
├── internquest/              # Main Django project
├── accounts/                 # User authentication and profiles
├── internships/             # Internship management
├── companies/               # Company profiles and management
├── applications/            # Application system
├── static/                  # Static files (CSS, JS, images)
├── templates/               # HTML templates
├── media/                   # User uploaded files
├── requirements.txt         # Python dependencies
└── README.md               # Project documentation
```

## 🔐 User Roles

1. **Students**: Can browse internships, apply, and track applications
2. **Companies**: Can post internships and manage applications
3. **Admins**: Full platform management capabilities

## 🎨 Features Overview

- **Responsive Design**: Mobile-friendly interface using Bootstrap 5
- **Advanced Search**: Filter internships by multiple criteria
- **Real-time Notifications**: Email notifications for application updates
- **File Management**: Secure upload and storage of documents
- **Admin Dashboard**: Comprehensive admin interface
- **User Profiles**: Detailed profiles for students and companies

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📄 License

This project is licensed under the MIT License.

## 📞 Support

For support and questions, please contact the development team. 