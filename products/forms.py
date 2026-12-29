
from django import forms
from .models import Product, Category


class ProductForm(forms.ModelForm):
    initial_stock = forms.IntegerField(required=False, initial=0)

    class Meta:
        model = Product
        fields = [
            'product_code',
            'product_name',
            'product_type',
            'description',
            'category',
            'unit',
            'purchase_price',
            'selling_price',
            'mrp',
            'discount',
            'minimum_quantity',
            'buffer_quantity',
            'maximum_quantity',
            'is_active'
        ]
        widgets = {
            'product_type': forms.Select(attrs={
                'class': 'form-control'
            }),
        }
