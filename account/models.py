from django.db import models
from django.contrib.auth.models import User


class Checkout(models.Model):
    """
    Model to store checkout information submitted by users
    """
    PAYMENT_CHOICES = [
        ('cod', 'Cash on Delivery'),
        ('card', 'Credit / Debit Card'),
        ('upi', 'Pay by UPI'),
    ]
    
    # Foreign key to User
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='checkouts')
    
    # Basic Information
    full_name = models.CharField(max_length=200)
    email = models.EmailField()
    country_code = models.CharField(max_length=10)
    mobile = models.CharField(max_length=20)
    
    # Address Information
    building_number = models.CharField(max_length=100)
    street_name = models.CharField(max_length=200)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    pincode = models.CharField(max_length=20)
    
    # Location coordinates from Google Maps
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    
    # Payment Method
    payment_method = models.CharField(max_length=10, choices=PAYMENT_CHOICES, default='upi')
    
    # Timestamp
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Checkout'
        verbose_name_plural = 'Checkouts'
    
    def __str__(self):
        return f"Order by {self.full_name} - {self.created_at.strftime('%Y-%m-%d %H:%M')}"
    
    def get_full_address(self):
        """Return formatted full address"""
        return f"{self.building_number}, {self.street_name}, {self.city}, {self.state}, {self.country} - {self.pincode}"