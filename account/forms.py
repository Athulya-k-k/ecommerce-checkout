from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Checkout


class UserRegistrationForm(UserCreationForm):
    """
    Form for user registration with username and password
    """
    username = forms.CharField(
        max_length=150,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter username',
            'id': 'username'
        })
    )
    
    password1 = forms.CharField(
        label='Password',
        required=True,
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter password',
            'id': 'password'
        })
    )
    
    password2 = forms.CharField(
        label='Confirm Password',
        required=True,
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Confirm password',
            'id': 'confirm_password'
        })
    )
    
    class Meta:
        model = User
        fields = ['username', 'password1', 'password2']
    
    def clean_username(self):
        username = self.cleaned_data.get('username')
        if User.objects.filter(username=username).exists():
            raise forms.ValidationError("This username is already taken.")
        return username


class CheckoutForm(forms.ModelForm):
    """
    Form for checkout information
    """
    full_name = forms.CharField(
        max_length=200,
        required=True,
        widget=forms.TextInput(attrs={
            'placeholder': 'John Doe',
            'id': 'id_full_name',
            'class': 'form-control'
        })
    )
    
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'placeholder': 'john@example.com',
            'id': 'id_email',
            'class': 'form-control'
        })
    )
    
    country_code = forms.CharField(
        max_length=10,
        required=True,
        initial='+91',
        widget=forms.Select(attrs={
            'id': 'id_country_code',
            'class': 'country-select'
        })
    )
    
    mobile = forms.CharField(
        max_length=20,
        required=True,
        widget=forms.TextInput(attrs={
            'placeholder': '9876543210',
            'id': 'id_mobile',
            'type': 'tel',
            'class': 'form-control'
        })
    )
    
    building_number = forms.CharField(
        max_length=100,
        required=True,
        widget=forms.TextInput(attrs={
            'id': 'id_building_number',
            'class': 'form-control',
            'placeholder': 'Building/House No.'
        })
    )
    
    street_name = forms.CharField(
        max_length=200,
        required=True,
        widget=forms.TextInput(attrs={
            'id': 'id_street_name',
            'class': 'form-control',
            'placeholder': 'Street Name'
        })
    )
    
    city = forms.CharField(
        max_length=100,
        required=True,
        widget=forms.TextInput(attrs={
            'id': 'id_city',
            'class': 'form-control',
            'placeholder': 'City'
        })
    )
    
    state = forms.CharField(
        max_length=100,
        required=True,
        widget=forms.TextInput(attrs={
            'id': 'id_state',
            'class': 'form-control',
            'placeholder': 'State'
        })
    )
    
    country = forms.CharField(
        max_length=100,
        required=True,
        widget=forms.TextInput(attrs={
            'id': 'id_country',
            'class': 'form-control',
            'placeholder': 'Country'
        })
    )
    
    pincode = forms.CharField(
        max_length=20,
        required=True,
        widget=forms.TextInput(attrs={
            'id': 'id_pincode',
            'class': 'form-control',
            'placeholder': 'Pincode'
        })
    )
    
    latitude = forms.DecimalField(
        required=False,
        widget=forms.HiddenInput(attrs={
            'id': 'id_latitude'
        })
    )
    
    longitude = forms.DecimalField(
        required=False,
        widget=forms.HiddenInput(attrs={
            'id': 'id_longitude'
        })
    )
    
    payment_method = forms.ChoiceField(
        choices=Checkout.PAYMENT_CHOICES,
        initial='upi',
        widget=forms.RadioSelect(attrs={
            'class': 'payment-radio'
        })
    )
    
    class Meta:
        model = Checkout
        fields = [
            'full_name', 'email', 'country_code', 'mobile',
            'building_number', 'street_name', 'city', 'state', 
            'country', 'pincode', 'latitude', 'longitude', 'payment_method'
        ]