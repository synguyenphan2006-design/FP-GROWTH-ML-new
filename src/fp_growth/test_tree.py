from fp_tree import FPTree


transactions = [
    ["A", "B", "C"],
    ["A", "B"],
    ["A", "C"],
    ["A", "B", "C"],
    ["B", "C"]
]


tree = FPTree()

# Bước 1: Header Table
tree.build_header_table(
    transactions
)

# Bước 2: FP-Tree
tree.build_tree(
    transactions
)

# In cây
print("===== FP-TREE =====")

tree.print_tree()