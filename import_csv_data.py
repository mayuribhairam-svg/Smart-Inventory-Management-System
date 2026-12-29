#!/usr/bin/env python
"""
Complete CSV Import Script
Imports all products from retail_store_inventory_project.csv
"""
import os
import sys
import django
import csv
from datetime import datetime
from collections import defaultdict

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth.models import User
from companies.models import Company
from products.models import Product, Category

# CSV file path
CSV_PATH = r'D:\Smart Inventory Django\smartstock-dark-neon-magic-bento\Smart_inventory_Backend\Dataset\retail_store_inventory_project.csv'

print("="*70)
print("  SMARTSTOCK - CSV DATA IMPORT")
print("="*70)
print()

# Check if CSV exists
if not os.path.exists(CSV_PATH):
    print(f"ERROR: CSV file not found at: {CSV_PATH}")
    sys.exit(1)

# Get demo user and company
try:
    user = User.objects.get(username='demo@smartstock.com')
    company = user.company
    print(f"✓ Using company: {company.name}")
except:
    print("ERROR: Demo user not found!")
    print("Please run: python quick_setup.py first")
    sys.exit(1)

print(f"✓ CSV file found: retail_store_inventory_project.csv")
print()
print("Reading CSV data...")
print()

# Read and analyze CSV
products_aggregated = defaultdict(lambda: {
    'category': None,
    'total_inventory': 0,
    'total_sold': 0,
    'total_ordered': 0,
    'prices': [],
    'entries': 0
})

with open(CSV_PATH, 'r') as file:
    reader = csv.DictReader(file)
    for row in reader:
        product_id = row['Product ID']
        products_aggregated[product_id]['category'] = row['Category']
        products_aggregated[product_id]['total_inventory'] += int(row['Inventory Level'])
        products_aggregated[product_id]['total_sold'] += int(row['Units Sold'])
        products_aggregated[product_id]['total_ordered'] += int(row['Units Ordered'])
        products_aggregated[product_id]['prices'].append(float(row['Price']))
        products_aggregated[product_id]['entries'] += 1

print(f"Found {len(products_aggregated)} unique products in CSV")
print()

# Create categories
print("Creating categories...")
categories_dict = {}
category_names = set(data['category'] for data in products_aggregated.values())

for cat_name in sorted(category_names):
    category, created = Category.objects.get_or_create(
        company=company,
        name=cat_name,
        defaults={'description': f'{cat_name} category'}
    )
    categories_dict[cat_name] = category
    status = "Created" if created else "Exists"
    print(f"  {status}: {cat_name}")

print(f"\nTotal categories: {len(categories_dict)}")
print()
print("="*70)
print("Importing products...")
print("="*70)
print()

# Import products
products_created = 0
products_updated = 0

for product_id, data in sorted(products_aggregated.items()):
    category = categories_dict[data['category']]
    
    # Calculate averages
    avg_inventory = data['total_inventory'] // data['entries']
    avg_price = sum(data['prices']) / len(data['prices'])
    
    # Calculate stock levels
    current_stock = avg_inventory
    minimum_stock = max(10, current_stock // 10)
    buffer_stock = max(20, current_stock // 5)
    maximum_stock = current_stock * 2
    
    # Calculate pricing
    selling_price = round(avg_price, 2)
    purchase_price = round(selling_price * 0.75, 2)  # 25% margin
    mrp = round(selling_price * 1.15, 2)  # 15% above selling
    
    # Generate product name
    product_num = product_id.replace('P', '').lstrip('0')
    product_name = f"{data['category']} Item #{product_num}"
    
    # Create or update product
    product, created = Product.objects.update_or_create(
        company=company,
        product_code=product_id,
        defaults={
            'product_name': product_name,
            'category': category,
            'description': f'{data["category"]} product from retail inventory dataset',
            'unit': 'pcs',
            'purchase_price': purchase_price,
            'selling_price': selling_price,
            'mrp': mrp,
            'discount': 0,
            'current_quantity': current_stock,
            'minimum_quantity': minimum_stock,
            'buffer_quantity': buffer_stock,
            'maximum_quantity': maximum_stock,
            'is_active': True
        }
    )
    
    if created:
        products_created += 1
    else:
        products_updated += 1
    
    # Get stock status
    status = product.get_stock_status()
    status_symbol = {
        'healthy': '✓',
        'low_stock': '⚠',
        'critical': '⚠⚠',
        'out_of_stock': '✗',
        'overstocked': '↑'
    }.get(status, '•')
    
    print(f"{status_symbol} {product_id}: {product_name:40} | Stock: {current_stock:4} | ${selling_price:6.2f} | {status.upper()}")

# Summary
print()
print("="*70)
print("IMPORT COMPLETE!")
print("="*70)
print()
print(f"Categories imported: {len(categories_dict)}")
print(f"Products created:    {products_created}")
print(f"Products updated:    {products_updated}")
print(f"Total products:      {products_created + products_updated}")
print()
print("="*70)
print()
print("✓ All data has been imported successfully!")
print()
print("Login at: http://127.0.0.1:8000/")
print("  Email: demo@smartstock.com")
print("  Password: demo123")
print()
print("View products: http://127.0.0.1:8000/products/")
print()
print("="*70)
