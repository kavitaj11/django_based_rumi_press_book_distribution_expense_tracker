from django.contrib import admin
from django.urls import reverse
from django.utils.html import format_html
# Register your models here.
from .models import BookDistribution

class BookDistributionAdmin(admin.ModelAdmin):
    list_display = ("book_title_link", "book_authors", "book_publisher", "book_category", "user", "quantity", "Date", "add_money")
    list_filter = ("book_category", "add_money", "Date", "user", "book_publisher")
    search_fields = ("book_title", "book_authors", "book_publisher", "book_category", "book_id")
    list_per_page = 25
    ordering = ("-Date",)
    
    fieldsets = (
        ("Book Information", {
            "fields": ("book_title", "book_authors", "book_publisher", "book_category", "book_id"),
            "description": "Complete book details for distribution tracking"
        }),
        ("Distribution Details", {
            "fields": ("user", "quantity", "Date", "add_money"),
            "description": "Financial and distribution information"
        }),
        ("Legacy Category", {
            "fields": ("Category",),
            "classes": ("collapse",),
            "description": "Legacy category field (kept for data integrity)"
        }),
    )
    
    def book_title_link(self, obj):
        """Display book title as a clickable link with friendly text"""
        if obj.book_title:
            return format_html('<a href="{}">{}</a>', 
                             reverse('admin:home_bookdistribution_change', args=[obj.pk]), 
                             obj.book_title[:50] + ('...' if len(obj.book_title) > 50 else ''))
        return "No Title"
    book_title_link.short_description = "Book Title"
    book_title_link.admin_order_field = "book_title"
    
admin.site.register(BookDistribution, BookDistributionAdmin)
from django.contrib.sessions.models import Session
admin.site.register(Session)
from .models import UserProfile
admin.site.register(UserProfile)
