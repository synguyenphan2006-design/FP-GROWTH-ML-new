from flask import (
    Flask,
    render_template,
    request,
    session,
    redirect,
    url_for
)

import sys
import os


# ==========================================
# IMPORT RECOMMENDER
# ==========================================

ROOT_DIR = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        ".."
    )
)

sys.path.insert(0, ROOT_DIR)

from src.recommendation.recommender import (
    load_rules,
    load_products,
    find_recommendations
)


# ==========================================
# FLASK APP
# ==========================================

app = Flask(__name__)

app.secret_key = "fp-growth-supermarket"


# ==========================================
# LOAD DATA
# ==========================================

print("===== LOADING DATA =====")

rules = load_rules()

print(
    f"Number of rules: {len(rules):,}"
)


print("\n===== LOADING PRODUCTS =====")

products = load_products()

print(
    f"Number of products: {len(products):,}"
)


# ==========================================
# HOME PAGE
# ==========================================

@app.route("/", methods=["GET", "POST"])
def index():

    # ======================================
    # INITIALIZE CART
    # ======================================

    if "cart" not in session:
        session["cart"] = []

    cart_codes = session["cart"]

    recommendations = None
    message = None


    # ======================================
    # ADD PRODUCT TO CART
    # ======================================

    if request.method == "POST":

        product_code = request.form.get(
            "product_code"
        )

        if product_code:

            product_code = str(product_code)


            # ==================================
            # CHECK PRODUCT EXISTS
            # ==================================

            product_info = products[
                products["StockCode"].astype(str)
                == product_code
            ]


            if product_info.empty:

                message = (
                    "Product not found."
                )

            else:

                # ==================================
                # ADD TO CART
                # ==================================

                if product_code not in cart_codes:

                    cart_codes.append(
                        product_code
                    )

                    session["cart"] = cart_codes

                    session.modified = True

                else:

                    message = (
                        "Product already available "
                        "in the shopping cart."
                    )


    # ======================================
    # CART PRODUCTS
    # ======================================

    cart_products = products[
        products["StockCode"]
        .astype(str)
        .isin(cart_codes)
    ].copy()


    # ======================================
    # RECOMMENDATIONS
    # ======================================

    if cart_codes:

        recommendations = find_recommendations(
            cart_codes,
            rules,
            products,
            top_n=5
        )


        # Chỉ hiển thị thông báo này nếu
        # thực sự không có recommendation
        if recommendations.empty:

            if message is None:

                message = (
                    "Product not found "
                    "suitable proposal with "
                    "shopping cart."
                )


    # ======================================
    # PRODUCT LIST
    # ======================================

    # Hiển thị 200 sản phẩm cho demo
    product_list = products


    # ======================================
    # RENDER PAGE
    # ======================================

    return render_template(
        "index.html",

        products=product_list,

        cart_products=cart_products,

        recommendations=recommendations,

        message=message
    )


# ==========================================
# CLEAR CART
# ==========================================

@app.route("/clear-cart")
def clear_cart():

    session["cart"] = []

    return redirect(
        url_for("index")
    )


# ==========================================
# RUN SERVER
# ==========================================

if __name__ == "__main__":

    print("\n================================")
    print("   FP-GROWTH RECOMMENDER WEB")
    print("================================")

    print("Server starting...")

    print(
        "Open: http://127.0.0.1:5000"
    )

    app.run(
        debug=True
    )