import pandas as pd
import numpy as np


# ==============================
# 1. LOAD DATA
# ==============================

DATA_PATH = "data/raw/Online Retail.csv"

df = pd.read_csv(
    DATA_PATH,
    encoding="ISO-8859-1"
)


# ==============================
# 2. BASIC INFORMATION
# ==============================

print("===== DATASET SHAPE =====")
print(df.shape)

print("\n===== COLUMNS =====")
print(df.columns.tolist())

print("\n===== FIRST 5 ROWS =====")
print(df.head())


# ==============================
# 3. DATA TYPES
# ==============================

print("\n===== DATA INFO =====")
df.info()


# ==============================
# 4. MISSING VALUES
# ==============================

print("\n===== MISSING VALUES =====")
print(df.isnull().sum())


# ==============================
# 5. DUPLICATES
# ==============================

print("\n===== DUPLICATE ROWS =====")
print(df.duplicated().sum())


# ==============================
# 6. QUANTITY CHECK
# ==============================

print("\n===== NEGATIVE QUANTITY =====")
print((df["Quantity"] < 0).sum())


# ==============================
# 7. UNIT PRICE CHECK
# ==============================

print("\n===== INVALID UNIT PRICE =====")
print((df["UnitPrice"] <= 0).sum())


# ==============================
# 8. PRODUCT CHECK
# ==============================

print("\n===== UNIQUE PRODUCTS =====")
print("StockCode:", df["StockCode"].nunique())
print("Description:", df["Description"].nunique())


# ==============================
# 9. TRANSACTION CHECK
# ==============================

print("\n===== TRANSACTIONS =====")
print("Number of invoices:", df["InvoiceNo"].nunique())


# ==============================
# 10. CANCELLED CHECK
# ==============================
print("\n===== CANCELLED INVOICES =====")

cancelled = df["InvoiceNo"].astype(str).str.startswith("C")

print("Cancelled rows:", cancelled.sum())
print("Cancelled invoices:", df.loc[cancelled, "InvoiceNo"].nunique())

print("\n===== CANCELLED SAMPLE =====")
print(
    df.loc[
        cancelled,
        ["InvoiceNo", "StockCode", "Description", "Quantity", "UnitPrice"]
    ].head(10)
)

# ==============================
# 10. STOCKCODE CHECK
# ==============================

print("\n===== TOP STOCK CODES =====")
print(df["StockCode"].value_counts().head(20))

print("\n===== STOCK CODE SAMPLE =====")
print(df[["StockCode", "Description"]].drop_duplicates().head(30))

print("\n===== SPECIAL STOCK CODES =====")

special_codes = (
    df["StockCode"]
    .astype(str)
    .str.upper()
)

print(
    df.loc[
        ~special_codes.str.match(r"^[0-9]+[A-Z]?$|^[0-9]+$"),
        ["StockCode", "Description"]
    ]
    .drop_duplicates()
    .sort_values("StockCode")
    .to_string(index=False)
)


print("\n===== SPECIAL CODE DETAILS =====")

special_codes = [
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
    "79323LP",
]

print(
    df[df["StockCode"].isin(special_codes)]
    [["InvoiceNo", "StockCode", "Description", "Quantity", "UnitPrice"]]
    .drop_duplicates()
    .to_string(index=False)
)


print("\n===== GIFT VOUCHERS =====")

print(
    df[df["StockCode"].astype(str).str.startswith("gift_")]
    [["InvoiceNo", "StockCode", "Description", "Quantity", "UnitPrice"]]
    .drop_duplicates()
    .to_string(index=False)
)