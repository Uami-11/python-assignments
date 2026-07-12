# Nirwan Maharjan

previous_meter = float(input("Enter the previous meter reading: "))
current_meter = float(input("Enter the current meter reading: "))

units_consumed = current_meter - previous_meter

unit_rate = 1.25

total_bill = units_consumed * unit_rate

monthly_service = 1500

total_bill += monthly_service

print(f"The total bill is Rs. {total_bill}")
