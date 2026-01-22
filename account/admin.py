from django.contrib import admin
from .models import Checkout


@admin.register(Checkout)
class CheckoutAdmin(admin.ModelAdmin):
    """
    Admin interface for Checkout model
    """
    list_display = [
        'id', 'user', 'full_name', 'email', 'mobile', 
        'city', 'payment_method', 'created_at'
    ]
    
    list_filter = ['payment_method', 'country', 'created_at']
    
    search_fields = ['full_name', 'email', 'mobile', 'city', 'user__username']
    
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('User Information', {
            'fields': ('user',)
        }),
        ('Basic Information', {
            'fields': ('full_name', 'email', 'country_code', 'mobile')
        }),
        ('Address Information', {
            'fields': (
                'building_number', 'street_name', 'city', 
                'state', 'country', 'pincode'
            )
        }),
        ('Location Coordinates', {
            'fields': ('latitude', 'longitude'),
            'classes': ('collapse',)
        }),
        ('Payment Information', {
            'fields': ('payment_method',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def get_queryset(self, request):
        """Optimize query by selecting related user"""
        queryset = super().get_queryset(request)
        return queryset.select_related('user')