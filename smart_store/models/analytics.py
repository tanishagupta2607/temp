from utils.storage import read_json
from models.inventory import get_inventory
from models.billing import get_bills

BILLS_FILE = "data/bills.json"


def get_sales_summary():
    bills = read_json(BILLS_FILE)

    total_items_sold = 0
    total_revenue = 0
    total_tax_collected = 0

    for bill in bills.values():
        for item in bill.get("items", []):
            total_items_sold += item.get("quantity", 0)

        total_revenue += bill.get("total", 0)
        total_tax_collected += bill.get("tax", 0)

    return {
        "total_items_sold": total_items_sold,
        "total_revenue": total_revenue,
        "total_tax_collected": total_tax_collected
    }


def get_sales_by_item():
    bills = read_json(BILLS_FILE)

    item_sales = {}

    for bill in bills.values():
        for item in bill.get("items", []):
            name = item.get("name")
            quantity = item.get("quantity", 0)

            if name in item_sales:
                item_sales[name] += quantity
            else:
                item_sales[name] = quantity

    return item_sales


def get_top_selling_items():
    sales = get_sales_by_item()

    # Sort items by quantity sold (descending)
    sorted_items = sorted(sales.items(), key=lambda x: x[1], reverse=True)

    return sorted_items[:5]  # Top 5 items

def get_graph_sales_by_item():
    sales = get_sales_by_item()

    labels = []
    values = []

    for item, quantity in sales.items():
        labels.append(item)
        values.append(quantity)

    return {
        "labels": labels,
        "values": values
    }

def get_trends():
    sales = get_sales_by_item()

    # Sort items by quantity sold
    sorted_items = sorted(sales.items(), key=lambda x: x[1], reverse=True)

    fast_moving = sorted_items[:3]          # Top 3
    slow_moving = sorted_items[-3:] if len(sorted_items) >= 3 else sorted_items

    return {
        "fast_moving": fast_moving,
        "slow_moving": slow_moving
    }

def get_ai_suggestions():
    suggestions = []

    inventory = get_inventory()
    summary = get_sales_summary()
    sales_by_item = get_sales_by_item()

    if summary["total_items_sold"] == 0:
        suggestions.append("No sales yet. Consider promotional offers or discounts.")

    for item_id, item in inventory.items():
        if item["quantity"] <= 5:
            suggestions.append(f"Low stock alert: {item['name']} is running low.")

    if sales_by_item:
        sorted_items = sorted(
            sales_by_item.items(),
            key=lambda x: x[1],
            reverse=True
        )

        top_item, top_sales = sorted_items[0]

        if top_sales > 0:
            suggestions.append(
                f"{top_item} is selling well. Consider increasing stock."
            )

    if len(inventory) <= 2:
        suggestions.append("Store has low product variety. Consider adding more items.")

    if not suggestions:
        suggestions.append("Store performance is stable. Keep monitoring trends.")

    return {"suggestions": suggestions}

def get_sales_summary():
    bills = get_bills()

    total_items_sold = 0
    total_revenue = 0
    total_tax_collected = 0

    for bill in bills.values():
        for item in bill["items"]:
            total_items_sold += item["quantity"]

        total_revenue += bill["total"]
        total_tax_collected += bill.get("tax", 0)

    return {
        "total_items_sold": total_items_sold,
        "total_revenue": total_revenue,
        "total_tax_collected": total_tax_collected
    }

def get_sales_by_item():
    bills = get_bills()
    sales = {}

    for bill in bills.values():
        for item in bill["items"]:
            name = item["name"]
            quantity = item["quantity"]

            if name not in sales:
                sales[name] = 0

            sales[name] += quantity

    return sales

def get_dashboard_data():
    return {
        "summary": get_sales_summary(),
        "sales_by_item": get_sales_by_item(),
        "graph_data": get_graph_sales_by_item(),
        "trends": get_trends(),
        "ai_suggestions": get_ai_suggestions()
    }
