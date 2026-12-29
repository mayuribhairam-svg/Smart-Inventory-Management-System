#!/usr/bin/env python
"""Setup database - run migrations"""
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.core.management import call_command

print("Making migrations...")
call_command('makemigrations')

print("\nRunning migrations...")
call_command('migrate')

print("\nDatabase setup complete!")
