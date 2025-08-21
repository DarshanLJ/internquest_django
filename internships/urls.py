from django.urls import path
from . import views

urlpatterns = [
    # Public views
    path('', views.internship_list, name='internship_list'),
    path('featured/', views.featured_internships, name='featured_internships'),
    path('category/<str:category_slug>/', views.category_internships, name='category_internships'),
    path('search/', views.search_results, name='internship_search'),
    path('<int:pk>/', views.internship_detail, name='internship_detail'),
    
    # Company views (require login)
    path('create/', views.internship_create, name='internship_create'),
    path('<int:pk>/edit/', views.internship_update, name='internship_update'),
    path('<int:pk>/delete/', views.internship_delete, name='internship_delete'),
    path('my-internships/', views.my_internships, name='my_internships'),
] 