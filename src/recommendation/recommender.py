import pandas as pd
import ast
import os


RULES_FILE = "data/results/association_rules.csv"
PRODUCT_FILE = "data/processed/online_retail_clean.csv"


def load_rules():
    """
    Đọc association rules đã được lưu.
    """

    if not os.path.exists(RULES_FILE):
        raise FileNotFoundError(
            f"Không tìm thấy file rules: {RULES_FILE}"
        )

    rules = pd.read_csv(RULES_FILE)

    return rules


def load_products():
    """
    Đọc thông tin sản phẩm để chuyển StockCode
    thành tên sản phẩm.
    """

    df = pd.read_csv(PRODUCT_FILE)

    products = (
        df[
            ["StockCode", "Description"]
        ]
        .dropna()
        .drop_duplicates(
            subset=["StockCode"]
        )
    )

    return products


def find_recommendations(
    cart_products,
    rules,
    products,
    top_n=5
):
    """
    Tìm sản phẩm đề xuất dựa trên toàn bộ sản phẩm
    hiện có trong giỏ hàng.
    """

    recommendations = []

    cart_products = set(
        str(product)
        for product in cart_products
    )

    for _, rule in rules.iterrows():

        antecedent = set(
            str(item)
            for item in ast.literal_eval(
                rule["antecedent"]
            )
        )

        consequent = ast.literal_eval(
            rule["consequent"]
        )

        # Rule chỉ được áp dụng khi toàn bộ
        # antecedent nằm trong giỏ hàng
        if antecedent.issubset(cart_products):

            for item in consequent:

                item = str(item)

                # Không đề xuất sản phẩm
                # đã có trong giỏ
                if item not in cart_products:

                    recommendations.append({
                        "StockCode": item,
                        "Support": rule["support"],
                        "Confidence": rule["confidence"],
                        "Lift": rule["lift"]
                    })

    if not recommendations:
        return pd.DataFrame()

    result = pd.DataFrame(
        recommendations
    )

    # Sắp xếp theo độ mạnh của rule
    result = (
        result
        .sort_values(
            by=[
                "Lift",
                "Confidence",
                "Support"
            ],
            ascending=False
        )
        .drop_duplicates(
            subset=["StockCode"]
        )
        .head(top_n)
    )

    # Thêm tên sản phẩm
    result = result.merge(
        products,
        on="StockCode",
        how="left"
    )

    return result[
        [
            "StockCode",
            "Description",
            "Support",
            "Confidence",
            "Lift"
        ]
    ]
def find_cart_recommendations(
    cart_products,
    rules,
    products,
    top_n=5
):
    """
    Tìm sản phẩm đề xuất dựa trên toàn bộ giỏ hàng.
    """

    recommendations = []

    cart_products = set(
        str(product)
        for product in cart_products
    )

    for _, rule in rules.iterrows():

        antecedent = set(
            str(item)
            for item in ast.literal_eval(
                rule["antecedent"]
            )
        )

        consequent = ast.literal_eval(
            rule["consequent"]
        )

        # Antecedent phải nằm trong giỏ hàng
        if antecedent.issubset(cart_products):

            for item in consequent:

                item = str(item)

                # Không đề xuất sản phẩm
                # đã có trong giỏ hàng
                if item not in cart_products:

                    recommendations.append({
                        "StockCode": item,
                        "Support": rule["support"],
                        "Confidence": rule["confidence"],
                        "Lift": rule["lift"]
                    })

    if not recommendations:
        return pd.DataFrame()

    result = pd.DataFrame(
        recommendations
    )

    # Sắp xếp rule mạnh nhất
    result = (
        result
        .sort_values(
            by=[
                "Lift",
                "Confidence",
                "Support"
            ],
            ascending=False
        )
        .drop_duplicates(
            subset=["StockCode"]
        )
        .head(top_n)
    )

    # Thêm tên sản phẩm
    result = result.merge(
        products,
        on="StockCode",
        how="left"
    )

    return result[
        [
            "StockCode",
            "Description",
            "Support",
            "Confidence",
            "Lift"
        ]
    ]

def main():

    print("===== LOADING RULES =====")

    rules = load_rules()

    print(
        f"Number of rules: "
        f"{len(rules):,}"
    )

    print("\n===== LOADING PRODUCTS =====")

    products = load_products()

    print(
        f"Number of products: "
        f"{len(products):,}"
    )

    # ==========================
    # TEST PRODUCT
    # ==========================

    print("\n===== TEST CART RECOMMENDATION =====")

    cart = ["22698"]

    result = find_cart_recommendations(
        cart,
        rules,
        products,
        top_n=5
    )

    print(result.to_string(index=False))

if __name__ == "__main__":
    main()