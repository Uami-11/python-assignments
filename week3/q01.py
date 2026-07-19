import sys

balance = float(input("Enter your current balance: "))

daily_withdrawn = float(input("Enter amount withdrawn today: "))

if daily_withdrawn > 50_000:
    print("Daily withdrawal limit reached. Bye.")
    sys.exit(0)


amount = float(input("Enter amount you want to withdraw: "))

if amount > balance:
    print("You have insufficient balance")
elif amount % 500 != 0:
    print("Invalid withdrawl, it must be a multiple of 500")
else:
    print(f"Rs. {amount} withdrawn successfully.")
    print(f"Current balance: {balance - amount}")
