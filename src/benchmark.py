import time
import pandas as pd
import ast
import sys
import os

# Cho phép import module FP-Growth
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


def run_experiment(transactions, min_support):

    # --------------------------------
    # Tính minimum support count
    # --------------------------------

    min_count = int(
        len(transactions) * min_support
    )

    # --------------------------------
    # Bắt đầu đo thời gian
    # --------------------------------

    start_time = time.perf_counter()

    # --------------------------------
    # Xây dựng FP-Tree
    # --------------------------------

    tree = FPTree()

    tree.build_header_table(
        transactions
    )

    tree.build_tree(
        transactions
    )

    # --------------------------------
    # Mining
    # --------------------------------

    patterns = tree.mine_patterns(
        min_count=min_count
    )

    mining_time = time.perf_counter()

    # --------------------------------
    # Generate Association Rules
    # --------------------------------

    rules = generate_rules(
        patterns,
        num_transactions=len(transactions),
        min_confidence=0.3,
        min_lift=1.0
    )

    end_time = time.perf_counter()

    # --------------------------------
    # Kết quả
    # --------------------------------

    tree_and_mining_time = (
        mining_time - start_time
    )

    total_time = (
        end_time - start_time
    )

    return {
        "min_support": min_support,
        "min_count": min_count,
        "frequent_itemsets": len(patterns),
        "association_rules": len(rules),
        "tree_mining_time": tree_and_mining_time,
        "total_time": total_time
    }


def main():

    print("===== LOADING DATA =====")

    transactions = load_transactions()

    print(
        f"Transactions: "
        f"{len(transactions):,}"
    )

    # --------------------------------
    # Các mức support cần thử
    # --------------------------------

    support_values = [
        0.01,
        0.02,
        0.03,
        0.04,
        0.05
    ]

    results = []

    print("\n===== BENCHMARK =====")

    for support in support_values:

        print(
            f"\nRunning "
            f"min_support = {support:.0%}"
        )

        result = run_experiment(
            transactions,
            support
        )

        results.append(result)

        print(
            f"Minimum count: "
            f"{result['min_count']}"
        )

        print(
            f"Frequent itemsets: "
            f"{result['frequent_itemsets']:,}"
        )

        print(
            f"Association rules: "
            f"{result['association_rules']:,}"
        )

        print(
            f"Tree + Mining time: "
            f"{result['tree_mining_time']:.4f} seconds"
        )

        print(
            f"Total time: "
            f"{result['total_time']:.4f} seconds"
        )

    # --------------------------------
    # Tạo DataFrame
    # --------------------------------

    results_df = pd.DataFrame(results)

    print("\n===== FINAL RESULTS =====")

    print(results_df.to_string(index=False))

    # --------------------------------
    # Lưu kết quả
    # --------------------------------

    output_dir = "data/results"

    os.makedirs(
        output_dir,
        exist_ok=True
    )

    output_file = (
        f"{output_dir}/"
        f"performance_results.csv"
    )

    results_df.to_csv(
        output_file,
        index=False
    )

    print("\n===== SAVED =====")
    print(
        f"File: {output_file}"
    )


if __name__ == "__main__":
    main()