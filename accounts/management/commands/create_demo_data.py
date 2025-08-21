from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.utils import timezone
from datetime import timedelta
import random

from accounts.models import StudentProfile, CompanyProfile
from internships.models import Category, Internship, InternshipTag
from applications.models import Application

User = get_user_model()

class Command(BaseCommand):
    help = 'Create demo data for InternQuest platform'

    def handle(self, *args, **options):
        self.stdout.write('Creating demo data...')
        
        # Create categories
        categories = [
            'Software Development',
            'Data Science',
            'Marketing',
            'Finance',
            'Design',
            'Sales',
            'Human Resources',
            'Operations',
            'Research',
            'Content Writing'
        ]
        
        created_categories = []
        for cat_name in categories:
            category, created = Category.objects.get_or_create(
                name=cat_name,
                defaults={'description': f'Internships in {cat_name}'}
            )
            created_categories.append(category)
            if created:
                self.stdout.write(f'Created category: {cat_name}')
        
        # Create demo companies
        companies_data = [
            {
                'name': 'TechCorp Solutions',
                'industry': 'Information Technology',
                'size': '201-500',
                'location': 'Mumbai, Maharashtra',
                'description': 'Leading software development company specializing in enterprise solutions.',
                'website': 'https://techcorp.com',
                'founded_year': 2015
            },
            {
                'name': 'DataFlow Analytics',
                'industry': 'Information Technology',
                'size': '51-200',
                'location': 'Bangalore, Karnataka',
                'description': 'Data science and analytics company helping businesses make data-driven decisions.',
                'website': 'https://dataflow.com',
                'founded_year': 2018
            },
            {
                'name': 'Creative Marketing Pro',
                'industry': 'Marketing',
                'size': '11-50',
                'location': 'Delhi, NCR',
                'description': 'Digital marketing agency focused on creative campaigns and brand building.',
                'website': 'https://creativemarketing.com',
                'founded_year': 2020
            },
            {
                'name': 'FinanceFirst Bank',
                'industry': 'Finance',
                'size': '1000+',
                'location': 'Chennai, Tamil Nadu',
                'description': 'Modern banking solutions with focus on digital transformation.',
                'website': 'https://financefirst.com',
                'founded_year': 1995
            },
            {
                'name': 'Design Studio X',
                'industry': 'Design',
                'size': '1-10',
                'location': 'Pune, Maharashtra',
                'description': 'Creative design studio specializing in UI/UX and graphic design.',
                'website': 'https://designstudio.com',
                'founded_year': 2021
            }
        ]
        
        created_companies = []
        for i, company_data in enumerate(companies_data):
            # Create user for company
            company_user = User.objects.create_user(
                username=f'company{i+1}',
                email=f'hr@{company_data["name"].lower().replace(" ", "").replace(",", "")}.com',
                password='company123',
                first_name=company_data['name'].split()[0],
                last_name=company_data['name'].split()[-1],
                user_type='company'
            )
            
            # Create company profile
            company_profile = CompanyProfile.objects.create(
                user=company_user,
                company_name=company_data['name'],
                industry=company_data['industry'],
                company_size=company_data['size'],
                location=company_data['location'],
                description=company_data['description'],
                website=company_data['website'],
                founded_year=company_data['founded_year']
            )
            
            created_companies.append(company_user)
            self.stdout.write(f'Created company: {company_data["name"]}')
        
        # Create demo students
        students_data = [
            {
                'name': 'Rahul Sharma',
                'email': 'rahul.sharma@student.com',
                'university': 'IIT Bombay',
                'major': 'Computer Science',
                'graduation_year': 2025,
                'skills': 'Python, Java, React, Machine Learning',
                'gpa': 8.5
            },
            {
                'name': 'Priya Patel',
                'email': 'priya.patel@student.com',
                'university': 'BITS Pilani',
                'major': 'Information Technology',
                'graduation_year': 2024,
                'skills': 'JavaScript, Node.js, MongoDB, AWS',
                'gpa': 8.8
            },
            {
                'name': 'Amit Kumar',
                'email': 'amit.kumar@student.com',
                'university': 'NIT Trichy',
                'major': 'Electronics & Communication',
                'graduation_year': 2025,
                'skills': 'C++, Python, Arduino, IoT',
                'gpa': 8.2
            },
            {
                'name': 'Neha Singh',
                'email': 'neha.singh@student.com',
                'university': 'Delhi University',
                'major': 'Business Administration',
                'graduation_year': 2024,
                'skills': 'Marketing, Analytics, Excel, PowerPoint',
                'gpa': 8.7
            },
            {
                'name': 'Vikram Mehta',
                'email': 'vikram.mehta@student.com',
                'university': 'IIIT Hyderabad',
                'major': 'Computer Science',
                'graduation_year': 2025,
                'skills': 'Data Science, Python, SQL, Tableau',
                'gpa': 9.1
            }
        ]
        
        created_students = []
        for i, student_data in enumerate(students_data):
            # Create user for student
            student_user = User.objects.create_user(
                username=f'student{i+1}',
                email=student_data['email'],
                password='student123',
                first_name=student_data['name'].split()[0],
                last_name=student_data['name'].split()[-1],
                user_type='student'
            )
            
            # Create student profile
            student_profile = StudentProfile.objects.create(
                user=student_user,
                university=student_data['university'],
                major=student_data['major'],
                graduation_year=student_data['graduation_year'],
                skills=student_data['skills'],
                gpa=student_data['gpa']
            )
            
            created_students.append(student_user)
            self.stdout.write(f'Created student: {student_data["name"]}')
        
        # Create demo internships
        internships_data = [
            {
                'title': 'Software Development Intern',
                'company': created_companies[0],
                'category': created_categories[0],
                'description': 'Join our development team and work on real-world projects using modern technologies.',
                'requirements': 'Strong programming skills in Java/Python, knowledge of web technologies, good problem-solving abilities.',
                'responsibilities': 'Develop features, write clean code, participate in code reviews, collaborate with team members.',
                'benefits': 'Competitive stipend, mentorship, flexible hours, certificate upon completion.',
                'internship_type': 'full_time',
                'experience_level': 'beginner',
                'duration': '3 months',
                'stipend': '25000',
                'location': 'Mumbai, Maharashtra',
                'is_remote': False,
                'deadline': timezone.now().date() + timedelta(days=30),
                'max_applications': 10
            },
            {
                'title': 'Data Science Intern',
                'company': created_companies[1],
                'category': created_categories[1],
                'description': 'Work with large datasets and develop machine learning models for business insights.',
                'requirements': 'Python, statistics, machine learning basics, SQL knowledge.',
                'responsibilities': 'Data cleaning, model development, analysis, report creation.',
                'benefits': 'Hands-on experience with real data, learning opportunities, networking.',
                'internship_type': 'part_time',
                'experience_level': 'intermediate',
                'duration': '6 months',
                'stipend': '30000',
                'location': 'Bangalore, Karnataka',
                'is_remote': True,
                'deadline': timezone.now().date() + timedelta(days=45),
                'max_applications': 8
            },
            {
                'title': 'Marketing Intern',
                'company': created_companies[2],
                'category': created_categories[2],
                'description': 'Learn digital marketing strategies and help create engaging campaigns.',
                'requirements': 'Creative mindset, social media knowledge, basic design skills.',
                'responsibilities': 'Social media management, content creation, campaign analysis.',
                'benefits': 'Portfolio building, industry exposure, creative freedom.',
                'internship_type': 'full_time',
                'experience_level': 'beginner',
                'duration': '3 months',
                'stipend': '20000',
                'location': 'Delhi, NCR',
                'is_remote': False,
                'deadline': timezone.now().date() + timedelta(days=20),
                'max_applications': 15
            },
            {
                'title': 'UI/UX Design Intern',
                'company': created_companies[4],
                'category': created_categories[4],
                'description': 'Create beautiful and functional user interfaces for web and mobile applications.',
                'requirements': 'Design tools (Figma, Adobe), creativity, user-centered thinking.',
                'responsibilities': 'Wireframing, prototyping, user research, design iterations.',
                'benefits': 'Portfolio projects, mentorship, design tools access.',
                'internship_type': 'full_time',
                'experience_level': 'beginner',
                'duration': '4 months',
                'stipend': '25000',
                'location': 'Pune, Maharashtra',
                'is_remote': True,
                'deadline': timezone.now().date() + timedelta(days=60),
                'max_applications': 6
            },
            {
                'title': 'Finance Intern',
                'company': created_companies[3],
                'category': created_categories[3],
                'description': 'Gain experience in financial analysis, reporting, and banking operations.',
                'requirements': 'Strong analytical skills, Excel proficiency, finance knowledge.',
                'responsibilities': 'Financial analysis, report preparation, data entry, research.',
                'benefits': 'Banking exposure, professional development, networking.',
                'internship_type': 'full_time',
                'experience_level': 'intermediate',
                'duration': '6 months',
                'stipend': '35000',
                'location': 'Chennai, Tamil Nadu',
                'is_remote': False,
                'deadline': timezone.now().date() + timedelta(days=40),
                'max_applications': 12
            }
        ]
        
        created_internships = []
        for internship_data in internships_data:
            internship = Internship.objects.create(
                title=internship_data['title'],
                company=internship_data['company'],
                category=internship_data['category'],
                description=internship_data['description'],
                requirements=internship_data['requirements'],
                responsibilities=internship_data['responsibilities'],
                benefits=internship_data['benefits'],
                internship_type=internship_data['internship_type'],
                experience_level=internship_data['experience_level'],
                duration=internship_data['duration'],
                stipend=internship_data['stipend'],
                location=internship_data['location'],
                is_remote=internship_data['is_remote'],
                deadline=internship_data['deadline'],
                max_applications=internship_data['max_applications'],
                is_active=True
            )
            
            created_internships.append(internship)
            self.stdout.write(f'Created internship: {internship_data["title"]}')
        
        # Create some applications
        applications_data = [
            {
                'student': created_students[0],
                'internship': created_internships[0],
                'status': 'pending',
                'cover_letter': 'I am excited to apply for this software development internship. I have strong programming skills and am eager to learn.',
                'expected_salary': '25000'
            },
            {
                'student': created_students[1],
                'internship': created_internships[1],
                'status': 'reviewing',
                'cover_letter': 'My background in data analysis and Python programming makes me a great fit for this data science role.',
                'expected_salary': '30000'
            },
            {
                'student': created_students[2],
                'internship': created_internships[2],
                'status': 'shortlisted',
                'cover_letter': 'I am passionate about marketing and have experience managing social media accounts.',
                'expected_salary': '20000'
            }
        ]
        
        for app_data in applications_data:
            application = Application.objects.create(
                student=app_data['student'],
                internship=app_data['internship'],
                status=app_data['status'],
                cover_letter=app_data['cover_letter'],
                expected_salary=app_data['expected_salary']
            )
            self.stdout.write(f'Created application: {app_data["student"].get_full_name()} -> {app_data["internship"].title}')
        
        self.stdout.write(
            self.style.SUCCESS(
                f'Successfully created demo data:\n'
                f'- {len(created_categories)} categories\n'
                f'- {len(created_companies)} companies\n'
                f'- {len(created_students)} students\n'
                f'- {len(created_internships)} internships\n'
                f'- {len(applications_data)} applications'
            )
        )
        
        self.stdout.write('\nDemo Login Credentials:')
        self.stdout.write('Students: student1/student123, student2/student123, etc.')
        self.stdout.write('Companies: company1/company123, company2/company123, etc.')
        self.stdout.write('Admin: utsavda08/[your password]') 