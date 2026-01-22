# E-Commerce Checkout System
A complete Django-based e-commerce checkout application with user authentication, interactive map-based address selection, and payment method options.

# Features

✅ User Registration & Login System
✅ Session-based Authentication (Protected Routes)
✅ Interactive Map for Location Selection (OpenStreetMap)
✅ Complete Checkout Form with Address Auto-fill
✅ Multiple Payment Methods (COD, Card, UPI)
✅ Order Success Page with Complete Details

# Technology Stack

Backend: Django 4.2.7
Database: SQLite3
Frontend: HTML5, CSS3, JavaScript
Maps: OpenStreetMap + Leaflet.js (No API Key Required!)
Authentication: Django built-in auth system


# Setup Instructions

# Prerequisites

Python 3.8 or higher
pip (Python package manager)

# Step 1: Extract/Clone the Project

using Git:

git clone <repository-url>
cd ecommerce_project

# Step 2: Create Virtual Environment

Windows:
python -m venv venv
venv\Scripts\activate

Mac/Linux:
python3 -m venv venv
source venv/bin/activate

# Step 3: Install Dependencies

pip install -r requirements.txt

# Step 4: Database Setup

Run migrations to create the database:
python manage.py makemigrations
python manage.py migrate

# Step 5: Create Superuser (Admin Access)
python manage.py createsuperuser

admin user details(username:admin,pw:1234)


# Step 6: Run the Development Server
python manage.py runserver
The application will be available at: http://127.0.0.1:8000/

How to Use the Application
1. User Registration

Navigate to: http://127.0.0.1:8000/register/
Enter a username and password
Click "Register"
You'll be automatically logged in and redirected to checkout

2. User Login

Navigate to: http://127.0.0.1:8000/login/
Use registered credentials
After login, you'll be redirected to checkout page

3. Checkout Process
Basic Information:

Enter Full Name
Enter Email
Select Country Code and enter Mobile Number

Address Selection:

Option 1: Click "Use My Current Location" button (requires browser location permission)
Option 2: Click "Search Address" button and type an address
Option 3: Click anywhere on the map to pin your location
Option 4: Drag the marker to adjust position
Address fields will auto-fill based on selected location

Manual Address Entry:

Building Number
Street Name
City
State
Country
Pincode

Payment Method:

Select from: Cash on Delivery, Credit/Debit Card, or Pay by UPI (default)

Submit:

Click "Complete Checkout"
View order success page with all details

4. Admin Panel

Navigate to: http://127.0.0.1:8000/admin/
Login with superuser credentials
View all checkout orders


# Environment Variables / API Keys
✅ No API Keys Required!
This project uses OpenStreetMap with Leaflet.js for map functionality, which is:

100% Free
No API Key Required
No Billing Setup Needed
No Usage Limits

Why OpenStreetMap Instead of Google Maps?
Google Maps requires:

Valid API key
Billing account (credit card)
Usage quotas and potential charges

For a machine task/assignment, OpenStreetMap provides:

Same functionality
Better for testing/development
No setup complexity
Zero cost



# Project Structure
ecommerce_project/
├── account/                    # Main app
│   ├── migrations/            # Database migrations
│   ├── templates/
│   │   └── accounts/
│   │       ├── register.html  # Registration page
│   │       ├── login.html     # Login page
│   │       ├── checkout.html  # Checkout form
│   │       └── checkout_success.html
│   ├── admin.py              # Admin configuration
│   ├── forms.py              # Django forms
│   ├── models.py             # Database models
│   ├── urls.py               # URL routing
│   └── views.py              # View functions
├── ecommerce_project/         # Project settings
│   ├── settings.py           # Django settings
│   ├── urls.py               # Main URL config
│   └── wsgi.py
├── db.sqlite3                # SQLite database
├── manage.py                 # Django management script
├── requirements.txt          # Python dependencies
└── README.md                 # This file



Key Features Explained
1. Authentication System

Session-based login/logout
Password hashing with Django's built-in auth
Protected routes using @login_required decorator
Automatic redirect to login for unauthorized access

2. Map Integration

OpenStreetMap with Leaflet.js library
Real-time geolocation using browser's GPS
Click-to-pin location selection
Draggable marker for precise positioning
Reverse geocoding to auto-fill address fields
Address search functionality using Nominatim API

3. Form Validation

Client-side and server-side validation
Required field checks
Email format validation
Password confirmation matching
Username uniqueness check
Error messages with proper formatting

Testing Checklist

 User can register with username and password
 User can login with credentials
 Login redirects to checkout page
 Unauthorized users cannot access checkout
 Map loads correctly
 "Use Current Location" button works
 Clicking on map pins location
 Dragging marker updates location
 Address fields auto-fill from map
 Manual address entry works
 Payment method selection works
 UPI is selected by default
 Form validates required fields
 Form submits successfully
 Success page shows correct data
 Admin panel is accessible
 Orders appear in admin panel
 Logout works correctly





