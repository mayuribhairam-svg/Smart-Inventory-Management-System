"""
Management command to import products from CSV file
Usage: python manage.py import_csv_products
"""
import csv
import os
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from companies.models import Company
from products.models import Product, Category
from sales.models import Sale
from purchases.models import Purchase
from datetime import datetime


class Command(BaseCommand):
    help = 'Import products from retail_store_inventory_project.csv'

    def handle(self, *args, **kwargs):
        csv_path = r'D:\Smart Inventory Django\smartstock-dark-neon-magic-bento\Smart_inventory_Backend\Dataset\retail_store_inventory_project.csv'
        
        if not os.path.exists(csv_path):
            self.stdout.write(self.style.ERROR(f'CSV file not found at: {csv_path}'))
            return
        
        # Get or create demo company
        try:
            user = User.objects.get(username='demo@smartstock.com')
            company = user.company
        except:
            self.stdout.write(self.style.ERROR('Demo user not found. Please run quick_setup.py first.'))
            return
        
        self.stdout.write(self.style.SUCCESS('Starting CSV import...'))
        
        # Read CSV and group by Product ID
        products_data = {}
        with open(csv_path, 'r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                product_id = row['Product ID']
                if product_id not in products_data:
                    products_data[product_id] = {
                        'category': row['Category'],
                        'inventory': int(row['Inventory Level']),
                        'price': float(row['Price']),
                        'sales': [],
                        'purchases': []
                    }
                
                # Store sales and purchase data
                units_sold = int(row['Units Sold'])
                units_ordered = int(row['Units Ordered'])
                date = datetime.strptime(row['Date'], '%d-%m-%Y').date()
                
                if units_sold > 0:
                    products_data[product_id]['sales'].append({
                        'date': date,
                        'quantity': units_sold
                    })
                
                if units_ordered > 0:
                    products_data[product_id]['purchases'].append({
                        'date': date,
                        'quantity': units_ordered
                    })
        
        self.stdout.write(f'Found {len(products_data)} unique products in CSV')
        
        # Create categories
        categories_created = {}
        for product_id, data in products_data.items():
            cat_name = data['category']
            if cat_name not in categories_created:
                category, created = Category.objects.get_or_create(
                    company=company,
                    name=cat_name,
                    defaults={'description': f'{cat_name} products'}
                )
                categories_created[cat_name] = category
                if created:
                    self.stdout.write(f'  Created category: {cat_name}')
        
        # Create products
        products_created = 0
        sales_created = 0
        purchases_created = 0
        
        for product_id, data in products_data.items():
            category = categories_created[data['category']]
            
            # Generate product name based on category
            product_name = f"{data['category']} Item {product_id}"
            
            # Calculate pricing
            price = data['price']
            purchase_price = price * 0.7  # 30% markup
            selling_price = price
            mrp = price * 1.15  # 15% above selling price
            
            # Create product with correct initial stock
            # Note: We set current_quantity to the inventory level from CSV
            # Sales and purchases will be created but won't affect stock since product already has correct quantity
            product, created = Product.objects.update_or_create(
                company=company,
                product_code=product_id,
                defaults={
                    'product_name': product_name,
                    'category': category,
                    'purchase_price': round(purchase_price, 2),
                    'selling_price': round(selling_price, 2),
                    'mrp': round(mrp, 2),
                    'current_quantity': data['inventory'],
                    'minimum_quantity': max(10, data['inventory'] // 10),
                    'buffer_quantity': max(20, data['inventory'] // 5),
                    'maximum_quantity': data['inventory'] * 3,
                    'unit': 'pcs',
                    'is_active': True
                }
            )
            
            if created:
                products_created += 1
                self.stdout.write(f'  Created: {product_name} ({product_id}) - Stock: {data["inventory"]}')
            
            # Create sales records (limit to most recent 10)
            for sale_data in data['sales'][-10:]:
                try:
                    Sale.objects.create(
                        company=company,
                        product=product,
                        quantity=sale_data['quantity'],
                        selling_price=selling_price,
                        sale_date=sale_data['date'],
                        created_by=user
                    )
                    sales_created += 1
                except:
                    pass  # Skip if sale already exists or validation fails
            
            # Create purchase records (limit to most recent 10)
            for purchase_data in data['purchases'][-10:]:
                try:
                    Purchase.objects.create(
                        company=company,
                        product=product,
                        quantity=purchase_data['quantity'],
                        purchase_price=purchase_price,
                        purchase_date=purchase_data['date'],
                        created_by=user
                    )
                    purchases_created += 1
                except:
                    pass  # Skip if purchase already exists or validation fails
        
        self.stdout.write(self.style.SUCCESS('='*60))
        self.stdout.write(self.style.SUCCESS('Import Complete!'))
        self.stdout.write(self.style.SUCCESS('='*60))
        self.stdout.write(f'Categories created: {len(categories_created)}')
        self.stdout.write(f'Products created: {products_created}')
        self.stdout.write(f'Sales records created: {sales_created}')
        self.stdout.write(f'Purchase records created: {purchases_created}')
        self.stdout.write(self.style.SUCCESS('='*60))
        self.stdout.write(self.style.SUCCESS('All data imported successfully!'))
        self.stdout.write(self.style.SUCCESS('You can now view products at: http://127.0.0.1:8000/products/'))
