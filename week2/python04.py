# Nirwan Maharjan

monthly_salary = float(input("Enter employee's monthly basic salary (NPR): "))

dashain_bonus = monthly_salary

deduction_percent = float(input("Enter income-related deduction percentage: "))

deduction_amount = dashain_bonus * (deduction_percent / 100)

take_home_bonus = dashain_bonus - deduction_amount

print(f"Dashain Bonus: Rs. {dashain_bonus}")
print(f"Income-Related Deduction ({deduction_percent}%): Rs. {deduction_amount}")
print(f"Take-Home Bonus: Rs. {take_home_bonus}")
