from fp_tree import FPTree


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
# PRINT RESULT
# ==========================

print("===== FREQUENT ITEMSETS =====")

for pattern, count in patterns.items():

    print(
        f"{pattern} : {count}"
    )