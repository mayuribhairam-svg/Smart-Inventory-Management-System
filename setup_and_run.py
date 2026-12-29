#!/usr/bin/env python
"""Complete setup script - migrations, demo user, and sample data"""
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.core.management import call_command
from django.contrib.auth.models import User
from companies.models import Company
from products.models import Product, Category
from datetime import date, timedelta

print("=" * 60)
print("SmartStock Setup Script")
print("=" * 60)

# Step 1: Migrations
print("\n[1/5] Creating database tables...")
try:
    call_command('makemigrations', verbosity=0)
    call_command('migrate', verbosity=0)
    print("✓ Database tables created successfully")
except Exception as e:
    print(f"✗ Error creating tables: {e}")

# Step 2: Create demo user
print("\n[2/5] Creating demo user...")
try:
    if User.objects.filter(username='demo@smartstock.com').exists():
        print("✓ Demo user already exists")
        user = User.objects.get(username='demo@smartstock.com')
    else:
        user = User.objects.create_user(
            username='demo@smartstock.com',
            email='demo@smartstock.com',
            password='demo123',
            first_name='Demo',
            last_name='User'
        )
        print("✓ Demo user created")
        print("   Email: demo@smartstock.com")
        print("   Password: demo123")
except Exception as e:
    print(f"✗ Error creating user: {e}")
    sys.exit(1)

# Step 3: Create demo company
print("\n[3/5] Creating demo company...")
try:
    if hasattr(user, 'company'):
        print("✓ Demo company already exists")
        company = user.company
    else:
        company = Company.objects.create(
            owner=user,
            name='Demo Electronics Store',
            email='contact@demostore.com',
            phone='+91 9876543210',
            address='123 Business Street',
            city='Mumbai',
            state='Maharashtra',
            country='India',
            tax_number='27AABCU9603R1ZX',
            industry='retail'
        )
        print("✓ Demo company created: Demo Electronics Store")
except Exception as e:
    print(f"✗ Error creating company: {e}")
    sys.exit(1)

# Step 4: Create sample categories and products
print("\n[4/5] Creating sample products...")
try:
    # Create categories
    electronics = Category.objects.get_or_create(
        company=company,
        name='Electronics',
        defaults={'description': 'Electronic devices and accessories'}
    )[0]
    
    accessories = Category.objects.get_or_create(
        company=company,
        name='Accessories',
        defaults={'description': 'Computer and mobile accessories'}
    )[0]
    
    # Create products
    products_data = [
        {
            'product_name': 'Laptop Pro 15"',
            'category': electronics,
            'purchase_price': 45000,
            'selling_price': 55000,
            'mrp': 60000,
            'current_quantity': 25,
            'minimum_quantity': 5,
            'buffer_quantity': 10,
            'maximum_quantity': 50,
        },
        {
            'product_name': 'Wireless Mouse',
            'category': accessories,
            'purchase_price': 250,
            'selling_price': 399,
            'mrp': 499,
            'current_quantity': 8,
            'minimum_quantity': 10,
            'buffer_quantity': 20,
            'maximum_quantity': 100,
        },
        {
            'product_name': 'USB Keyboard',
            'category': accessories,
            'purchase_price': 400,
            'selling_price': 599,
            'mrp': 699,
            'current_quantity': 3,
            'minimum_quantity': 5,
            'buffer_quantity': 15,
            'maximum_quantity': 80,
        },
        {
            'product_name': 'HDMI Cable 2m',
            'category': accessories,
            'purchase_price': 150,
            'selling_price': 249,
            'mrp': 299,
            'current_quantity': 45,
            'minimum_quantity': 20,
            'buffer_quantity': 30,
            'maximum_quantity': 100,
        },
        {
            'product_name': 'Webcam HD',
            'category': electronics,
            'purchase_price': 1500,
            'selling_price': 2499,
            'mrp': 2999,
            'current_quantity': 0,
            'minimum_quantity': 3,
            'buffer_quantity': 8,
            'maximum_quantity': 30,
        },
    ]
    
    for product_data in products_data:
        Product.objects.get_or_create(
            company=company,
            product_name=product_data['product_name'],
            defaults=product_data
        )
    
    print(f"✓ Created {len(products_data)} sample products")
except Exception as e:
    print(f"✗ Error creating products: {e}")

# Step 5: Create superuser (optional)
print("\n[5/5] Creating admin superuser...")
try:
    if User.objects.filter(username='admin', is_superuser=True).exists():
        print("✓ Admin user already exists")
    else:
        admin = User.objects.create_superuser(
            username='admin',
            email='admin@smartstock.com',
            password='admin123',
            first_name='Admin',
            last_name='User'
        )
        print("✓ Admin superuser created")
        print("   Username: admin")
        print("   Password: admin123")
except Exception as e:
    print(f"Note: Admin user - {e}")

print("\n" + "=" * 60)
print("Setup Complete!")
print("=" * 60)
print("\nYou can now login with:")
print("   Email: demo@smartstock.com")
print("   Password: demo123")
print("\nOr use admin panel at /admin/ with:")
print("   Username: admin")
print("   Password: admin123")
print("\nStarting development server...")
print("=" * 60)
