"""ExpenseTracker URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, re_path
from django.urls import include
from django.conf import settings
from django.conf.urls.static import static
from django.shortcuts import redirect, get_object_or_404
from django.http import HttpResponseRedirect

# Configure admin site headers
admin.site.site_header = "Book Distribution Admin"
admin.site.site_title = "Distribution Admin"
admin.site.index_title = "Book Distribution Management"

# Redirect functions - Point to regular app URLs for normal users
def redirect_distribution_list(request):
    return redirect('/tables/')  # Regular user table view

def redirect_distribution_add(request):
    return redirect('/add-distribution/')  # Regular user add form

def redirect_distribution_change(request, object_id):
    return redirect(f'/distribution-edit/{object_id}')  # Regular user edit form

def redirect_distribution_delete(request, object_id):
    return redirect(f'/distribution-delete/{object_id}')  # Regular user delete

# Friendly URL handlers for book records
def book_edit_by_title(request, book_id=None):
    """Edit book by a cleaner identifier"""
    if book_id:
        return redirect(f'/distribution-edit/{book_id}')
    return redirect('/tables/')

def book_list_view(request):
    """Show list of books with friendly interface"""
    return redirect('/tables/')  # Regular user table view

urlpatterns = [
    # Admin URLs must come first to avoid conflicts
    path('admin/', admin.site.urls),
    
    # Super clean URLs that hide the technical names completely
    path('manage/', book_list_view, name='manage_distributions'),
    path('manage/add/', redirect_distribution_add, name='add_distribution'),
    path('manage/<int:book_id>/', book_edit_by_title, name='edit_distribution'),
    
    # Alternative clean URLs
    path('books/', book_list_view, name='books_list'),
    path('books/add/', redirect_distribution_add, name='books_add'),
    path('books/<int:book_id>/edit/', book_edit_by_title, name='books_edit'),    
    
    path('', include('home.urls'))  
]

urlpatterns +=  static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT )
