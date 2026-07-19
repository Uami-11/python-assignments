trips = [
    {"distance": 1.5, "hour": 14},
    {"distance": 5.0, "hour": 22},
    {"distance": 12.0, "hour": 3},
    {"distance": 8.5, "hour": 10},
    {"distance": 2.0, "hour": 23},
]

results = ""

for trip in trips:
    dist = trip["distance"]
    hour = trip["hour"]

    if dist <= 2:
        fare = 150
    elif dist <= 10:
        fare = 150 + (dist - 2) * 35
    else:
        fare = 150 + 8 * 35 + (dist - 10) * 28

    if hour >= 22 or hour <= 5:
        fare *= 1.10

    print(f"Trip: {dist} km, {hour}:00: Rs. {fare}")
