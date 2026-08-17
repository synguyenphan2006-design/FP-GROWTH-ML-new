from fp_tree import FPTree


transactions = [
    ["A", "B", "C"],
    ["A", "B"],
    ["A", "C"],
    ["A", "B", "C"],
    ["B", "C"]
]


# ==========================
# BUILD ORIGINAL TREE
# ==========================

tree = FPTree()

tree.build_header_table(transactions)

tree.build_tree(transactions)


# ==========================
# GET PATTERN BASE OF C
# ==========================

pattern_base = \
    tree.get_conditional_pattern_base("C")


print("===== CONDITIONAL PATTERN BASE =====")

for path, count in pattern_base:

    print(
        f"Path: {path} | Count: {count}"
    )


# ==========================
# BUILD CONDITIONAL TREE
# ==========================

conditional_tree = \
    tree.build_conditional_tree(
        pattern_base,
        min_count=1
    )


# ==========================
# PRINT TREE
# ==========================

print("\n===== CONDITIONAL FP-TREE =====")

conditional_tree.print_tree()