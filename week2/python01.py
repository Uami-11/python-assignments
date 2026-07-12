# Nirwan Maharjan

sent_in_usd = float(input("Enter how much money to send (USD): "))

sent_in_npr = sent_in_usd * 152

service_fee = sent_in_npr * 0.05

final_amount = sent_in_npr - service_fee

print(f"Sent Rs. {final_amount}!")
print(f"Initial sent: Rs. {sent_in_npr}")
print(f"Service Fee: Rs. {service_fee}")
