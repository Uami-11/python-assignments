import math

station_name = "Kathmandu Weather Station"

temperatures = [18.4, 22.1, 15.7, 29.3, 11.8, 25.6, 19.2]


def get_average(temps):
    return sum(temps) / len(temps)


def get_deviation(temps):
    mean = get_average(temps)
    variance = sum((t - mean) ** 2 for t in temps) / len(temps)
    return math.sqrt(variance)


def get_summary(temps):
    print(f"{station_name} Temperature Summary")
    print(f"Min: {min(temps)}")
    print(f"Max: {max(temps)}")
    print(f"Average: {get_average(temps)}")
    print(f"Deviation: {get_deviation(temps)}")


# 'mean' is a local variable inside get_deviation(),
# so accessing it at module level raises a NameError
try:
    print(mean)
except NameError:
    print("NameError: 'mean' is not defined at module level")

get_summary(temperatures)
