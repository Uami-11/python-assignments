# Nirwan Maharjan

num_trekkers = int(input("Enter number of trekkers: "))
tims_per_person = float(input("Enter TIMS card fee per person (NPR): "))
acap_per_person = float(input("Enter ACAP entry permit fee per person (NPR): "))

total_per_person = tims_per_person + acap_per_person
total_group_cost = num_trekkers * total_per_person

service_charge = total_group_cost * 0.05

final_total = total_group_cost + service_charge

average_per_person = final_total / num_trekkers

print(f"Total cost for the group: Rs. {final_total}")
print(
    f"Average cost per person (including 5% service charge): Rs. {average_per_person}"
)
