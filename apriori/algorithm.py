
from itertools import combinations


def run_apriori(transactions, min_support=0.2, min_confidence=0.5):
    """
    Apriori Algorithm
    Finds frequent itemsets and association rules.
    """

    # Remove empty transactions and duplicate products
    transactions = [
        set(transaction)
        for transaction in transactions
        if transaction
    ]

    total_transactions = len(transactions)

    if total_transactions == 0:
        return {
            'frequent_itemsets': [],
            'association_rules': []
        }

    # Find all unique products
    all_items = sorted(set().union(*transactions))

    frequent_itemsets = {}

    # Step 1: Find frequent itemsets
    k = 1

    while True:

        candidates = list(combinations(all_items, k))

        current_frequent = {}

        for candidate in candidates:

            candidate_set = frozenset(candidate)

            # For k > 1, all smaller subsets must be frequent
            if k > 1:
                subsets = combinations(candidate, k - 1)

                if not all(
                    frozenset(subset) in frequent_itemsets
                    for subset in subsets
                ):
                    continue

            count = sum(
                1 for transaction in transactions
                if candidate_set.issubset(transaction)
            )

            support = count / total_transactions

            if support >= min_support:
                current_frequent[candidate_set] = support

        if not current_frequent:
            break

        frequent_itemsets.update(current_frequent)
        k += 1

        if k > len(all_items):
            break

    # Step 2: Generate association rules
    association_rules = []

    for itemset, itemset_support in frequent_itemsets.items():

        if len(itemset) < 2:
            continue

        items = sorted(itemset)

        for size in range(1, len(items)):

            for antecedent_items in combinations(items, size):

                antecedent = frozenset(antecedent_items)
                consequent = itemset - antecedent

                antecedent_support = frequent_itemsets.get(antecedent)

                if not antecedent_support:
                    continue

                consequent_support = frequent_itemsets.get(consequent)

                if not consequent_support:
                    continue

                confidence = itemset_support / antecedent_support

                lift = confidence / consequent_support

                if confidence >= min_confidence:

                    association_rules.append({
                        'antecedent': sorted(antecedent),
                        'consequent': sorted(consequent),
                        'support': round(itemset_support, 3),
                        'confidence': round(confidence, 3),
                        'lift': round(lift, 3),
                    })

    return {
        'frequent_itemsets': [
            {
                'items': sorted(itemset),
                'support': round(support, 3)
            }
            for itemset, support in frequent_itemsets.items()
        ],
        'association_rules': association_rules
    }
