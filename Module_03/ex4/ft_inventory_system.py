import sys


def main() -> None:
    print("=== Inventory System Analysis ===")
    inventory: dict[str, dict[str, str | int]] = {}
    for entry in sys.argv[1:]:
        try:
            item_name, raw_quantity = entry.split(":")
            quantity = int(raw_quantity)
        except ValueError:
            print(f"Invalid inventory entry ignored: {entry}")
            continue
        item_type = "Moderate" if quantity >= 4 else "Scarce"
        inventory.update(
            {
                item_name: {
                    "name": item_name,
                    "type": item_type,
                    "quantity": quantity,
                    "value": quantity,
                }
            }
        )
    if not inventory:
        print("No inventory provided. Use item:quantity entries.")
        return
    total_items = 0
    for item in inventory.values():
        total_items += int(item["quantity"])
    print(f"Total items in inventory: {total_items}")
    print(f"Unique item types: {len(inventory)}")
    print("\n=== Current Inventory ===")
    for item_name, item in inventory.items():
        quantity = int(item["quantity"])
        percentage = quantity / total_items * 100 if total_items else 0.0
        print(f"{item_name}: {quantity} units ({percentage:.1f}%)")
    most_name = ""
    least_name = ""
    most_quantity = 0
    least_quantity: int | None = None
    for item_name, item in inventory.items():
        quantity = int(item["quantity"])
        if quantity > most_quantity:
            most_name = item_name
            most_quantity = quantity
        if least_quantity is None or quantity < least_quantity:
            least_name = item_name
            least_quantity = quantity
    print("\n=== Inventory Statistics ===")
    print(f"Most abundant: {most_name} ({most_quantity} units)")
    print(f"Least abundant: {least_name} ({least_quantity} units)")
    categories: dict[str, dict[str, int]] = {"Moderate": {}, "Scarce": {}}
    for item_name, item in inventory.items():
        quantity = int(item["quantity"])
        item_type = "Moderate" if quantity >= 4 else "Scarce"
        categories[item_type][item_name] = quantity
    print("\n=== Item Categories ===")
    for category, items in categories.items():
        print(f"{category}: {items}")
    restock = [
        item_name
        for item_name, item in inventory.items()
        if int(item["quantity"]) <= 1
    ]
    print(f"\n=== Management Suggestions ===\nRestock needed: {restock}")
    print("\n=== Dictionary Properties Demo ===")
    print(f"Dictionary keys: {[name for name in inventory.keys()]}")
    print(
        "Dictionary values: "
        f"{[item['quantity'] for item in inventory.values()]}"
    )
    sword = inventory.get("sword")
    sword_quantity = int(sword.get("quantity", 0)) if sword else 0
    print(f"Sample lookup - 'sword' in inventory: {sword_quantity > 0}")


if __name__ == "__main__":
    main()
