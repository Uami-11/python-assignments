total_purchase = int(input("Enter the amount of your total purchase: "))

if input("Are you a loyal member to this establishment? (y\\n): ").lower() == "y":
    loyal = True
else:
    loyal = False

discounted_amount = total_purchase

if total_purchase >= 15_000:
    discounted_amount *= 1 - 0.2
elif total_purchase >= 5_000:
    discounted_amount *= 1 - 0.1
elif total_purchase >= 1_000:
    discounted_amount *= 1 - 0.05

if loyal:
    discounted_amount *= 1 - 0.05

print(f"Your final amount is {discounted_amount}")
