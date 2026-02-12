from utils.storage import read_json, write_json
from models.inventory import get_inventory, update_stock

BILLS_FILE = "data/bills.json"

bills_data = read_json(BILLS_FILE)
def get_bills():
    return bills_data

def get_bills_data():
    return read_json(BILLS_FILE)

def create_bill(bill_id):
    bills = get_bills_data()

    if bill_id in bills:
        return "Bill already exists"

    bills[bill_id] = {
        "items": [],
        "total": 0,
        "tax": 0,
        "grand_total": 0
    }

    write_json(BILLS_FILE, bills)
    return "Bill created"

def add_item_to_bill(bill_id, item_id, quantity):
    bills = get_bills_data()
    inventory = get_inventory()

    if bill_id not in bills:
        return "Bill not found"

    if item_id not in inventory:
        return "Item not found"

    if inventory[item_id]["quantity"] < quantity:
        return "Not enough stock"

    item_price = inventory[item_id]["price"]
    subtotal = item_price * quantity

    # configurable tax percent
    TAX_PERCENT = 18
    tax_amount = subtotal * TAX_PERCENT / 100

    bill_item = {
        "item_id": item_id,
        "name": inventory[item_id]["name"],
        "quantity": quantity,
        "price": item_price,
        "subtotal": subtotal,
        "tax": tax_amount
    }

    bills[bill_id]["items"].append(bill_item)
    bills[bill_id]["total"] += subtotal
    bills[bill_id]["tax"] += tax_amount
    bills[bill_id]["grand_total"] += subtotal + tax_amount

    # reduce stock
    update_stock(item_id, -quantity)

    write_json(BILLS_FILE, bills)

    return "Item added to bill"

def get_all_bills():
    return get_bills_data()

def get_sales_summary():
    bills = get_bills_data()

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

