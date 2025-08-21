from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib import messages
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.db.models import Q
from django.http import JsonResponse
from django.core.paginator import Paginator

from .models import Internship, Category, InternshipTag
from .forms import InternshipForm
from accounts.models import User

def internship_list(request):
    """List all active internships."""
    internships = Internship.objects.filter(is_active=True, status='active')
    
    # Filtering
    category = request.GET.get('category')
    location = request.GET.get('location')
    internship_type = request.GET.get('type')
    experience_level = request.GET.get('experience')
    
    if category:
        internships = internships.filter(category__name=category)
    if location:
        internships = internships.filter(location__icontains=location)
    if internship_type:
        internships = internships.filter(internship_type=internship_type)
    if experience_level:
        internships = internships.filter(experience_level=experience_level)
    
    # Pagination
    paginator = Paginator(internships, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    # Context
    categories = Category.objects.all()
    internship_types = Internship.InternshipType.choices
    experience_levels = Internship.ExperienceLevel.choices
    
    context = {
        'page_obj': page_obj,
        'categories': categories,
        'internship_types': internship_types,
        'experience_levels': experience_levels,
    }
    return render(request, 'internships/internship_list.html', context)

def internship_detail(request, pk):
    """Detail view for an internship."""
    internship = get_object_or_404(Internship, pk=pk)
    is_bookmarked = False
    
    if request.user.is_authenticated and request.user.user_type == User.UserType.STUDENT:
        is_bookmarked = internship.bookmark_set.filter(student=request.user).exists()
    
    # Get similar internships (same category, excluding current)
    similar_internships = Internship.objects.filter(
        category=internship.category,
        is_active=True
    ).exclude(pk=internship.pk)[:3]
    
    context = {
        'internship': internship,
        'is_bookmarked': is_bookmarked,
        'similar_internships': similar_internships,
    }
    return render(request, 'internships/internship_detail.html', context)

@login_required
def internship_create(request):
    """Create a new internship (company only)."""
    if request.user.user_type != User.UserType.COMPANY:
        messages.error(request, 'Only companies can create internships.')
        return redirect('internship_list')
    
    if request.method == 'POST':
        form = InternshipForm(request.POST, request.FILES)
        if form.is_valid():
            internship = form.save(commit=False)
            internship.company = request.user
            internship.save()
            form.save_m2m()  # Save many-to-many relationships
            messages.success(request, 'Internship created successfully!')
            return redirect('internship_detail', pk=internship.pk)
    else:
        form = InternshipForm()
    
    context = {
        'form': form,
        'title': 'Create Internship',
    }
    return render(request, 'internships/internship_form.html', context)

@login_required
def internship_update(request, pk):
    """Update an internship (company only)."""
    internship = get_object_or_404(Internship, pk=pk)
    
    if request.user != internship.company:
        messages.error(request, 'You can only edit your own internships.')
        return redirect('internship_detail', pk=pk)
    
    if request.method == 'POST':
        form = InternshipForm(request.POST, request.FILES, instance=internship)
        if form.is_valid():
            form.save()
            messages.success(request, 'Internship updated successfully!')
            return redirect('internship_detail', pk=internship.pk)
    else:
        form = InternshipForm(instance=internship)
    
    context = {
        'form': form,
        'internship': internship,
        'title': 'Update Internship',
    }
    return render(request, 'internships/internship_form.html', context)

@login_required
def internship_delete(request, pk):
    """Delete an internship (company only)."""
    internship = get_object_or_404(Internship, pk=pk)
    
    if request.user != internship.company:
        messages.error(request, 'You can only delete your own internships.')
        return redirect('internship_detail', pk=pk)
    
    if request.method == 'POST':
        internship.delete()
        messages.success(request, 'Internship deleted successfully!')
        return redirect('company_dashboard')
    
    context = {
        'internship': internship,
    }
    return render(request, 'internships/internship_confirm_delete.html', context)

def featured_internships(request):
    """List featured internships."""
    internships = Internship.objects.filter(is_active=True, is_featured=True)
    
    context = {
        'internships': internships,
        'title': 'Featured Internships',
    }
    return render(request, 'internships/internship_list.html', context)

def category_internships(request, category_slug):
    """List internships by category."""
    category = get_object_or_404(Category, name=category_slug)
    internships = Internship.objects.filter(is_active=True, category=category)
    
    context = {
        'internships': internships,
        'category': category,
        'title': f'{category.name} Internships',
    }
    return render(request, 'internships/internship_list.html', context)

def search_results(request):
    """Search internships."""
    query = request.GET.get('q', '')
    location = request.GET.get('location', '')
    category = request.GET.get('category', '')
    internship_type = request.GET.get('type', '')
    
    internships = Internship.objects.filter(is_active=True)
    
    if query:
        internships = internships.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query) |
            Q(requirements__icontains=query) |
            Q(company__company_profile__company_name__icontains=query)
        )
    
    if location:
        internships = internships.filter(location__icontains=location)
    
    if category:
        internships = internships.filter(category__name=category)
    
    if internship_type:
        internships = internships.filter(internship_type=internship_type)
    
    # Pagination
    paginator = Paginator(internships, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'query': query,
        'location': location,
        'category': category,
        'internship_type': internship_type,
        'title': 'Search Results',
    }
    return render(request, 'internships/search_results.html', context)

@login_required
def my_internships(request):
    """List internships created by the current company."""
    if request.user.user_type != User.UserType.COMPANY:
        messages.error(request, 'Only companies can view their internships.')
        return redirect('internship_list')
    
    internships = Internship.objects.filter(company=request.user).order_by('-created_at')
    
    context = {
        'internships': internships,
        'title': 'My Internships',
    }
    return render(request, 'internships/my_internships.html', context)
