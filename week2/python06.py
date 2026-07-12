# Nirwan Maharjan

cost_price = float(input("Enter cost price per plate (NPR): "))
selling_price = float(input("Enter selling price per plate (NPR): "))
plates_sold = int(input("Enter number of plates sold: "))

total_revenue = selling_price * plates_sold
total_cost = cost_price * plates_sold
total_profit = total_revenue - total_cost
profit_margin = (total_profit / total_revenue) * 100

print(f"Total Revenue: Rs. {total_revenue}")
print(f"Total Cost: Rs. {total_cost}")
print(f"Total Profit: Rs. {total_profit}")
print(f"Profit Margin: {profit_margin:.2f}%")
