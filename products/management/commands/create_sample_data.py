from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from companies.models import Company
from products.models import Product, Category
import random

User = get_user_model()


class Command(BaseCommand):
    help = 'Create sample data for testing dashboard'

    def handle(self, *args, **options):
        # Get first company
        company = Company.objects.first()
        if not company:
            self.stdout.write(self.style.ERROR('No company found. Please create a company first.'))
            return

        # Create categories
        categories = [
            'Electronics',
            'Clothing',
            'Home & Garden',
            'Sports',
            'Books'
        ]
        
        created_categories = []
        for cat_name in categories:
            category, created = Category.objects.get_or_create(
                company=company,
                name=cat_name
            )
            created_categories.append(category)

        # Sample products with varied stock levels
        sample_products = [
            {'name': 'iPhone 13', 'category': 'Electronics', 'price': 45000, 'stock': 150, 'min': 20, 'max': 200},
            {'name': 'Samsung Galaxy S21', 'category': 'Electronics', 'price': 35000, 'stock': 75, 'min': 15, 'max': 150},
            {'name': 'MacBook Air', 'category': 'Electronics', 'price': 85000, 'stock': 25, 'min': 10, 'max': 50},
            {'name': 'T-Shirt Cotton', 'category': 'Clothing', 'price': 500, 'stock': 0, 'min': 50, 'max': 300},  # Out of stock
            {'name': 'Jeans Denim', 'category': 'Clothing', 'price': 1200, 'stock': 8, 'min': 20, 'max': 100},  # Critical
            {'name': 'Office Chair', 'category': 'Home & Garden', 'price': 5500, 'stock': 15, 'min': 10, 'max': 30},  # Low stock
            {'name': 'Study Table', 'category': 'Home & Garden', 'price': 8500, 'stock': 45, 'min': 15, 'max': 60},
            {'name': 'Cricket Bat', 'category': 'Sports', 'price': 2500, 'stock': 30, 'min': 10, 'max': 40},
            {'name': 'Football', 'category': 'Sports', 'price': 800, 'stock': 55, 'min': 20, 'max': 80},
            {'name': 'Python Programming Book', 'category': 'Books', 'price': 650, 'stock': 120, 'min': 30, 'max': 150},
        ]

        for product_data in sample_products:
            # Get category
            category = Category.objects.filter(company=company, name=product_data['category']).first()
            
            # Create product if doesn't exist
            product, created = Product.objects.get_or_create(
                company=company,
                product_name=product_data['name'],
                defaults={
                    'category': category,
                    'purchase_price': product_data['price'] * 0.7,  # 70% of selling price
                    'selling_price': product_data['price'],
                    'mrp': product_data['price'] * 1.1,  # 110% of selling price
                    'current_quantity': product_data['stock'],
                    'minimum_quantity': product_data['min'],
                    'buffer_quantity': product_data['min'] + 10,
                    'maximum_quantity': product_data['max'],
                    'unit': 'pcs'
                }
            )
            
            if created:
                self.stdout.write(f'Created product: {product.product_name} with stock: {product.current_quantity}')
            else:
                # Update stock levels
                product.current_quantity = product_data['stock']
                product.minimum_quantity = product_data['min']
                product.maximum_quantity = product_data['max']
                product.save()
                self.stdout.write(f'Updated product: {product.product_name} with stock: {product.current_quantity}')

        self.stdout.write(self.style.SUCCESS('Successfully created sample data!'))
        self.stdout.write(f'Created {len(sample_products)} products across {len(categories)} categories')