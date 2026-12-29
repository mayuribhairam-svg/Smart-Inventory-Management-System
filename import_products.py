#!/usr/bin/env python
"""Import products from CSV file"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.core.management import call_command

print("="*60)
print("Importing Products from CSV...")
print("="*60)

call_command('import_products_simple')

print("\n" + "="*60)
print("Import complete! Login and check your products page.")
print("="*60)
