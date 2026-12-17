# Inventory Stock Tracker
# Student Code: BWU/BTA/25/235
# Project Topic: Inventory Stock Tracker

# Inventory is stored using dictionaries and lists.
# Each aisle contains bins, and each bin contains a list of items.

inventory = {
    "Aisle 1": {
        "Bin 1": [
            {"name": "Notebook", "quantity": 25, "price": 40},
            {"name": "Pen", "quantity": 50, "price": 10}
        ],
        "Bin 2": [
            {"name": "Pencil", "quantity": 8, "price": 5}
        ]
    },
    "Aisle 2": {
        "Bin 1": [
            {"name": "Eraser", "quantity": 4, "price": 5},
            {"name": "Marker", "quantity": 12, "price": 25}
        ],
        "Bin 2": [
            {"name": "File", "quantity": 15, "price": 30}
        ]
    }
}

LOW_STOCK_LIMIT = 5


def display_inventory():
    print("\n--------- INVENTORY ---------")

    for aisle, bins in inventory.items():
        print("\n" + aisle)

        for bin_name, items in bins.items():
            print(" ", bin_name)

            if len(items) == 0:
                print("    No items")
            else:
                for item in items:
                    print("    Item:", item["name"],
                          "| Quantity:", item["quantity"],
                          "| Price: Rs.", item["price"])


def find_item(item_name):
    for aisle, bins in inventory.items():
        for bin_name, items in bins.items():
            for item in items:
                if item["name"].lower() == item_name.lower():
                    return aisle, bin_name, item

    return None, None, None


def search_item():
    name = input("Enter item name to search: ").strip()

    if name == "":
        print("Item name cannot be empty.")
        return

    aisle, bin_name, item = find_item(name)

    if item is None:
        print("Item not found.")
    else:
        print("\nItem found!")
        print("Name:", item["name"])
        print("Aisle:", aisle)
        print("Bin:", bin_name)
        print("Quantity:", item["quantity"])
        print("Price: Rs.", item["price"])


def add_item():
    name = input("Enter new item name: ").strip()

    if name == "":
        print("Item name cannot be empty.")
        return

    aisle = input("Enter aisle name (example: Aisle 1): ").strip()
    bin_name = input("Enter bin name (example: Bin 1): ").strip()

    if aisle == "" or bin_name == "":
        print("Aisle and bin names cannot be empty.")
        return

    try:
        quantity = int(input("Enter quantity: "))
        price = float(input("Enter price: "))

        if quantity < 0 or price < 0:
            print("Quantity and price cannot be negative.")
            return

    except ValueError:
        print("Please enter valid numbers.")
        return

    # Create the aisle or bin if it does not already exist.
    if aisle not in inventory:
        inventory[aisle] = {}

    if bin_name not in inventory[aisle]:
        inventory[aisle][bin_name] = []

    # Avoid adding the same item more than once.
    for bins in inventory.values():
        for items in bins.values():
            for item in items:
                if item["name"].lower() == name.lower():
                    print("This item already exists. Use Update Stock instead.")
                    return

    inventory[aisle][bin_name].append({
        "name": name,
        "quantity": quantity,
        "price": price
    })

    print("Item added successfully.")


def update_stock():
    name = input("Enter item name to update: ").strip()

    aisle, bin_name, item = find_item(name)

    if item is None:
        print("Item not found.")
        return

    print("Current quantity:", item["quantity"])
    print("1. Add stock")
    print("2. Remove stock")

    choice = input("Enter your choice: ").strip()

    try:
        amount = int(input("Enter quantity: "))

        if amount <= 0:
            print("Quantity must be greater than zero.")
            return

    except ValueError:
        print("Please enter a valid whole number.")
        return

    if choice == "1":
        item["quantity"] += amount
        print("Stock added successfully.")

    elif choice == "2":
        if amount > item["quantity"]:
            print("Not enough stock available.")
        else:
            item["quantity"] -= amount
            print("Stock removed successfully.")

    else:
        print("Invalid choice.")


def low_stock_report():
    print("\n------- LOW STOCK ITEMS -------")
    found = False

    for aisle, bins in inventory.items():
        for bin_name, items in bins.items():
            for item in items:
                if item["quantity"] <= LOW_STOCK_LIMIT:
                    print(item["name"],
                          "| Quantity:", item["quantity"],
                          "| Location:", aisle, "-", bin_name)
                    found = True

    if not found:
        print("There are no low-stock items.")


def main():
    while True:
        print("\n===== INVENTORY STOCK TRACKER =====")
        print("1. Display all inventory")
        print("2. Search for an item")
        print("3. Add a new item")
        print("4. Update stock quantity")
        print("5. Show low-stock items")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            display_inventory()

        elif choice == "2":
            search_item()

        elif choice == "3":
            add_item()

        elif choice == "4":
            update_stock()

        elif choice == "5":
            low_stock_report()

        elif choice == "6":
            print("Thank you for using the Inventory Stock Tracker.")
            break

        else:
            print("Invalid choice. Please select from 1 to 6.")


main()
