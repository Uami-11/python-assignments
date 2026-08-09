import random

random.seed(42)

friends = ["Ramesh", "Sunita", "Bikash", "Anjali", "Dipak"]
total_bill = 3750


def split_bill(friends, total):
    return total / len(friends)


def pick_lucky(friends):
    return random.choice(friends)


def final_summary(friends, total):
    share = split_bill(friends, total)
    lucky = pick_lucky(friends)
    lucky_total = share + 50

    print("Bill split:")
    for friend in friends:
        print(f"{friend}: Rs. {share}")

    print(f"Lucky person: {lucky} pays an extra Rs. 50")
    print(f"{lucky}'s total: Rs. {lucky_total}")


final_summary(friends, total_bill)
