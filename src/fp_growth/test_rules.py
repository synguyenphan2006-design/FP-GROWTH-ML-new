from fp_tree import FPTree
from association_rules import generate_rules


transactions = [
    ["A", "B", "C"],
    ["A", "B"],
    ["A", "C"],
    ["A", "B", "C"],
    ["B", "C"]
]


# ==========================
# BUILD FP-TREE
# ==========================

tree = FPTree()

tree.build_header_table(
    transactions
)

tree.build_tree(
    transactions
)


# ==========================
# MINING
# ==========================

patterns = tree.mine_patterns(
    min_count=2
)


# ==========================
# GENERATE RULES
# ==========================

rules = generate_rules(
    patterns,
    num_transactions=len(transactions),
    min_confidence=0.0,
    min_lift=0.0
)


# ==========================
# PRINT RULES
# ==========================

print("===== ASSOCIATION RULES =====")

for rule in rules:

    print(
        f"{rule['antecedent']} "
        f"-> "
        f"{rule['consequent']} | "
        f"Support: {rule['support']:.2f} | "
        f"Confidence: {rule['confidence']:.2f} | "
        f"Lift: {rule['lift']:.2f}"
    )