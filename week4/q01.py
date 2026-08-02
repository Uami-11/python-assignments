inventory = {
    "rice": {"price": 120, "stock": 20},
    "milk": {"price": 90, "stock": 10},
    "bread": {"price": 60, "stock": 15},
    "eggs": {"price": 15, "stock": 30},
}

cart = {
    "rice": 2,
    "milk": 3,
    "eggs": 12,
}


def process_order(inventory, cart):
    bill = ""
    grand_total = 0

    for item, qty in cart.items():
        if qty > inventory[item]["stock"]:
            print(f"Sorry, not enough stock for {item}")
            continue

        item_total = inventory[item]["price"] * qty
        grand_total += item_total
        inventory[item]["stock"] -= qty
        bill += f"{item} x{qty} = Rs. {item_total}\n"

    print("Bill:")
    print(bill)
    print(f"Grand Total: Rs. {grand_total}")

    stock_str = ", ".join(f"{k}={v['stock']}" for k, v in inventory.items())
    print(f"Updated stock: {stock_str}")


process_order(inventory, cart)
