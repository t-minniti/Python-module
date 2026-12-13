import sys


def create_inventory() -> dict:
    inventory = {}
    for arg in sys.argv[1:]:
        parts = arg.split(":")

        if len(parts) != 2:
            print(f"Error - invalid parameter '{parts[0]}'")
            continue
        if parts[0] in inventory:
            print(f"Redundant item '{parts[0]}' - discarding")
            continue
        try:
            quantity = int(parts[1])
        except ValueError as e:
            print(f"Quantity error for '{parts[0]}' : {e}")
            continue

        name = parts[0]
        inventory[name] = quantity

    print(f"Got inventory: {inventory}")
    print(f"Item list: {list(inventory.keys())}")
    total_value = sum(inventory.values())
    total_item = len(inventory)
    print(f"Total quantity of the {total_item} items: {total_value}")

    total = sum(inventory.values())
    for key in inventory:
        percent = round(inventory[key] / total * 100, 1)
        print(f"Item {key} represents: {percent}%")

    max_value = max(inventory.values())
    for key in inventory:
        if inventory[key] == max_value:
            print(f"Item most abundant: {key} with quantity {max_value}")
            break

    min_value = min(inventory.values())
    for key in inventory:
        if inventory[key] == min_value:
            print(f"Item least abundant: {key} with quantity {min_value}")
            break

    return inventory


if __name__ == "__main__":
    print("=== Inventory System Analysis ===")
    inventory = create_inventory()

    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")
