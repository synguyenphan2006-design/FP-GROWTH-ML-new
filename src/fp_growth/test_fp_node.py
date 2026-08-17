from fp_node import FPNode


# ==========================
# CREATE ROOT
# ==========================

root = FPNode(
    item="ROOT",
    count=0
)


# ==========================
# CREATE CHILD A
# ==========================

node_a = root.add_child("A")

node_a.increment(3)


# ==========================
# CREATE CHILD B
# ==========================

node_b = node_a.add_child("B")

node_b.increment(2)


# ==========================
# PRINT
# ==========================

print("===== ROOT =====")
print("Item:", root.item)
print("Count:", root.count)

print("\n===== NODE A =====")
print("Item:", node_a.item)
print("Count:", node_a.count)
print("Parent:", node_a.parent.item)

print("\n===== NODE B =====")
print("Item:", node_b.item)
print("Count:", node_b.count)
print("Parent:", node_b.parent.item)