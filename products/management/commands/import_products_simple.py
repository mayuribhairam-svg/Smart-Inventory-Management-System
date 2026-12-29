"""
Simple management command to import products from CSV file
Usage: python manage.py import_products_simple
"""
import csv
import os
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from companies.models import Company
from products.models import Product, Category


class Command(BaseCommand):
    help = 'Import products from CSV (simple version - products only)'

    def handle(self, *args, **kwargs):
        csv_path = r'D:\Smart Inventory Django\smartstock-dark-neon-magic-bento\Smart_inventory_Backend\Dataset\retail_store_inventory_project.csv'
        
        if not os.path.exists(csv_path):
            self.stdout.write(self.style.ERROR(f'CSV file not found at: {csv_path}'))
            return
        
        # Get demo company
        try:
            user = User.objects.get(username='demo@smartstock.com')
            company = user.company
        except:
            self.stdout.write(self.style.ERROR('Demo user not found. Run: python quick_setup.py'))
            return
        
        self.stdout.write(self.style.SUCCESS('='*60))
        self.stdout.write(self.style.SUCCESS('Starting Product Import from CSV...'))
        self.stdout.write(self.style.SUCCESS('='*60))
        
        # Read CSV and get unique products with their latest data
        products_data = {}
        with open(csv_path, 'r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                product_id = row['Product ID']
                # Keep the latest entry for each product
                products_data[product_id] = {
                    'category': row['Category'],
                    'inventory': int(row['Inventory Level']),
                    'price': float(row['Price'])
                }
        
        self.stdout.write(f'\nFound {len(products_data)} unique products')
        
        # Create categories
        categories = {}
        category_names = set(data['category'] for data in products_data.values())
        
        for cat_name in category_names:
            category, created = Category.objects.get_or_create(
                company=company,
                name=cat_name,
                defaults={'description': f'{cat_name} category products'}
            )
            categories[cat_name] = category
            if created:
                self.stdout.write(f'  ✓ Created category: {cat_name}')
        
        self.stdout.write(f'\nTotal categories: {len(categories)}')
        self.stdout.write('\nImporting products...\n')
        
        # Create products
        products_created = 0
        products_updated = 0
        
        for product_id, data in products_data.items():
            category = categories[data['category']]
            
            # Generate product name
            product_name = f"{data['category']} Product {product_id.replace('P', '')}"
            
            # Calculate pricing (realistic margins)
            price = data['price']
            purchase_price = round(price * 0.70, 2)  # 30% margin
            selling_price = round(price, 2)
            mrp = round(price * 1.20, 2)  # 20% above selling
            
            # Calculate stock thresholds
            inventory = data['inventory']
            minimum = max(5, inventory // 10)
            buffer = max(15, inventory // 4)
            maximum = inventory * 2
            
            # Create or update product
            product, created = Product.objects.update_or_create(
                company=company,
                product_code=product_id,
                defaults={
                    'product_name': product_name,
                    'category': category,
                    'description': f'{data["category"]} item from retail store inventory',
                    'purchase_price': purchase_price,
                    'selling_price': selling_price,
                    'mrp': mrp,
                    'discount': 0,
                    'current_quantity': inventory,
                    'minimum_quantity': minimum,
                    'buffer_quantity': buffer,
                    'maximum_quantity': maximum,
                    'unit': 'pcs',
                    'is_active': True
                }
            )
            
            if created:
                products_created += 1
                status = product.get_stock_status()
                self.stdout.write(
                    f'  ✓ {product_name} | Stock: {inventory} | Status: {status.upper()}'
                )
            else:
                products_updated += 1
        
        # Summary
        self.stdout.write(self.style.SUCCESS('\n' + '='*60))
        self.stdout.write(self.style.SUCCESS('Import Complete!'))
        self.stdout.write(self.style.SUCCESS('='*60))
        self.stdout.write(f'  Categories: {len(categories)}')
        self.stdout.write(f'  Products Created: {products_created}')
        self.stdout.write(f'  Products Updated: {products_updated}')
        self.stdout.write(f'  Total Products: {products_created + products_updated}')
        self.stdout.write(self.style.SUCCESS('='*60))
        self.stdout.write(self.style.SUCCESS('\nView products at: http://127.0.0.1:8000/products/'))
        self.stdout.write(self.style.SUCCESS('='*60))
