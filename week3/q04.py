passwords = ["hello", "Hello123", "H3ll0@World", "12345678", "MyP@ss!"]

for password in passwords:
    print(f"Password evaluation of {password}\n")
    missing = ""

    if len(password) < 8:
        missing += "at least 8 characters\n"
    if not any(c.isupper() for c in password):
        missing += "an uppercase letter\n"
    if not any(c.islower() for c in password):
        missing += "an lowercase letter\n"
    if not any(c.isdigit() for c in password):
        missing += "a digit\n"
    if not any(c in "!@#$%^&*" for c in password):
        missing += "a special character\n"

    if missing:
        print(f"Password is weak. It needs:\n{missing}")
    else:
        print("Password is strong.\n")
