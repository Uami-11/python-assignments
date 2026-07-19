inventory = [
    {"item": "Rice", "stock": 5, "threshold": 10},
    {"item": "Eggs", "stock": 24, "threshold": 12},
    {"item": "Milk", "stock": 3, "threshold": 6},
    {"item": "Bread", "stock": 8, "threshold": 5},
    {"item": "Chicken", "stock": 0, "threshold": 4},
    {"item": "Cooking Oil", "stock": 2, "threshold": 3},
]

restock_alert = ""

for thing in inventory:
    if thing["stock"] < thing["threshold"]:
        restock_alert += f"{thing['item']} needs a restock! Currently {thing['stock']}, needs {thing['threshold']}\n"

if restock_alert != "":
    print("Restock alerts:")
    print(restock_alert)
