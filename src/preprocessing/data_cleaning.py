import pandas as pd


# ============================================
# 1. LOAD DATA
# ============================================

DATA_PATH = "data/raw/Online Retail.csv"
OUTPUT_PATH = "data/processed/online_retail_clean.csv"

df = pd.read_csv(
    DATA_PATH,
    encoding="ISO-8859-1"
)

print("========== ORIGINAL DATA ==========")
print(f"Rows: {len(df):,}")
print(f"Columns: {len(df.columns)}")


# ============================================
# 2. REMOVE INDEX COLUMN
# ============================================

if "index" in df.columns:
    df = df.drop(columns=["index"])

print("\n========== AFTER REMOVE INDEX ==========")
print(f"Rows: {len(df):,}")


# ============================================
# 3. REMOVE CANCELLED INVOICES
# ============================================

cancelled = df["InvoiceNo"].astype(str).str.startswith("C")

print("\n========== CANCELLED INVOICES ==========")
print(f"Cancelled rows: {cancelled.sum():,}")

df = df[~cancelled].copy()

print(f"Rows remaining: {len(df):,}")


# ============================================
# 4. REMOVE INVALID QUANTITY
# ============================================

invalid_quantity = df["Quantity"] <= 0

print("\n========== INVALID QUANTITY ==========")
print(f"Invalid rows: {invalid_quantity.sum():,}")

df = df[df["Quantity"] > 0].copy()

print(f"Rows remaining: {len(df):,}")


# ============================================
# 5. REMOVE INVALID UNIT PRICE
# ============================================

invalid_price = df["UnitPrice"] <= 0

print("\n========== INVALID UNIT PRICE ==========")
print(f"Invalid rows: {invalid_price.sum():,}")

df = df[df["UnitPrice"] > 0].copy()

print(f"Rows remaining: {len(df):,}")


# ============================================
# 6. REMOVE MISSING DESCRIPTION
# ============================================

missing_description = df["Description"].isna()

print("\n========== MISSING DESCRIPTION ==========")
print(f"Missing rows: {missing_description.sum():,}")

df = df[df["Description"].notna()].copy()

print(f"Rows remaining: {len(df):,}")


# ============================================
# 7. REMOVE NON-PRODUCT ITEMS
# ============================================

NON_PRODUCT_CODES = [
    "AMAZONFEE",
    "B",
    "BANK CHARGES",
    "C2",
    "CRUK",
    "D",
    "DOT",
    "M",
    "PADS",
    "POST",
    "S",
    "79323GR",
    "79323LP"
]

before = len(df)

df = df[
    ~df["StockCode"].astype(str).str.upper().isin(
        [code.upper() for code in NON_PRODUCT_CODES]
    )
].copy()

removed = before - len(df)

print("\n========== NON-PRODUCT ITEMS ==========")
print(f"Removed rows: {removed:,}")
print(f"Rows remaining: {len(df):,}")


# ============================================
# 8. REMOVE GIFT VOUCHERS
# ============================================

gift_voucher = (
    df["StockCode"]
    .astype(str)
    .str.lower()
    .str.startswith("gift_")
)

print("\n========== GIFT VOUCHERS ==========")
print(f"Voucher rows: {gift_voucher.sum():,}")

df = df[~gift_voucher].copy()

print(f"Rows remaining: {len(df):,}")


# ============================================
# 9. REMOVE DUPLICATES
# ============================================

duplicates = df.duplicated().sum()

print("\n========== DUPLICATES ==========")
print(f"Duplicate rows: {duplicates:,}")

df = df.drop_duplicates().copy()

print(f"Rows remaining: {len(df):,}")


# ============================================
# 10. FINAL INFORMATION
# ============================================

print("\n========== FINAL DATA ==========")

print(f"Rows: {len(df):,}")
print(f"Columns: {len(df.columns)}")
print(f"Transactions: {df['InvoiceNo'].nunique():,}")
print(f"Products: {df['StockCode'].nunique():,}")

print("\nColumns:")
print(df.columns.tolist())


# ============================================
# 11. SAVE CLEAN DATA
# ============================================

df.to_csv(
    OUTPUT_PATH,
    index=False,
    encoding="utf-8-sig"
)

print("\n========== SAVED ==========")
print(f"File: {OUTPUT_PATH}")