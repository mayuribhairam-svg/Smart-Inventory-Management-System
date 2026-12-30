from django.shortcuts import render

# Create your views here.

from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from companies.mixins import company_required
from .services import get_raw_material_transactions
from .algorithm import run_apriori


@login_required
@company_required
def apriori_analysis(request):

    company = request.user.company

    # Get raw material purchase transactions
    transactions, product_names = get_raw_material_transactions(company)

    # Run Apriori algorithm
    results = run_apriori(
        transactions,
        min_support=0.2,
        min_confidence=0.5
    )

    # Convert product codes into product names
    for rule in results['association_rules']:
        rule['antecedent'] = [
            product_names.get(code, code)
            for code in rule['antecedent']
        ]

        rule['consequent'] = [
            product_names.get(code, code)
            for code in rule['consequent']
        ]

    for itemset in results['frequent_itemsets']:
        itemset['items'] = [
            product_names.get(code, code)
            for code in itemset['items']
        ]

    context = {
        'frequent_itemsets': results['frequent_itemsets'],
        'association_rules': results['association_rules'],
        'total_transactions': len(transactions),
    }

    return render(
        request,
        'apriori/analysis.html',
        context
    )
