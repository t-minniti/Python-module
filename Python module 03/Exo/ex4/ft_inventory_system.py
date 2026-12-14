import sys


def create_inventory() -> dict[str, int]:
    inventory: dict[str, int] = {}
    for arg in sys.argv[1:]:
        parts = arg.split(":")

        if len(parts) != 2 or parts[0] == "":
            print(f"Error - invalid parameter '{arg}'")
            continue
        if parts[0] in inventory:
            print(f"Redundant item '{parts[0]}' - discarding")
            continue
        try:
            quantity = int(parts[1])
        except ValueError as e:
            print(f"Quantity error for '{parts[0]}': {e}")
            continue

        name = parts[0]
        inventory[name] = quantity

    print(f"Got inventory: {inventory}")
    print(f"Item list: {list(inventory.keys())}")
    total = sum(inventory.values())
    print(f"Total quantity of the {len(inventory)} items: {total}")

    for key in inventory:
        percent = 0.0
        if total > 0:
            percent = round(inventory[key] / total * 100, 1)
        print(f"Item {key} represents {percent}%")

    if len(inventory) > 0:
        most = list(inventory.keys())[0]
        least = most
        for key in inventory:
            if inventory[key] > inventory[most]:
                most = key
            if inventory[key] < inventory[least]:
                least = key
        print(f"Item most abundant: {most} with quantity {inventory[most]}")
        print(f"Item least abundant: {least} with quantity "
              f"{inventory[least]}")

    return inventory


if __name__ == "__main__":
    print("=== Inventory System Analysis ===")
    inventory = create_inventory()

    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")
