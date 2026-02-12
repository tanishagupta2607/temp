from flask import Flask, request, jsonify, render_template, redirect, session
import os

# AUTH
from auth import login_user, signup_user, logout_user, login_required

# MODELS
from models.inventory import add_item, get_inventory
from models.billing import create_bill, add_item_to_bill, get_all_bills
from models.analytics import (
    get_sales_summary,
    get_sales_by_item,
    get_top_selling_items,
    get_graph_sales_by_item,
    get_trends,
    get_ai_suggestions,
    get_dashboard_data
)

# ---------------- APP SETUP ----------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, "templates")
)

app.secret_key = "super_secret_key"

# =====================================================
# ================= AUTH ROUTES =======================
# =====================================================

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        if login_user(request.form["username"], request.form["password"]):
            return redirect("/dashboard")
    return render_template("login.html")


@app.route("/signup", methods=["POST"])
def signup():
    signup_user(request.form["username"], request.form["password"])
    return redirect("/")


@app.route("/logout")
def logout():
    logout_user()
    return redirect("/")


# =====================================================
# ================= DASHBOARD =========================
# =====================================================

@app.route("/dashboard")
@login_required
def dashboard():
    return render_template("dashboard.html")


# @app.route("/dashboard_data")
# @login_required
# def dashboard_data():
#     return jsonify(get_dashboard_data())


# =====================================================
# ================= INVENTORY =========================
# =====================================================

@app.route("/inventory")
@login_required
def inventory_view():
    # return jsonify(get_inventory())
    return render_template("inventory.html")

@app.route("/get_inventory")
@login_required
def get_inventory_data():
    return jsonify(get_inventory())

@app.route("/analytics")
@login_required
def analytics_page():
    return render_template("analytics.html")

@app.route("/add_item", methods=["POST"])
# @login_required
def add_inventory_item():
    data = request.json

    add_item(
        data["id"],
        data["name"],
        float(data["price"]),
        int(data["quantity"])
    )

    return jsonify({"message": "Item added successfully"})


# =====================================================
# ================= BILLING ===========================
# =====================================================

@app.route("/billing")
@login_required
def billing_page():
    return render_template("billing.html")


@app.route("/billing/create", methods=["POST"])
def create_new_bill():
    data = request.json
    result = create_bill(data["bill_id"])
    return jsonify({"message": result})


@app.route("/billing/add", methods=["POST"])
@login_required
def add_to_bill():
    data = request.json

    result = add_item_to_bill(
        data["bill_id"],
        data["item_id"],
        data["quantity"]
    )

    return jsonify({"message": result})


@app.route("/bills")
@login_required
def view_bills():
    return jsonify(get_all_bills())


# =====================================================
# ================= ANALYTICS =========================
# =====================================================

@app.route("/summary")
@login_required
def summary():
    return jsonify(get_sales_summary())


@app.route("/sales_by_item")
@login_required
def sales_by_item():
    return jsonify(get_sales_by_item())


@app.route("/top_items")
@login_required
def top_items():
    return jsonify(get_top_selling_items())


@app.route("/graph/sales_by_item")
@login_required
def graph_sales():
    return jsonify(get_graph_sales_by_item())


@app.route("/trends")
@login_required
def trends():
    return jsonify(get_trends())


@app.route("/ai_suggestions")
@login_required
def ai_suggestions():
    return jsonify(get_ai_suggestions())


# =====================================================

if __name__ == "__main__":
    app.run(debug=True)
