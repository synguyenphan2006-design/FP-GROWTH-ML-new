import pandas as pd


INPUT_FILE = "data/processed/online_retail_clean.csv"
OUTPUT_FILE = "data/processed/transactions.csv"


def load_data():
    """Đọc dữ liệu đã làm sạch."""
    df = pd.read_csv(INPUT_FILE)

    print("===== CLEAN DATA =====")
    print(f"Rows: {len(df):,}")
    print(f"Transactions: {df['InvoiceNo'].nunique():,}")
    print(f"Products: {df['StockCode'].nunique():,}")

    return df


def build_transactions(df):
    """
    Chuyển dữ liệu dạng từng dòng sản phẩm
    thành danh sách sản phẩm theo từng hóa đơn.
    """

    transactions = (
        df.groupby("InvoiceNo")["StockCode"]
        .apply(lambda x: sorted(set(x)))
        .reset_index()
    )

    transactions.columns = [
        "InvoiceNo",
        "Products"
    ]

    return transactions


def main():

    # ==========================
    # 1. LOAD DATA
    # ==========================

    df = load_data()

    # ==========================
    # 2. BUILD TRANSACTIONS
    # ==========================

    transactions = build_transactions(df)

    # ==========================
    # 3. DISPLAY
    # ==========================

    print("\n===== TRANSACTION DATA =====")

    print(
        f"Number of transactions: "
        f"{len(transactions):,}"
    )

    print(
        f"Average products / transaction: "
        f"{transactions['Products'].apply(len).mean():.2f}"
    )

    print("\n===== FIRST 5 TRANSACTIONS =====")

    for _, row in transactions.head().iterrows():

        print(
            f"Invoice: {row['InvoiceNo']}"
        )

        print(
            f"Products: {row['Products']}"
        )

        print()

    # ==========================
    # 4. SAVE
    # ==========================

    transactions.to_csv(
        OUTPUT_FILE,
        index=False
    )

    print("===== SAVED =====")
    print(f"File: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()