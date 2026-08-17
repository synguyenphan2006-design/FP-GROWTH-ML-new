import pandas as pd
import ast
import sys
import os

# Cho phép import module từ src/fp_growth
sys.path.append(
    os.path.join(
        os.path.dirname(__file__),
        "fp_growth"
    )
)

from fp_tree import FPTree
from association_rules import generate_rules


INPUT_FILE = "data/processed/transactions.csv"


def load_transactions():

    df = pd.read_csv(INPUT_FILE)

    transactions = []

    for products in df["Products"]:

        transaction = ast.literal_eval(products)

        transactions.append(transaction)

    return transactions


def main():

    # ==========================
    # 1. LOAD TRANSACTIONS
    # ==========================

    transactions = load_transactions()

    print("===== TRANSACTION DATA =====")

    print(
        f"Transactions: "
        f"{len(transactions):,}"
    )

    # ==========================
    # 2. SETTINGS
    # ==========================

    min_support = 0.01

    min_count = int(
        len(transactions) *
        min_support
    )

    print(
        f"Minimum support: "
        f"{min_support:.1%}"
    )

    print(
        f"Minimum support count: "
        f"{min_count}"
    )

    # ==========================
    # 3. BUILD FP-TREE
    # ==========================

    print("\n===== BUILDING FP-TREE =====")

    tree = FPTree()

    tree.build_header_table(
        transactions
    )

    tree.build_tree(
        transactions
    )

    print("FP-Tree built successfully.")

    # ==========================
    # 4. MINING
    # ==========================

    print("\n===== MINING =====")

    patterns = tree.mine_patterns(
        min_count=min_count
    )

    print(
        f"Frequent itemsets: "
        f"{len(patterns):,}"
    )

    # ==========================
    # 5. SHOW TOP ITEMSETS
    # ==========================

    print("\n===== TOP 20 ITEMSETS =====")

    sorted_patterns = sorted(
        patterns.items(),
        key=lambda x: x[1],
        reverse=True
    )

    for pattern, count in sorted_patterns[:20]:

        support = (
            count /
            len(transactions)
        )

        print(
            f"{pattern} | "
            f"Count: {count} | "
            f"Support: {support:.4f}"
        )

    # ==========================
    # 6. ASSOCIATION RULES
    # ==========================

    print("\n===== ASSOCIATION RULES =====")

    rules = generate_rules(
        patterns,
        num_transactions=len(transactions),
        min_confidence=0.3,
        min_lift=1.0
    )

    print(
        f"Number of rules: "
        f"{len(rules):,}"
    )

    # ==========================
    # 7. SORT RULES
    # ==========================

    rules.sort(
        key=lambda rule: (
            rule["lift"],
            rule["confidence"]
        ),
        reverse=True
    )

    print("\n===== TOP 20 RULES =====")

    for rule in rules[:20]:

        print(
            f"{rule['antecedent']} "
            f"-> "
            f"{rule['consequent']} | "
            f"Support: "
            f"{rule['support']:.4f} | "
            f"Confidence: "
            f"{rule['confidence']:.4f} | "
            f"Lift: "
            f"{rule['lift']:.4f}"
        )

        # ==========================
    # SAVE ASSOCIATION RULES
    # ==========================

    rules_df = pd.DataFrame(rules)

    os.makedirs(
        "data/results",
        exist_ok=True
    )

    rules_file = "data/results/association_rules.csv"

    rules_df.to_csv(
        rules_file,
        index=False
    )

    print(
        f"Rules saved to: {rules_file}"
    )

        


if __name__ == "__main__":
    main()