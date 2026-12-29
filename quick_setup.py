import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.core.management import call_command
from django.contrib.auth.models import User
from companies.models import Company
from products.models import Product, Category

print("Running migrations...")
call_command('makemigrations')
call_command('migrate')

print("\nCreating demo user...")
if not User.objects.filter(username='demo@smartstock.com').exists():
    user = User.objects.create_user(
        username='demo@smartstock.com',
        email='demo@smartstock.com',
        password='demo123',
        first_name='Demo',
        last_name='User'
    )
    print("Demo user created: demo@smartstock.com / demo123")
else:
    user = User.objects.get(username='demo@smartstock.com')
    print("Demo user already exists")

print("\nCreating demo company...")
if not hasattr(user, 'company'):
    company = Company.objects.create(
        owner=user,
        name='Demo Electronics Store',
        email='contact@demostore.com',
        phone='+91 9876543210',
        address='123 Business Street',
        city='Mumbai',
        state='Maharashtra',
        country='India',
        industry='retail'
    )
    print("Company created!")
    
    print("\nCreating sample products...")
    cat = Category.objects.create(company=company, name='Electronics')
    
    Product.objects.create(
        company=company, product_name='Laptop Pro', category=cat,
        purchase_price=45000, selling_price=55000, mrp=60000,
        current_quantity=25, minimum_quantity=5, buffer_quantity=10, maximum_quantity=50
    )
    Product.objects.create(
        company=company, product_name='Wireless Mouse', category=cat,
        purchase_price=250, selling_price=399, mrp=499,
        current_quantity=8, minimum_quantity=10, buffer_quantity=20, maximum_quantity=100
    )
    Product.objects.create(
        company=company, product_name='USB Keyboard', category=cat,
        purchase_price=400, selling_price=599, mrp=699,
        current_quantity=3, minimum_quantity=5, buffer_quantity=15, maximum_quantity=80
    )
    print("Sample products created!")

print("\nCreating admin user...")
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@smartstock.com', 'admin123')
    print("Admin created: admin / admin123")

print("\n" + "="*60)
print("Setup Complete!")
print("="*60)
print("\nLogin credentials:")
print("  Email: demo@smartstock.com")
print("  Password: demo123")
print("\nAdmin panel: http://127.0.0.1:8000/admin/")
print("  Username: admin")
print("  Password: admin123")
print("\nRun: python manage.py runserver")
print("="*60)
