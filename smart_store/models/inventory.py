from utils.storage import read_json, write_json

INVENTORY_FILE = "data/inventory.json"

# Load inventory from file when module loads
inventory_data = read_json(INVENTORY_FILE) or {}


def get_inventory_data():
    return inventory_data


def get_inventory():
    return inventory_data


def add_item(id, name, price, quantity):
    inventory_data[id] = {
        "name": name,
        "price": price,
        "quantity": quantity
    }

    write_json(INVENTORY_FILE, inventory_data)


def update_stock(item_id, quantity_change):
    inventory = get_inventory()

    if item_id in inventory:
        inventory[item_id]["quantity"] += quantity_change
        write_json(INVENTORY_FILE, inventory)
        return True

    return False
