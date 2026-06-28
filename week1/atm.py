pin = "1234"

input_pin = ""

attempts = 3

while input_pin != pin and attempts > 0:
    input_pin = input("Enter your pin: ")
    if input_pin != pin and attempts > 1:
        print(f"Wrong pin! {attempts - 1} attempts left")
    elif input_pin != pin and attempts == 1:
        print("Wrong pin! No attempts left, bye.")
    elif input_pin == pin:
        print("You are in")

    attempts -= 1
