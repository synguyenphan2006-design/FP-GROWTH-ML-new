import sys
import os

# Cho phép import recommender.py
sys.path.append(
    os.path.dirname(os.path.abspath(__file__))
)

from recommender import (
    load_rules,
    load_products,
    find_recommendations
)


def test_load_rules():

    rules = load_rules()

    print("\n===== TEST 1: LOAD RULES =====")

    print(
        f"Number of rules: {len(rules):,}"
    )

    assert len(rules) > 0

    print("PASS")


def test_load_products():

    products = load_products()

    print("\n===== TEST 2: LOAD PRODUCTS =====")

    print(
        f"Number of products: "
        f"{len(products):,}"
    )

    assert len(products) > 0

    print("PASS")


def test_recommendation():

    rules = load_rules()
    products = load_products()

    product_code = "22698"

    result = find_recommendations(
        product_code,
        rules,
        products,
        top_n=5
    )

    print(
        f"\n===== TEST 3: "
        f"RECOMMENDATION ====="
    )

    print(
        f"Input product: {product_code}"
    )

    print("\nRecommendations:")

    if result.empty:

        print(
            "No recommendations found."
        )

    else:

        print(
            result.to_string(
                index=False
            )
        )

    assert not result.empty

    print("\nPASS")


def test_top_n():

    rules = load_rules()
    products = load_products()

    product_code = "22698"

    result = find_recommendations(
        product_code,
        rules,
        products,
        top_n=5
    )

    print(
        "\n===== TEST 4: TOP N ====="
    )

    print(
        f"Number of recommendations: "
        f"{len(result)}"
    )

    assert len(result) <= 5

    print("PASS")


def test_no_duplicate_products():

    rules = load_rules()
    products = load_products()

    product_code = "22698"

    result = find_recommendations(
        product_code,
        rules,
        products,
        top_n=5
    )

    print(
        "\n===== TEST 5: "
        "DUPLICATE CHECK ====="
    )

    duplicate_count = (
        result["StockCode"].duplicated().sum()
    )

    print(
        f"Duplicate recommendations: "
        f"{duplicate_count}"
    )

    assert duplicate_count == 0

    print("PASS")


def test_unknown_product():

    rules = load_rules()
    products = load_products()

    product_code = "UNKNOWN_PRODUCT"

    result = find_recommendations(
        product_code,
        rules,
        products,
        top_n=5
    )

    print(
        "\n===== TEST 6: "
        "UNKNOWN PRODUCT ====="
    )

    print(
        f"Input product: {product_code}"
    )

    assert result.empty

    print(
        "No recommendation found."
    )

    print("PASS")


def main():

    print(
        "================================"
    )

    print(
        "   RECOMMENDER TEST SUITE"
    )

    print(
        "================================"
    )

    test_load_rules()

    test_load_products()

    test_recommendation()

    test_top_n()

    test_no_duplicate_products()

    test_unknown_product()

    print(
        "\n================================"
    )

    print(
        "ALL TESTS PASSED"
    )

    print(
        "================================"
    )


if __name__ == "__main__":
    main()