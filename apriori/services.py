
from collections import defaultdict

from purchases.models import Purchase
from products.models import Product


def get_raw_material_transactions(company):
    """
    Get company-wise raw material purchase transactions
    for Apriori analysis.
    """

    purchases = Purchase.objects.filter(
        company=company,
        product__product_type='RAW'
    ).exclude(
        invoice_number__isnull=True
    ).exclude(
        invoice_number=''
    ).select_related('product')

    grouped_transactions = defaultdict(set)

    for purchase in purchases:

        invoice_key = (
            purchase.invoice_number.strip(),
            purchase.purchase_date,
            purchase.supplier.strip().lower()
        )

        grouped_transactions[invoice_key].add(
            purchase.product.product_code
        )

    # Keep transactions having at least 2 different raw materials
    transactions = [
        sorted(products)
        for products in grouped_transactions.values()
        if len(products) >= 2
    ]

    # Product code to product name mapping
    product_names = dict(
        Product.objects.filter(
            company=company,
            product_type='RAW'
        ).values_list(
            'product_code',
            'product_name'
        )
    )

    return transactions, product_names
