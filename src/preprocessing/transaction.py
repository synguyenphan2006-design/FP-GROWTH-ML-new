import pandas as pd
import matplotlib.pyplot as plt

# ============================================
# 1. LOAD CLEAN DATA
# ============================================

DATA_PATH = "data/processed/online_retail_clean.csv"

df = pd.read_csv(DATA_PATH)

print("========== CLEAN DATA ==========")
print(f"Rows: {len(df):,}")
print(f"Transactions: {df['InvoiceNo'].nunique():,}")
print(f"Products: {df['StockCode'].nunique():,}")


# ============================================
# 2. CREATE TRANSACTIONS
# ============================================

transactions = (
    df.groupby("InvoiceNo")["StockCode"]
    .apply(lambda products: sorted(set(products)))
    .tolist()
)


# ============================================
# 3. TRANSACTION INFORMATION
# ============================================

transaction_sizes = [len(transaction) for transaction in transactions]


# ============================================
# 4. TRANSACTION SIZE ANALYSIS
# ============================================

transaction_df = (
    df.groupby("InvoiceNo")["StockCode"]
    .apply(lambda products: sorted(set(products)))
    .reset_index(name="Items")
)

transaction_df["ItemCount"] = transaction_df["Items"].apply(len)

print("\n========== TRANSACTION SIZE ==========")

print(
    transaction_df[
        ["InvoiceNo", "ItemCount"]
    ]
    .sort_values("ItemCount", ascending=False)
    .head(20)
    .to_string(index=False)
)


print("\n========== LARGE TRANSACTION DETAILS ==========")

large_invoice = "573585"

large_transaction = transaction_df[
    transaction_df["InvoiceNo"].astype(str) == large_invoice
]

print(large_transaction[["InvoiceNo", "ItemCount"]])

print("\nProducts:")
print(large_transaction.iloc[0]["Items"][:50])

print("\n========== INVOICE 573585 RAW DATA ==========")

print(
    df[df["InvoiceNo"].astype(str) == "573585"]
    [["InvoiceNo", "StockCode", "Description", "Quantity", "UnitPrice", "Country"]]
    .head(50)
    .to_string(index=False)
)


invoice_573585 = df[
    df["InvoiceNo"].astype(str) == "573585"
]

print("\n========== INVOICE SUMMARY ==========")

print("Rows:", len(invoice_573585))
print("Unique products:", invoice_573585["StockCode"].nunique())
print("Country:", invoice_573585["Country"].unique())
print("CustomerID:", invoice_573585["CustomerID"].unique())
print("Total quantity:", invoice_573585["Quantity"].sum())
print("Total value:",
      (invoice_573585["Quantity"] * invoice_573585["UnitPrice"]).sum())


print("\n========== TRANSACTION STATISTICS ==========")

print(
    transaction_df["ItemCount"].describe(
        percentiles=[
            0.25,
            0.50,
            0.75,
            0.90,
            0.95,
            0.99,
            0.995,
            0.999
        ]
    )
)


# ============================================
# 5. PRODUCT FREQUENCY
# ============================================

product_frequency = (
    df.groupby("StockCode")["InvoiceNo"]
    .nunique()
    .sort_values(ascending=False)
)

print("\n========== TOP 20 PRODUCTS ==========")

print(
    product_frequency
    .head(20)
    .to_string()
)


# ============================================
# 6. PRODUCT SUPPORT
# ============================================

number_of_transactions = transaction_df.shape[0]

product_support = (
    product_frequency / number_of_transactions
)

print("\n========== TOP 20 PRODUCT SUPPORT ==========")

print(
    product_support
    .head(20)
    .to_string()
)


# ============================================
# 7. PRODUCT SUPPORT DISTRIBUTION
# ============================================

plt.figure(figsize=(10, 6))

plt.hist(
    product_support,
    bins=50
)

plt.xlabel("Support")
plt.ylabel("Number of Products")
plt.title("Distribution of Product Support")

plt.tight_layout()
plt.show()


# ============================================
# 8. TOP 20 PRODUCTS
# ============================================

top_20 = product_frequency.head(20).sort_values()

plt.figure(figsize=(10, 8))

plt.barh(
    top_20.index.astype(str),
    top_20.values
)

plt.xlabel("Number of Transactions")
plt.ylabel("StockCode")
plt.title("Top 20 Most Frequent Products")

plt.tight_layout()
plt.show()


# ============================================
# 9. TRANSACTION SIZE DISTRIBUTION
# ============================================

plt.figure(figsize=(10, 6))

plt.hist(
    transaction_df["ItemCount"],
    bins=50
)

plt.xlabel("Number of Items per Transaction")
plt.ylabel("Number of Transactions")
plt.title("Distribution of Transaction Size")

plt.tight_layout()
plt.show()


print("\n========== TRANSACTION DATASET ==========")

print(f"Number of transactions: {len(transactions):,}")
print(f"Number of unique products: {df['StockCode'].nunique():,}")

print(
    f"Average items / transaction: "
    f"{sum(transaction_sizes) / len(transaction_sizes):.2f}"
)

print(
    f"Minimum items / transaction: "
    f"{min(transaction_sizes)}"
)

print(
    f"Maximum items / transaction: "
    f"{max(transaction_sizes)}"
)