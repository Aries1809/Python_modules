#!/usr/bin/env python3

import sys


def parse_inventory(args: list[str]) -> dict[str, int]:
    inventory: dict[str, int] = {}
    for arg in args:
        try:
            name, raw_qty = arg.split(":")
        except ValueError:
            print(f"Error - invalid parameter '{arg}'")
            continue
        if name == "":
            print(f"Error - invalid parameter '{arg}'")
            continue
        if name in inventory.keys():
            print(f"Redundant item '{name}' - discarding")
            continue
        try:
            qty: int = int(raw_qty)
        except ValueError as e:
            print(f"Quantity error for '{name}': {e}")
            continue
        if qty < 0:
            print(f"Quantity error for '{name}': negative quantity {qty}")
            continue
        inventory.update({name: qty})
    return inventory


def main() -> None:
    print("=== Inventory System Analysis ===")
    inventory: dict[str, int] = parse_inventory(sys.argv[1:])
    print(f"Got inventory: {inventory}")

    items: list[str] = list(inventory.keys())
    print(f"Item list: {items}")

    total: int = sum(inventory.values())
    print(f"Total quantity of the {len(items)} items: {total}")

    if total > 0:
        for name in items:
            percent: float = round(inventory[name] / total * 100, 1)
            print(f"Item {name} represents {percent}%")

    if len(items) > 0:
        most: str = items[0]
        least: str = items[0]
        for name in items:
            if inventory[name] > inventory[most]:
                most = name
            if inventory[name] < inventory[least]:
                least = name
        print(f"Item most abundant: {most} with quantity {inventory[most]}")
        print(f"Item least abundant: {least} with quantity "
              f"{inventory[least]}")

    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    main()
