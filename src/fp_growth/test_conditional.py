from fp_tree import FPTree


transactions = [
    ["A", "B", "C"],
    ["A", "B"],
    ["A", "C"],
    ["A", "B", "C"],
    ["B", "C"]
]


tree = FPTree()

tree.build_header_table(transactions)

tree.build_tree(transactions)


print("===== CONDITIONAL PATTERN BASE =====")

pattern_base = tree.get_conditional_pattern_base("C")

for path, count in pattern_base:

    print(
        f"Path: {path} | Count: {count}"
    )